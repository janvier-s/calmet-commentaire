#!/usr/bin/env python3
"""Inventory of the Calmet PDFs on this machine (docs/editions/scan_inventory.json): set, file name, sha256, bytes,
pages, and the first content page's image size. Nothing is modified.

    python3 scripts/scan_inventory.py
"""
import concurrent.futures as cf, hashlib, json, re, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
S = Path.home() / "Bibliotheca/10-19-scripture"
SETS = {"A": S / "13-commentary-and-study/Commentary/Calmet", "B": S / "11-scripture-catholic/FR/Good_Calmet",
        "C": S / "13-commentary-and-study/Commentary/Calmet 2",
        "B-duplicate": S / "13-commentary-and-study/Commentary/Calmet 3 | Gen_Lev"}


def one(a):
    s, f = a
    with open(f, "rb") as h:
        sha = hashlib.file_digest(h, "sha256").hexdigest()
    n = int(re.search(r"^Pages:\s+(\d+)", subprocess.run(["pdfinfo", f], capture_output=True, text=True).stdout, re.M)[1])
    p = str(min(40, n))
    im = [l.split() for l in subprocess.run(["pdfimages", "-list", "-f", p, "-l", p, f], capture_output=True, text=True).stdout.splitlines()[2:]]
    big = max(im, key=lambda x: int(x[3]) * int(x[4]), default=None)
    return {"set": s, "file": f.name, "sha256": sha, "bytes": f.stat().st_size, "pages": n,
            "sample_page": int(p), "image": big and f"{big[3]}x{big[4]} {big[5]} {big[8]}"}


if __name__ == "__main__":
    fs = [(s, f) for s, d in SETS.items() for f in sorted(d.glob("*.pdf"))]
    with cf.ThreadPoolExecutor(3) as ex:
        r = list(ex.map(one, fs))
    out = ROOT / "docs/editions/scan_inventory.json"
    out.write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n")
    by = {}
    for x in r:
        by.setdefault(x["sha256"], []).append(f"{x['set']}/{x['file']}")
    for s in SETS:
        print(s, sum(x["set"] == s for x in r), "files", sum(x["pages"] for x in r if x["set"] == s), "pages")
    print("identical files:", [v for v in by.values() if len(v) > 1])
