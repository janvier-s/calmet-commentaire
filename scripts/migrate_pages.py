"""Bring the page files of a book to the form of schema/page.schema.json, without touching a word.

  python3 migrate_pages.py <volume|book> ...            what it would change
  python3 migrate_pages.py <volume|book> ... --apply    write it in

  ref_type        a verse_ref or verse_number that is one number in quotes: "14" -> 14 (a range stays "13-15")
  ref_missing     a comment without verse_ref that goes on from the one before: that one's
  missing         a key the schema wants that is not there: null (an empty list for verses, commentary, footnotes)
  blank           a text field that is "" (or annotations []): null
  empty_comment   a comment with nothing in its three texts: taken out
  numbering       commentary_id 1, 2, 3... on each page
  verse_ref_key   a verse_ref on a verse that only repeats its book, chapter and number: taken out
  preface_copy    a chapter_preface whose words are those of a comment of the same page: taken out
  invisible       a tab for a space; zero-width signs taken out
  comment_field   the end of a quotation in the comment, cut by the page turn and typed in french_translation overleaf
                  (the comment before had not ended its sentence): moved to the start of that french_commentary, in italics
  superscript     a numbered point set as a footnote call: ^{1°} -> 1°

What needs a reader is left alone; check_pages.py lists it. Run it again: it changes nothing more.
"""
import json
import re
import sys
from collections import defaultdict

from bible_refs import find_refs
from check_pages import intro_pages
from continuations import continues, sentence_ended
from paths import BOOKS, BY_VOLUME, DATA, load, pages, volumes_of
from seam_join import write

TEXTS = ("latin_quote", "french_translation", "french_commentary")
NULLABLE = {None: ("book_title", "chapter_title", "chapter_summary", "chapter_intro", "chapter_argument", "book_end_marker"),
            "verses": ("annotations",), "commentary": TEXTS}
WANTED = {None: ("book_title", "chapter_summary", "chapter_intro", "verses", "commentary", "footnotes", "book_end_marker"),
          "verses": ("annotations",), "commentary": TEXTS}
INVISIBLE = re.compile("[\u00ad\u200b-\u200f\u2060\ufeff]")
POINT = re.compile(r"\^\{(\d+°)\}")


def words(s):
    return re.findall(r"\w+", s or "")


def clean(o, note, where=""):
    """The texts of `o` without tabs, invisible signs and points set as calls."""
    if isinstance(o, dict):
        return {k: clean(v, note, k) for k, v in o.items()}
    if isinstance(o, list):
        return [clean(v, note, where) for v in o]
    if isinstance(o, str):
        t = INVISIBLE.sub("", o.replace("\t", " "))
        if t != o:
            note("invisible", f"{where}: {o[:50]!r}")
        u = POINT.sub(r"\1", t)
        if u != t:
            note("superscript", f"{where}: {POINT.search(t).group()} -> {POINT.search(t).group(1)}")
        return u
    return o


def fill(o, wanted, note):
    """`o` with the missing `wanted` keys (null, or a list), each after the one that comes before it in `wanted`."""
    for i, k in enumerate(wanted):
        if k not in o:
            note("missing", k)
            before = next((w for w in reversed(wanted[:i]) if w in o), None)
            items = list(o.items())
            at = 1 + [q for q, _ in items].index(before) if before else len(items)
            items.insert(at, (k, [] if k in ("verses", "commentary", "footnotes") else None))
            o.clear()
            o.update(items)


def migrate(page, prev, book, note):
    """`page` in the schema's form. `prev`: the comment before the page's first; `book`: the French name;
    `note(kind, detail)` is called for each change."""
    page = clean(page, note)
    if "body_text" in page or "entries" in page:  # a page of the introduction
        return page
    for section, keys in WANTED.items():
        for entry in [page] if section is None else page[section]:
            fill(entry, keys, note)
    for section, keys in NULLABLE.items():
        for entry in [page] if section is None else page[section]:
            for k in keys:
                v = entry.get(k)
                if v == [] or isinstance(v, str) and not v.strip():
                    entry[k] = None
                    note("blank", f"{k}: {json.dumps(v)}")
    for section, key in (("verses", "verse_number"), ("commentary", "verse_ref")):
        for e in page[section]:
            v = e.get(key)
            if isinstance(v, str) and v.strip().isdigit():
                e[key] = int(v)
                note("ref_type", f"{key} {v!r} -> {int(v)}")
    for v in page["verses"]:
        if "verse_ref" in v:
            refs = find_refs(str(v["verse_ref"]))
            if len(refs) == 1 and (refs[0].book, refs[0].chap, refs[0].verses) == (book, v.get("chapter"), [v.get("verse_number")]):
                note("verse_ref_key", v.pop("verse_ref"))
    if any(not any((c.get(k) or "").strip() for k in TEXTS) for c in page["commentary"]):
        kept = [c for c in page["commentary"] if any((c.get(k) or "").strip() for k in TEXTS)]
        note("empty_comment", f"{len(page['commentary']) - len(kept)} of {len(page['commentary'])}")
        page["commentary"] = kept
    for i, c in enumerate(page["commentary"]):
        before = page["commentary"][i - 1] if i else prev
        if c.get("verse_ref") in (None, "") and before and before.get("verse_ref") is not None \
                and before.get("chapter") == c.get("chapter") and continues(before.get("french_commentary") or "", c):
            c["verse_ref"] = before["verse_ref"]
            note("ref_missing", f"{c.get('chapter')}:{c['verse_ref']}")
    first, said = (page["commentary"] or [{}])[0], (prev or {}).get("french_commentary") or ""
    if first.get("french_translation") and not first["latin_quote"] and said and not sentence_ended(said) \
            and [first.get(k) for k in ("chapter", "verse_ref")] == [prev.get(k) for k in ("chapter", "verse_ref")]:
        end = first["french_translation"]
        note("comment_field", f"{first['chapter']}:{first['verse_ref']} {end[:40]!r}")
        end = end + "_" if said.count("_") % 2 else f"_{end}_"
        first["french_commentary"] = " ".join(filter(None, [end, first["french_commentary"]]))
        first["french_translation"] = None
    ids = [c.get("commentary_id") for c in page["commentary"]]
    if ids != list(range(1, len(ids) + 1)):
        for n, c in enumerate(page["commentary"], 1):
            c["commentary_id"] = n
        note("numbering", f"{ids}")
    copy = page.get("chapter_preface")
    if copy is not None and any(words(copy) == words(c.get("french_commentary")) for c in page["commentary"]):
        note("preface_copy", page.pop("chapter_preface")[:60])
    return page


def main(argv):
    apply = "--apply" in argv
    vols = volumes_of([a for a in argv if not a.startswith("--")])
    if not vols:
        sys.exit(__doc__)
    order_ok = json.loads((DATA / "verse_ref_order_ok.json").read_text(encoding="utf-8"))
    for vol in vols:
        log, prev, touched = defaultdict(list), None, 0
        for p in pages(vol) + intro_pages(vol):
            raw = p.read_text(encoding="utf-8")
            try:
                old = json.loads(raw)
            except json.JSONDecodeError as e:
                print(f"  {vol}/{p.name}: not JSON, skipped ({e})")
                continue
            name = p.stem if p.parent.name == "normalized" else f"{p.parent.name}/{p.stem}"
            new = migrate(old, prev, BOOKS[BY_VOLUME[vol]]["fr"], lambda kind, what: log[kind].append(f"{name} {what}"))
            prev = (new.get("commentary") or [prev])[-1]
            if new != json.loads(raw):
                touched += 1
                if apply:
                    write(p, new, raw)
        print(f"{vol}: {touched} pages {'changed' if apply else 'to change (nothing written: --apply)'}")
        for kind, items in log.items():
            print(f"  {len(items):5} {kind:14} e.g. {items[0]}")
        # verse_ref_order_ok.json names comments by their number on the page
        for item in log["numbering"]:
            for k in order_ok:
                if k.startswith(f"{vol}/{item.split()[0]}.json/"):
                    print(f"  ! {k} in data/verse_ref_order_ok.json names a comment by its old number: check it")


if __name__ == "__main__":
    main(sys.argv[1:])
