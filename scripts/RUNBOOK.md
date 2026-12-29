# Closing a book

The order of work from the OCR training to a finished book. Genesis was the first book through it
(December 2026). Seeding and modernizing a new book comes before this: `NEXT_VOLUMES.md` §4.
Update this file as each book teaches something.

Run scripts from `scripts/`. Commit after each step, only `data/<vol>/normalized` for text.

## 0. Once for all books (done)

| What | How | State |
|---|---|---|
| Train Kraken on the corrected Old Testament text | `kraken_set.py`, run in order by `cache/kraken_train/queue.sh`; README "Training Kraken" | Done Dec 2026. Model in use: round 12 (commit f4ec4535c) |
| Download the first edition from Vienna | `fetch_onb.py`, to the SD card `.../archive/calmet_onb` | 25 folders downloaded; see `missing_images.tsv` there |
| Know which edition each scan set shows | `docs/editions/README.md` (not in git) | Done |

**Check this first for every book.** Our scans (`data/`, JesusMarie) are a mixed set. They are the
first edition only for Genesis, Numbers to Deuteronomy, and Ezra to Esther. For the other books, a
difference from the Vienna scan may be a real difference between editions, not our error.

## 1. Read the Vienna scan

`python3 onb_ocr.py <folder>` -> `cache/onb_ocr/<folder>/`. Takes hours; it resumes.
Done so far: `01_genese_1707`, part of `47_matthieu_1715`.
Note the offset between our page number and the Vienna image (Genesis: image = page + 8).

## 2. Apply the print's errata

Errata pages: `raw_json/fin/02_errata` and the last page images of both scans. Where the errata
corrects a reading, the errata wins. Do this **before** comparing, so its changes are not flagged.

## 3. Compare the text with the Vienna reading

Genesis scripts, kept in `close_book/` (paths and page range are fixed to Genesis):
`compare.py` (align words) -> `report.py`, `rest.py`, `filt.py` (sort and filter the differences)
-> `list.py`, `sheet2.py` (look at each on the image) -> `confirmed.py`, `final.py`.
`absent.py` looks for passages missing on one side.

Then check each candidate on **both** scans before changing anything:
- apply a clear error;
- keep Calmet's updated wording and modern spelling (README conventions);
- where the scans differ, or the reading is unclear, list it for the user.

Genesis: 133 candidates, 112 fixed.

## 4. Italics

`ocr_gaps.py` flags italics from the slant of the print. Run it on both scans, look at each flag.
It skips footnotes, `latin_quote` and `french_translation`.

## 5. Footnotes (where Genesis was worst)

The write-out pass had replaced many Greek notes with other wording or nonsense, so compare
**every** Greek note with the print. What worked:
1. `gk.py`: sheets with the crop of each note and our text under it (about 8 to 16 notes an image);
   `gk_rest.py` for the notes it cannot locate.
2. Look for empty notes (not just short ones: two Hebrew letters is a real note).
3. `nums.py`: numbers that differ from raw_json. For classical and Church authors this is a likely
   error. For Bible references it is usually a deliberate correction.
4. Reading tips: the sign like `&` inside Greek is καὶ; `ȣ` is ου; `ϛ` is στ; a print "11" looks
   like "II".
5. Latin notes: `latin.py`, sheets with the print above our text (78 fixes in Genesis).
6. French reference notes: `refs.py` flags numbers and names that differ from raw_json; check each on
   the print. Some held another note's text or invented text.
7. Hebrew notes: `hebrew.py`, one crop per page with our notes under it; enlarge every doubtful one
   before changing it (about 100 fixes). The print has no vowel points. A rendering can show
   "Hebrew 70. Greek" out of order: check the stored string.
8. A print letter that is wrong on both scans is a misprint: keep the correct one and list it.
9. The JesusMarie page (`data/<vol>/source_images/commentaire/page_NNNN.png`, our page number) settles
   what the Vienna page lacks or blurs.
10. Last, clear the `old-ref`, `abbrev` and `bad-ref` tags (`footnote_tags.py`): write the abbreviations
    out in French. In Genesis most of these tags were stale, not errors.

## 6. Bible references against the Vulgate

Start from `docs/changes/<vol>_refs.md` (the references that differ from raw_json). `ref_context.py
<book> --local` only settles those quoted in Latin; the rest were read by eye in Genesis (about 60):
for each, print the note, the sentence that calls it and `bible_refs.vulgate_text()` of the reference.
Then read the print on both scans for every doubtful one.
- A change of ours that came from an OCR misreading of raw_json is the usual mistake: the print
  already had the right number.
- `Vide ad Matth. v. 20` points at the commentators on a verse: do not "correct" it to the verse
  that has the words.
- A quotation can run over two verses; keep the print's one if it holds the words quoted.
- Look at the neighbouring marker too: (f) Cant. 5:12 and (g) 4:2 were both right in print.

## 6b. Preface errata

The last printed errata block is "Errata de la préface" (Genesis: Vienna image 986). Its page p is
`raw_json/intro` page p + 8, Vienna image p + 14 (the commentary is image = page + 8). The intro is
only raw_json: old spelling, not in git, so copy the folder before editing. The JSON summary in
`raw_json/fin/02_errata` missed two entries: read the image.

## 6c. Modernizing the preface and dissertations

`raw_json/intro` is not a faithful transcription: it drops clauses, swaps words and rewrites Greek
(Genesis preface: about ten passages lost or changed, one paragraph end at a page turn). Never
modernize it without reading the print.

`close_book/intro/` (Genesis, paths fixed): `lib.py` runs the rule pass (`clean_mechanical`,
`modernize_inplace`, then `gfix.py` for what they leave: -ez plurals, -oit, très-) and diffs the
words against the Vienna OCR (`cache/onb_ocr`, Vienna image = intro page + 6). `review.py PAGES`
lists the differences, `page_text.py PAGE 0|1` prints a page, `fixes.py` holds every hand edit,
`apply.py` writes `intro/`, `verify.py` checks the result. Then write the footnotes out in French (`expand_notes.py`;
rerunning `apply.py` undoes it).

- Read each whole page image (`source_images/intro/done/page_NNNN.png`): the diff alone misses
  single small words and the two ends of a page.
- Check every page turn: the text can stop mid-word on one page and the rest be missing.
- Compare each Greek note with the print: the transcription gives dictionary forms (Τίτλος for Τίτλους).
- Before changing a word because Vienna differs, look at our own scan and the errata: the two copies
  are not the same printing everywhere.

## 7. Verify and log

- Tests: `uv run --no-project --with pytest --with pillow --with numpy python -m pytest tests -q`.
- Unbalanced underscores: the same count or fewer than before.
- Spot check random passages against the scans.
- `python3 close_book/change_log.py <vol> <first-last page> <git range>` -> `docs/changes/`.
- Put what stays open in `TODO.md`.

## 8. Close

Agent review and your review in the editor (`NEXT_VOLUMES.md` §4 step 14), then publish (§8).

## To make the next book faster

In order of expected gain:
1. **Make `gk.py` and `compare.py` take the volume, Vienna folder and page offset.** Today they are
   Genesis only.
2. **Stop the write-out from changing Greek.** `footnotes.py apply` should hold any note whose Greek
   differs from raw_json by more than accents, until it has been read on the scan.
3. Do footnotes before the text comparison: that is where most errors were.
4. Compare with both readings at once (our model and the stock one), and only look where they agree
   against our text.
5. Run long jobs that save only at the end in chunks (the spelling cache was once cut short).
