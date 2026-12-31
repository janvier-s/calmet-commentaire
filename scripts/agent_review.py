"""Two models read each page against its scan; what both change alike applies itself, Opus breaks ties,
and what is still open goes to the review editor.

  python3 agent_review.py read 47_matthieu 171 186 190-195      a report only
  python3 agent_review.py read 47_matthieu 186 --log            every change becomes a card in the editor, data/ untouched
  python3 agent_review.py read 47_matthieu --write --limit 40   apply; the next 40 pages not yet done
  python3 agent_review.py read all --write                      go on through every volume until a limit is reached
  python3 agent_review.py status all                            pages done and left, what the owner judged wrong
  python3 agent_review.py errata 47_matthieu                    data/<volume>/errata.json: references the print has wrong
  python3 agent_review.py seed 47_matthieu 186 193 --errors 10  plant errors in a copy: how many does each reader find?
        (--plausible: word swaps that only the scan reveals; --wrong-scan: another page's scan, to be refused)

read: Claude Sonnet and Opus read separately (agent_readers.py); agent_gate.py compares them; Opus looks at
what they left open, and two of three (three of three for numbers, calls and the like) settle it.
Text missing from the page is added. The report goes to reports/agent_review/<volume>.md (not in git). With --write
or --log everything is logged in docs/agent_review/<volume>.json, from which the review editor
(review_proposals.py) shows what is open and a sample of what was applied (--sample, 5%; twice that for what Opus settled).
A batch ends at an account's limit: the same command goes on from there. A page done is not read again
without --again. A page edited since it was read is left alone.
A volume where the owner undid more than 1% of the changes judged is not written to without --force.

Options: --write --log --sample N --again --force --no-suggest (no tie-breaker) --jobs N (6) --limit N
         --sonnet MODEL --gemini MODEL --opus MODEL
"""
import argparse
import hashlib
import json
import os
import random
import re
import sys
import threading
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import agent_gate as G
import agent_readers as R
import review_store as rs
from paths import DATA, DOCS, SCRIPTS, STUDIUM, vienna_number

REPORTS = STUDIUM / "reports" / "agent_review"
PROMPT = SCRIPTS / "agent_prompt.txt"
VIENNA = SCRIPTS / "close_book" / "volumes.json"
ONB = Path(os.environ.get("CALMET_ONB") or "/Volumes/muzik4djay/commentary/archive/calmet_onb")
WRONG_MAX = 0.01     # agreed changes the owner undid, of those judged: above it the volume is held
FAIL_MAX = 0.10      # pages a reader failed on: above it the run stops...
FAIL_AFTER = 10      # ...once this many were tried
SKIP_ITEMS = {"todo", "agent_differ", "agent_held", "agent_sample", "agent_problem"}


# ---- the job ----------------------------------------------------------------------

def last_text(page):
    """The last commentary text of a page, else its last verse: what the next page goes on from."""
    for section, names in (("commentary", ("french_commentary", "french_translation", "latin_quote")), ("verses", ("french", "latin"))):
        for e in reversed((page or {}).get(section) or []):
            for n in names:
                if e.get(n):
                    return e[n]
    return ""


def first_text(page):
    for section, names in (("commentary", ("latin_quote", "french_translation", "french_commentary")), ("verses", ("latin", "french"))):
        for e in (page or {}).get(section) or []:
            for n in names:
                if e.get(n):
                    return e[n]
    return ""


def edge_verses(page, last=False):
    """The verse column can cross the page turn independently of the commentary."""
    verses = (page or {}).get("verses") or []
    edge = verses[-3:] if last else verses[:3]
    return [{"chapter": v.get("chapter"), "verse": v.get("verse_number"),
             "opening": (v.get("latin") or v.get("french") or "")[:55]} for v in edge]


def build_prompt(page, items, before="", after="", head=None, near=()):
    """The question for one page. `{scan}` stays in it for the reader to fill in."""
    lines = []
    for section in ("verses", "commentary", "footnotes"):
        for i, e in enumerate(page.get(section) or []):
            lines.append(f"{section}[{i}]: " + ", ".join(
                f"{k} {e[k]}" for k in ("chapter", "verse_number", "verse_ref", "marker") if e.get(k) is not None))
    body = {k: v for k, v in G.fields(page).items() if v}
    return "\n\n".join([
        (head or PROMPT.read_text(encoding="utf-8")).strip(),
        "END OF THE PAGE BEFORE (context only): " + json.dumps(before[-200:], ensure_ascii=False),
        "START OF THE NEXT PAGE (context only): " + json.dumps(after[:200], ensure_ascii=False),
        *(["VERSE COLUMNS ON NEIGHBOURING PAGES (context only). At a chapter break the previous chapter's "
           "last verses can be filed on the previous page but printed above the heading on this scan. "
           "Check chapter, number and opening words. Do not add a verse already filed there.\n" +
           json.dumps({"previous": edge_verses(near[0], last=True), "next": edge_verses(near[1])},
                      ensure_ascii=False)] if near else []),
        "ENTRIES:\n" + ("\n".join(lines) or "(none)"),
        "FIELDS (JSON):\n" + json.dumps(body, ensure_ascii=False, indent=1),
        "ITEMS:\n" + json.dumps([{k: it.get(k) for k in ("id", "kind", "msg", "where") if it.get(k)} for it in items],
                                ensure_ascii=False, indent=1)])


def load_items(store, progress, queue_path, vol):
    """{page: open queue items} of a volume, the generated ones (scan OCR, references) included."""
    import review_proposals as rp
    items = rs.load_queue(queue_path, progress, include_optional=True) if Path(queue_path).exists() else []
    items = {it["id"]: it for it in items if it["book_dir"] == vol}
    items.update({it["id"]: it for it in rp.generated_items(store, [vol])})
    out = {}
    for it in items.values():
        if it["kind"] not in SKIP_ITEMS and rs.in_status(it, progress, "open"):
            out.setdefault(it["page"], []).append(it)
    return out


def respell(text):
    from clean_mechanical import fix_spelling, keep_printed
    return keep_printed(fix_spelling, text)


# ---- one page ---------------------------------------------------------------------

def best_scan(store, vol, page, table=VIENNA, onb=ONB):
    """The Vienna image where close_book/volumes.json gives the same edition there, else the page's own scan."""
    v = json.loads(Path(table).read_text(encoding="utf-8")).get(vol, {})
    n = vienna_number(v, page)
    if n is not None:
        img = Path(onb) / v["onb"] / f"page_{n:04d}.jpg"
        if img.exists():
            return img
    return store.scan(vol, page)


def read_page(store, vol, page, items, models, ask=R.ask, suggest=True, respell=respell, judge=R.OPUS):
    """Both readings of a page and what the gate makes of them. Nothing is written."""
    data, version = store.read(vol, page)
    scan = best_scan(store, vol, page)
    if not scan:
        raise R.ReaderError("no scan")
    near = [store.read(vol, p)[0] if store.path(vol, p).exists() else None for p in (page - 1, page + 1)]
    prompt = build_prompt(data, items, last_text(near[0]), first_text(near[1]), near=near)
    with ThreadPoolExecutor(2) as pool:
        jobs = [pool.submit(ask, m, prompt, scan) for m in models]
        a, b = [j.result() for j in jobs]
    run = {"page": page, "version": version, "read": time.strftime("%Y-%m-%dT%H:%M:%S"),
           "text": page_hash(data), "models": {"a": models[0], "b": models[1], **({"opus": judge} if judge != R.OPUS else {})},
           "usage": {w: dict(x["usage"], seconds=x["seconds"], cached=x["cached"]) for w, x in (("a", a), ("b", b))}}
    a, b = a["answer"], b["answer"]
    if not (a["readable"] and b["readable"]):
        return dict(run, status="unreadable", entries=[], added=[], errors=[], items={}, new={},
                    problems=[{"field": "", "note": "a reader could not read the scan", "reader": w}
                              for w, x in (("a", a), ("b", b)) if not x["readable"]])
    entries, errors = G.decide(data, a["edits"], b["edits"], respell, near)
    added, bad = G.additions(data, a["additions"], b["additions"], near)
    G.assemble(data, entries)  # the words around each entry
    for e in entries:
        e["id"] = _id(e["field"], e["before"], e["old"], e["a"], e["b"])
    for x in added:
        x["id"] = _id(x["section"], x["number"], x["a"], x["b"])
    run.update(status="read", entries=entries, added=added, errors=errors + bad,
               problems=[dict(p, reader=w) for w, x in (("a", a), ("b", b)) for p in x["problems"]])
    if suggest:
        add_suggestions(run, scan, ask, judge=judge)
        for e in entries + added:
            G.settle(e)
    run.update(new=G.assemble(data, entries), items=G.verdicts(items, a["items"], b["items"], entries))
    return run


def _id(*parts):
    return hashlib.md5("\0".join(map(str, parts)).encode()).hexdigest()[:8]


def page_hash(data):
    return hashlib.sha256(rs.dumps(data).encode()).hexdigest()[:16]


def verses_of(text):
    """{reference: its verse in the Vulgate} for the Bible references of a passage."""
    import bible_refs as B
    return {f"{r.book} {r.chap}:{B.fmt_verses(r.verses)}": B.vulgate_text(r).strip() or "(no such verse)"
            for r in B.find_refs(text or "") if r.verses}


def add_suggestions(run, scan, ask=R.ask, judge=R.OPUS):
    """Opus's opinion on what the two readers left open: agent_gate.settle() counts it."""
    todo = [e for e in run["entries"] + run["added"] if e["state"] != "apply"]
    if not todo:
        return
    asked = []
    for n, e in enumerate(todo):
        q = {"n": n, "A": e["a"] if e["a"] is not None else "(no change)", "B": e["b"] if e["b"] is not None else "(no change)"}
        q |= ({"field": e["field"], "context": e["before"] + "[[" + e["old"] + "]]" + e["after"], "present": e["old"]} if "field" in e else
              {"missing": f"a whole entry of {e['section']}, number {e['number']}, after index {e['after']}", "present": "(not in the text)"})
        refs = {t: v for x in ("a", "b", "old") if "field" in e and e[x] is not None  # the book may stand before the change
                for t, v in verses_of(e["before"] + e[x] + e["after"]).items()}
        if refs and G.VERSE in e["why"] + sum(e["guard"].values(), []):
            q["verses"] = refs
        asked.append(q)
    prompt = ("Two readers compared the modernised transcription of this page of Calmet's commentary with its scan and did "
              "not settle the points below. Open {scan} with your file-viewing tool (run no command, open nothing else), read those words, and say for "
              "each which text the print supports: A, B, keep (the present text), other (give it in `text`) or unsure. French "
              "spelling is modernised on purpose (wording counts, not old spelling); where the print has text the transcription lacks, the "
              "text that adds it whole and right is the one to choose; footnotes are written out in full; Hebrew and Greek must match the print. "
              "Accuracy comes before the print. Where the print reads as a reader says, but that is plainly a mistake of the print and the "
              "present text is right (a Bible reference corrected on purpose: `verses` gives the Vulgate), choose print_error. Where a "
              "reader corrects a plain mistake of the print, choose that reader if the correction is certain, else unsure. Calmet's opinions "
              "are never mistakes.\n"
              "reason: one short sentence that quotes the print. text: empty unless choice is other.\n\n"
              + json.dumps(asked, ensure_ascii=False, indent=1))
    try:
        got = ask(judge, prompt, scan, R.SUGGEST)
    except R.LimitReached:
        raise
    except R.ReaderError as e:
        run["suggest_error"] = str(e)
        return
    run["usage"]["opus"] = dict(got["usage"], seconds=got["seconds"], cached=got["cached"])
    for s in got["answer"]["suggestions"]:
        if 0 <= s["n"] < len(todo):
            todo[s["n"]]["opus"] = {k: s[k] for k in ("choice", "text", "reason")}


def sampled(vol, page, entry, percent):
    """The same entries every time, whatever the order the pages are read in."""
    h = hashlib.sha256(f"{vol}/{page}/{entry['id']}".encode()).digest()
    return int.from_bytes(h[:4], "big") / 2 ** 32 < percent / 100


def write_page(store, progress, vol, run, items, percent):
    """Save the agreed changes, unless the page changed since it was read. Sets the run's status."""
    data, version = store.read(vol, run["page"])
    if page_hash(data) != run["text"]:
        run.update(status="stale", items={})
        return run
    adding = [x for x in run["added"] if x["state"] in G.APPLIED]
    if run["new"] or adding:
        for f, text in run["new"].items():
            path = G.path_of(f)
            if len(path) == 1:
                data[path[0]] = text
            else:
                data[path[0]][path[1]][path[2]] = text
        G.insert(data, adding)
        try:
            store.save(vol, run["page"], data, version)
        except rs.Conflict:
            run.update(status="stale", items={})
            return run
    for e in run["entries"] + run["added"]:
        if e["state"] != "differ" and e["state"] != "held":
            e["sample"] = sampled(vol, run["page"], e, percent if e["state"] == "apply" else 2 * percent)
    if run["items"]:
        by_id = {it["id"]: it for it in items}
        progress.update(run["items"], {i: {k: by_id[i].get(k) for k in ("book_dir", "page", "kind", "msg")}
                                       for i, s in run["items"].items() if s == "false_positive"})
    run["status"] = "applied"
    return run


# ---- the log ----------------------------------------------------------------------

def log_path(folder, vol):
    return Path(folder) / f"{vol}.json"


def load_log(folder, vol):
    try:
        return json.loads(log_path(folder, vol).read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {"volume": vol, "runs": []}


def add_run(folder, vol, run):
    """Every run of a page is kept: the log is the record of what the agents did."""
    log = load_log(folder, vol)
    log["runs"].append({k: v for k, v in run.items() if k not in ("new", "version")})
    Path(folder).mkdir(parents=True, exist_ok=True)
    rs._atomic_write(log_path(folder, vol), json.dumps(log, ensure_ascii=False, indent=1) + "\n")


def judged(log, vol, progress, states=G.APPLIED):
    """(applied, judged by the owner, undone) of a volume's changes; only the sampled ones are judged."""
    applied = ok = undone = 0
    for run in log["runs"]:
        if run["status"] != "applied":
            continue
        for e in run["entries"] + run["added"]:
            if e["state"] in states:
                applied += 1
                s = progress.data.get(f"{vol}/{run['page']:04d}/agent_sample/{e['id']}")
                ok += s == "false_positive"
                undone += s == "resolved"
    return applied, ok + undone, undone


def errata(log, vol, progress):
    """Where our text departs from the print because the print is wrong (Bible references above all): [{page, field,
    printed, text, why}], from the log: what the models settled, and the cards the owner accepted."""
    out = {}
    for run in log["runs"]:
        for e in run["entries"]:
            if (e.get("opus") or {}).get("choice") == "print_error" and e["state"] == "kept":
                printed, text = (e["a"] if e["a"] is not None else e["b"]), e["old"]
            elif e.get("print_error"):
                ids = (f"{vol}/{run['page']:04d}/{k}/{e['id']}" for k in ("agent_differ", "agent_held"))
                if not (run["status"] == "applied" and e["state"] in G.APPLIED or any(progress.data.get(i) == "resolved" for i in ids)):
                    continue
                printed, text = e["old"], e["new"] or e["a"] or e["b"]
            else:
                continue
            if run["status"] in ("applied", "logged"):
                why = (e.get("opus") or {}).get("reason") or " / ".join(filter(None, e["notes"].values()))
                out[(run["page"], e["field"], text)] = {"page": run["page"], "field": e["field"], "printed": printed, "text": text, "why": why}
    return [out[k] for k in sorted(out)]


def write_errata(vol, progress):
    """data/<volume>/errata.json, made again from the log; entries marked "by": "hand" are kept."""
    found = errata(load_log(DOCS / "agent_review", vol), vol, progress)
    f = DATA / vol / "errata.json"
    if f.exists():
        hand = [e for e in json.loads(f.read_text(encoding="utf-8")) if e.get("by") == "hand"]
        # Hand entries can include the book or author while a reader gives only the changed word.
        def covered(e):
            for h in hand:
                if (e["page"], e["field"]) != (h["page"], h["field"]):
                    continue
                if e["text"] == h["text"]:
                    return True
                old, new = (e[k].rstrip(".") for k in ("printed", "text"))
                if old and new and old in h["printed"] and h["printed"].replace(old, new, 1) == h["text"]:
                    return True
            return False

        found = sorted(hand + [e for e in found if not covered(e)], key=lambda e: (e["page"], e["field"]))
    if found or f.exists():
        rs._atomic_write(f, json.dumps(found, ensure_ascii=False, indent=1) + "\n")
    return found


def held(log, vol, progress):
    _, seen, undone = judged(log, vol, progress)
    return bool(undone) and undone / seen > WRONG_MAX


# ---- the commands -----------------------------------------------------------------

def run_pages(store, progress, vol, pages, items, models, out, write=False, percent=5, jobs=6, ask=R.ask,
              suggest=True, say=print, respell=respell, judge=R.OPUS):
    """Read the pages side by side, log each in `out` (None: no log) as it ends. Returns (runs, {page: error}, why it stopped)."""
    stop, runs, failed, why = threading.Event(), [], {}, None

    def work(p):
        return None if stop.is_set() else read_page(store, vol, p, items.get(p, []), models, ask, suggest, respell, judge=judge)

    with ThreadPoolExecutor(jobs) as pool:
        futures = {pool.submit(work, p): p for p in pages}
        for f in as_completed(futures):
            p = futures[f]
            try:
                run = f.result()
            except R.LimitReached as e:
                failed[p], why = str(e), why or f"limit reached: {e}"
                stop.set()
                continue
            except (R.ReaderError, OSError, KeyError, TypeError, ValueError) as e:
                failed[p] = f"{type(e).__name__}: {e}"
                say(f"  p. {p}: failed: {failed[p][:200]}")
                done = len(runs) + len(failed)
                if done >= FAIL_AFTER and len(failed) / done > FAIL_MAX:
                    why = why or f"{len(failed)} of {done} pages failed"
                    stop.set()
                continue
            if run is None:
                continue
            if run["status"] == "read" and write:
                write_page(store, progress, vol, run, items.get(p, []), percent)
            elif run["status"] == "read" and out:
                run["status"] = "logged"
            if out:
                add_run(out, vol, run)
            runs.append(run)
            n = Counter(e["state"] for e in run["entries"] + run["added"])
            say(f"  p. {p}: {run['status']}; {n['apply']} agreed, {n['settled']} settled by Opus, {n['kept']} left as is, {n['held'] + n['differ']} open, "
                f"{len(run['problems'])} problems, {len(run['errors'])} bad edits, {len(run['items'])} items settled")
    return sorted(runs, key=lambda r: r["page"]), failed, why


def usage_of(runs):
    """{reader: [pages, mean seconds, dollars or None, output tokens]} of the readings."""
    out = {}
    for r in runs:
        for w, u in r["usage"].items():
            x = out.setdefault(w, [0, 0.0, None, 0])
            x[0] += 1
            x[1] += u["seconds"]
            x[2] = (x[2] or 0) + u["cost_usd"] if u.get("cost_usd") is not None else x[2]
            x[3] += u.get("output_tokens") or 0
    return {w: [x[0], x[1] / x[0], x[2], x[3]] for w, x in out.items()}


LABEL = {"apply": "agreed", "settled": "settled", "kept": "left as is", "held": "held", "differ": "differ"}


def report(vol, runs, failed, why):
    """The run as Markdown, for the owner to read."""
    n = Counter(e["state"] for r in runs for e in r["entries"] + r["added"])
    names = runs[0]["models"] if runs else {}
    lines = [f"# {vol}: {len(runs)} pages read", "", f"Agreed {n['apply']}, settled by Opus {n['settled']}, left as is {n['kept']}, open {n['held'] + n['differ']} "
             f"(held {n['held']}, differ {n['differ']}). "
             f"Failed pages: {', '.join(map(str, sorted(failed))) or 'none'}." + (f" Stopped: {why}." if why else ""), ""]
    for w, (pages, sec, cost, tokens) in usage_of(runs).items():
        lines.append(f"- {names.get(w, w)}: {pages} pages, {sec:.0f} s a page, {tokens} output tokens"
                     + (f", ${cost:.2f}" if cost is not None else ""))
    show = lambda t: "(no change)" if t is None else "`" + t.replace("\n", "⏎").replace("`", "'") + "`"
    for r in runs:
        lines += ["", f"## Page {r['page']} ({r['status']})"]
        for x in r["added"]:
            for w in "ab":
                if x[w] and (w == "a" or x[w] != x["a"]):
                    lines.append(f"- missing entry, {LABEL[x['state']]} ({w.upper()}), {x['section']} {x['number']}: {show(json.dumps(x[w], ensure_ascii=False))}"
                                 + (f" [{'; '.join(x['why'])}]" if x["why"] else ""))
        for e in r["entries"]:
            tail = f" [{'; '.join(e['why'])}]" if e["why"] else ""
            if e["new"] is None:
                lines.append(f"- {LABEL[e['state']]}, {e['field']}: {show(e['old'])}: A {show(e['a'])}, B {show(e['b'])}{tail}")
            else:
                lines.append(f"- {LABEL[e['state']]}, {e['field']}: {show(e['old'])} -> {show(e['new'])}{tail}")
            quotes = " | ".join(f"{w.upper()}: {q}" for w, q in e["printed"].items() if q)
            if quotes:
                lines.append(f"  - print: {quotes}")
            if e.get("opus"):
                lines.append(f"  - Opus: {e['opus']['choice']} {e['opus']['text']} {e['opus']['reason']}")
        lines += [f"- problem ({p['reader'].upper()}), {p['field']}: {p['note']}" for p in r["problems"]]
        lines += [f"- item {s}: {i}" for i, s in r["items"].items()]
        lines += [f"- refused edit ({x['reader'].upper()}): {x['error']}" for x in r["errors"]]
    return "\n".join(lines) + "\n"


# ---- planted errors ---------------------------------------------------------------

SWAPS = [("u", "o"), ("n", "u"), ("s", "f"), ("c", "e"), ("m", "n"), ("t", "r"), ("i", "l")]
SMALL = {"se", "ne", "en", "y", "le", "la", "les", "de", "du", "pas", "point", "qui", "que", "et", "il", "sa", "son"}


# words that read as well one for the other: only the scan tells which is printed
PLAUSIBLE = [("et", "ou"), ("avec", "sans"), ("dans", "sur"), ("plusieurs", "quelques"), ("toujours", "souvent"),
             ("avant", "après"), ("mais", "car"), ("peu", "fort"), ("ses", "ces"), ("notre", "votre"), ("tous", "ceux"),
             ("premier", "dernier"), ("grand", "saint"), ("plus", "moins"), ("aussi", "ainsi"), ("celui", "celle")]


def plant(page, count, rng, plausible=False):
    """A copy of the page with `count` errors like the real ones (a letter misread, a small word dropped
    or doubled; with `plausible`, a word put for another that fits as well), one per word and well apart:
    (page, [{field, right, wrong, at}])."""
    other = {x: y for a, b in PLAUSIBLE for x, y in ((a, b), (b, a))}
    page, spots = json.loads(json.dumps(page)), []
    for f, text in G.fields(page).items():
        if f.startswith("footnotes") or f in G.HEADINGS:
            continue
        spots += [(f, m.start(), m.end()) for m in re.finditer(r"(?<![\w'’^{(-])[a-zà-ÿœ]{2,}(?![\w'’)}-])", text)]
    rng.shuffle(spots)
    chosen = []
    for f, s, e in spots:
        if len(chosen) == count:
            break
        if any(f == g and abs(s - t) < 40 for g, t, *_ in chosen):
            continue
        w = G.fields(page)[f][s:e]
        if plausible:
            if w not in other or f.endswith((".latin", ".latin_quote")):
                continue
            wrong = other[w]
        elif w in SMALL:
            wrong = rng.choice(["", f"{w} {w}"])
        elif len(w) >= 5:
            pairs = [(x, y) for a, b in SWAPS for x, y in ((a, b), (b, a)) if x in w[1:]]
            if not pairs:
                continue
            x, y = rng.choice(pairs)
            k = rng.choice([i for i in range(1, len(w)) if w[i] == x])
            wrong = w[:k] + y + w[k + 1:]
        else:
            continue
        chosen.append((f, s, e, w, wrong))
    planted = []
    for f in {c[0] for c in chosen}:
        text, shift = G.fields(page)[f], 0
        for _, s, e, w, wrong in sorted(c for c in chosen if c[0] == f):
            s, e = s + shift, e + shift
            if not wrong:  # the word goes with the space after it
                e += text[e:e + 1] == " "
            text = text[:s] + wrong + text[e:]
            planted.append({"field": f, "right": w, "wrong": wrong, "at": s})
            shift += len(wrong) - (e - s)
        path = G.path_of(f)
        page[path[0]][path[1]][path[2]] = text
    return page, planted


def score(planted_page, planted, edits):
    """(planted errors put right, the reader's other edits): found means the edits restore the
    word there and change nothing else near it (one edit over two planted errors counts as a miss)."""
    texts, right, used = G.fields(planted_page), [], set()
    placed = {}
    for n, ed in enumerate(edits):
        try:
            p = G.place(texts[ed["field"]], ed["old"], ed["new"])
        except (KeyError, G.BadEdit):
            continue
        if p:
            placed.setdefault(ed["field"], []).append((*p, n))
    for x in planted:
        text = texts[x["field"]]
        s, e = x["at"], x["at"] + len(x["wrong"])
        ws, we = G._widen(text, s, e)
        if not x["wrong"]:
            ws = max(0, text.rfind(" ", 0, max(0, s - 1)) + 1)  # a dropped word may be put back from either side
        near = [p for p in placed.get(x["field"], []) if p[0] <= we and p[1] >= ws]
        lo, hi = min([ws, *(p[0] for p in near)]), max([we, *(p[1] for p in near)])
        target = text[lo:s] + x["right"] + ("" if x["wrong"] else " ") + text[e:hi]
        used |= {p[3] for p in near}
        if near and " ".join(G._render(text, lo, hi, [p[:3] for p in near]).split()) == " ".join(target.split()):
            right.append(x)
    return right, [ed for n, ed in enumerate(edits) if n not in used]


def seed(store, vol, pages, models, count, jobs=6, ask=R.ask, say=print, plausible=False, wrong_scan=False):
    """Step 0: how many planted errors each reader puts right, and what else it changes. `wrong_scan`
    shows the scan ten pages on: a reader that really looks says it is not this page."""
    def work(p, m):
        page, _ = store.read(vol, p)
        bad, planted = plant(page, count, random.Random(f"{vol}/{p}"), plausible)
        got = ask(m, build_prompt(bad, []), best_scan(store, vol, p + 10 if wrong_scan else p))
        right, extra = score(bad, planted, got["answer"]["edits"])
        return {"page": p, "model": m, "planted": planted, "right": right, "extra": extra,
                "problems": got["answer"]["problems"], "readable": got["answer"]["readable"], "seconds": got["seconds"], "usage": got["usage"]}
    out, failed = [], []
    with ThreadPoolExecutor(jobs) as pool:
        futures = {pool.submit(work, p, m): (p, m) for p in pages for m in models}
        for f in as_completed(futures):
            p, m = futures[f]
            try:
                r = f.result()
            except R.ReaderError as e:
                failed.append({"page": p, "model": m, "error": str(e)})
                say(f"  p. {p} {m}: failed: {e}")
                continue
            out.append(r)
            say(f"  p. {p} {m}: {len(r['right'])}/{len(r['planted'])} planted errors put right, {len(r['extra'])} other edits, {r['seconds']:.0f} s"
                + ("" if r["readable"] else ", says the scan is not this page"))
    return out, failed


def page_list(store, vol, args):
    """The pages named (186, 190-195, all) that exist."""
    have, out = store.pages(vol), []
    for a in args:
        lo, _, hi = a.partition("-")
        out += have if a == "all" else [p for p in have if int(lo) <= p <= int(hi or lo)]
    return list(dict.fromkeys(out))


def done_pages(log, statuses):
    return {r["page"] for r in log["runs"] if r["status"] in statuses}


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=("read", "status", "seed", "errata"))
    ap.add_argument("volume", help="a volume, or all")
    ap.add_argument("pages", nargs="*")
    for flag in ("--write", "--log", "--again", "--force", "--no-suggest", "--plausible", "--wrong-scan"):
        ap.add_argument(flag, action="store_true")
    ap.add_argument("--sample", type=float, default=5)
    ap.add_argument("--jobs", type=int, default=6)
    ap.add_argument("--limit", type=int)
    ap.add_argument("--errors", type=int, default=10)
    ap.add_argument("--sonnet", default=R.SONNET)
    ap.add_argument("--gemini", default=R.OPUS, help="the second reader")
    ap.add_argument("--opus", default=R.OPUS)
    a = ap.parse_args(argv)
    if a.write and a.log:
        sys.exit("--write or --log, not both")
    store, progress = rs.Store(DATA, DOCS), rs.Progress(DATA)
    vols = store.volumes() if a.volume == "all" else [a.volume]
    if not set(vols) <= set(store.volumes()):
        sys.exit(f"Unknown volume: {a.volume}")
    if a.command == "seed":
        return seed_command(store, a)
    left = a.limit
    for vol in vols:
        log = load_log(DOCS / "agent_review", vol)
        applied, seen, undone = judged(log, vol, progress)
        if a.command == "status":
            opus = judged(log, vol, progress, ("settled",))
            done = done_pages(log, ("applied",))
            print(f"{vol}: {len(done)} of {len(store.pages(vol))} pages applied, {applied} changes, {seen} judged, {undone} undone "
                  f"(settled by Opus: {opus[0]}, {opus[1]}, {opus[2]})" + (" (held)" if held(log, vol, progress) else ""))
            continue
        if a.command == "errata":
            print(f"{vol}: {len(write_errata(vol, progress))} errata")
            continue
        if left == 0:
            break
        if a.write and held(log, vol, progress) and not a.force:
            print(f"{vol} is held: {undone} of {seen} judged changes were undone. --force to go on.")
            continue
        pages = page_list(store, vol, a.pages or ["all"])
        if not a.again and (a.write or a.log):
            done = done_pages(log, ("applied",) if a.write else ("applied", "logged"))
            pages = [p for p in pages if p not in done]
        pages = pages[:left]
        if not pages:
            continue
        why = read_volume(store, progress, vol, pages, a)
        if why:
            break
        left = None if left is None else left - len(pages)


def read_volume(store, progress, vol, pages, a):
    """One volume's part of a batch; returns why it stopped early, or None."""
    items = load_items(store, progress, DOCS / "review_queue.json", vol)
    runs, failed, why = run_pages(store, progress, vol, pages, items, (a.sonnet, a.gemini),
                                  DOCS / "agent_review" if a.write or a.log else None, a.write, a.sample, a.jobs,
                                  suggest=not a.no_suggest, judge=a.opus)
    if a.write:
        write_errata(vol, progress)
    print(f"{vol}: {len(runs)} pages read, {len(failed)} failed{f'; stopped: {why}' if why else ''}.")
    if runs:  # else the report of the run before stays
        REPORTS.mkdir(parents=True, exist_ok=True)
        md = REPORTS / f"{vol}.md"
        md.write_text(report(vol, runs, failed, why), encoding="utf-8")
        print(f"Report: {md}")
    return why


def seed_command(store, a):
    pages, models = page_list(store, a.volume, a.pages)[:a.limit], (a.sonnet, a.gemini)
    out, failed = seed(store, a.volume, pages, models, a.errors, a.jobs, plausible=a.plausible, wrong_scan=a.wrong_scan)
    REPORTS.mkdir(parents=True, exist_ok=True)
    (REPORTS / f"seed_{a.volume}{'_plausible' * a.plausible}{'_wrong_scan' * a.wrong_scan}.json").write_text(
        json.dumps({"read": out, "failed": failed}, ensure_ascii=False, indent=1), encoding="utf-8")
    for m in models:
        got = [r for r in out if r["model"] == m]
        print(f"{m}: {sum(len(r['right']) for r in got)}/{sum(len(r['planted']) for r in got)} planted errors put right "
              f"on {len(got)} pages, {sum(len(r['extra']) for r in got)} other edits, {sum(f['model'] == m for f in failed)} failed")


if __name__ == "__main__":
    main(sys.argv[1:])
