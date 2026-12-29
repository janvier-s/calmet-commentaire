"""Proposed fixes the editor offers with Accept / Edit / Reject.

A proposal is {id, item, title, why, flags, sure, options: [{label, changes: [{vol, page, path, old,
new}]}]}: each change sets one field (path = [section, index, field]) that must still read `old`.
They come from footnotes.py's held write-outs (docs/footnotes/<vol>.json) and ref_check.py's candidates
(docs/ref_check.json), which become queue items of their own kinds, and from seam_join.py at a page
turn (review_turns.py), computed from the pages as they are now; and from good_proposals.py
(docs/good_proposals/<vol>.json): the Good_Calmet edition's readings, with the Good crop and its boxes.
"""
import hashlib
import json
import re
from collections import defaultdict

from review_store import KIND_LABELS, Conflict
from review_turns import TURN_KINDS, seam_proposal, turn_of

FIELD = re.compile(r"(\w+)\[(\d+)\]\.(\w+)")


def _md5(*parts):
    return hashlib.md5("\0".join(str(x) for x in parts).encode()).hexdigest()[:8]


_reports = {}  # path -> ((mtime, size), parsed): ocr_gaps.json (11 MB) is read by four makers


def _read_json(path):
    """A report, parsed once while it stays the same on disk; the makers only read it."""
    try:
        st = path.stat()
        key = (st.st_mtime_ns, st.st_size)
        hit = _reports.get(path)
        if hit and hit[0] == key:
            return hit[1]
        data = json.loads(path.read_text(encoding="utf-8"))
        _reports[path] = (key, data)
        return data
    except (OSError, ValueError):
        return None


def _page_of(where):
    """'vol/page_0194' -> (vol, 194)."""
    vol, _, stem = where.partition("/")
    return vol, int(stem[5:9])


def _footnote_items(store, vol, pages=None):
    report = _read_json(store.docs / "footnotes" / f"{vol}.json")
    out = []
    for n in (report or {}).get("notes") or []:
        if n.get("proposed") in (None, n.get("text")):
            continue
        page = int(n["page"][5:9])
        if pages is not None and page not in pages:
            continue
        notes = (store._load(vol, page) or {}).get("footnotes") or []  # gone or malformed: nothing
        i = next((i for i, f in enumerate(notes)
                  if f.get("marker") == n["marker"] and f.get("text") == n["text"]), None)
        if i is None:  # written out or edited since
            continue
        iid = f"{vol}/{page:04d}/footnote_writeout/{_md5(n['marker'], n['text'])}"
        out.append({"id": iid, "book_dir": vol, "page": page, "kind": "footnote_writeout", "optional": False,
                    "msg": f"{n['marker'] or ''} {n['text'][:80]} → {n['proposed'][:80]}".strip(),
                    "where": {"section": "footnotes", "index": i, "field": "text"},
                    "proposal": {"id": iid, "item": iid, "title": "Footnote write-out", "why": n.get("why") or [],
                                 "flags": n.get("flags") or [], "sure": False,
                                 "options": [{"label": "write-out", "changes": [
                                     {"vol": vol, "page": page, "path": ["footnotes", i, "text"],
                                      "old": n["text"], "new": n["proposed"]}]}]}})
    return sorted(out, key=lambda it: it["page"])


def _ref_items(store, volumes, pages=None):
    report = _read_json(store.docs / "ref_check.json")
    out = []
    for r in (report or {}).get("items") or []:
        m = FIELD.fullmatch(r.get("field") or "")
        if not r.get("candidates") or not m:
            continue
        vol, page = _page_of(r["where"])
        if vol not in volumes or (pages is not None and page not in pages):
            continue
        section, i, name = m.group(1), int(m.group(2)), m.group(3)
        entries = (store._load(vol, page) or {}).get(section) or []
        old = entries[i].get(name) if i < len(entries) else None
        if not isinstance(old, str) or old.count(r["written"]) != 1:
            continue
        iid = f"{vol}/{page:04d}/ref_candidate/{_md5(r['field'], r['written'])}"
        options = [{"label": c[0], "changes": [{"vol": vol, "page": page, "path": [section, i, name], "old": old,
                                                "new": old.replace(r["written"], c[0])}]} for c in r["candidates"]]
        out.append({"id": iid, "book_dir": vol, "page": page, "kind": "ref_candidate", "optional": False,
                    "msg": f"{r['written']}: {r['kind']} — “…{(r.get('context') or '')[-80:]}”",
                    "where": {"section": section, "index": i, "field": name},
                    "proposal": {"id": iid, "item": iid, "title": f"Verse reference {r['written']}",
                                 "why": [r["kind"]], "flags": [], "sure": False, "options": options}})
    return out


def _gap_items(store, volumes, pages=None):
    """Words the scan has and the field lacks (docs/ocr_gaps.json, ocr_gaps.py), while the field still
    reads as it did around the place."""
    import scan_ocr
    report = _read_json(store.docs / "ocr_gaps.json")
    out = []
    for g in (report or {}).get("gaps") or []:
        if g["vol"] not in volumes or (pages is not None and g["page"] not in pages) or scan_ocr.OUT_OF_SCOPE.fullmatch(g["path"]):
            continue  # the verses' Latin and margin: not reviewed against the scan
        path = g["path"].split("/")
        o = store._load(g["vol"], g["page"]) or {}
        for k in path:
            o = (o[int(k)] if int(k) < len(o) else None) if isinstance(o, list) and k.isdigit() else (o or {}).get(k)
        if not isinstance(o, str):
            continue
        pos = g["pos"] if o[:g["pos"]].endswith(g["before"]) and o[g["pos"]:].startswith(g["after"]) else None
        if pos is None and o.count(g["before"] + g["after"]) == 1:
            pos = o.index(g["before"] + g["after"]) + len(g["before"])
        if pos is None or g["text"] in o:  # the field changed there, or the words are in
            continue
        vol, page = g["vol"], g["page"]
        iid = f"{vol}/{page:04d}/ocr_gap/{_md5(g['path'], g['before'], g['ocr'])}"
        where = {"section": path[0], "index": int(path[1]), "field": path[2]} if len(path) == 3 else \
            {"section": "heading", "index": 0, "field": path[0]}
        change = {"vol": vol, "page": page, "path": [path[0], int(path[1]), path[2]] if len(path) == 3 else path,
                  "old": o, "new": scan_ocr.insert(o, pos, g["text"])}
        if g.get("note"):  # a whole note: a block to add by hand
            out.append({"id": iid, "book_dir": vol, "page": page, "kind": "ocr_gap", "optional": False, "scan_box": g.get("box"),
                        "msg": f"A whole note missing? The scan has, after “…{g['before'][-40:]}”: “{g['ocr']}”",
                        "where": where})
            continue
        out.append({"id": iid, "book_dir": vol, "page": page, "kind": "ocr_gap", "optional": False, "scan_box": g.get("box"),
                    "msg": f"The scan has “{g['ocr']}” after “…{g['before'][-40:]}”", "where": where,
                    "proposal": {"id": iid, "item": iid, "title": "Words missing (from the scan's OCR)",
                                 "why": ["Kraken reads these words on the scan; the text lacks them"],
                                 "flags": [], "sure": False, "options": [{"label": "put them in", "changes": [change]}]}})
    return out


def _field_text(store, r):
    path = r["path"].split("/")
    o = store._load(r["vol"], r["page"]) or {}
    for k in path:
        o = (o[int(k)] if int(k) < len(o) else None) if isinstance(o, list) and k.isdigit() else (o or {}).get(k)
    return o if isinstance(o, str) else None


def _locate(o, r):
    """Where the entry's words are in the field `o` now: r's a..b if they still read so, else found by the
    text around, the _italics_ marks left out (an italic accepted nearby adds marks and shifts every offset
    after it, and they enter the 30 letters of context): (a, b) or None."""
    if o[r["a"]:r["b"]] == r["old"] and o[:r["a"]].endswith(r["before"]):
        return r["a"], r["a"] + len(r["old"])
    if o.count(r["before"] + r["old"] + r["after"]) == 1:
        a = o.index(r["before"] + r["old"] + r["after"]) + len(r["before"])
        return a, a + len(r["old"])
    idx = [i for i, ch in enumerate(o) if ch != "_"]
    plain = "".join(o[i] for i in idx)
    old = r["old"].replace("_", "")
    if not old:
        return None
    before, after = r["before"].replace("_", ""), r["after"].replace("_", "")
    # the context loses a letter at its far end for each mark that came into it
    for bl, al in ((len(before), len(after)), (max(0, len(before) - 10), max(0, len(after) - 10))):
        needle = before[len(before) - bl:] + old + after[:al]
        if plain.count(needle) == 1:
            s = plain.index(needle) + bl
            return idx[s], idx[s + len(old) - 1] + 1
    return None


def italic_item(store, r, iid=None):
    """The queue item of one ocr_gaps.json italics entry against the field as it reads now, or None when
    the words are gone or already as the scan has them. Its proposal keeps the entry (`scan`), so that
    it can be made again against a field changed since (see fresh_proposal)."""
    from page_text import italic_runs, toggle_italics
    o = _field_text(store, r)
    if o is None:
        return None
    ab = _locate(o, r)
    if ab is None:  # the field changed there
        return None
    a, b = ab
    path = r["path"].split("/")
    italic = {i for x, y in italic_runs(o)[0] for i in range(x, y)}
    letters = [i for i in range(a, b) if o[i].isalnum()] or [i for i in range(a, b) if o[i] not in "_ \t\n"]  # a bracket alone
    if all((i in italic) == (r["to"] == "italic") for i in letters):  # done already
        return None
    t = toggle_italics(o, a, b) if r["to"] == "roman" or not all(i in italic for i in letters) else None
    if not t or t[0] == o:
        return None
    vol, page = r["vol"], r["page"]
    iid = iid or f"{vol}/{page:04d}/ocr_italic/{_md5(r['path'], r['before'], r['old'])}"
    where = {"section": path[0], "index": int(path[1]), "field": path[2]} if len(path) == 3 else \
        {"section": "heading", "index": 0, "field": path[0]}
    change = {"vol": vol, "page": page, "path": [path[0], int(path[1]), path[2]] if len(path) == 3 else path,
              "old": o, "new": t[0]}
    word = r["old"].replace("_", "").rstrip(" \t;:?!.,")
    said = "in italics; the text has it in roman" if r["to"] == "italic" else "in roman; the text has it in italics"
    kind = "ocr_italic"
    scan = {k: r[k] for k in ("vol", "page", "path", "a", "b", "old", "before", "after", "to") if k in r}
    scan["slant"] = r.get("slant")
    return {"id": iid, "book_dir": vol, "page": page, "kind": kind, "optional": False, "scan_box": r.get("box"),
            "msg": f"The scan prints “{word}” {said}", "where": where, "key": italic_key(r),
            "proposal": {"id": iid, "item": iid, "title": "Italics as on the scan", "word": word, "scan": scan,
                         "why": [f"The words lean {r['slant']}° on the scan" if r["to"] == "italic"
                                 else f"The words stand upright on the scan ({r['slant']}°)"],
                         "flags": [], "sure": False,
                         "options": [{"label": "italicize" if r["to"] == "italic" else "make roman",
                                      "changes": [change]}]}}


def italic_key(r):
    """What an italics entry stays when marks come into its context or its words (an italic accepted near
    it, the page scanned again): its words and 20 letters each side, without marks."""
    strip = lambda t: t.replace("_", "")
    return "|".join((r["vol"], str(r["page"]), r["path"], r["to"], strip(r["before"])[-20:], strip(r["old"]),
                     strip(r["after"])[:20]))


def fresh_proposal(store, p):
    """A scan italics proposal made again against the field as it reads now (its `old` is the whole
    field, stale once another italic on the field was accepted): the proposal, or None when the words
    are gone or already as the scan has them. Other proposals come back as they are."""
    if not p or not p.get("scan"):
        return p
    it = italic_item(store, p["scan"], p["id"])
    return it and dict(it["proposal"], item=p.get("item", p["id"]))


def _italic_items(store, volumes, pages=None):
    """Words the scan prints in italics and the field in roman, or the other way (docs/ocr_gaps.json),
    while the field still reads so there."""
    report = _read_json(store.docs / "ocr_gaps.json")
    out = []
    for r in (report or {}).get("italics") or []:
        if r["vol"] not in volumes or (pages is not None and r["page"] not in pages):
            continue
        it = italic_item(store, r)
        if it:
            out.append(it)
    return out


def _scan_field(store, r):
    """The field an ocr_gaps.json entry is about, its `where` and its change path; the place a..b found
    again (by the text around) if the field changed elsewhere: (o, a, where, path) or None."""
    path = r["path"].split("/")
    o = store._load(r["vol"], r["page"]) or {}
    for k in path:
        o = (o[int(k)] if int(k) < len(o) else None) if isinstance(o, list) and k.isdigit() else (o or {}).get(k)
    if not isinstance(o, str):
        return None
    a = r["a"] if o[r["a"]:r["b"]] == r["old"] and o[:r["a"]].endswith(r["before"]) else None
    if a is None and o.count(r["before"] + r["old"] + r["after"]) == 1:
        a = o.index(r["before"] + r["old"] + r["after"]) + len(r["before"])
    if a is None:
        return None
    where = {"section": path[0], "index": int(path[1]), "field": path[2]} if len(path) == 3 else \
        {"section": "heading", "index": 0, "field": path[0]}
    return o, a, where, [path[0], int(path[1]), path[2]] if len(path) == 3 else path


def _differ_items(store, volumes, pages=None):
    """A word the scan prints, read with confidence, where the text has another (docs/ocr_gaps.json); `ocr_both`
    when Tesseract reads it as Kraken does (the strongest of them, reviewed first)."""
    report = _read_json(store.docs / "ocr_gaps.json")
    out = []
    for r in (report or {}).get("differs") or []:
        if r["vol"] not in volumes or (pages is not None and r["page"] not in pages):
            continue
        got = _scan_field(store, r)
        if not got:
            continue
        o, a, where, cpath = got
        vol, page = r["vol"], r["page"]
        kind = "ocr_both" if r.get("both") else "ocr_word"
        iid = f"{vol}/{page:04d}/{kind}/{_md5(r['path'], r['before'], r['old'], r['new'])}"
        new = o[:a] + r["new"] + o[a + len(r["old"]):]
        why = "Both are French: a slip of the text, or a word the modernization changed?" if r["known"] \
            else "The text's word is not French; the scan's is"
        whys = [why] + (["Kraken and Tesseract both read it this way"] if r.get("both") else [])
        out.append({"id": iid, "book_dir": vol, "page": page, "kind": kind, "optional": True, "scan_box": r.get("box"),
                    "msg": f"The scan has “{r['ocr']}” where the text has “{r['old']}”", "where": where,
                    "proposal": {"id": iid, "item": iid, "title": "A word as on the scan", "word": r["old"],
                                 "why": whys, "flags": [], "sure": False,
                                 "options": [{"label": f"“{r['new']}”", "changes": [
                                     {"vol": vol, "page": page, "path": cpath, "old": o, "new": new}]}]}})
    return out


def _unscanned_items(store, volumes, pages=None):
    """Runs of the text's words the scan does not have (docs/ocr_gaps.json): added, or another page's."""
    import scan_ocr
    report = _read_json(store.docs / "ocr_gaps.json")
    out = []
    for r in (report or {}).get("unscanned") or []:
        if r["vol"] not in volumes or (pages is not None and r["page"] not in pages) or scan_ocr.OUT_OF_SCOPE.fullmatch(r["path"]):
            continue  # the verses' Latin and margin: not reviewed against the scan
        got = _scan_field(store, r)
        if not got:
            continue
        o, a, where, cpath = got
        vol, page = r["vol"], r["page"]
        b = a + len(r["old"])
        left, right = o[:a].rstrip(" "), o[b:].lstrip(" ")
        new = left + (" " if left and right and right[0] not in ",.;:!?)" else "") + right
        iid = f"{vol}/{page:04d}/ocr_unscanned/{_md5(r['path'], r['before'], r['old'])}"
        said = (f"The text runs on past the scan's page: “{r['old'][:80]}” (the next page's?)" if r.get("end")
                else f"The scan does not have “{r['old'][:80]}”")
        out.append({"id": iid, "book_dir": vol, "page": page, "kind": "ocr_unscanned", "optional": False, "scan_box": r.get("box"),
                    "msg": said, "where": where,
                    "proposal": {"id": iid, "item": iid, "title": "Words not on the scan", "word": r["old"][:40],
                                 "why": ["Kraken reads the words round them, not these"], "flags": [], "sure": False,
                                 "options": [{"label": "take them out", "changes": [
                                     {"vol": vol, "page": page, "path": cpath, "old": o, "new": new}]}]}})
    return out


def _context_items(store, volumes, pages=None):
    """References both models checked against their context and did not settle together
    (docs/ref_context_review.json, ref_context.py): `ref_context` with the readings they gave as options,
    `ref_unsure` with none. The ones they agreed on are written in by `ref_context.py --apply`."""
    import ref_context as RC
    report = _read_json(store.docs / "ref_context_review.json")
    out = []
    for r in report or []:
        m = FIELD.fullmatch(r.get("field") or "")
        vol, page = _page_of(r["where"])
        if not m or vol not in volumes or (pages is not None and page not in pages):
            continue
        section, i, name = m.group(1), int(m.group(2)), m.group(3)
        entries = (store._load(vol, page) or {}).get(section) or []
        old = entries[i].get(name) if i < len(entries) else None
        if not isinstance(old, str) or old.count(r["written"]) != 1:
            continue
        fixes = []
        for f in (r.get("fix"), (r.get("first") or {}).get("fix"), (r.get("second") or {}).get("fix"), (r.get("third") or {}).get("fix")):
            if f and f != r["written"] and f not in fixes:
                fixes.append(f)
        options = []
        for f in fixes:
            new = RC.rewrite(r["written"], f, r.get("ref") or "")
            if new and new != r["written"]:
                options.append({"label": f, "changes": [{"vol": vol, "page": page, "path": [section, i, name], "old": old,
                                                         "new": old.replace(r["written"], new)}]})
        kind = "ref_context" if options else "ref_unsure"
        iid = f"{vol}/{page:04d}/{kind}/{_md5(r['field'], r['written'], r.get('why') or '')}"
        said = f"{r['written']}: {r.get('why') or ''}"
        it = {"id": iid, "book_dir": vol, "page": page, "kind": kind, "optional": False, "msg": said,
              "where": {"section": section, "index": i, "field": name}}
        if options:
            it["proposal"] = {"id": iid, "item": iid, "title": f"Verse reference {r['written']}",
                              "why": [r.get("why") or "the context does not fit"], "flags": [], "sure": False,
                              "options": options}
        out.append(it)
    return out


def _good_items(store, volumes, pages=None):
    """good_proposals.py's proposals (docs/good_proposals/<vol>.json) whose fields still read `old`; each
    carries its Good_Calmet crop and boxes (proposal["good"]) for the card to show."""
    out = []
    for vol in volumes:
        report = _read_json(store.docs / "good_proposals" / f"{vol}.json")
        for p in (report or {}).get("proposals") or []:
            c = p["options"][0]["changes"][0]
            page = c["page"]
            if pages is not None and page not in pages:
                continue
            section, i, name = c["path"]
            entries = (store._load(vol, page) or {}).get(section) or []
            if i >= len(entries) or entries[i].get(name) != c["old"]:
                continue  # edited or written since
            out.append({"id": p["item"], "book_dir": vol, "page": page, "kind": "good_variant", "optional": False,
                        "msg": f"{c['old'][:70]} → {c['new'][:70]}",
                        "where": {"section": section, "index": i, "field": name},
                        "proposal": {k: p[k] for k in ("id", "item", "title", "why", "flags", "sure", "options", "good")
                                     if k in p} | {"good_text": p.get("good_text")}})
    return sorted(out, key=lambda it: it["page"])


def _good_note_msg(d):
    ns = d.get("notes") or {}
    gs, js = ns.get("good") or [], ns.get("json") or []
    cut = lambda t: (t or "").replace("\n", " ")[:80]
    marks = lambda xs: " + ".join((x.get("marker") or x.get("mark") or "?") for x in xs)
    if d["kind"] == "note_added":
        return f"Good adds a note {marks(gs)}: {cut(gs[0]['text'] if gs else '')}"
    if d["kind"] == "note_dropped":
        return f"Good has no note {marks(js)}: {cut(js[0]['text'] if js else '')}"
    if d["kind"] == "notes_merged":
        return f"Good merges notes {marks(js)} into {marks(gs)}"
    return f"Good splits note {marks(js)} into {marks(gs)}"


def good_note_entries(store, vol):
    """good_proposals.py's pairing differences of a volume (notes Good adds, drops, merges, splits)."""
    report = _read_json(store.docs / "good_proposals" / f"{vol}.json")
    return (report or {}).get("pairing") or []


def good_note_settled(d, links):
    """Whether a hand link takes in one of the difference's notes (the rest waits for good_notes.py's rerun)."""
    import good_links as gl
    ns = d.get("notes") or {}
    return any(gl.touches(e, ns.get("good") or [], ns.get("json") or []) for e in links)


def _good_note_items(store, volumes, pages=None):
    """Notes the Good_Calmet pairing found added, dropped, merged or split (good_proposals.py's `pairing`), as
    good_note items until a hand link (docs/good_notes_links/<vol>.json, good_links.py) settles one of their
    notes: linking closes the item at once, no rerun of good_notes.py needed."""
    import good_links as gl
    out = []
    for vol in volumes:
        entries = good_note_entries(store, vol)
        links = gl.load(vol, store.docs) if entries else []
        for d in entries:
            if (pages is not None and d["page"] not in pages) or good_note_settled(d, links):
                continue
            js = [j for j in (d.get("notes") or {}).get("json") or [] if j["page"] == d["page"]]
            it = {"id": f"{vol}/{d['page']:04d}/good_note/{d['id']}", "book_dir": vol, "page": d["page"],
                  "kind": "good_note", "optional": False, "msg": _good_note_msg(d), "good_note": d}
            if js:
                it["where"] = {"section": "footnotes", "index": js[0]["index"], "field": "text"}
            out.append(it)
    return sorted(out, key=lambda it: it["page"])


AGENT_WHY = {"agent_differ": "The readers do not agree. Reject keeps the present text.",
             "agent_held": "The readers agree; not applied yet. Reject keeps the present text.",
             "agent_sample": "Already applied. Accept undoes it; Reject says the change was right."}


def _agent_kind(e, run):
    """The card an entry of the log becomes, or None: applied and not in the sample, or left as it was."""
    if e["state"] in ("differ", "held"):
        return "agent_differ" if e["state"] == "differ" else "agent_held"
    if run["status"] == "logged":  # nothing was written: the owner applies it
        return None if e["state"] == "kept" else "agent_held"
    if e.get("sample"):
        return "agent_differ" if e["state"] == "kept" else "agent_sample"
    return None


def _agent_card(vol, page, kind, e, run, where, options, msg):
    names, opus = run["models"], e.get("opus") or {}
    iid = f"{vol}/{page:04d}/{kind}/{e['id']}"
    why = [AGENT_WHY[kind], *e["why"]]
    for w in "ab":
        if e[w] is not None and "notes" in e:
            why.append(f"{names[w]}: {e['notes'][w]} (print: {e['printed'][w]})")
    if opus:
        why.append(f"Opus: {opus['choice']}: {opus['reason']}")
    return {"id": iid, "book_dir": vol, "page": page, "kind": kind, "optional": False, "msg": msg,
            **({"where": where} if where else {}),
            "proposal": {"id": iid, "item": iid, "title": KIND_LABELS[kind].capitalize(), "why": why, "flags": [], "sure": False,
                         "options": [{"label": label, "changes": [dict(vol=vol, page=page, **c)]} for label, c in options]}}


def _agent_entry(data, texts, vol, page, kind, e, run):
    """The card of a changed passage, found again by the words around it; None once it reads otherwise."""
    import agent_gate as G
    core = e["new"] if kind == "agent_sample" else e["old"]
    # an entry added or deleted above it moves the field: looked for in the others of its sort
    alike = [f for f in texts if re.sub(r"\d+", "", f) == re.sub(r"\d+", "", e["field"])]
    found = [(f, at) for f in alike if (at := G.find(texts[f], core, e))]
    here = [x for x in found if x[0] == e["field"]] or found
    if len(here) != 1:
        return None
    field, at = here[0]
    text, path, names = texts[field], G.path_of(field), run["models"]
    if kind == "agent_sample":
        opts = [("undo: put back the text before", e["old"])]
    elif kind == "agent_held":
        opts = [("agreed", e["new"])]
    else:
        opts = [(names[w], e[w]) for w in ("a", "b") if e[w] is not None]
        opus = e.get("opus") or {}
        if opus.get("choice") == "other" and opus["text"] and opus["text"] not in [t for _, t in opts]:
            opts.append(("Opus", opus["text"]))
    was = data.get(path[0]) if len(path) == 1 else data[path[0]][path[1]].get(path[2])
    where = dict(zip(("section", "index", "field"), path)) if len(path) == 3 else None
    return _agent_card(vol, page, kind, e, run, where,
                       [(label, {"path": path, "old": was, "new": text[:at[0]] + t + text[at[1]:]}) for label, t in opts],
                       " | ".join(f"{core[:60]} → {t[:60] or '(nothing)'}" for _, t in opts))


def _agent_added(data, vol, page, kind, x, run):
    """The card of a whole entry missing from the page (or put in, for a sample): its change is the
    section's whole list."""
    import agent_gate as G
    section, now = x["section"], data.get(x["section"]) or []
    body = lambda e: [e.get(k) or None for k in (G.NUMBERS[section], *G.SECTIONS[section])]
    if kind == "agent_sample":
        k = next((k for k, e in enumerate(now) if body(e) == body(x["new"])), None)
        if k is None:
            return None
        opts = [("undo: take it out again", {"path": [section], "old": now, "new": G.with_entry(now, section, k, None)})]
    else:
        entries = [("agreed", x["new"])] if kind == "agent_held" else [(run["models"][w], x[w]) for w in "ab" if x[w]]
        if any(G.there(data, section, e) for _, e in entries) and G.TWICE not in x["why"] + sum(x["guard"].values(), []):
            return None  # put in since
        k = min(x["after"] + 1, len(now))
        opts = [(label, {"path": [section], "old": data.get(section), "new": G.with_entry(now, section, k, e)}) for label, e in entries]
    near = {"section": section, "index": min(max(x["after"], 0), len(now) - 1), "field": G.SECTIONS[section][-1]} if now else None
    return _agent_card(vol, page, kind, x, run, near, opts, f"missing from {section}: {x['number']}")


def _agent_items(store, volumes, pages=None):
    """agent_review.py's log (docs/agent_review/<vol>.json): what its readers left open, what was only logged,
    and the sample of applied changes to judge. An entry whose words are no longer there was settled by hand."""
    import agent_gate as G
    out = {}
    for vol in volumes:
        runs = (_read_json(store.docs / "agent_review" / f"{vol}.json") or {}).get("runs") or []
        last = {run["page"]: k for k, run in enumerate(runs)}
        for k, run in enumerate(runs):
            page = run["page"]
            if (run["status"] not in ("applied", "logged", "unreadable") or pages is not None and page not in pages
                    or run["status"] == "logged" and last[page] != k):  # read again since
                continue
            data = store._load(vol, page) or {}
            texts = G.fields(data)
            for p in run["problems"]:
                path = G.path_of(p["field"])
                iid = f"{vol}/{page:04d}/agent_problem/{_md5(run['read'], p['field'], p['note'])}"
                out[iid] = {"id": iid, "book_dir": vol, "page": page, "kind": "agent_problem", "optional": False, "msg": p["note"],
                            **({"where": dict(zip(("section", "index", "field"), path))} if path and len(path) == 3 else {})}
            for e in run["entries"]:
                card = (kind := _agent_kind(e, run)) and _agent_entry(data, texts, vol, page, kind, e, run)
                if card:
                    out[card["id"]] = card
            for x in run["added"]:
                card = (kind := _agent_kind(x, run)) and _agent_added(data, vol, page, kind, x, run)
                if card:
                    out[card["id"]] = card
    return list(out.values())


def json_notes_near(store, vol, page, reach=2):
    """The normalized footnotes of the pages around `page`: [{page, index, marker, text}]."""
    out = []
    for p in range(page - reach, page + reach + 1):
        for i, fn in enumerate((store._load(vol, p) or {}).get("footnotes") or []) if p >= 1 else []:
            out.append({"page": p, "index": i, "marker": fn.get("marker"), "text": fn.get("text") or ""})
    return out


def good_notes_near(store, vol, page, reach=2):
    """The Good_Calmet notes of the Good pages matched to the scan pages around `page`, as good_notes.py reads
    them (Flash's transcription, else Kraken's): [{pdf, pdf_page, mark, n, text, src_page, printed, boxes}]."""
    import good_notes as gn
    out, seen = [], set()
    for p in range(page - reach, page + reach + 1):
        for crop in store.good_pages(vol, p) if p >= 1 else []:
            pdf, pp = crop.parent.name, int(crop.stem[5:9])
            if (pdf, pp) in seen:
                continue
            seen.add((pdf, pp))
            ns = gn.agy_notes(pdf, pp)
            if ns is None:
                ns = gn.page_notes(pdf, pp) if gn.gk.cache_path(pdf, pp).exists() else []
            for k, n in enumerate(ns):
                out.append({"pdf": pdf, "pdf_page": pp, "mark": n["mark"], "n": k, "text": n["text"], "src_page": p,
                            "printed": gn.gv.printed_page(pdf, pp),
                            "boxes": [b for x in n["words"] for b in x.get("boxes", [x["box"]])]})
    return out


ITALIC_KINDS = ("ocr_italic",)
GENERATED_KINDS = ("good_note", "good_variant", "footnote_writeout", "ref_candidate", "ref_context", "ref_unsure", "ocr_gap", "ocr_italic", "ocr_italic_word", "ocr_both", "ocr_word", "ocr_unscanned",
                   "agent_differ", "agent_held", "agent_sample", "agent_problem")


class _Snapshot:
    """The store as one pass of generated_items reads it: each page parsed once, however many report
    entries point at it (the makers only read them); everything else goes to the store."""

    def __init__(self, store):
        self._store, self._pages = store, {}

    def __getattr__(self, name):
        return getattr(self._store, name)

    def _load(self, vol, page):
        key = (vol, page)
        if key not in self._pages:
            self._pages[key] = self._store._load(vol, page)
        return self._pages[key]


def generated_items(store, volumes=None, pages=None):
    """Queue items for the write-outs, reference candidates and OCR gaps and italics that still apply."""
    store = _Snapshot(store)
    volumes = list(volumes if volumes is not None else store.volumes())
    pset = set(pages) if pages is not None else None
    out = []
    for vol in volumes:
        out += _footnote_items(store, vol, pset)
    vset = set(volumes)
    return (out + _ref_items(store, vset, pset) + _context_items(store, vset, pset) + _gap_items(store, vset, pset) + _italic_items(store, vset, pset)
            + _differ_items(store, vset, pset) + _unscanned_items(store, vset, pset) + _good_items(store, vset, pset)
            + _good_note_items(store, vset, pset) + _agent_items(store, volumes, pset))



def proposal_for(store, progress, item):
    """The item's proposal, or None (none, or rejected)."""
    p = item.get("proposal")
    if p is None and item["kind"] in TURN_KINDS:
        t = turn_of(store, item)
        p = t and seam_proposal(store, *t)
        if p:
            p = dict(p, item=item["id"])
    if p and progress.status("proposal:" + p["id"]) == "rejected":
        return None
    return p


def apply(store, proposal, option=0, edited=None):
    """Write one option of a proposal. Every field must still read `old`, or nothing is written."""
    changes = proposal["options"][option]["changes"]
    by_page = defaultdict(list)
    for k, c in enumerate(changes):
        by_page[(c["vol"], c["page"])].append((c, edited[k] if edited is not None else c["new"]))
    loaded = {}
    for (vol, page), cs in by_page.items():
        data, version = store.read(vol, page)
        for c, _ in cs:
            if len(c["path"]) == 1:  # a heading field
                if data.get(c["path"][0]) != c["old"]:
                    raise Conflict(data, version)
                continue
            section, i, name = c["path"]
            entries = data.get(section) or []
            if i >= len(entries) or entries[i].get(name) != c["old"]:
                raise Conflict(data, version)
        loaded[(vol, page)] = (data, version)
    out = {}
    for (vol, page), cs in by_page.items():
        data, version = loaded[(vol, page)]
        for c, new in cs:
            if len(c["path"]) == 1:
                data[c["path"][0]] = new
                continue
            section, i, name = c["path"]
            data[section][i][name] = new
        d, v = store.save(vol, page, data, version)
        out[page] = {"data": d, "version": v}
    return {"pages": out}
