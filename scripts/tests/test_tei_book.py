"""Read the TEI back independently, including both readings of every choice."""
from collections import Counter
import copy
import xml.etree.ElementTree as ET

import pytest

import join_book as jb
import tei_book as tei
from joined_errata import place
from paths import DATA, load
from test_join_book import FINISHED, made

XML_ID = "{http://www.w3.org/XML/1998/namespace}id"
XML_LANG = "{http://www.w3.org/XML/1998/namespace}lang"
T = "{" + tei.NS + "}"


@pytest.mark.parametrize("key", FINISHED)
def test_complete_tei(key):
    _, book = made(key)
    xml = tei.make(book)
    assert tei.verify(book, xml) > 0
    root = ET.fromstring(xml)
    assert root.tag == T + "TEI" and root.get(XML_LANG) == "fr"
    ids = [e.get(XML_ID) for e in root.iter() if XML_ID in e.attrib]
    assert len(set(ids)) == len(ids)
    set_ids = set(ids)
    # A page holding only verses breaks in the verse text, ahead of the commentary before it: each stream is in order.
    order = [p["id"] for p in book["pages"]]
    breaks = [p.get(XML_ID) for p in root.iter(T + "pb")]
    assert sorted(breaks) == sorted(order)
    in_verses = {p.get(XML_ID) for v in root.iter(T + "ab") if v.get("type") == "verse" for p in v.iter(T + "pb")}
    for stream in (in_verses, set(order) - in_verses):
        assert [b for b in breaks if b in stream] == [o for o in order if o in stream]
    expected = [x["id"] for c in book["chapters"] for x in c["verses"] + c["comments"]]
    assert [x.get(XML_ID) for x in root.iter() if x.get("type") in ("verse", "comment")] == expected
    assert [n.get(XML_ID) for n in root.iter(T + "note")] == [n["id"] for n in book["notes"]]
    for source_note, node in zip(book["notes"], root.iter(T + "note")):
        if "editorial_target" in source_note:
            assert node.get("anchored") == "false"
            assert node.get("target") == "#" + source_note["editorial_target"]
    for e in root.iter():
        for attr in ("target", "corresp"):
            if attr in e.attrib:
                assert e.get(attr).removeprefix("#") in set_ids
    refs = [r for _, _, f in jb.fields(book) for r in f.get("refs", [])]
    assert [e.get("cRef") for e in root.iter(T + "ref") if e.get("type") == "bible"] == [tei.cite(r) for r in refs]
    assert {e.get(XML_LANG) for e in root.iter()} >= {"fr", "la", "grc", "he"}
    assert any(e.get("rend") == "italic" for e in root.iter(T + "hi"))

    def read(e, name):
        return "".join(e.find(T + name).itertext())

    fields = [f for _, _, f in jb.fields(book)]
    read_as = copy.deepcopy(root)
    for choice in read_as.iter(T + "choice"):
        choice.remove(choice.find(T + "sic"))
    latin = ["".join(e.itertext()) for e in read_as.iter(T + "foreign") if e.get(XML_LANG) == "la"]
    marked = [tei.visible(f["text"][x["at"]:x["end"]]) for f in fields for x in f.get("languages", []) if x["lang"] == "la"]
    assert Counter("".join(latin).split()) == Counter("".join(marked).split())
    comments = {c["id"]: c["commentary"] for ch in book["chapters"] for c in ch["comments"]}
    for div in root.iter(T + "div"):
        if div.get("type") == "comment":
            f = comments[div.get(XML_ID)]
            assert len(div.findall(T + "p")) == (len(f.get("paragraphs", [0])) if f else 0)
    assert len(list(root.iter(T + "lb"))) == sum(len(f.get("lines", [])) for f in fields)

    pairs = Counter((read(c, "sic"), read(c, "corr")) for c in root.iter(T + "choice"))
    source = Counter()
    for vol in book["volumes"]:
        path = DATA / vol / "errata.json"
        if path.exists():
            source.update((tei.visible(e["printed"]), tei.visible(e["text"])) for e in load(path))
    assert not book["unplaced"]
    assert pairs == source


def test_errata_need_a_unique_reading_in_the_named_field():
    f = {"text": "Il dit, il dit."}
    e = dict(page=8, field="verses[0].french", printed="dis", text="dit")
    src = {("vol", 8, e["field"]): (f, 0, len(f["text"]))}
    assert place(src, "vol", e) == "2 matches"
    assert place(src, "vol", dict(e, page=9))
    assert "errata" not in f


def test_lost_text_fails_verification():
    _, book = made("judith")
    with pytest.raises(ValueError, match="differ"):
        tei.verify(book, tei.make(book).replace(b"Jadason", b"", 1))


def test_page_of_verses_only():
    book = {"book": "Exode", "id": "exodus", "volumes": ["02_exode"], "intro": [], "title": None,
            "pages": [{"id": "exodus.p1", "page": 1, "part": None}], "end": [], "notes": [],
            "chapters": [{"chapter": 1, "id": "exodus.1", "title": None, "intro": None, "argument": None,
                          "summary": None, "comments": [], "verses": [{"id": "exodus.1.1", "verse": 1,
                          "parts": [{"latin": {"page_id": "exodus.p1", "text": "Hæc"},
                                     "french": {"page_id": "exodus.p1", "text": "Voici"}, "annotations": None}]}]}]}
    assert tei.verify(book, tei.make(book)) == 2
