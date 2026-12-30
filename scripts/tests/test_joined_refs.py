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
    "Rois 3:8", "verset 4 du chapitre 2 des Rois", "Genèse 1:99", "verset 5 du Chapitre suivant",
    "Genèse 1:20-10", "Genèse 2:1-1:5", "Dans le Lévitique, au verset 4", "Voyez aussi 5:9.",
])
def test_leave_uncertain(text):
    refs, left = Reader(text, "exodus", 1).read()
    assert not refs and left
