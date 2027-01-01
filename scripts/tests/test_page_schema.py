"""The page files' schema: the finished books keep to it, and migrate_pages.py brings a page to it without
touching a word."""
import copy
import json
import re

import pytest

import check_pages as cp
import migrate_pages as mp
from paths import DATA

FINISHED = ["01_genese", "02_exode", "03_levitique", "04_nombres", "05_deuteronome", "06_josue", "18_judith", "19_esther"]


@pytest.mark.parametrize("volume", FINISHED)
def test_finished_books_keep_to_the_schema(volume):
    if not (DATA / volume / "normalized").is_dir():
        pytest.skip("no data")
    assert cp.check(volume) == []


def good():
    return {"book_title": None, "chapter_number": 3, "chapter_summary": None, "chapter_intro": None,
            "verses": [{"verse_number": 1, "chapter": 3, "latin": "In", "french": "Au", "annotations": None}],
            "commentary": [{"commentary_id": 1, "verse_ref": "1-2", "chapter": 3, "latin_quote": "IN", "french_translation": "Au",
                            "french_commentary": "Il dit. ^{(a)}"}],
            "footnotes": [{"marker": "(a)", "text": "Genèse 1:1.", "tags": ["verse"]}], "book_end_marker": None}


@pytest.mark.parametrize("change", [
    lambda d: d["commentary"][0].update(verse_ref="14"),
    lambda d: d["commentary"][0].update(verse_ref=None),
    lambda d: d["commentary"][0].update(verse_ref=True),
    lambda d: d["commentary"][0].update(commentary_id=2),
    lambda d: d["commentary"][0].update(latin_quote=""),
    lambda d: d["commentary"][0].update(latin_quote=None, french_translation=None, french_commentary=None),
    lambda d: d["verses"][0].pop("annotations"),
    lambda d: d["verses"][0].update(verse_ref="Genèse 3:1"),
    lambda d: d["verses"][0].update(latin="In\tprincipio"),
    lambda d: d["verses"][0].update(french="tuni\u200bque"),
    lambda d: d.pop("chapter_number"),
    lambda d: d.update(chapter_preface="Avant."),
    lambda d: d["footnotes"].append(dict(d["footnotes"][0])),
    lambda d: d["footnotes"][0].update(marker="a"),
    lambda d: d["footnotes"][0].update(tags=["unknown"]),
])
def test_what_the_schema_refuses(change):
    d = good()
    assert cp.problems(d) == []
    change(d)
    assert cp.problems(d)


def test_intro_pages():
    prose = {"section_title": "PRÉFACE", "body_text": "Tous ceux", "footnotes": [{"marker": "(a)", "text": "Le P."}]}
    table = {"title": "TABLE", "subtitle": None, "entries": [{"year": "2369", "text": "Mort."}, {"year": None, "text": "Id."}]}
    assert cp.problems(prose, "intro") == cp.problems(table, "intro") == []
    assert cp.problems(dict(prose, body_text=""), "intro")
    assert cp.problems(dict(table, entries=[{"year": 2369, "text": "Mort."}]), "intro")


def test_validate_refuses_a_schema_it_cannot_read():
    with pytest.raises(ValueError):
        cp.validate("x", {"maxLength": 3}, {})


def migrated(page, prev=None):
    log = []
    return mp.migrate(copy.deepcopy(page), prev, "Genèse", lambda kind, what: log.append(kind)), log


def test_migrate_brings_a_page_to_the_schema():
    d = good()
    d["chapter_title"] = ""
    d["verses"][0].update(verse_number="1", verse_ref="Genèse 3:1", french="Au\tcommencement")
    del d["verses"][0]["annotations"], d["chapter_intro"]
    c = d["commentary"][0]
    d["commentary"] = [dict(c, verse_ref=None, latin_quote="", french_translation=None, french_commentary="vé. ^{1°}. Oui"),
                       dict(c, latin_quote=None, french_translation="", french_commentary=None),
                       dict(c, verse_ref="5"), dict(c, commentary_id=1, french_commentary="Ici ; oui.")]
    d["chapter_preface"] = "Ici, oui."
    prev = {"chapter": 3, "verse_ref": 4, "french_commentary": "trou-"}
    new, log = migrated(d, prev)
    assert cp.problems(new) == []
    assert set(log) == {"ref_type", "ref_missing", "missing", "blank", "empty_comment", "numbering", "verse_ref_key",
                        "preface_copy", "invisible", "superscript"}
    assert [x["verse_ref"] for x in new["commentary"]] == [4, 5, "1-2"]
    assert new["commentary"][0]["french_commentary"] == "vé. 1°. Oui"
    assert list(new)[3:5] == ["chapter_intro", "verses"] or list(new).index("chapter_intro") == list(new).index("chapter_summary") + 1
    assert migrated(new, prev) == (new, [])                     # nothing more on a second run


def test_migrate_leaves_what_needs_a_reader():
    d = good()
    d["commentary"][0]["verse_ref"] = None                      # a note of its own: whose verse?
    d["verses"][0]["verse_ref"] = "Genèse 4:9"                  # says otherwise than its number
    d["chapter_preface"] = "Des mots qui ne sont qu'ici."
    new, log = migrated(d, {"chapter": 3, "verse_ref": 4, "french_commentary": "Fin."})
    assert new == d and log == []
    assert cp.problems(new)


def test_migrate_keeps_every_word_of_a_real_page():
    p = DATA / "04_nombres" / "normalized"
    if not p.is_dir():
        pytest.skip("no data")
    for f in sorted(p.glob("page_*.json"))[:40]:
        old = json.loads(f.read_text(encoding="utf-8"))
        texts = lambda d: re.findall(r"\w+", " ".join(str(e.get(k) or "") for s in ("verses", "commentary", "footnotes") for e in d[s]
                                                     for k in ("latin", "french", "annotations", *mp.TEXTS, "marker", "text")))
        assert texts(migrated(old)[0]) == texts(old)


def test_migrate_puts_the_end_of_a_quotation_back_in_the_comment():
    """Exodus 198, Judith 80: the comment's quotation goes on overleaf, typed as a translation."""
    d = good()
    c = d["commentary"][0]
    c.update(verse_ref=38, latin_quote=None, french_translation="de richesses.", french_commentary="L'Hébreu.")
    prev = {"chapter": 3, "verse_ref": 38, "french_commentary": "_Un grand mélange, et beaucoup"}
    new, log = migrated(d, prev)
    assert log == ["comment_field"]
    assert new["commentary"][0]["french_commentary"] == "de richesses._ L'Hébreu."
    assert new["commentary"][0]["french_translation"] is None
    assert migrated(d, dict(prev, french_commentary="_Mes serviteurs vont te_"))[0]["commentary"][0]["french_commentary"] \
        == "_de richesses._ L'Hébreu."
    for before in ("Une phrase finie.", None):                  # a translation in its right place
        assert migrated(d, dict(prev, french_commentary=before)) == (d, [])


def test_editorial_note_link_must_point_to_a_comment_on_the_page():
    d = good()
    d["commentary"][0]["french_commentary"] = "Il dit."
    d["footnotes"][0]["editorial_commentary_id"] = 1
    assert cp.problems(d) == []
    d["footnotes"][0]["editorial_commentary_id"] = 2
    assert cp.problems(d)


def test_an_erratum_that_the_page_no_longer_has_is_found():
    pages = {3: good()}
    kept = {"page": 3, "field": "commentary[0].french_commentary", "text": "Il dit."}
    assert cp.lost_errata(pages, [kept]) == []
    lost = dict(kept, text="Il a dit.")
    assert cp.lost_errata(pages, [lost]) == [lost]
    assert cp.lost_errata(pages, [dict(lost, page=9)]) == []  # not a page of the text: the intro's own


def test_a_verse_copied_onto_a_second_page_is_listed():
    first = good()
    first["verses"][0]["latin"] = "Idcirco dicitur in proverbio : Venite in Hesebon."
    half = copy.deepcopy(first)
    half["verses"][0]["latin"] = "aedificetur et construatur civitas Sehon."
    assert cp.copied_verses({3: first, 4: half}) == []  # a verse cut at the page turn
    assert cp.copied_verses({3: first, 4: copy.deepcopy(first)}) == [(4, 3, 3, 1)]


def test_a_phrase_doubled_in_a_comment_is_listed():
    page = good()
    once = "les environs de Jéricho, les montagnes du Midi du pays"
    page["commentary"][0]["french_commentary"] = once
    assert cp.doubled_phrases({3: page}) == []
    page["commentary"][0]["french_commentary"] = f"{once} ; par exemple, {once}."
    assert [p for p, _ in cp.doubled_phrases({3: page})] == [3]
