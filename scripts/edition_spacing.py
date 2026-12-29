#!/usr/bin/env python3
"""Line-for-line resettings keep the line breaks (edition_compare.py cannot see them) but not the spaces between
the words. For lines B shares with A or C, compare where each word starts, as a share of the line's width.

    uv run --no-project --with rapidfuzz --with numpy scripts/edition_spacing.py [pages per volume, 12]

Writes docs/editions/setting_spacing.json: per B volume and set, the lines compared, the median offset (% of the
line) and the share of lines under 0.6 %. One typesetting: small offsets on nearly every line.
"""
import concurrent.futures as cf, json, re, subprocess, sys
from html import unescape
import numpy as np
from rapidfuzz import fuzz, process
from edition_compare import CACHE, C2, CUT, FIRST, MINLEN, ROOT, norm


def kr(path):
    out = []
    try:
        d = json.loads(path.read_text())
    except (OSError, ValueError):
        return out
    for l in d["lines"]:
        ws = [(norm(w["t"]), w["box"][0], w["box"][0] + w["box"][2]) for w in l["words"]]
        ws = [w for w in ws if w[0]]
        if ws:
            out.append(ws)
    return out


def pdf_lines(path):
    x = subprocess.run(["pdftotext", "-bbox-layout", str(path), "-"], capture_output=True, text=True).stdout
    out = []
    for l in re.findall(r"<line .*?</line>", x, re.S):
        ws = [(norm(unescape(t)), float(a), float(b)) for a, b, t in
              re.findall(r'<word xMin="([\d.]+)".*?xMax="([\d.]+)".*?>(.*?)</word>', l)]
        ws = [w for w in ws if w[0]]
        if ws:
            out.append(ws)
    return out


def offset(p, q):
    """Median difference of the word starts, after a linear fit on the words both lines have."""
    dq = {}
    for w, a, _ in q:
        dq.setdefault(w, []).append(a)
    pairs = [(a, dq[w][0]) for w, a, _ in p if len(w) > 2 and len(dq.get(w, [])) == 1
             and sum(v[0] == w for v in p) == 1]
    if len(pairs) < 5:
        return None
    a, b = np.array(pairs, float).T
    if np.ptp(a) == 0 or np.ptp(b) == 0:
        return None
    k, c = np.polyfit(a, b, 1)
    return float(np.median(np.abs(k * a + c - b)) / np.ptp(b) * 100)


def job(vol, n):
    k = vol[:2]
    recs = [r for f in (ROOT / "data/good_calmet_manifests").glob("*alignment.json")
            for r in json.loads(f.read_text()) if r["pdf"] == vol and r.get("source")]
    pages = sorted({r["pdf_page"] for r in recs})
    pick = [pages[i] for i in np.linspace(0, len(pages) - 1, min(n, len(pages))).astype(int)]
    txt = lambda l: "".join(w[0] for w in l)
    q = [l for p in pick for l in kr(CACHE / "good_ocr" / vol / f"page_{p:04d}.json") if len(txt(l)) >= MINLEN]
    avols = sorted({r["vol"] for r in recs if r.get("vol")}) or (["01_genese"] if k <= "05" else ["02_exode"])
    sets = {"A": [l for v in avols for f in (CACHE / "ocr" / v).glob("page_*.json") for l in kr(f)]}
    if k in FIRST:
        sets["C"] = pdf_lines(C2 / (FIRST[k] + ".pdf"))
    out = {"vol": vol}
    for name, ls in sets.items():
        ls = [l for l in ls if len(txt(l)) >= MINLEN - 8]
        if not (q and ls):
            continue
        m = process.cdist([txt(l) for l in q], [txt(l) for l in ls], scorer=fuzz.ratio, score_cutoff=CUT, workers=1)
        off = [o for i, j in enumerate(m.argmax(axis=1)) if m[i, j] >= CUT and (o := offset(q[i], ls[j])) is not None]
        if off:
            out[name] = {"lines": len(off), "median": round(float(np.median(off)), 2),
                         "close": round(float(np.mean(np.array(off) < .6)), 2)}
    return out


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    vols = sorted(p.name for p in (CACHE / "good_ocr").iterdir() if p.is_dir())
    with cf.ProcessPoolExecutor(4) as ex:
        res = list(ex.map(job, vols, [n] * len(vols)))
    (ROOT / "docs/editions/setting_spacing.json").write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n")
    for r in res:
        print(r["vol"][:28].ljust(29), "A", r.get("A"), "C", r.get("C"))
