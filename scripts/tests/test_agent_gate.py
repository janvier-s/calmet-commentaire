import agent_gate as G


def page(text="Il voulut la répodier sans bruit, et triby fut là.", **k):
    c = {"latin_quote": None, "french_translation": None, "french_commentary": text}
    return {"verses": [], "commentary": [c], "footnotes": [], **k}


F = "commentary[0].french_commentary"


def ed(old, new, field=F, printed="", **k):
    return {"field": field, "old": old, "new": new, "printed": printed, **k}


def one(text, a, b, **k):
    entries, errors = G.decide(page(text), a, b, **k)
    return entries, errors, G.assemble(page(text), entries).get(F, text)


def test_same_change_quoted_differently_applies():
    es, err, new = one("Il voulut la répodier sans bruit.", [ed("répodier", "répudier")], [ed("la répodier sans", "la répudier sans")])
    assert [e["state"] for e in es] == ["apply"] and not err
    assert new == "Il voulut la répudier sans bruit."


def test_insertion_placed_alike_from_either_side():
    es, _, new = one("qu'elle fût prostituée", [ed("qu'elle", "qu'elle se")], [ed("fût", "se fût")])
    assert [e["state"] for e in es] == ["apply"] and new == "qu'elle se fût prostituée"


def test_one_reader_alone_changes_nothing():
    es, _, new = one("Il voulut la répodier.", [ed("répodier", "répudier")], [])
    assert es[0]["state"] == "differ" and es[0]["b"] is None and new == "Il voulut la répodier."


def test_a_wide_edit_equals_two_small_ones():
    es, _, new = one("les roi grand sont", [ed("les roi grand", "les rois grands")], [ed("roi", "rois"), ed("grand", "grands")])
    assert [e["state"] for e in es] == ["apply"] and new == "les rois grands sont"


def test_part_of_a_wide_edit_is_not_agreement():
    es, _, new = one("les roi grand sont", [ed("les roi grand", "les rois grands")], [ed("roi", "rois")])
    assert [e["state"] for e in es] == ["differ"] and new == "les roi grand sont"


def test_a_disputed_neighbour_holds_the_agreed_word():
    es, _, new = one("les roi grand sont", [ed("roi", "rois")], [ed("roi", "rois"), ed("grand", "grands")])
    assert [e["state"] for e in es] == ["differ"] and new == "les roi grand sont"


def test_agreed_and_disputed_apart():
    t = "Il voulut la répodier sans bruit, et triby fut là."
    es, _, new = one(t, [ed("répodier", "répudier"), ed("triby", "tribu")], [ed("répodier", "répudier"), ed("triby", "tribut")])
    assert [e["state"] for e in es] == ["apply", "differ"]
    assert new == "Il voulut la répudier sans bruit, et triby fut là."
    e = es[1]
    s, end = G.find(new, e["old"], e)
    assert new[s:end] == "triby"


def test_old_must_occur_once():
    _, err, new = one("un mot, un mot", [ed("mot", "lot")], [ed("mot", "lot")])
    assert len(err) == 2 and new == "un mot, un mot"
    _, err, _ = one("aaa", [ed("aa", "b")], [])  # overlapping occurrences count
    assert "2 times" in err[0]["error"]


def test_unknown_and_reference_fields_are_refused():
    es, err, _ = one("x", [ed("1", "2", field="commentary[0].verse_ref"), ed("x", "y", field="commentary[7].french_commentary")], [])
    assert not es and len(err) == 2


def test_contradictory_edits_of_one_reader_are_dropped():
    es, err, new = one("la répodier", [ed("répodier", "répudier"), ed("la répodier", "la réparer")], [ed("répodier", "répudier")])
    assert len(err) == 2 and es[0]["state"] == "differ" and new == "la répodier"


def held(text, old, new, **k):
    es, _, out = one(text, [ed(old, new, **k)], [ed(old, new, **k)])
    assert es[0]["state"] == "held" and out == text, es
    return es[0]["why"]


def test_guards():
    assert held("Genèse 12:3", "12:3", "13:3") == [G.VERSE]
    assert held("Psaume XII dit", "XII", "XIII") == ["a number or reference changes"]
    assert held("les Hébreux. ^{(a)} Ou", "^{(a)}", "^{(b)}") == ["a footnote call or verse sign changes"]
    assert held("fin. Début", "fin. Début", "fin.\nDébut") == ["a paragraph break changes"]
    assert held("il dit va", "dit", "_dit_") == ["italics change"]


def test_a_long_cut_is_held():
    assert G.CUT in held("a b c d e f g h i", "b c d e f g h", "h")


MISSING = "Tobie, saint Pierre et saint Jude marquent la même chose ^{(b)} au chapitre XII."


def test_missing_text_is_added_with_its_calls_and_numbers():
    es, _, new = one("Il le dit. Ensuite il vint.", [ed("Il le dit.", "Il le dit.\n" + MISSING)], [ed("dit. Ensuite", "dit.\n" + MISSING + " Ensuite")])
    assert [e["state"] for e in es] == ["apply"], es[0]["why"]
    assert new == "Il le dit.\n" + MISSING + " Ensuite il vint."


def test_text_that_stands_nearby_is_not_added_twice():
    e = [ed("Il le dit.", "Il le dit. " + MISSING)]
    es, _, new = one("Il le dit.", e, e, near=[page("Suite. " + MISSING)])
    assert es[0]["why"] == [G.TWICE] and new == "Il le dit."
    es, _, _ = one("Il le dit. Puis. " + MISSING, e, e)
    assert es[0]["why"] == [G.TWICE]


def test_a_translation_run_into_the_comment_is_not_doubled():
    t = "Les enfants du Royaume seront jetés dans les ténèbres extérieures."
    e = ed("", t, field="commentary[0].french_translation")
    es, _, _ = one(t + " Les Juifs sont ces enfants.", [e], [e])
    assert es[0]["why"] == [G.TWICE]


def opus(e, choice):
    e["opus"] = {"choice": choice, "text": "", "reason": ""}
    G.settle(e)
    return e["state"], e["new"]


def test_two_of_three_settle_a_disagreement():
    mk = lambda b: one("et triby fut", [ed("triby", "tribu")], b)[0][0]
    assert opus(mk([]), "A") == ("settled", "tribu")
    assert opus(mk([]), "B")[0] == "kept" and opus(mk([]), "keep")[0] == "kept"
    assert opus(mk([]), "unsure")[0] == "differ" and opus(mk([]), "other")[0] == "differ"
    both = [ed("triby", "tribut")]
    assert opus(mk(both), "B") == ("settled", "tribut")
    assert opus(mk(both), "keep")[0] == "differ"  # both readers saw an error there


def test_numbers_need_all_three():
    n = [ed("12", "13")]
    assert opus(one("au verset 12 dit", n, [])[0][0], "A")[0] == "differ"
    assert opus(one("au verset 12 dit", n, n)[0][0], "A") == ("settled", "13")
    assert opus(one("au verset 12 dit", n, n)[0][0], "keep")[0] == "held"


def test_a_verse_reference_the_print_has_wrong_is_kept():
    n = [ed("31:15", "32:15")]
    mk = lambda b=n: one("Jérémie 31:15.", n, b)[0][0]
    assert opus(mk(), "print_error")[0] == "kept" and opus(mk([]), "print_error")[0] == "kept"
    assert opus(mk(), "A") == ("settled", "32:15.")  # misread by us: all three read the print so
    assert opus(mk([]), "A")[0] == "differ"


def test_the_print_is_corrected_only_when_all_three_agree():
    for text, old, new in (("les Hébreux font venus", "font", "sont"), ("Jérémie 32:15.", "32:15", "31:15")):
        e = [ed(old, new, printed=old, category="print_error")]
        assert opus(one(text, e, e)[0][0], "A")[0] == "settled"
        assert opus(one(text, e, [])[0][0], "A")[0] == "differ"
        assert one(text, e, e)[0][0]["state"] == "held"


def test_hebrew_and_greek_apply_like_any_word():
    g = [ed("λόγος", "λόγον")]
    assert one("dit λόγος ici", g, g)[0][0]["state"] == "apply"
    assert opus(one("dit λόγος ici", g, [])[0][0], "A") == ("settled", "λόγον")


def add(section="footnotes", after=0, number="b", **k):
    return {"section": section, "after": after, "number": number, "latin": "", "french": "", "text": "", **k}


def test_missing_entries_go_in_place():
    p = page("Il dit.", footnotes=[{"marker": "(a)", "text": "Genèse 1:1."}, {"marker": "(c)", "text": "Exode 2:2."}],
             verses=[{"chapter": 3, "verse_number": 4, "latin": "Et", "french": "Et"}])
    p["commentary"][0].update(commentary_id=1, chapter=3)
    xs = [add(text="Lévitique 20:10."), add("verses", 0, "5", latin="Dixit.", french="Il dit."),
          add("commentary", -1, "3", latin="DIXIT.", text="Une note entière qui manquait au début de cette page.")]
    out, err = G.additions(p, xs, [dict(x) for x in xs])
    assert not err and {x["state"] for x in out} == {"apply"}, out
    G.insert(p, out)
    assert [f["marker"] for f in p["footnotes"]] == ["(a)", "(b)", "(c)"]
    assert [(v["chapter"], v["verse_number"]) for v in p["verses"]] == [(3, 4), (3, 5)]
    assert [(c["commentary_id"], c.get("verse_ref")) for c in p["commentary"]] == [(1, 3), (2, None)]


def test_an_entry_already_there_or_malformed_is_not_added():
    p = page("Il dit.", footnotes=[{"marker": "(b)", "text": "Genèse 1:1."}])
    out, _ = G.additions(p, [add(text="Exode 2:2.")], [add(text="Exode 2:2.")])
    assert out[0]["state"] == "held" and out[0]["why"] == [G.TWICE]
    _, err = G.additions(p, [add(text=""), add(after=9, text="x"), add("verses", -1, "douze", latin="x"), add("problems", 0)], [])
    assert len(err) == 4


def test_a_rewrite_the_print_does_not_support_is_held():
    why = held("il vint au temple", "vint", "monta", printed="vint au temple")
    assert why == ["the print, as a reader quotes it, is closer to the present text"]


def test_a_modernisation_both_call_spelling_applies():
    e = ed("longtems", "longtemps", printed="long-tems", category="spelling")
    es, _, new = one("fort longtems après", [e], [e])
    assert es[0]["state"] == "apply" and new == "fort longtemps après"
    es, _, _ = one("fort longtems après", [e], [dict(e, category="misreading")])
    assert es[0]["state"] == "held"


def test_another_word_called_spelling_is_still_held():
    assert held("il vint au temple", "vint", "monta", printed="vint au temple", category="spelling")


def test_spelling_rules_hold_an_old_spelling():
    respell = lambda s: s.replace("étoit", "était")
    es, _, new = one("il était là", [ed("était", "étoit")], [ed("était", "étoit")], respell=respell)
    assert es[0]["why"] == ["the project's spelling rules would change it back"] and new == "il était là"


def test_an_empty_field_is_filled():
    p = page("x", verses=[{"latin": "Et", "french": None}])
    e = ed("", "Et il dit", field="verses[0].french")
    es, _ = G.decide(p, [e], [e])
    assert G.assemble(p, es) == {"verses[0].french": "Et il dit"}


def test_find_refuses_two_places():
    assert G.find("mot mot", "mot", {"before": "", "after": ""}) is None


def test_verdicts():
    items = [{"id": i} for i in ("fp", "fix", "nofix", "split", "alone")]
    es, _, _ = one("la répodier et triby", [ed("répodier", "répudier"), ed("triby", "tribu")], [ed("répodier", "répudier")])
    v = lambda i, verdict, edits=(): {"item": i, "verdict": verdict, "edits": list(edits)}
    a = [v("fp", "false_positive"), v("fix", "fixed", [0]), v("nofix", "fixed", [1]), v("split", "fixed", [0]), v("alone", "false_positive")]
    b = [v("fp", "false_positive"), v("fix", "fixed", [0]), v("nofix", "fixed", [0]), v("split", "false_positive")]
    assert G.verdicts(items, a, b, es) == {"fp": "false_positive", "fix": "resolved"}
