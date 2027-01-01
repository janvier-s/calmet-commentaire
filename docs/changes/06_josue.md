# Joshua (06_josue): changes

## Edition
Our scans are the 1720 second edition, the same typesetting as the Vienna copy `06_josue_juges_ruth_1720_2e_ed`.
The Vienna 1711 first edition (`06_josue_juges_ruth_1711`, OCR done earlier) is a different setting and a second witness.

## Step 0, page files
- 199 `verse_ref` stored as text made numbers; 20 empty strings made null; page 81 given an empty verse list;
  page 219 comment numbers closed up.
- Page 100 note (b): the Hebrew גשו הנה was missing.

## Step 2, errata
The 1720 copy has no errata list found so far. The 1711 copy lists Joshua's on image 428; the 1720 text
already has those checked, except:
- p. 150 "Bersabé" still stands: corrected to "Betsamés" (`data/06_josue/errata.json`).
- p. 63, Greek φρύκτον: the note is rewritten in step 3.
- p. 133 l. 3 "au septentrion" to "au midi": no such words on p. 133 of either edition. Not applied.

The Judges errata of the 1711 copy is on image 833 (for `07_juges`).

## Step 3, footnotes
Every Greek, Hebrew and Latin note read against the Vienna 1720 print by Sonnet and by Opus, each on its own
(612 crops). Notes where they differed went to Opus again on enlarged crops, then with the 1711 crop beside them,
and the last 54 were read by hand. Much Greek had been replaced by other wording, and several notes held their
neighbour's text. Empty and shortened notes were checked.
- p. 175: the 1720 print has no note (a); ours repeated note (c). "Grotius, sur ce passage" taken from 1711.
  Note (d) restored and its call put back.
- Printer's slips given the correct form: p166 (a) תרחיקו ; p179 (a) σεμνοτάτας ;
  p184 (e) צידם נקדים ; p201 (f) "cum" ; p220 (a) "eam" ; p254 (b) ἐπὶ τὸν Ἰορδάνην, μέγιστος ;
  p336 (h) κάτω, γαλιλαίας ; p344 (c) הצידים ; p375 (a) ποταμόν, βωμόν ; p379 (d) Κύριός ἐστι ; p382 (a) ויקראו.
  (p = page file; printed page is p - 64.)
- Abbreviations in 14 notes written out.

## Step 4, comparison with the Vienna 1720 print
The 474 likely and number candidates were read on the image by Sonnet and Opus. About 85 rows both readers (or the
crop) confirmed were corrected, mostly a long s read as l (la/sa, les/ses, le/se), dropped "que" in "avant que de",
and singular/plural slips. Print wording kept ("montagnes Hermon", "une espace", "dans eux").
