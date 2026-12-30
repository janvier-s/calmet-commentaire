import ref_check as C
import ref_context as R
import bible_refs as B


def test_rewrite_keeps_calmets_label_and_punctuation():
    assert R.rewrite("Psaume 11:7", "Psaumes 9:28") == "Psaume 9:28"
    assert R.rewrite("1 Rois 11:1-3", "3 Rois 11:1-3") == "3 Rois 11:1-3"
    assert R.rewrite("; 49:33.", "Jérémie 49:32", "Jérémie 49:33") == "; 49:32."


def test_rewrite_bare_reference_names_the_book_only_when_it_changes():
    assert R.rewrite("et 12:10", "4 Rois 12:10", "Psaumes 12:10") == "et 4 Rois 12:10"
    assert R.rewrite("12:10", "Psaumes 12:11", "Psaumes 12:10") == "12:11"


def test_book_numbers_offers_the_other_numbers():
    r = B.find_refs("Voyez 1 Rois 11:1-3 .")[0]
    assert {x.book for x in C.book_numbers(r)} == {"2 Rois", "3 Rois", "4 Rois"}


def test_arbitrate_takes_the_verse_that_has_the_quoted_words():
    v = dict(verdict="unsure", written="Amos 6:9", fix="",
             first=dict(fix="Amos 7:9", why="et demolientur excelsa idoli, et sanctificationes Israel desolabuntur"),
             second=dict(fix="Amos 7:2", why="et demolientur excelsa idoli, et sanctificationes Israel desolabuntur"))
    assert R.arbitrate(v) == "Amos 7:9"
    assert R.arbitrate(dict(v, verdict="wrong")) is None


def test_a_reference_written_twice_reuses_its_old_verdict_once(tmp_path, monkeypatch):
    import json
    import ref_context as rc
    at = dict(where="02_exode/page_0100", field="commentary/0/french_commentary", written="Exode 3:4")
    log = {"old": dict(at, verdict="ok", by="m"), "fix": dict(at, written="x", applied="y", verdict="wrong", by="m")}
    (tmp_path / "log.json").write_text(json.dumps(log), encoding="utf-8")
    monkeypatch.setattr(rc, "LOG", tmp_path / "log.json")
    monkeypatch.setattr(rc, "volumes_of", lambda a: ["02_exode"])
    monkeypatch.setattr(rc, "collect", lambda vol: [dict(at, key="n1"), dict(at, key="n2")])
    monkeypatch.setattr(rc, "local", lambda it: False)
    monkeypatch.setattr(rc, "write_review", lambda *a: None)
    rc.main(["02_exode", "--local"])
    out = json.loads((tmp_path / "log.json").read_text(encoding="utf-8"))
    assert "n1" in out and "n2" not in out and "old" not in out


def test_a_run_on_one_volume_keeps_the_other_volumes_review(tmp_path, monkeypatch):
    import json
    old = [dict(where="02_exode/page_0100", field="footnotes[0].text"), dict(where="47_matthieu/page_0002", field="footnotes[1].text")]
    monkeypatch.setattr(R, "REVIEW", tmp_path / "review.json")
    R.REVIEW.write_text(json.dumps(old), encoding="utf-8")
    R.write_review({"k": dict(where="02_exode/page_0200", field="footnotes[0].text", written="Exode 3:4", verdict="unsure")}, ["02_exode"])
    out = json.loads(R.REVIEW.read_text(encoding="utf-8"))
    assert [v["where"] for v in out] == ["02_exode/page_0200", "47_matthieu/page_0002"]
