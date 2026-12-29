"""What two independent readers of a page may change on their own (agent_review.py). No model, no files.

A reader's edit is {field, old, new, category, printed, note}: `old` occurs exactly once in the field.
Edits of the two readers that touch the same or neighbouring words form one *component*; it is agreed
only when both give the same text for the whole of it. An agreed component is still held for the owner
when a guard names a reason (guards()). A third opinion (settle()) decides what two readers left open."""
import difflib
import re
import unicodedata

FIELD = re.compile(r"(verses|commentary|footnotes)\[(\d+)\]\.(\w+)")
HEADINGS = ("book_title", "chapter_title", "chapter_summary", "chapter_intro", "chapter_argument")
SECTIONS = {"verses": ("latin", "french"), "footnotes": ("text",),
            "commentary": ("latin_quote", "french_translation", "french_commentary")}
FRENCH = {"french", "french_translation", "french_commentary", "chapter_summary", "chapter_intro",
          "chapter_argument"}
LONG = 5  # words: a longer addition is text missing from the page; a longer cut is the owner's
ORIENTAL = re.compile(r"[\u0370-\u03ff\u1f00-\u1fff\u0590-\u05ff\ufb1d-\ufb4f]")
NUMBER = re.compile(r"\d+|\b[IVXLCDM]{2,}\b")
CALL = re.compile(r"\^\{[^}]*\}|℣")
CONTEXT = (60, 30, 12)


class BadEdit(ValueError):
    """An edit that cannot be placed."""


def path_of(field):
    """'commentary[0].french_commentary' -> ['commentary', 0, 'french_commentary']; None if not a text field."""
    if field in HEADINGS:
        return [field]
    m = FIELD.fullmatch(field or "")
    if m and m.group(3) in SECTIONS[m.group(1)]:
        return [m.group(1), int(m.group(2)), m.group(3)]
    return None


def fields(page):
    """{field name: text} of every text field of the page the readers may correct (empty ones too)."""
    out = {h: page.get(h) or "" for h in HEADINGS if isinstance(page.get(h), str)}
    for section, names in SECTIONS.items():
        for i, e in enumerate(page.get(section) or []):
            for n in names:
                if isinstance(e.get(n), str) or n in e:
                    out[f"{section}[{i}].{n}"] = e.get(n) or ""
    return out


def place(text, old, new):
    """(start, end, replacement) of an edit in the field, trimmed to what really changes, or None when
    nothing does. The whole field is compared, so the same change quoted with more or fewer words
    around it is placed alike."""
    if not old:
        if text:
            raise BadEdit("empty `old` in a field that has text")
        full = new
    else:
        n = sum(text.startswith(old, i) for i in range(len(text)))
        if n != 1:
            raise BadEdit(f"`old` occurs {n} times")
        full = text.replace(old, new)
    if full == text:
        return None
    s = 0
    while s < min(len(text), len(full)) and text[s] == full[s]:
        s += 1
    k = 0
    while k < min(len(text), len(full)) - s and text[-1 - k] == full[-1 - k]:
        k += 1
    return s, len(text) - k, full[s:len(full) - k]


def _widen(text, s, e):
    """The span grown to whole words."""
    while s > 0 and not text[s - 1].isspace():
        s -= 1
    while e < len(text) and not text[e].isspace():
        e += 1
    return s, e


def _render(text, s, e, edits):
    out, at = [], s
    for a, b, r in sorted(edits):
        out += [text[at:a], r]
        at = b
    return "".join(out + [text[at:e]])


def components(text, a, b):
    """The two readers' placed edits [(start, end, replacement, edit number)] of one field, joined where
    they touch the same or neighbouring words: [{start, end, old, a, b, edits}], a or b None when that
    reader changed nothing there."""
    spans = sorted((*_widen(text, s, e), who, (s, e, r), n)
                   for who, eds in (("a", a), ("b", b)) for s, e, r, n in eds)
    groups = []
    for s, e, who, raw, n in spans:
        if groups and not text[groups[-1]["end"]:s].strip():
            g = groups[-1]
            g["end"] = max(g["end"], e)
        else:
            g = {"start": s, "end": e, "raw": {"a": [], "b": []}, "edits": {"a": [], "b": []}}
            groups.append(g)
        g["raw"][who].append(raw)
        g["edits"][who].append(n)
    out = []
    for g in groups:
        s, e, raw = g["start"], g["end"], g["raw"]
        out.append({"start": s, "end": e, "old": text[s:e], "edits": g["edits"],
                    **{w: _render(text, s, e, raw[w]) if raw[w] else None for w in ("a", "b")}})
    return out


def overlapping(placed):
    """Edit numbers of one reader that contradict each other (they change the same characters)."""
    bad, seq = set(), sorted(placed)
    for (s, e, _, n), (s2, e2, _, m) in zip(seq, seq[1:]):
        if s2 < e or (s, e) == (s2, e2):
            bad |= {n, m}
    return bad


def _words(t):
    return re.findall(r"[^\W_]+", t)


def fold(t):
    """Letters only, long s and accents undone: to compare a printed quote with the modern text."""
    t = unicodedata.normalize("NFD", t.replace("ſ", "s").replace("&", "et").replace("œ", "oe").replace("æ", "ae"))
    return re.sub(r"[\W_]+", "", t).lower()


def nearer_old(printed, old, new):
    """The words quoted from the print are closer to the text as it stands than to the change."""
    p = fold(printed or "")
    if not p or fold(old) == fold(new):
        return False
    near = lambda t: difflib.SequenceMatcher(None, p, fold(t), autojunk=False).ratio()
    return near(old) > near(new)


def respelling(old, new):
    """The same word or words, spelt a little differently (longtems, longtemps)."""
    a, b = _words(old), _words(new)
    return len(a) == len(b) and all(difflib.SequenceMatcher(None, fold(x), fold(y), autojunk=False).ratio() >= 0.8
                                    for x, y in zip(a, b))


GREEK, CUT, SPELL = "Hebrew or Greek", f"more than {LONG} words cut or replaced", "the project's spelling rules would change it back"
EMPTY, TWICE = "a whole field is emptied", "this text already stands on this page or the next one"
VERSE = "a Bible reference changes"  # misread by us, or wrong in the print? Opus has the verses to judge by
FINAL = {GREEK, CUT, SPELL, EMPTY, TWICE}  # the owner's even when all three models agree


def stands(new, around):
    """Much of an addition can be read already in `around` (this page and its neighbours)."""
    t, known = fold(new), fold(around)
    bits = [t[i:i + 30] for i in range(0, max(1, len(t) - 29), 30)]
    return len(t) >= 30 and sum(b in known for b in bits) > 0.3 * len(bits)


def guards(name, text, comp, new, printed=(), respell=None, spelling=False, around="",
           print_error=False):
    """Why a change still goes to the owner ([] when it may apply itself). `respell`: the project's
    spelling rules, a function of a French field's text; `spelling`: every reader who made it calls it a
    modernisation, so the print is expected to be closer to the old text; `around`: what the
    same field holds here and on the neighbouring pages. Text missing from the page is added: the checks on numbers, calls and paragraphs are for
    changes to what is there."""
    old, why = comp["old"], []
    after = text[:comp["start"]] + new + text[comp["end"]:]
    ops = [op for op in difflib.SequenceMatcher(None, _words(old), _words(new), autojunk=False).get_opcodes() if op[0] != "equal"]
    added = [" ".join(_words(new)[k:l]) for op, i, j, k, l in ops if op == "insert" and l - k > LONG]
    missing = bool(added) and all(op[0] == "insert" for op in ops) or not text.strip()
    if ORIENTAL.search(old) or ORIENTAL.search(new):
        why.append(GREEK)
    if not missing and sorted(NUMBER.findall(old)) != sorted(NUMBER.findall(new)):
        refs = [sorted(re.findall(r"\d+:\d+", t)) for t in (old, new)]
        why.append(VERSE if refs[0] and refs[0] != refs[1] else "a number or reference changes")
    if not missing and sorted(CALL.findall(old)) != sorted(CALL.findall(new)):
        why.append("a footnote call or verse sign changes")
    if not after.strip():
        why.append(EMPTY)
    if not missing and old.count("\n") != new.count("\n"):
        why.append("a paragraph break changes")
    if not missing and old.count("_") != new.count("_"):
        why.append("italics change")
    if any(j - i > LONG for _, i, j, _, _ in ops):
        why.append(CUT)
    if any(stands(t, around) for t in added or ([new] if missing else [])):
        why.append(TWICE)
    if not missing and not print_error and not (spelling and respelling(old, new)) and any(nearer_old(p, old, new) for p in printed):
        why.append("the print, as a reader quotes it, is closer to the present text")
    if print_error and VERSE not in why:
        why.append("the print itself is corrected")
    if respell and name.rpartition(".")[2] in FRENCH and respell(text) == text and respell(after) != after:
        why.append(SPELL)
    return why


def anchor(text, s, e):
    """What finds text[s:e] again after edits elsewhere in the field."""
    n = CONTEXT[0]
    return {"before": text[max(0, s - n):s], "after": text[e:e + n]}


def find(text, core, at):
    """(start, end) of `core` between its anchors in the field as it reads now, or None. The context is
    shortened while it still settles on one place."""
    for n in CONTEXT:
        before, after = at["before"][-n:], at["after"][:n]
        whole = before + core + after
        hits = [i for i in range(len(text) - len(whole) + 1) if text.startswith(whole, i)] if whole else []
        if len(hits) == 1:
            s = hits[0] + len(before)
            return s, s + len(core)
        if len(hits) > 1:
            return None
    return None


APPLIED = ("apply", "settled")  # agreed by the two readers; settled by Opus with one of them, or with both


def alike_text(pages, field):
    """What the same field holds across `pages`: an addition found there is a repeat. (A lemma repeats
    its verse, so it is compared with its own comment only.)"""
    path = path_of(field)
    if len(path) == 1:
        return ""
    if path[2] in ("latin_quote", "french_translation"):  # filled from the comment it was run into: a move
        entries = (pages[0] or {}).get("commentary") or []
        return entries[path[1]].get("french_commentary") or "" if path[1] < len(entries) else ""
    return "\n".join(e.get(path[2]) or "" for p in pages for e in (p or {}).get(path[0]) or [])


def decide(page, a, b, respell=None, near=()):
    """The two readers' edits on a page -> (entries, errors).

    entries: [{field, start, end, old, a, b, new, state, why, guard, edits, notes, printed}], state
    `apply` (agreed), `held` (agreed, a guard says why) or `differ`; guard: what the guards say of each
    reader's text. errors: the edits that could not be placed."""
    texts, placed, errors = fields(page), {}, []
    for who, edits in (("a", a), ("b", b)):
        for n, ed in enumerate(edits):
            f = ed.get("field")
            try:
                if f not in texts:
                    raise BadEdit("no such field")
                if not isinstance(ed.get("old"), str) or not isinstance(ed.get("new"), str):
                    raise BadEdit("`old` and `new` must be text")
                p = place(texts[f], ed["old"], ed["new"])
            except BadEdit as e:
                errors.append({"reader": who, "edit": ed, "error": str(e)})
                continue
            if p:
                placed.setdefault(f, {"a": [], "b": []})[who].append((*p, n))
        for f, by in placed.items():
            bad = overlapping(by[who])
            errors += [{"reader": who, "edit": edits[n], "error": "overlaps another edit"} for n in sorted(bad)]
            by[who] = [x for x in by[who] if x[3] not in bad]
    entries = []
    for f, by in placed.items():
        text, around = texts[f], alike_text((page, *near), f)
        for c in components(text, by["a"], by["b"]):
            eds = {w: [src[n] for n in c["edits"][w]] for w, src in (("a", a), ("b", b))}
            printed = {w: " / ".join(str(x.get("printed") or "") for x in eds[w]) for w in eds}
            agreed = c["a"] is not None and c["a"] == c["b"]
            spelling = all(x.get("category") == "spelling" for w in eds for x in eds[w])
            guard = {w: guards(f, text, c, c[w], [printed[v] for v in "ab" if agreed or v == w], respell, spelling, around,
                               any(x.get("category") == "print_error" for x in eds[w]))
                     for w in "ab" if c[w] is not None}
            why = guard["a"] if agreed else []
            entries.append({"field": f, "start": c["start"], "end": c["end"], "old": c["old"], "a": c["a"], "b": c["b"],
                            "state": "differ" if not agreed else "held" if why else "apply", "why": why, "guard": guard,
                            "new": c["a"] if agreed else None, "edits": c["edits"], "printed": printed,
                            "print_error": any(x.get("category") == "print_error" for w in eds for x in eds[w]),
                            "notes": {w: " / ".join(str(x.get("note") or "") for x in eds[w]) for w in eds}})
    return entries, errors


def settle(e):
    """Opus's opinion makes two of three, or three of three. Two of three apply when no guard stands in
    the way; when all three agree only the FINAL guards do. Two that say the text is right leave it ("kept").
    "print_error": the print has what a reader says, but it is Calmet's mistake and the text is right:
    kept, and an erratum (agent_review.errata())."""
    choice = (e.get("opus") or {}).get("choice")
    if choice == "print_error":
        e["state"] = "kept"
        return
    if e["state"] == "held":
        if choice in ("A", "B") and not FINAL & set(e["why"]):
            e["state"] = "settled"
    elif e["state"] == "differ":
        w = {"A": "a", "B": "b"}.get(choice)
        if choice == "keep" or w and e[w] is None:
            if e["a"] is None or e["b"] is None:
                e["state"] = "kept"
        elif w:
            e["why"] = e["guard"][w]
            if not e["why"]:
                e.update(state="settled", new=e[w])


def assemble(page, entries):
    """{field: text once the changes to apply are in}; every entry gets the words around it there, by which
    the editor finds it again."""
    texts, new_texts = fields(page), {}
    for f in dict.fromkeys(e["field"] for e in entries):
        text, out, at, size, here = texts[f], [], 0, 0, []
        for e in sorted((e for e in entries if e["field"] == f), key=lambda e: e["start"]):
            now = e["new"] if e["state"] in APPLIED else e["old"]
            for piece in (text[at:e["start"]], now):
                out.append(piece)
                size += len(piece)
            at = e["end"]
            here.append((e, size - len(now), size))
        final = "".join(out) + text[at:]
        for e, s, end in here:
            e.update(anchor(final, s, end))
        if final != text:
            new_texts[f] = final
    return new_texts


# ---- whole entries missing from the page

NUMBERS = {"verses": "verse_number", "commentary": "verse_ref", "footnotes": "marker"}


def entry_of(page, x):
    """A reader's addition as the page keeps it: (section, after, entry); BadEdit when it cannot be one."""
    section, after, number = x.get("section"), x.get("after"), str(x.get("number") or "").strip()
    if section not in SECTIONS or not isinstance(after, int) or not -1 <= after < len(page.get(section) or []):
        raise BadEdit("no such place")
    t = {k: str(x.get(k) or "").strip() for k in ("latin", "french", "text")}
    if section == "footnotes":
        m = re.fullmatch(r"\(?\s*([^\W_]{1,2}|\*+)\s*\)?", number)
        if not m or not t["text"]:
            raise BadEdit("a footnote needs its letter and text")
        return section, after, {"marker": f"({m.group(1)})", "text": t["text"]}
    if not number.isdigit() or not any(t.values()):
        raise BadEdit("a verse or note needs its number and text")
    near = page[section]
    around = near[after::-1] + near[after + 1:] if after >= 0 else near
    chapter = next((e["chapter"] for e in around if isinstance(e.get("chapter"), int)), page.get("chapter_number"))
    if section == "verses":
        return section, after, {"chapter": chapter, "verse_number": int(number), "latin": t["latin"], "french": t["french"], "annotations": None}
    return section, after, {"commentary_id": None, "verse_ref": int(number), "chapter": chapter, "latin_quote": t["latin"] or None,
                            "french_translation": t["french"] or None, "french_commentary": t["text"]}


def there(page, section, entry):
    """The page has this entry already (a note of the commentary: by its opening words)."""
    n = NUMBERS[section]
    if section == "commentary":
        start = lambda e: fold("".join(e.get(k) or "" for k in SECTIONS[section]))[:40]
        return any(start(e) == start(entry) for e in page.get(section) or [])
    return any(str(e.get(n)) == str(entry[n]) and e.get("chapter") == entry.get("chapter") for e in page.get(section) or [])


def additions(page, a, b, near=()):
    """Entries the readers say are missing -> (added, errors): [{section, after, number, a, b, new,
    state, why, guard}], states as in decide()."""
    found, errors = {}, []
    for w, xs in (("a", a), ("b", b)):
        for x in xs:
            try:
                section, after, entry = entry_of(page, x)
            except BadEdit as e:
                errors.append({"reader": w, "edit": x, "error": str(e)})
                continue
            found.setdefault((section, after, str(entry[NUMBERS[section]])), {}).setdefault(w, entry)
    out = []
    for (section, after, number), by in found.items():
        guard = {}
        for w, entry in by.items():
            text = " ".join(entry.get(k) or "" for k in SECTIONS[section])
            main = {"verses": "french", "commentary": "french_commentary", "footnotes": "text"}[section]
            twice = there(page, section, entry) or stands(entry[main], alike_text((page, *near), f"{section}[0].{main}"))
            guard[w] = [GREEK] * bool(ORIENTAL.search(text)) + [TWICE] * twice
        agreed = "a" in by and by.get("a") == by.get("b")
        why = guard["a"] if agreed else []
        out.append({"section": section, "after": after, "number": number, "a": by.get("a"), "b": by.get("b"), "guard": guard,
                    "why": why, "new": by["a"] if agreed else None, "state": "differ" if not agreed else "held" if why else "apply"})
    return out, errors


def insert(page, added):
    """Put the agreed entries in, in place, the last first so that the others' positions hold."""
    for x in sorted((x for x in added if x["state"] in APPLIED), key=lambda x: -x["after"]):
        page[x["section"]] = with_entry(page.get(x["section"]), x["section"], x["after"] + 1, x["new"])


def with_entry(entries, section, at, entry):
    """The section's list with the entry put in at `at` (None: the one there taken out)."""
    out = list(entries or [])
    out[at:at + (entry is None)] = [] if entry is None else [entry]
    return [dict(e, commentary_id=k) for k, e in enumerate(out, 1)] if section == "commentary" else out


def verdicts(items, a, b, entries):
    """{item id: 'resolved' or 'false_positive'} for the queue items both readers settle alike. `fixed`
    counts only when each reader names the edits that fix it and all of them were applied."""
    state = {w: {n: e["state"] for e in entries for n in e["edits"][w]} for w in "ab"}
    by = {w: {str(v.get("item")): v for v in vs} for w, vs in (("a", a), ("b", b))}
    out = {}
    for it in items:
        va, vb = by["a"].get(it["id"]), by["b"].get(it["id"])
        if not va or not vb or va.get("verdict") != vb.get("verdict"):
            continue
        if va["verdict"] == "false_positive":
            out[it["id"]] = "false_positive"
        elif va["verdict"] == "fixed" and all(
                v.get("edits") and all(state[w].get(n) in APPLIED for n in v["edits"]) for w, v in (("a", va), ("b", vb))):
            out[it["id"]] = "resolved"
    return out
