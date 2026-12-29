#!/usr/bin/env python3
"""Kraken reading of a whole BnF (Good_Calmet) PDF, page by page: the tomes the crops do not cover (53_Apocalypse,
54_Supplément). A witness only: it is written to cache/edition_ocr/<pdf>/page_NNNN.json (scan_ocr's format, in the
page image's pixels; NNNN is the PDF page, Gallica image = PDF page - 2) and never to data/.

    python3 edition_ocr.py <pdf stem> [first-last]

Resumable: pages already cached are skipped, and blank pages are listed in blank.json and not read again.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import scan_ocr

PDFS = Path.home() / "Bibliotheca/10-19-scripture/11-scripture-catholic/FR/Good_Calmet"
CACHE = Path(__file__).resolve().parent / "cache" / "edition_ocr"
CHUNK = 12
DARK, INK = 110, 0.004   # a page with fewer dark pixels than this in its middle is blank


def cache_path(pdf, page):
    return CACHE / pdf / f"page_{page:04d}.json"


def is_blank(pgm):
    """Binary PGM: the share of dark pixels away from the page's edges."""
    b = pgm.read_bytes()
    _, w, h, _ = b.split(maxsplit=4)[:4] if b[:2] == b"P5" else (0, 0, 0, 0)
    w, h = int(w), int(h)
    px = b[-w * h:]
    n = dark = 0
    for y in range(h // 10, h * 8 // 10, 3):
        row = px[y * w + w // 8: y * w + w * 7 // 8]
        n += len(row)
        dark += sum(v < DARK for v in row)
    return dark / n < INK


def main(pdf, span=None):
    f = PDFS / f"{pdf}.pdf"
    info = subprocess.run(["pdfinfo", str(f)], capture_output=True, text=True, check=True).stdout
    last = int(next(l.split()[1] for l in info.splitlines() if l.startswith("Pages:")))
    a, b = (int(x) for x in span.split("-")) if span else (3, last)
    bf = CACHE / pdf / "blank.json"
    bf.parent.mkdir(parents=True, exist_ok=True)
    blank = set(json.loads(bf.read_text())) if bf.exists() else set()
    todo = [p for p in range(a, min(b, last) + 1) if p not in blank and not cache_path(pdf, p).exists()]
    for i in range(0, len(todo), CHUNK):
        with tempfile.TemporaryDirectory() as tmp:
            scans = []
            for p in todo[i:i + CHUNK]:
                out = Path(tmp) / f"p{p:04d}"
                subprocess.run(["pdftoppm", "-gray", "-r", "72", "-f", str(p), "-l", str(p), "-singlefile", str(f), str(out)], check=True)
                img = out.with_suffix(".pgm")
                if is_blank(img):
                    blank.add(p)
                else:
                    scans.append((p, img))
            bf.write_text(json.dumps(sorted(blank)))
            if scans:
                scan_ocr.kraken(pdf, scans, cache_path)
        print(f"{pdf}: {min(i + CHUNK, len(todo))}/{len(todo)} pages, {len(blank)} blank", flush=True)


if __name__ == "__main__":
    main(*sys.argv[1:3])
