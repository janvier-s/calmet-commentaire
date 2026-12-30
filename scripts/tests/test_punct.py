"""close_book/punct.py: marks after italics and note calls belong to the word before them."""
import importlib.util
import sys

from paths import SCRIPTS


def load(monkeypatch):
    monkeypatch.setenv("CALMET_BOOK", "18_judith")
    monkeypatch.delitem(sys.modules, "book", raising=False)
    spec = importlib.util.spec_from_file_location("close_book_punct", SCRIPTS / "close_book" / "punct.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    sys.modules.pop("book", None)
    return m


def test_comma_after_italics(monkeypatch):
    got = load(monkeypatch).text_words("ou, _un mâle parfait_, sans aucun _salut_ ; ici")
    assert [(w, p) for w, p, _ in got] == [("ou", ","), ("un", ""), ("mâle", ""), ("parfait", ","),
                                           ("sans", ""), ("aucun", ""), ("salut", ";"), ("ici", "")]
