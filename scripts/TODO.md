# To do

Not urgent; tick or delete as they are done. Method: `RUNBOOK.md`.

## Page checks and exports

- [x] Joshua reviewed (347/347), cards settled; see [the report](../docs/changes/06_josue.md).
- [ ] Joshua: 6 saved Kraken training labels changed and 4 no longer match (`kraken_set.py audit 06_josue`); refresh before the next training run.
- [x] Corrected Joshua print 6 (b) against Joshua 11:19-20.

- [x] Five books checked and exported. See [the report](../docs/changes/structured-export.md)
  for reference counts, the page changes and validation.
- [x] Numbers closed; see [the report](../docs/changes/04_nombres.md). Before the next Kraken training, refresh the
  17 training labels that `kraken_set.py audit 04_nombres` lists as changed (8 unmatched).
- [x] Deuteronomy merged in #59, issue #5 closed, all 34 chapters published and checked. Joshua is next.
  - Paired review covered 361 pages. Manual review covered 431 and 433 to 458. See the [report](../docs/changes/05_deuteronome.md).
  - Doubtful links left out on file 87 (d), Psaumes 10:9-10, and 317 (h), Grotius on verse 2.
  - Printed numbers retained with corrected links on intro 41 (b), verse 20, intro 61 (h), Ecclésiastique 7:21, and file 202 (b), 1 Thessaloniciens 4:12.
  - Before Kraken training refresh 12 changed labels on 324 (3), 338 (4), 371 (2), 400 (2) and 410 (1). Inspect unmatched labels on 116 and 443.
  - [Reference decisions](../docs/changes/05_deuteronome_questions.md) applied. File 421 (h) uses the probable reading 1 Machabées 9:40.
- [x] Italics checked on the scans in Genesis 10:9, 16:13, 20:16 and Exodus 12:41.
  Restored (f) after ISMÆL on Genesis 481. Both scans omit the call for note (c) on
  Genesis 716. Linked the Hebrew word for drum to the comment on the tympanum.
- [x] Genesis p589 now reads `cheval`. The start of p882 reads `laad`, joining
  `Ga-` on p881 to make `Galaad`. Both readings checked against both scans.
- [x] Genesis 219 cites Hebrews 12:24 on Abel's blood. The erratum records the
  print’s « Heb. xii. 2. » alongside the corrected reference.

- [x] Open references and doubtful Latin settled in the five books (RUNBOOK step 9).
- [x] Wrong numbers corrected against the scans. The printer's are in `errata.json`: Genesis p348
  (10:22), p672 (31:15), p771 (c) (21:24), p877 (verse 23), p945 (a) (41:14; the print has XLI. 17),
  Leviticus p272 (10:6). Our own slip: Genesis p437 (16:16).
- [ ] Genesis p887 (d) cites 43:9, which does not fit. The verse meant is not known.
- [x] Genesis p726 now reads « Idoneus es », as the scan does (the d is worn).
- [x] Genesis p726 now reads « est mise ici pour la miséricorde », as the scan does.

## Genesis
- [x] Compare the Latin footnotes with the print (78 fixes; `scripts/close_book/latin.py`, `fix_latin*.py`).
- [x] p382 (b): settled on the Vienna scan enlarged: one rho, the second is the ρα ligature; now ἀρακτήνη (agrees with « l'Aracene » in the commentary). (p139 (a) and p275 (a): both scans have "aliquam lucernem" and "universa"; ours keeps the correct forms.)
- [x] French reference notes: compared with the first transcription (`scripts/close_book/refs.py`), differences checked on the print (`fix_refs.py`).
- [x] Hebrew footnotes compared with the Vienna print (scripts/close_book/fix_hebrew.py, 2026-12-29).
- [x] Print misprinted on both scans, ours kept: p244 (c) נוה; p406 (g) דחלה; p472 (d) אברהם; p474 (e) תחבר; p511 (b) נה; p556 (c) מנגב; p762 (b) עד; p764 (c) כיוב.
- [x] References that differ from the print checked against the Vulgate (`docs/changes/01_genese_refs.md`): p140 (c), p805 (d), p919 (g) back to the print; p900 (f) Augustine is on Psalm 77:9 (the OCR read 87).
- [x] p181 (a) 1 Cor.: both scans print « II. 5 » (II = 11). Ours 11:8 kept: 11:8 (mulier ex viro) is what the sentence needs; the 5 is taken as a misprint.
- [x] p610 (g) Ezekiel: both scans print « XXII. 13 & XXVII. 15 ». Ours 25:13 kept: it names Dedan in Idumea, the city the sentence is about (XXII for XXV); 27:15 covers the merchants. 38:13 fits less.
- [ ] p127 (e) and other references outside the Bible not listed below: not looked up in the cited work.
- [x] Unclear Greek notes: p551 (a), p711 (b), p711 (f) were right; p828 (d) is Κρυφιαστάς (ϛ = στ).
- [ ] Second look at accents and breathings in the Greek notes fixed in December 2026; most were read on the Vienna scan only.
- [x] p397 (b) Jerome on Matthew 14:9: the comment on « contristatus est rex » is Jerome's remark that Scripture speaks by the common opinion (seen in English quotation only, not in a Latin edition). Print IV. 9 = XIV. 9 with the X lost.
- [ ] p397 (b) « livre 2, Contre Helvidius » (print II): that work is usually one book; not looked into.
- [x] p811 (a) Augustine, Contra Faustum 22.61: right (ours was already back to 61 since 2275a15fa). Ch. 61 treats Judah and Tamar and quotes Ezekiel 16:52, note (b).
- [ ] p685 (c) Dioscorides: both scans print « c. 16 »; ours follows. The mandrake chapter is IV.75 in Wellmann's edition; the numbering of the editions Calmet used (76 would explain the print) was not verified, so left.
- [ ] Choices listed under "For you to decide" in `~/Work/00-09-system/02-scratch/calmet-compare/verification.md`.
- [x] Preface errata (Vienna image 986) applied to `data/01_genese/raw_json/intro` (old spelling, not in git): p11, p39, p40 (two), p59, p68, p71, and p6 (« en rebutent » → « rebutent », missed the first time).
- [x] Preface (intro pages 9-28) modernized, read page by page against the print: `data/01_genese/intro/03_preface/` (copy of the first version in `~/Data/31.01-calmet/genese_modern_preface_2026-12-29/`). Edits: `scripts/close_book/intro/fixes.py`.
- [x] The modernized preface and dissertations stay in `intro/<part>/page_NNNN.json`. The joined book reads them there.
- [ ] Dissertations (intro pages 29-93): not modernized. The first transcription drops and rewrites text there often (see RUNBOOK 6c); the word diffs list the places. Footnotes not checked.
- [ ] Front matter (pages 1-8) and chronological table (94-98): not modernized.
- [x] `page_0054.json` repaired (the end of note (c) typed from the Vienna page), dissertation running heads now DISSERTATIONS (raw_json, pages 30-93).
- [ ] `raw_json/intro/03_preface` itself still has the omissions and wrong words found (only the modernized copy is corrected).
- [ ] Preface footnotes are kept as printed (long s, & written « et »), not written out in French as in the commentary.
- [ ] Preface, to check: two readings taken against both scans for sense: « inspiré de Dieu » (p22, print « inspiré Dieu »), « sens complet » (p19, print « compler »). p17 differs between the two scans (« supposé pourtant … ne soit pas » in ours, « quoique pourtant … soit » in Vienna); ours kept, as the errata wants.
- [ ] Commentary errata listed as not applied in `raw_json/fin/02_errata/preface_corrections.json`: not rechecked.

## Other books
- [ ] Greek footnotes: the same rewriting is likely. Check every book against its print.
- [ ] Latin and Hebrew footnotes (other books).
- [ ] Each book's errata.

## Judith
- [x] Applied the three corrections on Vienna image 757. Printed p350, line 22, is dissertation
  p20 in raw_json (untracked). The backup is in ~/Data/31.01-calmet/judith_raw_json_before_errata_2026-12-29_hLRcq6w1.
  Printed pp423 and 424 are commentary pp93 and 94. The errata change only the commentary there.
- [x] Read p47 (f) again on a closer crop. Both the Greek and the Latin version comment
  are present. Cleared its rescan request.
- [x] Kept Josué 15:3 on p63 (i) in light of 15:25. On p80 (d) restored the printed wording as `Judith 3:13.`,
  matching the comment on p58 that names both towns. See the [reference checks](../docs/changes/18_judith_refs.md).
- [x] On p74 corrected only the two calls as requested. On p131 (a) retained the printed
  position after Esther. Both scans agree, even though Bugæus fits the end of p130 better.
- [x] Read enlarged pairs again for Ἄγγη (52), Κατεστρατοπέδευσεν (60), πόνῳ (71),
  αἱ οἰκίαι (74), Χλιδόσπουν (115), Ι (132) and ἐοῦσα (155). Kept the readings.
  The type on p74 looks like οἱ before a feminine plural. Kept the agreement correction.
  Ι on p132 is book 9. On p150 the print appears to have Olea. Pliny supports Oleæ.
- [x] Completed both review batches with no failed pages. Checked selected classical
  citations independently. The whole introduction and a full collation of every source
  remain outside this pass. The local quotation check left 226 references without an
  automatic verdict. The separate paid reference check was not run.
- [x] Closed all 29 cards in chat review. On p154 (b) the local Septuagint confirms
  2 Rois 5:22 for the Greek quotation.
- [x] Checked the seven remaining scan alerts against Vienna and JesusMarie. All seven
  were false positives. The [report](../docs/changes/18_judith.md#final-review) records the readings.

## Esther (19_esther)

- [x] Settled the 141 open cards, mostly Greek and Hebrew, on enlarged Vienna images.
- [ ] The JesusMarie images in `source_images/commentaire/` are 4 pages behind the text from p53 on.
- [ ] Italics check (`ocr_gaps.py`) not run. See the [report](../docs/changes/19_esther.md).

## Exodus (02_exode)

- [x] Agent review complete for pp. 63-619 (557 pages). The editor corrected p. 584 and kept pp. 546, 559 and 599 as printed. See the [report](../docs/changes/02_exode.md).
- [x] Introduction: preface, three dissertations, chronological table (56 pages).
- [ ] 48 pages have no Vienna image and were checked on our own scans only.
- [ ] Doubtful readings kept as printed are listed in the report.
- [x] The historian is "Josèphe" everywhere in Genesis, Exodus, Judith and Esther (the patriarch stays "Joseph").

## Leviticus (03_levitique)
- [ ] File 284 (b): both the print and our text say Nombres 15:5 (libations). The sentence is about eating holy things with contempt, punished by death. Nombres 15:30 (`per superbiam`) fits but is not proven. Kept as printed.
- [ ] File 230 (b): the first Greek words are unreadable on the local scan and Vienna has no image of the page. Files 139 (c) and (d): the Hebrew names of the birds are not certain.
- [ ] 93 pages have no Vienna image (leaves photographed twice, and files 331 to 358 are not in that volume). They were checked on the local scans only.

## Numbers (04_nombres)

Page numbers are file numbers (printed page + 38); "intro" pages are the introduction's own files.
Every reading below is as printed, unless it says otherwise.

- [ ] References that do not fit, with no certain correction: intro 8 (d) "livre 10"; intro 10 (c) 2 Rois 15:2-4 (the
  call is about asking for a king: 1 Rois 8?); intro 11 (f) Jérémie 27 (26?); intro 12 (h) and (k); intro 13 (e);
  intro 14 (c) 4 Rois 15:15; intro 17 (n) 1 Paralipomènes 2:54; intro 21 (k) Matthieu 5:2 (5:22?); intro 23 (i)
  Nombres 21:41 (22:41?); intro 25 (a) 2 Paralipomènes 9:16 (15:16?); intro 29 (e) Thesmophories.
- [ ] The same in the commentary: 94 (i) Pline 13; 121 verset 29; 178 (a) Exode 17:2;
  294 (a) Isaïe 21:11.
- [ ] Chronological table (intro 33-34): "quarante-neuf ans" at 2552 (about thirty-nine expected). Exode 30:2, 11 was
  changed to 30:11-12, and the date 2530 put in brackets in the text.
- [ ] Names: intro "Labadias" (Zabadias?) and "Antigone Soceus"; 167 "Zinna" (the print has Ziuna).
- [ ] 355 (a): the Samaritan Greek "πελάσας ἐπισχέσεως" is not certain. 424 (c): "chapitre 18" cannot be seen on the
  Vienna copy, where the end of the note is blank.
- [x] 70: the print has PANES SEMPER IN EO ERUNT; the Vulgate has "in ea". Corrected, in `errata.json`.
- [x] 174: the Psalm number in the note printed as 91:1 is badly inked on our scan (90:1?). Set to 90:1.
- [x] 284: "dans tout ce que le monde voit"; one reading of the scan gives "dans ce que tout ce que". Vienna confirms it; now "dans ce que tout le monde voit".
