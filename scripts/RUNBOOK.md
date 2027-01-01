# Closing a book

For an agent that closes one volume on its own from start to finish. Genesis and Judith were the
first two (December 2026). Follow the steps in order; each has a command, a "done when" and the
decisions that are yours. Seeding and modernizing a new volume comes before this (`NEXT_VOLUMES.md`
§4, steps 1 to 13, and §10 for writing out footnotes). Add what a book teaches to "Lessons" at the
end. A new rule also gets a column in [BACKLOG.md](BACKLOG.md), which tracks the finished books.

## How to work

Follow the [project rules](../AGENTS.md) on handovers and brief replies. Claude-specific instructions below apply only to Claude.

**Decide yourself** whatever the scans, the Vulgate or the rules below settle. **Stop and ask** when:
- the two scans disagree, or neither can be read, and the choice changes the meaning;
- following the print would break a rule below, or the print looks wrong and nothing settles it;
- a step would delete something that is not in git, merge into `main`, post, or close an issue or publish before the merge is approved.

**No need to ask** (settled by the user, December 2026): correcting a plain slip of the print, words
included (`Héros` for `Hérauts`), as long as it is listed; the introduction; the model calls the steps need
(note sheets, the whole agent review and its `--write`); pushing the book's own branch.

Ask in plain chat text, never in a pop-up question box: the user may not see it in a terminal tab. Ask
once, with all the open questions together, and go on with whatever does not depend on the answer.
One agent does the whole book, review cards included. Do not hand over to another agent or chat unless
the user asks.

**Rules for the text**
- Content as close to the printed page as possible; modern spelling and Calmet's updated wording stay
  (`README.md` conventions). Never reorder or renumber notes or verses.
- A plain mistake of the print is corrected: a wrong Bible reference, a letter wrong on both scans, a word
  the sentence itself shows to be wrong. List each one in `docs/changes/<vol>.md`.
- Greek and Hebrew are copied from the print, not from a modern or Septuagint edition. A plain printer's
  slip in Greek (accent, breathing, letter) gets the correct form, in every note of the book, and is
  listed. Put a space before Greek semicolons (` ;`), matching French style. No vowel points in Hebrew.
- Footnotes are written out in French; Latin quotations stay Latin.
- No em dashes outside quoted source text.
- Change only what you have seen on a scan or checked in the Vulgate. List the rest in `TODO.md`.
- When a later decision changes an earlier one, update `data/<vol>/errata.json`, `scripts/TODO.md`
  and `docs/changes/<vol>_refs.md` in the same step so they never disagree.

**Git.** Start from an up-to-date `main` with nothing uncommitted. Work in the project folder, on a branch `close-<volume>`. No worktree or second copy unless the
user asks; if the folder is busy, ask. Before a second book starts in the same folder, say which
agent owns the folder: a branch switch affects both. Commit after each step, naming only your own paths (the
tree may hold someone else's uncommitted work). Push the branch after each step, as the backup; never
force-push. No pull request per step: merge into `main` once, when
the book is done. `raw_json` and `cache/` are not in git: copy a folder to `~/Data/31.01-calmet/`
before editing it.

**Report at the end:** counts per step, what you decided on your own where a reader might disagree,
what stays open, what was not checked.

## Setup

Run all commands from `scripts/`, with `export CALMET_BOOK=<volume>` (e.g. `18_judith`). Use a
`python3` whose Pillow has libraqm (the system one does; `uv run --with pillow` does not), or Hebrew
cannot be drawn. Work files go in an empty scratch directory `W`, never in the repository.

**Which edition.** Our scans (`data/`, JesusMarie) are a mixed set: the first edition only for Genesis,
Numbers to Deuteronomy, and Ezra to Esther. For another book a difference from the Vienna scan may be
a real difference between editions: ask before applying it. See `docs/editions/README.md`.

## 0. Check the page files

```sh
python3 check_pages.py "$CALMET_BOOK"
python3 migrate_pages.py "$CALMET_BOOK"
```

The second command lists what it would do. Read the examples, especially a quotation that
continues overleaf or a preface copied from a comment. Compare those with the scan. If the
changes are right, run it again with `--apply`. Review the diff. Check any renumbered comments
against the review log and errata. Use `python3 check_pages.py "$CALMET_BOOK" --all` for what
still needs a reader. The two schemas in `schema/` cover the commentary and introduction.

**Done when** every page passes, another dry run finds nothing to change and the wording
is intact. Keep editing the page files throughout the book.

## 1. Vienna reading

1. Images: `$CALMET_ONB` or `/Volumes/muzik4djay/commentary/archive/calmet_onb/<folder>/` (the SD card
   must be in; `python3 fetch_onb.py <folder>=<id>` fetches a missing folder).
2. `python3 onb_ocr.py <folder> [first-last]` -> `cache/onb_ocr/<folder>/`. Hours; run it in the
   background; it resumes. A folder can hold several books (e.g. Esdras, Tobie, Judith and Esther
   share `15_esdras_tobie_judith_esther_1712`).
3. Add the volume to `close_book/volumes.json` (`onb` folder), then
   `python3 close_book/book.py offset` and write the number in as `offset`.
4. `python3 close_book/book.py check`.

**Done when** `check` lists no page you cannot explain (a missing or doubled leaf shifts the offset:
ask if it shifts for a whole run of pages).

## 2. The print's errata

Look in `raw_json/fin/`, `source_images/fin/` and the last page images of the Vienna volume. A shared
volume may keep the errata under its last book, with no JSON transcription. Read the images: a
transcribed summary missed entries in Genesis. Apply them **before** comparing. The errata wins over
the print's reading. Record accepted corrections in `data/<vol>/errata.json`,
each with `"by": "hand"`: the review rebuilds the file from its log and keeps only those.

**Done when** every entry for this book is applied or already right.

## 3. Footnotes (most of the errors are here)

The write-out pass had replaced many Greek notes with other wording or nonsense, and put one note's
text in another. Look at **every** note with Greek, Hebrew or Latin, and every flagged reference.

```sh
python3 close_book/notes.py greek $W      # also: hebrew, latin, all; add page numbers to redo some
python3 close_book/refs.py $W/refs.json   # reference notes whose numbers or names differ from raw_json
```

Reading hundreds of crops in the main session is the dearest way to do this. Send the sheets or strips to
Sonnet with `claude -p` and `FORCE_PROMPT_CACHING_5M=1`, in small images, and open only what it flags
(all of Numbers' notes cost $1.58 that way).

Each sheet shows the print with our text under it. Read about 8 notes at a time; enlarge every doubtful
one before changing it (crop the image tighter). `<kind>.json` lists the notes whose place was not found:
they show the whole footnote area. Then:
- look for empty notes (two Hebrew letters is a real note);
- check that each sheet's note really is that marker's: a note can hold its neighbour's text;
- a changed number in a classical or patristic reference is likely an error; in a Bible reference it is
  usually a deliberate correction (step 6);
- check Greek accents, breathings and ` ;` spacing against the print;
- clear the `old-ref`, `abbrev` and `bad-ref` tags (`footnote_tags.py`), writing abbreviations out. In
  Genesis most of these tags were stale, not errors.

**Done when** every such note has been read against the print and no tag above is left unexplained.

## 4. Compare the text, punctuation and names

In `W`, with `C=<repo>/scripts/close_book`:

```sh
python3 $C/compare.py     # align our words with the Vienna reading (align.pkl); matched % should be about 90
python3 $C/report.py      # numbers.md, words.md, missing_from_text.md, only_in_text.md
python3 $C/rest.py && python3 $C/filt.py && python3 $C/list.py     # list.txt, likely ones first (A, N, then B)
python3 $C/sheet2.py "0-99"                                        # r01.png...: each candidate on the image
python3 $C/absent.py      # passages missing on one side; skipped.md: short skips, page by page
```

Look at every A and N candidate and every passage in the two "absent" files and `skipped.md`; sample the B ones and go
through them all if the sample holds real errors. Check each change on **both** scans (ours:
`data/<vol>/source_images/commentaire/page_NNNN.png`, our page number).

The Vienna copy is not corrected by the volume's errata list: never apply a candidate that puts such a
fault back. After applying, run these two from `scripts/`; both must come out clean of undone and unplaced
errata (Numbers lost three this way and it only showed at the very end):

```sh
python3 check_pages.py "$CALMET_BOOK"     # undone errata; also lists copied verses and doubled phrases
python3 join_book.py "$CALMET_BOOK"       # "decision not placed" and unplaced errata
```

Look at the scan for every "to look at" line.

`compare.py` looks at words only, so run the punctuation and name checks from `scripts/` too:

```sh
python3 close_book/punct.py --json $W/punct.json   # commentary, verses and footnotes vs OCR + house rules
python3 close_book/names.py                        # proper-noun spelling variants across French text
```

Check flagged punctuation marks on the Vienna scan before changing them, and unify clear proper-noun
variants to match the print (leave Latin ablatives and intentional quotes alone).

Also search the page files for margin dates that slipped into sentences (`An. 2553.`):
`grep -nE '"(french|french_commentary|french_translation|text)": .*An\. [0-9]{3,4}' ../data/$CALMET_BOOK/normalized/*.json`.

**Done when** every A and N candidate is applied, rejected or listed, and `punct.py` and `names.py`
have been reviewed. (Genesis: 133 candidates, 112 fixed.)

## 5. Italics

`python3 ocr_gaps.py <volume>` flags italics from the slant of the print on our scan (needs step 13b of
`NEXT_VOLUMES.md`). Look at each flag on the image. It skips footnotes, `latin_quote` and
`french_translation`.

It also misses short supplied words in the verses (`_ceci_`, `_d'or_`: seven in Leviticus). Run
`CALMET_BOOK=<volume> uv run --no-project --with pillow --with numpy python
close_book/verse_italics.py <first-last page>` and look at each word it lists, and at the pages on its last line.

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
- Correct only a wrong number. Ask before turning a reference into other words or widening its range.

**Done when** each row is confirmed, corrected or listed.

## 7. Intro, preface, dissertations

Part of every book that has one. `raw_json/intro` is not a faithful transcription: it drops clauses, swaps
words and rewrites Greek, so each page is read against its image, not only its word diff. Output:
`data/<vol>/intro/<part>/page_NNNN.json` (tracked). The scripts in `close_book/intro/` take
the volume from `CALMET_BOOK`; `"intro"` in `volumes.json` gives the Vienna image of a page (one offset or
page ranges). Order: rule pass (`lib.py`), `review.py PAGES` for the differences, hand edits and the footnotes written
out in French in `fixes_<vol>.py`, `apply.py`, `verify.py`. (Genesis: the notes are in
`expand_notes_01_genese.py`, run after `apply.py`.) Check every page turn: the text can
stop mid-word with the rest missing. The preface errata are the last errata block of the volume; Genesis:
errata page p is intro page p + 8, Vienna image p + 14.

## 8. Verify and run the agent review

First verify, from `scripts/`:
- `python3 close_book/book.py check`
- `uv run --no-project --with pytest --with pillow --with numpy python -m pytest tests -q`
- `node --test tests/js/*.test.mjs`
- Unbalanced underscores: the same count or fewer than before.
- Ten whole pages, drawn at random, read against the scan: words, punctuation, italics, names, notes.
  An error on more than one page means the step that missed it is run again on the whole book.

### Trial and first batch

Choose two file numbers, including a page with small type. Set `trial_a` and `trial_b` to those numbers.
The trial writes a report and caches replies. It leaves the text and review log alone.

```sh
export FORCE_PROMPT_CACHING_5M=1
review_book() {
  python3 -u agent_review.py read "$CALMET_BOOK" "$@" --sonnet sonnet --gemini opus --opus opus
}
review_book "${trial_a:?}" "${trial_b:?}" --jobs 2
```

`--gemini opus` puts Opus in the place of the second reader (the default). Keep that pair: on 12 pages with 58 known
corrections Sonnet and Opus found 39, two Sonnets 36 (missing the ones that change the meaning), Haiku 3. On Exodus 50 pages took two minutes
and cost $8.70.

Read the trial report before continuing. Save each new report under a unique name in `$W`.
Only copy it when the command prints a new `Report:` path. A run with zero completed pages
leaves the previous report in place. Commit your earlier changes so the batch has a clean diff.

```sh
review_book --write --limit 50 --jobs 6
python3 agent_review.py status "$CALMET_BOOK"
```

Read the whole diff and check the cards below. Report confirmed errors per page and wrong changes
undone, then go on with the rest.

### Resume and verify coverage

Then run `review_book --write --jobs 6`. Repeat it after a quota reset in the same checkout.
In a new shell restore the setup and function above. Keep the same readers and judge unless the user
requests a switch. The command skips applied pages and fills gaps. Avoid `--again` for retries.
Exodus reached p. 437 with pp. 432, 435 and 436 still missing.

Check the summary for failures and stops even on a successful shell exit. Check coverage from
the local log. Add recorded costs before rounding. This includes repeated applied reads.
Trials, failed calls and missing prices can leave costs unrecorded.

```sh
python3 - <<'PY'
import os
import agent_review as a
v = os.environ["CALMET_BOOK"]
pages = set(a.rs.Store(a.DATA, a.DOCS).pages(v))
log = a.load_log(a.DOCS / "agent_review", v)
missing = pages - a.done_pages(log, ("applied",))
print("Pages left", len(missing), sorted(missing))
usage = [u for r in log["runs"] if r["status"] == "applied" for u in r["usage"].values()]
costs = [u["cost_usd"] for u in usage if u.get("cost_usd") is not None]
print(f"Recorded ${sum(costs):.2f} across {len(costs)} of {len(usage)} reader calls")
PY
```

If coverage falls after changing checkout, locate the original `docs/agent_review/<volume>.json`
before starting more paid calls. Record the branch, checkout, scratch path, last verified commit,
models and remaining pages at handoff.

If a reader hits a quota, check the applied page list even if the command exited successfully.
If the user chooses a manual review, list those pages separately in the report. Leave the paired
reader log intact. Count sampled edits separately from proposals the readers left unchanged.

### Check the edits and record doubts

First run `check_pages.py` and `join_book.py` again, as after step 4, and add the book to `FINISHED` in
both test files. The review changes words that reference and Latin decisions point at, and can undo an
erratum; update or drop what no longer fits.

- Read both the cards and the separate problem flags. Group repeated flags for the same passage.
  Count pages applied, changes verified and unresolved readings separately.
- For each doubt, give the file and printed page numbers, field or note, exact words, proposed change,
  evidence and decision. Link a crop or source. Distinguish unreadable type from a clear reading
  whose meaning is uncertain. Keep a clear reading when the proposed correction lacks evidence.
- Check the edition and numbering. Read both the passage cited and the proposed replacement.
  Compare the actual words of quotations. Check each occurrence of a repeated name separately.
- Check both sides of page turns for missing or doubled lines. Keep the footnote call on its page
  even if the quotation begins on the next one (Exodus 553-554). Check italics where translation
  gives way to commentary and match every changed note marker to its call.
- Check every proposed change to an erratum, a citation, a call or a verse at a chapter break against
  your earlier decisions and the pages before and after.
- For Greek or Hebrew, enlarge the print beside the same letter elsewhere before you accept a change or
  make a card. On Judith 55 (e) the readers took `ȣ` for υ, and a right reading was replaced by a wrong one.
- Settle every card that the print, the Vulgate or the plain sense of the sentence decides, and list it.
  Add each corrected print slip to `data/<vol>/errata.json` with `"by": "hand"` as you settle it.
- Bring only the rest to the user in this chat, one at a time: a crop, the text now, the text proposed.
  Save each answer before the next card. Leave skipped cards open.
- When an answer changes a reading, update `data/<vol>/errata.json`, `scripts/TODO.md` and
  `docs/changes/<vol>_refs.md` too.

After settling cards, run `python3 agent_review.py errata "$CALMET_BOOK"`. Check that manual
corrections marked `"by": "hand"` survived and that rejected proposals are absent. A full page count
can still leave editorial doubts. List each one in the report and link it from `TODO.md`.

Then rebuild with `python3 join_book.py "$CALMET_BOOK"`. Fix every "decision not placed", open reference
and unplaced erratum, and commit only when the tests pass.

## 9. Log, close out and hand over

- Run `python3 close_book/change_log.py <volume> <first-last page> <git range>` after the last text
  change. It preserves anything written above `## Field changes by commit` in `docs/changes/<vol>.md`,
  and writes `<vol>_refs.auto.md` if `<vol>_refs.md` already exists (pass `--overwrite-refs` only to
  replace it). Add your editorial decisions above that heading.
- Diff the generated reference table against the existing one. Check changed markers by matching the
  actual note text. On Exodus 536 a shifted marker paired Ezekiel with an unrelated note. Correct
  false matches and the row count before replacing the table.
- Clear the page to-dos in `data/<vol>/review.json` (`review_store.Progress.delete_todo`), each only
  once its note is read on the scan.
- Run `python3 kraken_set.py audit "$CALMET_BOOK"` (read-only) and list any changed training labels
  for the next training run. Comparing models is not part of closing a book: see
  [the README](README.md#training-kraken-kraken_setpy).
- What stays open goes in `TODO.md`. Never drop an open item without saying why.
- Re-run the Python and JS tests if any text changed after step 8.

### Settle the open references and the doubtful Latin

Do this after step 6, once the text is final. The script links a reference only when the words settle the
place. You read the rest and write the answer in the page file, so it survives every rebuild.

```sh
python3 join_book.py "$CALMET_BOOK" --review-refs     # ../exports/<volume>.refs.csv
python3 join_book.py "$CALMET_BOOK" --review-latin    # italics that may be Latin
```

1. **Rules first.** If many rows share one form ("verset 5 du chapitre suivant"), teach it to `joined_refs.py`, with a
   test. Compare the references of all finished books before and after: a new rule may only add or correct.
2. **Read each row with an empty `decided`**, in its paragraph or, for a note, at its call:
   - `no_chapter`: the comment's own chapter, or the chapter or book just named ("au même endroit").
   - `no_book`: the comment's book, "du même Prophète", or the author the sentence names.
   - `no_such_verse`: another numbering (Psalms in Hebrew numbering, verses of the Greek), or a wrong number.
   - Read the `other_work` rows too. A few are Bible references or counts ("quatre cents étables").
3. **Compare the words quoted with the Vulgate verse**, never the number alone. A number that exists can still be
   the wrong place. If they disagree, read the print: our slip or the printer's?
4. **Write the decision** in the page, in the form of `schema/page.schema.json`:

```json
"reference_decisions": [
 {"field": "commentary[0].french_commentary", "text": "chapitre 42:5", "book": "isaie", "chapter": 42, "verse": 5},
 {"field": "footnotes[2].text", "text": "chapitre 3", "aside": "other_work", "why": "Solin"}
],
"language_decisions": [{"field": "commentary[0].french_commentary", "text": "et fons", "lang": "la"}]
```

- `text` is copied from the field. Add `nth` if it comes more than once there. Lists and ranges after it
  ("versets 5, 6") are read on from it.
- `aside`: `other_work`, `count`, `no_place`, `other_edition` (verses of the Greek), `doubtful`. Always say `why`.
- A place other than the one the number gives needs a `why` with the number printed. This changes the link, not
  the text: list the number in `TODO.md` and **ask** before correcting it.
- `lang`: `la`, or `null` for a name, Hebrew in our letters, or French.
- Not sure after reading the passage and the print: `doubtful`. Never guess.

5. Build again. Read every decided place beside its verse, then 50 random references the script linked.

**Done when** the build reports 0 still to read, 0 that may be Latin and no "decision not placed", every
`doubtful` is in `TODO.md`, and the 50 are right. If one is wrong, fix the rule and draw 50 new ones.

For each sampled note, read the sentence at its call as well as the target verse. Include the
introduction in the draw. On Deuteronomy intro 48, Judges 6:21 exists, but Samson in chains
belongs to 16:21. Check each number in a list after changing punctuation or the book name.
Record the sample seed and the source order so another reader can reproduce the draw.

### Build the joined book and TEI

After the last correction, run the following from `scripts/`. Use the work directory from
Setup for the public [TEI P5 schema](https://tei-c.org/release/xml/tei/custom/schema/relaxng/tei_all.rng).

```sh
python3 check_pages.py "$CALMET_BOOK"
python3 join_book.py "$CALMET_BOOK" --review-refs
curl -fsSL https://tei-c.org/release/xml/tei/custom/schema/relaxng/tei_all.rng -o "$W/tei_all.rng"
python3 tei_book.py "$CALMET_BOOK" --schema "$W/tei_all.rng"
```

Read doubtful joins with `python3 join_book.py "$CALMET_BOOK" --turns`. Check for an unlinked note on the scan. Restore a printed call where it occurs. If the
printer omitted it and the comment is certain, put that comment's page-local number in
the note's `editorial_commentary_id` and record the reason. Check unplaced
errata against their page, field and scan. Record open
items in `TODO.md`. Add the volume to `FINISHED` in `tests/test_page_schema.py` and the
book key to `FINISHED` in `tests/test_join_book.py`. Run the tests from step 8 again.

**Done when** the pages pass, the joins can be undone in order, the IDs stay the same on
another run, the TEI text matches the joined book and `xmllint` reports that it validates.
Account for every erratum. Report how many references are linked and how many set aside. Keep the two outputs in
`../exports/` out of git. Rebuild both after any change to the pages or errata.

If the word count is off by one, inspect italics at page turns. Deuteronomy 158 to 159 joined
as `Em_brasement` until both halves were marked in italics. Keep printed markers such as (ſ)
and (s) distinct. Use XML-safe IDs and check that each call still points to its own note.
Finish page and errata edits before starting the final tests. Editing during the suite can make
the cached book disagree with the current errata file.

### Merge and return to main

A book is finished only when it is merged and the folder is back on `main`.

1. Look for work git does not track: `git status --short --ignored`, in every copy of the repository
   (`git worktree list`). `data/<vol>/errata.json` must show in `git ls-files`. The Exodus and Esther
   lists were left in a temporary copy and missing from the export until December 2026.
2. Push the branch and open one pull request with the counts, the checks and what stays open.
3. **Ask only for the merge.** Give the pull request link and the open doubts. A yes also covers
   steps 5 and 6 and deleting the merged branch: do them without asking (user rule, January 1, 2027).
4. After a yes to the merge, from the top of the repository:

   ```sh
   gh pr merge <number> --merge --match-head-commit "$(git rev-parse HEAD)"
   git fetch origin main:main && git switch main
   git diff --quiet "close-$CALMET_BOOK" main && git branch -d "close-$CALMET_BOOK"
   git push origin --delete "close-$CALMET_BOOK"
   git fetch --prune
   ```

   Fetch `main` before switching: an old commit can replace the link `data/good_calmet` with a folder.
   If `git diff` finds a difference, someone else changed `main`: look at it and run the tests before
   deleting the branch.
5. Close the issue (`gh issue close <n> --comment ...`, linking `docs/changes/<vol>.md`).
6. Publish: follow NEXT_VOLUMES.md §8. `export.py` takes the site slug (`josue`), not the volume (`06_josue`). Before exporting, check that `python3 -c 'from paths import WEB; print(WEB)'` from
   `scripts/` points to the website checkout. If needed, set `CALMET_WEB` to its `src/lib/data`
   directory. Check both JSON files for every chapter and verify a changed passage on the live site.

7. Compare any temporary copy with `main`, ignored files included. Save what exists only there, then ask
   before removing it.

**Done when** `git status -sb` shows `main` level with `origin/main` and nothing uncommitted, the
branch is gone here and on GitHub, no temporary copy is left, and `TODO.md` names the next book.

## Once for all books (done)

| What | How | State |
|---|---|---|
| Train Kraken on the corrected Old Testament text | `kraken_set.py`; README "Training Kraken" | Model in use: round 12 |
| Download the first edition from Vienna | `fetch_onb.py` | 25 folders; gaps in `missing_images.tsv` |
| Note which edition each scan set shows | `docs/editions/README.md` (not in git) | Done |

## Lessons

- An erratum is a fault of the print. If the print already has our reading, the slip was in our first
  transcription and does not belong in `errata.json`. Five such entries were found in Exodus and Esther.
  Read each `why` against its `printed` before the export.
- When an erratum corrects a Bible reference, let it cover the whole reference on both sides, « et suivants »
  included (Exodus 302).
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
- Several books can share a Vienna folder: give `onb_ocr.py` the page range and check both ends of the book.
- A note can cross the column divider, or sit above the middle of a short last page. Check both columns.
- The reference log compares against OCR, which can shift every note by one marker (Judith 62).
- Read the gaps and differing words in the italics report too: on Judith 103 a short omission reversed the
  sense. It also misses roman words inside an italic passage (Judith 156).
- Check the next page before restoring a verse, or a comment, that runs across a page turn.
- Keep `punct.py` and `names.py` read-only and verify every hit on the scan before editing.
- A copy can jump from one phrase to the same phrase lower down (Exodus 402 lost six lines). Only `skipped.md`
  shows it when the lost words also occur elsewhere in the book.
- The word comparison does not see small slips (`il` for `ils`, `que l'il` for `qu'il`, a lost `y`): the review
  found about one a page on Exodus 63-112 after every other step was done.
- Before changing a cross-reference to Calmet's own notes, read the note it points to (Exodus 72: the print's
  12:37 was right, and we had "corrected" it).
- A long s read as f gives real words (`font` for `sont`, `fera` for `sera`): over twenty in Leviticus. Look at every
  pair that differs only by f and s on the scan, never dismiss them as OCR noise.
- A leaf can be photographed twice in place of another (Leviticus in Vienna: about 60 pages have no image). Match the pages
  to the images by their words, not by a fixed offset, and use the local scan for the rest.
- When a quotation runs over a page turn, its end may sit in `latin_quote` or `french_translation` of the next
  page's first comment. Look there before you say that words are missing (Leviticus 58, 135, 233).
- The same sentence stands in the verse and in the lemma with different punctuation. Check which one a mark
  belongs to before changing it (Leviticus 266, 267, 300).
- After the agent review, read the numbers in the notes once more on enlarged strips: neither reader saw `l. 2` typed as
  `livre 1`, `§ 2` as `§ 1`, or chapters printed in Greek numerals (`κέ` is 25, `κζ` 27) on Leviticus 174, 184, 273, 357.
