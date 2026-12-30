"""Paragraphs, lines of verse and Latin in the French text."""
import pytest

from joined_marks import Reader, SCRIPT, layout


@pytest.fixture(scope="module")
def reader():
    return Reader(["Il les mit dans les canaux, et le Seigneur dit à Moïse : Voilà les ordonnances que vous proposerez au peuple.",
                   "On ne sait pas bien où était cette ville. Les Septante traduisent ainsi, et la Vulgate lit autrement."] * 400)


def said(found, text):
    return [text[a:b] for a, b, by in found if by]


def test_paragraphs_and_lines():
    text = "Horace :\n_Quin corpus onustum_\n_Hesternis vitiis_.\nD'autres _croient\nque_ non."
    paragraphs, lines = layout(text)
    assert [text[p["at"]:p["end"]] for p in paragraphs] == [
        "Horace :", "_Quin corpus onustum_\n_Hesternis vitiis_.", "D'autres _croient\nque_ non."]
    assert [text[i - 3:i] for i in lines] == ["um_", "ent"]
    assert layout("Rivet ;\nMunster", note=True) == ([], [7])
    assert layout("Un seul.") == ([], [])


@pytest.mark.parametrize("text, expected", [
    ("On lit : _Posuit eas in canalibus_ : Il les mit dans les canaux.", ["Posuit eas in canalibus"]),
    ("_Il les mit dans les canaux._", []),
    ("_Deus dixit ad Moysen : Il dit au peuple les ordonnances._", ["Deus dixit ad Moysen"]),
    ("Le terme _peccatum_ et le nom _Asaph_, ou _Baal-Gad_.", ["peccatum"]),
])
def test_latin_in_italics(reader, text, expected):
    assert said(reader.italics(text), text) == expected


def test_a_note(reader):
    text = "Exode 8:6. Extendit Aaron manum super aquas, et ascenderunt ranæ. Voyez Cornman, in Templo naturæ, page 289."
    assert said(reader.sentences(text), text) == ["Extendit Aaron manum super aquas, et ascenderunt ranæ"]


def test_doubt_is_left_to_a_reader(reader):
    text = "_Marianus Scotus_"
    assert [by for *_, by in reader.italics(text)] == [None]


def test_a_phrase_in_one_script():
    assert [(m.lastgroup, m.group()) for m in SCRIPT.finditer("לו ei, Ἐν ἀναγκασμῷ, in coactione")] == [("he", "לו"), ("grc", "Ἐν ἀναγκασμῷ")]
