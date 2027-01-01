#!/usr/bin/env python3
"""Log what a book's closing pass changed, and the footnote references that differ from the print.

    python3 scripts/close_book/change_log.py 01_genese 99-952 main..genesis-text-fixes [seen.json] [--overwrite-refs]

Writes docs/changes/<vol>.md (preserving any hand-written section above "## Field changes by commit")
and docs/changes/<vol>_refs.md (or <vol>_refs.auto.md if it already exists, unless --overwrite-refs).
Nothing in data/ is touched.
"""
import collections, json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
args = [a for a in sys.argv[1:] if a != "--overwrite-refs"]
overwrite_refs = "--overwrite-refs" in sys.argv[1:]
vol, span, rng = args[:3]
first, last = map(int, span.split("-"))
DATA, OUT = ROOT / "data" / vol, ROOT / "docs" / "changes"
OUT.mkdir(parents=True, exist_ok=True)


def git(*a):
    return subprocess.check_output(["git", "-C", str(ROOT), *a], text=True)


def fields(o, at=""):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from fields(v, f"{at}.{k}" if at else k)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            name = v.get("marker") or v.get("verse_number") or v.get("commentary_id") if isinstance(v, dict) else None
            yield from fields(v, f"{at}[{name if name is not None else i}#{i}]")
    else:
        yield at, o


def cut(old, new, pad=40):
    """The part that differs, with a little around it."""
    old, new = str(old), str(new)
    a = 0
    while a < min(len(old), len(new)) and old[a] == new[a]:
        a += 1
    b = 0
    while b < min(len(old), len(new)) - a and old[-1 - b] == new[-1 - b]:
        b += 1
    s = max(0, a - pad)
    show = lambda t: ("…" if s else "") + t[s:len(t) - b + pad].replace("\n", " ").replace("|", "\\|") + ("…" if b > pad else "")
    return show(old), show(new)


MARKER = "## Field changes by commit"
log_path = OUT / f"{vol}.md"
if log_path.exists() and MARKER in (prev := log_path.read_text(encoding="utf-8")):
    head = prev.split(MARKER, 1)[0].rstrip()
    out = [head, "", MARKER, ""]
else:
    out = [f"# {vol}: changes made while closing the book", ""]
for line in git("log", "--reverse", "--format=%h %s", rng).splitlines():
    sha, subject = line.split(" ", 1)
    rows = []
    for f in git("diff", "--name-only", f"{sha}~1", sha, "--", f"data/{vol}/normalized").split():
        try:
            old = dict(fields(json.loads(git("show", f"{sha}~1:{f}"))))
        except subprocess.CalledProcessError:
            old = {}
        try:
            new = dict(fields(json.loads(git("show", f"{sha}:{f}"))))
        except subprocess.CalledProcessError:
            new = {}
        for k in sorted(old.keys() | new.keys()):
            if old.get(k) != new.get(k):
                rows.append(f"| {f[-9:-5]} | {re.sub(r'#[0-9]+', '', k)} | " + " | ".join(cut(old.get(k, ""), new.get(k, ""))) + " |")
    if not rows:
        continue
    out += [f"## {sha} {subject}", "", f"{len(rows)} fields.", "", "| page | field | before | after |", "|---|---|---|---|", *rows, ""]
log_path.write_text("\n".join(out))

VAL = dict(i=1, v=5, x=10, l=50, c=100)


def rom(s):
    return sum(-VAL[c] if i + 1 < len(s) and VAL[c] < VAL[s[i + 1]] else VAL[c] for i, c in enumerate(s))


def nums(s):
    found = [int(x) for x in re.findall(r"\d+", s)]
    found += [rom(w.lower()) for w in re.findall(r"(?<![\w’'])[IVXLCivxl]+(?=\.|,|$|\s|;|:)", s)
              if w.isupper() or (w.islower() and len(w) > 1)]
    return collections.Counter(found)


seen = set(json.loads(Path(args[3]).read_text())) if len(args) > 3 else set()
rows = []
for p in range(first, last + 1):
    try:
        ours = json.loads((DATA / "normalized" / f"page_{p:04d}.json").read_text())
        raw = json.loads((DATA / "raw_json" / "commentaire" / f"page_{p:04d}.json").read_text())
    except (OSError, ValueError):
        continue
    text = {x.get("marker"): x.get("text") for x in ours.get("footnotes") or []}
    for x in raw.get("footnotes") or []:
        if not x.get("marker"):
            continue
        t = text.get(x["marker"])
        if t is None or f"{p} {x['marker']}" in seen:
            continue
        a, b = nums(x.get("text") or ""), nums(t)
        lost, new = a - b, b - a
        # the print's arabic 11 is read as the letters II
        n = min(len(re.findall(r"\bII\b", x["text"])), lost[2], new[11])
        lost[2] -= n
        new[11] -= n
        if +lost and +new:
            one = lambda s: s.replace("\n", " ").replace("|", "\\|")
            rows.append(f"| {p} | {x['marker']} | {one(x['text'])} | {one(t)} |")
refs_path = OUT / f"{vol}_refs.md"
if refs_path.exists() and not overwrite_refs:
    refs_path = OUT / f"{vol}_refs.auto.md"
    print(f"kept existing {vol}_refs.md; wrote {refs_path.name} (pass --overwrite-refs to replace)")
refs_path.write_text("\n".join(
    [f"# {vol} footnote references that differ from raw_json", "",
     f"{len(rows)} notes have a number replaced. Check each difference against the scans.",
     "The OCR can put a number in the wrong note. This list excludes the commentary.", "",
     "| page | note | raw_json (OCR) | our text |", "|---|---|---|---|", *rows, ""]))
print(len(rows), "reference rows")
