# Applying newer rules to finished books

The [table](#backlog) is the backlog. When you add a rule to [RUNBOOK.md](RUNBOOK.md), add a column here.

## How

1. One book at a time: branch from `main`, fix, test, merge (ask first), republish. `export.py` takes the site
   slug (`josue`), not the volume (`06_josue`).
2. Before reopening anything, read `docs/changes/<vol>.md`, `<vol>_refs.md` and any questions file for
   decisions already made.
3. Settle from the print or the Vulgate. Bring the user only the rest.
4. A corrected print slip also goes in `data/<vol>/errata.json` with `"by": "hand"`.
5. After changes, rebuild with `join_book.py`, clear "decision not placed", open references and unplaced
   errata, and commit only when the tests pass.

Cheap checks (margin dates in text, open cards) can run on all books at once.

## Review cards

Every card ends fixed, kept or open, recorded in `data/<vol>/review.json` with `review_store.Progress`
(`progress.set(card_id, status, info)`). A card id is `<vol>/<page>/<kind>/<entry>`.

| State | Status | Note |
|---|---|---|
| fixed | `resolved` | change the text first |
| kept | `false_positive` | `info`: the card's `book_dir`, `page`, `kind`, `msg`, plus `why` (one line) |
| open | none | `on_hold` and `skipped` are still open |

`agent_sample` cards show a change already applied, so there `false_positive` means the change is right and
`resolved` means it was undone. On `agent_differ` and `agent_held` cards about a print error, `resolved`
puts the entry in `errata.json`.

## Backlog

`yes` done, `part` done in part, `no` not done, `?` not known. Counts are from January 2, 2027.

| Book | Every card ended (open cards) | No margin dates in text (possible hits) | Print slips in errata by hand | Rebuilt and tested after cards |
|---|---|---|---|---|
| Genesis | no review log (below) | yes (0) | ? | ? |
| Exodus | yes (0) | yes (0) | ? | ? |
| Leviticus | no (12) | yes (0) | ? | ? |
| Numbers | no (40) | yes (0) | ? | ? |
| Deuteronomy | no (5) | yes (0) | ? | ? |
| Joshua | yes (0) | yes (0) | ? | ? |
| Judith | no (1) | yes (0) | ? | ? |
| Esther | no (8) | yes (0) | ? | ? |

Checks added after Genesis was closed, marked from `docs/changes` only:

| Book | Verse italics (`verse_italics.py`) | Italics from our scan (`ocr_gaps.py`) | Short skips (`absent.py`) | Punctuation and names (`punct.py`, `names.py`) | Note numbers reread after review | Open references and Latin settled | Two-reader review | Ten random pages read | Joined book and TEI built |
|---|---|---|---|---|---|---|---|---|---|
| Genesis | ? | ? | ? | ? | ? | ? | no | ? | ? |
| Exodus | ? | ? | yes | yes | ? | ? | yes | yes | ? |
| Leviticus | yes | ? | ? | yes | yes | ? | yes | yes | ? |
| Numbers | ? | ? | ? | yes | ? | ? | yes | yes | ? |
| Deuteronomy | yes | ? | ? | part | ? | yes | part | yes | yes |
| Joshua | ? | ? | ? | ? | ? | ? | yes | yes | ? |
| Judith | ? | yes | ? | yes | ? | ? | yes | part | ? |
| Esther | ? | no | ? | part | ? | ? | yes | ? | ? |

- Open cards are agent cards whose text is unchanged. For Numbers and Leviticus `review.json` records no
  decision on any agent card, so it is not known whether they were kept on purpose.
- Margin dates: a search for `An. 2553.` inside the text fields of `normalized/*.json` (RUNBOOK step 4).
- Genesis has never had the two-reader agent review (854 pages, about $120 of model calls). It is a separate job.
