# Closing a book

For an agent that closes one volume on its own. Genesis was the first (December 2026). Follow the steps
in order; each has a command, a "done when" and the decisions that are yours. Seeding and modernizing
a new volume comes before this (`NEXT_VOLUMES.md` §4, steps 1 to 13, and §10 for writing out
footnotes). Add what a book teaches to "Lessons" at the end.

## How to work

**Decide yourself** whatever the scans, the Vulgate or the rules below settle. **Stop and ask** when:
- the two scans disagree, or neither can be read, and the choice changes the meaning;
- following the print would break a rule below, or the print looks wrong and nothing settles it;
- a step would spend money or a large share of a usage limit (the agent review, any script that
  calls a model), delete something that is not in git, push, publish or post.

Ask once, with all the open questions together, and go on with whatever does not depend on the answer.

**Rules for the text**
- Content as close to the printed page as possible; modern spelling and Calmet's updated wording stay
  (`README.md` conventions). Never reorder or renumber notes or verses.
- A plain mistake of the print is corrected: a wrong Bible reference, a letter wrong on both scans.
  List each one.
- Greek and Hebrew are copied from the print, not from a modern or Septuagint edition. No vowel points
  in Hebrew.
- Footnotes are written out in French; Latin quotations stay Latin.
- No em dashes outside quoted source text.
- Change only what you have seen on a scan or checked in the Vulgate. List the rest in `TODO.md`.

**Git.** Work on a branch `close-<volume>`. Commit after each step, naming only your own paths (the
tree may hold someone else's uncommitted work). No pull request per step: merge into `main` once, when
the book is done. `raw_json` and `cache/` are not in git: copy a folder to `~/Data/31.01-calmet/`
before editing it.

**Report at the end:** counts per step, what you decided on your own where a reader might disagree,
what stays open, what was not checked.

## Setup

Run from `scripts/`, with `export CALMET_BOOK=<volume>` (e.g. `18_judith`). Use a `python3` whose Pillow
has libraqm (the system one does; `uv run --with pillow` does not), or Hebrew cannot be drawn.
Work files go in an empty scratch directory `W`, never in the repository.

**Which edition.** Our scans (`data/`, JesusMarie) are a mixed set: the first edition only for Genesis,
Numbers to Deuteronomy, and Ezra to Esther. For another book a difference from the Vienna scan may be
a real difference between editions: ask before applying it. See `docs/editions/README.md`.

## 1. Vienna reading

1. Images: `$CALMET_ONB` or `/Volumes/muzik4djay/commentary/archive/calmet_onb/<folder>/` (the SD card
   must be in; `python3 fetch_onb.py <folder>=<id>` fetches a missing folder).
2. `python3 onb_ocr.py <folder> [first-last]` -> `cache/onb_ocr/<folder>/`. Hours; run it in the background; it
   resumes. A folder can hold several books.
3. Add the volume to `close_book/volumes.json` (`onb` folder), then
   `python3 close_book/book.py offset` and write the number in as `offset`.
4. `python3 close_book/book.py check`.

**Done when** `check` lists no page you cannot explain (a missing or doubled leaf shifts the offset:
ask if it shifts for a whole run of pages).

## 2. The print's errata

Look in `raw_json/fin/`, `source_images/fin/` and the last page images of the Vienna volume. A shared volume
may keep the errata under its last book, with no JSON transcription. Read the images: a transcribed summary missed entries in Genesis. Apply them
**before** comparing. The errata wins over the print's reading.

**Done when** every entry for this book is applied or already right.

## 3. Footnotes (most of the errors are here)

The write-out pass had replaced many Greek notes with other wording or nonsense, and put one note's
text in another. Look at **every** note with Greek, Hebrew or Latin, and every flagged reference.

```sh
python3 close_book/notes.py greek $W      # also: hebrew, latin, all; add page numbers to redo some
python3 close_book/refs.py $W/refs.json   # reference notes whose numbers or names differ from raw_json
```

Each sheet shows the print with our text under it. Read about 8 notes at a time; enlarge every doubtful
one before changing it (crop the image tighter). `<kind>.json` lists the notes whose place was not found:
they show the whole footnote area. Then:
- look for empty notes (two Hebrew letters is a real note);
- check that each sheet's note really is that marker's: a note can hold its neighbour's text;
- a changed number in a classical or patristic reference is likely an error; in a Bible reference it is
  usually a deliberate correction (step 6);
- clear the `old-ref`, `abbrev` and `bad-ref` tags (`footnote_tags.py`), writing abbreviations out. In
  Genesis most of these tags were stale, not errors.

**Done when** every such note has been read against the print and no tag above is left unexplained.

## 4. Compare the text

In `W`, with `C=<repo>/scripts/close_book`:

```sh
python3 $C/compare.py     # align our words with the Vienna reading (align.pkl); matched % should be about 90
python3 $C/report.py      # numbers.md, words.md, missing_from_text.md, only_in_text.md
python3 $C/rest.py && python3 $C/filt.py && python3 $C/list.py     # list.txt, likely ones first (A, N, then B)
python3 $C/sheet2.py "0-99"                                        # r01.png...: each candidate on the image
python3 $C/absent.py      # passages missing on one side
```

Look at every A and N candidate and every passage in the two "absent" files; sample the B ones and go
through them all if the sample holds real errors. Check each change on **both** scans (ours:
`data/<vol>/source_images/commentaire/page_NNNN.png`, our page number).

**Done when** every A and N candidate is applied, rejected or listed. (Genesis: 133 candidates, 112 fixed.)

## 5. Italics

`python3 ocr_gaps.py <volume>` flags italics from the slant of the print on our scan (needs step 13b of
`NEXT_VOLUMES.md`). Look at each flag on the image. It skips footnotes, `latin_quote` and
`french_translation`.

## 6. Bible references against the Vulgate

List those that differ from raw_json: `python3 close_book/change_log.py <volume> <first-last page>
<git range>` -> `docs/changes/<vol>_refs.md`. `python3 ref_context.py <volume> --local` settles those
quoted in Latin. **Always give both the volume and `--local`**: without them it calls models, on every
book. Read the rest yourself: the note, the sentence that calls it, `bible_refs.vulgate_text()` of the
reference. Read the print on both scans for each doubtful one.
- Our usual mistake is a change made from an OCR misreading of raw_json: the print was already right.
- `Vide ad Matth. v. 20` points at the commentators on that verse, not at the verse with the words.
- A quotation can run over two verses: keep the print's if it holds the words quoted.
- Check the neighbouring marker too.

**Done when** each row is confirmed, corrected or listed.

## 7. Intro, preface, dissertations

Only if asked for this volume. `raw_json/intro` is not a faithful transcription: it drops clauses, swaps
words and rewrites Greek, so each page is read against its image, not only its word diff. Output:
`data/<vol>/intro/<part>/page_NNNN.json` (tracked). The scripts in `close_book/intro/` are still Genesis
only (`lib.py` has the paths): make them take the volume before using them. Order: rule pass (`lib.py`),
`review.py PAGES` for the differences, hand edits in `fixes.py`, `apply.py`, `verify.py`, then the
footnotes written out in French (rerunning `apply.py` undoes that). Check every page turn: the text can
stop mid-word with the rest missing. The preface errata are the last errata block of the volume; Genesis:
errata page p is intro page p + 8, Vienna image p + 14.

## 8. Verify, log, hand over

- Tests: `uv run --no-project --with pytest --with pillow --with numpy python -m pytest tests -q`.
- Unbalanced underscores: the same count or fewer than before.
- Ten random passages against the scans.
- `change_log.py` as in step 6 -> `docs/changes/`.
- Clear the page to-dos in `data/<vol>/review.json` (`review_store.Progress.delete_todo`), each only
  once its note is read on the scan.
- What stays open goes in `TODO.md`. Never drop an open item without saying why.

Then **ask**: the agent review (`NEXT_VOLUMES.md` §4 step 14, `--write` only with the user's OK), their
pass in the editor, the merge's push, and publishing (§8).

## Once for all books (done)

| What | How | State |
|---|---|---|
| Train Kraken on the corrected Old Testament text | `kraken_set.py`; README "Training Kraken" | Model in use: round 12 |
| Download the first edition from Vienna | `fetch_onb.py` | 25 folders; gaps in `missing_images.tsv` |
| Note which edition each scan set shows | `docs/editions/README.md` (not in git) | Done |

## Lessons

- Do the footnotes before the text comparison: that is where most errors were.
- Reading tips: the sign like `&` inside Greek is καὶ; `ȣ` is ου; `ϛ` is στ; a print "11" looks like "II".
- A rendering can show "Hebrew 70. Greek" out of order: check the stored string.
- Where the Vienna page lacks or blurs something, the JesusMarie page settles it.
- When editing a page's JSON, replace only the string that changes, so the file's layout stays.
- Run long jobs that save only at the end in chunks.
- `footnotes.py apply` holds any note whose Greek or Hebrew would leave raw_json's by more than accents.
  Read each held one on the scan; `--no-hold` only after that.
- Not yet done, would help: compare with both readings (our model and the stock one) and look only where
  they agree against our text.
- Judith shares a volume with Esdras, Tobie and Esther. For commentary pages 35 to 165, run
  `python3 onb_ocr.py 15_esdras_tobie_judith_esther_1712 427-557`. Subtract 392 from the Vienna
  image number or 330 from the printed page number to get our page. Check both ends of a shared book.
- Judith's errata are on Vienna image 757 and `data/19_esther/source_images/fin/errata/page_0203.png`.
  Read the whole Judith block. Its first entry concerns the dissertation, before the commentary.
- Include tagged notes and placeholders such as [UNCERTAIN GREEK] and [HEBREW] in the language
  sheets. Looking only for letters missed Judith 36 (e) and 153 (a). Check both columns together
  when a note crosses the divider, especially if a second marker appears in its transcription.
- On a short last page like Judith 60, notes can sit above the midpoint. With no first marker,
  the sheet now searches the whole page and falls back to a full view. Enlarge the lines below
  the final paragraph before reading them.
- Read the gaps and differing words in the italics report too. On Judith 103 a short omission
  between repeated words reversed the sense. Check the next page before restoring a verse
  that runs across a page turn.
- The reference log compares against OCR. On Judith 62 the OCR shifted the notes by one marker.
  Check the adjacent calls and the titles stored alongside each note. Record the decisions
  after the last run of `change_log.py`, which rewrites both reports.

## After an approved agent review

- In a separate worktree, set `CALMET_KRAKEN` to the main checkout's
  `.kraken-venv/bin/kraken`. Linking just `bin` loses the environment's packages.
  Keep `scripts/cache`, the volume's `raw_json` and the scan directories in the main
  checkout. Keep `docs/agent_review/<volume>.json`, `reports/agent_review/<volume>.md`
  and `data/<volume>/errata.json` there too. These ignored files include the editor cards.
  Do not point all of `CALMET_DATA` at another checkout when using `--write`.
- Try two pages including one with small type. Read the report before continuing.
  Save the first report before the next batch replaces it. The JSON log retains both.
  Check `python3 agent_review.py status "$CALMET_BOOK"` and the failed page count.
- At a chapter break, compare the verse numbers and openings with both adjacent pages.
  Judith 7:24-25 and 13:29-31 were already filed one page earlier. The readers now get
  the adjacent verse columns separately from commentary. Check any proposed additions
  against both columns before accepting them.
- Check every proposed change to an erratum, a citation or a call against the earlier
  decisions. On Judith 94 one reader proposed deleting the erratum again. On p74
  the calls alone needed correction. Check the first paragraph before each new lemma
  too. On pp59 and 156 the previous comment continued above the next verse marker.
- Keep the owner's review sample open. Log editorial decisions separately. Run the tests
  and refresh the field log and reference table after the last text change. Save any
  hand-written decisions before regenerating those files.

## Checking Kraken after a book closes

From the reviewed branch, run `python3 kraken_set.py audit "$CALMET_BOOK"` against
the original training cache before setting `CALMET_KRAKEN_SET`. This read-only check
lists saved training labels that changed or no longer match. Review those lines
before the next training run. Keep the original split and vocabulary for comparison.
Judith had five changed labels and one unmatched line among 330 saved labels.
See [the scoring procedure](README.md#training-kraken-kraken_setpy).
Check that the two models score the same pages and words. Record how many lines could
be labelled. Hard lines, rewritten footnotes and Greek often have no label. Check
those on the scans even if the score looks good.
