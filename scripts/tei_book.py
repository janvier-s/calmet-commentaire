"""Write TEI P5 from the joined JSON alone. Run join_book.py first.

  python3 tei_book.py <volume|book> ... [--schema /path/to/tei_all.rng]

Pages follow the continuous commentary and introduction. Verses, notes and
running heads point to those pages by corresp. A reference's cRef uses the
Vulgate book key, chapter and verse(s). The text follows corr throughout.
A comment is a div: its Latin and translation, each an ab, then its paragraphs.
"""
import argparse
import re
import subprocess
import xml.etree.ElementTree as ET

from join_book import CALL, OUT, fields, file_name, keys_of
from joined_marks import SCRIPT
from paths import load

NS = "http://www.tei-c.org/ns/1.0"
ID, LANG = "xml:id", "xml:lang"
sub = ET.SubElement


def append(node, text):
    if len(node):
        node[-1].tail = (node[-1].tail or "") + text
    else:
        node.text = (node.text or "") + text


def languages(node, text):
    start = 0
    for m in SCRIPT.finditer(text):
        append(node, text[start:m.start()])
        sub(node, "foreign", {LANG: m.lastgroup}).text = m.group()
        start = m.end()
    append(node, text[start:])


def cite(r):
    value = f"{r['book']}.{r['chapter']}"
    if "verse" in r:
        value += f".{r['verse']}"
    if "to_chapter" in r:
        value += f"-{r['to_chapter']}"
        if "to" in r:
            value += f".{r['to']}"
    elif "to" in r:
        value += f"-{r['to']}"
    return value + ("+" if r.get("following") else "")


def visible(text):
    """The reading after replacing source markup by TEI."""
    return CALL.sub(r"\1", text).replace("_", "")


def paragraphs(field):
    """The FIELD cut into its paragraphs, each a FIELD of its own."""
    cuts = field.get("paragraphs")
    if not cuts:
        return [field]
    out = []
    for p in cuts:
        a, b = p["at"], p["end"]
        piece = {"text": field["text"][a:b], "page_id": field["page_id"]}
        for t in field.get("turns", []):
            if t["at"] <= a:
                piece["page_id"] = t["page_id"]
        for k in ("errata", "refs", "calls", "languages", "turns"):
            piece[k] = [{**x, "at": x["at"] - a, **({"end": x["end"] - a} if "end" in x else {})}
                        for x in field.get(k, []) if a <= x["at"] < b]
            if any(x.get("end", 0) > b - a for x in piece[k]):
                raise ValueError(f"{k} over two paragraphs at {piece['page_id']}")
        piece["lines"] = [n - a for n in field.get("lines", []) if a <= n < b]
        out.append(piece)
    return out


def latin(field, spans):
    """The Latin stretches, cut where a correction or a reference would cross them."""
    for x in field.get("languages", []):
        if x["lang"] != "la":
            continue
        edges = {x["at"], x["end"]}
        for a, b, *_ in spans:
            if a < x["at"] < b < x["end"] or x["at"] < a < x["end"] < b:
                edges.update(n for n in (a, b) if x["at"] < n < x["end"])
        edges = sorted(edges)
        yield from ((a, b, "foreign", x) for a, b in zip(edges, edges[1:]))


def inline(parent, field, page_break=None):
    """Nest corrections, references and Latin, splitting italics at their boundaries.

    Work at the original offsets. A choice can enclose several references,
    or fall inside one. A correction that includes a final stop carries it
    into the enclosing ref as well.
    """
    t = field["text"]
    spans = []
    for e in field.get("errata", []):
        spans.append((e["at"], e["end"], "choice", e))
    for r in field.get("refs", []):
        a, b = r["at"], r["end"]
        for e in field.get("errata", []):
            if a < e["at"] < b < e["end"]:
                b = e["end"]
            if e["at"] < a < e["end"] < b:
                a = e["at"]
        spans.append((a, b, "ref", r))
    spans += list(latin(field, spans))
    for call in field.get("calls", []):
        a = call["at"]
        spans.append((a, call["end"], "call", call))
    spans += [(n, n, "lb", None) for n in field.get("lines", [])]
    spans += [(p["at"], p["at"], "milestone", None) for p in field.get("paragraphs", [])[1:]]
    for turn in field.get("turns", []):
        spans.append((turn["at"], turn["at"], "pb", turn))

    # At a page turn the break precedes the first word or call on the new page.
    spans.sort(key=lambda s: (s[0], s[2] != "pb", -s[1], s[2] != "choice"))
    stack = [(parent, len(t))]
    italic = False

    def plain(node, text):
        nonlocal italic
        for i, part in enumerate(text.split("_")):
            if i:
                italic = not italic
            if part:
                languages(sub(node, "hi", rend="italic") if italic else node, part)

    pos = 0
    for a, b, kind, item in spans + [(len(t), len(t), "end", None)]:
        while len(stack) > 1 and stack[-1][1] <= a:
            child, stop = stack.pop()
            plain(child, t[pos:stop])
            pos = stop
        node, limit = stack[-1]
        if a < pos or b > limit:
            raise ValueError(f"crossing spans at {field['page_id']} {a}:{b}")
        plain(node, t[pos:a])
        pos = a
        if kind == "pb":
            page_break(node, item)
        elif kind == "lb":
            sub(node, "lb")
        elif kind == "milestone":
            sub(node, "milestone", unit="paragraph")
        elif kind == "foreign":
            stack.append((sub(node, "foreign", {LANG: "la"}), b))
        elif kind == "choice":
            choice = sub(node, "choice")
            inline(sub(choice, "sic"), {"text": CALL.sub(r"\1", item["printed"])})
            stack.append((sub(choice, "corr"), b))
        elif kind == "ref":
            stack.append((sub(node, "ref", type="bible", cRef=cite(item)), b))
        elif kind == "call":
            attrs = {"target": "#" + item["note"]} if item["note"] else {}
            sub(node, "ref", attrs, type="note", rend="superscript").text = visible(t[a:b])
            pos = b


def header(root, book):
    desc = sub(sub(root, "teiHeader"), "fileDesc")
    title = sub(desc, "titleStmt")
    sub(title, "title").text = "Commentaire littéral sur la Bible, " + book["book"]
    sub(title, "author").text = "Augustin Calmet"
    sub(sub(desc, "publicationStmt"), "p").text = "Édition numérique de travail."
    sub(sub(desc, "sourceDesc"), "p").text = "Transcription par page, " + ", ".join(book["volumes"]) + "."


def make(book):
    root = ET.Element("TEI", {"xmlns": NS, LANG: "fr", ID: book["id"]})
    header(root, book)
    text = sub(root, "text")
    seen = set()
    pages = {p["id"]: p for p in book["pages"]}

    # A page with verses only has no place in the commentary stream.
    continuous_pages = {p["id"] for p in book["pages"] if p["part"]}
    comments = {c["id"] for ch in book["chapters"] for c in ch["comments"]}
    for holder, name, f in fields(book):
        if holder in comments or name == "intro":
            continuous_pages.add(f["page_id"])
            continuous_pages.update(t["page_id"] for t in f.get("turns", []))

    def page_break(node, part):
        pid = part["page_id"]
        if pid in seen:
            return
        seen.add(pid)
        attrs = {ID: pid, "n": str(pages[pid]["page"])}
        if part.get("join") in ("word", "hyphen"):
            attrs["break"] = "no"
        sub(node, "pb", attrs)

    def put(parent, kind, f, continuous=False, tag="seg"):
        if not f:
            return
        attrs = {"type": kind, "corresp": "#" + f["page_id"]}
        if kind == "latin":
            attrs[LANG] = "la"
        if kind == "translation":
            attrs["rend"] = "italic"
        for i, part in enumerate([f] if tag == "seg" else paragraphs(f)):       # a seg has no paragraphs: milestones
            here = dict(attrs, corresp="#" + part["page_id"])
            if tag == "p":
                del here["type"]
            node = sub(parent, tag, here)
            if i == 0 and (continuous or f["page_id"] not in continuous_pages):
                page_break(node, f)
            inline(node, part, page_break)

    if book["intro"]:
        front = sub(text, "front")
        for part in book["intro"]:
            div = sub(front, "div", {ID: part["id"]}, type="introduction")
            for title in part["titles"]:
                sub(div, "head", corresp="#" + title["page_id"]).text = title["text"]
            put(div, "prose", part.get("body"), True, "p")
            for entry in part.get("entries", []):
                row = sub(div, "ab", type="chronology")
                if entry["year"]:
                    sub(row, "date").text = entry["year"]
                put(row, "entry", entry["text"], True)

    body = sub(text, "body")
    if book["title"]:
        sub(body, "head").text = book["title"]
    for chapter in book["chapters"]:
        div = sub(body, "div", {ID: chapter["id"]}, type="chapter", n=str(chapter["chapter"]))
        if chapter["title"]:
            sub(div, "head").text = chapter["title"]
        for key in ("summary", "intro", "argument"):
            put(div, key, chapter[key], key == "intro", "ab")
        for v in chapter["verses"]:
            verse = sub(div, "ab", {ID: v["id"]}, type="verse", n=str(v["verse"]))
            for part in v["parts"]:
                for key in ("latin", "french", "annotations"):
                    put(verse, key, part[key])
        for c in chapter["comments"]:
            comment = sub(div, "div", {ID: c["id"]}, type="comment", n=str(c["verse_ref"]))
            for key, tag in (("latin", "ab"), ("translation", "ab"), ("commentary", "p")):
                put(comment, key, c[key], True, tag)
    for end in book["end"]:
        sub(body, "fw", corresp="#" + end["page_id"]).text = end["text"]
    if book["notes"]:
        div = sub(sub(text, "back"), "div", type="notes")
        for n in book["notes"]:
            note = sub(sub(div, "p"), "note", {ID: n["id"]}, place="foot", n=n["marker"],
                       corresp="#" + n["body"]["page_id"])
            if "editorial_target" in n:
                note.set("target", "#" + n["editorial_target"])
                note.set("anchored", "false")
            inline(note, n["body"])
    if pages.keys() != seen:
        raise ValueError(f"pages outside the commentary and introduction: {sorted(pages.keys() - seen)}")
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def verify(book, xml):
    """Read back each field in order, ignoring the alternative printed reading."""
    body = ET.fromstring(xml).find(f"{{{NS}}}text")
    for choice in body.iter(f"{{{NS}}}choice"):
        choice.remove(choice.find(f"{{{NS}}}sic"))

    # fields() is in reading order. Headings, dates, end marks and note
    # labels are carried separately in the JSON. Paragraphs side by side are one field.
    actual = []
    groups = {"summary", "intro", "argument", "latin", "translation"}

    def read(el):
        before = None
        for x in el:
            tag, kind = x.tag.removeprefix(f"{{{NS}}}"), x.get("type")
            if tag in ("seg", "note"):
                actual.append("".join(x.itertext()))
            elif tag == "p" and el.get("type") != "notes" or tag == "ab" and kind in groups:
                here, said = (tag, kind), "".join(x.itertext())
                if here == before:
                    actual[-1] += "\n" + said
                else:
                    actual.append(said)
                before = here
                continue
            elif tag in ("front", "body", "back", "div", "ab", "p"):
                read(x)
            before = None

    read(body)
    texts = [visible(f["text"]) for _, _, f in fields(book)]
    extra = [x for part in book["intro"]  # each part's headings, then the years of its table
             for x in [t["text"] for t in part["titles"]] + [e["year"] for e in part.get("entries", []) if e["year"]]]
    extra += [book["title"]] if book["title"] else []
    extra += [c["title"] for c in book["chapters"] if c["title"]]
    extra += [t["text"] for t in book["end"]]
    other = [el for el in body.iter() if el.tag in (f"{{{NS}}}head", f"{{{NS}}}date", f"{{{NS}}}fw")]
    actual += ["".join(el.itertext()) for el in other]
    markers = [el.get("n") for el in body.iter(f"{{{NS}}}note")]
    if actual != texts + extra or markers != [n["marker"] for n in book["notes"]]:
        raise ValueError(f"{book['id']}: TEI text or note markers differ from the joined book")
    return sum(len(re.findall(r"\w+", s)) for s in actual + markers)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("books", nargs="+")
    parser.add_argument("--schema", help="validate with xmllint against this local tei_all.rng")
    args = parser.parse_args()
    for key in keys_of(args.books):
        src = OUT / (file_name(key) + ".json")
        book = load(src)
        path = src.with_suffix(".xml")
        xml = make(book)
        words = verify(book, xml)
        path.write_bytes(xml)
        placed = sum(len(f.get("errata", [])) for _, _, f in fields(book))
        print(f"{path.name}: {words} words checked, {placed} errata placed, {len(book['unplaced'])} unplaced")
        for e in book["unplaced"]:
            print(f"  {e['volume']} p.{e['page']} {e['field']} {e['text']!r}: {e['reason']}")
        if args.schema:
            subprocess.run(["xmllint", "--nonet", "--noout", "--relaxng", args.schema, path], check=True)


if __name__ == "__main__":
    main()
