"""absent.py finds a line skipped between two like phrases, though its words occur elsewhere."""
import re
from pathlib import Path

SRC = (Path(__file__).parent.parent / "close_book" / "absent.py").read_text(encoding="utf-8")


def load():
    ns = {}
    for name in ("G", "runs", "skipped"):
        m = re.search(rf"^def {name}\(.*?(?=^\S|\Z)", SRC, re.S | re.M)
        exec(m[0], ns)
    return ns["skipped"]


def words(text, page):
    return [(w, w, page) for w in text.split()]


def test_skip_is_found_and_whole_text_is_not():
    skipped = load()
    full = "sur autel de gazons qui etait au milieu des douze autels et le reste fut mis dans des vases sur autel de gazons qui representait dieu"
    ours = "sur autel de gazons qui representait dieu"
    # the same words, far away in the book
    away = words("qui etait au milieu des douze autels et le reste fut mis dans des vases sur autel", 90)
    out = skipped(words(ours, 2) + away, words(full, 12), lambda p: p + 10, [2])
    assert len(out) == 1 and "milieu des douze" in out[0][2]
    assert skipped(words(full, 2), words(full, 12), lambda p: p + 10, [2]) == []
