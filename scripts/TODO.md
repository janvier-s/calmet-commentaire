# To do

Not urgent; tick or delete as they are done. Method: `RUNBOOK.md`.

## Genesis
- [x] Compare the Latin footnotes with the print (78 fixes; `scripts/close_book/latin.py`, `fix_latin*.py`).
- [ ] p382 (b): Greek letters unclear on both scans. (p139 (a) and p275 (a): both scans have "aliquam lucernem" and "universa"; ours keeps the correct forms.)
- [x] French reference notes: compared with the first transcription (`scripts/close_book/refs.py`), differences checked on the print (`fix_refs.py`).
- [x] Hebrew footnotes compared with the Vienna print (scripts/close_book/fix_hebrew.py, 2026-12-29).
- [x] Print misprinted on both scans, ours kept: p244 (c) נוה; p406 (g) דחלה; p472 (d) אברהם; p474 (e) תחבר; p511 (b) נה; p556 (c) מנגב; p762 (b) עד; p764 (c) כיוב.
- [x] References that differ from the print checked against the Vulgate (`docs/changes/01_genese_refs.md`): p140 (c), p805 (d), p919 (g) back to the print; p900 (f) Augustine is on Psalm 77:9 (the OCR read 87).
- [ ] References left as they are but not certain: p181 (a) 1 Cor. (print II. 5, ours 11:8); p610 (g) Ezekiel (print XXII. 13, ours 25:13; 38:13 also possible); p127 (e) and others outside the Bible were not looked up in the cited work.
- [x] Unclear Greek notes: p551 (a), p711 (b), p711 (f) were right; p828 (d) is Κρυφιαστάς (ϛ = στ).
- [ ] Second look at accents and breathings in the Greek notes fixed in December 2026; most were read on the Vienna scan only.
- [ ] Non-Bible references to confirm: p397 (b) Jerome on Matthew (print IV. 9, ours 14:9), p811 (a) Augustine (print ch. 61, ours 84), p685 (c) Dioscorides (ours now follows the print, chapter 16; the mandrake chapter may be another).
- [ ] Choices listed under "For you to decide" in `~/Work/00-09-system/02-scratch/calmet-compare/verification.md`.
- [x] Preface errata (Vienna image 986) applied to `data/01_genese/raw_json/intro` (old spelling, not in git): p11, p39, p40 (two), p59, p68, p71; the others were already right.
- [ ] Preface and dissertations: no modernized text yet; `raw_json/intro/04_dissertation/page_0054.json` is not valid JSON; running heads still say PREFACE where the errata wants DISSERTATIONS.
- [ ] Commentary errata listed as not applied in `raw_json/fin/02_errata/preface_corrections.json`: not rechecked.

## Other books
- [ ] Greek footnotes: the same rewriting is likely. Check every book against its print.
- [ ] Latin and Hebrew footnotes (other books).
- [ ] Each book's errata.
