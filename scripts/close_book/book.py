"""Which volume the closing scripts work on, and where its Vienna pages are.

    CALMET_BOOK=18_judith python3 close_book/book.py offset    find the Vienna folder's page offset
    CALMET_BOOK=18_judith python3 close_book/book.py check     pages where that offset does not hold

The volume comes from CALMET_BOOK; its Vienna folder and offset (image = our page + offset) from volumes.json.
Where the folder repeats or skips leaves, "ranges" replaces "offset": [first page, last page, offset], our page
numbers; a page in no range has no Vienna image.
"""
import collections
import json
import os
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from paths import DATA, SCRIPTS, pages  # noqa: E402

ONB = Path(os.environ.get("CALMET_ONB") or "/Volumes/muzik4djay/commentary/archive/calmet_onb")
TABLE = Path(__file__).with_name("volumes.json")
VOL = os.environ.get("CALMET_BOOK") or sys.exit("set CALMET_BOOK to a volume folder, e.g. 01_genese")
ENTRY = json.loads(TABLE.read_text()).get(VOL) or sys.exit(f"add {VOL} to {TABLE}: {{\"onb\": folder, \"offset\": n}}")
FOLDER, OFFSET = ENTRY["onb"], ENTRY.get("offset")
RANGES = ENTRY.get("ranges")
OCR = SCRIPTS / "cache" / "onb_ocr" / FOLDER
PAGES = {int(p.stem[-4:]): p for p in pages(VOL)}


def page(p):
    return json.loads(PAGES[p].read_text(encoding="utf-8"))


def vienna(p):
    """The Vienna image number of our page, or None where the folder lacks it."""
    if RANGES is not None:
        return next((p + o for a, b, o in RANGES if a <= p <= b), None)
    if OFFSET is None:
        sys.exit("no offset yet: run book.py offset and put it in volumes.json")
    return p + OFFSET


def image(n):
    return ONB / FOLDER / f"page_{n:04d}.jpg"


def ocr_file(n):
    return OCR / f"page_{n:04d}.json"


def ocr_files():
    """This volume's OCR pages, in order: a Vienna folder can hold several books."""
    return [f for p in sorted(PAGES) if (n := vienna(p)) is not None and (f := ocr_file(n)).exists()]


def words(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if not unicodedata.combining(c))
    return {w for w in re.findall(r"[a-z]{6,}", s)}


def _ocr_words():
    out = {}
    for f in OCR.glob("page_*.json"):
        d = json.loads(f.read_text())
        out[int(f.stem[-4:])] = words(" ".join(w["t"] for l in d["lines"] for w in l["words"]))
    return out


def _offsets():
    """{our page: (offset of the best matching image, share of the page's words found)}."""
    ocr, out = _ocr_words(), {}
    for p in PAGES:
        d = page(p)
        d.pop("footnotes", None)
        ours = words(json.dumps(d, ensure_ascii=False))
        if len(ours) < 30:
            continue
        n, hit = max(((n, len(ours & w)) for n, w in ocr.items()), key=lambda x: x[1], default=(0, 0))
        out[p] = (n - p, hit / len(ours))
    return out


if __name__ == "__main__":
    found = _offsets()
    if sys.argv[1:] == ["offset"]:
        c = collections.Counter(o for o, share in found.values() if share > .4)
        print("offset: pages", c.most_common(5), "of", len(found))
    elif sys.argv[1:] == ["check"]:
        bad = [(p, o, round(s, 2)) for p, (o, s) in found.items() if (n := vienna(p)) is None or o != n - p or s < .4]
        print(len(found), "pages checked,", len(bad), "to look at (page, offset found, share):", bad[:80])
    else:
        sys.exit(__doc__)
