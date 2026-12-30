import kraken_set as K


def line(read, text, raw=(), known=()):
    texts, index = K.text_index([K.plain(text)])
    return K.label(read, texts, index, {K.letters(w) for w in raw}, {K.letters(w) for w in known})


def test_spelling_is_modernized():
    assert line("il étoit dans le tems de Moyse,", "Or il était dans le temps de Moïse, qui") == (
        "il était dans le temps de Moïse,", 0)


def test_a_misreading_is_corrected():
    assert line("toures les villes de Juda", "toutes les villes de Juda") == ("toutes les villes de Juda", 1)


def test_a_change_of_word_drops_the_line():
    assert line("la sorte de ses villes", "la forte de ses villes", known=["sorte"])[0] is None
    assert line("la sorte de ses villes", "la forte de ses villes", raw=["forte"], known=["sorte"])[0]
    assert line("un ver ou un vermisseau de terre", "un ver ou un vermillon de terre", known=["vermisseau"])[0] is None


def test_a_word_both_readings_have_is_what_the_page_has():
    assert line("étoient menteuses, c’est la phrase", "étaient mensongères, c'est la phrase", raw=["menteuses"])[0] is None


def test_words_cut_at_the_line_ends():
    assert line("tie de la Bata¬", "cette partie de la Batanée, qu'on")[0] == "tie de la Bata¬"
    assert line("née, qu’on appela Gaulan", "la Batanée, qu'on appela Gaulan")[0] == "née, qu’on appela Gaulan"


def test_a_half_word_misread_is_not_completed():
    assert line("truics; ou, il les jettera", "seront détruits ; ou, il les jettera")[1] == "cut word"
    assert line("Jettez les yeux sur", "5. Jetez les yeux sur")[1] == "number not read"
    assert line("5. Jettez les yeux sur", "5. Jetez les yeux sur")[0] == "5. Jetez les yeux sur"


def test_calls_and_italics():
    assert line("saint Hilaire (4) ont même", "_saint Hilaire_^{(b)} ont même avancé")[0] == "saint Hilaire (b) ont même"
    assert line("saint Hilaire (k) ont même", "_saint Hilaire_^{(b)} ont même avancé")[1] == "call differs"


def test_rewritten_or_missing_words_drop_the_line():
    assert line("Genes. XLVIII. 19. & seq.", "Genèse 48:19 et suivants.")[0] is None
    assert line("il ne vint pas dans la ville", "il vint dans la ville")[0] is None


def test_sets_do_not_share_pages():
    kept = {f"{b}/{i:04d}": [{"fixed": i % 2}] * K.LEAST for b in ("01_a", "02_b", "19_h") for i in range(40)}
    s = K.choose(kept, ("19_h",), (6, 4, 20), 5)
    assert [len(s[k]) for k in ("test", "val", "train")] == [11, 4, 20]
    assert not set(s["test"]) & set(s["train"] + s["val"]) and not set(s["val"]) & set(s["train"])
    assert not any(p.startswith("19_h") for p in s["train"] + s["val"])


def test_alto_keeps_only_labelled_lines():
    ln = '<TextLine ID="%s" HPOS="10" VPOS="%d" WIDTH="100" HEIGHT="20" BASELINE="1 2 3 4"/>'
    xml = f'<alto xmlns="{K.NS[1:-1]}"><Layout><TextBlock>{ln % ("a", 10)}{ln % ("b", 50)}</TextBlock></Layout></alto>'
    out, n = K.alto(xml, [{"box": [10, 51, 100, 20], "label": "été", "read": "", "fixed": 0}])
    assert n == 1 and 'ID="b"' in out and 'ID="a"' not in out and 'CONTENT="été"' in out


def test_a_vienna_page_finds_its_text():
    pages = {"page_0001.json": {K.letters(w) for w in ("terre", "Seigneur")},
             "page_0002.json": {K.letters(w) for w in ("Jourdain", "montagne")}}
    assert K.nearest("la montagne du Jourdain ; Seigneur", pages) == ("page_0002.json", 2 / 3)


def test_score_leaves_old_spelling_aside():
    assert K.compare("il étoit dans le tems", "il était dans le temps")[:2] == (0, 5)
    assert K.compare("toures les villes", "toutes les villes")[:2] == (1, 3)
    assert K.compare("les villes", "toutes les villes")[:2] == (1, 3)
    assert K.compare("abc", "abd")[2:] == (1, 3)
    assert K.compare("e\u0301te\u0301", "été") == (0, 1, 0, 3)


def test_vienna_shared_volume_excludes_siblings_and_training_before_sampling(tmp_path):
    folder = "15_esdras_tobie_judith_esther_1712"
    images = [tmp_path / f"page_{n:04d}.jpg" for n in range(1, 760)]
    pages = {f"page_{n:04d}.json" for n in range(35, 166)}
    used = {"18_judith/0060", "18_judith/0132"}
    eligible = K.vienna_sample(folder, "18_judith", images, pages, used, 200)
    assert eligible == [images[i-1] for i in range(427, 558) if i not in (452, 524)]
    sample = K.vienna_sample(folder, "18_judith", reversed(images), pages, used, 12)
    assert len(set(sample)) == 12 and set(sample) <= set(eligible)
    assert sample[0] < images[440] and sample[-1] > images[542]


def test_vienna_sample_follows_the_page_ranges(tmp_path):
    images = [tmp_path / f"page_{n:04d}.jpg" for n in range(280, 312)]
    pages = {f"page_{n:04d}.json" for n in range(268, 280)}
    got = K.vienna_sample("02_exode_levitique_1717_2e_ed", "02_exode", images, pages, {"02_exode/0269"}, 99)
    assert [int(i.stem[5:]) for i in got] == [292, 294, 295, 298, 308, 309]  # 272, 273 and 275-277 have no image


def test_score_missing_line_is_counted_even_if_ids_change():
    want = {"one": "la ville", "two": "de Juda"}
    assert K.score_lines(want, {"two": "de Juda"}) == [("la ville", ""), ("de Juda", "de Juda")]
    assert K.score_lines(want, {"a": "la ville"}) == [("la ville", "la ville"), ("de Juda", "")]
    assert K.score_lines(want, {}) == [("la ville", ""), ("de Juda", "")]


def test_replacing_judith_preserves_other_books_in_the_same_folder(tmp_path):
    out = tmp_path / "volume" / "18_judith"
    esther = str(out.parent / "19_esther" / "page_0620.xml")
    old_tobit = str(out.parent / "page_0040.xml")
    previous = [esther, old_tobit, str(out.parent / "page_0430.xml"), str(out / "page_0450.xml")]
    assert K.keep_other_books(previous, out, [str(out / "page_0430.xml")]) == [esther, old_tobit]


def test_audit_checks_only_saved_training_labels_and_writes_nothing(tmp_path, monkeypatch, capsys):
    import json
    for key in ("OUT", "DATA", "OCR_CACHE"):
        monkeypatch.setattr(K, key, tmp_path)
    for folder in ("normalized", "raw_json/commentaire", "."):
        path = tmp_path / "book" / folder / "page_0132.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("{}")
    (tmp_path / "pages.json").write_text(json.dumps({"train": ["book/0132", "other/0001"], "val": ["book/0001"]}))
    old = [{"box": [1, y, 100, 20], "label": t} for y, t in enumerate(["kept", "les propositions", "lost"])]
    (tmp_path / "lines.json").write_text(json.dumps({"book/0132": old}))
    current = [dict(old[1], label="ses propositions"), old[0]]
    monkeypatch.setattr(K, "label_page", lambda vol, name: (current, {}))
    before = {p: p.read_bytes() for p in tmp_path.rglob("*") if p.is_file()}
    K.audit("book")
    report = capsys.readouterr().out
    assert "3 saved labels, 1 changed, 1 unmatched" in report
    assert "ses propositions" in report and "kept" not in report
    assert before == {p: p.read_bytes() for p in tmp_path.rglob("*") if p.is_file()}
