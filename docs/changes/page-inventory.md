# Page inventory before migration

Five books at `d4393bb38`. Counts include nulls only where the key occurs. The 107 introduction pages have the prefix `intro.`. See [the report](structured-export.md) for exceptions and changes.

| Field | Type and count |
|---|---|
| `book_title` | string 5, null 1993 |
| `chapter_number` | integer 117, null 1613 |
| `chapter_summary` | string 150, null 1848 |
| `chapter_intro` | null 1995, string 3 |
| `verses` | array 1998 |
| `verses[].verse_number` | integer 4230 |
| `verses[].chapter` | integer 4230 |
| `verses[].latin` | string 4230 |
| `verses[].french` | string 4230 |
| `verses[].annotations` | null 3711, string 186 |
| `commentary` | array 1998 |
| `commentary[].commentary_id` | integer 4927 |
| `commentary[].verse_ref` | string 1092, integer 3834, null 1 |
| `commentary[].chapter` | integer 4927 |
| `commentary[].latin_quote` | string 3285, null 1642 |
| `commentary[].french_translation` | string 3159, null 1768 |
| `commentary[].french_commentary` | string 4784, null 143 |
| `footnotes` | array 1998 |
| `footnotes[].marker` | string 8376 |
| `footnotes[].text` | string 8376 |
| `footnotes[].tags` | array 8376 |
| `footnotes[].tags[]` | string 12756 |
| `book_end_marker` | null 1991, string 7 |
| `footnotes[].titles` | array 1390 |
| `footnotes[].titles[].fr` | string 1585 |
| `footnotes[].titles[].original` | string 1585 |
| `chapter_title` | null 549, string 33 |
| `verses[].verse_ref` | string 1 |
| `intro.body_text` | string 105 |
| `intro.footnotes` | array 105 |
| `intro.section_title` | string 105 |
| `intro.footnotes[].marker` | string 436 |
| `intro.footnotes[].text` | string 436 |
| `chapter_preface` | string 1 |
| `intro.title` | string 2 |
| `intro.subtitle` | string 1, null 1 |
| `intro.entries` | array 2 |
| `intro.entries[].year` | string 14, null 20 |
| `intro.entries[].text` | string 34 |

## Scripts to check when changing a field

Tracked Python and JavaScript files under `scripts/` naming a changed field, excluding tests and legacy code. This includes writers and checks. Code that walks all the fields without naming them can also see these changes. The editor, agent review, page audit and website export have separate checks.

| Script | Field names |
|---|---|
| `add_psalm_titles.py` | annotations |
| `agent_gate.py` | verse_ref, annotations, commentary_id, chapter_summary, french_commentary, french_translation, latin_quote |
| `agent_review.py` | verse_ref, french_commentary, french_translation, latin_quote |
| `assign_chapters.py` | verse_ref, french_translation, latin_quote |
| `audit_integrity.py` | verse_ref, annotations, commentary_id, chapter_summary, french_commentary, french_translation, latin_quote |
| `batch_resolve_commentary_french.py` | verse_ref, annotations, french_translation, latin_quote |
| `calmet.py` | verse_ref, commentary_id, french_commentary, french_translation, latin_quote |
| `chapter_refs.py` | french_commentary |
| `check_pages.py` | commentary_id |
| `clean_mechanical.py` | chapter_preface, commentary_id, chapter_summary, book_end_marker, french_commentary, french_translation, latin_quote |
| `close_book/change_log.py` | commentary_id |
| `close_book/compare.py` | verse_ref, commentary_id, book_end_marker |
| `close_book/names.py` | french_commentary, french_translation |
| `close_book/punct.py` | french_commentary, french_translation |
| `continuations.py` | verse_ref, french_commentary, french_translation, latin_quote |
| `export.py` | annotations, chapter_summary |
| `fill_missing_french.py` | annotations |
| `fill_psalm_verses.py` | annotations |
| `fill_vulgate_verses.py` | verse_ref, annotations, chapter_summary |
| `fix_cantique_speakers.py` | annotations |
| `fix_hebrew_verses.py` | annotations |
| `fix_jeremie_remaining.py` | annotations, chapter_summary |
| `fix_markers.py` | chapter_summary, french_commentary, french_translation |
| `fix_small_volumes_french.py` | verse_ref, annotations, commentary_id, chapter_summary, french_commentary, french_translation, latin_quote |
| `fix_typography.py` | chapter_summary, french_commentary, french_translation |
| `fix_verse_refs.py` | verse_ref, commentary_id, latin_quote |
| `footnotes.py` | verse_ref, annotations, french_commentary, french_translation, latin_quote |
| `good_units.py` | verse_ref, chapter_summary, french_commentary, french_translation, latin_quote |
| `good_variants.py` | annotations, book_end_marker |
| `join_book.py` | verse_ref, annotations, book_end_marker, french_commentary, french_translation, latin_quote |
| `kraken_set.py` | chapter_summary, french_commentary, french_translation, latin_quote |
| `latin_italics.py` | french_commentary |
| `llm_modernize.py` | chapter_summary, french_commentary, french_translation |
| `merge_view.py` | chapter_summary, french_commentary |
| `migrate_pages.py` | verse_ref, annotations, chapter_preface, commentary_id, chapter_summary, book_end_marker, french_commentary, french_translation, latin_quote |
| `modernize.py` | chapter_summary, french_commentary, french_translation |
| `modernize_inplace.py` | chapter_summary, book_end_marker, french_commentary, french_translation, latin_quote |
| `modernize_refs.py` | french_commentary |
| `normalize_refs.py` | verse_ref, latin_quote |
| `ocr_reconcile_check.py` | french_commentary |
| `page_region.py` | annotations |
| `paragraph_breaks.py` | french_commentary |
| `pasted_footnotes.py` | french_commentary |
| `punctuation.py` | annotations, chapter_summary, book_end_marker, french_commentary, french_translation, latin_quote |
| `ref_check.py` | french_commentary, french_translation |
| `ref_context.py` | french_commentary, french_translation, latin_quote |
| `review_store.py` | verse_ref, annotations, commentary_id, chapter_summary, french_commentary, french_translation, latin_quote |
| `review_turns.py` | verse_ref, french_commentary, french_translation, latin_quote |
| `review_web.py` | verse_ref |
| `review_web/app.js` | verse_ref, annotations, commentary_id, chapter_summary, book_end_marker, french_commentary, french_translation, latin_quote |
| `review_web/edit.js` | verse_ref, commentary_id, french_commentary, french_translation, latin_quote |
| `review_web/entries.js` | verse_ref, commentary_id, french_commentary, latin_quote |
| `review_web/field.js` | chapter_summary, french_commentary, french_translation, latin_quote |
| `review_web/ocr.js` | french_translation |
| `review_web/proposal.js` | commentary_id |
| `review_web/todo.js` | french_commentary |
| `review_web/turn.js` | verse_ref, commentary_id, french_commentary, french_translation, latin_quote |
| `roman_refs.py` | french_commentary |
| `scan_ocr.py` | annotations, chapter_summary, book_end_marker, french_commentary, french_translation, latin_quote |
| `seam_check.py` | french_commentary, french_translation, latin_quote |
| `seam_join.py` | verse_ref, french_commentary, french_translation, latin_quote |
| `spellcheck.py` | chapter_preface, chapter_summary, french_commentary, french_translation |
| `sync_continuations.py` | verse_ref, commentary_id, french_commentary, french_translation, latin_quote |
| `tei_book.py` | verse_ref, annotations |
| `tidy_fields.py` | annotations, chapter_summary, french_commentary, french_translation, latin_quote |
| `update_verified_log.py` | verse_ref, french_translation |
| `vulgate_check.py` | verse_ref, latin_quote |
