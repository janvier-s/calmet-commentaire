"""Sheets of footnotes: the Vienna crop of each note with our text under it.

    CALMET_BOOK=<vol> python3 close_book/notes.py greek|hebrew|latin|all OUTDIR [page ...]

Writes OUTDIR/<kind>NN.png and <kind>.json. A note whose place on the page is not found gets the page's whole
footnote area, so every note asked for is on a sheet. Needs Pillow with libraqm.
"""
import collections
import json
import re
import sys
import textwrap

from PIL import Image, ImageDraw, ImageFont, features

import book

MARK = re.compile(r"^\W{0,2}\(\s?([a-z]{1,2})\s?[\)\}J\]]")
WORD = re.compile(r"[A-Za-zÀ-ÿœæŒÆ]+")
FONT = ImageFont.truetype("/System/Library/Fonts/Supplemental/Times New Roman.ttf", 22)
if not features.check("raqm"):
    sys.exit("this Pillow cannot lay out Hebrew (no libraqm): use a Python whose Pillow has it, e.g. python3")
kind, out = sys.argv[1], sys.argv[2]
only = {int(a) for a in sys.argv[3:]}

french = collections.Counter()
if kind == "latin":  # French vocabulary: the commentary outside italics
    for p in book.PAGES:
        d = book.page(p)
        d.pop("footnotes", None)
        french.update(w.lower() for w in WORD.findall(re.sub(r"_[^_]*_", "", json.dumps(d, ensure_ascii=False))))


def latin(t):
    run = 0
    for w in WORD.findall(t):
        if len(w) > 1 and french[w.lower()] < 3 and (w.islower() or run):
            run += 1
        elif w.lower() not in ("et", "in", "est", "non", "ad", "a", "de", "se", "qui", "que", "ut"):
            run = 0
        if run >= 2:
            return True
    return False


WANT = {"greek": lambda t: re.search(r"[\u0370-\u03ff\u1f00-\u1fff]|\[(?:UNCERTAIN )?GREEK\]", t),
        "hebrew": lambda t: re.search(r"[\u0590-\u05ff]|\[(?:UNCERTAIN )?HEBREW\]", t), "latin": latin, "all": lambda t: True}[kind]


def crop(scan, scale, boxes, column):
    x0 = min(b[0] for b in boxes) - 10
    x1 = max(max(b[0] + b[2] for b in boxes) + 15, x0 + column)  # the OCR box can stop at the marker
    y0 = min(b[1] for b in boxes) - 6
    y1 = max(b[1] + b[3] for b in boxes) + 10
    c = scan.crop(tuple(int(v * scale) for v in (x0, y0, x1, y1)))
    return c.resize((690, max(1, int(c.height * 690 / c.width))))


tiles, index, unfound = [], [], []
for p in book.PAGES:
    if only and p not in only:
        continue
    notes = [x for x in book.page(p).get("footnotes", []) if kind in x.get("tags", []) or WANT(x["text"])]
    if not notes:
        continue
    n = book.vienna(p)
    if n is None or not (f := book.ocr_file(n)).exists():
        unfound += [(p, x["marker"]) for x in notes]
        continue
    d = json.loads(f.read_text())
    W, H = d["size"]
    lines = [(l["box"], " ".join(w["t"] for w in l["words"])) for l in d["lines"]]
    firsts = [b for b, t in lines if b[1] > H * .4 and (m := MARK.match(t)) and m[1] == "a"]
    scan = Image.open(book.image(n)).convert("L")
    scale = scan.width / W
    # A short final page can put every note above the midpoint (Judith 60).
    # If the first marker is missing, never restrict the search to the bottom third.
    top = max(b[1] for b in firsts) - 12 if firsts else 0
    area = [(b, t) for b, t in lines if b[1] >= top and b[2] > 40]
    mid = (min(b[0] for b, t in area) if area else 0) + W * .30
    order = [(col, b, t) for col in (0, 1) for b, t in sorted(area, key=lambda x: x[0][1]) if (b[0] > mid) == col]
    for x in notes:
        m = x["marker"].strip("()")
        start = next((i for i, (c, b, t) in enumerate(order) if (mm := MARK.match(t)) and mm[1] == m), None)
        seg = []
        if start is not None:
            for c, b, t in order[start:]:
                if seg and MARK.match(t):
                    break
                seg.append((c, b))
        parts = [crop(scan, scale, bs, W * .31) for col in (0, 1) if (bs := [b for c, b in seg[:30] if c == col])]
        if not parts:
            parts = [crop(scan, scale, [b for b, t in area], W * .31)] if firsts and area else [
                scan.resize((690, round(scan.height * 690 / scan.width)))]
            unfound.append((p, x["marker"]))
        text = [s for ln in x["text"].split("\n") for s in (textwrap.wrap(ln, 66) or [""])]
        height = 26 + sum(q.height for q in parts) + len(text) * 27 + 10
        tile = Image.new("L", (700, height), 255)
        draw = ImageDraw.Draw(tile)
        draw.text((4, 0), "[%d] p%d %s" % (len(index), p, x["marker"]), fill=0, font=FONT)
        y = 26
        for q in parts:
            tile.paste(q, (5, y))
            y += q.height
        for ln in text:
            draw.text((8, y + 2), ln, fill=0, font=FONT, direction="ltr")
            y += 27
        draw.line((0, height - 2, 700, height - 2), fill=0, width=4)
        tiles.append(tile)
        index.append((p, x["marker"], x["text"]))

sheets, cols, hs = [], [[], []], [0, 0]
for t in tiles:
    c = 0 if hs[0] <= hs[1] else 1
    if hs[c] + t.height > 1500 and (cols[0] or cols[1]):
        sheets.append(cols)
        cols, hs, c = [[], []], [0, 0], 0
    cols[c].append(t)
    hs[c] += t.height
if tiles:
    sheets.append(cols)
for k, cs in enumerate(sheets):
    img = Image.new("L", (1400, max(sum(t.height for t in c) for c in cs)), 255)
    for j, c in enumerate(cs):
        y = 0
        for t in c:
            img.paste(t, (j * 700, y))
            y += t.height
    img.save(f"{out}/{kind}{k:02d}.png")
with open(f"{out}/{kind}.json", "w") as fh:
    json.dump({"notes": index, "not_located": unfound}, fh, ensure_ascii=False, indent=0)
print(len(index), "notes", len(sheets), "sheets; not located", len(unfound), unfound[:40])
