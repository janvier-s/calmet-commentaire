# Calmet pipeline

`data/<volume>/normalized/page_NNNN.json` is the definitive text. Every script here
reads and writes those files (tracked in the git repo in `data/`), and `export.py`
turns them into the dom-calmet-web data. All locations are in `paths.py`; the books,
their volumes and website slugs are in `books.json`.

Run everything from this folder with `python3` (the editors need Pillow, see below).

## A new book

The full spec, with the conventions and the reasons behind each step: `NEXT_VOLUMES.md`.

1. Seed `normalized/` from `raw_json/commentaire/` (only if it doesn't exist yet).
2. `modernize.py <volume>`: rule-based pre-pass (ſ, common OCR slips).
3. `LLM_BACKEND=claude python3 llm_modernize.py <volume>`: modernize the French with an LLM
   (cached in `cache/llm_cache.json`; run in the foreground).
4. `modernize_inplace.py <volume>`: the spelling rules the LLM pass leaves. Each page gets
   `clean_mechanical.py`'s rules first, then its own (§12 of NEXT_VOLUMES.md says why the order
   matters); `--dry-run` first. `clean_mechanical.py <volume>` alone runs only the first half.
5. `fix_typography.py <volume>`: ſ → s, `&c.` → etc., `&` → et.
6. `normalize_refs.py <volume>`: verse numbers and `verse_ref` to digits, no numbers in verse text.
7. `fix_markers.py <volume>`: footnote calls to `^{(a)}`, Jésus-Christ.
8. `tidy_fields.py <volume>`: underscores, empty annotations, margin years, blank lines.
9. `paragraph_breaks.py <volume>`: numbered points (1°. 2°.) on their own paragraph.
10. Psalms only: `fix_psalm_verses.py`, `psalms_check.py`, `fill_psalm_verses.py`,
   `add_psalm_titles.py` (see NEXT_VOLUMES.md).
11. `assign_chapters.py <book key>`: the `chapter` field on every verse and commentary block
   (export reads it; edit it in the editor). Writes `docs/chapter_check.json` with the places
   it had to decide; they go into the review queue.

## Page checks and book files

Edit the JSON pages in `normalized/` and `intro/<part>/`. The [runbook](RUNBOOK.md)
gives the commands at the start and end of a book.

- `python3 check_pages.py 04_nombres` checks both [page](schema/page.schema.json)
  and [introduction](schema/intro.schema.json) files. `migrate_pages.py 04_nombres`
  previews the changes. Only `--apply` writes them.
- `python3 join_book.py 03_levitique` builds `../exports/03_levitique.json`.
  The file keeps the introduction, verses, comments and notes in separate reading order.
  Each turn records the page, offset and any cut or inserted text. Note IDs include the
  page. The script's opening comment describes the fields and IDs.
- `joined_refs.py` uses the book keys in `books.json` and the Vulgate numbering in
  `bible_refs.py`. For a reference or an unresolved candidate, `text[at:end]` is the
  original wording, counted in Unicode characters. `joined_errata.py` looks for the
  corrected reading within the named page and field. Ambiguous pairs go in `unplaced`.
- Add `--review-refs` to `join_book.py` to get a `.refs.csv` alongside the JSON.
  Each row gives the source page, field, wording, context, the reason for leaving the
  passage unlinked, and `reader` under `decided` once someone has settled it. The answers
  go in the page as `reference_decisions`: see
  [the runbook](RUNBOOK.md#settle-the-open-references-and-the-doubtful-latin).
- `joined_marks.py` adds the layout and languages to each field. `paragraphs` and `lines`
  give the breaks (a line is verse, or the next work in a note). `languages` marks Greek,
  Hebrew and the Latin inside French text. `--review-latin` lists what it cannot tell;
  the answers go in the page as `language_decisions`. Latin of three words or fewer in a
  note is not marked. A comment's `verse_range` gives its verses as numbers.
- Keep calls as `^{(a)}` in page text. The joined field's `calls` gives the start,
  exclusive end, marker and note ID. A note printed without a call can carry an
  `editorial_commentary_id` pointing to its comment on the page. The joined note then
  has an `editorial_target` and `called: false`. TEI links the note to the comment
  without adding a marker to the printed text.
- `python3 tei_book.py 03_levitique --schema /path/to/tei_all.rng` reads that JSON,
  checks the corrected text field by field and writes the XML beside it. The optional
  schema check needs `xmllint`. Page breaks follow the commentary and introduction.
  Verses and notes point to their page by `corresp`. Page numbers are the file numbers.
  A comment is a `div` with its paragraphs as `p`; `lb` is a line of verse, `foreign`
  another language. Bible references use `cRef`, for example `2-paralipomenon.31.5`.

The files in `../exports/` are disposable. The website still uses `export.py`.

## Checks and review

- `footnotes.py run <volume|book|all> … [99-140] [--apply]` (with Pillow: `uv run --no-project --with pillow python …`):
  Bible references written out with Calmet's names and checked against the Vulgate; Hebrew and
  Greek checked against the Hebrew Bible and the Septuagint (`cache/refs/`), the doubtful ones
  read on the scan by Claude; other abbreviations written out (`footnote_glossary.txt`) →
  `docs/footnotes/<volume>.json`. `footnotes.py apply <volume> [99-140]` writes it in, holding
  flagged notes. Claude's answers are cached in `cache/footnote_cache.json`. With
  `FOOTNOTE_BACKEND=agy` (and `AGY_MODEL` to pick a model) the abbreviations are written out by agy
  instead; the scans stay with Claude, and answers Claude already gave are reused.

- `footnote_tags.py run <volume|book|all> … [--local] [--model agy|haiku|both]`: tags each footnote
  (`"tags"` in normalized/: hebrew, greek, verse, fathers, rabbis, versions, classical, commentators,
  title, latin, explanation, abbrev, old-ref, bad-ref, ibid, uncertain) and gives the original title of
  the works it names (`"titles"`). Rules first (the glossary, `footnote_names.txt`); the notes still
  unclear go to agy, then Haiku (cached by text in `cache/footnote_tags_cache.json`). Tags changed by
  hand in the editor are kept on every run (the tagger's own result: `docs/footnotes/tags_auto.json`).
  `footnote_tags.py names` adds the works and authors not yet in `footnote_names.txt` (Haiku, from the
  notes as Calmet printed them beside their written-out form); correct that file by hand.
  `footnote_tags.py stats …` counts the tags. In the editor, "Tags" shows them under each footnote
  (click to add or remove); search `tag:fathers`, `tag:fathers Basile` or `tag:none`.

- `audit_integrity.py` (`first_no_lemma`): the first note of a page with neither `latin_quote` nor
  `french_translation` is normally the end of the page before's note. Flagged when it opens with its
  lemma in capitals (the lemma went into the commentary: a normal issue), or, as optional (`--all`),
  when the page before ended a sentence and it opens a new one that does not start with a name (the
  first word is capitalised mid-sentence more often than not in lower case across the commentary:
  Ézéchiel, Hérodote). Hyphen-cut words at the page turn are `hyphen_cut`'s.

- `sync_continuations.py <volume|book|all> … [--apply] [--verbose]`: a note split over a page turn (or in
  two on the page) is several blocks, each with its own `chapter` and `verse_ref` copied when it was made.
  A block with no lemma and no translation takes those of the block before it, in page order (rule in
  `continuations.py`). Blocks that may open a note of their own (a capital after a full stop) are left
  alone and counted. The editor does the same when you save: a changed chapter or verse_ref goes to the
  blocks that go on from that note, and from the page's last note to the next page's (page editor only).

- `audit_integrity.py` (`missing_start`): the first note of a page opens in lower case, with no lemma, but
  the page before ends on a lemma or translation with no comment (or has no notes): a comment does not
  begin mid-sentence, so its start is missing. Shown in the page-turn editor (page after the turn).

- `seam_check.py <volume> …`: reads every page break for lost or repeated lines
  (agy by default, cached in `cache/seam_cache.json`; `SEAM_BACKEND=claude`, `AGY_MODEL`,
  `AGY_EFFORT=low` for a faster pass) → `docs/seam_check.json`.
- `spellcheck.py scan <volume|book> …`: hunspell (`brew install hunspell`, French dictionary
  in `~/Library/Spelling/fr_FR`) over every French field (cached per word in
  `cache/hunspell_cache.json`) → `docs/hunspell/<volume>.json`. Then
  `spellcheck.py inspect …` (long s, -oit/-oient, trémas, frequent words) and
  `spellcheck.py candidates … [--limit N]` (likely errors by kind, `old_spelling` among them:
  azyle, succez, appella, whose modern form is elsewhere in the text) to read it; both leave out
  Latin (words of the Vulgate), abbreviations and the names in `spellcheck_names.txt`
  (`--all` keeps them). `spellcheck.py context <volume|book> <word> …` shows where a word
  occurs. Report only; a fix goes into `clean_mechanical.fix_spelling` when it is a word for a
  word (an OCR slip, an old spelling), into `modernize_inplace.py` when it depends on the words
  around it (`ferai` → `serai` only in `je ferai leur Dieu`).
- `vulgate_check.py <volume|book|all> … [--apply]`: the Latin of every verse against the Vulgate,
  word by word, edition spellings aside (cœli/caeli, tanquam/tamquam) → `docs/vulgate_check.json`,
  sorted into long s and broken words (`--apply` writes these in, in Calmet's spelling), dropped æ
  (terra/terræ), typos, other readings, verse numbering (the text is a neighbour's) and verses that
  match nothing (a lemma or French in the Latin field). All but the first two are for review.
- `ref_check.py <volume|book|all> … [--apply]`: the commentary's Bible references (chapitre:verset)
  against the Vulgate → `docs/ref_check.json`: verses that do not exist, and Latin quoted with a
  reference that is another verse, each with its candidates (a digit misread, a Roman numeral off,
  the verses around, the verse the quotation is). `--apply` writes in those the quotation settles;
  the rest go to a model (one Haiku call settled a dozen for under a cent) or a reader.
- `ref_context.py <volume|book|all> … [--local|--limit N|--apply]`: every Bible reference (commentary and
  footnotes) checked against the passage it stands in, by agy (`REF_BACKEND=claude` for Claude), with a
  second, blind opinion on each doubt → `docs/ref_context.json` (the log: a rerun asks only what is new
  or changed) and `docs/ref_context_review.json`. `--apply` writes in the fixes both models gave;
  the others become `ref_context` (readings to choose from) and `ref_unsure` (none) issues in the queue.
- `seam_join.py <volume|book|all> … [--apply]`: a lemma or translation the page turn cut off
  (`hyphen_cut` in the queue) goes on in the same field of the next page's first block, taken from
  its french_commentary: the capitals up to the lemma's full stop, the French up to the earliest
  stop near the lemma's length; a repeat over the turn printed once → `docs/seam_join.json`.
  `calmet.py` joins the two halves on export (a word broken by a hyphen too). Also a comment whose
  last line the transcription finished as a sentence and the next page repeats (`period_seam`:
  "aujourd'hui. ‖ d'hui"): the fragment and the made-up words are dropped. Nothing moves between pages.
- `pasted_footnotes.py <volume|book|all> … [--apply]`: footnotes pasted at the end of a comment as
  lines "(a) …" (Jérémie) moved into the page's footnotes.
- `profile_rules.py <volume|book> … [--top N]`: times each rule of
  `clean_mechanical.fix_spelling` on those pages (slowest first, with its line) and lists the
  rules that still change already-cleaned text. Changes no page.
- `audit_integrity.py ../docs/integrity_audit_<date>.json` → that report plus
  `docs/review_queue.json` (missing verses, page breaks, verse_ref order, notes without
  commentary, lemmas without translation, capitals, broken footnote calls, …).
- The scan's OCR in the editor: tick "OCR" above the scan ("Read the scan" runs Kraken on a page not
  yet read, about 15 s; `python3 scan_ocr.py VOLUME [first-last]` reads a whole volume ahead, cached
  in `cache/ocr/`, Kraken in `../.kraken-venv`). Over the scan: red, a word the JSON lacks; amber, a
  different word; dashed, nearly the same; the JSON's words the scan lacks are underlined red in the
  text. Click a box: the word in its field; the caret in a field: its word on the scan; the counter
  goes from flag to flag. Shift-drag (or "Box", then drag) a region of the scan: a to-do for it, drawn
  there whenever the page is open. The running header and "COMMENTAIRE." are left out, unsure
  readings and the footnotes (expanded by design) are not flagged.
- The overlay uses the fixed alignment (`scan_ocr.align(…, fix=True)`): the verses' Latin and French
  columns kept apart, the verse numbers out of the words, the words still unpaired paired again (a
  misread split or joined: two words joined only when they make the word; between the nearest words of
  their own field, as a verse page reads a French line, then a Latin one); a real missing or added word
  stays red in the commentary and the verses' French. No red in the verses' Latin and margin notes, nor
  for a lemma's verse number misread (Y19, VA7): there it was nearly all misreads. "Tesseract" (above the scan, a few seconds) reads the page a second time
  (`python3 tess_ocr.py VOLUME PAGES` ahead; cached in `cache/tess/`, models in `cache/tessdata/`, lat
  and frm downloaded from tessdata_best the first time; `$CALMET_TESSERACT` if not on the PATH): a word
  Kraken garbled is paired by Tesseract's reading, and orange, "both OCRs", is a word both read
  alike and the JSON has otherwise. Presets: "Phase 1", only the red and the italics; "Phase 2", only
  "both OCRs". Diagnostics, writing nothing: `ocr_red_report.py VOLUME [--fix]` counts the red of a
  volume (could pair or not, with a sample); `ocr_reconcile_check.py VOL:PAGE …` sets plain against
  fixed on chosen pages, plants deleted, inserted and replaced words and checks they stay red (exit 1
  if not; a plant in the verses' Latin or margin is listed `out`).
- Words the scan has and the text lacks: `python3 ocr_gaps.py [VOLUME ...]` (seconds; pages Kraken has
  read only) writes `docs/ocr_gaps.json`; the editor shows each as "WORDS MISSING (SCAN)" with the words
  to put in, in modern spelling (`fix_spelling` + `modernize_text`): Accept, Edit or Reject. A run of
  three words or more (two if long), read with confidence; a run opening with a lemma is a whole note
  missing (no proposal: a block to add). Restart the editor to see a new report.
- Italics: Kraken's word boxes are measured for slant (`scan_slant.py`, numpy in the Kraken venv, run
  after each read; italics lean 12-20°, roman about 0°). `ocr_gaps.py` also lists the stretches the
  scan prints in italics and the text has in roman, or the other way (Calmet's own words inside a
  quotation): "ITALICS (SCAN)", with the `_` marks to change; green dotted boxes over the scan, a wavy
  green underline in the text. Commentary, verses' French and chapter intros only (the footnotes are
  written out); a lone word must lean clearly, and words mostly of v, w, x, y, z, k do not count.
- Click a word on the overlay: its place in the text is selected and a menu offers Insert (a missing
  word, or the whole missing run, as the OCR spelled it; Replace when the text has red words there instead), Use the scan's word (diff/near: the letters
  only, punctuation and `_` kept), Make it italic/roman (an ITALICS (SCAN) stretch) and Italic / roman
  (the word alone); italics made next to italics join them (_au_ Dieu → _au Dieu_). Hover a word for its slant. Each change is a plain edit (⌘Z undoes it).
- Work through the queue in the browser: `python3 review_web.py [VOLUME [PAGE]] [--fresh] [filters]`
  (with no book given it resumes where you stopped: the page, and without filters the same filters and
  issue; `--fresh` starts from the first open issue)
  opens the review editor (scan beside text, the page's issues on the left, chapter:verse jump box,
  three themes; anything else typed in that box searches the book's text, accents and case aside, with
  an All books switch: `review_search.py`; the book menu doubles as the book filter, each book with how many issues of the list it
  has; Issue ‹ › wraps round the list; Reopen takes back the last issue marked resolved, false positive or
  skipped; "Highlights" hides the marks an issue puts on the page; selected text gets a small menu: italics,
  copy, cut, paste (with a space after); a click in a field gets Paste alone; page to-dos, for what
  no check finds: "+ To-do" in the issue bar for the page, or "To-do" on and the "+" of a field,
  with one-click presets from `todo_presets.txt` ("Needs rescan"); they are issues of the type
  To-do, Resolved ticks one off, ✕ on its card deletes it; a to-do added while an issue of the page is
  open puts that issue On hold, a status of its own (neither resolved nor a false positive, with its
  button and filter), and opens it again once the to-do is done or deleted). Same filters as before (`--all`, `--kind`, `--category`, `--type`, `--book`,
  `--skipped`, `--resolved`, `--false-positive`, `--all-status`, `--list-fp`); it serves on
  127.0.0.1 only and the printed link carries the session key. Opening an issue marks the words it
  quotes and outlines the field it names (`where` in the queue, from `audit_integrity.py`). Saving a
  page re-runs the audit of its book (`page_audit.py`, 1–3 s): issues no longer found close as
  "fixed on save", new ones appear (the queue file itself changes only with the next full audit).
  A page edited outside the editor (by hand, by an LLM) is loaded again within a couple of seconds and
  its book re-checked the same way, so you only have to look and mark it; with unsaved edits to that
  page it asks first (Keep mine / Reload theirs).
  A page-turn issue opens the page-turn view (`T` from any page, Esc back): the foot of the page over
  the head of the next, both editable, with the text as the site joins it (`review_turns.py`).
  Proposed fixes show word by word with Accept (write and resolve), Edit (into the fields, unsaved)
  and Reject (`review_proposals.py`): `seam_join.py`'s join at a page turn, computed from the pages
  as they are; the held write-outs of `docs/footnotes/<volume>.json` and the candidates of
  `docs/ref_check.json`, which become issues of their own types ("Footnote write-out to check",
  "Verse reference to check"; Reject makes them false positives). Batch: every issue of the type
  chosen in the filters in a table: tick and accept the proposals, or tick any rows (proposal or not) and
  mark them Resolved or False positive; the field an issue points at is a text box in its row (Save n edits
  writes them, one write per page; Resolve saves a ticked row's typed text first). The foot bar marks
  the pages read through, and a chapter bar at its left fills with the share of the current chapter's
  pages reviewed, following the review as you go. The review is kept per book in
  `data/<book>/review.json` (statuses, false positives with what they said, the page to-dos), so
  that volunteers working on different books never touch the same file; the editor folds the old
  shared files (`data/.review_queue_progress.json`, `docs/false_positives.json`,
  `docs/manual_issues.json`) into them when it starts. Commit in `data/` after a session.
  Tests: `uv run --no-project --with pytest python -m pytest tests -q` and `node --test tests/js`.

## Training Kraken (`kraken_set.py`)

Lines of the Old Testament scans (Psalms left out) labelled with the corrected, modernized text, to teach Kraken this
type and this spelling. `lines`, `pick`, `segment`, `write`, and `vienna FOLDER BOOK` for a test set on the Vienna
scans; the rules are at the top of the script. `score MODEL` counts the words a model misreads, old
spellings left aside. Train with `-u NFD`: the present model's accents are separate signs, and without it every é is
learned anew. `cache/kraken_train/queue.sh` does it all in order, after the Vienna OCR; run it again to resume. Everything goes to `cache/kraken_train/`; nothing in `data/` is touched.
Keep the original CATMuS model as a second reading. The model trained on modern spelling can smooth over
what the page has. The default in `scan_ocr.py` is already the trained model. Check which model a local
training queue uses as its starting point before running it.

After a book changes, `python3 kraken_set.py audit "$CALMET_BOOK"` compares the training
labels in `lines.json` with that book’s current text. It reads the saved vocabulary, original
OCR and raw transcription. It writes nothing. A missing match needs a look at the scan
before that line is reused. The check covers previously saved lines, not newly eligible lines.

For a separate Vienna comparison, set `STOCK` to the original CATMuS model path and `FOLDER` to the
book's Vienna folder. From `scripts/`, use a fresh directory in the main checkout's cache.

```sh
export CALMET_KRAKEN_SET="$(mktemp -d "$PWD/cache/kraken-check.XXXXXXXX")"
cp cache/kraken_train/pages.json cache/kraken_train/words.json "$CALMET_KRAKEN_SET/"
CALMET_KRAKEN_MODEL="$STOCK" python3 kraken_set.py vienna "$FOLDER" "$CALMET_BOOK" --limit 12
python3 kraken_set.py score "$STOCK"
python3 kraken_set.py score "$HOME/Data/31.01-calmet/models/calmet-round12.safetensors"
```

The sample uses the offset in `close_book/volumes.json` to stay inside the book and omit training
and validation pages. In a shared folder each book has its own output directory. Both models
read the same labelled lines. To refresh labels after editing the text, rerun the last three
commands in the same directory. To change the model used to select lines, start a new directory.
Labels are modernized, so report word errors separately from differences in spelling and accents.

## Agent review

**Rule for every script that sends scans to Claude (`claude -p`):** set `FORCE_PROMPT_CACHING_5M=1`, as
`agent_readers.py` does. Two pages with Opus cost $0.205 with the default one-hour cache, $0.182 with no cache and
$0.142 with the five-minute one.

`python3 agent_review.py read <volume> <pages>`: Claude Sonnet and Gemini (`agy`) each read the page
against its scan, unseen by the other; `agent_gate.py` compares their corrections and Opus breaks ties. Two of three
settle a change; three of three for numbers, footnote calls and italics; Hebrew, Greek and long cuts
are always left to you. Text missing from the page is added, whole verses and notes included.

- Without an option: only a report, `reports/agent_review/<volume>.md`.
- `--log`: every change becomes an issue in the review editor ("Agent review"); the pages are not touched.
- `--write`: settled changes are saved to the pages; what is open, and a sample of what was applied
  (`--sample`, 5%, twice that for Opus's), go to the editor. On a sampled change, Accept undoes it and Reject confirms it.
- Batches: `read all --write` goes on until an account's limit; the same command later takes up where it
  stopped. `--limit 40` makes a batch of 40 pages. `status all` shows how far it is.
- Accuracy comes before the print: a plain error of the print (a wrong Bible reference above all) is right in our text and goes into `data/<volume>/errata.json`
  (made again from the log after each `--write`, or by `errata <volume>`, which also takes in the cards you accepted).
- `seed <volume> <pages>` plants errors in a copy and measures what each reader finds.

## Publish

1. `python3 export.py <book key …>` or `python3 export.py --published`
2. In dom-calmet-web: `npm run build`, commit, `npm run deploy`.

`check_flow.py <site slug>` checks the exported verses for numbering gaps.

## Other folders

- `cache/`: LLM and seam caches (large; not in git: the answers are attached to the GitHub releases).
- `vulgate/`: the Clementine Vulgate, one JSON per book (a copy of janvier-s/douayrheimsbible's `static/data/vul`; `CALMET_VULGATE` points elsewhere).
- `legacy/studium_v1/`: the earlier raw → normalized scripts.
- `legacy/agy/`: one-off fixes from the agy sessions, kept for reference.
