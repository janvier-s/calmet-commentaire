#!/usr/bin/env python3
"""Check punctuation in commentary, verses and footnotes against Vienna OCR and house rules.

    CALMET_BOOK=18_judith python3 close_book/punct.py [--json out.json]

Read-only. Flags mechanical slips in footnotes (missing end dot, lit ;, stray spaces,
unspaced Greek semicolons, unmatched parens/underscores) and word-aligned punctuation
differences from the Vienna OCR across commentary, verses and footnotes.
"""
import difflib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import book  # noqa: E402

ABBREV = {
    "livre", "livres", "chapitre", "chapitres", "verset", "versets",
    "page", "pages", "lib", "cap", "pag", "p", "v", "etc", "voyez",
    "vide", "et", "cf", "saint", "s", "tom", "tome", "ep", "epigr",
    "antiq", "hist", "de", "la", "le", "les", "du", "des", "sur",
    "dans", "pour", "en", "par", "avec", "un", "une", "au", "aux",
    "ou", "ni", "ne", "se", "sa", "son", "ses", "leur", "leurs",
    "qui", "que", "dont",
}
GREEK = r"\u0370-\u03ff\u1f00-\u1fff"
GREEK_COMB = GREEK + r"\u0300-\u036f"
HEBREW = r"\u0590-\u05ff"


def norm_w(w):
    return re.sub(r"[^a-zàâäéèêëîïôöùûüÿçœæ]", "", w.lower().replace("æ", "ae").replace("œ", "oe"))


def tokenize_ocr(raw):
    raw = re.sub(r"¬\s+", "", raw)
    out = []
    for tok in raw.split():
        m = re.match(r"^([^.,;:!?]*)([.,;:!?]+)?$", tok)
        if m:
            nw = norm_w(m.group(1))
            if nw:
                out.append((nw, m.group(2) or "", tok))
    return out


def ocr_words(p, footer_only=False):
    n = book.vienna(p)
    if n is None or not (f := book.ocr_file(n)).exists():
        return []
    d = json.loads(f.read_text(encoding="utf-8"))
    lines = d["lines"]
    if footer_only:
        h = d["size"][1]
        lines = [ln for ln in lines if ln["box"][1] > h * 0.45]
    raw = " ".join(" ".join(w["t"] for w in ln["words"]) for ln in lines)
    return tokenize_ocr(raw)


def text_words(txt):
    txt = re.sub(r"\^\{\([a-z0-9]+\)\}", "", txt)
    txt = txt.replace("_", " ").replace("*", "")
    out = []
    for tok in txt.split():
        if tok in (",", ";", ":", "!", "?", ".") and out:
            nw, pu, orig = out[-1]
            out[-1] = (nw, pu + tok, orig + " " + tok)
            continue
        m = re.match(r"^([^.,;:!?]*)([.,;:!?]+)?$", tok)
        if m:
            nw = norm_w(m.group(1))
            if nw:
                out.append((nw, m.group(2) or "", tok))
    return out


def mechanical_footnote(p, marker, t):
    hits = []
    stripped = t.rstrip("_ ")
    if stripped and stripped[-1] not in ".?!…)" and not re.search(rf"[{HEBREW}]$", stripped):
        hits.append(("NO_END_PUNCT", stripped[-40:]))
    elif stripped.endswith((",", ";", ":")):
        hits.append(("TRAIL_PUNCT", stripped[-40:]))
    for m in re.finditer(r"[,;:]{2,}|[.,;:][,;:]", t.replace("...", "").replace("…", "")):
        hits.append((f"DOUBLE({m.group()})", t[max(0, m.start() - 15):m.end() + 15]))
    for m in re.finditer(r"\b(lit|lisent|dit|disent|ajoute|traduit|porte|porte ainsi|corrige|écrit)\s*;", t, re.I):
        hits.append(("INTRO_SEMI", t[max(0, m.start() - 15):m.end() + 25]))
    for m in re.finditer(rf"[{GREEK_COMB}];", t):
        hits.append(("GREEK_NO_SPACE_SEMI", t[max(0, m.start() - 15):m.end() + 20]))
    for m in re.finditer(r" [.,]", t):
        hits.append(("SPACE_BEFORE_DOTCOMMA", t[max(0, m.start() - 15):m.end() + 15]))
    for m in re.finditer(rf",[A-Za-zÀ-ÿ{GREEK}]", t):
        hits.append(("NO_SPACE_AFTER_COMMA", t[max(0, m.start() - 10):m.end() + 15]))
    if t.count("(") != t.count(")"):
        hits.append(("UNMATCHED_PARENS", t[:80]))
    if t.count("_") % 2 == 1:
        hits.append(("UNBALANCED_UNDERSCORE", t[:80]))
    if t.count("«") != t.count("»"):
        hits.append(("UNMATCHED_GUILLEMETS", t[:80]))
    if "  " in t:
        hits.append(("DOUBLE_SPACE", t[:80]))
    for m in re.finditer(r"\b(de|du|des|la|le|les|au|aux|en|et|ou|ni|que|qui),", t, re.I):
        hits.append(("PREPO_COMMA", t[max(0, m.start() - 15):m.end() + 20]))
    return [{"page": p, "marker": marker, "kind": k, "text": s} for k, s in hits]


def align_diffs(p, label, txt, ow, is_footnote=False):
    tw = text_words(txt)
    if len(tw) < 3 or not ow:
        return []
    oa = [x[0] for x in ow]
    ta = [x[0] for x in tw]
    out = []
    sm = difflib.SequenceMatcher(None, ta, oa, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != "equal" or i2 - i1 < 2:
            continue
        for k in range(i2 - i1):
            w = tw[i1 + k][0]
            tp, op = tw[i1 + k][1], ow[j1 + k][1]
            if tp == op:
                continue
            if not set(tp + op) <= {",", ";", ":", ".", ""}:
                continue
            if is_footnote:
                if w in ABBREV and (tp == "" or op == "."):
                    continue
                if len(w) <= 2 and op == ".":
                    continue
                if op == "" and tp == "." and k == i2 - i1 - 1:
                    continue
            else:
                if not (tp in (";", ":") or op in (";", ":") or (tp == "" and op == ",") or (tp == "," and op == "")):
                    continue
            out.append({
                "page": p,
                "field": label,
                "ours": tp,
                "ocr": op,
                "text": " ".join(x[2] for x in tw[max(0, i1 + k - 2):i1 + k + 3]),
                "ocr_text": " ".join(x[2] for x in ow[max(0, j1 + k - 2):j1 + k + 3]),
            })
    return out


def main():
    json_out = None
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "--json":
        json_out = Path(args[1])
    elif args:
        sys.exit(__doc__)

    mech, comm, verse, fn = [], [], [], []
    for p in sorted(book.PAGES):
        d = book.page(p)
        ow_all = ocr_words(p, footer_only=False)
        ow_foot = ocr_words(p, footer_only=True)
        for i, c in enumerate(d.get("commentary", [])):
            for field in ("french_commentary", "french_translation"):
                if c.get(field):
                    comm.extend(align_diffs(p, f"c[{i}].{field}", c[field], ow_all))
        for v in d.get("verses", []):
            tag = f"v{v.get('chapter')}:{v.get('verse_number')}"
            if v.get("french"):
                verse.extend(align_diffs(p, f"{tag}.fr", v["french"], ow_all))
            if v.get("latin"):
                verse.extend(align_diffs(p, f"{tag}.la", v["latin"], ow_all))
        for f in d.get("footnotes", []):
            mech.extend(mechanical_footnote(p, f["marker"], f["text"]))
            fn.extend(align_diffs(p, f"fn{f['marker']}", f["text"], ow_foot, is_footnote=True))

    print(f"{book.VOL}: mechanical={len(mech)}, commentary={len(comm)}, verses={len(verse)}, footnotes={len(fn)}")
    for title, rows in [
        ("Footnote mechanical checks", mech),
        ("Commentary OCR diffs", comm),
        ("Verse OCR diffs", verse),
        ("Footnote OCR diffs", fn),
    ]:
        print(f"\n=== {title} ({len(rows)}) ===")
        for r in rows[:120]:
            if "kind" in r:
                print(f"  p{r['page']} {r['marker']} [{r['kind']}]: {r['text']!r}")
            else:
                print(f"  p{r['page']} {r['field']}: ours={r['ours']!r} ocr={r['ocr']!r} | {r['text']}  //  {r['ocr_text']}")
        if len(rows) > 120:
            print(f"  ... ({len(rows) - 120} more; use --json)")

    if json_out:
        json_out.write_text(json.dumps({"volume": book.VOL, "mechanical": mech, "commentary": comm, "verses": verse, "footnotes": fn}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
