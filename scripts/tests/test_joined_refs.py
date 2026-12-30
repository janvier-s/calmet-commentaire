"""Printed references, numbered books and ambiguous readings."""
import pytest

from joined_refs import Reader


@pytest.mark.parametrize("text, key, chapter, verse, end", [
    ("2 Paralipomènes 31:5", "2-paralipomenon", 31, 5, None),
    ("4 Rois 1:8", "4-kings", 1, 8, None),
    ("1 Samuel 4:19", "1-kings", 4, 19, None),
    ("Néhémie 2:1", "2-esdras", 2, 1, None),
    ("Psaumes 115:18", "psalms", 115, 18, None),
    ("Gen. XVII. 14", "genesis", 17, 14, None),
    ("Chapitre 14:12-13 des Juges", "judges", 14, 12, 13),
    ("verset 3 du chapitre 5 de la Genèse", "genesis", 5, 3, None),
    ("verset 7", "exodus", 25, 7, None),
    ("Chapitre 25:7", "exodus", 25, 7, None),
])
def test_location(text, key, chapter, verse, end):
    refs, left = Reader("Voyez " + text + ".", "exodus", 25).read()
    assert left == []
    r, = refs
    assert (r["book"], r["chapter"], r["verse"], r.get("to")) == (key, chapter, verse, end)
    assert (r["at"], r["end"]) == (6, 6 + len(text))


def test_many_places():
    text = "Lévitique 1:2-5, 10-11 ; 3:8 ; 4:24. Genèse 1:31-2:3 et suivants."
    refs, left = Reader(text).read()
    assert not left
    assert [text[r["at"]:r["end"]] for r in refs] == [
        "Lévitique 1:2-5", "10-11", "3:8", "4:24", "Genèse 1:31-2:3 et suivants"]
    assert refs[-1]["following"] and refs[-1]["to_chapter"] == 2 and refs[-1]["to"] == 3


@pytest.mark.parametrize("text", [
    "Rois 3:8", "verset 4 du chapitre 2 des Rois", "Genèse 1:99", "La Genèse, verset 5 du Chapitre suivant",
    "Genèse 1:20-10", "Genèse 2:1-1:5", "Dans le Lévitique, au verset 4", "Voyez aussi 5:9.",
])
def test_leave_uncertain(text):
    refs, left = Reader(text, "exodus", 1).read()
    assert not refs and left


@pytest.mark.parametrize("text, key, chapter, verse", [
    ("seconde Épître à Timothée, Chapitre 3:8", "2-timothy", 3, 8),
    ("première aux Corinthiens, Chapitre x. 10", "1-corinthians", 10, 10),
    ("seconde Épître de saint Pierre chapitre 3 versets 5-6", "2-peter", 3, 5),
    ("I, Paral. 4:24", "1-paralipomenon", 4, 24),
    ("Chapitre 9 de la Genèse, verset 4", "genesis", 9, 4),
    ("Chapitre 20 du Livre des Nombres", "numbers", 20, None),
    ("Chapitre 3 de ces Lamentations", "lamentations", 3, None),
])
def test_explicit_book_and_verse_order(text, key, chapter, verse):
    refs, left = Reader(text, "exodus", 25).read()
    assert not left
    ref, = refs
    assert (ref["book"], ref["chapter"], ref.get("verse")) == (key, chapter, verse)
    assert text[ref["at"]:ref["end"]] == text


def test_chapter_outline_has_limits():
    from joined_refs import outlines
    notes = [{"id": str(n), "body": {"text": f"Chapitre {n}."}} for n in range(1, 6)]
    calls = [{"note": str(n), "at": n * 100} for n in range(1, 6)]
    part = {"id": "intro", "folder": "01_preface", "body": {"calls": calls}}
    book = {"notes": notes, "intro": [part], "chapters": list(range(5))}
    limits = outlines(book)
    assert len(limits) == 6 and limits["intro"] == range(100, 500)
    calls.reverse()
    assert not outlines(book)


def places(text, book="exodus", chapter=33, **more):
    refs, left = Reader(text, book, chapter, **more).read()
    return [(text[r["at"]:r["end"]], r["book"], r["chapter"], r.get("verse")) for r in refs], left


@pytest.mark.parametrize("text, expected", [
    ("Voyez le verset 25 du Chapitre précédent.", [("verset 25 du Chapitre précédent", "exodus", 32, 25)]),
    ("Au Chapitre suivant, versets 5. 6.", [("Chapitre suivant, versets 5", "exodus", 34, 5), ("6", "exodus", 34, 6)]),
    ("Voyez les versets 10 et 22 du Chapitre 8.",
     [("versets 10", "exodus", 8, 10), ("22 du Chapitre 8", "exodus", 8, 22)]),
    ("Les versets 16, 17 et 18 du Psaume 76.",
     [("versets 16", "psalms", 76, 16), ("17", "psalms", 76, 17), ("18 du Psaume 76", "psalms", 76, 18)]),
    ("Voyez infra 31:11.", [("31:11", "exodus", 31, 11)]),
    ("Chapitre iv. verset 2.", [("Chapitre iv. verset 2", "exodus", 4, 2)]),
    ("Sur le chapitre 3 de la Lettre aux Galates.", [("chapitre 3 de la Lettre aux Galates", "galatians", 3, None)]),
    ("4 Esdras 3:6.", [("4 Esdras 3:6", "4-esdras", 3, 6)]),
])
def test_relative_and_listed_places(text, expected):
    assert places(text) == (expected, [])


def test_relative_chapter_counts_from_the_comment_only():
    """After another chapter or book, "suivant" may count from that one."""
    for text in ("Voyez le chapitre 12:3 et le verset 4 du Chapitre suivant.", "Dans la Genèse, au Chapitre suivant, verset 4."):
        assert places(text)[1]


def decided(text, wording, **what):
    at = text.index(wording)
    return dict(at=at, end=at + len(wording), **what)


def test_a_reader_decides():
    text = "Ézéchiel 20:12, et au même endroit, versets 20, 21 ; Solin, chapitre 3."
    d = [decided(text, "versets 20", book="ezechiel", chapter=20, verse=20),
         decided(text, "chapitre 3", aside="other_work", why="Solin")]
    refs, left = Reader(text, "exodus", 2, decisions=d).read()
    assert [(r["chapter"], r["verse"], r["by"]) for r in refs] == [(20, 12, "name"), (20, 20, "reader"), (20, 21, "reader")]
    assert [(r["why"], r["by"], r["note"]) for r in left] == [("other_work", "reader", "Solin")]


def test_a_decision_stops_the_list_before_it():
    text = "Psaumes 6:2 ; 8:5 ; 105:20."
    refs, _ = Reader(text, decisions=[decided(text, "8:5", book="psalms", chapter=8, verse=6, why="autre numérotation")]).read()
    assert [(r["chapter"], r["verse"]) for r in refs] == [(6, 2), (8, 6), (105, 20)]
    assert refs[1]["note"]


def test_a_decision_must_name_a_real_place():
    with pytest.raises(ValueError):
        Reader("verset 99", decisions=[decided("verset 99", "verset 99", book="exodus", chapter=1, verse=99)]).read()


def test_a_numbered_paragraph_is_no_chapter():
    assert places("La langue des Hébreux.\n1. Moïse parle toujours.") == ([], [])
