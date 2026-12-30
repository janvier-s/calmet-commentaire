"""List words of the French verses that lean in the print but are not in italics in our text.

ocr_gaps.py misses short supplied words ("ceci", "d'or"). This measures the slant of every word of three
letters or more. Look at each word listed on the scan: many are roman ("vos", "vous" lean by their shape) or
belong to the Latin column. Verses printed below the first COMMENTAIRE of a page are not measured; those
pages are listed at the end and have to be looked at.

    CALMET_BOOK=03_levitique uv run --no-project --with pillow --with numpy python close_book/verse_italics.py 33-358
"""
import json
import re
import sys
import unicodedata
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
import book as b

LEAN = 0.18  # roman words measure .14 or less, italic ones about .30


def plain(s):
    s = unicodedata.normalize("NFD", s.lower().replace("ſ", "s"))
    return re.sub(r"\W|_", "", "".join(c for c in s if not unicodedata.combining(c)))


def source(p):
    v = b.vienna(p)
    if v:
        return Path(b.ocr_file(v)), b.image(v)
    name = f"page_{p:04}"
    return (Path(__file__).parent.parent / "cache/ocr" / b.VOL / f"{name}.json",
            b.DATA / b.VOL / "source_images/commentaire" / f"{name}.png")


def slant(ink):
    """The shear that makes the upright strokes line up best."""
    h, w = ink.shape
    yy, xx = np.nonzero(ink)
    if len(yy) < 40:
        return 0
    def edge(s):
        col = np.round(xx + s * yy + .1 * h + 1).astype(int)
        return (np.diff(np.bincount(col, minlength=w + 2 * h).astype(float)) ** 2).sum()
    return max(np.arange(-.1, .46, .04), key=edge)


def page(p):
    """(page, leaning words, words measured, words expected); None when the page has no OCR."""
    french = [v.get("french") or "" for v in b.page(p).get("verses") or []]
    text = plain(" ".join(french))
    latin = {plain(w) for v in b.page(p).get("verses") or [] for w in (v.get("latin") or "").split()}
    if not text:
        return p, [], 0, 0
    italic = " ".join(plain(x) for f in french for x in re.findall(r"_([^_]+)_", f))
    ocr, img = source(p)
    if not ocr.is_file():
        return p, None, 0, 0
    d = json.loads(ocr.read_text())
    im = np.array(Image.open(img).convert("L"))
    high, wide = im.shape
    s = high / d["size"][1]
    end = next((l["box"][1] * s for l in d["lines"] if l["box"][1] * s > .09 * high and re.search(
        "COMMENT|MENTAIRE", plain("".join(w["t"] for w in l["words"])).upper())), .92 * high)
    lean, n = [], 0
    for l in d["lines"]:
        if not .05 * high <= l["box"][1] * s < end:
            continue
        for k in l["words"]:
            x, y, w, h = (int(z * s) for z in k["box"])
            word = plain(k["t"])
            if len(word) < 3 or x < .42 * wide or (x < .5 * wide and (word not in text or word in latin)):
                continue
            c = im[max(0, y):y + h, max(0, x):x + w]
            if c.size < 200:
                continue
            n += 1
            if slant(c < (int(c.min()) + int(np.percentile(c, 90))) / 2) >= LEAN - .001 and word not in italic:
                lean.append((k["t"], (x, y, w, h)))
    return p, lean, n, sum(len(plain(w)) > 2 for f in french for w in f.split())


if __name__ == "__main__":
    a, z = map(int, sys.argv[1].split("-"))
    with ProcessPoolExecutor(6) as ex:
        rows = list(ex.map(page, range(a, z + 1), chunksize=4))
    for p, lean, _, _ in rows:
        for word, box in lean or []:
            print(p, word, *box)
    print("no OCR:", *[r[0] for r in rows if r[1] is None])
    print("look at the page:", *[r[0] for r in rows if r[2] < .6 * r[3]])
