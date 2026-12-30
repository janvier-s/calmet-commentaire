# Five books from page JSON to TEI

30 December 2026. Edit only the pages. The [runbook](../../scripts/RUNBOOK.md) gives
the commands. The [inventory](page-inventory.md) lists the original fields, types and
scripts using them.

| Book | Pages incl. intro | Changed | Comments after joining | References resolved | Unlinked candidates | Errata placed | Words in both outputs |
|---|---:|---:|---:|---:|---:|---:|---:|
| Genesis | 874 | 391 | 1,257 | 1,649 | 223 | 0 | 409,983 |
| Exodus | 613 | 57 | 925 | 1,649 | 186 | 0 | 311,531 |
| Leviticus | 357 | 136 | 659 | 708 | 79 | 60 | 170,322 |
| Judith | 131 | 22 | 210 | 327 | 25 | 11 | 61,053 |
| Esther | 130 | 17 | 198 | 246 | 45 | 0 | 61,464 |
| Total | 2,105 | 623 | 3,249 | 4,579 | 558 | 71 | 1,014,353 |

## What changed on the pages

The schemas cover 1,998 commentary pages and 107 introductory pages (20, 56, 31).
Judith and Esther have no introduction folder. A chapter number marks an opening.
A title records the printed heading. The number key occurs on 1,730 pages and the
title key on 582, often null. Both conventions stay. Notes keep their tags and
optional titles. Introduction notes need only a marker and text.

| Change | Count | Example |
|---|---:|---|
| Numeric reference to integer | 1,024 | Genesis 99, `"1"` to `1`. All 68 ranges stay strings. |
| Missing annotations set to null | 333 | Genesis 666 |
| Blank fields set to null | 29 | Genesis 100, empty commentary text |
| Comment numbering reset | 9 pages | Genesis 327, 2 and 3 to 1 and 2 |
| Missing reference taken from the continuation | 1 | Judith 135, chapter 13 verse 5 |
| Empty block removed | 1 | Genesis 100, second block |
| Redundant verse key removed | 1 | Genesis 240, `Genèse 5:25` |
| Duplicate preface removed | 1 | Exodus 523, retained as comment on chapter 30 |
| Tab or invisible space cleaned | 2 | Genesis 739, tab to space. Exodus 470, U+200B removed. |
| Numbered points taken out of note markup | 3 on one page | Exodus 78, `^{1°}` to `1°` |
| Quotation ends moved from translation to commentary | 2 | Exodus 198, « de richesses. » and Judith 80, « conduire dans les montagnes » |
| Italics repaired in joined comments | 4 | Genesis 380, 483, 548 to 549 and Exodus 199 to 200. Restored the page split in « Dominus ». |
| Printed call restored | 1 | Genesis 481, (f) after ISMÆL |
| Editorial link without a printed call | 1 | Genesis 716, (c) תוף belongs to the comment on the tympanum. Neither scan shows the call. |
| Approved transcription corrections | 2 | Genesis 589, `wheval` to `cheval`. Genesis 882, `Iaad` to `laad`, completing `Galaad` from p881. |

The scan shows one paragraph in Exodus 523. The retained comment reads « Livre, comme ».
The discarded duplicate had this punctuation, transcribed here in full for comparison.

> Les onze premiers versets de ce Chapitre ne se lisent pas ici dans le Samaritain ; mais on les y trouve à la fin du Chapitre 26 de ce Livre ; comme on le marque sur cet endroit.

## Unlinked candidates

The original 662 were possible citations. The parser now recognizes chapter outlines,
numbered epistles and more references with the book named after the chapter. Lists can
yield several links. Of 558 unlinked passages, 158 likely cite other works and two count
titles. The other 398 comprise 195 missing chapters, 191 missing book names, nine places
absent from the Vulgate text and three uncertain numbered books. Some may also concern
other works. Use `join_book.py --review-refs` for the context and wording of every case.

## Checks and limits

- The before-snapshot outside the repository matched all pages after accounting for the
  listed metadata, duplicate, spacing and markup changes. The two Genesis readings
  above were corrected separately after the migration, with approval. A second
  migration had nothing to do. Both the local checker and a Draft 2020-12 validator passed.
- All 1,744 joins undo to the page texts in order. Six remove repeated fragments, for
  example « cérémonies » followed by « nies ». The 20 random joins and 50 random resolved
  references passed manual review (seed 20261230 for each, in table order). Another
  50 passed after the parser changes (seed 20261231). At Leviticus
  105 to 106, `leviticus.8.14.c1` joins « On con- » to « tinua cette cérémonie sept jours
  de suite. » The two builds were byte-identical.
- Counts cover detected references, one per verse, range or chapter cited. Context supplies
  847 of the resolved readings. Other works can appear among the unresolved candidates.
  The counts do not measure references missed altogether. The Vulgate check tests that
  the place exists. It cannot establish that the author meant that passage.
- All five files passed [TEI P5 4.12.0](https://tei-c.org/release/doc/tei-p5-doc/en/html/ref-choice.html)
  validation with `tei_all.rng`. The corrected reading matched field by field, including
  headings, dates and note labels. No errata were left unplaced. Only Leviticus and Judith
  have `errata.json`. Judith's existing file was added to git unchanged. Latin fields and
  Greek and Hebrew script are marked. Latin phrases in French prose are not inferred.
- The website export built all 149 chapters locally. Renumbering changed an audit ID at
  Genesis 374 and exposed a missing translation flag at 616. The scan goes directly
  from the Latin names to commentary there. The site now retains the (&) note after
  (z) on Exodus 186. See [TODO](../../scripts/TODO.md) for the open readings.
  No paid review ran.
- 840 Python tests passed, 4 skipped, and all 54 JavaScript tests passed. Keep the 13.1 MB
  of joined JSON and 9.7 MB of XML out of git. Both rebuild from tracked inputs.

## Remaining volumes

Of 11,063 existing pages in 44 other volumes, 7,212 fail. Overlapping causes include
6,354 pages with reference format problems, 2,426 missing chapter introductions,
849 missing annotations and 415 missing end markers. An in-memory migration leaves
324 pages to review, chiefly extra metadata (206), print page numbers (36), notes
inside comments (29) and repeated markers (24). Numbers has 165 failures out of 387
and none after the preview. No other volume was changed.
