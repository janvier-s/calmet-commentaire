"""close_book/book.py: our page -> Vienna image, by one offset or by ranges."""
import importlib.util


from paths import SCRIPTS


def load(monkeypatch, vol):
    monkeypatch.setenv("CALMET_BOOK", vol)
    spec = importlib.util.spec_from_file_location("close_book_book", SCRIPTS / "close_book" / "book.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_offset(monkeypatch):
    assert load(monkeypatch, "18_judith").vienna(60) == 452


def test_ranges(monkeypatch):
    b = load(monkeypatch, "02_exode")
    assert b.vienna(63) == 77 and b.vienna(66) == 80
    assert b.vienna(272) is None  # printed p. 210, a leaf Vienna lacks
    got = [n for p in b.PAGES if (n := b.vienna(p)) is not None]
    assert len(got) == len(set(got)) == 509
