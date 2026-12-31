import json
import random
import subprocess

import agent_gate as G
import agent_readers as R
import agent_review as A
import pytest
import review_proposals as rp
from review_store import Progress, Store

VOL = "47_matthieu"
F = "commentary[0].french_commentary"
TEXT = "Il voulut la répodier sans bruit, et triby fut là, dit saint Jean, en ce lieu."
ITEM = {"id": f"{VOL}/0186/ocr_word/x", "book_dir": VOL, "page": 186, "kind": "ocr_word", "msg": "répodier", "optional": False}


def answer(edits=(), items=(), problems=(), readable=True, additions=()):
    full = [{"category": "misreading", "printed": "", "note": "n", **e} for e in edits]
    return {"readable": readable, "edits": full, "additions": list(additions), "items": list(items), "problems": list(problems)}


def e(old, new):
    return {"field": F, "old": old, "new": new}


def asker(a, b, opus=None):
    def ask(model, prompt, scan, schema=None):
        ans = {"s": a, "g": b, R.OPUS: opus or {"suggestions": []}}[model]
        if isinstance(ans, Exception):
            raise ans
        return {"answer": ans, "usage": {"cost_usd": 0.01, "output_tokens": 5}, "seconds": 1.0, "cached": False}
    return ask


@pytest.fixture
def st(tmp_path):
    n = tmp_path / "data" / VOL / "normalized"
    n.mkdir(parents=True)
    img = tmp_path / "data" / VOL / "source_images" / "commentaire"
    img.mkdir(parents=True)
    for p in range(180, 200):
        page = {"verses": [], "commentary": [{"commentary_id": 1, "verse_ref": 19, "chapter": 1, "latin_quote": None,
                                              "french_translation": None, "french_commentary": TEXT}], "footnotes": []}
        (n / f"page_{p:04d}.json").write_text(json.dumps(page, ensure_ascii=False, indent=2), encoding="utf-8")
        (img / f"page_{p:04d}.png").write_bytes(b"png%d" % p)
    (tmp_path / "docs").mkdir()
    return Store(tmp_path / "data", tmp_path / "docs")


def go(st, ask, pages=(186,), write=True, items=None, **k):
    pr = Progress(st.data)
    k.setdefault("percent", 100)
    k.setdefault("respell", None)
    out = st.docs / "agent_review" if write or k.pop("out", False) else None
    return A.run_pages(st, pr, VOL, list(pages), items or {}, ("s", "g"), out, write, ask=ask, say=lambda *_: None, **k) + (pr,)


def text(st, page=186):
    return st.read(VOL, page)[0]["commentary"][0]["french_commentary"]


AB = (answer([e("répodier", "répudier"), e("triby", "tribu")]), answer([e("la répodier", "la répudier"), e("triby", "tribut")]))


def test_a_dry_run_leaves_the_page_and_the_review_alone(st):
    before = {p: p.read_bytes() for p in st.data.rglob("*") if p.is_file()}
    runs, failed, why, _ = go(st, asker(*AB), write=False)
    assert runs[0]["status"] == "read" and not failed and not why
    assert before == {p: p.read_bytes() for p in st.data.rglob("*") if p.is_file()}
    assert "répudier" in A.report(VOL, runs, failed, why)


def test_agreed_applies_and_the_rest_goes_to_the_editor(st):
    go(st, asker(*AB, opus={"suggestions": [{"n": 0, "choice": "unsure", "text": "", "reason": "print: tribu"}]}))
    assert text(st) == TEXT.replace("répodier", "répudier")
    items = rp.generated_items(st)
    assert sorted(i["kind"] for i in items) == ["agent_differ", "agent_sample"]
    d = next(i for i in items if i["kind"] == "agent_differ")
    assert [o["label"] for o in d["proposal"]["options"]] == ["s", "g"]
    assert any("Opus: unsure" in w for w in d["proposal"]["why"])
    rp.apply(st, d["proposal"], 1)
    assert "tribut fut" in text(st)
    assert [i["kind"] for i in rp.generated_items(st)] == ["agent_sample"]


def test_opus_settles_and_what_it_settles_is_sampled(st):
    runs, *_ = go(st, asker(*AB, opus={"suggestions": [{"n": 0, "choice": "A", "text": "", "reason": "tribu"}]}))
    assert "tribu fut" in text(st) and [i["kind"] for i in rp.generated_items(st)] == ["agent_sample"] * 2
    log = A.load_log(st.docs / "agent_review", VOL)
    assert A.judged(log, VOL, Progress(st.data), ("settled",)) == (1, 0, 0)


def test_logged_only_every_change_is_a_card_and_the_page_is_untouched(st):
    before = {p: p.read_bytes() for p in st.data.rglob("*") if p.is_file()}
    x = {"section": "footnotes", "after": -1, "number": "a", "latin": "", "french": "", "text": "Genèse 1:1.", "note": ""}
    a, b = AB
    runs, *_ = go(st, asker(dict(a, additions=[x]), dict(b, additions=[x])), write=False, out=True)
    assert runs[0]["status"] == "logged" and before == {p: p.read_bytes() for p in st.data.rglob("*") if p.is_file()}
    items = rp.generated_items(st)
    assert sorted(i["kind"] for i in items) == ["agent_differ", "agent_held", "agent_held"]
    for i in items:
        rp.apply(st, next(j for j in rp.generated_items(st) if j["id"] == i["id"])["proposal"], 0)
    assert not rp.generated_items(st) and "répudier" in text(st) and "tribu fut" in text(st)
    assert st.read(VOL, 186)[0]["footnotes"] == [{"marker": "(a)", "text": "Genèse 1:1."}]


def test_a_missing_entry_is_added_and_can_be_undone(st):
    x = {"section": "commentary", "after": 0, "number": "20", "latin": "NOLI TIMERE.", "french": "Ne craignez point.",
         "text": "Une note entière que la transcription avait perdue.", "note": ""}
    go(st, asker(answer(additions=[x]), answer(additions=[x])))
    d = st.read(VOL, 186)[0]["commentary"]
    assert [(c["commentary_id"], c["verse_ref"], c["chapter"]) for c in d] == [(1, 19, 1), (2, 20, 1)]
    (s,) = rp.generated_items(st)
    rp.apply(st, s["proposal"], 0)
    assert len(st.read(VOL, 186)[0]["commentary"]) == 1 and not rp.generated_items(st)


def test_undoing_a_sampled_change_holds_the_volume(st):
    *_, pr = go(st, asker(*AB))
    log = A.load_log(st.docs / "agent_review", VOL)
    assert not A.held(log, VOL, pr)
    s = next(i for i in rp.generated_items(st) if i["kind"] == "agent_sample")
    rp.apply(st, s["proposal"], 0)
    assert text(st) == TEXT
    pr.set(s["id"], "resolved")
    assert A.judged(log, VOL, pr) == (1, 1, 1) and A.held(log, VOL, pr)


def test_a_card_follows_its_entry_when_one_is_added_above(st):
    go(st, asker(*AB))
    d, v = st.read(VOL, 186)
    d["commentary"].insert(0, dict(d["commentary"][0], french_commentary="Autre."))
    st.save(VOL, 186, d, v)
    assert {i["where"]["index"] for i in rp.generated_items(st)} == {1}


def test_a_page_edited_meanwhile_is_left_alone(st):
    base = asker(*AB)

    def ask(model, *a, **k):
        if model == "g":
            d, v = st.read(VOL, 186)
            d["commentary"][0]["french_commentary"] = "Le propriétaire a corrigé."
            st.save(VOL, 186, d, v)
        return base(model, *a, **k)
    runs, *_ = go(st, ask)
    assert runs[0]["status"] == "stale" and text(st) == "Le propriétaire a corrigé."
    assert not rp.generated_items(st)


def test_the_editor_serves_and_settles_the_cards(st):
    import threading
    import urllib.request
    from review_web import make_server
    go(st, asker(*AB))
    q = st.docs / "review_queue.json"
    q.write_text("[]", encoding="utf-8")
    server, token = make_server(st, q, port=0)
    threading.Thread(target=server.serve_forever, daemon=True).start()

    def call(path, body=None):
        req = urllib.request.Request(f"http://127.0.0.1:{server.server_address[1]}{path}", headers={
            "X-Token": token, "Content-Type": "application/json"}, data=json.dumps(body).encode() if body else None)
        return json.loads(urllib.request.urlopen(req).read())
    try:
        ids = {i["kind"]: i["id"] for i in rp.generated_items(st)}
        assert len(call(f"/api/proposal?id={ids['agent_differ']}")["proposal"]["options"]) == 2
        call("/api/proposal/accept", {"id": ids["agent_differ"], "option": 0})
        assert "tribu fut" in text(st) and "répudier" in text(st)
        p = call(f"/api/proposal?id={ids['agent_sample']}")["proposal"]
        call("/api/proposal/reject", {"id": ids["agent_sample"], "proposal_id": p["id"], "false_positive": True})
    finally:
        server.shutdown()
        server.server_close()
    assert "répudier" in text(st)
    assert A.judged(A.load_log(st.docs / "agent_review", VOL), VOL, Progress(st.data)) == (1, 1, 0)


def test_references_the_print_has_wrong_become_errata(st):
    for p, t in ((186, "Voyez Jérémie 31:15."), (187, "Voyez Jérémie 32:15.")):
        d, v = st.read(VOL, p)
        d["commentary"][0]["french_commentary"] = t
        st.save(VOL, p, d, v)
    say = lambda c: {"suggestions": [{"n": 0, "choice": c, "text": "", "reason": "Rachel pleure en 31:15"}]}
    a = answer([e("31:15", "32:15")])
    *_, pr = go(st, asker(a, a, opus=say("print_error")))
    a = answer([dict(e("32:15", "31:15"), category="print_error", printed="xxxii. 15.")])
    go(st, asker(a, a, opus=say("A")), pages=[187])
    assert text(st) == text(st, 187) == "Voyez Jérémie 31:15."
    got = A.errata(A.load_log(st.docs / "agent_review", VOL), VOL, pr)
    assert [(x["page"], x["printed"], x["text"]) for x in got] == [(186, "32:15.", "31:15."), (187, "32:15.", "31:15.")]


def test_errata_added_by_hand_outlive_a_batch(st, monkeypatch):
    monkeypatch.setattr(A, "DATA", st.data)
    monkeypatch.setattr(A, "DOCS", st.docs)
    f = st.data / VOL / "errata.json"
    row = {"page": 5, "field": "footnotes[0].text", "printed": "x", "text": "y", "why": "z"}
    f.write_text(json.dumps([dict(row, by="hand"), dict(row, page=6)]))
    assert [e["page"] for e in A.write_errata(VOL, Progress(st.data))] == [5]
    assert [e["page"] for e in json.loads(f.read_text())] == [5]


def test_hand_reference_covers_shorter_reader_correction_only_in_same_field(st, monkeypatch):
    monkeypatch.setattr(A, "DATA", st.data)
    monkeypatch.setattr(A, "DOCS", st.docs)
    hand = dict(page=186, field=F, printed="Lévitique 26:4", text="Lévitique 26:41", by="hand")
    (st.data / VOL / "errata.json").write_text(json.dumps([hand]))
    short = dict(page=186, field=F, printed="26:4.", text="26:41.")
    other = dict(short, field="footnotes[0].text")
    monkeypatch.setattr(A, "errata", lambda *args: [short, other])
    assert A.write_errata(VOL, Progress(st.data)) == [hand, other]


def test_opus_is_given_the_verses_in_question(st):
    d, v = st.read(VOL, 186)
    d["commentary"][0]["french_commentary"] = "Voyez Jérémie 31:15. Rachel pleure."
    st.save(VOL, 186, d, v)
    seen, a = [], answer([e("31:15", "32:15")])
    base = asker(a, a)
    go(st, lambda m, prompt, *r, **k: (seen.append(prompt) if m == R.OPUS else None, base(m, prompt, *r, **k))[1])
    assert "Jérémie 31:15" in seen[0] and "Jérémie 32:15" in seen[0] and "Rachel" in seen[0] and "no such verse" not in seen[0]


def test_queue_items_close_only_with_their_edit(st):
    v = lambda n: [{"item": ITEM["id"], "verdict": "fixed", "edits": [n], "note": ""}]
    a, b = AB
    *_, pr = go(st, asker(dict(a, items=v(1)), dict(b, items=v(1))), items={186: [ITEM]})
    assert pr.status(ITEM["id"]) is None
    *_, pr = go(st, asker(dict(a, items=v(0)), dict(b, items=v(0))), pages=[187], items={187: [ITEM]})
    assert pr.status(ITEM["id"]) == "resolved"


def test_false_positive_needs_both(st):
    v = [{"item": ITEM["id"], "verdict": "false_positive", "edits": [], "note": ""}]
    *_, pr = go(st, asker(answer(items=v), answer()), items={186: [ITEM]})
    assert pr.status(ITEM["id"]) is None
    *_, pr = go(st, asker(answer(items=v), answer(items=v)), pages=[187], items={187: [ITEM]})
    assert pr.status(ITEM["id"]) == "false_positive"


def test_a_failed_reader_leaves_the_page_unread(st):
    runs, failed, why, _ = go(st, asker(AB[0], R.ReaderError("bad JSON")))
    assert not runs and 186 in failed and text(st) == TEXT


def test_the_run_stops_on_a_limit_and_on_many_failures(st):
    _, _, why, _ = go(st, asker(R.LimitReached("hit your limit"), AB[1]), pages=range(180, 200), jobs=1)
    assert why.startswith("limit")
    runs, failed, why, _ = go(st, asker(R.ReaderError("x"), AB[1]), pages=range(180, 200), jobs=1)
    assert "pages failed" in why and len(failed) < 20


def test_unreadable_changes_nothing(st):
    runs, *_ = go(st, asker(AB[0], answer(readable=False)))
    assert runs[0]["status"] == "unreadable" and text(st) == TEXT
    assert [i["kind"] for i in rp.generated_items(st)] == ["agent_problem"]


def test_problems_reach_the_editor_and_the_log_keeps_every_run(st):
    p = [{"field": F, "note": "a paragraph is missing"}]
    go(st, asker(answer(problems=p), answer()))
    go(st, asker(answer(), answer()))
    assert [i["msg"] for i in rp.generated_items(st)] == ["a paragraph is missing"]
    assert len(A.load_log(st.docs / "agent_review", VOL)["runs"]) == 2


def test_sample_is_steady_and_near_its_rate():
    es = [{"id": f"{i:08x}"} for i in range(4000)]
    got = [A.sampled(VOL, 1, x, 5) for x in es]
    assert got == [A.sampled(VOL, 1, x, 5) for x in es] and 120 < sum(got) < 280
    assert all(A.sampled(VOL, 1, x, 100) for x in es) and not any(A.sampled(VOL, 1, x, 0) for x in es)


def test_planted_errors_are_scored():
    page = {"verses": [], "footnotes": [], "commentary": [{"french_commentary": (
        "Joseph voyant sa fiancée enceinte ne crut pas pouvoir sans péché demeurer plus longtemps avec elle, suivant "
        "cette parole de la sainte Écriture que nous avons rapportée dans la préface de ce livre et dans la suite.")}]}
    right_text = G.fields(page)[F]
    for n in range(30):
        bad, planted = A.plant(page, 3, random.Random(n))
        assert len(planted) == 3 and G.fields(bad)[F] != right_text
        t, eds = G.fields(bad)[F], []
        for x in planted:  # each error put right with the words around it, as a reader quotes them
            i, j = max(0, x["at"] - 15), x["at"] + len(x["wrong"]) + 15
            right = x["right"] + ("" if x["wrong"] else " ")
            eds.append(e(t[i:j], t[i:x["at"]] + right + t[x["at"] + len(x["wrong"]):j]))
        got, extra = A.score(bad, planted, eds)
        assert len(got) == 3 and not extra, planted
        assert A.score(bad, planted, [])[0] == []
        t = G.fields(bad)[F]
        s = next(x for x in planted if x["wrong"])
        assert not A.score(bad, [s], [e(t[:s["at"] + len(s["wrong"])], t[:s["at"]] + "zzz")])[0]


# ---- readers

def fake(out, code=0, err=""):
    calls = []

    def run(argv, **k):
        calls.append((argv, k))
        return subprocess.CompletedProcess(argv, code, out, err)
    return run, calls


def test_ask_caches_and_hides_the_repository(tmp_path):
    scan = tmp_path / "s.png"
    scan.write_bytes(b"x")
    run, calls = fake(json.dumps({"structured_output": answer(), "usage": {"output_tokens": 3}, "total_cost_usd": 0.2}))
    r = R.ask("sonnet", "read {scan}", scan, cache=tmp_path / "c", run=run)
    assert r["answer"] == answer() and not r["cached"] and r["usage"]["cost_usd"] == 0.2
    assert R.ask("sonnet", "read {scan}", scan, cache=tmp_path / "c", run=run)["cached"] and len(calls) == 1
    argv, k = calls[0]
    assert k["cwd"] in k["input"] and str(tmp_path) not in " ".join(argv) + k["input"]
    R.ask("agy:m", "read {scan}", scan, cache=tmp_path / "c", run=run)
    assert calls[1][0][:3] == ["agy", "--model", "m"] and "scan.png" in calls[1][0][-1]
    scan.write_bytes(b"y")
    assert not R.ask("sonnet", "read {scan}", scan, cache=tmp_path / "c", run=run)["cached"]


def test_bad_answers_are_errors_and_not_cached(tmp_path):
    scan = tmp_path / "s.png"
    scan.write_bytes(b"x")
    for out, exc in (("garbage", R.ReaderError), (json.dumps({"response": "{\"edits\": []}"}), R.ReaderError),
                     (json.dumps({"result": "You've hit your 5-hour limit · resets 7:30am (Europe/Paris)"}), R.LimitReached),
                     (json.dumps({"result": "You've hit your session limit"}), R.LimitReached)):
        with pytest.raises(exc):
            R.ask("sonnet", "p {scan}", scan, cache=tmp_path / "c", run=fake(out)[0])
    assert not (tmp_path / "c").exists()


def test_page_turn_has_separate_verse_context_even_with_commentary(st):
    prev, version = st.read(VOL, 185)
    prev["verses"] = [{"chapter": 13, "verse_number": n, "latin": f"Versus {n}", "french": "texte"}
                      for n in range(28, 32)]
    st.save(VOL, 185, prev, version)
    prompts = []

    def reader(model, prompt, scan):
        prompts.append(prompt)
        return asker(answer(), answer())(model, prompt, scan)

    go(st, reader, write=False)
    assert len(prompts) == 2
    for prompt in prompts:
        assert '"chapter": 13, "verse": 29, "opening": "Versus 29"' in prompt
        assert 'Versus 31' in prompt and 'Versus 28' not in prompt
        assert 'Versus 31' not in prompt.split("ENTRIES:")[-1]


def test_the_vienna_image_is_read_where_it_shows_the_same_edition(tmp_path):
    class Store:
        def scan(self, vol, page):
            return "own scan"
    table = tmp_path / "volumes.json"
    table.write_text('{"19_esther": {"onb": "esther_1712", "offset": 550}, "20_job": {"onb": "job"},'
                     ' "02_exode": {"onb": "esther_1712", "ranges": [[63, 70, 14], [590, 591, 10]]}}')
    img = tmp_path / "esther_1712" / "page_0601.jpg"
    img.parent.mkdir()
    img.write_bytes(b"x")
    best = lambda vol, page: A.best_scan(Store(), vol, page, table, tmp_path)
    assert best("19_esther", 51) == img
    assert best("19_esther", 52) == "own scan"  # image missing
    assert best("20_job", 51) == best("47_matthieu", 51) == "own scan"  # no offset, not mapped
    assert best("02_exode", 591) == img
    assert best("02_exode", 580) == "own scan"  # between two ranges


def test_custom_judge_model_is_used_and_recorded(st):
    seen = []

    def ask(model, prompt, scan, schema=R.SCHEMA):
        seen.append(model)
        if schema == R.SUGGEST:
            return {"answer": {"suggestions": [{"n": 0, "choice": "A", "text": "", "reason": "print"}]},
                    "usage": {"output_tokens": 5, "cost_usd": None}, "seconds": 1.0, "cached": False}
        ans = answer([e("répodier", "répudier")]) if model == "a" else answer()
        return {"answer": ans, "usage": {"output_tokens": 5, "cost_usd": None}, "seconds": 1.0, "cached": False}

    run = A.read_page(st, VOL, 186, [], ("a", "b"), ask=ask, judge="agy:judge")
    assert seen == ["a", "b", "agy:judge"]
    assert run["models"]["opus"] == "agy:judge"
    assert run["entries"][0]["state"] == "settled"
