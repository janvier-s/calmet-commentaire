"""footnotes.apply holds a note whose Greek or Hebrew would leave the first transcription."""
import json

import pytest

import footnotes as F

PRINT = "Ἀπὸ τοῦ ἀρχῆς."


@pytest.mark.parametrize("old, new, printed, allowed", [
    ("Basil. λόγος.", "Saint Basile, λόγος.", "", True),                # the Greek is untouched
    ("λογος.", "λόγος.", "", True),                                     # accents only
    ("Orig. περὶ ἀρχῶν.", "Origène, Des principes.", "", True),         # a short title in French
    ("ἄλλος.", PRINT, PRINT, True),                                     # back to what is printed
    ("καὶ ἐγένετο.", "καὶ ἐγενήθη.", "καὶ ἐγένετο.", False),           # other wording
    ("Voyez.", "Voyez λόγος.", "Voyez.", False),                        # Greek from nowhere
    ("שלה", "שילה", "שלה", False),
])
def test_script_from_print(old, new, printed, allowed):
    assert F.script_from_print(old, new, printed) is allowed


def test_apply_holds(tmp_path, monkeypatch, capsys):
    vol = tmp_path / "v"
    for sub, text in (("normalized", "καὶ ἐγένετο."), ("raw_json/commentaire", "καὶ ἐγένετο.")):
        (vol / sub).mkdir(parents=True)
        (vol / sub / "page_0001.json").write_text(json.dumps({"footnotes": [{"marker": "(a)", "text": text}]}))
    (tmp_path / "v.json").write_text(json.dumps({"notes": [dict(
        id="0001(a)", page="page_0001", marker="(a)", text="καὶ ἐγένετο.", proposed="καὶ ἐγενήθη.", why=[], flags=[])]}))
    monkeypatch.setattr(F, "DATA", tmp_path)
    monkeypatch.setattr(F, "OUT_DIR", tmp_path)
    F.apply("v", 1, 1)
    assert "1 held" in capsys.readouterr().out
    assert "ἐγένετο" in (vol / "normalized" / "page_0001.json").read_text()
