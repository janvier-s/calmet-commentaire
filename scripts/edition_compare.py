#!/usr/bin/env python3
"""Do two scan sets show the same typesetting? For each BnF (Good_Calmet) volume, sample commentary pages and
look for each full-width printed line in set A (cache/ocr) and in the first-edition set C ("Calmet 2", the text
layer of its PDFs). One typesetting breaks its lines at the same words, so most lines are found whole; a
different typesetting shares few of them.

    uv run --no-project --with rapidfuzz --with numpy scripts/edition_compare.py [pages per volume, 24]

Writes docs/editions/setting_match.json: per B volume and set, the lines tested and the share found (>= CUT).
"""
import collections, concurrent.futures as cf, json, re, subprocess, sys, unicodedata
from pathlib import Path
import numpy as np
from rapidfuzz import fuzz, process

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "scripts" / "cache"
C2 = Path.home() / "Bibliotheca/10-19-scripture/13-commentary-and-study/Commentary/Calmet 2"
CUT, MINLEN = 84, 34
FIRST = {"06": "Exode_Levitique", "07": "Exode_Levitique", "08": "Exode_Levitique", "09": "Exode_Levitique",
         "12": "Josue_Juges_Ruth", "13": "Josue_Juges_Ruth", "14": "Josue_Juges_Ruth",
         **{k: "Rois_1_2_3" for k in ("15", "16", "17", "18", "19")},
         "20": "4_Rois_1_2Paralipomenes", "21": "4_Rois_1_2Paralipomenes",
         "22": "Esdras_1_2,_Tobie_Judith_Esther", "23": "Esdras_1_2,_Tobie_Judith_Esther", "24": "Job",
         "26": "Psaumes_72_151", "27": "Proverbes_Ecclesiates_Cantique_Sagesse", "28": "Ecclesiatique",
         "29": "Isaie", "31": "Ezechiel_Daniel", "32": "Ezechiel_Daniel", "33": "12 _Prophetes", "34": "Maccabees"}


def norm(s):
    s = unicodedata.normalize("NFD", s.lower().replace("ſ", "s"))
    return re.sub(r"[^a-z]", "", s).replace("f", "s")   # Google's text layer reads the long s as f


def ocr_lines(path):
    try:
        return [norm(" ".join(w["t"] for w in l["words"])) for l in json.loads(path.read_text())["lines"]]
    except (OSError, ValueError):
        return []


def job(vol, n):
    k = vol[:2]
    recs = [r for f in (ROOT / "data/good_calmet_manifests").glob("*alignment.json")
            for r in json.loads(f.read_text()) if r["pdf"] == vol and r.get("source")]
    pages = sorted({r["pdf_page"] for r in recs})
    pick = [pages[i] for i in np.linspace(0, len(pages) - 1, min(n, len(pages))).astype(int)]
    q = [l for p in pick for l in ocr_lines(CACHE / "good_ocr" / vol / f"page_{p:04d}.json") if len(l) >= MINLEN]
    avols = sorted({r["vol"] for r in recs if r.get("vol")}) or (["01_genese"] if k <= "05" else ["02_exode"])
    sets = {"A": [l for v in avols for f in (CACHE / "ocr" / v).glob("page_*.json") for l in ocr_lines(f)]}
    if k in FIRST:
        t = subprocess.run(["pdftotext", "-layout", str(C2 / (FIRST[k] + ".pdf")), "-"], capture_output=True, text=True).stdout
        sets["C"] = [norm(l) for l in t.splitlines()]
    out = {"vol": vol, "A_volumes": avols, "pages": len(pick), "lines": len(q)}
    for name, ls in sets.items():
        ls = [l for l in ls if len(l) >= MINLEN - 8]
        if q and ls:
            m = process.cdist(q, ls, scorer=fuzz.ratio, score_cutoff=CUT, workers=1).max(axis=1)
            out[name] = round(float((m >= CUT).mean()), 3)
    return out


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 24
    vols = sorted(p.name for p in (CACHE / "good_ocr").iterdir() if p.is_dir())
    with cf.ProcessPoolExecutor(4) as ex:
        res = list(ex.map(job, vols, [n] * len(vols)))
    d = ROOT / "docs" / "editions"
    d.mkdir(exist_ok=True)
    (d / "setting_match.json").write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n")
    for r in res:
        print(r["vol"][:30].ljust(31), ",".join(v[:3] for v in r["A_volumes"])[:24].ljust(25), r["lines"], "A", r.get("A"), "C", r.get("C"))
