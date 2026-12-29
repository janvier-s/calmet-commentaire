#!/usr/bin/env python3
"""Kraken reading of the Vienna first edition (fetch_onb.py), page by page, after cleaning the image: the paper is
evened out and the print showing through from the back of the leaf is whitened (without it the notes are unreadable
and the two verse columns run together; tested Dec 26, 2026, docs/editions/README.md).

    python3 onb_ocr.py <folder> [first-last]     e.g. 47_matthieu_1715

To cache/onb_ocr/<folder>/page_NNNN.json, scan_ocr's format, in the pixels of the library's image; the long s is read
as s. Resumable. pages.json: the pages with next to no print ("blank"), the marbled papers and dark plates ("dark", not
read) and those Kraken gave nothing for, in the batch and then alone ("failed").
"""
import json
import os
import signal
import subprocess
import sys
import tempfile
from pathlib import Path

CACHE = Path(__file__).resolve().parent / "cache" / "onb_ocr"
CHUNK = 12
LOW, HIGH = .30, .78    # of the paper's brightness: darker is black, lighter is white
INK = .004              # share of dark pixels, edges left out, under which a page is blank
DARK = .30              # and over which it is marbled paper or a dark plate (print: .02 to .13), which stalls Kraken


def clean(src, dst):
    """Write the cleaned page; return its share of dark pixels. (Run by the Kraken venv, which has numpy and Pillow.)"""
    import numpy as np
    from PIL import Image, ImageFilter
    g = Image.open(src).convert("L")
    paper = (g.resize((g.width // 8, g.height // 8)).filter(ImageFilter.MaxFilter(9))
             .filter(ImageFilter.GaussianBlur(12)).resize(g.size))
    f = np.asarray(g, float) / np.maximum(np.asarray(paper, float), 1)
    f = np.clip((f - LOW) / (HIGH - LOW), 0, 1)
    Image.fromarray((f * 255).astype("uint8")).save(dst)
    h, w = f.shape
    return float((f[h // 12:h * 11 // 12, w // 8:w * 7 // 8] < .4).mean())


def read(folder, pairs, seconds):
    """Kraken on [(page, image)], in a process of its own, stopped with its children after `seconds`."""
    p = subprocess.Popen([sys.executable, __file__, "--read", folder, *(str(x) for a in pairs for x in a)],
                         start_new_session=True, stderr=subprocess.DEVNULL)
    try:
        p.wait(seconds)
    except subprocess.TimeoutExpired:
        os.killpg(p.pid, signal.SIGKILL)
        p.wait()


def main(folder, span=None):
    import scan_ocr
    from fetch_onb import OUT
    src, out = OUT / folder, CACHE / folder
    if not src.is_dir():
        sys.exit(f"{src} is not there: is the card in?")
    out.mkdir(parents=True, exist_ok=True)
    pf = out / "pages.json"
    state = json.loads(pf.read_text()) if pf.exists() else {"blank": [], "dark": [], "failed": []}
    cache = lambda _, p: out / f"page_{p:04d}.json"
    a, b = (int(x) for x in span.split("-")) if span else (1, 10**6)
    todo = [p for p in sorted(int(f.stem[5:]) for f in src.glob("page_*.jpg"))
            if a <= p <= b and p not in state["blank"] + state["dark"] and not cache("", p).exists()]
    for i in range(0, len(todo), CHUNK):
        ps = todo[i:i + CHUNK]
        with tempfile.TemporaryDirectory() as tmp:
            imgs = {p: Path(tmp) / f"{p}.png" for p in ps}
            r = subprocess.run([str(scan_ocr.VENV_PYTHON), __file__, "--clean",
                                *(str(x) for p in ps for x in (src / f"page_{p:04d}.jpg", imgs[p]))],
                               check=True, capture_output=True, text=True)
            ink = dict(zip(ps, json.loads(r.stdout)))
            text = [p for p in ps if INK <= ink[p] <= DARK]
            state["blank"] = sorted({*state["blank"], *(p for p in ps if ink[p] < INK)})
            state["dark"] = sorted({*state["dark"], *(p for p in ps if ink[p] > DARK)})
            if text:
                read(folder, [(p, imgs[p]) for p in text], 60 + 30 * len(text))
            for p in text:
                if not cache("", p).exists():
                    read(folder, [(p, imgs[p])], 120)
            state["failed"] = sorted(p for p in {*state["failed"], *text} if not cache("", p).exists())
            pf.write_text(json.dumps(state))
        print(f"{folder}: {i + len(ps)}/{len(todo)}, {len(state['blank'])} blank, {len(state['dark'])} dark, {len(state['failed'])} failed", flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "--clean":
        v = sys.argv[2:]
        print(json.dumps([clean(s, d) for s, d in zip(v[::2], v[1::2])]))
    elif sys.argv[1] == "--read":
        import scan_ocr
        v = sys.argv[3:]
        scan_ocr.kraken(sys.argv[2], [(int(p), Path(i)) for p, i in zip(v[::2], v[1::2])],
                        lambda _, p: CACHE / sys.argv[2] / f"page_{p:04d}.json")
    else:
        main(*sys.argv[1:3])
