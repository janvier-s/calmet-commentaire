"""One file per book, made from its page files: comments, verses and introduction joined over the page turns.

  python3 join_book.py <volume|book> ...        -> exports/<volume>.json
  python3 join_book.py <volume|book> --review-refs   also write a CSV of unresolved candidates
  python3 join_book.py <volume|book> --review-latin  lists the italics that may be Latin
  python3 join_book.py <volume|book> --turns     lists every page turn joined other than by a space

Never edit the result: correct the page (data/<volume>/normalized) and run this again.

  id, volumes, title
  intro      [{id, folder, title, titles: [{page, text}], body: FIELD, entries: [{page, year, text}]}]
  chapters   [{id, chapter, title, summary: FIELD, intro: FIELD, argument: FIELD, verses, comments}]
    verses     {id, verse, parts: [{page, latin: FIELD, french: FIELD, annotations: FIELD}]}: one part for each time
               the print gives the verse (or a piece of it)
    comments   {id, verse_ref, verse_range: {from, to} (the same twice for one verse), pages, latin: FIELD, translation: FIELD, commentary: FIELD}
  notes      [{id, page, marker, tags, titles, body: FIELD}], in the order of the pages
  pages      [{id, page, volume, part}]: `page` is the number of the page file, not the printed one
  unplaced, unplaced_decisions      errata and readers' decisions whose words are not (or not only once) in their field
  end        [{page, text}]: "Fin du Lévitique."; a word set at the foot of a page to announce the next is here too

FIELD: {page, page_id, text, turns, calls, refs, unresolved, errata, paragraphs, lines, languages, unsure} (empty lists are left out)
  page       where the text starts
  turns      [{page, at, join, glue, cut}]: text[at:] is on `page`. What the join did is written down, so that it can be
             undone: `glue` was put between the two pages; `cut` was taken off [the first's end, the second's start].
             join: space; sentence (a sentence ends the page: whether a paragraph does too, the pages do not say);
             paragraph (a numbered point: 2°.); word (a word cut in two); hyphen (the same, at a hyphen of its own);
             repeat (the page file has a piece of the word twice)
  calls      [{at, end, marker, note}]: the footnote call ^{(a)} at that place is that note's
  refs       the Bible references of the text (joined_refs.py)
  paragraphs, lines, languages, unsure      the layout and the Latin, Greek, Hebrew in it (joined_marks.py)
  errata     the pairs in errata.json with their offsets. Unplaced pairs go in the book’s unplaced list.
Places count characters (Unicode code points) from 0. The text keeps the pages' marks: _italics_, ^{(a)}, a line break
for a paragraph.

Ids stay the same from one run to the next, and through any correction that does not change a chapter, a verse
number, a page or a marker: leviticus.1.2 (verse), leviticus.1.2.c1 (first comment on it), leviticus.p33.a (note (a)
of page 33), leviticus.i3.a (of page 3 of the introduction).
"""
import csv
import json
import re
import sys
from collections import Counter

from calmet import COMPOUND
from continuations import LEMMA_START, continues, opens_with_capital, sentence_ended
from export import chapter_of
from joined_errata import corrections
from joined_marks import marks
from joined_refs import references
from paths import BOOKS, BY_VOLUME, DATA, STUDIUM, load, pages, volumes_of
from seam_join import WORDS

OUT = STUDIUM / "exports"
DECISIONS = ("reference_decisions", "language_decisions")       # a reader's; not the page's text
CALL = re.compile(r"\^\{(\([a-zſ&]\))\}")
WORD = re.compile(r"[^\W\d_]+")
HYPHEN = re.compile(r"([^\W\d_]+)-([^\W\d_]+)")


def book_id(key):
    """An id starts with a letter: 1-kings -> kings1."""
    m = re.match(r"(\d)-(.+)", key)
    return m.group(2) + m.group(1) if m else key


def file_name(key):
    """The volume's folder; the three volumes of Psalms are 21_psaumes."""
    vols = BOOKS[key]["studium"]
    return vols[0] if len(vols) == 1 else re.sub(r"^(\d+)[a-z]_", r"\1_", vols[0])


# ---- the page turn ---------------------------------------------------------------------


class Vocabulary:
    """How often each word, and each pair of words with a hyphen, is in the book."""

    def __init__(self, texts):
        self.words, self.pairs = Counter(), Counter()
        for t in texts:
            self.words.update(w.lower() for w in WORD.findall(t))
            self.pairs.update((a.lower(), b.lower()) for a, b in HYPHEN.findall(t))


def turn(tail, head, vocab):
    """How `head`, overleaf, goes on from `tail`: (join, glue, cut off tail's end, cut off head's start)."""
    m = re.search(r"([^\W\d_]*)(_?)-(_?)$", tail)
    n = re.match(r"(_?)([^\W\d_]*)", head)
    if m and n.group(2):
        stem, word = m.group(1).lower(), n.group(2).lower()
        end, close = tail[m.end(1):], m.group(2) or m.group(3)
        start = n.group(1) if close else ""                 # _cor-_ | _rupta_ is one stretch: _corrupta_
        close = "" if start else close
        joined, pair = vocab.words[stem + word], vocab.pairs[stem, word]
        if stem and word.startswith(stem) and word != stem and vocab.words[word] > 1 and not joined:
            return "repeat", close, m.group(1) + end, start             # la con- | concupiscence
        if pair > joined or not joined and (COMPOUND.match(n.group(2)) or n.group(2)[0].isupper() and not m.group(1).isupper()):
            return "hyphen", "-" + close, end, start                    # Jésus- | Christ
        return "word", close, end, start
    last, first = re.search(r"[^\W\d_]+$", tail), re.match(r"([^\W\d_]{2,})\s*", head)
    if last and first:
        a, b = last.group().lower(), first.group(1).lower()
        if a != b and a.endswith(b) and b not in WORDS and vocab.words[b] <= 1:
            return "repeat", " ", "", first.group()                     # cérémonies | nies du sacrifice
    if re.match(r"\d+°", head):
        return "paragraph", "\n", "", ""
    if sentence_ended(tail) and opens_with_capital(head):
        return "sentence", " ", "", ""
    return "space", "" if re.match(r"[,.)]", head) else " ", "", ""


class Joiner:
    """Makes the FIELDs of one book."""

    def __init__(self, vocab, notes, volumes=None):
        self.volumes, self.sources, self.places = volumes or {}, {}, {}
        self.vocab, self.notes, self.used = vocab, notes, set()

    def field(self, pieces):
        """Join (page id, number, text[, field path]) pieces. Keep the span of each named source for errata."""
        out, origins = None, []
        for pid, page, text, *path in pieces:
            text = (text or "").strip()
            if not text:
                continue
            origins.append((pid, page, path[0]) if path else None)
            if out is None:
                out = {"page": page, "page_id": pid, "text": text, "turns": [], "calls": [], "refs": []}
                spans = [(0, pid)]
                continue
            join, glue, end, start = turn(out["text"], text, self.vocab)
            body = out["text"][:len(out["text"]) - len(end)] + glue
            out["turns"].append({"page": page, "page_id": pid, "at": len(body), "join": join, "glue": glue, "cut": [end, start]})
            spans.append((len(body), pid))
            out["text"] = body + text[len(start):]
        if out is None:
            return None
        for m in CALL.finditer(out["text"]):
            pid = [p for at, p in spans if at <= m.start()][-1]
            note = self.notes.get((pid, m.group(1)))
            out["calls"].append({"at": m.start(), "end": m.end(), "marker": m.group(1), "note": note})
            self.used.add(note)
        result = {k: v for k, v in out.items() if v != []}
        ends = [t["at"] - len(t["glue"]) for t in out["turns"]] + [len(out["text"])]
        for origin, (start, _), end in zip(origins, spans, ends):
            if origin:
                pid, page, path = origin
                self.sources[self.volumes[pid], page, path] = self.places[pid, path] = result, start, end
        return result


# ---- the book --------------------------------------------------------------------------


def goes_on(last, block, first):
    """Is `block` the rest of the comment `last` (its last block so far, or the texts it has)? Only the first
    comment of a page can be."""
    if not first or last is None:
        return False
    has = {k for k in ("latin_quote", "french_translation", "french_commentary") if any(b.get(k) for b in last)}
    if block["latin_quote"]:                # AD ADOLENDUM THY- | MIAMA: nothing yet but the Latin
        return has == {"latin_quote"} and same_verse(last[-1], block)
    if block["french_translation"]:         # the translation, cut or all overleaf
        return "french_commentary" not in has
    if last[-1]["chapter"] == block["chapter"] and same_verse(last[-1], block):
        return not LEMMA_START.match(block["french_commentary"])
    return continues(last[-1]["french_commentary"] or "", block)


def verse_range(ref):
    """16 and "16-17" as numbers."""
    if ref is None:
        return None
    n = [int(x) for x in str(ref).split("-")]
    return {"from": n[0], "to": n[-1]}


def same_verse(a, b):
    """1:4 and 1:4; 23:10-11 and 23:11."""
    x, y = ([int(n) for n in str(c["verse_ref"]).split("-")] for c in (a, b))
    return a["chapter"] == b["chapter"] and x[0] <= y[-1] and y[0] <= x[-1]


def strings(o):
    if isinstance(o, dict):
        for v in o.values():
            yield from strings(v)
    elif isinstance(o, list):
        for v in o:
            yield from strings(v)
    elif isinstance(o, str):
        yield o


def read(key):
    """[(page id, page number, volume, part or None, the page)], the introduction first."""
    out, vols = [], BOOKS[key]["studium"]
    for vol in vols:
        letter = re.match(r"\d+([a-z]?)", vol).group(1) if len(vols) > 1 else ""
        for p in sorted((DATA / vol / "intro").glob("*/page_[0-9][0-9][0-9][0-9].json")):
            pid = f"{book_id(key)}.i{letter}{int(p.stem[5:])}"
            if any(x[0] == pid for x in out):  # one printed page shared by two parts: the second takes its name
                pid += f".{p.parent.name}"
            out.append((pid, int(p.stem[5:]), vol, p.parent.name, load(p)))
        for p in pages(vol):
            out.append((f"{book_id(key)}.p{letter}{int(p.stem[5:])}", int(p.stem[5:]), vol, None, load(p)))
    return out


def build(key, book_pages=None):
    """The joined book. `book_pages`: as read() gives them."""
    bid = book_id(key)
    book_pages = book_pages or read(key)
    ids, notes, used_ids = {}, [], set()
    for pid, page, vol, part, d in book_pages:
        for i, f in enumerate(d.get("footnotes") or []):
            base = nid = f"{pid}.{f['marker'].strip('()').replace('&', 'amp').replace('ſ', 'long-s')}"
            k = 2
            while nid in used_ids:
                nid, k = f"{base}-{k}", k + 1
            used_ids.add(nid)
            ids.setdefault((pid, f["marker"]), nid)
            notes.append((nid, pid, page, f, i))
    joiner = Joiner(Vocabulary(t for *_, d in book_pages for t in strings({k: v for k, v in d.items() if k not in DECISIONS})), ids,
                    {pid: vol for pid, _, vol, _, _ in book_pages})
    out = {"generated": "by scripts/join_book.py from the page files; do not edit", "id": bid,
           "volumes": BOOKS[key]["studium"], "title": None, "book": BOOKS[key]["fr"], "intro": [], "chapters": [], "notes": [],
           "pages": [{"id": pid, "page": page, "volume": vol, "part": part} for pid, page, vol, part, _ in book_pages],
           "end": []}

    parts, chapters, comments, last, current = {}, {}, [], None, None

    def chapter(n):
        if n not in chapters:
            chapters[n] = {"id": f"{bid}.{n}", "chapter": n, "title": None, "summary": [], "intro": [], "argument": [],
                           "verses": {}, "comments": []}
        return chapters[n]

    for pid, page, vol, part, d in book_pages:
        if part:
            x = parts.setdefault((vol, part), {"id": f"{bid}.intro.{part}", "folder": part, "title": None, "titles": [],
                                               "body": [], "entries": []})
            head = [t for t in (d.get("section_title"), d.get("title"), d.get("subtitle")) if t]
            x["title"] = x["title"] or " ".join(head)
            x["titles"] += [{"page": page, "page_id": pid, "text": t} for t in head]
            x["body"].append((pid, page, d.get("body_text"), "body_text"))
            for i, e in enumerate(d.get("entries") or []):
                x["entries"].append({"page": page, "year": e["year"], "text": joiner.field([(pid, page, e["text"], f"entries[{i}].text")])})
            continue
        if d["book_title"]:
            out["title"] = d["book_title"] if out["title"] is None else f"{out['title']}\n{d['book_title']}"
        current = chapter_of(d) or current
        if d.get("chapter_title"):
            c = chapter(current)
            c["title"] = d["chapter_title"] if c["title"] is None else f"{c['title']}\n{d['chapter_title']}"
        for k in ("summary", "intro", "argument"):
            if d.get(f"chapter_{k}"):
                chapter(current)[k].append((pid, page, d[f"chapter_{k}"], f"chapter_{k}"))
        for i, v in enumerate(d["verses"]):
            c = chapter(v["chapter"])
            c["verses"].setdefault(v["verse_number"], []).append(
                {"page": page, **{k: joiner.field([(pid, page, v[k], f"verses[{i}].{k}")]) for k in ("latin", "french", "annotations")}})
        for i, b in enumerate(d["commentary"]):
            if goes_on(last and [x[2] for x in last], b, i == 0):
                last.append((pid, page, b, i))
            else:
                last = [(pid, page, b, i)]
                comments.append(last)
        if d["book_end_marker"]:
            out["end"].append({"page": page, "page_id": pid, "text": d["book_end_marker"]})

    comment_ids = {}
    for blocks in comments:
        b = blocks[0][2]
        c = chapter(b["chapter"])
        n = 1 + sum(x["verse_ref"] == b["verse_ref"] for x in c["comments"])
        c["comments"].append({"id": f"{c['id']}.{b['verse_ref']}.c{n}", "verse_ref": b["verse_ref"], "verse_range": verse_range(b["verse_ref"]), "pages": [p for _, p, _, _ in blocks],
                              **{k: joiner.field([(pid, p, x[f], f"commentary[{i}].{f}") for pid, p, x, i in blocks]) for k, f in
                                 (("latin", "latin_quote"), ("translation", "french_translation"), ("commentary", "french_commentary"))}})
        for pid, _, block, _ in blocks:
            comment_ids[pid, block["commentary_id"]] = c["comments"][-1]["id"]
    for x in parts.values():
        x["body"] = joiner.field(x["body"])
        out["intro"].append({k: v for k, v in x.items() if v != []})
    for c in chapters.values():
        for k in ("summary", "intro", "argument"):
            c[k] = joiner.field(c[k])
        c["verses"] = [{"id": f"{c['id']}.{n}", "verse": n, "parts": p} for n, p in c["verses"].items()]
        out["chapters"].append(c)
    for nid, pid, page, f, i in notes:
        out["notes"].append({"id": nid, "page": page, "marker": f["marker"], **{k: f[k] for k in ("tags", "titles") if k in f},
                             "called": nid in joiner.used, "body": joiner.field([(pid, page, f["text"], f"footnotes[{i}].text")])})
        if "editorial_commentary_id" in f:
            if nid in joiner.used:
                raise ValueError(f"{nid} has both a printed call and an editorial link")
            out["notes"][-1]["editorial_target"] = comment_ids[pid, f["editorial_commentary_id"]]
    out["unplaced_decisions"] = []
    corrections(out, joiner.sources)
    references(out, key, decisions(out, book_pages, joiner.places, "reference_decisions"))
    marks(fields(out), {n["id"] for n in out["notes"]}, decisions(out, book_pages, joiner.places, "language_decisions"))
    return out


def decisions(book, book_pages, places, key):
    """{id of a FIELD: what the pages' `key` says of its words, at their place in it}. One whose words are not (or not
    only once, and it does not say which) in the page's field goes in the book's unplaced_decisions."""
    out = {}
    for pid, page, _, _, d in book_pages:
        for x in d.get(key, []):
            field, start, end = places.get((pid, x["field"]), ({"text": ""}, 0, 0))
            hits = [m.start() for m in re.finditer(re.escape(x["text"]), field["text"][start:end])]
            nth = x.get("nth", 1)
            if len(hits) < nth or "nth" not in x and len(hits) > 1:
                book["unplaced_decisions"].append(dict(x, page_id=pid, reason=f"{len(hits)} matches"))
                continue
            at = start + hits[nth - 1]
            out.setdefault(id(field), []).append(dict(x, at=at, end=at + len(x["text"])))
    return out


def fields(book):
    """Every FIELD of a joined book: (id of what holds it, its name, the FIELD)."""
    for x in book["intro"]:
        if x.get("body"):
            yield x["id"], "body", x["body"]
        for i, e in enumerate(x.get("entries", [])):
            yield x["id"], f"entries[{i}]", e["text"]
    for c in book["chapters"]:
        for k in ("summary", "intro", "argument"):
            if c[k]:
                yield c["id"], k, c[k]
        for v in c["verses"]:
            for p in v["parts"]:
                for k in ("latin", "french", "annotations"):
                    if p[k]:
                        yield v["id"], k, p[k]
        for x in c["comments"]:
            for k in ("latin", "translation", "commentary"):
                if x[k]:
                    yield x["id"], k, x[k]
    for n in book["notes"]:
        yield n["id"], "body", n["body"]


def keys_of(args):
    """The books.json keys of the volumes and books named."""
    return list(dict.fromkeys(BY_VOLUME[v] for v in volumes_of(args)))


def is_open(r):
    """An unresolved passage that a reader has still to settle (reference_decisions in the page)."""
    return "by" not in r and r["why"] not in ("other_work", "count")


def review_refs(book, path):
    """List each uncertain passage at its actual page, even in a long joined field."""
    with path.open("w", encoding="utf-8", newline="") as out:
        rows = csv.writer(out)
        rows.writerow(["page_id", "holder", "field", "at", "end", "reason", "decided", "before", "wording", "after"])
        for holder, name, f in fields(book):
            t = f["text"]
            for r in f.get("unresolved", []):
                a, b = r["at"], r["end"]
                pid = next((turn["page_id"] for turn in reversed(f.get("turns", [])) if turn["at"] <= a), f["page_id"])
                rows.writerow([pid, holder, name, a, b, r["why"], r.get("by", ""), t[max(0, a-100):a], t[a:b], t[b:b+65]])


def main(argv):
    keys = keys_of([a for a in argv if not a.startswith("--")])
    if not keys:
        sys.exit(__doc__)
    for key in keys:
        book = build(key)
        turns = [(i, k, f, t) for i, k, f in fields(book) for t in f.get("turns", [])]
        kinds = Counter(t["join"] for *_, t in turns)
        if "--turns" in argv:
            for i, k, f, t in turns:
                if t["join"] not in ("space", "sentence"):
                    a, b = f["text"][:t["at"]][-30:], f["text"][t["at"]:][:30]
                    print(f"  p.{t['page']} {i} {t['join']} {''.join(t['cut'])!r}: …{a}|{b}…".replace("\n", "¶"))
        else:
            OUT.mkdir(exist_ok=True)
            p = OUT / f"{file_name(key)}.json"
            p.write_text(json.dumps(book, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            if "--review-refs" in argv:
                review_refs(book, p.with_suffix(".refs.csv"))
            print(f"{p.relative_to(STUDIUM)}: {p.stat().st_size / 1e6:.1f} MB")
        print(f"  {len(book['chapters'])} chapters, {sum(len(c['verses']) for c in book['chapters'])} verses, "
              f"{sum(len(c['comments']) for c in book['chapters'])} comments, {len(book['notes'])} notes; "
              f"page turns joined: {', '.join(f'{n} {k}' for k, n in kinds.most_common())}")
        marked = Counter(x["lang"] for _, _, f in fields(book) for x in f.get("languages", []))
        unsure = [(i, f, x) for i, _, f in fields(book) for x in f.get("unsure", [])]
        print(f"  languages: {', '.join(f'{n} {k}' for k, n in marked.most_common())}; {len(unsure)} that may be Latin")
        if "--review-latin" in argv:
            for i, f, x in unsure:
                a, b = x["at"], x["end"]
                print(f"  {i}: …{f['text'][max(0, a - 30):a]}[[{f['text'][a:b]}]]{f['text'][b:b + 25]}…".replace("\n", "¶"))
        counts = Counter(r["by"] for _, _, f in fields(book) for r in f.get("refs", []))
        left = [r for _, _, f in fields(book) for r in f.get("unresolved", [])]
        to_read = Counter(r["why"] for r in left if is_open(r))
        aside = Counter(r["why"] for r in left if not is_open(r))
        print(f"  references: {sum(counts.values())} resolved ({counts['context']} by context, {counts['reader']} by a reader), "
              f"{sum(aside.values())} set aside {dict(aside)}, {sum(to_read.values())} still to read {dict(to_read)}")
        for x in book["unplaced_decisions"]:
            print(f"  decision not placed: {x['page_id']} {x['field']} {x['text']!r}: {x['reason']}")
        lost = [c for _, _, f in fields(book) for c in f.get("calls", []) if not c["note"]]
        idle = [n["id"] for n in book["notes"] if not n["called"] and "editorial_target" not in n]
        if lost or idle:
            print(f"  calls without a note: {len(lost)}; unlinked notes: {', '.join(idle) or 0}")


if __name__ == "__main__":
    main(sys.argv[1:])
