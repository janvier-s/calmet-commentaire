#!/usr/bin/env python3
"""Training and test lines for Kraken, labelled with the corrected (modernized) text.

    python3 kraken_set.py lines                  every line of the Old Testament the text can label (a minute); a report
    python3 kraken_set.py audit BOOK             compare stored training labels with current text, without writing
    python3 kraken_set.py pick                   choose the pages of each set -> cache/kraken_train/pages.json
    python3 kraken_set.py segment [--limit N]    Kraken's line shapes for those pages (about 7 s a page); resumes
    python3 kraken_set.py vienna FOLDER BOOK [--limit N]
                                                 a test set on the Vienna scans, for a book whose edition is ours
                                                 (01_genese_1707 01_genese): labels from the same text -> vienna.lst
    python3 kraken_set.py write                  the ALTO files, train.lst, val.lst, test.lst and samples.tsv

A line is labelled when its words, as the present model reads them (cache/ocr), follow the page's corrected text one for
one. A word read otherwise is taken from the text only if it is the same word in its modern spelling, or a misreading:
the raw transcription has the text's word, or what was read is neither in it nor a word of the corpus. Otherwise the line is left out,
as are lines the text has rewritten (most footnotes: "Genes. XLVIII. 19" is "Genèse 48:19" in the text).

    python3 kraken_set.py score MODEL            read the lines of test.lst and vienna.lst with a model: words misread
                                                 (spelling left aside), and letters that differ from the label

CALMET_KRAKEN_SET selects a separate output directory. For a fresh Vienna comparison, copy words.json and
pages.json from the original training run into it. Use the same labelled lines to score both models.

The labels are modernized and without italics. They follow the present model's signs: ’ for the apostrophe, ¬ for a word
cut at the line's end. The test pages are whole pages drawn at random and are never trained on, nor are the books of HELD.
The present model chose the lines, so those it reads worst are missing from the test as well: compare models on it, do
not take its score for the error rate of a page.
"""
import argparse
import functools
import json
import os
import random
import re
import subprocess
import sys
import unicodedata
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from multiprocessing import Pool
from pathlib import Path

from paths import DATA, SCRIPTS, vienna_number
from scan_ocr import KRAKEN, OCR_CACHE, _key, modern_key, scan_path

OUT = Path(os.environ.get("CALMET_KRAKEN_SET") or SCRIPTS / "cache" / "kraken_train")
SKIP = ("21",)                          # the Psalms: not corrected as the rest was
HELD = ("19_esther", "35_amos")         # whole books kept for the test
TEST, VAL, TRAIN = 60, 40, 400          # pages
HELD_PAGES = 15                         # test pages of each held book
LEAST = 12                              # labelled lines a page needs to be drawn
WORD = re.compile(r"&|[^\W_]+")
CALL = re.compile(r"\s*\^\{\s*\(?([^(){}]*)\)?\s*\}")
NS = "{http://www.loc.gov/standards/alto/ns-v4#}"


# --- the text ---
def plain(t):
    """The text as a line of print: calls as (a), no italics, ’, no space before ; : ! ?"""
    t = CALL.sub(r" (\1)", t).replace("_", "").replace("'", "’").replace("\u00a0", " ")
    return re.sub(r"\s+", " ", re.sub(r"\s+([;:!?])", r"\1", t)).strip()


def fields(page):
    """The texts of a normalized page, each what the print sets in one run."""
    out = [page.get(k) for k in ("book_title", "chapter_summary", "chapter_intro")]
    for v in page.get("verses") or []:
        n = v.get("verse_number")
        out += [f"{n}. {t}" if n and t else t for t in (v.get("latin"), v.get("french"))]
    for c in page.get("commentary") or []:
        out.append(" ".join(c.get(k) or "" for k in ("latin_quote", "french_translation", "french_commentary")))
    for n in page.get("footnotes") or []:
        out.append(f"{n.get('marker') or ''} {n.get('text') or ''}")
    return [plain(t) for t in out if isinstance(t, str) and t.strip()]


def words(t):
    """[(word, start, end, whether it is a call)]"""
    return [(m.group(), m.start(), m.end(), t[m.start() - 1:m.start()] == "(" and t[m.end():m.end() + 1] == ")"
             and len(m.group()) == 1) for m in WORD.finditer(t)]


def cut(t, ws, i, j):
    """The text of words i to j, with the signs that belong to them."""
    a = ws[i][1]
    while a and t[a - 1] in "(«[“":
        a -= 1
    b = ws[j + 1][1] if j + 1 < len(ws) else len(t)
    return t[a:b].rstrip("(«[“ ").strip()


# --- one line ---
def letters(w):
    return _key(w).replace("&", "et")


def same(read, text):
    return letters(read) == letters(text) or modern_key(read) == modern_key(text)


def halves(read, text, start):
    """The part of the text's word that a line cut at its end (start: at its beginning) prints, or None."""
    n = len(read)
    part = text[-n:] if start else text[:n]
    return part if n < len(text) and _key(part) == _key(read) else None


def misread(read, text, raw, known):
    """Whether `text` is what the page has where the model read `read`: near enough, and not a change of word."""
    a, b = letters(read), letters(text)
    if SequenceMatcher(None, a, b).ratio() < .5:
        return False
    return b in raw or (a not in raw and a not in known and len(b) > 3)


def label(read, texts, index, raw, known):
    """(label, words corrected) for the line `read`, or (None, why)."""
    got = words(read)
    if len(got) < 3:
        return None, "short"
    votes = Counter((f, j - i) for i, w in enumerate(got) for f, j in index.get(letters(w[0]), ()))
    if not votes:
        return None, "not found"
    (f, o), n = votes.most_common(1)[0]
    t, ws = texts[f]
    if n < .5 * len(got):
        return None, "not found"
    if o < 0 or o + len(got) > len(ws):
        return None, "words differ"
    if o == 1 and re.match(r"\d+\. ", t):
        return None, "number not read"
    broken, fixed, first, last = read.rstrip().endswith(("¬", "-")), 0, None, None
    for i, w in enumerate(got):
        x = ws[o + i]
        if x[3]:                        # a call: its letter is often misread, its brackets are not
            if not w[3] or (w[0].isalpha() and w[0] != x[0]):
                return None, "call differs"
            continue
        if broken and i == len(got) - 1:
            last = halves(w[0], x[0], False)
            if not last:
                return None, "cut word"
            continue
        if same(w[0], x[0]):
            continue
        if i == 0 and (first := halves(w[0], x[0], True)):
            continue
        if i in (0, len(got) - 1) and abs(len(letters(w[0])) - len(letters(x[0]))) > 0:
            return None, "cut word"     # "truits", its "dé" on the line above, is not a misread "détruits"
        if not misread(w[0], x[0], raw, known):
            return None, "words differ"
        fixed += 1
    if fixed > max(1, len(got) // 3):
        return None, "words differ"
    out = cut(t, ws, o, o + len(got) - 1)
    if last:
        out = out[:out.rindex(ws[o + len(got) - 1][0])] + last + "¬"
    if first:
        out = first + out[out.index(ws[o][0]) + len(ws[o][0]):]
    marks = lambda s: Counter(c for c in s if c in ",.;:!?()")
    a, b = marks(read), marks(out)
    if sum(((a - b) + (b - a)).values()) > 2:
        return None, "punctuation"
    return out, fixed


# --- pages ---
def raw_page(vol, name):
    try:
        found = []

        def walk(x):
            if isinstance(x, dict):
                x = list(x.values())
            if isinstance(x, list):
                for y in x:
                    walk(y)
            elif isinstance(x, str):
                found.append(x)
        walk(json.loads((DATA / vol / "raw_json" / "commentaire" / name).read_text(encoding="utf-8")))
        return {letters(w) for t in found for w in WORD.findall(t)} | {modern_key(w) for t in found for w in WORD.findall(t)}
    except (OSError, ValueError):
        return set()


def text_index(texts):
    texts = [(t, words(t)) for t in texts]
    index = defaultdict(list)
    for f, (_, ws) in enumerate(texts):
        for j, w in enumerate(ws):
            index[letters(w[0])].append((f, j))
    return texts, index


@functools.cache
def known():
    """The words the corpus has at least five times."""
    f = OUT / "words.json"
    return frozenset(json.loads(f.read_text(encoding="utf-8")))


def label_page(vol, name, ocr=None):
    """[{"box", "read", "label", "fixed"}] and why the other lines were left out."""
    try:
        text = json.loads((DATA / vol / "normalized" / name).read_text(encoding="utf-8"))
        ocr = ocr or json.loads((OCR_CACHE / vol / name).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return [], Counter()
    texts, index = text_index(fields(text))
    raw, out, why = raw_page(vol, name), [], Counter()
    for ln in ocr["lines"]:
        read = " ".join(w["t"] for w in ln["words"])
        got, n = label(read, texts, index, raw, known())
        if got is None:
            why[n] += 1
        else:
            out.append({"box": ln["box"], "read": read, "label": got, "fixed": n})
    return out, why


def books():
    return sorted(d.name for d in OCR_CACHE.iterdir()
                  if d.is_dir() and d.name[:2].isdigit() and int(d.name[:2]) < 47 and not d.name.startswith(SKIP))


def _count(f):
    try:
        return Counter(letters(w) for t in fields(json.loads(f.read_text(encoding="utf-8"))) for w in WORD.findall(t))
    except (OSError, ValueError):
        return Counter()


def _lines(a):
    return a, *label_page(*a)


def lines(sample=None):
    OUT.mkdir(parents=True, exist_ok=True)
    pages = [(v, f.name) for v in books() for f in sorted((OCR_CACHE / v).glob("page_*.json"))]
    with Pool(4) as pool:
        total = Counter()
        for c in pool.imap_unordered(_count, [DATA / v / "normalized" / n for v, n in pages], 64):
            total.update(c)
        (OUT / "words.json").write_text(json.dumps(sorted(w for w, n in total.items() if n >= 5), ensure_ascii=False))
    if sample:
        pages = random.Random(1).sample(pages, sample)
    kept, why = {}, Counter()
    with Pool(4) as pool:
        for (v, n), got, w in pool.imap_unordered(_lines, pages, 16):
            why.update(w)
            if got:
                kept[f"{v}/{n[5:9]}"] = got
    (OUT / "lines.json").write_text(json.dumps(kept, ensure_ascii=False), encoding="utf-8")
    ok = sum(map(len, kept.values()))
    fixed = sum(1 for p in kept.values() for x in p if x["fixed"])
    print(f"{len(pages)} pages, {ok + sum(why.values())} lines: {ok} labelled, {fixed} of them with a misread word")
    print("left out:", ", ".join(f"{k} {n}" for k, n in why.most_common()))


def audit(vol):
    """Report changed and lost labels on this book's training pages. Keep the original split and vocabulary."""
    train = json.loads((OUT / "pages.json").read_text(encoding="utf-8"))["train"]
    selected = [p for p in train if p.split("/")[0] == vol]
    if not selected:
        raise SystemExit(f"No training pages for {vol}")
    saved = json.loads((OUT / "lines.json").read_text(encoding="utf-8"))
    count = changed = lost = 0
    for p in selected:
        name = f"page_{p.split('/')[1]}.json"
        for source in (DATA / vol / "normalized", DATA / vol / "raw_json" / "commentaire", OCR_CACHE / vol):
            if not (source / name).is_file():
                raise SystemExit(f"Missing input for the label audit: {source / name}")
        current, why = label_page(vol, name)
        if not current and not why:
            raise SystemExit(f"No readable lines for {p}")
        by_box = {tuple(line["box"]): line["label"] for line in current}
        for old in saved[p]:
            count += 1
            new = by_box.get(tuple(old["box"]))
            if new == old["label"]:
                continue
            lost += new is None
            changed += new is not None
            print(p, old["box"], old["label"], new if new is not None else "[no matching label]", sep="\t")
    print(f"{vol}: {len(selected)} training pages, {count} saved labels, {changed} changed, {lost} unmatched")


def choose(kept, held=HELD, sizes=(TEST, VAL, TRAIN), held_pages=HELD_PAGES, seed=1):
    """{"test", "val", "train"}: pages. Test and val at random; train by book, the pages with most misread words first
    drawn more often, no book over its share."""
    r = random.Random(seed)
    ok = {p for p, x in kept.items() if len(x) >= LEAST}
    test = []
    for h in held:
        q = sorted(p for p in ok if p.startswith(h + "/"))
        test += r.sample(q, min(held_pages, len(q)))
    rest = sorted(p for p in ok if p.split("/")[0] not in held)
    r.shuffle(rest)
    test += rest[:sizes[0]]
    val, rest = rest[sizes[0]:sizes[0] + sizes[1]], rest[sizes[0] + sizes[1]:]
    weight = lambda p: 1 + sum(1 for x in kept[p] if x["fixed"])
    by = defaultdict(list)
    for p in sorted(rest, key=lambda p: r.random() ** (1 / weight(p)), reverse=True):
        by[p.split("/")[0]].append(p)
    train = []
    while len(train) < sizes[2] and any(by.values()):       # a page of each book in turn
        for b in sorted(by):
            if by[b] and len(train) < sizes[2]:
                train.append(by[b].pop(0))
    return {"test": sorted(test), "val": sorted(val), "train": sorted(train)}


def pick():
    kept = json.loads((OUT / "lines.json").read_text(encoding="utf-8"))
    sets = choose(kept)
    (OUT / "pages.json").write_text(json.dumps(sets, indent=1), encoding="utf-8")
    for s, ps in sets.items():
        ls = [x for p in ps for x in kept[p]]
        print(f"{s}: {len(ps)} pages of {len({p.split('/')[0] for p in ps})} books, {len(ls)} lines, "
              f"{sum(1 for x in ls if x['fixed'])} with a misread word")


# --- line shapes ---
def shape(p):
    return OUT / "shapes" / (p.replace("/", "_") + ".xml")


def segment(limit=None, chunk=12):
    sets = json.loads((OUT / "pages.json").read_text(encoding="utf-8"))
    (OUT / "shapes").mkdir(exist_ok=True)
    todo = [p for s in ("test", "val", "train") for p in sets[s] if not shape(p).exists()][:limit]
    for i in range(0, len(todo), chunk):
        part = todo[i:i + chunk]
        tmp = {p: shape(p).with_suffix(".part") for p in part}
        pairs = [a for p in part for a in ("-i", str(scan_path(p.split("/")[0], int(p.split("/")[1]))), str(tmp[p]))]
        subprocess.run(["nice", str(KRAKEN), "-a", "-d", "mps", *pairs, "segment", "-bl"], capture_output=True)
        for p in part:
            if tmp[p].exists():
                tmp[p].rename(shape(p))
        print(f"{min(i + chunk, len(todo))}/{len(todo)}", flush=True)


def overlap(a, b):
    w = min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0])
    h = min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1])
    if w <= 0 or h <= 0:
        return 0
    return w * h / (a[2] * a[3] + b[2] * b[3] - w * h)


def alto(xml, got):
    """The page's ALTO with only the labelled lines, and how many there are."""
    ET.register_namespace("", NS[1:-1])
    root = ET.fromstring(xml)
    left, n = list(got), 0
    for block in root.iter(NS + "TextBlock"):
        for ln in block.findall(NS + "TextLine"):
            box = [int(float(ln.get(k))) for k in ("HPOS", "VPOS", "WIDTH", "HEIGHT")]
            best = max(left, key=lambda x: overlap(box, x["box"]), default=None)
            if best is None or overlap(box, best["box"]) < .8:
                block.remove(ln)
                continue
            left.remove(best)
            for s in ln.findall(NS + "String") + ln.findall(NS + "SP"):
                ln.remove(s)
            ET.SubElement(ln, NS + "String", CONTENT=best["label"],
                          **dict(zip(("HPOS", "VPOS", "WIDTH", "HEIGHT"), map(str, box))))
            n += 1
    return ET.tostring(root, encoding="unicode", xml_declaration=True), n


# --- the Vienna scans ---
def nearest(read, pages):
    """The page whose words are most those read, and the share of them it has."""
    got = {letters(w) for w in WORD.findall(read) if len(w) > 4}
    best = max(pages, key=lambda p: len(got & pages[p]), default=None)
    return best, len(got & pages[best]) / max(1, len(got)) if best else 0


def vienna_sample(folder, vol, images, pages, used, limit):
    """For a mapped volume, sample only its pages, excluding training and validation before the draw."""
    mapping = json.loads((SCRIPTS / "close_book" / "volumes.json").read_text()).get(vol, {})
    if mapping and mapping["onb"] != folder:
        raise ValueError(f"{vol} is in {mapping['onb']}, not {folder}")
    if mapping.get("offset") is None and mapping.get("ranges") is None:
        candidates = sorted(images)[30:-30]
    else:
        ours = {vienna_number(mapping, int(p[5:9])): f"{vol}/{p[5:9]}" for p in pages}
        candidates = [image for image in sorted(images) if ours.get(int(image.stem[5:]), None) not in used | {None}]
    if len(candidates) <= limit:
        return candidates
    return [candidates[(2 * i + 1) * len(candidates) // (2 * limit)] for i in range(limit)]


def keep_other_books(previous, out, files):
    """Replace this book. Legacy lists used one directory for all books in the volume."""
    replaced = {Path(f).name for f in files}
    return [ln for ln in previous if Path(ln).parent != out
            and not (Path(ln).parent == out.parent and Path(ln).name in replaced)]


def vienna(folder, vol, limit=None, chunk=6):
    """Pages spread over the volume, cleaned, read with the present model and labelled from the page of `vol` they match;
    a page of the training or validation set is left out."""
    from fetch_onb import OUT as SCANS
    from onb_ocr import DARK, INK
    from scan_ocr import MODEL, VENV_PYTHON, parse_alto
    sets = json.loads((OUT / "pages.json").read_text(encoding="utf-8"))
    used = {*sets["train"], *sets["val"]}
    pages = {}
    for f in (DATA / vol / "normalized").glob("page_*.json"):
        t = fields(json.loads(f.read_text(encoding="utf-8")))
        pages[f.name] = {letters(w) for x in t for w in WORD.findall(x) if len(w) > 4}
    root = Path(os.environ.get("CALMET_ONB") or SCANS)
    scans = vienna_sample(folder, vol, (root / folder).glob("page_*.jpg"), pages, used, limit or 24)
    if not scans:
        raise SystemExit(f"No eligible Vienna scans for {vol} in {root / folder}")
    out = OUT / "vienna" / folder / vol
    out.mkdir(parents=True, exist_ok=True)
    todo = [f for f in scans if not (out / f"{f.stem}.read.xml").exists()]
    for i in range(0, len(todo), chunk):
        part = todo[i:i + chunk]
        r = subprocess.run([str(VENV_PYTHON), str(SCRIPTS / "onb_ocr.py"), "--clean",
                            *(str(x) for f in part for x in (f, out / f"{f.stem}.png"))],
                           check=True, capture_output=True, text=True)
        part = [f for f, ink in zip(part, json.loads(r.stdout)) if INK <= ink <= DARK]
        pairs = [a for f in part for a in ("-i", str(out / f"{f.stem}.png"), str(out / f"{f.stem}.part"))]
        if pairs:
            subprocess.run(["nice", str(KRAKEN), "-a", "-d", "mps", *pairs, "segment", "-bl", "ocr", "-B", "64",
                            "-m", str(MODEL)], check=True, stdout=subprocess.DEVNULL)
        for f in part:
            if (out / f"{f.stem}.part").exists():
                (out / f"{f.stem}.part").rename(out / f"{f.stem}.read.xml")
        print(f"{i + len(part)}/{len(todo)}", flush=True)
    files, n, total = [], 0, 0
    for f in scans:
        x = out / f"{f.stem}.read.xml"
        if not x.exists():
            continue
        ocr = parse_alto(x.read_bytes())
        name, share = nearest(" ".join(w["t"] for ln in ocr["lines"] for w in ln["words"]), pages)
        if share < .5 or f"{vol}/{name[5:9]}" in used:
            print(f"  {f.stem}: left out ({name} has {share:.0%} of its words)")
            continue
        got, _ = label_page(vol, name, ocr)
        xml, k = alto(x.read_text(encoding="utf-8"), got)
        total += len(ocr["lines"])
        if k:
            (out / f"{f.stem}.xml").write_text(xml, encoding="utf-8")
            files.append(str(out / f"{f.stem}.xml"))
            n += k
    lst = OUT / "vienna.lst"
    if not files:
        raise SystemExit(f"No labelled pages for {vol}. Existing sets are unchanged.")
    keep = keep_other_books(lst.read_text().splitlines() if lst.exists() else [], out, files)
    lst.write_text("".join(f + "\n" for f in keep + files))
    print(f"{folder}: {len(files)} pages, {n} of {total} lines labelled")


def distance(a, b):
    """How many letters or words to put in, take out or change to make a into b."""
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        prev, row[0] = row[0], i
        for j, y in enumerate(b, 1):
            prev, row[j] = row[j], min(row[j] + 1, row[j - 1] + 1, prev + (x != y))
    return row[-1]


def compare(read, text):
    """(words misread, words, letters off, letters) of a line; old and modern spellings of a word are the same word."""
    read, text = (unicodedata.normalize("NFC", t) for t in (read, text))
    keys = lambda t: [modern_key(w) for w in WORD.findall(t)]
    a, b = keys(read), keys(text)
    return distance(a, b), len(b), distance(read, text), len(text)


def alto_lines(xml):
    out = {}
    for ln in ET.fromstring(xml).iter(NS + "TextLine"):
        out[ln.get("ID")] = " ".join(s.get("CONTENT") for s in ln.findall(NS + "String"))
    return out


def score_lines(want, got):
    """Keep missing lines in the denominator even if Kraken has changed all line IDs."""
    if want.keys() & got.keys():
        return [(text, got.get(k, "")) for k, text in want.items()]
    reads = iter(got.values())
    return [(text, next(reads, "")) for text in want.values()]


def score(model, sets=("test", "vienna"), chunk=12):
    """Words the model misreads on each set. The lines are read on the shapes of the labels."""
    from tempfile import TemporaryDirectory
    result = {}
    for s in sets:
        lst = OUT / f"{s}.lst"
        files = lst.read_text().splitlines() if lst.exists() else []
        total, done, bad = [0, 0, 0, 0], 0, []
        for i in range(0, len(files), chunk):
            with TemporaryDirectory() as tmp:
                part = [(f, Path(tmp) / f"{j}.xml") for j, f in enumerate(files[i:i + chunk])]
                subprocess.run([str(KRAKEN), "-a", "-f", "alto", "-d", "mps", *(a for f, o in part for a in ("-i", f, str(o))),
                                "ocr", "-B", "32", "-m", str(model)], check=True, stdout=subprocess.DEVNULL)
                for f, o in part:
                    if not o.exists():
                        raise RuntimeError(f"No OCR for {f}. Refusing to score an incomplete set.")
                    want, got = alto_lines(Path(f).read_text(encoding="utf-8")), alto_lines(o.read_text(encoding="utf-8"))
                    if len(got) != len(want):
                        print(f"  {Path(f).stem}: {len(got)} lines read of {len(want)}")
                    ids = score_lines(want, got)
                    for text, read in ids:
                        c = compare(read, text)
                        total = [x + y for x, y in zip(total, c)]
                        if c[0]:
                            bad.append(f"{Path(f).stem}\t{read}\t{text}")
                    done += 1
        if not total[1]:
            print(f"{s}: nothing read")
            continue
        result[s] = {"pages": done, "of": len(files), "words": total[1], "misread": total[0], "letters": total[3], "off": total[2]}
        print(f"{s}: {done} of {len(files)} pages, {total[0]} of {total[1]} words misread ({total[0] / total[1]:.2%}), "
              f"{total[2] / total[3]:.2%} of letters differ from the label", flush=True)
        (OUT / f"misread_{s}_{Path(model).stem}.tsv").write_text("\n".join(bad) + "\n", encoding="utf-8")
    (OUT / f"score_{Path(model).stem}.json").write_text(json.dumps(result, indent=1), encoding="utf-8")


def write():
    kept = json.loads((OUT / "lines.json").read_text(encoding="utf-8"))
    sets = json.loads((OUT / "pages.json").read_text(encoding="utf-8"))
    (OUT / "alto").mkdir(exist_ok=True)
    rows = []
    for s, ps in sets.items():
        files, n, wanted = [], 0, 0
        for p in ps:
            if not shape(p).exists():
                continue
            xml, k = alto(shape(p).read_text(encoding="utf-8"), kept[p])
            wanted += len(kept[p])
            if k:
                f = OUT / "alto" / shape(p).name
                f.write_text(xml, encoding="utf-8")
                files.append(str(f))
                n += k
            rows += [(s, p, str(x["fixed"]), x["read"], x["label"]) for x in kept[p]]
        (OUT / f"{s}.lst").write_text("".join(f + "\n" for f in files))
        print(f"{s}: {len(files)} of {len(ps)} pages, {n} of {wanted} lines placed on their shape")
    (OUT / "samples.tsv").write_text("".join("\t".join(r) + "\n" for r in rows), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=("lines", "audit", "pick", "segment", "vienna", "score", "write"))
    ap.add_argument("folder", nargs="?", help="the Vienna folder, model to score or book to audit")
    ap.add_argument("book", nargs="?")
    ap.add_argument("--limit", type=int)
    a = ap.parse_args()
    {"lines": lambda: lines(a.limit), "audit": lambda: audit(a.folder), "pick": pick, "segment": lambda: segment(a.limit), "write": write,
     "vienna": lambda: vienna(a.folder, a.book, a.limit), "score": lambda: score(a.folder)}[a.command]()


if __name__ == "__main__":
    sys.exit(main())
