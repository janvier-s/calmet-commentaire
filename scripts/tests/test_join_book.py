"""The joined book holds every word of its pages, once and in order."""
import copy
import functools
import re

import pytest

import join_book as jb
from paths import BOOKS, DATA

FINISHED = ["genesis", "exodus", "leviticus", "numbers", "deuteronomy", "josue", "judith", "esther"]


@functools.lru_cache(None)
def made(key):
    if not (DATA / BOOKS[key]["studium"][0] / "normalized").is_dir():
        pytest.skip("no data")
    book_pages = jb.read(key)
    return book_pages, jb.build(key, book_pages)


def pieces(field):
    """[(page, text)]: the FIELD taken apart again at its turns, as the pages have it. On purpose not made from
    join_book's own code: only what the turns say."""
    if not field:
        return []
    out, text = [], field["text"]
    for t in reversed(field.get("turns", [])):
        assert text[:t["at"]].endswith(t["glue"])
        out.append((t["page"], t["cut"][1] + text[t["at"]:]))
        text = text[:t["at"] - len(t["glue"])] + t["cut"][0]
    return [(field["page"], text)] + out[::-1]


def said(book_pages, get):
    """[(page, text)] of the pages' texts that `get` gives, empty ones left out."""
    return [(page, t.strip()) for _, page, _, part, d in book_pages for t in get(d, part) if t and t.strip()]


def of(section, field):
    return lambda d, part: [] if part else [e[field] for e in d[section]]


def whole(field):
    return lambda d, part: [] if part else [d.get(field)]


@pytest.mark.parametrize("key", FINISHED)
def test_nothing_lost_doubled_or_moved(key):
    """Each kind of text, taken apart at the page turns, is that of the pages: same words, same order, same page."""
    book_pages, book = made(key)
    comments = [c for ch in book["chapters"] for c in ch["comments"]]
    parts = [p for ch in book["chapters"] for v in ch["verses"] for p in v["parts"]]
    flat = lambda fields: [x for f in fields for x in pieces(f)]
    for field, name in (("latin_quote", "latin"), ("french_translation", "translation"), ("french_commentary", "commentary")):
        assert flat(c[name] for c in comments) == said(book_pages, of("commentary", field))
    for name in ("latin", "french", "annotations"):
        # a verse the print gives twice keeps its two texts under the one verse
        assert flat(p[name] for p in parts) == said(book_pages, of("verses", name))
    assert [p["page"] for p in parts] == sorted(p["page"] for p in parts)
    for name in ("summary", "intro", "argument"):
        assert flat(ch[name] for ch in book["chapters"]) == said(book_pages, whole(f"chapter_{name}"))
    assert flat(n["body"] for n in book["notes"]) == said(book_pages, lambda d, part: [f["text"] for f in d.get("footnotes") or []])
    assert flat(x.get("body") for x in book["intro"]) == said(book_pages, lambda d, part: [d.get("body_text")] if part else [])
    entries = [e for x in book["intro"] for e in x.get("entries", [])]
    assert [(e["page"], e["year"], e["text"]["text"]) for e in entries] \
        == [(page, e["year"], e["text"]) for _, page, _, _, d in book_pages for e in d.get("entries") or []]
    assert [t["text"] for x in book["intro"] for t in x["titles"]] \
        == [t for *_, part, d in book_pages if part for t in (d.get("section_title"), d.get("title"), d.get("subtitle")) if t]
    titles = [t for _, t in said(book_pages, whole("chapter_title"))]
    assert "\n".join(filter(None, (ch["title"] for ch in book["chapters"]))) == "\n".join(titles)
    assert (book["title"] or "") == "\n".join(t for _, t in said(book_pages, whole("book_title")))
    assert [(e["page"], e["text"]) for e in book["end"]] == said(book_pages, whole("book_end_marker"))


@pytest.mark.parametrize("key", FINISHED)
def test_the_words_are_the_pages_words(key):
    """The same said in words: only a word cut at a turn, or a piece of one set twice, may differ."""
    book_pages, book = made(key)
    words = lambda t: re.findall(r"\w+", t.replace("_", " "))
    skip = {"id", "tags", "titles"}

    def texts(o):
        if isinstance(o, dict):
            return [t for k, v in o.items() if k not in skip for t in texts(v)]
        if isinstance(o, list):
            return [t for v in o for t in texts(v)]
        return [o] if isinstance(o, str) else []
    pages_words = sum(len(words(t)) for *_, d in book_pages for k, v in d.items() for t in texts(v)
                      if k not in ("section_title", "title", "subtitle", *jb.DECISIONS))
    pages_words -= sum(len(words(str(b["verse_ref"]))) for *_, d in book_pages for b in d.get("commentary") or []
                       if isinstance(b["verse_ref"], str))
    fields = list(jb.fields(book))
    joined = sum(len(words(f["text"])) for *_, f in fields)
    joined += sum(len(words(n["marker"])) for n in book["notes"])
    joined += sum(len(words(t["text"])) for t in book["end"]) + len(words(book["title"] or ""))
    joined += sum(len(words(c["title"] or "")) for c in book["chapters"])
    joined += sum(len(words(e["year"] or "")) for x in book["intro"] for e in x.get("entries", []))
    listed = sum(t["join"] in ("word", "repeat") for *_, f in fields for t in f.get("turns", []))
    assert pages_words - joined == listed


@pytest.mark.parametrize("key", FINISHED)
def test_ids_are_unique_and_stay(key):
    book_pages, book = made(key)
    ids = [book["id"]] + [x["id"] for x in book["intro"] + book["notes"] + book["pages"] + book["chapters"]]
    ids += [x["id"] for c in book["chapters"] for x in c["verses"] + c["comments"]]
    assert len(set(ids)) == len(ids)
    assert all(re.fullmatch(r"[a-z][\w.-]*", i) for i in ids)       # good as xml:id too
    assert jb.build(key) == book                                    # read again: the same file


def test_long_s_and_s_call_different_notes():
    notes = {("i4", "(ſ)"): "i4.ſ", ("i4", "(s)"): "i4.s"}
    field = jb.Joiner(None, notes).field([("i4", 4, "mort^{(ſ)}. Saint^{(s)}.")])
    assert [call["note"] for call in field["calls"]] == ["i4.ſ", "i4.s"]


@pytest.mark.parametrize("key", FINISHED)
def test_calls_lead_to_notes_of_their_page(key):
    _, book = made(key)
    notes = {n["id"]: n for n in book["notes"]}
    for _, _, f in jb.fields(book):
        for c in f.get("calls", []):
            n = notes[c["note"]]
            page = [f["page"]] + [t["page"] for t in f.get("turns", []) if t["at"] <= c["at"]]
            assert f["text"].startswith("^{" + n["marker"] + "}", c["at"]) and n["page"] == page[-1]


VOCAB = jb.Vocabulary(["corrupta concupiscence concupiscence Jésus-Christ, au-dessus ; cérémonies largeur largeur"])


@pytest.mark.parametrize("tail, head, text, join", [
    ("les cor-", "rupta ?", "les corrupta ?", "word"),
    ("_cor-_", "_rupta est._", "_corrupta est._", "word"),
    ("_cor_-", "_rupta_ est.", "_corrupta_ est.", "word"),
    ("_cor-_", "rupta est.", "_cor_rupta est.", "word"),
    ("AD ADOLENDUM THY-", "MIAMA.", "AD ADOLENDUM THYMIAMA.", "word"),
    ("que Jésus-", "Christ nous", "que Jésus-Christ nous", "hyphen"),
    ("le Grand-", "Prêtre", "le Grand-Prêtre", "hyphen"),
    ("il est au-", "dessus", "il est au-dessus", "hyphen"),
    ("la con-", "concupiscence vous", "la concupiscence vous", "repeat"),
    ("les cérémonies", "nies du sacrifice", "les cérémonies du sacrifice", "repeat"),
    ("il est", "est-il vrai", "il est est-il vrai", "space"),       # a whole word twice: not ours to settle
    ("Il vint", "à lui.", "Il vint à lui.", "space"),
    ("Il vint", ", dit-il", "Il vint, dit-il", "space"),
    ("Voyez le verset 37.", "il traduit", "Voyez le verset 37. il traduit", "space"),
    ("Il vint.^{(c)}", "Saint Jérôme", "Il vint.^{(c)} Saint Jérôme", "sentence"),
    ("Il vint.", "2°. Il vit", "Il vint.\n2°. Il vit", "paragraph"),
])
def test_page_turns(tail, head, text, join):
    f = jb.Joiner(VOCAB, {}).field([("x.p1", 1, tail), ("x.p2", 2, None), ("x.p3", 3, head)])
    assert (f["text"], f["turns"][0]["join"]) == (text, join)
    assert pieces(f) == [(1, tail), (3, head)]


def block(latin=None, translation=None, commentary=None, ref=3, chapter=1):
    return {"latin_quote": latin, "french_translation": translation, "french_commentary": commentary, "verse_ref": ref, "chapter": chapter}


@pytest.mark.parametrize("last, new, first, goes_on", [
    (block("L.", "T.", "C, et"), block(commentary="suite."), True, True),
    (block("L.", "T.", "C."), block(commentary="Une phrase."), True, True),              # same verse, no lemma
    (block("L.", "T.", "Fini."), block(commentary="Une phrase.", ref=0), True, False),      # a comment on the chapter
    (block("L.", "T.", "C, et"), block(commentary="suite.", ref=9), True, True),         # mid-sentence, whatever its ref
    (block("L.", "T.", "C."), block(commentary="FACIES QUOQUE ALTARE. Vous"), True, False),
    (block("L.", "T.", "C."), block(commentary="Voyez."), False, False),                 # not at a page turn
    (block("AD THY-"), block("MIAMA.", "T.", "C."), True, True),
    (block("SEX ANNIS. AN-", ref="10-11"), block("NO.", "T.", "C.", ref=11), True, True),
    (block("SABA."), block("SEBA.", ref=4), True, False),
    (block("L.", "Il vint,"), block(translation="et vit.", commentary="C."), True, True),
    (block("L."), block(translation="Il vint.", commentary="C."), True, True),
    (block("L.", "T.", "C."), block("L2.", "T.", "C."), True, False),
])
def test_which_blocks_go_on(last, new, first, goes_on):
    assert jb.goes_on([last], new, first) is goes_on


def test_a_lost_word_is_seen():
    """The check above does fail when it should."""
    book_pages, _ = made("leviticus")
    pages2 = copy.deepcopy(book_pages)
    c = next(c for *_, part, d in pages2 if not part for c in d["commentary"] if c["french_commentary"])
    c["french_commentary"] = c["french_commentary"].rsplit(" ", 1)[0]
    book = jb.build("leviticus", pages2)
    got = [x for ch in book["chapters"] for c in ch["comments"] for x in pieces(c["commentary"])]
    assert got != said(book_pages, of("commentary", "french_commentary"))


@pytest.mark.parametrize("key", FINISHED)
def test_italics_balance_after_page_turns_and_notes_have_links(key):
    _, book = made(key)
    called = set()
    for holder, name, f in jb.fields(book):
        assert f["text"].count("_") % 2 == 0, (holder, name)
        for call in f.get("calls", []):
            assert f["text"][call["at"]:call["end"]] == "^{" + call["marker"] + "}"
            called.add(call["note"])
    for note in book["notes"]:
        assert (note["id"] in called) == note["called"]
        assert note["called"] != ("editorial_target" in note), note["id"]


def test_printed_and_editorial_links():
    _, book = made("genesis")
    notes = {n["id"]: n for n in book["notes"]}
    assert notes["genesis.p481.f"]["called"]
    assert notes["genesis.p716.c"]["editorial_target"] == "genesis.31.27.c1"
    assert not notes["genesis.p716.c"]["called"]


def test_website_ampersand_after_z():
    import calmet
    made("exodus")
    result = calmet.notes("exodus", 12, 1, 999)
    assert any(n["key"] == "page_0186-amp" for n in result["footnotes"])


def test_review_shows_the_page_after_a_turn(tmp_path):
    import csv
    field = {"page_id": "x.p1", "text": "Sur le chapitre 7", "turns": [{"page_id": "x.p2", "at": 7}],
             "unresolved": [{"at": 7, "end": 17, "why": "no_book"}]}
    path = tmp_path / "refs.csv"
    jb.review_refs({"intro": [], "chapters": [], "notes": [{"id": "x", "body": field}]}, path)
    with path.open(encoding="utf-8") as f:
        row, = csv.DictReader(f)
    assert (row["page_id"], row["wording"], row["reason"]) == ("x.p2", "chapitre 7", "no_book")


@pytest.mark.parametrize("key", FINISHED)
def test_layout_and_languages(key):
    """Paragraphs and lines take every line break, once; what is marked is there, in order; readers have settled all."""
    _, book = made(key)
    notes = {n["id"] for n in book["notes"]}
    for holder, name, f in jb.fields(book):
        text, cuts, lines = f["text"], f.get("paragraphs", []), f.get("lines", [])
        assert sorted([p["at"] - 1 for p in cuts[1:]] + lines) == [i for i, c in enumerate(text) if c == "\n"]
        if cuts:
            assert holder not in notes
            assert "\n".join(text[p["at"]:p["end"]] for p in cuts) == text
        for x in f.get("languages", []):
            said = text[x["at"]:x["end"]]
            assert said and said == said.strip() and (x["lang"] != "la" or name != "latin")
    assert not book["unplaced_decisions"]
    assert not [r for _, _, f in jb.fields(book) for r in f.get("unresolved", []) if jb.is_open(r)]
    assert not [f for _, _, f in jb.fields(book) if "unsure" in f]
    for c in (c for ch in book["chapters"] for c in ch["comments"]):
        ref, r = c["verse_ref"], c["verse_range"]
        assert ref == r["from"] == r["to"] if isinstance(ref, int) else ref == f"{r['from']}-{r['to']}" and r["from"] < r["to"]


def test_a_decision_whose_words_are_gone_is_reported():
    book = {"unplaced_decisions": []}
    d = {"language_decisions": [dict(field="footnotes[0].text", text="et fons", lang="la")]}
    places = {("x.p1", "footnotes[0].text"): ({"text": "et fons, et fons"}, 0, 16)}
    assert jb.decisions(book, [("x.p1", 1, "x", None, d)], places, "language_decisions") == {}
    assert book["unplaced_decisions"][0]["reason"] == "2 matches"
