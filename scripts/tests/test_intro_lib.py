"""The Vienna image of an intro page, from "intro" in volumes.json."""
import importlib.util
from pathlib import Path

INTRO = Path(__file__).resolve().parents[1] / "close_book" / "intro" / "lib.py"


def load(monkeypatch, vol):
    monkeypatch.setenv("CALMET_BOOK", vol)
    monkeypatch.syspath_prepend(str(INTRO.parent))
    spec = importlib.util.spec_from_file_location("intro_lib_" + vol, INTRO)
    lib = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(lib)
    return lib


def test_volume_comes_from_the_environment(monkeypatch):
    lib = load(monkeypatch, "02_exode")
    assert lib.OUT.endswith("data/02_exode/intro")
    assert lib.image(7) == 11


def test_image_takes_an_offset_or_ranges(monkeypatch):
    lib = load(monkeypatch, "01_genese")
    assert lib.image(8) == 14
    lib.ROW["intro"] = [[7, 20, 4], [22, 30, 6]]
    assert [lib.image(n) for n in (7, 21, 22)] == [11, None, 28]
