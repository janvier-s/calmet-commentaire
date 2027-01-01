# Deuteronomy (05_deuteronome): changes

## Step 0, page files
- Page 117 note (b): the Hebrew מסות was missing. Page 134 note (a): four references were missing.
  Page 134 note (b): נשל גוים רבים (we had a leading vav). Page 170: a sentence stood twice.

## Step 2, the print's errata (p. 478)
26 entries are in `data/05_deuteronome/errata.json` (page = printed page + 70).
An earlier pass had put p. 372 "ce Cantique → ces Prophéties" on p. 330, where "ce Cantique" is right; undone.

Read by judgment:
- p. 214: "point à l'usage des ennemis du Royaume ; car autrement le Général peut" (the list abbreviates with dots).
- p. 340: "de le pratiquer" (the list only says "les, lisez le").

Open:
- p. 211 l. 26 "effacez en": not applied. No "en" near that line can go without breaking the sentence.
- Preface and dissertations (8 entries, pp. xiii-xl): step 7.

## Step 3, footnotes
Every Greek, Hebrew and Latin note compared with the Vienna print (Sonnet, a second reading, Opus as
tie-breaker, the rest read by hand). Much of the Greek had been replaced by modern Septuagint or classical
wording, καὶ by "et", and several notes held their neighbour's text.

Printer's slips given the correct form: p107 (c) ἀλείπταις ; p153 (b) ἀπαραιτήτως ; p364 (b) ἐγκαταλείμματα ;
p372 (a) זיתך ; p398 (g) תקרא את התורה ; p406 (d) אל אמונה.

Least certain: p217 (a) γειτόνιος (a ligature).

## Step 4, comparison with Vienna
The likely candidates (473) were read on the image; about 90 fixes, checked on our scan as well. Most were a long s
misread ("la" for "sa", "font" for "sont"), a few were other words ("veuve" for "vertu", "dîmes" for "décimes").
Doubled passages removed on pages 207, 328 and 375; two notes cut at a column break restored (109, 322).
"Sehon" → "Séhon" in the French.

Kept against the other reading: p. 299 "contre des parricides" (blurred), p. 347 "frère" (the print's lemma has
"père", the Latin is fratris).

Not checked: the less likely candidates (448, not sampled), the number differences as a set, and the
punctuation report (about 1,250 differences, mostly OCR noise). The agent review (step 8) rereads every page.

### Step 4, second pass: the B candidates and punctuation

- All 448 B candidates read by Sonnet on our-side crops of the print (118 flagged), then checked by eye; about 90 applied.
- Kept against the print, printer slips: p. 75 "Di-zahab" (errata), p. 279 "sont conditionnelles" (errata), "Gaza" for "Naza" (errata),
  "instructi" (print "instructis"), "laveront" (print "leveront", Latin "lavabunt"), "sentence" (print "sertence").
- Corrected slip: print "multiplicitet", given "multiplicet". Kept as printed: "possidebitis".
- Punctuation: 40 differences sampled; a few real swaps of comma, semicolon and colon. Not gone through one by one; left to the step 8 review.

## Step 5: italics

- 179 words in the French verses and 40 commentary spots flagged by the two scripts, read by Sonnet on crops ($0.17), then checked by eye.
- Supplied words in the verses put in italics (about 30); commentary names put in italics and six wrong italics removed.
- Not changed, the crop being unclear: p. 414 "nation, dans les", p. 422 "comme les femmes" (type leaning at the page edge).
- Chapter arguments and lemmas are italic by design and were left.

## Step 6, Bible references
- 896 references checked by `ref_context.py --local`; the 68 footnote numbers that differ from the transcription
  were read again, blind, on the Vienna print ($0.31) and checked against the Vulgate.
- Corrected (earlier changes that did not hold): p. 73 (b) 18:7, (e) 33:48 (print "XXIII. 48"); p. 84 (e) Exode 8:21;
  p. 87 (d) 10:9-10; p. 164 (e) Nombres 16 ; 17 et 18; p. 182 (c) 28:19; p. 279 (d) 3 Rois 9:21 (print "IX. 2");
  p. 291 (b) 7:3 (revised at step 8); p. 388 (b) 9:24; p. 398 (a) Nombres 3 et 4; p. 199 (a) "Ici, et Deutéronome 15:9" (we had Josué);
  p. 389 (c) Psaume 147:20 (print "CXLVI. 20").
- Kept as a correction of the print although the print differs: p. 80 (a) 9:23, p. 100 (d) 12:30, p. 123 (a) 3:19,
  p. 149 (b) 2 Rois 8:8, p. 187 (c) 7:20, p. 382 (a) 12:8, p. 404 (a) Deutéronome 4:26 (print "Num. IV. 6").
- Doubtful, left as printed: p. 189 (c) Exode 12:12; p. 230 (a) Exode 2:4;
  p. 252 (e) Genèse 43:16.

## Step 7, preface and dissertations (intro pages 1-70)

Every page was read against its Vienna image (page + 466) with Sonnet: 963 corrections and all the footnotes
written out in French, in `scripts/close_book/intro/fixes_05_deuteronome.py`. The raw transcription had dropped
clauses and note calls and could not be trusted. Page 6 was broken JSON and was transcribed again from the scan.
The 8 preface errata of the print are applied. Parts: `03_preface` (1-22), `04_divorce` (22-38), `05_supplices` (38-70).

- The print has two separate notes (ſ) and (s) on some pages: both markers kept, and the schema now allows (ſ).
- Page 16: the print has note (a) "Deutéronome 35:11" without a matching call. Corrected to 25:11 at step 8.
- Not checked: the footnote references against the Vulgate; the readings were not read a second time.

Plain slips of the print corrected:

- intro p. 2: depuis quelque mois -> depuis quelques mois (misprint)
- intro p. 3: quarantième anné du -> quarantième année du (misprint : « anné » dans l'imprimé)
- intro p. 9: Une de principales -> Une des principales (misprint (print has « Une de principales »))
- intro p. 13: une Villes des Cananéens -> une Ville des Cananéens (misprint : le texte imprimé porte « une Villes »)
- intro p. 16: Si un fille -> Si une fille (misprint)
- intro p. 24: David ne repudia pas -> David ne répudia pas (the print has « repudia » without the accent; modern spelling (misprint))
- intro p. 27: que _si un femme quitte -> que _si une femme quitte (misprint (« un femme » in print))
- intro p. 28: ôtait quelquefois le clefs -> ôtait quelquefois les clefs (misprint (print: le clefs))
- intro p. 32: corporelles; quecet homme -> corporelles ; que cet homme (misprint « quecet »; space before ;)
- intro p. 38: sont encore de motifs -> sont encore des motifs (misprint: the print has « de motifs »)
- intro p. 38: les roties, et par divers autres sortes -> les roues, et par diverses autres sortes (print has « roues » ; « divers autres sortes » is a misprint for « diverses »)
- intro p. 39: pour prouver cesentiment -> pour prouver ce sentiment (misprint (words run together))
- intro p. 47: dans la puateur -> dans la puanteur (misprint (the print has « puateur »))
- intro p. 47: d'Architophel -> d'Achitophel (misprint (the print has « Architophel »))
- intro p. 51: et resteindre ce qui -> et restreindre ce qui (misprint (print: resteindre))
- intro p. 52: dit Salomon (m) Et -> dit Salomon ^{(m)}. Et (Format de l'appel de note ; point absent ou invisible, coquille corrigée (misprint).)
- intro p. 53: qu'il lui avaient mis -> qu'ils lui avaient mis (misprint: print has « qu'il lui avoient »)
- intro p. 56: dant toutes ces occasions -> dans toutes ces occasions (misprint (print has « dant »))
- intro p. 64: Le git, est une sorte -> Le _git_, est une sorte (git is italic; the print doubles « est, est » (misprint), kept single)
- intro p. 66: éléphants. ^{(e)} -> éléphants ^{(e)}. (note call position; the period is missing in print (misprint))

## Step 8, checks

Ten random pages read against the Vienna scan showed small errors on several, mostly in the Latin verses, so the
Latin of all flagged verses (`vulgate_check.py`) was read on the scan. Applied where the print reads as the Vulgate:

- p. 20 (2:14): castrorum, -> castris,
- p. 25 (3:4): Vastamus -> Vastantes
- p. 44 (4:28): manibus -> manu
- p. 51 (5:3): inprasentiarum -> inpræsentiarum
- p. 63 (6:22): Et edidit -> Fecitque
- p. 64 (7:1): Gergesæum, -> Gergezæum et,
- p. 82 (8:19): di pereas. -> dispereas.
- p. 86 (9:11): foederis. -> fœderis.
- p. 90 (9:26): perdas -> disperdas
- p. 90 (9:28): (nothing) -> est
- p. 95 (10:10): sui -> steti
- p. 100 (11:4): (nothing) -> et
- p. 120 (12:23): (nothing) -> et
- p. 121 (12:30): introeuntessubversæ, -> introëunte subversæ,
- p. 138 (14:21): (nothing) -> tu
- p. 152 (15:22): pariter -> similiter
- p. 166 (17:5): sceleratissimum -> rem sceleratissimam
- p. 197 (19:9): dupl cabis -> duplicabis
- p. 226 (21:17): (nothing) -> est; est -> (removed)
- p. 235 (22:5): fa.it -> facit
- p. 240 (22:13): (nothing) -> odio
- p. 287 (27:3): Jordanem -> Jordane
- p. 296 (28:17): benedictæ -> maledictæ
- p. 300 (28:32): tradentur -> tradantur; manibus tuis. -> manu tua.
- p. 304 (28:51): (nothing) -> et; (nothing) -> oleum
- p. 308 (28:64): (nothing) -> et tu
- p. 312 (29:7): percussi.us -> percussimus
- p. 313 (29:14): foedus -> fœdus
- p. 330 (31:16): terræ, -> in terra,; foedus, -> fœdus,
- p. 330 (31:19): memoria -> memoriter
- p. 332 (31:26): (nothing) -> eum; foederis -> fœderis
- p. 343 (32:19): (nothing) -> sui
- p. 344 (32:22): (nothing) -> et
- p. 354 (32:46): in -> (removed)
- p. 356 (33:2): a. -> .
- p. 360 (33:7): eris. -> erit.
- p. 12 (1:34): Clamque -> Cumque
- p. 23 (2:28): aquan -> aquam
- p. 33 (3:21): isto -> illo; fecerit -> fecit
- p. 38 (4:11): eratque -> erantque
- p. 49 (4:42): confugias -> confugiat
- p. 60 (6:11): vineas -> vineta
- p. 61 (6:14): cunctorum -> cunctarum
- p. 63 (6:23): introducens -> introductis
- p. 72 (7:24): Traditque -> Tradetque
- p. 78 (8:8): Terræ -> Terram
- p. 85 (9:9): acciperan -> acciperem
- p. 106 (11:18): Ponitis -> Ponite
- p. 123 (13:2): dixeris -> dixerit
- p. 134 (14:5): camelopardalem. -> camelopardalum.
- p. 140 (14:27): Levitæ -> Levites
- p. 149 (15:18): benedicas -> benedicat
- p. 160 (16:11): elegeris -> elegerit
- p. 173 (17:13): tumescat -> intumescat
- p. 216 (21:2): singularium -> singularum
- p. 229 (21:21): vesri, -> vestri,
- p. 230 (21:22): peccaveris -> peccaverit
- p. 267 (24:9): Memento -> Mementote
- p. 276 (25:8): faciens, -> facient,
- p. 278 (25:14): eris -> erit
- p. 282 (26:12): cunctorum -> cunctarum
- p. 285 (26:15): coelorum -> cœlorum
- p. 288 (27:4): transieris -> transieritis; erigis -> erigite; levigabis -> lævigabis
- p. 292 (27:22): dormis -> dormit
- p. 292 (27:23): dormis -> dormit
- p. 294 (28:6): in -> tu
- p. 294 (28:8): benedictique -> benedicetque
- p. 297 (28:24): coelum -> cœlo
- p. 305 (28:54): cubas -> cubat
- p. 306 (28:57): egreditur -> egrediuntur; fœminum -> feminum
- p. 312 (29:9): faciatis. -> facitis.
- p. 352 (32:41): oderant -> oderunt
- p. 353 (32:42): nudi -> nudati
- p. 358 (33:4): multitudini -> multitudinis
- p. 306 (28:56): molliciem -> mollitiem
- p. 42 (4:23): que -> quæ

Two stray italic marks fixed (file pages 211, 385).

## Step 8, agent review, first batch (file pages 71-120)

50 pages: 89 agreed, 79 settled by Opus, 13 left, 14 open cards. Cost $6.92. The review had undone the errata
on file page 115 (« étiez » for « serez »): restored.

Open cards settled here: p. 8 (two), p. 13 (Ésaïe 7:14, 15 et 16; the print's « xv. 16 » does not exist),
p. 24 (2 Rois 24), p. 26 (Trachonite), p. 27 (doubled Latin quote), p. 34 (Greek καὶ τῷ), p. 40 (Lepidotus),
p. 43 (full Porphyre note, and a full stop), p. 45 (Herodotus 1.131).

Left as printed: p. 17 (Psaumes 10:9-10), p. 37 (Greek in note (c)), p. 45 (the note says Histoires 5, the quotation
is from Germania 9).

### Step 8, partial review through file page 432

Sonnet and Opus reached 361 of 388 pages. A manual review covered the remaining 27 pages.
Restored the printer's corrections on file pages 144, 279, 284 and 394.
Checked these note calls against the Vienna images.

- File 252, print 182, image 718. Kept (e) at the slaughter for a feast
  (Genesis 43:16) and removed the repeated call after Pentecost.
- File 287, print 217, image 753. Removed a stray (a) after the elders
  and a duplicate Homer quotation in (a). The quotation belongs to (b).
- File 299, print 229, image 765. The printed footnote labels are reversed.
  Matched Josephus to call (a) and Sopater to (b), moving their tags too.

### Step 8, readings checked after the second and third batches

Resolved 63 disputed or held edits and 42 problem flags. A resolved flag can
mean the existing text was right. See [remaining questions](05_deuteronome_questions.md).

- Intro 4 and 55 distinguish long ſ from s in both calls and notes. Intro 16
  (printed xviii) has shifted letters. Matched the hand, ox, adultery, incest,
  crimes against nature and prostitution to (a) through (f), placed (g) at
  the dowry, (h) at repudiation, (i) at the menstrual prohibition and (k) at
  forbidden desires. Retained the printed numbers pending review.
- Vienna 599–600 and 848–849 confirm repeated text across files 133–134 and
  382–383. Removed the first copy and the duplicate note (e) on 133.
  The continuations at 176, 262, 310, 330, 404 and 417 occur once.
- File 140 restores “De ces grandes tentations”. File 167 removes a repeated
  phrase and takes the blot after “auparavant” as a full stop. Kept the
  upright gloss on 170. Separated the gloss from the italic translation on 363.
- Matched LOQUERIS to 26:5, the continuation on 356 to 26:17-18, HEBAL to
  27:4 and the order to Joshua on 401–402 to 31:23.
- Restored the verse 10 pointer on 197, Selden's title on 311 and the Latin
  quotation on 421. Read Jerome's chapter as 27 on 198, Augustine's as 17
  on 256 and Casaubon's section as 19 on 327. The printed Augustine citation
  may itself be wrong. The thanks for food on 150 identify 1 Timothy 4:4.
- File 200 reads “ce violement”. Modernized “paîtris” to “pétris” on 209.
  File 360 names the tribe of Joseph. File 393 reads possis with Deut 30:12.
- Preserved printed Latin variants on 201, 275, 281, 309, 335, 339 and 353.
  Kept the Vulgate book names on 259, 293 and 396. File 382 points to
  12:8 because the comment on file 184 discusses ceremonial law in the desert.
- At 248 (e) read כשבתו. Retained printed Hebrew spellings on 138, 178,
  218, 282, 306, 325, 335, 353 and 371. Both roots on 385 read יסף.
  Kept the earlier correction on 406. Retained Greek readings on 206 and 367.

### Approved correction on file 167, printed page 97

Note (c) prints Lévitique 26:4. Corrected to Lévitique 26:41, where the Vulgate reads “Donec erubescat incircumcisa mens eorum”.

### Step 8, second check of the sixteen remaining flags

Nine flags settled on eight pages. The [five remaining readings and three preface notes](05_deuteronome_questions.md) were corrected with approval. File and print page numbers follow.

- [141 / 71](file:///Volumes/muzik4djay/commentary/archive/calmet_onb/04_nombres_deuteronome_1709/page_0607.jpg), two flags. Keep “Minsiens”. Both parts of the word are clear.
  [Pausanias 7.2](https://pausanias.symmachus.org/annotations/sentences/7_2.html)
  identifies Myus. Calmet uses “Mysiens” in Exodus file 398. Neither establishes “Myusiens” here.
- [204 / 134](file:///Volumes/muzik4djay/commentary/archive/calmet_onb/04_nombres_deuteronome_1709/page_0670.jpg), (g). Correct Pline 33.8 to 8.33. The
  [early Latin edition](https://upload.wikimedia.org/wikipedia/commons/b/b6/C._Plinii_Secundi_historiae_naturalis_libri_XXXVII_%28IA_BIUSante_01575%29.pdf#page=147)
  places the tragelaphus by the Phasis in VIII, XXXIII.
- [241 / 171](file:///Volumes/muzik4djay/commentary/archive/calmet_onb/04_nombres_deuteronome_1709/page_0707.jpg), (b). Retain ἀμφισβητημένων with some uncertainty.
  The second scan in source_images/commentaire/page_0241.png also has compressed type.
  [Josephus, Against Apion 2.187](https://beta.perseus.tufts.edu/urn%3Acts%3AgreekLit%3Atlg0526.tlg003.perseus-grc2%3A2/)
  reads ἀμφισβητουμένων in a longer sentence. That edition cannot settle Calmet’s spelling.
- [243 / 173](file:///Volumes/muzik4djay/commentary/archive/calmet_onb/04_nombres_deuteronome_1709/page_0709.jpg). Correct Grégoire to Augustin, as note (a) indicates.
  [Augustine, Questions on Deuteronomy](https://www.augustinus.it/latino/questioni_ettateuco/quest_ettateuco_5_libro.htm)
  has the comparison of excommunication and execution in question 39. Retain the printed
  question number 38 pending evidence from Calmet’s edition.
- [342 / 272](file:///Volumes/muzik4djay/commentary/archive/calmet_onb/04_nombres_deuteronome_1709/page_0808.jpg), (c). The oxen and dung occur in
  [Élien, De la nature des animaux 4.25](https://www.attalus.org/translate/animals4.html).
  Replaced Histoires variées and its title metadata.
- [343 / 273](file:///Volumes/muzik4djay/commentary/archive/calmet_onb/04_nombres_deuteronome_1709/page_0809.jpg), (e). Correct 5.6.8 to [Code de Justinien 5.5.8](https://droitromain.univ-grenoble-alpes.fr/Corpus/CJ5.htm).
  Zeno addresses the marriages of Egyptian men to their brothers’ widows.
- [356 / 286](file:///Volumes/muzik4djay/commentary/archive/calmet_onb/04_nombres_deuteronome_1709/page_0822.jpg). Restored blessings on Garizim and curses on Hébal
  in the summary, following 27:12-13 on files 359 and 360.
- [430 / 360](file:///Volumes/muzik4djay/commentary/archive/calmet_onb/04_nombres_deuteronome_1709/page_0896.jpg), (e). Keep 22000. Nombres 26:14 gives 22200,
  but Calmet may be rounding his comparison. The type is clear.

### Errata placement check

- File 224, print 154, line 27. The misprint “penpant” occurs after “tous les jours”
  in the commentary. Both instances in the verse are correctly printed.
- File 275, print 205. The preposition before “la guerre” is missing twice.
  Recorded both occurrences separately.
- Excluded rejected proposals and transcription fixes from the printer’s errata.
  Explicit contexts distinguish repeated words, including the last גבר in file 306 (h).

### Approved correction on file 125, printed page 55

Corrected Exode 20:27 to Exode 20:17. Calmet discusses the Samaritan altar on Mount Garizim in Exodus file 321. The printed chapter ends at verse 26.

### Approved correction on file 222, printed page 152

Corrected Deutéronome 13:15-17 to 12:15-17. The passage concerns permission to eat meat.

### Manual review of files 431 and 433 to 458

I compared 33 verses, 72 commentary blocks and 134 notes with the Vienna scans.
Files 435, 437, 447 and 454 needed no text changes. The paired review log remains at 361 pages.

- I checked ועזר, וממגד and שחקים on files 431, 436 and 445 against [Deuteronomy 33 in Hebrew](https://mechon-mamre.org/p/pt/pt0533.htm), verses 7, 14 and 26.
- On 437 the OCR paired the Exodus citation in (i) with (h). I removed that comparison. On 438 the horns point to Ézéchiel 34:21. On 439 Issachar belongs to Genèse 49:14-15. On 442 the print gives both Juges 14:5 and 14:14.
- On 450 I retained Psalm 68 in the text and linked the quotation to Vulgate Psalm 67:19. On 452 I read “Quid. Hebr.” as “Quelques Hébreux”.
- On 455 I removed repeated marginal quotation marks and restored “énigmes”. On 456 I restored Justin’s Exhortation aux Grecs. On 457 I rendered Tullium as Cicéron.
- I added 15 records to errata.json, including earlier corrections verified during this pass.

## Final sample and export

The paired readers applied 993 changes. I checked the 71 sampled edits against the recorded readings, including 43 settled by Opus, and kept all 71. The last 27 pages had a manual review only.

- The link samples exposed differing verse divisions and wrong numbers. I checked the print and added eight records to errata.json. File 256 (e) now separates the chapters and verses of Leviticus. File 158 carries the italics of Embrasement across the turn.
- The printed references on intro 41 (b), intro 61 (h) and file 202 (b) link to Genesis 40:19, Ecclesiasticus 7:19 and 1 Thessalonians 4:13 in the local Vulgate. The printed numbers remain visible.
- The final 50 automatic links (Python random seed 506, joined field order) passed. There are 2,063 links and 58 exclusions. Of those, 56 concern other works. File 87 (d) has ambiguous Psalm numbering and 317 (h) gives no clear chapter for Grotius on verse 2.
- I removed the false pairing at 437 (h) from the generated table. The other 84 comparisons remain.
- The long s keeps its printed marker and uses long-s in IDs. The TEI validates with all 129 errata placed. No notes or decisions are unplaced.

## Later rules (January 2027)

19 print slips are now in `errata.json`. The 5 open cards are closed: 2 already applied, 3 kept as decided before.

## Field changes by commit

## fe7f91c38 Deuteronomy step 0: page files pass the schema; restore two notes, drop a doubled sentence

359 fields.

| page | field | before | after |
|---|---|---|---|
| 0071 | commentary[1].verse_ref | 1 | 1 |
| 0072 | commentary[1].verse_ref | 1 | 1 |
| 0077 | commentary[1].verse_ref | 7 | 7 |
| 0077 | commentary[2].verse_ref | 9 | 9 |
| 0077 | commentary[3].verse_ref | 12 | 12 |
| 0077 | commentary[4].verse_ref | 13 | 13 |
| 0077 | commentary[5].verse_ref | 15 | 15 |
| 0078 | commentary[1].french_translation |  | None |
| 0078 | commentary[1].latin_quote |  | None |
| 0080 | commentary[1].verse_ref | 17 | 17 |
| 0080 | commentary[2].verse_ref | 22 | 22 |
| 0082 | commentary[1].verse_ref | 26 | 26 |
| 0082 | commentary[2].verse_ref | 37 | 37 |
| 0090 | commentary[1].verse_ref | 12 | 12 |
| 0090 | commentary[2].verse_ref | 14 | 14 |
| 0091 | commentary[1].verse_ref | 14 | 14 |
| 0091 | commentary[2].verse_ref | 19 | 19 |
| 0091 | commentary[3].verse_ref | 20 | 20 |
| 0091 | commentary[4].verse_ref | 20 | 20 |
| 0091 | commentary[5].verse_ref | 22 | 22 |
| 0091 | commentary[6].verse_ref | 23 | 23 |
| 0099 | chapter_summary |  | None |
| 0101 | commentary[1].verse_ref | 12 | 12 |
| 0101 | commentary[2].verse_ref | 14 | 14 |
| 0101 | commentary[3].verse_ref | 14 | 14 |
| 0103 | commentary[1].verse_ref | 17 | 17 |
| 0103 | commentary[2].verse_ref | 25 | 25 |
| 0104 | commentary[1].verse_ref | 25 | 25 |
| 0106 | commentary[1].verse_ref | 1 | 1 |
| 0106 | commentary[2].verse_ref | 2 | 2 |
| 0112 | commentary[1].verse_ref | 20 | 20 |
| 0112 | commentary[2].verse_ref | 21 | 21 |
| 0112 | commentary[3].verse_ref | 24 | 24 |
| 0113 | commentary[3].french_commentary |  | None |
| 0117 | footnotes[(b)].text |  | מסות |
| 0119 | commentary[1].verse_ref | 41 | 41 |
| 0119 | commentary[2].verse_ref | 42 | 42 |
| 0119 | commentary[3].verse_ref | 43 | 43 |
| 0119 | commentary[4].verse_ref | 43 | 43 |
| 0121 | commentary[1].verse_ref | 49 | 49 |
| 0121 | commentary[2].verse_ref | 1 | 1 |
| 0121 | commentary[3].verse_ref | 3 | 3 |
| 0128 | commentary[1].verse_ref | 3 | 3 |
| 0128 | commentary[2].verse_ref | 5 | 5 |
| 0131 | commentary[1].verse_ref | 8 | 8 |
| 0131 | commentary[2].verse_ref | 8 | 8 |
| 0131 | commentary[3].verse_ref | 13 | 13 |
| 0131 | commentary[4].verse_ref | 13 | 13 |
| 0132 | commentary[1].verse_ref | 13 | 13 |
| 0132 | commentary[2].verse_ref | 16 | 16 |
| 0133 | commentary[1].verse_ref | 16 | 16 |
| 0133 | commentary[2].verse_ref | 21 | 21 |
| 0133 | commentary[3].verse_ref | 24 | 24 |
| 0133 | commentary[4].verse_ref | 25 | 25 |
| 0134 | footnotes[(a)].tags[0] |  | verse |
| 0134 | footnotes[(a)].text |  | Voyez 1 Rois 26:23 ; Isaïe 54:17 ; Job 33:26 ; Psaume 17:21 ; etc. |
| 0134 | footnotes[(b)].text | והשל גוים רבים | נשל גוים רבים |
| 0145 | commentary[1].verse_ref | 3 | 3 |
| 0145 | commentary[2].verse_ref | 4 | 4 |
| 0152 | commentary[3].french_translation |  | None |
| 0153 | commentary[1].verse_ref | 19 | 19 |
| 0154 | commentary[1].verse_ref | 1 | 1 |
| 0154 | commentary[2].verse_ref | 2 | 2 |
| 0154 | commentary[3].verse_ref | 3 | 3 |
| 0159 | commentary[1].verse_ref | 22 | 22 |
| 0159 | commentary[2].verse_ref | 23 | 23 |
| 0159 | commentary[3].verse_ref | 24 | 24 |
| 0161 | commentary[1].verse_ref | 1 | 1 |
| 0162 | commentary[1].verse_ref | 1 | 1 |
| 0162 | commentary[2].verse_ref | 3 | 3 |
| 0162 | commentary[3].verse_ref | 4 | 4 |
| 0162 | commentary[4].verse_ref | 6 | 6 |
| 0165 | commentary[1].verse_ref | 8 | 8 |
| 0165 | commentary[2].verse_ref | 8 | 8 |
| 0165 | commentary[3].verse_ref | 10 | 10 |
| 0165 | commentary[4].verse_ref | 12 | 12 |
| 0170 | commentary[2].french_commentary | …omme vous le savez _encore aujourd'hui._ comme vous le savez _encore aujourd'hui._ | …omme vous le savez _encore aujourd'hui._ |
| 0171 | commentary[1].verse_ref | 4 | 4 |
| 0171 | commentary[2].verse_ref | 6 | 6 |
| 0171 | commentary[3].verse_ref | 6 | 6 |
| 0176 | commentary[1].verse_ref | 17 | 17 |
| 0176 | commentary[2].verse_ref | 18 | 18 |
| 0176 | commentary[3].verse_ref | 20 | 20 |
| 0177 | commentary[1].verse_ref | 21 | 21 |
| 0177 | commentary[2].verse_ref | 24 | 24 |
| 0179 | commentary[1].verse_ref | 29 | 29 |
| 0179 | commentary[2].verse_ref | 30 | 30 |
| 0180 | commentary[1].verse_ref | 30 | 30 |
| 0180 | commentary[2].verse_ref | 30 | 30 |
| 0181 | commentary[1].verse_ref | 1 | 1 |
| 0181 | commentary[2].verse_ref | 2 | 2 |
| 0181 | commentary[3].verse_ref | 3 | 3 |
| 0184 | commentary[1].verse_ref | 6 | 6 |
| 0184 | commentary[2].verse_ref | 7 | 7 |
| 0184 | commentary[3].verse_ref | 8 | 8 |
| 0191 | commentary[1].verse_ref | 22 | 22 |
| 0191 | commentary[2].verse_ref | 27 | 27 |
| 0191 | commentary[3].verse_ref | 30 | 30 |
| 0199 | commentary[1].verse_ref | 13 | 13 |
| 0199 | commentary[2].verse_ref | 15 | 15 |
| 0205 | commentary[1].verse_ref | 5 | 5 |
| 0205 | commentary[2].verse_ref | 5 | 5 |
| 0205 | commentary[3].verse_ref | 5 | 5 |
| 0209 | commentary[1].verse_ref | 21 | 21 |
| 0209 | commentary[2].verse_ref | 22 | 22 |
| 0210 | commentary[1].verse_ref | 22 | 22 |
| 0210 | commentary[2].verse_ref | 28 | 28 |
| 0211 | commentary[1].verse_ref | 28 | 28 |
| 0211 | commentary[2].verse_ref | 1 | 1 |
| 0211 | commentary[3].verse_ref | 2 | 2 |
| 0212 | commentary[1].verse_ref | 2 | 2 |
| 0212 | commentary[2].verse_ref | 3 | 3 |
| 0213 | commentary[1].verse_ref | 3 | 3 |
| 0213 | commentary[2].verse_ref | 4 | 4 |
| 0219 | commentary[1].verse_ref | 14 | 14 |
| 0219 | commentary[2].verse_ref | 17 | 17 |
| 0219 | commentary[3].verse_ref | 17 | 17 |
| 0219 | commentary[4].verse_ref | 17 | 17 |
| 0219 | commentary[5].verse_ref | 18 | 18 |
| 0222 | commentary[1].verse_ref | 21 | 21 |
| 0224 | commentary[1].verse_ref | 2 | 2 |
| 0224 | commentary[2].verse_ref | 3 | 3 |
| 0226 | commentary[1].verse_ref | 5 | 5 |
| 0226 | commentary[2].verse_ref | 6 | 6 |
| 0229 | commentary[1].verse_ref | 8 | 8 |
| 0229 | commentary[2].verse_ref | 8 | 8 |
| 0229 | commentary[3].verse_ref | 9 | 9 |
| 0229 | commentary[4].verse_ref | 10 | 10 |
| 0230 | commentary[1].verse_ref | 10 | 10 |
| 0230 | commentary[2].verse_ref | 11 | 11 |
| 0233 | commentary[1].verse_ref | 18 | 18 |
| 0233 | commentary[2].verse_ref | 20 | 20 |
| 0234 | commentary[1].verse_ref | 20 | 20 |
| 0234 | commentary[2].verse_ref | 21 | 21 |
| 0234 | commentary[3].verse_ref | 22 | 22 |
| 0235 | commentary[1].verse_ref | 1 | 1 |
| 0235 | commentary[2].verse_ref | 1 | 1 |
| 0235 | commentary[3].verse_ref | 2 | 2 |
| 0235 | commentary[4].verse_ref | 3 | 3 |
| 0236 | commentary[1].verse_ref | 3 | 3 |
| 0236 | commentary[2].verse_ref | 5 | 5 |
| 0238 | commentary[1].verse_ref | 7 | 7 |
| 0238 | commentary[2].verse_ref | 8 | 8 |
| 0238 | commentary[3].verse_ref | 8 | 8 |
| 0239 | commentary[1].verse_ref | 8 | 8 |
| 0239 | commentary[2].verse_ref | 8 | 8 |
| 0239 | commentary[3].verse_ref | 8 | 8 |
| 0242 | commentary[1].verse_ref | 9 | 9 |
| 0242 | commentary[2].verse_ref | 10 | 10 |
| 0243 | commentary[1].verse_ref | 10 | 10 |
| 0243 | commentary[2].verse_ref | 12 | 12 |
| 0244 | commentary[1].verse_ref | 14 | 14 |
| 0244 | commentary[2].verse_ref | 15 | 15 |
| 0245 | commentary[1].verse_ref | 15 | 15 |
| 0245 | commentary[2].verse_ref | 16 | 16 |
| 0245 | commentary[3].verse_ref | 16 | 16 |
| 0248 | commentary[1].verse_ref | 17 | 17 |
| 0248 | commentary[2].verse_ref | 18 | 18 |
| 0252 | commentary[1].verse_ref | 3 | 3 |
| 0252 | commentary[2].verse_ref | 4 | 4 |
| 0253 | commentary[1].verse_ref | 4 | 4 |
| 0253 | commentary[2].verse_ref | 5 | 5 |
| 0253 | commentary[3].verse_ref | 6 | 6 |
| 0254 | commentary[1].verse_ref | 6 | 6 |
| 0254 | commentary[2].verse_ref | 8 | 8 |
| 0254 | commentary[3].verse_ref | 8 | 8 |
| 0256 | commentary[1].verse_ref | 10 | 10 |
| 0259 | commentary[1].verse_ref | 11 | 11 |
| 0259 | commentary[2].verse_ref | 11 | 11 |
| 0259 | commentary[3].verse_ref | 13 | 13 |
| 0259 | commentary[4].verse_ref | 14 | 14 |
| 0263 | commentary[1].verse_ref | 16 | 16 |
| 0263 | commentary[2].verse_ref | 19 | 19 |
| 0263 | commentary[3].verse_ref | 22 | 22 |
| 0268 | commentary[1].verse_ref | 9 | 9 |
| 0268 | commentary[2].verse_ref | 12 | 12 |
| 0268 | commentary[3].verse_ref | 13 | 13 |
| 0268 | commentary[4].verse_ref | 14 | 14 |
| 0269 | commentary[1].verse_ref | 14 | 14 |
| 0271 | commentary[1].verse_ref | 16 | 16 |
| 0271 | commentary[2].verse_ref | 17 | 17 |
| 0271 | commentary[3].verse_ref | 20 | 20 |
| 0273 | commentary[1].verse_ref | 2 | 2 |
| 0276 | commentary[1].verse_ref | 6 | 6 |
| 0276 | commentary[2].verse_ref | 7 | 7 |
| 0277 | commentary[1].verse_ref | 7 | 7 |
| 0277 | commentary[2].verse_ref | 8 | 8 |
| 0277 | commentary[3].verse_ref | 9 | 9 |
| 0278 | commentary[1].verse_ref | 9 | 9 |
| 0278 | commentary[2].verse_ref | 10 | 10 |
| 0280 | commentary[1].verse_ref | 10 | 10 |
| 0282 | commentary[1].verse_ref | 12 | 12 |
| 0282 | commentary[2].verse_ref | 14 | 14 |
| 0282 | commentary[3].verse_ref | 16 | 16 |
| 0283 | commentary[1].verse_ref | 16 | 16 |
| 0283 | commentary[2].verse_ref | 17 | 17 |
| 0283 | commentary[3].verse_ref | 19 | 19 |
| 0285 | commentary[1].verse_ref | 19 | 19 |
| 0285 | commentary[2].verse_ref | 20 | 20 |
| 0286 | commentary[1].verse_ref | 1 | 1 |
| 0286 | commentary[2].verse_ref | 2 | 2 |
| 0287 | commentary[1].verse_ref | 2 | 2 |
| 0287 | commentary[2].verse_ref | 2 | 2 |
| 0287 | commentary[3].verse_ref | 3 | 3 |
| 0288 | commentary[1].verse_ref | 3 | 3 |
| 0288 | commentary[2].verse_ref | 4 | 4 |
| 0288 | commentary[3].verse_ref | 4 | 4 |
| 0288 | commentary[4].verse_ref | 4 | 4 |
| 0288 | commentary[5].verse_ref | 5 | 5 |
| 0291 | commentary[1].verse_ref | 9 | 9 |
| 0291 | commentary[2].verse_ref | 10 | 10 |
| 0291 | commentary[3].verse_ref | 11 | 11 |
| 0294 | commentary[1].verse_ref | 12 | 12 |
| 0294 | commentary[2].verse_ref | 14 | 14 |
| 0295 | commentary[1].verse_ref | 14 | 14 |
| 0295 | commentary[2].verse_ref | 15 | 15 |
| 0295 | commentary[3].verse_ref | 16 | 16 |
| 0296 | commentary[1].verse_ref | 16 | 16 |
| 0296 | commentary[2].verse_ref | 17 | 17 |
| 0298 | commentary[1].verse_ref | 18 | 18 |
| 0298 | commentary[2].verse_ref | 19 | 19 |
| 0299 | commentary[1].verse_ref | 19 | 19 |
| 0300 | commentary[1].verse_ref | 19 | 19 |
| 0300 | commentary[2].verse_ref | 22 | 22 |
| 0300 | commentary[3].verse_ref | 23 | 23 |
| 0302 | commentary[1].verse_ref | 23 | 23 |
| 0307 | commentary[1].verse_ref | 5 | 5 |
| 0307 | commentary[2].verse_ref | 6 | 6 |
| 0311 | commentary[1].verse_ref | 12 | 12 |
| 0311 | commentary[2].verse_ref | 14 | 14 |
| 0311 | commentary[3].verse_ref | 14 | 14 |
| 0314 | commentary[1].verse_ref | 19 | 19 |
| 0314 | commentary[2].verse_ref | 21 | 21 |
| 0314 | commentary[3].verse_ref | 22 | 22 |
| 0315 | commentary[1].verse_ref | 25 | 25 |
| 0315 | commentary[2].verse_ref | 29 | 29 |
| 0316 | commentary[1].verse_ref | 29 | 29 |
| 0316 | commentary[2].verse_ref | 1 | 1 |
| 0317 | commentary[1].verse_ref | 1 | 1 |
| 0317 | commentary[2].verse_ref | 1 | 1 |
| 0319 | commentary[1].verse_ref | 2 | 2 |
| 0319 | commentary[2].verse_ref | 2 | 2 |
| 0320 | commentary[1].verse_ref | 2 | 2 |
| 0320 | commentary[2].verse_ref | 3 | 3 |
| 0321 | commentary[1].verse_ref | 3 | 3 |
| 0321 | commentary[2].verse_ref | 4 | 4 |
| 0321 | commentary[3].verse_ref | 6 | 6 |
| 0331 | commentary[1].verse_ref | 24 | 24 |
| 0337 | commentary[1].verse_ref | 6 | 6 |
| 0337 | commentary[2].verse_ref | 6 | 6 |
| 0337 | commentary[3].verse_ref | 7 | 7 |
| 0337 | commentary[4].verse_ref | 8 | 8 |
| 0338 | commentary[1].verse_ref | 8 | 8 |
| 0338 | commentary[2].verse_ref | 10 | 10 |
| 0338 | commentary[3].verse_ref | 12 | 12 |
| 0338 | commentary[4].verse_ref | 14 | 14 |
| 0340 | commentary[1].verse_ref | 16 | 16 |
| 0340 | commentary[2].verse_ref | 19 | 19 |
| 0340 | commentary[3].verse_ref | 2 | 2 |
| 0341 | commentary[1].verse_ref | 2 | 2 |
| 0341 | commentary[2].verse_ref | 2 | 2 |
| 0343 | commentary[1].verse_ref | 4 | 4 |
| 0343 | commentary[2].verse_ref | 5 | 5 |
| 0344 | commentary[1].verse_ref | 5 | 5 |
| 0344 | commentary[2].verse_ref | 6 | 6 |
| 0346 | commentary[1].verse_ref | 7 | 7 |
| 0346 | commentary[2].verse_ref | 9 | 9 |
| 0349 | commentary[1].verse_ref | 2 | 2 |
| 0353 | commentary[1].verse_ref | 11 | 11 |
| 0353 | commentary[2].verse_ref | 12 | 12 |
| 0353 | commentary[3].verse_ref | 13 | 13 |
| 0353 | commentary[4].verse_ref | 14 | 14 |
| 0359 | commentary[1].verse_ref | 8 | 8 |
| 0359 | commentary[2].verse_ref | 12 | 12 |
| 0360 | commentary[1].verse_ref | 12 | 12 |
| 0360 | commentary[2].verse_ref | 15 | 15 |
| 0369 | commentary[1].verse_ref | 27 | 27 |
| 0369 | commentary[2].verse_ref | 27 | 27 |
| 0369 | commentary[3].verse_ref | 28 | 28 |
| 0369 | commentary[4].verse_ref | 29 | 29 |
| 0372 | commentary[1].verse_ref | 40 | 40 |
| 0372 | commentary[2].verse_ref | 42 | 42 |
| 0372 | commentary[3].verse_ref | 43 | 43 |
| 0372 | commentary[4].verse_ref | 46 | 46 |
| 0375 | commentary[2].chapter | 28 |  |
| 0375 | commentary[2].commentary_id | 2 |  |
| 0375 | commentary[2].french_commentary | On peut traduire l'Hébreu : _Et les fruits de votre terre, jusqu'à ce que vous soyez entièrement ravagés_, ^{(b)} ou, jusqu'à ce qu'il vous ait consumé ; il ne laissera rien dans le pays ; il y fera le dégât, tandis qu'il y aura de quoi ravager. Les Septante n'ont point exprimé, _donec intereas._ |  |
| 0375 | commentary[2].french_translation | Et les fruits de votre terre, jusqu'à ce que vous périssiez. |  |
| 0375 | commentary[2].latin_quote | ET FRUCTUS TERRÆ TUÆ, DONEC INTEREAS. |  |
| 0375 | commentary[2].verse_ref | 51 |  |
| 0375 | commentary[3].chapter |  | 28 |
| 0375 | commentary[3].commentary_id |  | 3 |
| 0375 | commentary[3].french_commentary |  | On peut traduire l'Hébreu : _Et les fruits de votre terre, jusqu'à ce que vous soyez entièrement ravagés_, ^{(b)} ou, jusqu'à ce qu'il vous ait consumé ; il ne laissera rien dans le pays ; il y fera le dégât, tandis qu'il y aura de quoi ravager. Les Septante n'ont point exprimé, _donec intereas._ |
| 0375 | commentary[3].french_translation |  | Et les fruits de votre terre, jusqu'à ce que vous périssiez. |
| 0375 | commentary[3].latin_quote |  | ET FRUCTUS TERRÆ TUÆ, DONEC INTEREAS. |
| 0375 | commentary[3].verse_ref |  | 51 |
| 0375 | commentary[3].chapter | 28 |  |
| 0375 | commentary[3].commentary_id | 3 |  |
| 0375 | commentary[3].french_commentary | Cruauté inouïe, dont on a des exemples parmi les Juifs. Baruch ^{(c)} reconnaît qu'ils ont été réduits à de si terribles extrémités, que les mères ont été obligées de manger la chair de leurs fils, et de leurs filles. Jérémie fait le même reproche aux femmes de Jérusalem. ^{(d)} L'Histoire des Rois nous apprend, que dans le siège de Samarie par les Syriens, deux femmes convinrent de manger leurs propres enfants ; l'une le fit effectivement, et l'autre cacha le sien pour le dérober à cette cruauté. ^{(e)} Josèphe l'Historien ^{(f)} raconte l'histoire d'une mère qui tua et qui mangea son enfant, qu'elle avait à la mamelle, pendant le dernier siège de Jérusalem par les Romains. En voilà plus qu'il n'en faut pour justifier la prédiction de Moïse. |  |
| 0375 | commentary[3].french_translation | Vous mangerez le fruit de votre ventre. |  |
| 0375 | commentary[3].latin_quote | COMEDES FRUCTUM UTERI TUI. |  |
| 0375 | commentary[3].verse_ref | 53 |  |
| 0375 | commentary[4].chapter |  | 28 |
| 0375 | commentary[4].commentary_id |  | 4 |
| 0375 | commentary[4].french_commentary |  | Cruauté inouïe, dont on a des exemples parmi les Juifs. Baruch ^{(c)} reconnaît qu'ils ont été réduits à de si terribles extrémités, que les mères ont été obligées de manger la chair de leurs fils, et de leurs filles. Jérémie fait le même reproche aux femmes de Jérusalem. ^{(d)} L'Histoire des Rois nous apprend, que dans le siège de Samarie par les Syriens, deux femmes convinrent de manger leurs propres enfants ; l'une le fit effectivement, et l'autre cacha le sien pour le dérober à cette cruauté. ^{(e)} Josèphe l'Historien ^{(f)} raconte l'histoire d'une mère qui tua et qui mangea son enfant, qu'elle avait à la mamelle, pendant le dernier siège de Jérusalem par les Romains. En voilà plus qu'il n'en faut pour justifier la prédiction de Moïse. |
| 0375 | commentary[4].french_translation |  | Vous mangerez le fruit de votre ventre. |
| 0375 | commentary[4].latin_quote |  | COMEDES FRUCTUM UTERI TUI. |
| 0375 | commentary[4].verse_ref |  | 53 |
| 0375 | commentary[4].chapter | 28 |  |
| 0375 | commentary[4].commentary_id | 4 |  |
| 0375 | commentary[4].french_commentary | À la lettre : Il lui enviera et lui refusera la chair de ses propres enfants. L'Hébreu : _Son œil sera mauvais à l'égard de son frère, pour ne lui pas donner, etc._ Il épargnera, il gardera pour lui-même cette |  |
| 0375 | commentary[4].french_translation | Refusera à son frère et ne lui voudra pas donner. |  |
| 0375 | commentary[4].latin_quote | INVIDEBIT FRATRI SUO… NE DET EIS. |  |
| 0375 | commentary[4].verse_ref | 54 |  |
| 0375 | commentary[5].chapter |  | 28 |
| 0375 | commentary[5].commentary_id |  | 5 |
| 0375 | commentary[5].french_commentary |  | À la lettre : Il lui enviera et lui refusera la chair de ses propres enfants. L'Hébreu : _Son œil sera mauvais à l'égard de son frère, pour ne lui pas donner, etc._ Il épargnera, il gardera pour lui-même cette |
| 0375 | commentary[5].french_translation |  | Refusera à son frère et ne lui voudra pas donner. |
| 0375 | commentary[5].latin_quote |  | INVIDEBIT FRATRI SUO… NE DET EIS. |
| 0375 | commentary[5].verse_ref |  | 54 |
| 0380 | commentary[1].verse_ref | 1 | 1 |
| 0380 | commentary[2].verse_ref | 3 | 3 |
| 0382 | commentary[1].verse_ref | 6 | 6 |
| 0382 | commentary[2].verse_ref | 9 | 9 |
| 0382 | commentary[3].verse_ref | 10 | 10 |
| 0382 | commentary[4].verse_ref | 11 | 11 |
| 0393 | commentary[1].verse_ref | 11 | 11 |
| 0393 | commentary[2].verse_ref | 12 | 12 |
| 0393 | commentary[3].verse_ref | 13 | 13 |
| 0393 | commentary[4].verse_ref | 14 | 14 |
| 0394 | commentary[1].verse_ref | 14 | 14 |
| 0394 | commentary[2].verse_ref | 15 | 15 |
| 0394 | commentary[3].verse_ref | 20 | 20 |
| 0400 | commentary[1].verse_ref | 12 | 12 |
| 0400 | commentary[2].verse_ref | 17 | 17 |
| 0400 | commentary[3].verse_ref | 19 | 19 |
| 0404 | commentary[1].verse_ref | 30 | 30 |
| 0404 | commentary[2].verse_ref | 1 | 1 |
| 0408 | commentary[1].verse_ref | 8 | 8 |
| 0417 | commentary[1].verse_ref | 27 | 27 |
| 0422 | commentary[3].french_commentary |  | None |
| 0432 | commentary[1].verse_ref | 8 | 8 |
| 0432 | commentary[2].verse_ref | 9 | 9 |
| 0445 | commentary[1].verse_ref | 25 | 25 |
| 0445 | commentary[2].verse_ref | 26 | 26 |
| 0445 | commentary[3].verse_ref | 26 | 26 |
| 0448 | commentary[1].verse_ref | 1 | 1 |
| 0448 | commentary[2].verse_ref | 1 | 1 |
| 0449 | commentary[1].verse_ref | 1 | 1 |
| 0449 | commentary[2].verse_ref | 2 | 2 |
| 0449 | commentary[3].verse_ref | 3 | 3 |
| 0449 | commentary[4].verse_ref | 3 | 3 |
| 0450 | commentary[1].verse_ref | 3 | 3 |
| 0450 | commentary[2].verse_ref | 5 | 5 |
| 0451 | commentary[1].verse_ref | 5 | 5 |
| 0451 | commentary[2].verse_ref | 5 | 5 |
| 0451 | commentary[3].verse_ref | 6 | 6 |
| 0454 | commentary[1].verse_ref | 10 | 10 |
| 0455 | commentary[1].verse_ref | 10 | 10 |

## 61fe385d0 Deuteronomy step 2: the print's errata

10 fields.

| page | field | before | after |
|---|---|---|---|
| 0102 | commentary[1].french_commentary | …e de Ruben était borné au Septentrion, pour le torrent de Jeboc, et par les montagnes de Galaad : et au Midi, pour le torrent d'Arnon, qui passe au milie… | …e de Ruben était borné au Septentrion, par le torrent de Jeboc, et par les montagnes de Galaad : et au Midi, par le torrent d'Arnon, qui passe au milie… |
| 0115 | commentary[2].french_commentary | …rez, ou en quittant l'idolâtrie où vous étiez engagés), vous chercherez _le Seigneu… | …rez, ou en quittant l'idolâtrie où vous serez engagés), vous chercherez _le Seigneu… |
| 0144 | commentary[1].french_commentary | … de son peuple par la tentation, Dieu a enfin compassion de lui. Verset 16. | … de son peuple par la tentation, Dieu a compassion de lui. Verset 16. |
| 0247 | commentary[1].french_commentary | …inq femmes à la fois. Léon de Modène dit, faussement, qu'aujourd'hui les Juifs qui vivent dan… | …inq femmes à la fois. Léon de Modène dit qu'aujourd'hui les Juifs qui vivent dan… |
| 0284 | commentary[1].french_commentary | …ut ceci, que ces choses ne soient point contraires aux ennemis d'un Royaume ; car autrement il peut s'en servir contre | …ut ceci, que ces choses ne soient point à l'usage des ennemis du Royaume ; car autrement le Général peut s'en servir contre |
| 0323 | commentary[3].french_commentary | …les Armées. Voyez ce qu'on a dit sur les, Nombres 31:6. | …les Armées. Voyez ce qu'on a dit sur les Nombres 31:6. |
| 0394 | commentary[2].french_commentary | …il a prononcées dans les trois chapitres. C'est à vous à choisir entre le bien e… | …il a prononcées dans les trois chapitres précédents. C'est à vous à choisir entre le bien e… |
| 0400 | commentary[3].french_commentary | …ce qu'il venait de leur dire, puisque ces Prophéties est comme un précis du Deutéronome. Que… | …ce qu'il venait de leur dire, puisque ce Cantique est comme un précis du Deutéronome. Que… |
| 0410 | commentary[3].french_commentary | …t de leur faire prendre l'habitude de les pratiquer. Ce n'était point une petite … | …t de leur faire prendre l'habitude de le pratiquer. Ce n'était point une petite … |
| 0442 | commentary[1].french_commentary | …modestie du Législateur, qui écrivait ce cantique. Ainsi je préférerais l'opinion qui l'e… | …modestie du Législateur, qui écrivait ces Prophéties. Ainsi je préférerais l'opinion qui l'e… |

## 202b23b62 Deuteronomy step 3: 223 footnotes corrected against the Vienna print

223 fields.

| page | field | before | after |
|---|---|---|---|
| 0074 | footnotes[(c)].text | סוף-ים | מול סוף |
| 0076 | footnotes[(c)].text | 1 Machabées 12:38 Simon ædificavit Ad jada in Sephela. et munivit eam. Voyez B… | 1 Machabées 12:38 Simon ædificavit Adjada in Sephela. et munivit eam. Voyez B… |
| 0077 | footnotes[(a)].text | טרחכם. 70. τὸ κόπον. | טרחכם 70. τὸν κόπον. |
| 0077 | footnotes[(c)].text | Ἄνδρας σοφὸς, et ἐπιστήμονας, et συνετούς. | ἄνδρας σοφοὺς, καὶ ἐπιστήμονας, καὶ συνετούς. |
| 0078 | footnotes[(b)].text | לשבטיכם שטרים ושטרם καὶ γραμματοεισαγωγεῖς ὑμῶν. | ושטרים לשבטיכם γραμματοεισαγωγεῖς τοῖς κριταῖς ὑμῶν. |
| 0081 | footnotes[(a)].text | תמרו את פי יהוה אלהיכם | ותמרו את פי יהוה אלהיכם |
| 0084 | footnotes[(a)].text | תזידו | ותזדו |
| 0084 | footnotes[(b)].text | Παρεβιάσασθε. | παραβιασάμενοι. |
| 0089 | footnotes[(a)].text | Dérivé de l'Hébreu אמת terreur. | Dérivé de l'Hébreu אימת terreur. |
| 0097 | footnotes[(b)].text | החרמנו כל עיר מתים הנשים והטף | החרם כל עיר מתים הנשים והטף |
| 0098 | footnotes[(e)].text | כל ערי המישר על ערי המישר | כל ערי המישר πᾶσαι πόλεις μισώρ. |
| 0099 | footnotes[(b)].text | איש אמה | באמת איש |
| 0104 | footnotes[(c)].text | Strabon, livre 16. κοίλη συρία ; idíos i τῆ Λιβάνῳ ἢ τῶ ἀντιλιβάνῳ ἀφωρισμένη. | Strabon, livre 16. κοίλη συρία ; ἰδίως ἡ τῷ Λιβάνῳ ἢ τῶ ἀντιλιβάνῳ ἀφωρισμένη. |
| 0107 | footnotes[(d)].text | מי גוי גדול אשר לו אלהים קרבים אליו | כי מי גוי גדל אשר לו אלהים קרבים אליו |
| 0109 | footnotes[(c)].text | Le même, chapitre 6. διὰ πέντε ἐν ἑκατέρᾳ, ἀνὰ δύο καὶ ἥμισυ κατὰ πλευρὰν ἑκατέραν. | Le même, chapitre 6. ἀνὰ πέντε εἰς ἑκατέραν, ἀνὰ δύο δὲ καὶ ἥμισυ κατὰ μέτωπον ἐγκατέθετο. |
| 0113 | footnotes[(n)].text | ונושנתם בארץ והשחתם ועשיתם פסל תמונת כל וגו | ונושנתם בארץ והשחתם ועשיתם פסל תמונה כל וגו |
| 0118 | footnotes[(a)].text | מוראים גדולים En le dérivant de ירא craindre. | מוראים גדלים En le dérivant de ירא craindre. |
| 0120 | footnotes[(e)].text | שיאון | שיאן |
| 0125 | footnotes[(a)].text | שקר עז Exode 20:16. | עד שקר Exode 20:16. |
| 0130 | footnotes[(a)].text | …hrasti Caract. et Aristophan. Equit. Καθάπερ αἱ τίτθαι σιτίον κακόν. Μεταξύομεν γὰρ, τῷ λόγῳ σιτίζεται. Λέγει δ᾽ ἐκείνῳ τριακάδων κατιόντων. | …hrasti Caract. et Aristophan. Equit. Καθώσπερ αἱ τίτθαι σιτίζεις κακῶς. Μασώμενος γὰρ, τῷ μὲν ὀλίγον ἐντιθεὶς, Αὐτὸς δ᾽ ἐκείνου τριπλάσιον κατέσπακας. |
| 0131 | footnotes[(a)].text | והיו לטטפת בין עיניך | והיו לטטפות בין עיניך |
| 0131 | footnotes[(b)].text | Καὶ ἔσται ἀσάλευτον πρὸ ὀφθαλμῶν σου. | καὶ ἔστωσαν ἀσάλευτα πρὸ ὀφθαλμῶν σου. |
| 0133 | footnotes[(b)].text | לשוב לנו כל הימים לחיותנו כהיום הזה | לטוב לנו כל הימים לחיותנו כהיום הזה |
| 0138 | footnotes[(b)].text | יהוה אלהינו הוא האלהים האל הנאמן | יהוה אלהיך הוא האלהים האל הנאמן |
| 0138 | footnotes[(c)].text | משלם לשנאיו אל פניו להאביד לא יאחר לשנאו אל פניו ישלם לו | משלם לשנאיו אל פניו להאבד לא יאחר לשניו אל פניו ישלם לו |
| 0140 | footnotes[(a)].text | כל חלי וכל מדוה מצרים הרעים | כל חלי וכל מדוי מצרים הרעים |
| 0140 | footnotes[(d)].text | Juvénal, Satire 13, vers 92. Dummodo, vel cæcus, teneam quos abnegonummos ; Et phtisis, et vomica putres, et dimidium crus Sunt tanti. Ovide, Pontiques, livre 1, élégie 1. vidi ego linigera numen violasse sacerdotem Isidis, Isiacos ante sedere focos. Alter ob huic similem privatus lumine culpam Clamabat media se meruisse via. | Juvénal, Satire 13, vers 92. Dummodò, vel cæcus, teneam quos abnego nummos ; Et phtisis, et vomica putres, et dimidium crus Sunt tanti. Ovide, Pontiques, livre 1, élégie 1. Vidi ego linigeræ numen violasse fatentem Isidis, Isiacos ante sedere focos. Alter ob huic similem privatus lumine culpam Clamabat mediâ se meruisse viâ. |
| 0141 | footnotes[(c)].text | Υ̓ τραχὺν ἀπὸ προσώπου ἀυτῶν. | Οὐ τρωθήσῃ ἀπὸ προσώπου αὐτῶν. |
| 0141 | footnotes[(d)].text | והם מהומה גדלה עד השמדם | והמם מהומה גדלה עד השמדם |
| 0147 | footnotes[(a)].text | רגלך לא בצקה | ורגלך לא בצקה |
| 0147 | footnotes[(b)].text | Ὁ πέλνς sοὐ οὐκ ἐτυλώθη. | οἱ πόδες σου οὐκ ἐτυλώθησαν. |
| 0153 | footnotes[(a)].text | Τὰ πάτρια ἔθη κακῶς ἔχει μεταβάλλειν ἀπλῶς εἰς ἕτερα. Aristote, Rhétorique à Alexandre. | τὰ πάτρια ἔθη παρὰ πᾶσι παραβαίνειν ἄδικον ἔστι. Aristote, Rhétorique à Alexandre. |
| 0154 | footnotes[(a)].text | אתה עבר 70 ou διαβαίνεις. | אתה עבר 70. σὺ διαβαίνεις. |
| 0156 | footnotes[(a)].text | Ἀπειθεῖτε διαπαντὸς τῷ κυρίῳ. | ἀπειθοῦντες διατελεῖτε τὰ πρὸς κύριον. |
| 0158 | footnotes[(b)].text | דק היטב עד אשר דק לעפר | אכת אתו טחון היטב עד אשר דק לעפר |
| 0168 | footnotes[(a)].text | …ns saint Justin, Exhortation aux Grecs. \| Αὐτόχθονας ἅπαντας ὀνομάζοντες δίκην ἀγρῶν. Μὴ γινώσκοντες Θεὸν, ἀλλ᾽ ἐξ Ἑβραίων | …ns saint Justin, Exhortation aux Grecs. Μοῦνοι χαλδαῖοι σοφίην λάχον, ἠδ᾽ ἄρ᾽ Ἑβραῖοι Αὐτογένητον ἄνακτα σεβαζόμενοι θεὸν ἁγνῶς. |
| 0169 | footnotes[(b)].text | שמרת משמרתו וחקתיו ומשפטיו ומצותיו | שמרת משמרתו וחקתיו ומשפטיו ומצוותיו |
| 0171 | footnotes[(b)].text | כל היקום אשר ברגליהם בתוך כל ישראל | כל היקום אשר ברגליהם בקרב כל ישראל |
| 0172 | footnotes[(a)].text | כארץ מצרים היא אשר יצאתם משם אשר תזרע את… | לא כארץ מצרים היא אשר יצאתם משם אשר תזרע את… |
| 0174 | footnotes[(k)].text | Ὑετὸν τὰς χάριτας· ἀεὶ εὔκαιρον· ὄψιμον. | ὑετὸν τῆς γῆς σου καθ᾽ ὥραν πρώϊμον καὶ ὄψιμον. |
| 0174 | footnotes[(l)].text | … livre 2 appelle la pluie du Printemps, ὄψιμον ὄμβρον, et celle de l'Automne, πρόμον ὄμβρον. | … livre 2 appelle la pluie du Printemps, ὥριον ὄμβρον, et celle de l'Automne, ὀπωρινὸν ὄμβρον. |
| 0175 | footnotes[(f)].text | יפתה לבבכם | פן יפתה לבבכם |
| 0175 | footnotes[(g)].text | …δία ὑμῶν. Je pense qu'il faut lire, μὴ ἐκπλαγῇ, conformément au texte. | …δία ὑμῶν. Je pense qu'il faut lire, μὴ ἐπλανήθη, conformément au texte. |
| 0177 | footnotes[(c)].text | Sénèque, Les Troyennes. Voyez adagia Desrij. | Sénèque, Les Troyennes. Voyez adagia Delrii. |
| 0180 | footnotes[(b)].text | Καὶ ἐν τῆ γῆ τῶν χαναναίων, τῶν κατοικούντων παρὰ τὴν ὁδὸν δυσμῶν ἡλίκ, ἐχόμενοι γαλγαλ, ἐπὶ τῆς δρυὸς τῆς ὑψηλῆς. | καὶ ἰδοὺ ταῦτα πέραν τοῦ ἰορδάνου, ὀπίσω ὁδὸν δυσμῶν ἡλίου, ἐν γῇ χαναὰν, ὁ κατοικῶν ἐπὶ δυσμῶν ἐχόμενος τοῦ γαλγὰλ, πλησίον τῆς δρυὸς τῆς ὑψηλῆς. |
| 0182 | footnotes[(b)].text | מצבה mis etiam ἀνδριάς. | מצבה τὰς στήλας αὐτῶν. |
| 0182 | footnotes[(f)].text | Ἐν μία τῶν πόλεων ὑμῶν. Dans d'autres Exemplaires : ἐν μια τῶν Φυλῶν ὑμῶν. | Ἐν μίᾳ τῶν πόλεων ὑμῶν. Dans d'autres Exemplaires : ἐν μίᾳ τῶν φύλων ὑμῶν. |
| 0183 | footnotes[(f)].text | תרומת ידכם | תרומת ידיכם |
| 0183 | footnotes[(g)].text | Τὰς ἀπαρχὰς ὑμῶν. Car ces termes ont un rapport vi… | Τὰς ὁμολογίας ὑμῶν. Car ces termes ont un rapport vi… |
| 0184 | footnotes[(b)].text | כל משלח ידכם | בכל משלח ידיכם |
| 0195 | footnotes[(b)].text | חולם חלום | חלם החלום |
| 0196 | footnotes[(e)].text | אשר בחיקך Uxor sinus tui. | אשת חיקך Uxor sinûs tui. |
| 0197 | footnotes[(b)].text | תומת תגרנו | הרג תהרגנו |
| 0197 | footnotes[(e)].text | Ἀναγγέλλων ἀναγγελεῖς περὶ αὐτοῦ. Ils ont lu, הגד תגיד | ἀναγγέλλων ἀναγγελεῖς περὶ αὐτοῦ. Ils ont lu, הגיד תגידנו |
| 0198 | footnotes[(c)].text | בליעל | בני בליעל |
| 0198 | footnotes[(d)].text | Prosaït, בליעל non בליעל | Profuit, יעל non בלי |
| 0198 | footnotes[(e)].text | Jugum, בליעל non על | Jugum, על non בלי |
| 0201 | footnotes[(a)].text | אל תוך רחבה 70. εἰς τὰς πλατείας αὐτῆς. | אל תוך רחבה 70. εἰς τὰς διόδους αὐτῆς. |
| 0202 | footnotes[(a)].text | בניס אתם ליהוה | בנים אתם ליהוה |
| 0202 | footnotes[(c)].text | Ἡ κοφθήσεσθε. | οὐ κοφθήσεσθε. |
| 0202 | footnotes[(d)].text | Ἡ φθείρεσθε. | οὐ φοιβήσεσθε. |
| 0202 | footnotes[(e)].text | לא תתגדד | לא התגדד |
| 0203 | footnotes[(a)].text | לא תשימו קרחה בין עיניכם למת | לא תשימו קרחה בין עיניכם למות |
| 0203 | footnotes[(f)].text | …oise, lettre 58, nouvelle édition, Sabinæ. Casariem et supercilia radunt, si quando Isidis … | …oise, lettre 58, nouvelle édition, Sabino. Capita et supercilia radunt, si quando Isidis … |
| 0204 | footnotes[(a)].text | שור שה כשבים ושרו עזים | שור שה כשבים ושה עזים |
| 0205 | footnotes[(a)].text | דישן | דישון |
| 0207 | footnotes[(d)].text | דאה | דיאה |
| 0207 | footnotes[(i)].text | …s Bochart, De animalibus sacris, partie 1, livre 2, chapitre 14. | …s Bochart, De animalibus sacris, partie 2, livre 2, chapitre 14. |
| 0213 | footnotes[(c)].text | Ὅτι οὐκ ἔσται ἐν σοὶ ἐνδεὴς, ὅτι οὐκ ἔσται | ἄφεσιν ποιήσεις τοῦ χρέους σου, ὅτι οὐκ ἔσται ἐν σοὶ ἐνδεής. |
| 0215 | footnotes[(b)].text | Δανείσεις ἔθνεσι πολλοῖς, σὺ δὲ οὐ δανείσῃ. | Δανιεῖς ἔθνεσι πολλοῖς, σὺ δὲ οὐ δανιῇ. |
| 0217 | footnotes[(b)].text | לא ירע לבבך בתתך לו כי בגלל הדבר הזה יבר… | ולא ירע לבבך בתתך לו כי בגלל הדבר הזה יבר… |
| 0220 | footnotes[(b)].text | משנה שכיר עבדך שש שנים | כי משנה שכר שכיר עבדך שש שנים |
| 0220 | footnotes[(d)].text | Ésaïe 16:14 In tribus annis quasi annis mercenarii. | Ésaïe 16:14 In tribus annis quasi anni mercenarii. |
| 0225 | footnotes[(b)].text | לחם עני | לחם עוני |
| 0225 | footnotes[(e)].text | בחיפזון יצאת מארץ 70. ἐν σπουδῇ ἐξελθεῖν. | בחפזון יצאת 70. ἐν σπουδῇ ἐξήλθετε. |
| 0227 | footnotes[(d)].text | Ἕψεις ὴ ἀπόλοις. | ἑψήσεις καὶ ὀπτήσεις. |
| 0228 | footnotes[(b)].text | Verset 8 Quia collecta est Domini. L'Hébreu retentio, ou, interdictum Domino, etc. | Verset 8. Quia collecta est Domini. L'Hébreu Quia retentio, ou, interdictum Domino, etc. |
| 0229 | footnotes[(b)].text | Τῇ ἑβδόμη ἐξόδιον ἑορτά. | τῇ ἑβδόμῃ ἐξόδιον ἑορτὴ κυρίῳ. |
| 0229 | footnotes[(d)].text | מסת נדבת ידך. | מסה נדבת ידך |
| 0230 | footnotes[(b)].text | καθ' ὅτι ἰσχύει ἡ χείρ σ8 Ita Vatable ; Grotius. | καθ' ὅτι ἰσχύει ἡ χείρ σου. Ita Vatable ; Grotius ; Rabbi Salomon ; et Kimhi. |
| 0232 | footnotes[(a)].text | שפטים ושטרים | שפתים ושטרים |
| 0234 | footnotes[(a)].text | Hecatæus de Jérosolymites. Φύτωμα πλῆθος δένδρων, ὅπερ ἀποδίδει ἡ ἱερὰ Γραφή. | Hecatæus de Jerosolymis. οὐδὲ φύτευμα παντελῶς οὐθὲν, οἷον ἀλσῶδες ἤ τι τοιοῦτον. |
| 0234 | footnotes[(b)].text | לא תטע לך מצבה | לא תעשה לך מצבה |
| 0247 | footnotes[(a)].text | …aïmonide, Halachoth Melachim, chapitre 3 Voyez Schickard, De jure regis, chapitre 1. | …aïmonide, Halachoth Melachim, chapitre 3. Voyez Schikard, De jure regis, chapitre 2. |
| 0247 | footnotes[(c)].text | Ne quis Judæorum morem suam in conjunctionibus retineret, nec juxt… | Ne quis Judæorum morem suum in conjunctionibus retineret, nec juxt… |
| 0248 | footnotes[(d)].text | …teronomium legis Moysi, quod ille digessit coram filiis Israel. | …teronomium legis Moysi, quod ille digesserat coram filiis Israel. |
| 0248 | footnotes[(e)].text | והיה כשבתו על כסא ממלכתו וכתב לו את משנה התורה… | והיה בשבתו על כסא ממלכתו וכתב לו את משנה התורה… |
| 0249 | footnotes[(a)].text | Philon, de creatione principis. κελύει γὰρ, ὡς Ταινιόζειν ἑαυτὸν ἀντίγραφον, κεφαλαίῳ τῶν πατρίων ἀναγινώσκειν τῆς ἡμέρας. | Philon, de creatione principis. κελεύει τὴν ἐπινομίδα γράψαι αὐτοχειρίᾳ, κεφαλαιώδη τύπον περιέχουσαν ἁπάντων τῶν νόμων. |
| 0257 | footnotes[(a)].text | Scoliast. Horatii. Palisa… sunt apud rusticos, ut cum fœno contextis stipulis ignem magnum trasiliant, his paliibus se expiari credentes. | Scoliast. Horatii. Palisia… sunt apud rusticos, ut cum fœno contextis stipulis ignem magnum trasiliant, his palisibus se expiari credentes. |
| 0257 | footnotes[(k)].text | עונן. ἐπαοιδόμενος. | מעונן 70. κληδονιζόμενος. |
| 0257 | footnotes[(l)].text | Οἰωνιζόμενος. | מנחש οἰωνιζόμενος. |
| 0257 | footnotes[(m)].text | Φαρμακός. מכשף | φαρμακός. מכשף |
| 0258 | footnotes[(a)].text | חבר חבר 70. ἐπάδων. | חבר חבר 70. ἐπᾴδων. |
| 0259 | footnotes[(d)].text | תמים יהיה עם יהוה On voit par les Proverbes 28. 18 que תמים est opposé au fourbe et au t… | תמים תהיה עים יהוה אלהיך On voit par les Proverbes 28:18 que תמים est opposé au fourbe et au t… |
| 0260 | footnotes[(a)].text | נחנ לא כן נתן לך יהוה אלהיך | ואתה לא כן נתן לך יהוה אלהיך |
| 0264 | footnotes[(c)].text | Οὐκ ἀφέξεσθε ἀπ' αὐτ. | οὐκ ἀφέξεσθε ἀπ' αὐτοῦ. |
| 0274 | footnotes[(c)].text | השטרים אל העם לאמר דבר וגו. ולא חכו | דברו השטרים אל העם לאמר וגו |
| 0274 | footnotes[(d)].text | ולא חנכו. 70 et ἐγκαινισμὸς αὐτῶ. | ולא חנכו 70. καὶ οὐκ ἐνεκαίνισεν αὐτήν. |
| 0277 | footnotes[(f)].text | פקדו שרי צבאות בראש העם | ופקדו שרי צבאות בראש העם |
| 0277 | footnotes[(g)].text | Καταστήσουσιν ἀρχηγοὺς τῆς φάλαγγος προηγουμένους τοῦ λαοῦ. | καὶ καταστήσουσι ἄρχοντας τῆς στρατιᾶς προηγουμένους τοῦ λαοῦ. |
| 0279 | footnotes[(a)].text | Josué 9:4 et 7 Ne forte in terra qua nobis forte debetur, habitetis, et non possimus facere vobiscum. | Josué 9:4 et 7 Ne fortè in terra quæ nobis sorte debetur, habitetis, et non possimus fœdus inire vobiscum. |
| 0280 | footnotes[(c)].text | …ri debeat : in quo exercitus non tam author belli, quàm minister judicandus est. | …ri debeat : in quo exercitus non tam autor belli, quam minister judicandus est. |
| 0287 | footnotes[(b)].text | Homère, Odyssée, livre Γ. Νῦν δ' ἐγὼ ῥέξω βοῦν ἥνιν εὐρυμέτωπον Ἀδμήτην ἣν οὔπω ὑπὸ ζυγὸ… | Homère, Odyssée, livre Γ. Σοὶ δ' αὖ ἐγὼ ῥέξω βοῦν ἤνιν εὐρυμέτωπον Ἀδμήτην ἣν οὔπω ὑπὸ ζυγὸ… |
| 0288 | footnotes[(c)].text | …bbins et d'autres plusieurs. L'Hébreu : לא יעבד בו ולא יזרע | …bbins et d'autres plusieurs. L'Hébreu : אשר לא יעבד בו ולא יזרע |
| 0293 | footnotes[(a)].text | עשתה את צפרניה | עשתה את צפרנה |
| 0293 | footnotes[(d)].text | Philon, livre περὶ Φιλαδελφίας. περιλαμβάνει. | Philon, livre περὶ φιλανθρωπίας. περιελὼν ὄνυχας. |
| 0293 | footnotes[(i)].text | 2 Rois 19:24. לא עשה רגליו | 2 Rois 19:24. לא עשה שפמו |
| 0293 | footnotes[(m)].text | …os deponere, nisi cùm Pelago ventus iras citur. | …os deponere, nisi cùm Pelago ventus irascitur. |
| 0297 | footnotes[(d)].text | ראשית אונו | ראשית אנו |
| 0299 | footnotes[(a)].text | Sopater, dans Grotius. Si νέμος τῆς πόλεως ἐκέλευε ἀδικοῦντας γονεῖς ἐν δεσμοῖς εἶναι, τῷ πατρὶ ἀκολουθεῖ. | Sopater, dans Grotius. ὁ νόμος τοῦτο εἰδὼς ὡς εἰλικρινὴς γένοιτ' ἂν δικαστὴς ὁ πατὴρ, τοῦτο προσέταξε. |
| 0299 | footnotes[(c)].text | … parentes occiderit, aut verberaverit, et damnato obvolvatur os folliculo lupino, solea lignea pedibus inducantur, et in carcerem ductus, ibi sit tantis- | … parentes occiderit, aut verberaverit, ei damnato obvolvatur os folliculo lupino, soleæ ligneæ pedibus inducantur, et in carcerem ductus, ibi sit tantisper, dum paretur cu[...] flumen præcipitetur. |
| 0299 | footnotes[(d)].text | …tinien, titre De publicis judiciis, § Alja deinde. Si confessus fuerit, virgis sa… | …tinien, titre De publicis judiciis, § Alia deinde. Si confessus fuerit, virgis sa… |
| 0301 | footnotes[(d)].text | …ns la dispute de Jason et de Papisque, λυδρεῖν θεὸν ὁ κρεμάμενος. C'est une injure faite à … | …ns la dispute de Jason et de Papisque, λοιδορία θεοῦ ὁ κρεμάμενος. C'est une injure faite à … |
| 0301 | footnotes[(e)].text | Homer. Iliad. 24. τὸν γὰρ δὴ γαῖαν ἀεικέα μωρίανεν. | Homer. Iliad. 24. Κωφὴν γὰρ δὴ γαῖαν ἀεικίζει μενεαίνων. |
| 0306 | footnotes[(b)].text | Lucien : μόνος τῶν ἀνδρῶν γυναικείαν ἐσθῆτα ἐνδύς. | Lucien : μόνος τῶν ἄλλων γυναικεῖα οὐκ ἐνεδύσατο ἐν τοῖς διονυσίοις. |
| 0306 | footnotes[(h)].text | לא יהיה כלי גבר על אשה ולא ילבש גבר שמלת אשה | לא יהיה כלי גבר על אישה ולא ילבש גבר שמלת אשה |
| 0308 | footnotes[(a)].text | Phocilid. Μηδὲ τὰς ὄρνιθας καλιῆς ἅμα πάντας ἑλέσθαι. Μητέρα δ' ἐκπρολίποις ἵν' ἔχῃς πάλιν τῆς δ' νεοττὸς. | Phocilid. Μηδὲ τὶς ὄρνιθας καλιῆς ἅμα πάντας ἑλέσθω, Μητέρα δ' ἐκπρολίποις ἵν' ἔχῃς πάλιν τῆς δὲ νεοττοὺς. |
| 0308 | footnotes[(i)].text | מעקה | מעקה לגגך |
| 0308 | footnotes[(l)].text | תיקא לאגריך | תיקא לאגרך |
| 0309 | footnotes[(b)].text | Ὴ κειτομιξῆς τὸ ἀμπελῶνά οὐ διάφορον. | οὐ κατασπερῆς τὸν ἀμπελῶνά σου διάφορον. |
| 0311 | footnotes[(a)].text | ושם לה עלילת דברים והוצא עליה שם רע _Uxor l'Hébreu, livre 3._ | ושם לה עלילות דברים והוצא עליה שם רע _Uxor Hebr. livre 3._ |
| 0312 | footnotes[(f)].text | …ès, De la philosophie sacrée, chapitre 21. | …ès, De la philosophie sacrée, chapitre 25. |
| 0312 | footnotes[(h)].text | Voir Severin. Pineum, de notis virginit. expresse. | Voir Severin. Pinæum, de notis virginit. expresse. |
| 0313 | footnotes[(d)].text | ויסרו אתו 70. ᾗ παιδεύσειν αὐτὸν | ויסרו אתו 70. καὶ παιδεύσουσι αὐτόν. |
| 0316 | footnotes[(b)].text | Θλαδίας ἢ ἀποκεκομμένος. | θλαδίας καὶ ἀποκεκομμένος. |
| 0317 | footnotes[(a)].text | פצוע דכה ומחבל Paulus Ægineta tres modos assignat faciendi eunuchos : Quidam siebant excisione testium ; quidam veretri etiam cum testium amputalione, qui mingebant per fistulam aream ; quidam siebant testium attritione. Ea verò erat, puero in balnea demisso paulatim testiculas atterere, usquedum, velut dissipati, evanescerent ; atque ita contorquere, ut vena qua alimentum illis désert, velut nodo interciperetur, atque it… | פסיק ומחבל Paulus Ægineta tres modos assignat faciendi eunuchos : Quidam fiebant excisione testium ; quidam veretri etiam cum testium amputatione, qui mingebant per fistulam æream ; quidam fiebant testium attritione. Ea verò erat, puero in balnea demisso paulatim testiculos atterere, usquedùm, velut dissipati, evanescerent ; atque ita contorquere, ut vena quæ alimentum illis defert, velut nodo interciperetur, atque it… |
| 0318 | footnotes[(d)].text | …isent, ἐκ πόρνης ou ἐκ πόρνης εἰς ἐκκλησιαστῇ. | …isent, ἐκ πόρνης ou ἐκ πόρνης εἰς ἐκκλησίαν. |
| 0322 | footnotes[(b)].text | Εἰ καταγορεύσεις αὐτοῖς εἰρήνην, ἐυωμφί- | οὐ προσαγορεύσεις εἰρηνικὰ αὐτοῖς, καὶ συμφέ- |
| 0324 | footnotes[(a)].text | אזנך על חילך סס. מזרחא. ἰδὲν ἐπὶ τῆς ζώνης σοῦ. Il semble qu'ils ont lu אזורך une ceinture, au lieu de אזנך. La Vulgate les a suivis. | ויתד תהיה לך על אזנך 70. πάσσαλος ἔσται σοι ἐπὶ τῆς ζώνης σου. Il semble qu'ils ont lu אזור une ceinture, au lieu de אזן. La Vulgate les a suivis. |
| 0325 | footnotes[(d)].text | לא תסגיר עבד אל אדניו אשר ינצל אליך מעם אדניו | לא תסגיר עבד אל אדניו אשר ינצל אליך מעים אדניו |
| 0326 | footnotes[(i)].text | Philon, de spécial legib. præcepto 6 et 7. ἀς λύμην δὲ ἡ ζημία, ἡ μοιχῶν μάσμα. | Philo, de special legib. præcepto 6 et 7. ὡς λύμη οὖν καὶ ζημία, καὶ κοινὸν μίασμα καταλευέσθω. |
| 0327 | footnotes[(c)].text | …έρων ἰσραὴλ, καὶ οὐκ ἔσται τελισκόμενος ἀπὸ υἱῶν ἰσραὴλ. | …έρων ἰσραὴλ, καὶ οὐκ ἔσται τελισκόμενος πρὸς πᾶσαν εὐχὴν, ἀπὸ υἱῶν ἰσραήλ. |
| 0328 | footnotes[(b)].text | Voir Baruch 6:42 ; Hérodote, livre 1, chapitre 199 ; Lucien, De la déesse syrienne ; Eusèb… | Voir Baruch 6:42 ; Hérodote, livres 1 et 2 ; Lucien, De la déesse syrienne ; Eusèb… |
| 0328 | footnotes[(e)].text | …quités judaïques, livre 4, chapitre 8. ἐκ πορνείας μίσθωμα. | …quités judaïques, livre 4, chapitre 8. ἐπὶ ὀχεύσει κυνός. |
| 0332 | footnotes[(a)].text | ערות דבר 70. ἀσχῆμον πρᾶγμα. | ערות דבר 70. ἄσχημον πρᾶγμα. |
| 0335 | footnotes[(a)].text | כי תעבדן לפני יהוה | כי תעבדה לפני יהוה |
| 0335 | footnotes[(f)].text | אשה חדשה | אישה חדשה |
| 0336 | footnotes[(b)].text | ונקי יהיה לביתו 70. ἀθῷος ἔσται iaia sunt. | נקי יהיה לביתו 70. ἀθῷος ἔσται ἐν τῇ οἰκίᾳ αὐτοῦ. |
| 0336 | footnotes[(c)].text | לא יחבל רחים ורכב 70 Vx ὀνικὸν μύλον ἵν᾽ ἐν ἐπιμύλιον. | לא יחבל רחים ורחב 70. οὐκ ἐνεχυράσεις μύλον οὐδὲ ἐπιμύλιον. |
| 0336 | footnotes[(f)].text | Servius, sur l'Énéide, livre 1 Apud majores nostros molarum non erat usus : frumenta torrebant, et ea in pilas missa pinsebant ; et hoc erat genus melendi : unde et pinsores dicti sunt, qui nunc pistor… | Servius, sur l'Énéide, livre 1. Apud majores nostros molarum non erat usus : frumenta torrebant, et ea in pilas missa pinsebant ; et hoc erat genus molendi : undè et pinsores dicti sunt, qui nunc pistor… |
| 0336 | footnotes[(h)].text | …s, dans Pignorius, Des esclaves, page 243 Ut si aqua copia patiatur, susuram balnearum suscipiant pistrina, ut… | …s, dans Pignorius, Des esclaves, page 248 Ut si aqua copia patiatur, fusuram balnearum suscipiant pistrina, ut… |
| 0337 | footnotes[(a)].text | Χρίματα γὰρ ψυχὴ πέλεται δειλοῖσι βροτοῖσιν. Hésiode, oper. et dies, verset 686. | χρήματα γὰρ ψυχὴ πέλεται δειλοῖσι βροτοῖσι. Hésiode, oper. et dies, verset 686. |
| 0339 | footnotes[(c)].text | 70. et ἀυτῷ ἔχει τὴν ἐλπίδα. | 70. ἐν αὐτῷ ἔχει τὴν ἐλπίδα. |
| 0341 | footnotes[(d)].text | … כדי רשעתו במספר. verset 3. ארבעים יכנו לא יסיף. 70. κατὰ τὴν ἀδικίαν αὐτõ. ἀριθμῷ μαστιγώσουσιν ἀυτὸν. (3.) τεσσαράκοντα, et οὐκ ἐπὶ πλεῖον. | … כדי רשעתו במספר. verset 3. ארבעים יכנו 70. κατὰ τὴν ἀσέβειαν αὐτοῦ. ἀριθμῷ μαστιγώσουσι αὐτόν. (3.) τεσσαράκοντα οὐ προσθήσουσι. |
| 0342 | footnotes[(b)].text | ונקלה אחיך לעיניך | ונקלה אחיך לעיניך 70. ἀσχημονήσει. |
| 0347 | footnotes[(a)].text | Josèphe. Antiq. l. 5 c. 11 Il faut lire, κότυλον ὡς τ' ἀτιμωτον, au lieu de τύπτειν, qu'on y lit. | Josèphe. Antiq. l. 5. c. 11. Il faut lire, πτύειν εἰς τὸ πρόσωπον, au lieu de τύπτειν, qu'on y lit. |
| 0351 | footnotes[(a)].text | וענית ואמרת | וענת ואמרת |
| 0353 | footnotes[(d)].text | בערתי הקדש מן הבית. i ἀφάνισα ἐν τῆς οἰκίας μου. | בערתי הקדש מין הבית 70. ἐξεκάθηρα τὰ ἅγια ἐκ τῆς οἰκίας μου. |
| 0354 | footnotes[(f)].text | …n, livre 22 Evenerat iisdem diebus Adonis vita veteri celebrari… quod in adulto flore … | …n, livre 22 Evenerat iisdem diebus Adonia ritu veteri celebrari… quod in adulto flore … |
| 0361 | footnotes[(b)].text | D'αἰτίζων τί maties. | ἀτιμάζων τὸν πατέρα. |
| 0364 | footnotes[(d)].text | Κατατρίψεις. | συντετριμμένους. |
| 0365 | footnotes[(a)].text | Ὄνομα κυρίου ἐπικέκληται ἐπὶ σε. | ὄνομα κυρίου ἐπικέκληταί σοι. |
| 0366 | footnotes[(a)].text | את המהומה ואת המגערת | המארה את המהומה ואת המגערת |
| 0366 | footnotes[(b)].text | Τὴν ἔνδειαν, καὶ τὴν λιμὸν, καὶ τὴν ἐκθυμίαν, ἀραί. | τὴν ἔνδειαν, καὶ τὴν ἐκλιμίαν, καὶ τὴν ἀνάλωσιν. |
| 0366 | footnotes[(d)].text | Προσκολλήσει εἰς σε τὸν θάνατον | προσκολλῆσαι εἰς σε θάνατον. |
| 0367 | footnotes[(d)].text | שדפה Septante ἀνεμοφθορίᾳ. | שדפון Septante ἀνεμοφθορείᾳ. |
| 0367 | footnotes[(g)].text | Pindare, Pythiques, ode 10. Οὐ χάλκεος ὠρανὸς ἀμβατὸς αὐτοῖς. | Pindare, Pythiques, ode 10. Ὁ χάλκεος οὐρανὸς οὔ ποτ' ἀμβατὸς αὐτοῖς. |
| 0368 | footnotes[(a)].text | והיית לזעוה | הית לזעוה |
| 0369 | footnotes[(b)].text | גרב חרס | גרב וחרס |
| 0369 | footnotes[(c)].text | Ἐκστάσει. | παραπληξίᾳ. |
| 0371 | footnotes[(a)].text | היית למשל ולשנינה ושממה | היית לשמה למשל ומשנינה |
| 0371 | footnotes[(b)].text | Ἔσῃ ἐν διήγημαι καὶ παραβολῇ, καὶ ἐν δυσφημίᾳ. Les Septante. | ἔσῃ ἐν αἰνίγματι καὶ παραβολῇ, καὶ διηγήματι. |
| 0372 | footnotes[(b)].text | צלצל | יירש הצלצל |
| 0374 | footnotes[(b)].text | Ézéchiel 17:3, 12 Aquila magnarum alarum… Venit ad Libanum, et tulit medullam cedri. verset 12 Nescitis quid significent ; dic : Ecce venit Rex Babylonis in Jérusalem. | Ézéchiel 17:3, 12 Aquila grandis magnarum alarum… Venit ad Libanum, retulit medullam cedri. verset 12 Nescitis quid ista significent ; dic : Ecce venit Rex Babylonis in Jerusalem. |
| 0374 | footnotes[(e)].text | Ἔθνος ἀναιδὲς προσώπῳ, ὅστις οὐ θαυμάσει πρόσωπον πρεσβυτέρου… | ἔθνος ἀναιδὲς προσώπου, ὅστις οὐ θαυμάσει πρόσωπον πρεσβυτέρου… |
| 0377 | footnotes[(a)].text | הפלא mephlé. | הפלא παραδοξάσει. |
| 0378 | footnotes[(c)].text | Καρδίαν ἑτέραν ἢ ἀμείλικτον. | καρδίαν ἑτέραν καὶ ἀπειθοῦσαν. |
| 0381 | footnotes[(a)].text | …sur le Deutéronome Nullo modo increpans arguit hoc diceret, nisi ad eorum quoque culpam pertinere intelligeret, ne quisquam se ex hoc excusabilem putet : simul enim ostendit, et sine adjutorio Dei eos intelligere et obedire non posse… Et tamen si adjutorium Dei desit, non ideo excusabile esse hominis vitium : quoniam judicia Dei, quamvis occulta, t… | …sur le Deutéronome Nullo modo increpans et arguens hoc diceret, nisi ad eorum quoque culpam pertinere intelligi vellet, ne quisquam se ex hoc excusabilem putet : simul enim ostendit, et sine adjutorio Dei eos intelligere et obedire non posse… Et tamen si adjutorium Dei desit, non ideo excusabile esse hominis vitium ; quoniam judicia Dei, quamvis occulta, t… |
| 0382 | footnotes[(d)].text | מטב עציך עד שאב מימיך | מחטב עציך עד שאב מימיך |
| 0383 | footnotes[(c)].text | באלת | באלתו |
| 0385 | footnotes[(d)].text | Consumpsit, ספה | Consumpsit, יסף |
| 0386 | footnotes[(a)].text | Odyssée, livre θ. Οὐκ ἀρετᾷ κακὰ ἔργα, ταχύς τ᾽ ἀνὰ βραδὺς εἴλουν. | Odyssée, livre Θ. Οὐκ ἀρετᾷ κακὰ ἔργα, κιχάνει τοὶ βραδὺς ὠκύν. |
| 0387 | footnotes[(a)].text | יחרף אף יהוה. | יעשן אף יהוה. |
| 0387 | footnotes[(c)].text | Théocrite. Καὶ ἐπὶ ῥινὶ καθεῖται χολά πικρὰ καὶ ὀξεῖα. | Théocrite. Καί οἱ ἀεὶ δριμεῖα χολὰ ποτὶ ῥινὶ κάθηται. |
| 0389 | footnotes[(d)].text | והנסתרת ליהוה אלהינו והנגלת לנו ולבנינו | הנסתרות ליהוה אלהינו והנגלות לנו |
| 0391 | footnotes[(c)].text | קצה השמים | בקצה השמים |
| 0392 | footnotes[(a)].text | Μεταθαριεῖ κος' καρδίαν su. Cv. | περικαθαριεῖ τὴν καρδίαν σου. |
| 0392 | footnotes[(d)].text | Οὐκ ὑπέρογκος ἐστι, οὐδὲ μακρὰν ἀπὸ σοῦ. | Οὐκ ὑπέρογκος ἔστι, οὐδὲ μακρὰν ἀπὸ σοῦ ἔστι. |
| 0395 | footnotes[(c)].text | Συνετέλεσεν Μωυσῆς λαλῶν. | καὶ συνετέλεσε Μωυσῆς λαλῶν. |
| 0397 | footnotes[(a)].text | תנהלוננון אתהם | תנחילנה אותם |
| 0398 | footnotes[(g)].text | Ἀναγνώσεσθε. L'Hébreu. | Ἀναγνώσεσθε. L'Hébreu תקרא אתה תורה |
| 0401 | footnotes[(b)].text | ונאצוני | נאצוני |
| 0402 | footnotes[(d)].text | מדסיפס in capsa. | בקופסא In capsa. |
| 0403 | footnotes[(c)].text | ממרים הייתם עם יהוה .70 insolentes suistis in Deum. | ממרים הייתם עם יהוה 70. παραπικραίνοντες ἦτε τὰ πρὸς τὸν θεόν. |
| 0405 | footnotes[(a)].text | Ἀποδεχθήτω ὡς ὑετὸς, et ἐνεχθήτω ὡς δρόσος. | προσδοκάσθω ὡς ὑετὸς τὸ ἀπόφθεγμά μου. |
| 0405 | footnotes[(b)].text | Il a lu, יערב au lieu de יערף aussi bien que les Septa… | Il a lu, יערב יבסם au lieu de יערף aussi bien que les Septa… |
| 0405 | footnotes[(g)].text | I'a ἐπικαλέσομαι. l'Hébreu כי שם יהוה אקרא | ὅτι ὄνομα κυρίου ἐκάλεσα. L'Hébreu כי שם יהוה אקרא |
| 0407 | footnotes[(a)].text | לא לו בניו מומם דור עקש ופתלתל | שחת לו לא בנים מומם דור עקש ופתלתל |
| 0407 | footnotes[(b)].text | מומם לא לו בניו | שחת לא לו בנים |
| 0407 | footnotes[(d)].text | קנך עשך ויכננך | קניך הוא עשך ויכננך |
| 0407 | footnotes[(e)].text | La Vulgate et les Septante ont traduit ויכננך par : il vous a formé, imman. Ils ont lu apparemment, יצרך | La Vulgate et les Septante ont traduit יכננך par : il vous a formé, ἔπλασε. Ils ont lu apparemment, יבנך |
| 0412 | footnotes[(e)].text | Pline, livre 14, chapitre 19 Vinum potaturus, memento te bibere sanguinem terræ. | Pline, livre 14, chapitre 15. Vinum potaturus, Rex, memento te bibere sanguinem terræ. |
| 0412 | footnotes[(f)].text | ישרון | וישמן ישרון |
| 0413 | footnotes[(c)].text | אבית כשית תעט | אבית כשית ויטש אלה |
| 0413 | footnotes[(i)].text | וינאץ מכעס בניו ובנותיו | ינאץ מכעס בניו ובנותיו |
| 0415 | footnotes[(b)].text | …uerre des Juifs, livre 6, chapitre 12 ; et διὰ τὸ πλῆθος, χώρα τε ἐνελείπετο τοῖς σταυροῖς, et σταυροὶ τοῖς σώμασιν. | …uerre des Juifs, livre 6, chapitre 12 ; καὶ διὰ τὸ πλῆθος, χώρα τε ἐνελείπετο τοῖς σταυροῖς, καὶ σταυροὶ τοῖς σώμασι. |
| 0415 | footnotes[(d)].text | Βρώσει ὀρνέων, et συνδέσμοις ἀνιάτοις. | βρώσει ὀρνέων, καὶ ὀπισθότονος ἀνίατος. |
| 0416 | footnotes[(c)].text | דמריא Furor meus illos supple, conteret. | אפיהם Furor meus illos; supple, conteret. |
| 0417 | footnotes[(a)].text | …E INNOCENTEM SVSTVLIT QVÆ VIXIT ANN. XX. | …E INNOCENTEM SVSTVLIT QVÆ VIXIT ANN. XX. POS. PROCIVS. |
| 0420 | footnotes[(b)].text | Ἀποδώσω ἐν καιρῷ ὅταν σφαλῇ ὁ ποὺς αὐτῶν. | ἀνταποδώσω ἐν καιρῷ ὅταν σφαλῇ ὁ ποὺς αὐτῶν. |
| 0427 | footnotes[(a)].text | ידוע מסעי בא וזרח משעיר למו הופיע מהר פארן ואתה … | יהוה מסני בא וזרח משעיר למו הופיע מהר פארן ואתה … |
| 0428 | footnotes[(c)].text | וגם הוא כל קדשיו בידך והם תכו לרגליך ישא מדברתיך תורה צוה לנו משה מורשה קהלת יעקב | אף חבב עמים כל קדשיו בידך והם תכו ברגליך ישא מדברותיך תורה צוה לנו משה מורשה קהלת יעקב |
| 0428 | footnotes[(d)].text | Psaume 118:111 Hæreditatem acquisivi testimonia tua in æternum. | Psaume 118:111 Hæreditate acquisivi testimonia tua in æternum. |
| 0429 | footnotes[(b)].text | Ὁ τὸ ἀγαπημένῳ λέγω. | ἐν τῷ ἀγαπημένῳ ἄρχων. |
| 0431 | footnotes[(c)].text | ידיו רב לו ועזר מצריו תהיה | ידיו רב לו ועצר מצריו תהיה |
| 0433 | footnotes[(h)].text | תסמון קטורה באפך Thabion Sodd-im indemon etc. | ישימו קטורה באפך Ἐπιθήσουσι θυμίαμα ἐνώπιόν σου. |
| 0435 | footnotes[(a)].text | לביטח אמר ידיד יהוה ישכון עליו כל היום חפף עליו ובין כתפיו שכן | לבימין אמר ידיד יהוה ישכון לבטח עליו חפף עליו כל היום ובין כתפיו שכן |
| 0435 | footnotes[(b)].text | Pline, livre 2, chapitre 101 Lunæ fœmineum ac nocturnum sidus atque nocturnum, solvere humorem … | Pline, livre 2, chapitre 101. Lunæ fœmineum ac molle sidus atque nocturnum, solvere humorem … |
| 0435 | footnotes[(c)].text | Le même, livre 2, chapitre 100 Solis ardore siccatur liquor, et. | Le même, livre 2, chapitre 100. Solis ardore siccatur liquor, etc. |
| 0437 | footnotes[(l)].text | …bus sacris, partie 1, livre 2, chapitre 29. | …bus sacris, partie 1, livre 2, chapitre 9. |
| 0440 | footnotes[(e)].text | חול Genèse. | חול ὕαλος. |
| 0441 | footnotes[(d)].text | Ἢ εἶδεν ἀπαρχὴν αὐτοῦ, ὅτι ἐκεῖ ἐμερίσθη … | καὶ εἶδεν ἀπαρχὴν αὐτοῦ, ὅτι ἐκεῖ ἐμερίσθη … |
| 0443 | footnotes[(f)].text | Χαλκοκνήμιδες Ἀχαιοί. Iliade, chant 18. | χαλκοκνήμιδες ἀχαιοί. Iliade, chant H. |
| 0444 | footnotes[(c)].text | … Guerre des Juifs, livre 7, chapitre 3. καὶ γὰρ δὴματα καλαςήρεια πυκνοῖς ἢ ἐξία ἱροῖς ἅρμα τῶν ὅλων τεχνικῶς ἱκαρῶς. | … Guerre des Juifs, livre 7, chapitre 3. τὰ γὰρ ὑποδήματα πεπαρμένα πυκνοῖς καὶ ὀξέσι ἥλοις ἔχων, ὥσπερ τῶν ἄλλων στρατιωτῶν ἕκαστος. |
| 0444 | footnotes[(d)].text | Voyez Casaubon, Cor. Théophraste. καὶ αἱ ἀσφαλῶς. | Voyez Casaubon, Caractères de Théophraste. περὶ ἀγροικίας. |
| 0444 | footnotes[(m)].text | מנעלך ברזל ונחשת | ברזל ונחשת מנעליך וכימיך דבאך |
| 0445 | footnotes[(d)].text | בגאותו שחקים | בגאותו שקחים |
| 0446 | footnotes[(b)].text | אלהי קדם ומחתת זרעת עולם | מענה אלהי קדם ומתחת זרעת עולם |
| 0446 | footnotes[(c)].text | Σκεπάσει σε θεοῦ ἀρχὴ, καὶ ὑπὸ ἰσχὺν βραχ… | σκεπάσει σε θεοῦ ἀρχὴ, καὶ ὑπὸ ἰσχὺν βραχ… |
| 0451 | footnotes[(b)].text | …itre 8. Cujus sepultura locus, quia in cælum ascenderat, non potuit inveniri. | …itre 8. Cujus sepultura locus, quia in cœlum ascenderat, non potuit inveniri. |
| 0452 | footnotes[(d)].text | …édrène, Compendium historiæ, livre 1. ἐκείνῳ δὲ, καὶ μέχρι τῆς νῦν φαίνεται νεφέλη ἐπάνω τοῦ τάφου, ἱκάτην ἀμαυροῦσα, ἢ ἀνταυγάζουσα πρὸς τὰς ὄψεις τῶν ἱερέων, ἵνα μὴ γινώσκηται ἀπὸ πάντων ἡ αἰτία. | …édrène, Compendium historiæ, livre 1. ἐκ τότε οὖν καὶ μέχρι τοῦ νῦν φωτοειδὴς νεφέλη ἐπισκιάζει τὸν τόπον, ἐκείνων ἀμαυροῦσα, καὶ ἀποτειχίζουσα τὰς ὄψεις τῶν ὁρώντων, ἵνα μὴ γινώσκοιεν αὐτοῦ τὸν τάφον εἰς τὸν αἰῶνα. |
| 0452 | footnotes[(e)].text | לא כהתה עינו 70. _vix_ διαψεύδεται ἡ ὀξυωπία αὐτοῦ. | לא כהתה עינו 70. οὐκ ἐμαυρώθησαν οἱ ὀφθαλμοὶ αὐτοῦ. |
| 0453 | footnotes[(a)].text | Ν'δὲ ἐφδάρησαν ταὶ χελύναι αὐτ. | Οὐδὲ ἐφθάρησαν τὰ χελύνια αὐτοῦ. |

## 5a0c1bd21 Deuteronomy step 3: the disputed footnotes, settled on the Vienna print

137 fields.

| page | field | before | after |
|---|---|---|---|
| 0074 | footnotes[(b)].text | Ἐν τῷ περάν τοῦ Ιορδάνου. | ἐν τῇ ἐρήμῳ πρὸς δυσμαῖς. |
| 0075 | footnotes[(a)].text | סוף | די זהב |
| 0078 | footnotes[(e)].text | …u soterim) Levitas coram vobis. De même 1 Esdras 8:11. | …u soterim) Levitas coram vobis. De même 2 Esdras 8:11. |
| 0083 | footnotes[(a)].text | ותהינו לעלות ההרה Il semble qu'ils ont lu ותחנו en le dérivant de חנה il a campé : comme si l'on disait : Vous campâtes, vous vous amassâtes pour monter tous ensemble. C'est peut-être aussi la manière dont la Vulgate a lu cet endroit. | ותהינו לעלות ההרה |
| 0083 | footnotes[(b)].text | Συναχθέντες ἀνέβητε εἰς τὸ ὄρος. | καὶ συναθροισθέντες ἀνεβαίνετε εἰς τὸ ὄρος. Il semble qu'ils ont lu תחינו en le dérivant de חנה Il a campé : comme si l'on disait : Vous campâtes, vous vous amassâtes pour monter tous ensemble. C'est peut-être aussi la manière dont la Vulgate a lu cet endroit. |
| 0098 | footnotes[(f)].text | כי רק עוג מלך הבשן נשאר מיתר הרפאים | כי רק עוג נשאר מיתר הרפאים |
| 0098 | footnotes[(g)].text | Josué 13:12 Fuit de reliquiis Rephaim. | Josué 13:12. Fuit de reliquiis Rephaïm. L'Hébreu : Ipse residuus fuit de reliquiis Rephaïm. |
| 0098 | footnotes[(h)].text | L'Hébreu : Ipse residuus fuit de reliquiis Rephaim. Voyez Josué 17:15 ; 2 Rois 21:16, 18, 20… | Voyez Josué 17:15 ; 2 Rois 21:16, 18, 20… |
| 0102 | footnotes[(a)].text | תחת אשדות הפסגה מזרח | תחת אשדות הפסגה מזרחה |
| 0107 | footnotes[(a)].text | …bes 1:7, 28:7, Ecclésiastique 1:34, etc. \| plus χρυσίου τοῖς παρθένοις νυμφίοις, ἵνα ἀνδράσιν θεοφιλῶν ἀνθρώπων ἔργον) ἀντὶ τοῦ καταχρῆσθαι Θεὸν | …bes 1:7, 28:7, Ecclésiastique 1:34, etc. |
| 0107 | footnotes[(c)].text | Philon, Quod omnis probus liber. ἀλλ' | Philon, Quod omnis probus liber. ἀλείπταις χρώμενοι τοῖς πατρίοις νόμοις, οὐκ ἀμήχανον ἀνθρωπίνην ἐπινοῆσαι ψυχὴν ἄνευ κατακωχῆς ἐνθέου. |
| 0109 | footnotes[(a)].text | Eschyl. Thebaid. κτύπον δέδορκα. Idem, Prometh. δι' ὄψεως κλύω, ἵν' οὐ φωνῆς ἔνι κλύειν. Apud Gatach. | Eschyl. Thebaïd. κτύπον δέδορκα. Idem, Prometh. οὔτε μορφὴν, οὔτε που φωνὴν βροτῶν ὄψει. Apud Gatach. |
| 0109 | footnotes[(b)].text | Antiquit. l. 3 c. 4. δύο πλάκας… ίχγ'. | Antiquités livre 3 chapitre 4. δύο πλάκας… ἐχού- |
| 0113 | footnotes[(h)].text | 2 Rois 22:9 et Jérémie 23:29 et alibi passim. | 2 Rois 22:9 et Jérémie 23:27 et alibi passim. |
| 0114 | footnotes[(a)].text | העדתי בכם היום Voyez ce qu'on a remarqué sur une pareille expression, Genèse 34:30. | העידתי בכם |
| 0114 | footnotes[(d)].text | ונשארתם מתי מספר | נשארתם מתי מספר Voyez ce qu'on a remarqué sur une pareille expression, Genèse 34:30. |
| 0115 | footnotes[(a)].text | Τὸ ἀμίμητον οὐ μιμεῖται, τὸ ἀφανὲς οὐχ ὁρᾶται, νῦν μὲν ἀνθρώπῳ, νῦν δὲ ἀνθρώπου ἄλλου. | Ἀπὸ εἰκόνος οὐ γνωρίζεται, ὀφθαλμοῖς οὐκ ὁρᾶται, οὐδενὶ ἔοικε. διόπερ αὐτὸν οὐδεὶς ἐκμαθεῖν ἐξ εἰκόνος δύναται. |
| 0122 | footnotes[(a)].text | Var. Estius ; Fagius ; Cornelius a Lapide ; Drusius ; et plerique ; Saint Augustin, question 9. | Vatable ; Estius ; Fagius ; Cornelius a Lapide ; Drusius ; et plerique. |
| 0122 | footnotes[(c)].text | …éodoret, question 1 sur le Deutéronome. C'est à peu près ainsi que, etc. | …éodoret, question 1 sur le Deutéronome. Ainsi à peu près aussi Saint Augustin, question 9. |
| 0129 | footnotes[(d)].text | בכל נכסיך | בכל נסכך |
| 0130 | footnotes[(b)].text | דברת בם 70. λαλήσεις ἐν αὐτοῖς. | דברת בם 70. λαλήσεις ἐπ᾽ αὐτοῖς. |
| 0144 | footnotes[(e)].text | Lib. 2 legis allegor. Διάτρεφε γὰρ ἡμᾶς τὸ ῥευματώτερον αὐτοῦ λόγον, ὃ γὰρ μάννα ἑρμηνεύεται, τί ἐστι, τὸ γενικώτατον πάντων ἐστι, ὃ λόγος δὲ τὸ θεῖον ὑπερέχει τὸ γένους, et ἀνωτάτω δὲ βέβηκεν ἐξ ἑαυτοῦ γένεσις. Voyez et Bar-rad. in hunc locum. | Lib. 2 legis allegor. διατρέφει γὰρ ἡμᾶς τῷ γενικωτάτῳ αὐτοῦ λόγῳ. τὸ γὰρ μάννα ἑρμηνεύεται, τί τοῦτο ἔστι, τὸ γενικώτατον τῶν ὄντων, καὶ ὁ λόγος δὲ τοῦ Θεοῦ ὑπεράνω ἐστὶ τοῦ κόσμου, καὶ πρεσβύτατος καὶ γενικώτατος τῶν ὅσα γέγονε. Voyez et Barrad. in hunc locum. |
| 0145 | footnotes[(b)].text | Saint Jérôme, Lettre 28, nouvelle édition, page 325 Frustra tonsores et artificia didicerun… | Saint Jérôme, Lettre 38, nouvelle édition, page 325. Frustra tonsores et artificia didicerun… |
| 0153 | footnotes[(b)].text | Josèphe, Contre Apion, livre 2. ὅτι ὁ τοῖς βεβήλοις θεοῖς βλασφημῶν, εἰ δὲ καὶ ἀκούσαι τίς παρ᾽ ἑτέρου, περὶ θεῶν τί κακῶς εἰρημένον φανερὸς γενόμενος μετὰ καθαρίου συνειδότος. | Josèphe, Contre Apion, livre 2. ὥστε καὶ τοὺς ῥῆμα μόνον παρὰ τοὺς ἐκείνων νόμους φθεγξαμένους περὶ θεῶν, ἀπαραιτήτως κολάζειν. |
| 0167 | footnotes[(c)].text | Lévitique 26:41 Donec erubescat incircumcisa mens eorum… | Lévitique 26:4 Donec erubescat incircumcisa mens eorum… |
| 0173 | footnotes[(a)].text | …, de confus. linguarum, pag. 325… ὥσπερ νῦν ἐν Αἰγύπτῳ τὰ ὄργανα, ἔχει: ταῦτα γὰρ ἄνδρες μόνοι ἀεικῶς πετάλων βαλμοῖς τινες, δι' ὧν γυμνως ο'ταν ὀβελίσκῳ πρῶται ταῖς ἀρδείας ἐπιβαίνοντες αὐτῷ, τε-εὐκολωτάτην θεάται παρεχόμενοι. ὑπὲρ δὲ τὸ μὴ κατὰ πλίνθου συνεχῶς κινείσθαι ἐκχεεῖ τίνος τοῖς χερσὶ πειδεκάτι-ται, ἢ ἐναλημμένης τὸ ὅλον σῶμα ὑπερέχουσιν αὐτῷ. | …, de confus. linguarum, pag. 325… ὥσπερ ἡ ἕλιξ τὸ ὑδρηλὸν ὄργανον, ἔχει: κατὰ γὰρ μέσον αὐτῆς γεγόνασι βαθμοί τινες, ὧν ὁ γεωπόνος ὅταν ἐθελήσῃ ποτίσαι τὰς ἀρούρας ἐπιβαίνει μὲν, περιολισθαίνει δὲ ἀναγκαίως. ὑπὲρ δὲ τοῦ μὴ πίπτειν συνεχῶς πλησίον ἐχυροῦ τινος ταῖς χερσὶ περιδράττεται, οὗ ἐνειλημμένος τὸ ὅλον σῶμα ἀπηώρηκεν αὐτοῦ. |
| 0173 | footnotes[(d)].text | Solin, livre 2, chapitre 22 Hortorum cultura apud Alexandriam, et per universam Ægyptum, præterquam secundum Nili ripas, admodum difficilis est ; quoniam perpetuo instrumentis a bobus versatis haurienda est aqua ad rigandum solum. Voyez et chapitre 36. | Solin, livre 2, chapitre 22. Hortorum cultura apud Alexandriam, et per universam Ægyptum, præterquam secundum Nili ripas, admodum difficilis est ; quoniam perpetuo instrumentis a bobus versatis haurienda est aqua ad rigandum solum. Voyez et chapitre 36 et Vitruve apud Grotius hîc. |
| 0174 | footnotes[(d)].text | Vindemiavit, לקש Tardavit. Job 24:6 Ita le Chaldéen. | Vindemiavit, לקש Tardavit. Job 11:14 Ita le Chaldéen. |
| 0178 | footnotes[(b)].text | מן המדבר והלבנון | מין המדבר והלבנון |
| 0180 | footnotes[(a)].text | … בארץ הכנעני הישב בערבה מול הגלגל אצל אלוני מרה Δυσμῶν ἐχόμενος τοῦ γαλγαλ, πλησίον τῆς δρυὸς τῆς ὑψηλῆς. | … בארץ הכנעני הישב בערבה מול הגלגל אצל אלני מרה |
| 0180 | footnotes[(b)].text | καὶ ἰδοὺ ταῦτα πέραν τοῦ ἰορδάνου, ὀπίσω ὁδὸν δυσμῶν ἡλίου, ἐν γῇ χαναὰν, ὁ κατοικῶν ἐπὶ δυσμῶν ἐχόμενος το… | οὐκ ἰδοὺ ταῦτα πέραν τοῦ Ἰορδάνου, ὀπίσω ὁδὸν δυσμῶν ἡλίου, ἐν γῇ Χαναὰν, ὁ κατοικῶν ἐπὶ δυσμῶν ἐχόμενος το… |
| 0187 | footnotes[(a)].text | רַק בְּכָל־אַוַּת נַפְשְׁךָ | רק בכל תאות נפשך |
| 0196 | footnotes[(a)].text | Philo. _de victimas offerentibus._ ἀνοσιώτατο καὶ ταῖς κατ᾽ ἀνδρὸς ἀπονεμητέοις τιμωρίαις, κολαστέος εὐχρὲς καὶ κατ᾽ αὐτὸ φονᾷν. | Philo, _de victimas offerentibus._ ἀνυπερθέτῳ τάχει ταῖς κατ᾽ ἀνδρὸς ἀνοσίου ἐπιδραμοῦνται τιμωρίαις, κρίνοντες εὐαγὲς τὸ κατ᾽ αὐτοῦ φονᾷν. |
| 0196 | footnotes[(b)].text | בעבר הרעע רעע | בערת הרע |
| 0196 | footnotes[(c)].text | Ἐξαρεῖς τὸ πονηρὸν. | ἀφανιεῖτε τὸν πονηρόν. |
| 0202 | footnotes[(b)].text | 1 Thessaloniciens 4:13 Ut non contristemini, sicut et cæteri q… | 1 Thessaloniciens 4:12 Ut non contristemini, sicut et cæteri q… |
| 0203 | footnotes[(d)].text | …opsuest. apud Grot. in Lévitique 19:27. δῑ σκευαρινοὶ τὼν κόμω κατὰ τὸ ἔμπροσθεν | …opsuest. apud Grot. in Lévitique 19:27. οἱ σαρακηνοὶ τὴν κόμην κατὰ τὸ ὄπισθεν μέρος, μόνον δὲ κείρονται τὸ μέρος τὸ ἐπὶ τὸ μέτωπον. |
| 0203 | footnotes[(e)].text | Κόμης, ἀκροκόμαι, οἱ δὲ κόμην ὄπισθεν κομόωντες. Iliade, livre B. Τὰ δ᾽ αὖ Ἄβαντες ἐποίουν κόμην κειράμενοι. | Iliade, livre B. Τῷ δ᾽ ἅμ᾽ Ἄβαντες ἕποντο θοοὶ ὄπιθεν κομόωντες. |
| 0206 | footnotes[(e)].text | … page 35, édition de Paris, année 1645. 8 un Φάγῃς, Quod, Cuique, visum erit, vobis omnino. | … page 35, édition de Paris, année 1645. οὐ μὴ φάγης, φησὶ, Σμύρναιαν, οὐδὲ πολύποδα, οὐδὲ σηπίαν. |
| 0215 | footnotes[(a)].text | העבטת תעביטנו ונתון תתז לו וגו | העבטת גוים רבים ואתה לא תעבט |
| 0216 | footnotes[(a)].text | Scaliger, in Elench. trihær. l. 18 Veri Judæi non mendicabant, neque mendicant hodie, propter φιλανλίαν eorum, etc. Vatab. Voyez Buxtorf. Synag. Jud. c. 7 et 38. | Scaliger, in Elench. trihær. l. 28. Veri Judæi non mendicabant, neque mendicant hodie, propter φιλάλληλον eorum, etc. Vatab. Voyez Buxtorf. Synag. Jud. c. 7 et 32. |
| 0216 | footnotes[(b)].text | …l, Satire 6, vers 541 ; Martial, livre 1, épigramme 57. Nec turba cessat Entheat… | …l, Satire 6, vers 541 ; Martial, livre 12, épigramme 57. Nec turba cessat Entheat… |
| 0216 | footnotes[(c)].text | ורעה עינך באחיך 70. ἐκπονηρεύηται ὁ ὀφθαλμός σου τῷ ἀδελφῷ σου. | ורעה עינך באחיך 70. καὶ πονηρεύσηται ὁ ὀφθαλμός σου τῷ ἀδελφῷ σου. |
| 0217 | footnotes[(a)].text | Rendus isoταυλοι. Hésiode. | γειτόνιος ὀφθαλμὸς. Hésiode. |
| 0218 | footnotes[(a)].text | תפתח את ידך לאחיך לעניך ולאבינך | פתח תפתה את ידך לאחיך לעניך לאביונך |
| 0220 | footnotes[(a)].text | Ou ενλαχχῃ ἔτα ἱματίῳ αυ. ἑαυτῷ, ὡς διπλωςι σοι, ἑπτα ἑτη. Ils ont lu, משנה, mischana, d'une année, au lieu de משנה, mischeneb, le double, que nous lisons aujourd'hui… | Οὐ σκληρὸν ἔστω ’ναντίον σου, ἐξαποστελλομένων αὐτῶν ἐλευθέρων ἀπὸ σοῦ, ὅτι ἐπέτιον μισθὸν μισθωτοῦ ἐδούλευσέ σοι ἓξ ἔτη. Ils ont lu, משנה, mischana, d'une année, au lieu de mischeneh, le double, que nous lisons aujourd'hui… |
| 0223 | footnotes[(a)].text | שמר את חדש האביב 1 Profecti de Ramesse… altera die Phase. | שמור את חדש האביב |
| 0223 | footnotes[(c)].text | Exode 12:22 Nullus vestrum egrediatur ostium domus suæ usque mane. Et Nombres 33. | Exode 12:22 Nullus vestrûm egrediatur ostium domûs suæ usque mane. Et Nombres 33:3. Profecti de Ramesse… alterâ die Phase. |
| 0224 | footnotes[(a)].text | …Augustin, question 24 sur le Deutéronome ; et Paralipomènes, les Septante, 1 Immolaverunt Phase… Sacerdotes quoque obtulerunt holocausta in domo Domini. | …Augustin, question 24 sur le Deutéronome. |
| 0224 | footnotes[(b)].text | 2 Paralipomènes 30:15. | 2 Paralipomènes 30:15. Immolaverunt Phase… Sacerdotes quoque obtulerunt holocausta in domo Domini. |
| 0225 | footnotes[(g)].text | …; Bochart, De animalibus sacris, partie 2, livre 2, chapitre 50. | …; Bochart, De animalibus sacris, partie 1, livre 2, chapitre 50. |
| 0226 | footnotes[(c)].text | כצאתך ממצרים מועד אשר תצא משם. i. e. in tempore egressus tui. | בעבר בבוא השמש מועד צאתך ממצרים 70. ἐν τῷ καιρῷ ᾧ ἐξῆλθες. |
| 0230 | footnotes[(a)].text | נדבת est un mot chaldéen qui signifie la même chose que נדבה en Hébreu. Voyez Exode 2:4 Proverbes 21:8 c'est-à-dire, la substance, ce qui suffit pour une oblation vo… | מסה est un mot chaldéen qui signifie la même chose que די en Hébreu. Voyez Exode 2:4 Proverbes 30:8 c'est-à-dire, la suffisance, ce qui suffit pour une oblation vo… |
| 0230 | footnotes[(c)].text | ושמחת. Rabbi Salomon ; et Kimhi. | שמחת |
| 0231 | footnotes[(a)].text | ושמחת אך תהיה | והיית אך שמח |
| 0238 | footnotes[(b)].text | Ita ad verbum, pina non est de textu. | ἐὰν ἀδυνατήσῃ ῥῆμα ἀπὸ σοῦ ἐν κρίσει. |
| 0241 | footnotes[(b)].text | Joseph. Antiquités 2, contre Apion. ἡ γὰρ ἐπιζήτησις καὶ ἡ δικάσις, καὶ ἡ ἀμφισβητημάτων ἐπίσκεψις ἐπὶ τοῖς ἱερεῦσιν ἔκειτο. | Joseph. livre 2, contre Apion. καὶ γὰρ ἐπόπται πάντων καὶ δικασταὶ τῶν ἀμφισβητημάτων οἱ ἱερεῖς ἐτάχθησαν. |
| 0249 | footnotes[(c)].text | Henri Motus, De sacris unctionibus, livre 1, chap… | Henri Morus, De sacris unctionibus, livre 1, chap… |
| 0249 | footnotes[(d)].text | …et imposuerunt ei diadema et testimonium. et dederuntque ei in manu ejus tenendam legem. | …et imposuerunt ei diadema et testimonium, dederuntque in manu ejus tenendam legem. |
| 0251 | footnotes[(a)].text | Καρπώματα κυρίου ἡ κληρονομία, Φαγοῦνται αὐτά. tib. Asb. 1 scène 3 et Asb. 4 scène 1 Voyez Bochart, De animalibus sacris, partie 1, livre 2, chapitre 45. | καρπώματα κυρίου ὁ κλῆρος αὐτῶν, φάγονται αὐτά. |
| 0251 | footnotes[(d)].text | …Nomenclator ; Aristophane, Les Cavaliers. | …Nomenclator ; Aristophane, Les Cavaliers, acte 1 scène 3 et acte 4 scène 1. Voyez Bochart, De animalibus sacris, partie 1, livre 2, chapitre 45. |
| 0252 | footnotes[(b)].text | Philo de præmiis sacerdotum. Σὺν δ' ἐπὶ τῷ βοῶν θυηπόλῳ ἱερὰ κρεοφαγίας, τρία ἀφαιρέματα τῷ ἱερεῖ δίδοται, βραχίων, καὶ σιαγὼν, καὶ τὸ καλούμενον ἔνυστρον. | Philo de præmiis sacerdotum. ἀπὸ δὲ τῶν ἔξω τοῦ βωμοῦ θυομένων ἕνεκα κρεωφαγίας, τρία προστέτακται τῷ ἱερεῖ δίδοσθαι, βραχίονα, καὶ σιαγόνα, καὶ τὸ καλούμενον ἤνυστρον. |
| 0252 | footnotes[(d)].text | והיה משפט הכהנים מאת העם מאת זבחי הזבח אם שור אם שה ונתן לכהן הזרוع והלחיים והקבה | וזה יהיה משפט הכהנים מאת העם מאת זבחי הזבח אם שור אם שה ונתן לכהן הזדע והלחיים והקבה |
| 0270 | footnotes[(e)].text | כי יקום עד חמס באיש לענות בו סרה | כי יקום עד המס באיש לענות בו סרה |
| 0274 | footnotes[(a)].text | ואל … ירך לבבכם ואל תפחדו. אל תרכו ואל תיראו ואל תחפזו ἀκαρδία ἡ καρδία ὑμῶν μηδὲ δειλιάσητε. | אל ירך לבבכם … ואל תחפזו 70. μὴ ἐκλυέσθω ἡ καρδία ὑμῶν μηδὲ θραύεσθε. |
| 0276 | footnotes[(a)].text | À vî ωὐφράνθη ἐξ ἀυτῆ. Hebraicè, וחללו Et non profanavit eam. L'Auteur de la vulgate a ajouté par forme d'explication … | καὶ οὐκ εὐφράνθη ἐξ αὐτοῦ. Hebraïcè, ולא חללו Et non profanavit eam. L'Auteur de la Vulgate a ajouté par forme d'explication … |
| 0278 | footnotes[(c)].text | …us regionis illius…, verset 16 Nec uxores de filiabus eorum accipies. Isa et Deutéronome 7:2-3. | …us regionis illius…, verset 16 Nec uxorem de filiabus eorum accipies. De même Nombres 7:2-3. |
| 0280 | footnotes[(a)].text | …6. Inferre bella finitimis, et inde in cetera procedere, ac populos sibi non mole… | …6. Inferre bella finitimis, et inde in cætera procedere, ac populos sibi non mole… |
| 0282 | footnotes[(d)].text | לא תחיה כל נשמה. io Zargieu πα̃ν ἐμπνέον. | לא תחיה כל נשמת 70. οὐ ζωγρήσετε πᾶν ἐμπνέον. |
| 0284 | footnotes[(e)].text | Ἥμερον φυτὸν, ἢ ἄκαρπον μὴτε βλάπτειν, nisi Oleigen. Apud Iamblic. | ἥμερον φυτὸν, καὶ ἔνκαρπον μήτε βλάπτειν, nisi Oleigen. Apud Iamblic. |
| 0287 | footnotes[(a)].text | Δεδουλευμένη, ὡς ἤδη καθιερωμένη τίς τῶι Σιδάρωι. Voyez Grotius sur ce passage. Σὺ δ' ἤδη ῥέζε θεοῖς ἱερ' ἀγλαὰ δῶρα, Ἀδμήτη. | Δεδαμασμένα, ὡς ἤδη καθωσιωμένα τοῖς πόνοις. Voyez Grotius sur ce passage. Σοὶ δ' αὖ ἐγὼ ῥέξω βοῦν ἤνιν εὐρυμέτωπον Ἀδμήτον ἣν οὔπω ὑπὸ ζυγὸν ἤγαγεν ἀνήρ. |
| 0290 | footnotes[(e)].text | Natal. Mythol. l. I. c. 10 et 14. Χερσὶν ἀνιπτοῖσιν Διὸς ἐξάψασθαι βώμῳ Τ᾽ εὔχεα μὴ πρέπον ἐστὶς κατηφιλές αἵματι χερσίν. | Natal. Mythol. livre I. chapitre 10 et 14. Χερσὶν ἀνίπτοισι ῥέξων Διὸς ἥψατο βωμοῦ Τ' οὔνεκα μιν πυρόεντι πατὴρ κατέφλεξε κεραυνῷ. |
| 0292 | footnotes[(c)].text | …tres, dans Grotius. Primum congressum in licentia militari, ac juri victoriæ, si forte castus abstineat se ab ea Hebræus : secundum congressum non permittit, nisi solemniter conjux facta sit. | …tres, dans Grotius. Primum congressum indulget licentiæ militari, ac juri victoriæ, si forte ea satiatus abstineat se ab ea Hebræus : secundum congressum non permittit, nisi solemniter conjux facta sit. Voyez aussi Selden, livre 5, chapitre 13, de jure naturali et gentium. |
| 0293 | footnotes[(b)].text | Théophraste. vel Suaxagdas. Δυσαχεῖς ωιουντο τίς δυσ… τίς ὄνυχας μεγάλους πεικα-ται. | Théophraste. περὶ δυσχερείας. Δυσχερὴς τοιοῦτός τις οἷος.... τοὺς ὄνυχας μεγάλους περιπατεῖν. Horace. ——— Vacuâ tonsoris in umbra, Purgantem leniter ungues. |
| 0293 | footnotes[(c)].text | Horace. —— Vacuâ tonsoris in umbra, Purgantem leniter ungues. | περιονυχιεῖς αὐτὴν |
| 0304 | footnotes[(a)].text | ואם לא קרוב אחיך לא תוכל להתעלם | ואם לא קרב אחיך |
| 0305 | footnotes[(c)].text | תתעלם מהם והם | נהתעלמת מהם וגו |
| 0306 | footnotes[(d)].text | …cui viri in veste muliebri, et mulieres in veste virili sacrificant. | …cui viri in veste muliebri, et mulieres veste virili sacrificant. |
| 0311 | footnotes[(c)].text | בתולים 70. παρθένια. | בתולים 70. παρθενία. |
| 0314 | footnotes[(a)].text | הוציאו את הנער אל פתח בית אביה וסקלוה | והציאו את הנער אל פתת בית אביו והקלוה |
| 0326 | footnotes[(b)].text | Musonius. τὸ γὰρ μὴ νόμιμον μεῖξις τῆς τοι συνελθεῖν τύχον ; αἴσχρας δ'ἐστὶ ἔπειδος ἀναισχύντως ἀυτῆς. | Musonius. τὸ γὰρ μὴ νόμιμον μήτε εὐπρεπὲς τῶν συνουσιῶν τούτων ; αἶσχος δὲ καὶ ὄνειδος μέγα τοῖς θηρωμένοις αὐτάς. |
| 0329 | footnotes[(d)].text | Demosth. contra Androtion. οὐδ' οὓς ὁ νόμος εἴργει μὴ εἰσιέναι εἰς τὰ ἱερά. | Demosth. contra Androtion. οὐ τὸ σῶμα ἡταιρηκότος οὐκ ἐῶσι οἱ νόμοι εἰς τὰ ἱερὰ εἰσιέναι. |
| 0332 | footnotes[(d)].text | Matthieu 19:3 ; comparez Matthieu 5:32. | Matthieu 19:3 ; comparez Matthieu 5:31-32. |
| 0345 | footnotes[(a)].text | והיה הבכור אשר תלד יקום על שם אחיו \| ואחיו | והיה הבכור אשר תלד יקום על שם אחיו |
| 0351 | footnotes[(d)].text | ארמי אבד אבי וירד מצרימה (aliàs descendens in Ægyptum.) | ארמי אבד אבי וירד מצרימה |
| 0351 | footnotes[(e)].text | Συρίαν ἀπέλιπεν ὁ πατήρ με, (aliàs ἀπέβαλεν,) ἢ κατέβη εἰς αἴγυπτον. | Συρίαν ἀπέλιπεν ὁ πατήρ μου, (aliàs ἀπέβαλεν,) καὶ κατέβη εἰς αἴγυπτον. |
| 0355 | footnotes[(b)].text | בערתי הקדש מן הבית. i ἀφάνισα ἐν τῆς οἰκίας μου. | ולא בערתי ממנו בטמא 70. οὐκ ἐκάρπωσα ἀπ' αὐτῶν εἰς ἀκάθαρτον. |
| 0361 | footnotes[(a)].text | מקלה אביו non méprise. | מקלה אביו |
| 0361 | footnotes[(d)].text | Ἀγνοοῦντι ὁδὸν μὴ δεικνύς. O'οὐκ ἔστι, ἴσως μὴ Φοίβῳ ἐχθρὸς εἶναι. | ——— ἀγνοεῖς ἐν ταῖς ἀραῖς. Ὅτι 'στὶν, εἴ τις μὴ φράσαι ὀρθὴν ὁδόν. |
| 0363 | footnotes[(b)].text | 70. אמברצאי. אמגר | 70. ἀποθῆκαι. טנאך |
| 0364 | footnotes[(b)].text | משארתך les Septante, etc. κλάρια, μνημεῖα. | משארתך 70. ἐγκαταλείμματα. |
| 0367 | footnotes[(c)].text | חרب. Septante et φόνῳ. | חרב Septante ἐν φόνῳ. |
| 0367 | footnotes[(e)].text | ירקון Septante ὤχρᾳ. | ירקון Septante ὠχρίᾳ. |
| 0367 | footnotes[(f)].text | Homère, Iliade, P. Σίδηρός τε κλαγγὴ οὐρανὸν ἵκανεν ἀστερόεντα. | Homère, Iliade, P. Σίδηρος δ’ ὀρυμαγδὸς χάλκεον οὐρανὸν ἷκε. |
| 0370 | footnotes[(a)].text | דאין לאל ידך 4 Rois 24:15. | ואין לאל ידך |
| 0372 | footnotes[(a)].text | ישל זיתיך 70 dejicientur ; excutientur. Contre les Juifs, livre 1, chapitre 21 ; et Théodoret, question 34 sur le Deutéronome. | ישל זיתך 70. ἐκρυήσεται ἡ ἐλαία σου. |
| 0372 | footnotes[(c)].text | …pître aux Romains, livre 2 ; et Cyprien. | …pître aux Romains, livre 2 ; et Cyprien. Contre les Juifs, livre 1, chapitre 21 ; et Théodoret, question 34 sur le Deutéronome. |
| 0373 | footnotes[(b)].text | תחת אשר לא עבדת את יהוה …בטוב מרוב כל | תחת אשר לא עבדת את יהוה…בטוב לבב מרב כל |
| 0382 | footnotes[(c)].text | שמריכם. respicitur ad vocem שטר | שטרים 70. γραμματοεισαγωγεῖς. |
| 0384 | footnotes[(e)].text | Psaume 68:22. ויתנו בברותי ראש | Psaume 68:22. יתנו בברתי ראש |
| 0385 | footnotes[(e)].text | …on des œuvres de saint Jérôme, page 234. | …on des œuvres de saint Jérôme, page 234. Ainsi lisent Nicolas de Lyre ; Tostat ; Eugubinus ; Sa ; Cajetan ; et d'autres. |
| 0385 | footnotes[(f)].text | Ainsi lisent Nicolas de Lyre ; Tostat ; Eugubinus ; Sa ; Cajetan ; et d'autres. ἵνα μὴ συναπολέσῃ ὁ ἁμαρτωλὸς τὸν ἀναμάρτητον. ἐπὶ τῇ ἀποπλανήσει τῆς καρδίας αὐτοῦ, λέγων, συγγνώμη μοι ἔσται, ὅτι ἐν τῇ ἀποπλανήσει τῆς καρδίας μου … | καὶ ἐπιφημίσηται ἐν τῇ καρδίᾳ αὐτοῦ, λέγων. ὅσιά μοι γένοιτο, ὅτι ἐν τῇ ἀποπλανήσει τῆς καρδίας μου … |
| 0387 | footnotes[(d)].text | Odyssée 24. Τῷ δ᾽ ἄρ᾽ ἀνὰ ῥῖνας δριμὺ μένος ἔρχετ᾽ ἀέξῃ. | Odyssée 24. Τοῦ δ᾽ ὠρίνετο θυμὸς, ἀνὰ ῥῖνας δέ οἱ ἤδη Δριμὺ μένος προὔτυψε, φίλον πατέρ᾽ εἰσορόωντι. |
| 0389 | footnotes[(c)].text | Psaume 147:20 Non fecit taliter omni nationi, et j… | Psaume 146:20 Non fecit taliter omni nationi, et j… |
| 0395 | footnotes[(a)].text | וילך משה וידבר וגו׳ καὶ ζῶι ὑμ. | הוא חייך 70. τοῦτο ἡ ζωή σου. |
| 0398 | footnotes[(f)].text | מקץ שבע שנים l'Hébreu וקראת את התורה הזאת | מקץ שבע השנים |
| 0398 | footnotes[(g)].text | Ἀναγνώσεσθε. L'Hébreu תקרא אתה תורה | Ἀναγνώσεσθε. L'Hébreu תקרא את התורה |
| 0401 | footnotes[(c)].text | Παροξυνεῖ με. | Παροξυνοῦσί με. |
| 0402 | footnotes[(e)].text | 1 Rois 6:8 Ponetis in capsellam, ad latus ejus. | 1 Rois 6. Ponetis in capsellam, ad latus ejus. |
| 0406 | footnotes[(a)].text | הצור תמים פעלו. L'Hébreu. | הצור תמים פעלו |
| 0406 | footnotes[(d)].text | אל אמונה. L'Hébreu. | אל אמונה |
| 0408 | footnotes[(a)].text | De διέσπειρεν υἱὸς Αδὰμ, ἔστησεν ὅρια ἐθνῶν κατ' ἀριθμὸν ἀγγέλων θεοῦ. livre 4, chapitre 7 ; Saint Augustin, sur le Psaume 88 et 134 ; Saint Jérôme ; Saint Grégoire le Grand ; et d'autres. | ὡς διέσπειρεν υἱοὺς Ἀδὰμ, ἔστησεν ὅρια ἐθνῶν κατὰ ἀριθμὸν ἀγγέλων θεοῦ. |
| 0408 | footnotes[(b)].text | … 250 ; Eusèbe, Démonstration évangélique. | … 250 ; Eusèbe, Démonstration évangélique, livre 4, chapitre 7 ; Saint Augustin, sur le Psaume 88 et 134 ; Saint Jérôme ; Saint Grégoire le Grand ; et d'autres. |
| 0409 | footnotes[(a)].text | בהנחל עליון גוים בהפרידו בני אדם יצב גבלת עמים למספר בני ישראל כי חלק יהוה עמו יעקב חבל נחלתו | בהנחל עליון גוים בהפרידו בני אדם יצב גבלות עמים למספר בני ישראל כי חלק יהוה עמו יקב חבל נחלתו |
| 0410 | footnotes[(b)].text | יוצאחו בארץ מדבר 70. εὕρηκεν αυτον, etc. τί ἡγιασ. | ימצאהו בארץ מדבר 70. αὐτάρκησεν αὐτὸν ἐν τῇ ἐρήμῳ. |
| 0411 | footnotes[(b)].text | כאשר יעיר קנו על גוזליו ירחף יפרש כנפיו יק… | כנשר יעיר קנו על גוזליו ירחף יפרש כנפיו יק… |
| 0411 | footnotes[(d)].text | …ade, chant 2. Ἠΰτε ἔθνεα εἶσι μελισσάων ἁδινάων, Πέτρης ἐκ γλαφυρῆς αἰεὶ νέον ἐρχομενάων. | …ade, chant 2. Ἠΰτε ἔθνεα εἶσι μελισσάων ἀδινάων · Πέτρης ἐκ γλαφυρῆς ἀεὶ νέον ἐρχομενάων. |
| 0412 | footnotes[(b)].text | …entendent les Septante passim, sed hic, οὐκ ναίει. Voyez saint Jérôme sur Isaïe 53. | …entendent les Septante passim, sed hic, σιῶν ταύρων. Voyez saint Jérôme sur Isaïe 53. |
| 0413 | footnotes[(h)].text | Τε opinioires ou. | τοῦ τρέφοντός σε. |
| 0414 | footnotes[(a)].text | Voyez Joseph. l. 7 de bello, c. 8. et inde-χρῆν ἐν τῇ πόλει φίλον αὐτῷ φίλον ἰνδαῖον, λαὸς κατήγαγε. | Voyez Joseph. livre 7 de bello, chapitre 8. καὶ γινώσκειν ὅτι τὸ πάλαι φίλον αὐτῷ φῦλον ἰουδαίων, ἀπολείᾳ κατέγνωστο. |
| 0415 | footnotes[(c)].text | וּלְחֻמֵי רֶשֶׁף וְקֶטֶב מְרִירִי l'Hébreu. | ולחמי רשף וקטב מרירי |
| 0416 | footnotes[(b)].text | אמרתי אפאיהם אשבתה 70 Avertam à vultu. (דמרתי) | אמרתי אפאיהם 70. διασπερῶ αὐτούς. |
| 0421 | footnotes[(a)].text | כי ידין יהוה עמו ועל עבדיו יתנחם xxv. 32. | כי ידין יהוה עמו ועל עבדיו יתנחם |
| 0421 | footnotes[(e)].text | כי אזלת יד | 2 Maccabées 7:6. |
| 0421 | footnotes[(i)].text | Κύων αἰπὺν ὄλεθρον ἀιμῆς ὑπεκφύγοι ἀνὴρ, μηδ' ὅστις βαρέι μάτηρ φέροι, μηδ' ὃς φύγοι. | ——— μήτις ὑπεκφύγοι αἰπὺν ὄλεθρον, ——— μηδ᾽ ὅντινα γαστέρι μήτηρ Κοῦρον ἐόντα φέροι, μηδ᾽ ὃς φύγοι. |
| 0429 | footnotes[(a)].text | יְשׁוּרוּן | ישרון |
| 0436 | footnotes[(a)].text | מגד תבואת שמש ומגד גרש ירחים | ממגד תבואת שמש וממג גרש ירחים |
| 0437 | footnotes[(g)].text | קדקד נזיר אחיו Exode 39:19 Nombres 6:7 Deutéronome 15:19 Lévitique 21:12 Juges 6:25 Job 21:10. | לקדקד נזיר אחיו |
| 0437 | footnotes[(h)].text | Voyez Exode 12:12, 29. | שור Voyez Exode 34:19 ; Nombres 18:17 ; Deutéronome 15:19 ; Lévitique 22:28 ; Juges 6:25 ; Job 21:10. |
| 0438 | footnotes[(b)].text | Iliade, chant 18. πρίαμ. κέρας. | Iliade, chant Β. τρῶας κεραΐζειν. |
| 0444 | footnotes[(a)].text | Iliade, chant Σ. Χρυσᾶ δ᾽ ἀμφὶ πέδιλα ἑοῖς ἐβάλοντο πόδεσσι Τίμια, τά σφ' ἔφερον ἠμὲν ἐφ᾽ ὑγρὴν ἠδ᾽ ἐπ᾽ ἀπείρονα γαῖαν. | Iliade, chant Σ. Τεῦξε δέ οἱ κνημῖδας ἑανοῦ κασσιτέροιο. |
| 0444 | footnotes[(e)].text | Dionyse de Situ Orbis. | Dionyse de Situ Orbis. Χρυσῷ δ᾽ ἀμφὶ πόδεσσιν ἐκοσμήσαντο πέδιλα, Τόσσος γάρ σφιν ὄλβος ἀπείριτος. |
| 0446 | footnotes[(d)].text | עין יעקב אל ארץ דגן ותירוש _xέτω ἐκεῖσε._ | עין יעקב אל ארץ דגן ותירוש |
| 0446 | footnotes[(e)].text | סק. mml iaxgde καὶ οἶνε ἡ γῆν. | 70. πηγὴ ἰακὼβ ἐπὶ σίτου καὶ οἴνου. |
| 0447 | footnotes[(c)].text | יכחשו אויביך לך | יכחשו איביך לך |
| 0457 | footnotes[(d)].text | Τί γάρ ἐστι πλάτων, ἢ μωϋσῆς ἀττικίζων. | τί γὰρ ἔστι πλάτων, ἢ μωσῆς ἀττικάζων. |
| 0457 | footnotes[(h)].text | Diodore de Sicile apud Justinien, Martyre, Parænesis ad Græcos. παρὰ μὲν τοῖς Ινδαίοις ᾄδεσθαι τὸν θεὸν, ὅτις θαυμαστὴν καὶ θέαν ὅλος ἐποίησε χείμαρρον τῆς μέλισσαι ἀφίλετο αἰθέριον πῶμα, etc. | Diodore de Sicile apud Justin Martyr, Parænesi ad Græcos. παρὰ μὲν τοῖς Ἰουδαίοις μωσῆν τὸν καλούμενον θεὸν ; εἴτε θαυμαστὴν καὶ θείαν ὅλως ἔννοιαν εἶναι κρίναντες τὴν μέλλουσαν ὠφελήσειν ἀνθρώπων πλῆθος, etc. |

## afb404cda Deuteronomy step 3: retag the corrected notes; refs.py skips unmarked transcription notes

179 fields.

| page | field | before | after |
|---|---|---|---|
| 0073 | footnotes[(b)].tags[1] | bad-ref |  |
| 0079 | footnotes[(a)].tags[1] | old-ref |  |
| 0083 | footnotes[(a)].tags[1] | versions |  |
| 0083 | footnotes[(a)].tags[2] | explanation |  |
| 0083 | footnotes[(b)].tags[0] | greek | hebrew |
| 0083 | footnotes[(b)].tags[1] |  | greek |
| 0083 | footnotes[(b)].tags[2] |  | verse |
| 0083 | footnotes[(b)].tags[3] |  | versions |
| 0083 | footnotes[(b)].tags[4] |  | explanation |
| 0087 | footnotes[(d)].tags[1] | bad-ref |  |
| 0089 | footnotes[(a)].tags[2] | explanation |  |
| 0098 | footnotes[(e)].tags[1] |  | greek |
| 0098 | footnotes[(g)].tags[1] | latin | versions |
| 0098 | footnotes[(g)].tags[2] |  | latin |
| 0098 | footnotes[(h)].tags[1] | versions |  |
| 0098 | footnotes[(h)].tags[2] | latin |  |
| 0098 | footnotes[(h)].tags[3] | bad-ref |  |
| 0107 | footnotes[(a)].tags[0] | greek | verse |
| 0107 | footnotes[(a)].tags[1] | verse |  |
| 0109 | footnotes[(a)].tags[2] | latin |  |
| 0109 | footnotes[(b)].tags[1] | classical | rabbis |
| 0109 | footnotes[(c)].tags[1] | classical | rabbis |
| 0114 | footnotes[(a)].tags[1] | verse |  |
| 0114 | footnotes[(d)].tags[1] |  | verse |
| 0117 | footnotes[(b)].tags[0] |  | hebrew |
| 0122 | footnotes[(a)].tags[0] | fathers | commentators |
| 0122 | footnotes[(a)].tags[1] | commentators |  |
| 0122 | footnotes[(a)].tags[2] | latin |  |
| 0122 | footnotes[(c)].tags[1] | latin |  |
| 0130 | footnotes[(d)].tags[1] | old-ref |  |
| 0144 | footnotes[(c)].tags[1] | fathers |  |
| 0144 | footnotes[(c)].tags[2] | title |  |
| 0144 | footnotes[(c)].titles[0].fr | De la vraie religion |  |
| 0144 | footnotes[(c)].titles[0].original | De vera religione |  |
| 0144 | footnotes[(d)].tags[2] |  | title |
| 0144 | footnotes[(d)].titles[0].fr |  | De la vraie religion |
| 0144 | footnotes[(d)].titles[0].original |  | De vera religione |
| 0144 | footnotes[(e)].tags[1] | latin | commentators |
| 0144 | footnotes[(e)].tags[2] | abbrev | latin |
| 0144 | footnotes[(e)].tags[3] |  | abbrev |
| 0146 | footnotes[(a)].tags[1] | latin |  |
| 0173 | footnotes[(d)].tags[1] | latin | commentators |
| 0173 | footnotes[(d)].tags[2] |  | latin |
| 0174 | footnotes[(l)].tags[3] | explanation |  |
| 0177 | footnotes[(c)].tags[3] | latin |  |
| 0180 | footnotes[(a)].tags[1] | greek |  |
| 0182 | footnotes[(b)].tags[2] | latin |  |
| 0206 | footnotes[(e)].tags[2] | latin |  |
| 0220 | footnotes[(a)].tags[2] | versions | verse |
| 0220 | footnotes[(a)].tags[3] | explanation | versions |
| 0220 | footnotes[(a)].tags[4] |  | explanation |
| 0223 | footnotes[(a)].tags[1] | verse |  |
| 0223 | footnotes[(a)].tags[2] | latin |  |
| 0224 | footnotes[(a)].tags[0] | verse | fathers |
| 0224 | footnotes[(a)].tags[1] | fathers | rabbis |
| 0224 | footnotes[(a)].tags[2] | rabbis | commentators |
| 0224 | footnotes[(a)].tags[3] | versions |  |
| 0224 | footnotes[(a)].tags[4] | commentators |  |
| 0224 | footnotes[(a)].tags[5] | latin |  |
| 0224 | footnotes[(b)].tags[1] |  | latin |
| 0226 | footnotes[(c)].tags[1] | latin | greek |
| 0226 | footnotes[(c)].tags[2] |  | versions |
| 0230 | footnotes[(b)].tags[1] | commentators | rabbis |
| 0230 | footnotes[(b)].tags[2] |  | commentators |
| 0230 | footnotes[(c)].tags[1] | rabbis |  |
| 0238 | footnotes[(b)].tags[0] | latin | greek |
| 0249 | footnotes[(c)].tags[2] | latin |  |
| 0251 | footnotes[(a)].tags[1] | verse |  |
| 0251 | footnotes[(a)].tags[2] | classical |  |
| 0251 | footnotes[(a)].tags[3] | commentators |  |
| 0251 | footnotes[(a)].tags[4] | title |  |
| 0251 | footnotes[(a)].titles[0].fr | De animalibus sacris |  |
| 0251 | footnotes[(a)].titles[0].original | De animalibus sacris |  |
| 0251 | footnotes[(d)].titles[1].fr |  | De animalibus sacris |
| 0251 | footnotes[(d)].titles[1].original |  | De animalibus sacris |
| 0257 | footnotes[(a)].tags[1] | commentators | latin |
| 0257 | footnotes[(a)].tags[2] | latin |  |
| 0257 | footnotes[(a)].tags[3] | explanation |  |
| 0257 | footnotes[(k)].tags[2] |  | versions |
| 0257 | footnotes[(l)].tags[0] | greek | hebrew |
| 0257 | footnotes[(l)].tags[1] |  | greek |
| 0274 | footnotes[(a)].tags[2] |  | versions |
| 0280 | footnotes[(c)].tags[0] | fathers | verse |
| 0280 | footnotes[(c)].tags[1] | latin | fathers |
| 0280 | footnotes[(c)].tags[2] |  | latin |
| 0282 | footnotes[(d)].tags[2] | verse | versions |
| 0282 | footnotes[(d)].tags[3] | versions |  |
| 0293 | footnotes[(c)].tags[0] | classical | greek |
| 0293 | footnotes[(c)].tags[1] | latin |  |
| 0301 | footnotes[(d)].tags[1] | fathers | verse |
| 0301 | footnotes[(d)].tags[2] | commentators | fathers |
| 0301 | footnotes[(d)].tags[3] | explanation | commentators |
| 0301 | footnotes[(d)].tags[4] |  | explanation |
| 0307 | footnotes[(a)].tags[2] | old-ref |  |
| 0309 | footnotes[(d)].tags[0] | fathers | verse |
| 0309 | footnotes[(d)].tags[1] | commentators | fathers |
| 0309 | footnotes[(d)].tags[2] |  | commentators |
| 0317 | footnotes[(a)].tags[3] | explanation |  |
| 0318 | footnotes[(d)].tags[2] | versions | verse |
| 0318 | footnotes[(d)].tags[3] | explanation | versions |
| 0318 | footnotes[(d)].tags[4] |  | explanation |
| 0324 | footnotes[(a)].tags[2] | versions | verse |
| 0324 | footnotes[(a)].tags[3] | explanation | versions |
| 0324 | footnotes[(a)].tags[4] |  | explanation |
| 0336 | footnotes[(b)].tags[3] | latin |  |
| 0342 | footnotes[(b)].tags[1] |  | greek |
| 0342 | footnotes[(b)].tags[2] |  | versions |
| 0351 | footnotes[(d)].tags[1] | latin |  |
| 0353 | footnotes[(d)].tags[2] |  | versions |
| 0355 | footnotes[(b)].tags[2] |  | versions |
| 0363 | footnotes[(b)].tags[1] | versions | greek |
| 0363 | footnotes[(b)].tags[2] |  | versions |
| 0367 | footnotes[(f)].tags[2] |  | abbrev |
| 0370 | footnotes[(a)].tags[1] | verse |  |
| 0371 | footnotes[(b)].tags[1] | versions |  |
| 0372 | footnotes[(a)].tags[1] | fathers | greek |
| 0372 | footnotes[(a)].tags[3] | title |  |
| 0372 | footnotes[(a)].tags[4] | latin |  |
| 0372 | footnotes[(a)].titles[0].fr | Contre les Juifs |  |
| 0372 | footnotes[(a)].titles[0].original | Adversus Judaeos |  |
| 0372 | footnotes[(c)].tags[0] | fathers | verse |
| 0372 | footnotes[(c)].tags[1] |  | fathers |
| 0372 | footnotes[(c)].tags[2] |  | title |
| 0372 | footnotes[(c)].titles[0].fr |  | Contre les Juifs |
| 0372 | footnotes[(c)].titles[0].original |  | Adversus Judaeos |
| 0377 | footnotes[(a)].tags[1] |  | greek |
| 0381 | footnotes[(a)].tags[0] | fathers | verse |
| 0381 | footnotes[(a)].tags[1] | latin | fathers |
| 0381 | footnotes[(a)].tags[2] |  | latin |
| 0382 | footnotes[(c)].tags[1] | latin | greek |
| 0382 | footnotes[(c)].tags[2] |  | versions |
| 0385 | footnotes[(e)].tags[1] |  | commentators |
| 0385 | footnotes[(f)].tags[1] | commentators |  |
| 0395 | footnotes[(a)].tags[2] |  | versions |
| 0398 | footnotes[(f)].tags[1] | versions |  |
| 0398 | footnotes[(g)].tags[0] | greek | hebrew |
| 0398 | footnotes[(g)].tags[1] | versions | greek |
| 0398 | footnotes[(g)].tags[2] |  | versions |
| 0402 | footnotes[(e)].tags[0] | verse | latin |
| 0402 | footnotes[(e)].tags[1] | latin |  |
| 0403 | footnotes[(c)].tags[1] |  | greek |
| 0403 | footnotes[(c)].tags[2] |  | versions |
| 0405 | footnotes[(a)].tags[1] | versions |  |
| 0405 | footnotes[(b)].tags[1] |  | versions |
| 0405 | footnotes[(b)].tags[2] |  | commentators |
| 0406 | footnotes[(a)].tags[1] | versions |  |
| 0406 | footnotes[(d)].tags[1] | versions |  |
| 0407 | footnotes[(e)].tags[1] | versions | greek |
| 0407 | footnotes[(e)].tags[2] | explanation | versions |
| 0407 | footnotes[(e)].tags[3] |  | explanation |
| 0408 | footnotes[(a)].tags[1] | verse |  |
| 0408 | footnotes[(a)].tags[2] | fathers |  |
| 0408 | footnotes[(a)].tags[3] | versions |  |
| 0408 | footnotes[(b)].tags[0] | fathers | verse |
| 0408 | footnotes[(b)].tags[1] | classical | fathers |
| 0408 | footnotes[(b)].tags[2] | commentators | classical |
| 0408 | footnotes[(b)].tags[3] | title | commentators |
| 0408 | footnotes[(b)].tags[4] |  | title |
| 0412 | footnotes[(c)].tags[1] | bad-ref |  |
| 0415 | footnotes[(c)].tags[1] | versions |  |
| 0416 | footnotes[(b)].tags[1] | versions | greek |
| 0416 | footnotes[(b)].tags[2] | latin | versions |
| 0421 | footnotes[(e)].tags[0] | hebrew | verse |
| 0426 | footnotes[(b)].tags[3] | old-ref |  |
| 0430 | footnotes[(e)].tags[2] | old-ref |  |
| 0433 | footnotes[(h)].tags[1] |  | greek |
| 0437 | footnotes[(g)].tags[1] | verse |  |
| 0437 | footnotes[(h)].tags[0] | verse | hebrew |
| 0437 | footnotes[(h)].tags[1] |  | verse |
| 0440 | footnotes[(e)].tags[1] |  | greek |
| 0444 | footnotes[(d)].tags[3] |  | title |
| 0444 | footnotes[(d)].titles[0].fr |  | Caractères |
| 0444 | footnotes[(d)].titles[0].original |  | Characteres |
| 0444 | footnotes[(e)].tags[0] | classical | greek |
| 0444 | footnotes[(e)].tags[1] |  | classical |
| 0446 | footnotes[(d)].tags[1] | greek |  |
| 0446 | footnotes[(e)].tags[0] | hebrew | greek |
| 0446 | footnotes[(e)].tags[1] | greek | versions |
| 0452 | footnotes[(e)].tags[3] | latin |  |

## 29c424a8c Deuteronomy step 3: a few references and abbreviations

33 fields.

| page | field | before | after |
|---|---|---|---|
| 0100 | footnotes[(b)].tags[0] | verse | classical |
| 0100 | footnotes[(b)].tags[1] | bad-ref |  |
| 0100 | footnotes[(b)].text | Tite 54:39, 50. | Tite-Live, livre 39. |
| 0144 | footnotes[(e)].tags[1] | commentators | rabbis |
| 0144 | footnotes[(e)].tags[2] | latin | commentators |
| 0144 | footnotes[(e)].tags[3] | abbrev | title |
| 0144 | footnotes[(e)].text | Lib. 2 legis allegor. διατρέφει γὰρ ἡμᾶς τῷ γενικωτάτῳ αὐτοῦ λόγῳ. τὸ γὰρ μάννα ἑρμηνεύεται, τί τοῦτο ἔστι, τὸ γενικώτατον τῶν ὄντων, καὶ ὁ λόγος δὲ τοῦ Θεοῦ ὑπεράνω ἐστὶ τοῦ κόσμου, καὶ πρεσβύτατος καὶ γενικώτατος τῶν ὅσα γέγονε. Voyez et Barrad. in hunc locum. | Allégories des lois, livre 2. διατρέφει γὰρ ἡμᾶς τῷ γενικωτάτῳ αὐτοῦ λόγῳ. τὸ γὰρ μάννα ἑρμηνεύεται, τί τοῦτο ἔστι, τὸ γενικώτατον τῶν ὄντων, καὶ ὁ λόγος δὲ τοῦ Θεοῦ ὑπεράνω ἐστὶ τοῦ κόσμου, καὶ πρεσβύτατος καὶ γενικώτατος τῶν ὅσα γέγονε. Voyez aussi Barradius sur ce passage. |
| 0144 | footnotes[(e)].titles[0].fr |  | Allégories |
| 0144 | footnotes[(e)].titles[0].original |  | Legum allegoriae |
| 0173 | footnotes[(a)].tags[2] | latin |  |
| 0173 | footnotes[(a)].tags[3] | abbrev |  |
| 0173 | footnotes[(a)].text | Philo, de confus. linguarum, pag. 325… ὥσπερ ἡ ἕλιξ τὸ ὑδρηλὸν ὄργανον, ἔ… | Philon, De la confusion des langues, page 325… ὥσπερ ἡ ἕλιξ τὸ ὑδρηλὸν ὄργανον, ἔ… |
| 0216 | footnotes[(a)].tags[2] | title | latin |
| 0216 | footnotes[(a)].tags[3] | latin |  |
| 0216 | footnotes[(a)].tags[4] | abbrev |  |
| 0216 | footnotes[(a)].text | Scaliger, in Elench. trihær. l. 28. Veri Judæi non mendicabant, neque mendicant hodie, propter φιλάλληλον eorum, etc. Vatab. Voyez Buxtorf. Synag. Jud. c. 7 et 32. | Scaliger, dans Elenchus trihæresii, livre 28. Veri Judæi non mendicabant, neque mendicant hodie, propter φιλάλληλον eorum, etc. Vatable. Voyez Buxtorf, Synagogue juive, chapitres 7 et 32. |
| 0216 | footnotes[(a)].titles[0].fr | Synag |  |
| 0216 | footnotes[(a)].titles[0].original | Synagoga Judaica |  |
| 0305 | footnotes[(b)].text | Hésiode, opera et dies, verset 348. | Hésiode, opera et dies, vers 348. |
| 0326 | footnotes[(i)].tags[2] | latin | title |
| 0326 | footnotes[(i)].tags[3] | abbrev |  |
| 0326 | footnotes[(i)].text | Philo, de special legib. præcepto 6 et 7. ὡς λύμη οὖν καὶ ζημία, καὶ κοιν… | Philon, Des lois spéciales, préceptes 6 et 7. ὡς λύμη οὖν καὶ ζημία, καὶ κοιν… |
| 0326 | footnotes[(i)].titles[0].fr |  | Des lois spéciales |
| 0326 | footnotes[(i)].titles[0].original |  | De specialibus legibus |
| 0347 | footnotes[(a)].tags[2] | title | classical |
| 0347 | footnotes[(a)].tags[4] | abbrev |  |
| 0347 | footnotes[(a)].text | Josèphe. Antiq. l. 5. c. 11. Il faut lire, πτύειν εἰς τὸ πρόσωπο… | Josèphe, Antiquités judaïques, livre 5, chapitre 11. Il faut lire, πτύειν εἰς τὸ πρόσωπο… |
| 0347 | footnotes[(a)].titles[0].fr | Antiq. l |  |
| 0347 | footnotes[(a)].titles[0].original | Antiquitates Judaicae |  |
| 0367 | footnotes[(f)].tags[2] | abbrev |  |
| 0367 | footnotes[(f)].text | Homère, Iliade, P. Σίδηρος δ’ ὀρυμαγδὸς χάλκεον οὐρανὸν ἷ… | Homère, Iliade, chant Ρ. Σίδηρος δ’ ὀρυμαγδὸς χάλκεον οὐρανὸν ἷ… |
| 0429 | footnotes[(f)].tags[1] | bad-ref |  |
| 0429 | footnotes[(f)].text | …èse 2:6 ; Psaumes 1:5 ; 9:19 ; 43:19 ; 48:8 ; Proverbes 31:1 ; Isaïe 22:4 ; 12:28 ; 28:27. | …èse 2:6 ; Psaumes 1:5 ; 9:19 ; 43:19 ; 49:8 ; 91 ; Proverbes 31:1 ; Isaïe 23:4 ; 41:28 ; 28:27. |

## 924d17920 Deuteronomy step 4: words checked on both scans, three doubled passages removed

80 fields.

| page | field | before | after |
|---|---|---|---|
| 0072 | commentary[1].french_commentary | … ; et en les en ôtant, on joint d'une manière très naturelle le verset 3 de ce Li… | … ; et en les en ôtant, on joint d'une matière très naturelle le verset 3 de ce Li… |
| 0073 | commentary[1].french_commentary | … donc il est incontestable qu'il se prend souvent pour _au delà_, il doit s'y pre… | … donc il est incontestable qu'il se prenne souvent pour _au delà_, il doit s'y pre… |
| 0077 | commentary[4].latin_quote | … QUORUM CONVERSATIO SIT PROBATA IN TRIBUS VESTRIS. | … QUORUM CONVERSATIO SIT PROBATA IN TRIBUBUS VESTRIS. |
| 0092 | commentary[1].french_commentary | … l'Écriture. Les Hévéens de cet endroit font décrits autrement, que ceux de la Ge… | … l'Écriture. Les Hévéens de cet endroit sont décrits autrement, que ceux de la Ge… |
| 0103 | commentary[2].french_commentary | …ais le Seigneur demeure inflexible dans la résolution ; et quoi qu'il eût pardonn… | …ais le Seigneur demeure inflexible dans sa résolution ; et quoi qu'il eût pardonn… |
| 0117 | commentary[2].french_commentary | …e de Jacob, la fidélité de Joseph, la veuve de Moïse, et les maux auxquels les Hébr… | …e de Jacob, la fidélité de Joseph, la vertu de Moïse, et les maux auxquels les Hébr… |
| 0128 | commentary[2].french_commentary | …sang, sa fortune, ses biens, son repos, la réputation ; en un mot, tout ce qu'on … | …sang, sa fortune, ses biens, son repos, sa réputation ; en un mot, tout ce qu'on … |
| 0134 | commentary[3].french_commentary | … ^{(c)} Il faut donc, ou que quelques-unes de ces peuples aient été détruites, de… | … ^{(c)} Il faut donc, ou que quelques-uns de ces peuples aient été détruites, de… |
| 0138 | commentary[2].french_commentary | L'Hébreu : ^{(b)} Le Seigneur notre Dieu, est le Seigneur _Dieu véritab… | L'Hébreu : ^{(b)} Le Seigneur votre Dieu, est le Seigneur _Dieu véritab… |
| 0140 | verses[16].latin | …arcet eis oculus tuus, nec servies diis corum, ne sint in ruinam tui. | …arcet eis oculus tuus, nec servies diis eorum, ne sint in ruinam tui. |
| 0142 | verses[26].french | …comme les choses les plus sales, et qui sont le plus d'horreur, parce que c'est u… | …comme les choses les plus sales, et qui font le plus d'horreur, parce que c'est u… |
| 0144 | commentary[2].french_commentary | …ur nourrir sa créature. ^{(a)} C'est de la parole toute-puissante, c'est de son p… | …ur nourrir sa créature. ^{(a)} C'est de sa parole toute-puissante, c'est de son p… |
| 0151 | commentary[1].french_commentary | …qui a la tête fort petite. Il cause par la morsure, une tumeur lâche et flasque, … | …qui a la tête fort petite. Il cause par sa morsure, une tumeur lâche et flasque, … |
| 0160 | verses[25].latin | … quadraginta diebus ac noctibus, quibus cum suppliciter deprecabar, ne deleret vo… | … quadraginta diebus ac noctibus, quibus eum suppliciter deprecabar, ne deleret vo… |
| 0164 | commentary[3].french_commentary | …s la famille d'Aaron, par le miracle de la verge qui fleurit ; il lui donna de no… | …s la famille d'Aaron, par le miracle de sa verge qui fleurit ; il lui donna de no… |
| 0170 | verses[2].french | … les châtiments du Seigneur votre Dieu, les merveilles, _et les effets de_ sa mai… | … les châtiments du Seigneur votre Dieu, ses merveilles, _et les effets de_ sa mai… |
| 0176 | commentary[3].french_translation | Vous les écrivez sur les portes. | Vous les écrirez sur les portes. |
| 0179 | commentary[1].french_commentary | …à l'exception de Joathan, qui échappa à la cruauté ; celui-ci monta sur la montagne de Garizim : et élevant la voix, cria aux citoyens de Sichem, et … | …à l'exception de Joathan, qui échappa à sa cruauté ; celui-ci monta sur la montagne de Garizim : et élevant sa voix, cria aux citoyens de Sichem, et … |
| 0183 | commentary[1].french_commentary | … Le nom du Seigneur_ marque sa majesté, la présence, son arche, son temple : le l… | … Le nom du Seigneur_ marque sa majesté, sa présence, son arche, son temple : le l… |
| 0196 | commentary[2].french_translation | Vous ôterez de mal du milieu de vous. | Vous ôterez le mal du milieu de vous. |
| 0197 | commentary[3].french_commentary | …qu'il y eût au moins dix personnes, qui sont, selon ces Docteurs, ce que l'Écritu… | …qu'il y eût au moins dix personnes, qui font, selon ces Docteurs, ce que l'Écritu… |
| 0206 | verses[8].latin | …et non ruminat, immunda erit ; carnibus corum non vescemini, et cadavera non tang… | …et non ruminat, immunda erit ; carnibus eorum non vescemini, et cadavera non tang… |
| 0207 | commentary[2].french_commentary | …connaissons aucun oiseau du nom d'ixion. MILVUM. _Le milan_ est assez connu. L'Hébreu _Daiah_, ^{(d)} est traduit, selon les uns, par un vautour ; selon les autres, par un milan. Bochart est pour les vautours, parce que dans Ésaïe, ^{(e)} les oiseaux nommés _Daiah_, sont en troupe ; ce qui ne convient pas au milan, qui est un animal qui va seul. | …connaissons aucun oiseau du nom d'ixion. |
| 0207 | commentary[3].french_commentary | …aïe, ^{(e)} les oiseaux nommés _Daiah_, sont en troupe ; ce qui ne convient pas a… | …aïe, ^{(e)} les oiseaux nommés _Daiah_, vont en troupe ; ce qui ne convient pas a… |
| 0209 | commentary[2].french_commentary | …stingue clairement. ^{(b)} « Outre les dîmes, dit-il, qui sont dues aux Sacrifica… | …stingue clairement. ^{(b)} « Outre les décimes, dit-il, qui sont dues aux Sacrifica… |
| 0210 | commentary[2].french_commentary | …s qu'on payât tout à la fois les trois dîmes ; il suffisait que dans le cours de la troisième année on satisfît à ce devoir, surtout à l'égard des dîmes, qui ne se donnaient point en espèce. Nous avons vu sur le verset 22 que Joseph reconnaît trois espèces de dîmes, qui se payaient chaque trois ans ; mais nous n'en reconnaissons que de deux sortes ces années-là, non plus que les autres ; et nous croyons, ^{(c)} que ce n'est que la même espèce de dîmes, qui est ordonnée ici aux versets 22… | …s qu'on payât tout à la fois les trois décimes ; il suffisait que dans le cours de la troisième année on satisfît à ce devoir, surtout à l'égard des décimes, qui ne se donnaient point en espèce. Nous avons vu sur le verset 22 que Joseph reconnaît trois espèces de décimes, qui se payaient chaque trois ans ; mais nous n'en reconnaissons que de deux sortes ces années-là, non plus que les autres ; et nous croyons, ^{(c)} que ce n'est que la même espèce de décimes, qui est ordonnée ici aux versets 22… |
| 0230 | commentary[2].french_commentary | …che toujours à tout ce qui peut flatter les sens et sa concupiscence. C'est dans … | …che toujours à tout ce qui peut flatter ses sens et sa concupiscence. C'est dans … |
| 0230 | verses[11].latin | … tua, et Levites qui est intra portas tuis, advena ac pupillus, et vidua, qui mor… | … tua, et Levites qui est intra portas tuas, advena ac pupillus, et vidua, qui mor… |
| 0237 | commentary[2].french_commentary | …u'ils ne doutent point de la justice de la condamnation, et qu'ils ne craignent p… | …u'ils ne doutent point de la justice de sa condamnation, et qu'ils ne craignent p… |
| 0248 | commentary[1].french_commentary | …er au bâtiment du Temple. Salomon, pour fournir les grandes dépenses auxquelles il s… | …er au bâtiment du Temple. Salomon, pour soutenir les grandes dépenses auxquelles il s… |
| 0268 | verses[12].latin | … eum de loco effugii, tradentque in manus proximi, cujus sanguis effusus est, et … | … eum de loco effugii, tradentque in manu proximi, cujus sanguis effusus est, et … |
| 0271 | commentary[2].french_commentary | …pour œil. On remarque aussi, ^{(c)} qu'it est dit que les parties se présentent d… | …pour œil. On remarque aussi, ^{(c)} qu'il est dit que les parties se présentent d… |
| 0276 | commentary[2].french_commentary | …es accordait jamais, qu'elles n'eussent au moins 12 ans accomplis, et qu'elles ne… | …es accordait jamais, qu'elles n'eussent du moins 12 ans accomplis, et qu'elles ne… |
| 0279 | commentary[1].french_commentary | … des Gabaonites qu'on reçut sous certains conditions, même après qu'on eut appri… | … des Gabaonites qu'on reçut sous certaines conditions, même après qu'on eut appri… |
| 0280 | commentary[1].french_commentary | …, comme la tribu de Benjamin, qui défendait l'action abominable de ceux de Gabaa … | …, comme la tribu de Benjamin, qui défendit l'action abominable de ceux de Gabaa … |
| 0281 | verses[11].french | …i elle l'accepte, et qu'elle vous ouvre les portes, tout le peuple qui s'y trouve… | …i elle l'accepte, et qu'elle vous ouvre ses portes, tout le peuple qui s'y trouve… |
| 0284 | commentary[1].french_commentary | …quer de plusieurs manières : Les arbres font comme autant d'hommes qui viennent à… | …quer de plusieurs manières : Les arbres sont comme autant d'hommes qui viennent à… |
| 0288 | commentary[3].french_translation | Qui n'a jamais été ni labourée, ni semée. | Qui n'ait jamais été ni labourée, ni semée. |
| 0292 | commentary[2].french_commentary | … la tradition des Juifs l'avaient permis aux premiers transports du vainqueur. M… | … la tradition des Juifs l'avaient permise aux premiers transports du vainqueur. M… |
| 0294 | commentary[1].french_commentary | ses cheveux, si ce n'était lorsqu'il survenait quelque tempête ; … | ses cheveux, si ce n'est lorsqu'il survenait quelque tempête ; … |
| 0298 | commentary[2].french_commentary | … l'un ou l'autre, séparément, aurait pu le conduire par la passion ; ^{(c)} mais … | … l'un ou l'autre, séparément, aurait pu se conduire par la passion ; ^{(c)} mais … |
| 0301 | commentary[1].french_commentary | …ut pas qu'on insulte à ce cadavre après la mort ; c'est assez qu'il ait souffert une peine aussi ignominieuse que celle-là. Qu'on ne souille pas la terre, en abandonnant ce corps sans sépulture ; et que son infection ne tombe pas sur la terre, qui est en quelque sorte touchée de l'état où il est. Homère parlant de l'inhumanité d'Achille, qui traînait le corps mort d'Hector après son chariot, dit, qu'il insultait, qu'il outrageait la terre par cette conduite. ^{(e)} Enfin, quelques habiles Interprètes ^{(f)} l'expliquent tout simplement de cette sorte : Que le corps du supplicié ne demeure pas plus d'un jour à la potence, parce qu'il a satisfait à Dieu et aux Lois par ce supplice ; qu'on ne pousse pas plus loin la vengeance, et qu'on ne le prive pas de l'honneur de la sépulture. Cet homme, ou plutôt ce cadavre, _est la malédiction de Dieu ;_ c'est-à-dire, il a porté la peine de la colère, et de la malédiction de Dieu ; on doit le considérer comme une victime immolée à la sévérité, et à sa justice ; qu'on l'ép… | …ut pas qu'on insulte à ce cadavre après sa mort ; c'est assez qu'il ait souffert une peine aussi ignominieuse que celle-là. Qu'on ne souille pas la terre, en abandonnant ce corps sans sépulture ; et que son infection ne tombe pas sur la terre, qui est en quelque sorte touchée de l'état où il est. Homère parlant de l'inhumanité d'Achille, qui traînait le corps mort d'Hector après son chariot, dit, qu'il insultait, qu'il outrageait la terre par cette conduite. ^{(e)} Enfin, quelques habiles Interprètes ^{(f)} l'expliquent tout simplement de cette sorte : Que le corps du supplicié ne demeure pas plus d'un jour à la potence, parce qu'il a satisfait à Dieu et aux Lois par ce supplice ; qu'on ne pousse pas plus loin la vengeance, et qu'on ne le prive pas de l'honneur de la sépulture. Cet homme, ou plutôt ce cadavre, _est la malédiction de Dieu ;_ c'est-à-dire, il a porté la peine de la colère, et de la malédiction de Dieu ; on doit le considérer comme une victime immolée à sa sévérité, et à sa justice ; qu'on l'ép… |
| 0306 | commentary[1].french_commentary | se prouver impunément, et sans honte, dans d… | se trouver impunément, et sans honte, dans d… |
| 0311 | commentary[3].french_commentary | …ille au dessous de douze ans, ni au dessous de douze ans et demi, puisse être acc… | …ille au dessous de douze ans, ni au dessus de douze ans et demi, puisse être acc… |
| 0312 | commentary[1].french_commentary | …fier leur fille, étaient les marques de la virginité. Mais les Docteurs Hébreux enseignent, que souvent on ne produisait autre chose que des témoins, apparemment des Matrones, qui déposaient en sa faveur. Et certes, ni Philon, ^{(b)} ni Josèphe ne marquent point qu'on apportât devant les Juges aucune chose, qui pût choquer la pudeur. Les plus habiles Médecins et Anatomistes modernes ne disent rien, ou nient expressément tout ce qu'on avance, pour justifier cette conduite, et pour favoriser ce qui lui a donné lieu. Et le Sage a marqué assez clairement, qu'il n'y avait point de marques bien certaines de la virginité, par ces paroles : ^{(c)} _Quartum penitus ignoro… viam viri in adolescentula_ ; l'Hébreu : _in adolescentula_. Mais les Commentateurs Catholiques, ^{(d)} pour l'ordinaire, expliquent ces Lois dans le sens naturel, que le Texte de Moïse présente à l'esprit. Ils croient que les parents de la fille conservaient ce qui prouvait sa virginité. Et quelques Docteurs Juifs ^{(e)} assurent, que la nuit des noces, les amis de l'époux passaient la nuit à veiller à la porte de l'époux, et que le lendemain ils donnaient à la mère de l'épouse, les preuves de la virginité. François Valésius ^{(f)} ap… | …fier leur fille, étaient les marques de sa virginité. Mais les Docteurs Hébreux enseignent, que souvent on ne produisait autre chose que des témoins, apparemment des Matrones, qui déposaient en sa faveur. Et certes, ni Philon, ^{(b)} ni Josèphe ne marquent point qu'on apportât devant les Juges aucune chose, qui pût choquer la pudeur. Les plus habiles Médecins et Anatomistes modernes ne disent rien, ou nient expressément tout ce qu'on avance, pour justifier cette conduite, et pour favoriser ce qui lui a donné lieu. Et le Sage a marqué assez clairement, qu'il n'y avait point de marques bien certaines de la virginité, par ces paroles : ^{(c)} _Quartum penitus ignoro… viam viri in adolescentula_ ; l'Hébreu : _in adolescentula_. Mais les Commentateurs Catholiques, ^{(d)} pour l'ordinaire, expliquent ces Lois dans le sens naturel, que le Texte de Moïse présente à l'esprit. Ils croient que les parents de la fille conservaient ce qui prouvait sa virginité. Et quelques Docteurs Juifs ^{(e)} assurent, que la nuit des noces, les amis de l'époux passaient la nuit à veiller à la porte de l'époux, et que le lendemain ils donnaient à la mère de l'épouse, les preuves de sa virginité. François Valésius ^{(f)} ap… |
| 0312 | commentary[2].french_commentary | …t aux Anciens de la Ville les signes de la virginité. Le Texte Hébreu ne porte pa… | …t aux Anciens de la Ville les signes de sa virginité. Le Texte Hébreu ne porte pa… |
| 0328 | commentary[1].french_commentary | … si une femme de mauvaise vie a reçu en ce péché quelqu'une des choses qui peuvent être offertes en sacrifice, on ne les recevra pas de sa main pour être présentées au Seigneur ; mais si, ayant reçu de l'argent pour récompense de son impudicité, elle en achète, par exemple, un veau ou un mouton, on peut les prendre et les offrir au Seigneur. Mais ni Josèphe, ^{(g)} ni Philon, ^{(h)} n'ont point connu ces exceptions. Ils prononcent qu'on ne peut recevoir ni les sacrifices, ni les présents qu'une femme de mauvaise vie offre au Temple ; non pas que cet argent soit plus souillé qu'un autre, mais parce qu'on a en horreur le crime dont il procède. C'est apparemment de cette Loi que les Juifs avaient conclu par analogie qu'on neMais ni Josèphe, ^{(c)} ni Philon, ^{(d)} n'ont point connu ces exceptions. Ils… | … si une femme de mauvaise vie a reçu en espèce quelqu'une des choses qui peuvent être offertes en sacrifice, on ne les recevra pas de sa main pour être présentées au Seigneur ; mais si, ayant reçu de l'argent pour récompense de son impudicité, elle en achète, par exemple, un veau ou un mouton, on peut les prendre et les offrir au Seigneur. Mais ni Josèphe, ^{(g)} ni Philon, ^{(h)} n'ont point connu ces exceptions. Ils… |
| 0329 | commentary[1].french_commentary | …u'il dit : _Celui qui m'immole un bœuf, sait comme s'il m'offrait un homme ; et c… | …u'il dit : _Celui qui m'immole un bœuf, fait comme s'il m'offrait un homme ; et c… |
| 0336 | commentary[3].french_commentary | …us ne prendrez pas même la meule de dessous_, qui est la moins nécessaire, et la … | …us ne prendrez pas même la meule de dessus_, qui est la moins nécessaire, et la … |
| 0336 | commentary[3].french_translation | La meule de dessous, avec celle de dessous. | La meule de dessous, avec celle de dessus. |
| 0336 | verses[6].french | …e la meule de dessous avec celle de dessous ; parce que celui qui vous les offre,… | …e la meule de dessous avec celle de dessus ; parce que celui qui vous les offre,… |
| 0337 | verses[8].french | …Lévi vous enseigneront, selon ce que je vous ai commandé, et accomplissez-le exactem… | …Lévi vous enseigneront, selon ce que je leur ai commandé, et accomplissez-le exactem… |
| 0341 | commentary[1].french_commentary | …ut qu'il ait été premièrement averti de la faute, afin qu'il ait eu le moyen de s… | …ut qu'il ait été premièrement averti de sa faute, afin qu'il ait eu le moyen de s… |
| 0354 | commentary[1].french_commentary | …son Adonis. Les Hébreux, au contraire, venaient faire leurs offrandes au Temple du Seigneur ; ils déclaraient qu'ils tenaient de lui la terre qu'ils possédaient, qu'ils lui en ont donné les prémice… | …son Adonis. Les Hébreux, au contraire, viennent faire leurs offrandes au Temple du Seigneur ; ils déclaraient qu'ils tenaient de lui la terre qu'ils possèdent, qu'ils lui en ont donné les prémice… |
| 0358 | commentary[4].french_translation | Vous écrivez distinctement et nettement. | Vous écrirez distinctement et nettement. |
| 0358 | verses[5].french | …igneur votre Dieu, un Autel de pierres, que le fer n'aura point touché, | …igneur votre Dieu, un Autel de pierres, où le fer n'aura point touché, |
| 0359 | commentary[2].french_commentary | …, ces paroles : _Béni soit celui qui ne sera point d'Idoles en sculpture_ ; les s… | …, ces paroles : _Béni soit celui qui ne fera point d'Idoles en sculpture_ ; les s… |
| 0359 | verses[9].latin | …rdotes Levitici generis, ad omnem Israël : Attende, et audi Israël : hodie factu… | …rdotes Levitici generis, ad omnem Israëlem : Attende, et audi Israël : hodie factu… |
| 0365 | verses[13].french | …es peuples_, et non derrière eux : vous ferez toujours au dessus, loin d'être au … | …es peuples_, et non derrière eux : vous serez toujours au dessus, loin d'être au … |
| 0372 | commentary[2].french_commentary | …lzel_. 2°. L'étymologie de ce terme, et la signification, expriment fort bien les… | …lzel_. 2°. L'étymologie de ce terme, et sa signification, expriment fort bien les… |
| 0375 | commentary[1].french_commentary | …Rois, les Princes, les Grands des Juifs. Jérémie prédit la même chose des Chaldéens. ^{(a)} _Comedet gregem tuum, et armenta tua._ | …Rois, les Princes, les Grands des Juifs. |
| 0375 | commentary[2].french_translation | Il déverera tout ce qui naîtra de vos bestiaux. | Il dévorera tout ce qui naîtra de vos bestiaux. |
| 0390 | verses[1].french | …tions que je viens de vous représenter, feront venues sur vous ; et qu'étant touc… | …tions que je viens de vous représenter, seront venues sur vous ; et qu'étant touc… |
| 0392 | verses[9].latin | Et abundare te facies Dominus Deus tuus in cunctis operibus m… | Et abundare te faciet Dominus Deus tuus in cunctis operibus m… |
| 0395 | commentary[2].french_commentary | …aël_ ; ^{(b)} c'est ainsi que l'ont prises Septante ; ^{(c)} ou, comme le commen… | …aël_ ; ^{(b)} c'est ainsi que l'ont pris les Septante ; ^{(c)} ou, comme le commen… |
| 0401 | verses[20].french | …t lorsqu'ils auront mangé, et qu'ils se feront rassasiés et engraissés, ils se dé… | …t lorsqu'ils auront mangé, et qu'ils se seront rassasiés et engraissés, ils se dé… |
| 0406 | commentary[2].french_commentary | …gement. Vous ne pouvez vous plaindre de la conduite envers vous. | …gement. Vous ne pouvez vous plaindre de sa conduite envers vous. |
| 0411 | commentary[1].french_commentary | …s petits, qu'en perçant le corps de la mère. Cette similitude marque parfaitement l… | …s petits, qu'en perçant le corps de la mer. Cette similitude marque parfaitement l… |
| 0413 | verses[19].french | …s'est mis en colère ; parce que ce sont les propres fils et les propres filles qui l'ont irrité. | …s'est mis en colère ; parce que ce sont ses propres fils et ses propres filles qui l'ont irrité. |
| 0422 | verses[37].latin | Et dicet : Ubi sunt dii corum in quibus habebant fiduciam ? | Et dicet : Ubi sunt dii eorum in quibus habebant fiduciam ? |
| 0424 | commentary[1].french_commentary | …verset huit, où nous lisons : _Que tous les Anges l'adorent ;_ ou, selon l'Hébreu… | …verset huit, où nous lisons : _Que tous ses Anges l'adorent ;_ ou, selon l'Hébreu… |
| 0431 | commentary[1].french_commentary | …sion du Royaume, qui avait été promis à la Tribu par Jacob : ^{(a)} _Non auferetu… | …sion du Royaume, qui avait été promis à sa Tribu par Jacob : ^{(a)} _Non auferetu… |
| 0438 | commentary[2].french_commentary | …paré Joseph à un taureau, par rapport à la beauté, continue à le lui comparer, par rapport à la force : il lui donne des cornes, mais … | …paré Joseph à un taureau, par rapport à sa beauté, continue à le lui comparer, par rapport à sa force : il lui donne des cornes, mais … |
| 0438 | commentary[3].french_commentary | …é de ce taureau, dans sa force, et dans la qualité de premier-né, Jésus-Christ, d… | …é de ce taureau, dans sa force, et dans sa qualité de premier-né, Jésus-Christ, d… |
| 0446 | verses[28].french | …l y habitera seul. L'œil de Jacob verra la terre pleine de blé et de vin ; et les… | …l y habitera seul. L'œil de Jacob verra sa terre pleine de blé et de vin ; et les… |
| 0454 | commentary[1].french_commentary | … courage, et de sa foi. Ayant rassemblé en soi les qualités de Prêtre, de Législat… | … courage, et de sa foi. Ayant rassemblé dans soi les qualités de Prêtre, de Législat… |
| 0455 | commentary[1].french_commentary | …t entrer dans la nuée, "pour lui donner la loi de vie et de science, en présence … | …t entrer dans la nuée, "pour lui donner sa loi de vie et de science, en présence … |
| 0456 | commentary[1].french_commentary | …l pas Jésus-Christ, qui par la vertu de la Croix, détruit l'empire de la mort, du… | …l pas Jésus-Christ, qui par la vertu de sa Croix, détruit l'empire de la mort, du… |
| 0457 | commentary[1].french_commentary | …on lui donne la qualité de serviteur et messager des Dieux : on lui met en main un caducée, orné de serpents : on le connaît sous l'idée de Dieu des Marchands et des voleurs, de gardien des maisons et des chemins : on lui attribue une science extraordinaire, et le don de prédire l'avenir : il est, dit-on, auteur de la Philosophie, et de l'interprétation des mystères. Ne voit-on pas dans tout cela Moïse déguisé et travesti ? Ce Législateur naquit dans l'Égypte, et sortit en quelque sorte du Nil, comme de sein de son origine, et y est exposé da… | …on lui donne la qualité de serviteur et de messager des Dieux : on lui met en main un caducée, orné de serpents : on le connaît sous l'idée de Dieu des Marchands et des voleurs, de gardien des maisons et des chemins : on lui attribue une science extraordinaire, et le don de prédire l'avenir : il est, dit-on, auteur de la Philosophie, et de l'interprétation des mystères. Ne voit-on pas dans tout cela Moïse déguisé et travesti ? Ce Législateur naquit dans l'Égypte, et sortit en quelque sorte du Nil, comme du sein de son origine, et y est exposé da… |
| 0458 | commentary[1].french_commentary | …rend avec les soixante-douze anciens de la nation, de mettre ses frères en libert… | …rend avec les soixante-douze anciens de sa nation, de mettre ses frères en libert… |

## 3a21ff997 Deuteronomy step 4: two cut notes, name accents, change log

23 fields.

| page | field | before | after |
|---|---|---|---|
| 0072 | commentary[1].french_commentary | …se y parle des guerres contre les Rois Sehon et Og, et même de la distribution du… | …se y parle des guerres contre les Rois Séhon et Og, et même de la distribution du… |
| 0085 | chapter_summary | …s depuis Cadès-barné, jusqu'au pays de Sehon. Dieu leur défend de combattre les I… | …s depuis Cadès-barné, jusqu'au pays de Séhon. Dieu leur défend de combattre les I… |
| 0092 | verses[24].latin | …entem Arnon : ecce tradidi in manu tua Sehon regem Hesebon Amorrhæum, et terram e… | …entem Arnon : ecce tradidi in manu tua Séhon regem Hesebon Amorrhæum, et terram e… |
| 0092 | verses[26].french | …sert de Cademoth des Ambassadeurs vers Sehon Roi d'Hésébon, pour lui porter des p… | …sert de Cademoth des Ambassadeurs vers Séhon Roi d'Hésébon, pour lui porter des p… |
| 0092 | verses[26].latin | …ergo nuntios de solitudine Cademoth ad Sehon regem Hesebon, verbis pacificis, dic… | …ergo nuntios de solitudine Cademoth ad Séhon regem Hesebon, verbis pacificis, dic… |
| 0093 | verses[30].latin | Noluitque Sehon Rex Hesebon dare nobis transitum : q… | Noluitque Séhon Rex Hesebon dare nobis transitum : q… |
| 0093 | verses[31].french | …dit : J'ai déjà commencé à vous livrer Sehon avec son pays ; commencez _aussi_ à … | …dit : J'ai déjà commencé à vous livrer Séhon avec son pays ; commencez _aussi_ à … |
| 0093 | verses[31].latin | …ominus ad me : Ecce coepi tibi tradere Sehon, et terram ejus ; incipe possidere e… | …ominus ad me : Ecce coepi tibi tradere Séhon, et terram ejus ; incipe possidere e… |
| 0093 | verses[32].french | Sehon marcha donc au-devant de nous avec t… | Séhon marcha donc au-devant de nous avec t… |
| 0093 | verses[32].latin | Egressusque est Sehon obviam nobis cum omni populo suo ad … | Egressusque est Séhon obviam nobis cum omni populo suo ad … |
| 0097 | commentary[4].french_commentary | Moïse, par la défaite de Sehon et d'Og, se vit maître de tout le pl… | Moïse, par la défaite de Séhon et d'Og, se vit maître de tout le pl… |
| 0097 | verses[6].latin | Et delevimus eos, sicut feceramus Sehon regi Hesebon, disperdentes omnem civ… | Et delevimus eos, sicut feceramus Séhon regi Hesebon, disperdentes omnem civ… |
| 0105 | commentary[1].french_commentary | …t-Phegor était une ville du royaume de Sehon, laquelle fut donnée à la tribu de Ruben. Il y avait apparemment là un temple du dieu Phegor, adoré par les Moabites. Je pense que cette ville était au pied de Phasga, sur les frontières du royaume de Sehon, et que ce que Moïse vient de dire d… | …t-Phegor était une ville du royaume de Séhon, laquelle fut donnée à la tribu de Ruben. Il y avait apparemment là un temple du dieu Phegor, adoré par les Moabites. Je pense que cette ville était au pied de Phasga, sur les frontières du royaume de Séhon, et que ce que Moïse vient de dire d… |
| 0109 | footnotes[(b)].text | …tés livre 3 chapitre 4. δύο πλάκας… ἐχού- | …tés livre 3 chapitre 4. δύο πλάκας… ἐχούσας τοὺς δέκα λόγους, ἐν ἑκατέρᾳ πέντε. |
| 0119 | commentary[1].french_commentary | … le Temple de Phogor, dans la terre de Sehon Roi des Amorrhéens, qui régnait à Hé… | … le Temple de Phogor, dans la terre de Séhon Roi des Amorrhéens, qui régnait à Hé… |
| 0199 | commentary[2].french_commentary | …ersonnes raisonnables. Cependant les Rabins, et après eux un nombre d'Interprète… | …ersonnes raisonnables. Cependant les Rabbins, et après eux un nombre d'Interprète… |
| 0212 | commentary[1].french_commentary | …ais non pas dans les simples contrats. Menochius soutient, que le privilège de la… | …ais non pas dans les simples contrats. Ménochius soutient, que le privilège de la… |
| 0265 | commentary[2].french_commentary | …qu'on avait conquis sur les Rois Og et Sehon, comme on l'a vu ci-devant, ^{(a)} i… | …qu'on avait conquis sur les Rois Og et Séhon, comme on l'a vu ci-devant, ^{(a)} i… |
| 0322 | footnotes[(b)].text | …ροσαγορεύσεις εἰρηνικὰ αὐτοῖς, καὶ συμφέ- | …ροσαγορεύσεις εἰρηνικὰ αὐτοῖς, καὶ συμφέροντα αὐτοῖς. |
| 0396 | verses[4].french | …raitera ces peuples, comme il a traité Sehon et Og Rois des Amorrhéens avec tout … | …raitera ces peuples, comme il a traité Séhon et Og Rois des Amorrhéens avec tout … |
| 0396 | verses[4].latin | Facietque Dominus eis sicut fecit Sehon et Og Regibus Amorrhæorum, et terræ … | Facietque Dominus eis sicut fecit Séhon et Og Regibus Amorrhæorum, et terræ … |
| 0441 | commentary[3].french_commentary | … vu le pays conquis sur les Rois Og et Sehon, le demandèrent et l'obtinrent de Mo… | … vu le pays conquis sur les Rois Og et Séhon, le demandèrent et l'obtinrent de Mo… |
| 0448 | commentary[1].french_commentary | … dans le pays qui avait été occupé par Sehon Roi des Amorréens. Le sommet de Phas… | … dans le pays qui avait été occupé par Séhon Roi des Amorréens. Le sommet de Phas… |

## 086e4facf Deuteronomy step 4: B candidates read on the print

81 fields.

| page | field | before | after |
|---|---|---|---|
| 0086 | commentary[2].french_commentary | … montagnes de l'Arabie Pétrée ; ils revinrent enfin d'Asiongaber vers Cadès, du Se… | … montagnes de l'Arabie Pétrée ; ils reviennent enfin d'Asiongaber vers Cadès, du Se… |
| 0096 | commentary[1].french_commentary | …it traduit par une mesure. Les Paraphrases Onkélos, et Jonathan, l'ont apparemme… | …it traduit par une mesure. Les Paraphrastes Onkélos, et Jonathan, l'ont apparemme… |
| 0113 | commentary[2].french_commentary | …t renfermés dans le mot Hébreu, _Noschantem_, qui signifie, _si vous vieillissez… | …t renfermés dans le mot Hébreu, _Noschanetem_, qui signifie, _si vous vieillissez… |
| 0128 | commentary[2].french_commentary | …{(c)} _Nullum a se rivulum extra se ducis patitur, cujus derivatione minuatur._ E… | …{(c)} _Nullum a se rivulum extra se duci patitur, cujus derivatione minuatur._ E… |
| 0128 | verses[3].french | …faite de vous donner une terre, où coulent dient des ruisseaux de lait et de miel. | …faite de vous donner une terre, où couleraient des ruisseaux de lait et de miel. |
| 0136 | commentary[1].french_commentary | …la seule protection, comme celles des Asinonéens avec les Romains et les Spartiate… | …la seule protection, comme celles des Asmonéens avec les Romains et les Spartiate… |
| 0152 | commentary[3].french_commentary | …nus à leurs pères : ^{(d)} _Novi recenterque venerunt, quos non coluerunt patres … | …nus à leurs pères : ^{(d)} _Novi recentesque venerunt, quos non coluerunt patres … |
| 0156 | verses[16].french | …onte, et que vous aviez abandonné sitôt la voie, qu'il vous avait montrée ; | …onte, et que vous aviez abandonné sitôt sa voie, qu'il vous avait montrée ; |
| 0158 | verses[21].latin | … id est, vitulum, arripiens, igne combusti, et in frusta comminuens, omninoque in… | … id est, vitulum, arripiens, igne combussi, et in frusta comminuens, omninoque in… |
| 0190 | commentary[1].french_commentary | …ui avait fait le vœu. Mais lorsqu'on voulait seulement de faire des sacrifices pa… | …ui avait fait le vœu. Mais lorsqu'on vouait seulement de faire des sacrifices pa… |
| 0203 | commentary[1].french_commentary | …ant des mêmes Arabes, dit qu'ils se coupaient les cheveux par devant ; et Théodore… | …ant des mêmes Arabes, dit qu'ils se coupent les cheveux par devant ; et Théodore… |
| 0205 | commentary[2].french_commentary | …e cet animal. _Et Getulus Oryx hebeti lantissima cœna._ Horus l'Égyptien, dans se… | …e cet animal. _Et Getulus Oryx hebeti lautissima cœna._ Horus l'Égyptien, dans se… |
| 0205 | commentary[3].french_commentary | …'il se trouve dans l'Abyssinie. Il a, disent, la tête et le col comme un Chameau, et… | …'il se trouve dans l'Abyssinie. Il a, dit-on, la tête et le col comme un Chameau, et… |
| 0210 | commentary[1].french_commentary | …dans le même chapitre, de la troisième dîme qu'il prétend qu'on offrait tous les … | …dans le même chapitre, de la troisième décime qu'il prétend qu'on offrait tous les … |
| 0210 | commentary[2].french_translation | …is ans vous séparerez encore une autre dîme. | …is ans vous séparerez encore une autre décime. |
| 0211 | commentary[1].french_commentary | …nnée sabbatique, on portait la seconde dîme au Temple, pour y faire des festins ;… | …nnée sabbatique, on portait la seconde décime au Temple, pour y faire des festins ;… |
| 0213 | commentary[2].french_commentary | …urs des pauvres dans le pays ? _Non deerant pauperes in terra habitationis vestræ… | …urs des pauvres dans le pays ? _Non deerunt pauperes in terra habitationis vestræ… |
| 0226 | commentary[1].french_commentary | …bileté et leur grand usage dans leur procession ; la vaste étendue du parvis, la … | …bileté et leur grand usage dans leur profession ; la vaste étendue du parvis, la … |
| 0232 | commentary[1].french_commentary | …ulla pietate movetur ;_ _Nec generi native cavet. Clementia cunctis_ _In similes… | …ulla pietate movetur ;_ _Nec generi natisve cavet. Clementia cunctis_ _In similes… |
| 0233 | verses[19].latin | Nec in alteram partem declines. Non accipies personam, nec munera ; qu… | Nec in alteram partem declinent. Non accipies personam, nec munera ; qu… |
| 0234 | commentary[1].french_commentary | que, de vanité, il fouille la pureté de cette vertu. Pour le… | que, de vanité, il souille la pureté de cette vertu. Pour le… |
| 0236 | verses[4].french | …de la vérité de ce rapport, vous reconnaîtrez que la chose est véritable, et que ce… | …de la vérité de ce rapport, vous reconnaissez que la chose est véritable, et que ce… |
| 0237 | commentary[2].latin_quote | MANUS TESTIUM PRIMA INTERFICIENT EUM. | MANUS TESTIUM PRIMA INTERFICIET EUM. |
| 0253 | commentary[2].french_commentary | …ils ne doivent régulièrement prier que débour. Le Texte Samaritain, et les Septante, … | …ils ne doivent régulièrement prier que debout. Le Texte Samaritain, et les Septante, … |
| 0255 | commentary[2].french_translation | Qui prétend purifier son fils ou sa fille, en les f… | Qui prétende purifier son fils ou sa fille, en les f… |
| 0257 | commentary[1].french_commentary | …hrysostome, ^{(b)} qui se pratiquait en faisant passer par-dessus des feux allumés ; superstit… | …hrysostome, ^{(b)} qui se pratiquait en sautant par-dessus des feux allumés ; superstit… |
| 0257 | commentary[2].latin_quote | AUT QUI ARIOLOS SCISCITEIUR. | AUT QUI ARIOLOS SCISCITETUR. |
| 0257 | commentary[5].french_commentary | Les Septante : ^{(m)} _Un empoisonner,_ ou un homme qui emploie les maléfice… | Les Septante : ^{(m)} _Un empoisonneur,_ ou un homme qui emploie les maléfice… |
| 0259 | verses[14].latin | Gentes istæ, quarum possidebis terram, augures et divinos audiunt : t… | Gentes istæ, quarum possidebitis terram, augures et divinos audiunt : t… |
| 0262 | commentary[1].french_commentary | … que ce ne soit à dessein, que l'Écritur s'est servie du singulier dans cet endr… | … que ce ne soit à dessein, que l'Écriture s'est servie du singulier dans cet endr… |
| 0270 | commentary[1].french_commentary | …ronnes. _Nam veneror seu stipes habet desossus in agro,_ _Seu vetus in triviis fl… | …ronnes. _Nam veneror seu stipes habet defossus in agro,_ _Seu vetus in triviis fl… |
| 0272 | commentary[1].french_commentary | …s, de peur qu'ils ne nous nuisent. _Cùm servicos noxios præcidi curabo_, dit Sénèque, ^{(b)} _e… | …s, de peur qu'ils ne nous nuisent. _Cùm cervices noxio præcidi curabo_, dit Sénèque, ^{(b)} _e… |
| 0274 | commentary[3].french_commentary | …vraie signification de l'Hébreu _Soterims_. L'Hébreu porte simplement : ^{(c)} _Q… | …vraie signification de l'Hébreu _Soterim_. L'Hébreu porte simplement : ^{(c)} _Q… |
| 0277 | commentary[1].french_commentary | …aux mariés ne payaient ni tribut, ni impôt, et ne faisaient aucune garde pendant l… | …aux mariés ne payaient ni tribut, ni imposition, et ne faisaient aucune garde pendant l… |
| 0278 | commentary[2].french_commentary | …ix aux premiers, et qu'au cas qu'ils s'obstinent à faire la guerre, on mette à mort tous les mâles qu'on prendra dans leur pays ; mais qu'on réserve tout le butin, les femmes, et les enfants. Mais pour les Cananéens, il ne dit pas un mot qui insinue qu'il prétende, qu'on leur offre la paix. Il dit qu'on leur fera une guerre sanglante ; qu'on fera mourir tout ce qui a vie ; femmes, enfants, bestiaux. Il défend de faire alliance avec eux, ^{(c)} d'épouser de leurs filles ; enfin peut-on rien de plus clair que ce qu'on lit ici au verset 15. Après avoir dit qu'on offrira la paix aux villes qu'on voudra assiéger, et après avoir prescrit la manière dont on usera envers elles, Moïse conclut ainsi : _C'est ainsi que vous userez envers toutes les villes qui sont fot éloignées de vous, et qui ne sont pas … | …ix aux premiers, et qu'au cas qu'ils s'opiniâtrent à faire la guerre, on mette à mort tous les mâles qu'on prendra dans leur pays ; mais qu'on réserve tout le butin, les femmes, et les enfants. Mais pour les Cananéens, il ne dit pas un mot qui insinue qu'il prétende, qu'on leur offre la paix. Il dit qu'on leur fera une guerre sanglante ; qu'on fera mourir tout ce qui a vie ; femmes, enfants, bestiaux. Il défend de faire alliance avec eux, ^{(c)} d'épouser de leurs filles ; enfin peut-on rien de plus clair que ce qu'on lit ici au verset 15. Après avoir dit qu'on offrira la paix aux villes qu'on voudra assiéger, et après avoir prescrit la manière dont on usera envers elles, Moïse conclut ainsi : _C'est ainsi que vous userez envers toutes les villes qui sont fort éloignées de vous, et qui ne sont pas … |
| 0287 | commentary[2].french_commentary | …nt ridiculement les Rabbins. On ne mesurerait que quand il y avait difficulté sur … | …nt ridiculement les Rabbins. On ne mesurait que quand il y avait difficulté sur … |
| 0288 | verses[5].latin | …os elegerit Dominus Deus tuus ut ministrarent ei, et benedicant in nomine ejus, et… | …os elegerit Dominus Deus tuus ut ministrent ei, et benedicant in nomine ejus, et… |
| 0294 | verses[13].latin | …eponet vestem, in qua capta est : sedénse in domo tua, flebit patrem et matrem s… | …eponet vestem, in qua capta est : sedénsque in domo tua, flebit patrem et matrem s… |
| 0297 | commentary[1].french_commentary | …t article ; les dettes actives du père, bien qu'hypothéquées, ne sont point comprises… | …t article ; les dettes actives du père, quoiqu'hypothéquées, ne sont point comprises… |
| 0299 | commentary[1].french_commentary | …mpée^{(d)} voulait, qu'après les avoir fouettés avec des verges hérissées de pointes,… | …mpée^{(d)} voulait, qu'après les avoir fustigés avec des verges hérissées de pointes,… |
| 0301 | commentary[1].french_commentary | …endu_. Symmaque, ^{(b)} et l'Arabe : _Enserrez-le le jour même, parce qu'il a blasphémé contre le Seigneur_. D'autres l'expliquent du genre de mort, du supplice lui-même, qui est une chose abominable, et qu'on ne peut assez détester. Qu'on enterre ce cadavre le même jour, parce que ce genre de supplice est en abomination devant Dieu ; c'est une mort honreuse, infâme. Que celui qui l'a souffert… | …endu_. Symmaque, ^{(b)} et l'Arabe : _Enterrez-le le jour même, parce qu'il a blasphémé contre le Seigneur_. D'autres l'expliquent du genre de mort, du supplice lui-même, qui est une chose abominable, et qu'on ne peut assez détester. Qu'on enterre ce cadavre le même jour, parce que ce genre de supplice est en abomination devant Dieu ; c'est une mort honteuse, infâme. Que celui qui l'a souffert… |
| 0307 | commentary[2].french_commentary | …(d)} _prendre ou tuer la mère avec ses eenfants_, marque une cruauté barbare. Gui… | …(d)} _prendre ou tuer la mère avec ses enfants_, marque une cruauté barbare. Gui… |
| 0316 | commentary[1].french_commentary | …voulait bien l'épouser, et que cela se fût avec l'agrément du père, il n'y avait … | …voulait bien l'épouser, et que cela se fît avec l'agrément du père, il n'y avait … |
| 0320 | commentary[2].french_commentary | …h et sa famille, de Sodome ; et quoi qu'Israël avait reçu ordre du Seigneur de l… | …h et sa famille, de Sodome ; et quoi qu'ils sussent qu'Israël avait reçu ordre du Seigneur de l… |
| 0328 | commentary[1].french_commentary | …saient une religion des crimes les plus infâmes, et qui offraient à des Divinités, ou… | …saient une religion des crimes les plus sales, et qui offraient à des Divinités, ou… |
| 0330 | commentary[2].french_commentary | …ure inferuntur arma, huic legitimè indicuntur usuræ… Ab hoc usuram exige, quem no… | …ure inferuntur arma, huic legitimè indicantur usuræ… Ab hoc usuram exige, quem no… |
| 0341 | commentary[2].french_commentary | …la forme et la grandeur du fouet du Lictor ; mais tout cela n'est d'aucune autori… | …la forme et la grandeur du fouet du Licteur ; mais tout cela n'est d'aucune autori… |
| 0343 | commentary[1].french_commentary | … et que les Ministres de l'Évangile tiraient de ceux qu'ils instruisaient, les se… | … et que les Ministres de l'Évangile tirassent de ceux qu'ils instruisaient, les se… |
| 0344 | commentary[2].french_commentary | …'il n'était pas nécessaire que cela se fût ainsi, par l'exemple de Ruth, ^{(g)} q… | …'il n'était pas nécessaire que cela se fît ainsi, par l'exemple de Ruth, ^{(g)} q… |
| 0345 | commentary[2].french_commentary | …eux témoins. La veuve et son beau-frère paraissaient tous deux à jeun. La femme était interrogée, s'il y avait trois mois que son mari était mort ; on lui prescrivait ce terme avant son mariage, afin qu'on pût connaître si elle n'était point enceinte de son mari défunt. Les Juges demandaient ensuite au frère, s'il ne voulait pas épouser sa belle-sœur ? S'il répondait qu'il ne le voulait pas ; la femme prononçait ces paroles : _Le frère de mon mari ne veut pas susciter dans Israël le nom de son frère, ni me prendre pour sa femme._ Dans le même temps elle lui ôtait le soulier du pied droit, et crachait à terre devant lui, de telle sorte, que les Juges le pussent voir ; et elle disait : _C'est ainsi que sera traité celui qui ne veut pas établir la maison de son frère._ Aussitôt les Juges, et toute l'assemblée, s'écriaient par trois fois : _Son soulier est déchaussé._ On dressait ensuite un acte par écrit, que l'on appelait l'acte du soulier déchaussé ; en voici la formule, telle qu'on la trouve dans la Guémarra de Jérusalem ; elle est plus courte que… | …eux témoins. La veuve et son beau-frère comparaissaient tous deux à jeun. La femme était interrogée, s'il y avait trois mois que son mari était mort ; on lui prescrivait ce terme avant son mariage, afin qu'on pût connaître si elle n'était point enceinte de son mari défunt. Les Juges demandaient ensuite au frère, s'il ne voulait pas épouser sa belle-sœur ? S'il répondait qu'il ne le voulait pas ; la femme prononçait ces paroles : _Le frère de mon mari ne veut pas susciter dans Israël le nom de son frère, ni me prendre pour sa femme._ Dans le même temps elle lui ôtait le soulier du pied droit, et crachait à terre devant lui, de telle sorte, que les Juges le pussent voir ; et elle disait : _C'est ainsi que sera traité celui qui ne veut pas établir la maison de son frère._ Aussitôt les Juges, et toute l'assemblée, s'écriaient par trois fois : _Son soulier est déchaussé._ On dressait ensuite un acte par écrit, que l'on appelait l'acte du soulier déchaussé ; en voici la formule, telle qu'on la trouve dans la Gémarre de Jérusalem ; elle est plus courte que… |
| 0351 | commentary[3].french_commentary | … vingt ans dans la Mésopotamie, comprised dans l'Écriture sous le nom de Syrie, o… | … vingt ans dans la Mésopotamie, comprise dans l'Écriture sous le nom de Syrie, o… |
| 0358 | commentary[3].french_commentary | …u à la lettre : ^{(d)} _De pierres d'integritex ;_ de pierres entières, brutes, auxquel… | …u à la lettre : ^{(d)} _De pierres d'intégrités ;_ de pierres entières, brutes, auxquel… |
| 0368 | commentary[3].french_commentary | …pulture aux Morts. ^{(d)} _Non enim patimur figuram et figmentum Dei, feris ac v… | …pulture aux Morts. ^{(d)} _Non enim patiemur figuram et figmentum Dei, feris ac v… |
| 0374 | verses[52].french | …tendue_ de votre pays. Vous demeurerez affligé dans toutes les villes du pays que le… | …tendue_ de votre pays. Vous demeurerez assiégé dans toutes les villes du pays que le… |
| 0382 | verses[7].french | Lorsque vous êtes venus en ce lieu, Sihon Roi d'Hesebon, et Og Roi de Basan on… | Lorsque vous êtes venus en ce lieu, Séhon Roi d'Hesebon, et Og Roi de Basan on… |
| 0382 | verses[8].french | …ris leur pays, et nous l'avons donné à Roben, à Gad, et à la moitié de la Tribu d… | …ris leur pays, et nous l'avons donné à Ruben, à Gad, et à la moitié de la Tribu d… |
| 0386 | verses[20].latin | Et Dominus non ignoscet ei : sed tunc quam maxime furor ejus f… | Et Dominus non ignoscat ei : sed tunc quam maxime furor ejus f… |
| 0390 | commentary[1].french_commentary | …disent-ils, Israël ne fut pas dispersé dse la manière qui est marquée ici, _jusqu… | …disent-ils, Israël ne fut pas dispersé de la manière qui est marquée ici, _jusqu… |
| 0391 | verses[5].latin | … et benedicens tibi, majoris numeri te efficiet, quam fuerunt patres tui. | … et benedicens tibi, majoris numeri te esse faciet, quam fuerunt patres tui. |
| 0394 | verses[16].latin | …que judicia : et vivas, atque multipliceris te, benedicatque tibi in terra, ad quam… | …que judicia : et vivas, atque multiplicet te, benedicatque tibi in terra, ad quam… |
| 0396 | commentary[2].french_commentary | … le peuple dans la terre promise : _Præstertim cum Dominus dixerit : Principaleme… | … le peuple dans la terre promise : _Præsertim cum Dominus dixerit : Principaleme… |
| 0396 | verses[6].french | …ez point saisir de frayeur en les voyants ; parce que le Seigneur votre Dieu est … | …ez point saisir de frayeur en les voyant ; parce que le Seigneur votre Dieu est … |
| 0398 | commentary[1].french_commentary | … mains des Prêtres, afin qu'ils instruisent le peuple. _Les lèvres du Prêtre son… | … mains des Prêtres, afin qu'ils instruisissent le peuple. _Les lèvres du Prêtre son… |
| 0401 | commentary[3].french_commentary | …, s'ils manquaient à leur devoir. Ils posteront avec eux le titre de leur condamn… | …, s'ils manquaient à leur devoir. Ils porteront avec eux le titre de leur condamn… |
| 0405 | commentary[1].french_commentary | …e une pluie : ^{(e)} _Tanquam imbres mitiet eloquia sapientiæ suæ._ Plusieurs Exe… | …e une pluie : ^{(e)} _Tanquam imbres mittet eloquia sapientiæ suæ._ Plusieurs Exe… |
| 0407 | commentary[1].french_commentary | …eur souillure est dans cette race perverse et trompeuse_. Ou pour parler d'une ma… | …eur souillure est dans cette race pervertie et trompeuse_. Ou pour parler d'une ma… |
| 0412 | commentary[6].french_commentary | Le Texte Hébreu porte : ^{(f)} _Ischaron s'est engraissé._ On croit que ce te… | Le Texte Hébreu porte : ^{(f)} _Ischuron s'est engraissé._ On croit que ce te… |
| 0413 | commentary[1].french_commentary | …-aimé_. On trouve le même terme, d'_Ischaron_, au chapitre suivant, ^{(a)} et dan… | …-aimé_. On trouve le même terme, d'_Ischuron_, au chapitre suivant, ^{(a)} et dan… |
| 0415 | commentary[2].french_commentary | …Moïse semble faire allusion à celui qui combattit sur les villes de Sodome et de Gomorrhe… | …Moïse semble faire allusion à celui qui tomba sur les villes de Sodome et de Gomorrhe… |
| 0416 | commentary[3].french_commentary | …eigneur, qui a fait tout cela_. ^{(d)} Come expression marque l'insolence, l'orgue… | …eigneur, qui a fait tout cela_. ^{(d)} Cette expression marque l'insolence, l'orgue… |
| 0430 | commentary[1].french_commentary | …iverses raisons, ou plutôt diverses conjonctures. Quelques-uns croient, que ses bé… | …iverses raisons, ou plutôt diverses conjectures. Quelques-uns croient, que ses bé… |
| 0430 | commentary[3].latin_quote | ET AD POPULUM SUUM INTRODUCE EUM. | ET AD POPULUM SUUM INTRODUC EUM. |
| 0432 | commentary[1].french_commentary | …intérêts de sa gloire, contre les murmureurs. Les Eaux de Contradiction ^{(b)} n… | …intérêts de sa gloire, contre les murmurateurs. Les Eaux de Contradiction ^{(b)} n… |
| 0436 | commentary[2].french_commentary | …éloignés de Dieu ; _qu'elles étaient mensongères_, c'est la phrase des Hébreux, pour m… | …éloignés de Dieu ; _qu'elles étaient menteuses_, c'est la phrase des Hébreux, pour m… |
| 0440 | commentary[2].french_commentary | …erre, vient apparemment de l'Hébreu, _chol_, qui signifie, du sable. | …erre, vient apparemment de l'Hébreu, _chul_, qui signifie, du sable. |
| 0441 | commentary[1].french_commentary | …ictimes de justice ; parce que vous sucez les richesses de la mer, et vous jouir… | …ictimes de justice ; parce que vous sucerez les richesses de la mer, et vous jouir… |
| 0441 | commentary[2].french_commentary | … fils de Ruben et de Gad firent aux Agarènes, et les avantages qu'ils remportèrent … | … fils de Ruben et de Gad firent aux Agaréens, et les avantages qu'ils remportèrent … |
| 0444 | commentary[1].french_commentary | …s clous d'or sous leurs souliers : _Magnæ ex parte aureos clavos crepidis subject… | …s clous d'or sous leurs souliers : _Magna ex parte aureos clavos crepidis subject… |
| 0445 | commentary[2].french_commentary | L'Hébreu : _Le Dieu d'Ischurun ; celui qui va sur les Cieux, comme sur son chariot, etc._ Ou, le Seigneur, qui est votre Dieu, et qui vient du haut du Ciel pour vous secourir, etc. On a déjà vu qu'Ischurun est un diminutif d'Israël ; et dans l'… | L'Hébreu : _Le Dieu d'Ischuron ; celui qui va sur les Cieux, comme sur son chariot, etc._ Ou, le Seigneur, qui est votre Dieu, et qui vient du haut du Ciel pour vous secourir, etc. On a déjà vu qu'Ischuron est un diminutif d'Israël ; et dans l'… |
| 0452 | commentary[1].french_commentary | … lieu du tombeau de Moïse, qui en déroba la vue aux yeux des mortels, et qui dev… | … lieu du tombeau de Moïse, qui en dérobait la vue aux yeux des mortels, et qui dev… |
| 0458 | commentary[1].french_commentary | …ns ont donné à Moïse jusqu'au nom d'Hermès, ou de Mercure, et ont prétendu que la ville d'Hermopolis tirait son nom de lui. Josèphe assure, qu'ils en parlent comme d'un homme divin et merveilleux. L'histoire de Typhon ne nous fournit guère moins de rapports et de convenances avec Moïse ; que celle de Mercure. Typhon frère d'Osiris, roi d'Égypte, conspire contre le prince son frère, avec soixante-douze conjurés. Aidé de la reine d'Éthiopie, après divers maux faits aux Égyptiens, il trouve moyen de s'enfuir avec elle ; il se retire, monté sur un âne ; et après avoir marché sept jours, ils arrivent en lieu de sûreté. Moïse, fils adoptif de la fille du roi d'Égypte, entreprend avec les soixante-douze anciens de sa nation, de mettre ses frères en liberté, et de les tirer de la servitude, où ils étaient sous le roi d'Égypte : il vient dans ce pays, accompagné de Séphora sa femme, nommée Éthiopienne dans l'Écriture, et fille du prêtre, ou du prince de Madian ; et il y vient avec un âne, comme le marque l'Écriture. Il établit la loi du Sabbat, ou du repos du septième jour ; et il fait cette ordonnance dans le désert, dans un lieu d'assurance, et n'ayant plus rien à craindre de la part des Égyptiens. Typhon était d'une taille avantageuse, et avait les cheveux roux : Artapan, dans Eusèbe,^{(a)} nous dépeint Moïse comme un homme grand, roux, portant de longs cheveux blancs, et une longue barbe, et avec un air plein de majesté. Typhon fut père de Jérusalem et de _Judéens :_ Moïse fut le chef des Israélites, d… | …ns ont donné à Moïse jusqu'au nom d'Hermen, ou de Mercure, et ont prétendu que la ville d'Herménopolis tirait son nom de lui. Josèphe assure, qu'ils en parlent comme d'un homme divin et merveilleux. L'histoire de Typhon ne nous fournit guère moins de rapports et de convenances avec Moïse ; que celle de Mercure. Typhon frère d'Osiris, roi d'Égypte, conspire contre le prince son frère, avec soixante-douze conjurés. Aidé de la reine d'Éthiopie, après divers maux faits aux Égyptiens, il trouve moyen de s'enfuir avec elle ; il se retire, monté sur un âne ; et après avoir marché sept jours, ils arrivent en lieu de sûreté. Moïse, fils adoptif de la fille du roi d'Égypte, entreprend avec les soixante-douze anciens de sa nation, de mettre ses frères en liberté, et de les tirer de la servitude, où ils étaient sous le roi d'Égypte : il vient dans ce pays, accompagné de Séphora sa femme, nommée Éthiopienne dans l'Écriture, et fille du prêtre, ou du prince de Madian ; et il y vient avec un âne, comme le marque l'Écriture. Il établit la loi du Sabbat, ou du repos du septième jour ; et il fait cette ordonnance dans le désert, dans un lieu d'assurance, et n'ayant plus rien à craindre de la part des Égyptiens. Typhon était d'une taille avantageuse, et avait les cheveux roux : Artapan, dans Eusèbe,^{(a)} nous dépeint Moïse comme un homme grand, roux, portant de longs cheveux blancs, et une longue barbe, et avec un air plein de majesté. Typhon fut père de Jérusalem et de _Judæus :_ Moïse fut le chef des Israélites, d… |

## 5003d3ce1 Deuteronomy step 5: italics

40 fields.

| page | field | before | after |
|---|---|---|---|
| 0073 | commentary[1].french_commentary | …us serons d'un autre côté_ : (l'Hébreu, _d'un autre Heber_). Où l'on voit que ce terme _Heber_, ne… | …us serons d'un autre côté_ : (l'Hébreu, d'un autre Heber). Où l'on voit que ce terme _Heber_, ne… |
| 0075 | commentary[4].french_commentary | …d'Adraa, il dit qu'elle est au dessus d'Astarot-Carnaïm. Tout cela joint ensemble, nous fait croire qu'Astarot, est la même qu'Astarot-Carnaïm. Les Rabbins enseignent, qu'Astarot son… | …d'Adraa, il dit qu'elle est au dessus d'_Astarot-Carnaïm_. Tout cela joint ensemble, nous fait croire qu'Astarot, est la même qu'_Astarot-Carnaïm_. Les Rabbins enseignent, qu'Astarot son… |
| 0079 | verses[17].french | …it, parce que c'est le jugement de Dieu que vous exercez. Si vous trouvez quelque chose … | …it, parce que c'est le jugement de Dieu _que vous_ exercez. Si vous trouvez quelque chose … |
| 0082 | verses[38].french | …a lui qui partagera la terre par sort à tout Israël. | …a lui qui partagera la terre par sort à _tout_ Israël. |
| 0086 | commentary[2].french_commentary | …r dans le pays de Canaan par la route d'Atarim, ou des espions ; d'où ayant été repous… | …r dans le pays de Canaan par la route d'_Atarim_, ou des espions ; d'où ayant été repous… |
| 0098 | commentary[1].french_commentary | …Baal-hermon_, _Sanir_, et la montagne d'Hermon, sont les noms de trois coteaux différe… | …Baal-hermon_, _Sanir_, et la montagne d'_Hermon_, sont les noms de trois coteaux différe… |
| 0103 | verses[22].french | Ne les craignez donc point, car le Seigneur votre Dieu comba… | Ne les craignez _donc_ point, car le Seigneur votre Dieu comba… |
| 0131 | verses[13].french | … vous ne servirez que lui seul, et vous ne jurerez que par son nom. | … vous ne servirez que lui seul, et vous _ne_ jurerez _que_ par son nom. |
| 0145 | verses[4].french | Voici la quarantième année que vous êtes en chemin, et cependant les habits dont vous étie… | Voici la quarantième année _que vous êtes en chemin_, et cependant les habits dont vous étie… |
| 0147 | commentary[1].french_commentary | … : _Votre pied n'a point pétri_, ^{(d)} _n'a point marché dans la boue, n'a point été fatigué à broyer la terre, à marcher nu pied._ Cette métaphore était sensible aux Hébr… | … : _Votre pied n'a point pétri_, ^{(d)} n'a point marché dans la boue, n'a point été fatigué à broyer la terre, à marcher nu pied. Cette métaphore était sensible aux Hébr… |
| 0160 | verses[26].french | Et je lui dis dans ma prière : Seigneur mon Dieu, ne perdez point votre peuple et v… | Et je lui dis dans ma prière : Seigneur _mon_ Dieu, ne perdez point votre peuple et v… |
| 0171 | verses[5].french | Souvenez-vous aussi de tout ce qu'il a fait à votre é… | _Souvenez-vous_ aussi de tout ce qu'il a fait à votre é… |
| 0176 | verses[19].french | … vos enfants, afin qu'ils les méditent, occupez-vous-en lorsque vous êtes assis en votre maison… | … vos enfants, afin qu'ils les méditent, _occupez-vous-en_ lorsque vous êtes assis en votre maison… |
| 0182 | verses[3].french | Détruisez leurs bois profanes, réduisez en poudre leurs idoles, et ef… | Détruisez leurs bois _profanes_, réduisez en poudre leurs idoles, et ef… |
| 0202 | commentary[2].french_commentary | …ême terme de l'original, se prend pour, _se couper, se faire des incisions_, soit dans le deuil, ^{(g)} soit dans d… | …ême terme de l'original, se prend pour, se couper, se faire des incisions, soit dans le deuil, ^{(g)} soit dans d… |
| 0210 | commentary[2].french_commentary | L'Hébreu à la lettre : ^{(b)} À la fin de trois ans, etc. Ce qui est expliqué par quelques-… | L'Hébreu à la lettre : ^{(b)} _À la fin de trois ans_, etc. Ce qui est expliqué par quelques-… |
| 0211 | commentary[2].french_commentary | … septième année, vous ferez la rémission, ou le renvoi, ou la remise ; ou, Après sept ans, vous quitterez vos dettes ; ou, vous mettrez vos champs, votre te… | … septième année, vous ferez la rémission_, ou le renvoi, ou la remise ; ou, _Après sept ans, vous quitterez vos dettes_ ; ou, vous mettrez vos champs, votre te… |
| 0293 | commentary[1].french_commentary | …ses ongles, se prend naturellement pour _se les couper_ ; de même que faire sa barbe, faire ses… | …ses ongles, se prend naturellement pour se les couper ; de même que faire sa barbe, faire ses… |
| 0324 | verses[14].french | …nsi vous aurez soin que votre camp soit pur et saint, et qu'il n'y paraisse rien qu… | …nsi vous aurez soin que votre camp soit _pur_ et saint, et qu'il n'y paraisse rien qu… |
| 0355 | commentary[1].french_commentary | de ce Dieu impur et souillé, d'Osiris, ou d'_Adonis_, qu'il appelle ainsi par… | de ce Dieu impur et souillé, d'_Osiris_, ou d'_Adonis_, qu'il appelle ainsi par… |
| 0359 | commentary[2].french_commentary | … se tournant ensuite vers la montagne d'Hébal, criaient à haute voix : _Maudit soit c… | … se tournant ensuite vers la montagne d'_Hébal_, criaient à haute voix : _Maudit soit c… |
| 0365 | verses[13].french | Le Seigneur vous mettra toujours à la tête _des peuples_, et non derrièr… | Le Seigneur vous mettra _toujours_ à la tête _des peuples_, et non derrièr… |
| 0380 | verses[4].french | …nt donné jusqu'aujourd'hui, un cœur qui eût de l'intelligence, des yeux qui pussent voir, et des orei… | …nt donné jusqu'aujourd'hui, un cœur qui _eût de l'intelligence_, des yeux qui pussent voir, et des orei… |
| 0384 | commentary[1].french_commentary | … _Leurs abominations et leurs ordures_, le bois et la pierre. On a ajouté _leurs idoles_, par forme … | … _Leurs abominations et leurs ordures_, _le bois et la pierre_. On a ajouté _leurs idoles_, par forme … |
| 0391 | verses[5].french | …s auront possédé, et vous le posséderez de nouveau : et la bénédiction qu'il répandra sur vo… | …s auront possédé, et vous le posséderez _de nouveau :_ et la bénédiction qu'il répandra sur vo… |
| 0398 | verses[11].french | … Loi devant tout Israël, qui l'écoutera attentivement, | … Loi devant tout Israël, qui l'écoutera _attentivement_, |
| 0399 | verses[14].french | …; faites venir Josué, et présentez-vous tous deux au Tabernacle du témoignage, afin que j… | …; faites venir Josué, et présentez-vous _tous deux_ au Tabernacle du témoignage, afin que j… |
| 0408 | verses[8].french | …nombre des enfants d'Israël qu'il avait en vue. | …nombre des enfants d'Israël qu'il avait _en vue_. |
| 0409 | verses[9].french | Et il a choisi son peuple pour être particulièrement à… | Et il a _choisi_ son peuple pour être particulièrement à… |
| 0412 | verses[15].french | Ce peuple si aimé de Dieu, s'étant plongé dans la bonne chère, s'… | _Ce peuple_ si aimé _de Dieu_, s'étant plongé dans la bonne chère, s'… |
| 0412 | verses[16].french | _Ces rebelles_ l'ont irrité en adorant des dieux étrangers ; ils ont attiré sa… | _Ces rebelles_ l'ont irrité en _adorant_ des dieux étrangers ; ils ont attiré sa… |
| 0413 | verses[19].french | …t mis en colère ; parce que ce sont ses propres fils et ses propres filles qui l'ont ir… | …t mis en colère ; parce que ce sont ses _propres_ fils et ses propres filles qui l'ont ir… |
| 0414 | verses[20].french | …mon visage, et je considérerai leur fin malheureuse ; car ce peuple est une race corrompue,… | …mon visage, et je considérerai leur fin _malheureuse_ ; car ce peuple est une race corrompue,… |
| 0414 | verses[21].french | …'ont voulu comme piquer de jalousie, en adorant ceux qui n'étaient point dieux, et ils m'ont irrité par leurs vanités sacrilèges. Et moi je les piquerai de jalousie, en aimant un autre, qui n'est pas un peuple, et j… | …'ont voulu comme piquer de jalousie, en _adorant_ ceux qui n'étaient point dieux, et ils m'ont irrité par leurs vanités sacrilèges. Et moi je les piquerai de jalousie, en _aimant_ un autre, qui n'est pas un peuple, et j… |
| 0425 | commentary[2].french_commentary | …s_. On a parlé ailleurs des montagnes d'Abarim, et de _Nebo ;_ c'est sur cette dernièr… | …s_. On a parlé ailleurs des montagnes d'_Abarim_, et de _Nebo ;_ c'est sur cette dernièr… |
| 0442 | verses[21].french | … sa prérogative, en ce que le Docteur d'Israël devait être mis dans sa terre. Il a mar… | … sa prérogative, en ce que le Docteur d'_Israël_ devait être mis dans sa terre. Il a mar… |
| 0446 | verses[28].french | …, et il y habitera seul. L'œil de Jacob verra sa terre pleine de blé et de vin ; et l… | …, et il y habitera seul. L'œil de Jacob _verra_ sa terre pleine de blé et de vin ; et l… |
| 0452 | commentary[2].french_commentary | …e)}) : _Ses yeux ne s'obscurcirent point, ne perdirent rien de leur vivacité et de leur feu_. D'autres : _Sa couleur ne se ternit po… | …e)}) : _Ses yeux ne s'obscurcirent point_, ne perdirent rien de leur vivacité et de leur feu. D'autres : _Sa couleur ne se ternit po… |
| 0456 | commentary[1].french_commentary | …me par le sang des victimes sanglantes. La seconde, par le sang de Jésus-Christ. Enfin Moï… | …me par le sang des victimes sanglantes. _La seconde_, par le sang de Jésus-Christ. Enfin Moï… |
| 0458 | commentary[1].french_commentary | …ptiens ont donné à Moïse jusqu'au nom d'Hermen, ou de Mercure, et ont prétendu que la … | …ptiens ont donné à Moïse jusqu'au nom d'_Hermen_, ou de Mercure, et ont prétendu que la … |

## 0c0265c69 Deuteronomy step 6: Bible references checked against the print and the Vulgate; change_log.py skips unmarked notes

19 fields.

| page | field | before | after |
|---|---|---|---|
| 0073 | footnotes[(b)].text | …ome 4:41 ; 11:30 ; Josué 1:15 ; 12:1 ; 12:7 ; 20:8 ; 22:7. | …ome 4:41 ; 11:30 ; Josué 1:15 ; 12:1 ; 18:7 ; 20:8 ; 22:7. |
| 0073 | footnotes[(e)].text | Nombres 22:1 ; 26:3 ; 31:12. | Nombres 22:1 ; 26:3 ; 33:48. |
| 0084 | footnotes[(e)].text | Ésaïe 7:18. | Exode 8:21. |
| 0087 | footnotes[(d)].tags[1] |  | bad-ref |
| 0087 | footnotes[(d)].text | Psaumes 1:6 ; 16:2 ; 32:18 ; 33:16 etc. | Psaumes 10:9-10 ; 16:2 ; 32:18 ; 33:16 etc. |
| 0109 | footnotes[(b)].tags[1] | rabbis |  |
| 0109 | footnotes[(c)].tags[1] | rabbis | ibid |
| 0109 | footnotes[(c)].tags[2] | ibid |  |
| 0164 | footnotes[(e)].text | Voyez Nombres 17:1-10. | Voyez Nombres 16 ; 17 et 18. |
| 0182 | footnotes[(c)].text | Voyez Genèse 28:18. | Voyez Genèse 28:19. |
| 0199 | footnotes[(a)].text | Josué 15:9 ; Juges 19:22. | Ici, et Deutéronome 15:9 ; Juges 19:22. |
| 0279 | footnotes[(d)].text | 3 Rois 9:20-21 ; 2 Paralipomènes 8:7. | 3 Rois 9:21 ; 2 Paralipomènes 8:7. |
| 0291 | footnotes[(b)].text | Exode 34:15 ; Deutéronome 7:3. | Exode 34:15 ; Deutéronome 7:16. |
| 0388 | footnotes[(b)].text | Deutéronome 4:19. | Deutéronome 9:24. |
| 0389 | footnotes[(c)].tags[1] | versions | latin |
| 0389 | footnotes[(c)].tags[2] | latin | bad-ref |
| 0389 | footnotes[(c)].tags[3] | bad-ref |  |
| 0389 | footnotes[(c)].text | Psaume 146:20 Non fecit taliter omni nationi, et j… | Psaume 147:20 Non fecit taliter omni nationi, et j… |
| 0398 | footnotes[(a)].text | Nombres 4:4. | Nombres 3 et 4. |

## 4661475e6 Deuteronomy step 8: Latin verses against the scan; two stray italics

78 fields.

| page | field | before | after |
|---|---|---|---|
| 0082 | verses[34].latin | Clamque audisset Dominus vocem sermonum ves… | Cumque audisset Dominus vocem sermonum ves… |
| 0090 | verses[14].latin | …is generatio hominum bellatorum de castrorum, sicut juraverat Dominus : | …is generatio hominum bellatorum de castris, sicut juraverat Dominus : |
| 0093 | verses[28].latin | …a pretio vende nobis, ut vescamur : aquan pecunia tribue, et sic bibemus. Tantum … | …a pretio vende nobis, ut vescamur : aquam pecunia tribue, et sic bibemus. Tantum … |
| 0095 | verses[4].latin | Vastamus cunctas civitates illius uno tempore :… | Vastantes cunctas civitates illius uno tempore :… |
| 0103 | verses[21].latin | Iosue quoque in tempore isto præcepi, dicens : Oculi tui viderunt quæ fecerit Dominus Deus vester duobus his regibu… | Iosue quoque in tempore illo præcepi, dicens : Oculi tui viderunt quæ fecit Dominus Deus vester duobus his regibu… |
| 0108 | verses[11].latin | …montis, qui ardebat usque ad cælum : eratque in eo tenebræ, et nubes, et caligo. | …montis, qui ardebat usque ad cælum : erantque in eo tenebræ, et nubes, et caligo. |
| 0112 | verses[23].latin | …as tibi sculptam similitudinem eorum, que fieri Dominus prohibuit. | …as tibi sculptam similitudinem eorum, quæ fieri Dominus prohibuit. |
| 0114 | verses[28].latin | Ibique servietis diis, qui hominum manibus fabricati sunt, ligno et lapidi qui non… | Ibique servietis diis, qui hominum manu fabricati sunt, ligno et lapidi qui non… |
| 0119 | verses[42].latin | Ut confugias ad eas, qui occiderit nolens proximum s… | Ut confugiat ad eas, qui occiderit nolens proximum s… |
| 0121 | verses[3].latin | …tris iniit pactum, sed nobiscum qui inprasentiarum sumus, et vivimus. | …tris iniit pactum, sed nobiscum qui inpræsentiarum sumus, et vivimus. |
| 0130 | verses[11].latin | …uxisti, cisternas quas non fodisti, vineas et oliveta, quæ non plantasti, | …uxisti, cisternas quas non fodisti, vineta et oliveta, quæ non plantasti, |
| 0131 | verses[14].latin | Non ibitis post Deos alienos cunctorum gentium, quæ in circuitu vestro sunt… | Non ibitis post Deos alienos cunctarum gentium, quæ in circuitu vestro sunt… |
| 0133 | verses[22].latin | Et edidit signa atque prodigia magna et pessima i… | Fecitque signa atque prodigia magna et pessima i… |
| 0133 | verses[23].latin | Et eduxit nos inde, ut introducens daret terram, super qua juravit patrib… | Et eduxit nos inde, ut introductis daret terram, super qua juravit patrib… |
| 0134 | verses[1].latin | …gentes multas coram te, Hethæum et Gergesæum, Amorrhæum, Chananæum, et Pherezæum, et… | …gentes multas coram te, Hethæum et Gergezæum et, Amorrhæum, Chananæum, et Pherezæum, et… |
| 0142 | verses[24].latin | Traditque reges eorum in manus tuas, et dispe… | Tradetque reges eorum in manus tuas, et dispe… |
| 0148 | verses[8].latin | Terræ frumenti, hordei, ac vinearum, in qua f… | Terram frumenti, hordei, ac vinearum, in qua f… |
| 0152 | verses[19].latin | …: ecce nunc prædico tibi, quod omnino di pereas. | …: ecce nunc prædico tibi, quod omnino dispereas. |
| 0155 | verses[9].latin | Quando ascendi in montem, ut acciperan tabulas lapideas, tabulas pacti quod pe… | Quando ascendi in montem, ut acciperem tabulas lapideas, tabulas pacti quod pe… |
| 0156 | verses[11].latin | …us duas tabulas lapideas, duas tabulas foederis. | …us duas tabulas lapideas, duas tabulas fœderis. |
| 0160 | verses[26].latin | Et orans dixi : Domine Deus, ne perdas populum tuum, et hæreditatem tuam… | Et orans dixi : Domine Deus, ne disperdas populum tuum, et hæreditatem tuam… |
| 0160 | verses[28].latin | …oducere eos in terram, quam pollicitus eis, et oderat illos : idcirco eduxit ut … | …oducere eos in terram, quam pollicitus est eis, et oderat illos : idcirco eduxit ut … |
| 0165 | verses[10].latin | Ego autem sui in monte, sicut prius, quadraginta die… | Ego autem steti in monte, sicut prius, quadraginta die… |
| 0170 | verses[4].latin | Omnique exercitui Ægyptiorum, equis ac curribus : quomodo operuerint eo… | Omnique exercitui Ægyptiorum, et equis ac curribus : quomodo operuerint eo… |
| 0176 | verses[18].latin | Ponitis hæc verba mea in cordibus et in animis … | Ponite hæc verba mea in cordibus et in animis … |
| 0190 | verses[23].latin | …as : sanguis enim eorum pro anima est : idcirco non debes animam comedere cum ca… | …as : sanguis enim eorum pro anima est : et idcirco non debes animam comedere cum ca… |
| 0191 | verses[30].latin | … imiteris eas, postquam te fuerint introeuntessubversæ, et requiras cæremonias earum, … | … imiteris eas, postquam te fuerint introëunte subversæ, et requiras cæremonias earum, … |
| 0193 | verses[2].latin | Et evenerit quod locutus est, et dixeris tibi : Eamus et sequamur deos alienos q… | Et evenerit quod locutus est, et dixerit tibi : Eamus et sequamur deos alienos q… |
| 0204 | verses[5].latin | …gelaphum, pygargum, orygem, camelopardalem. | …gelaphum, pygargum, orygem, camelopardalum. |
| 0208 | verses[21].latin | …est, da ut comedat, aut vende ei : quia populus sanctus Domini Dei tui es. Non c… | …est, da ut comedat, aut vende ei : quia tu populus sanctus Domini Dei tui es. Non c… |
| 0210 | verses[27].latin | Et Levitæ qui intra portas tuas est : cave ne der… | Et Levites qui intra portas tuas est : cave ne der… |
| 0211 | commentary[2].french_commentary | …t ans, vous quitterez vos dettes_ ; ou, vous mettrez vos champs, votre terre, vo… | …t ans, vous quitterez vos dettes_ ; ou, _vous mettrez vos champs, votre terre, vo… |
| 0219 | verses[18].latin | …er sex annos servivit tibi : ut benedicas tibi Dominus Deus tuus in cunctis operi… | …er sex annos servivit tibi : ut benedicat tibi Dominus Deus tuus in cunctis operi… |
| 0222 | verses[22].latin | …omedes illud : tam mundus quam immundus pariter vescentur eis, quasi caprea et cerv… | …omedes illud : tam mundus quam immundus similiter vescentur eis, quasi caprea et cerv… |
| 0230 | verses[11].latin | …morantur vobiscum ; in loco quem elegeris Dominus Deus tuus, ut habitet nomen eju… | …morantur vobiscum ; in loco quem elegerit Dominus Deus tuus, ut habitet nomen eju… |
| 0236 | verses[5].latin | Educes virum ac mulierem, qui sceleratissimum perpetrarunt, ad portas civitatis tuæ,… | Educes virum ac mulierem, qui rem sceleratissimam perpetrarunt, ad portas civitatis tuæ,… |
| 0243 | verses[13].latin | …us audiens, timebit, ut nullus deinceps tumescat superbia. | …us audiens, timebit, ut nullus deinceps intumescat superbia. |
| 0267 | verses[9].latin | … supradictarum trium urbium numerum dupl cabis : | … supradictarum trium urbium numerum duplicabis : |
| 0286 | verses[2].latin | …, et metientur à loco cadaveris singularium per circuitum spatia civitatum : | …, et metientur à loco cadaveris singularum per circuitum spatia civitatum : |
| 0296 | verses[17].latin | …is quæ habuerit cuncta duplicia : iste enim est principium liberorum ejus, et huic debe… | …is quæ habuerit cuncta duplicia : iste est enim principium liberorum ejus, et huic debe… |
| 0299 | verses[21].latin | …orietur, ut auferatis malum de medio vesri, et universus Israël audiens pertimes… | …orietur, ut auferatis malum de medio vestri, et universus Israël audiens pertimes… |
| 0300 | verses[22].latin | Quando peccaveris homo quod morte plectendum est, et adju… | Quando peccaverit homo quod morte plectendum est, et adju… |
| 0305 | verses[5].latin | …: abominabilis enim apud Deum est qui fa.it hæc. | …: abominabilis enim apud Deum est qui facit hæc. |
| 0310 | verses[13].latin | Si duxerit vir uxorem, et postea habuerit eam, | Si duxerit vir uxorem, et postea odio habuerit eam, |
| 0337 | verses[9].latin | Memento quæ fecerit Dominus Deus vester Mariæ i… | Mementote quæ fecerit Dominus Deus vester Mariæ i… |
| 0346 | verses[8].latin | Statimque accersiri eum faciens, et interrogabunt. Si responderit : Nol… | Statimque accersiri eum facient, et interrogabunt. Si responderit : Nol… |
| 0348 | verses[14].latin | Nec eris in domo tua modius major, et minor. | Nec erit in domo tua modius major, et minor. |
| 0352 | verses[12].latin | Quando compleveris decimam cunctorum frugum tuarum anno decimarum tertio,… | Quando compleveris decimam cunctarum frugum tuarum anno decimarum tertio,… |
| 0355 | verses[15].latin | …spice de sanctuario tuo, et de excelso coelorum habitaculo : et benedic populo tuo… | …spice de sanctuario tuo, et de excelso cœlorum habitaculo : et benedic populo tuo… |
| 0357 | verses[3].latin | …cribere omnia verba legis hujus, Jordanem transmisso : ut introëas terram quam Do… | …cribere omnia verba legis hujus, Jordane transmisso : ut introëas terram quam Do… |
| 0358 | verses[4].latin | Quando ergo transieris Jordanem, erigis lapides, quos ego hodie præcipio vobis, in monte Hebal, et levigabis eos calce. | Quando ergo transieritis Jordanem, erigite lapides, quos ego hodie præcipio vobis, in monte Hebal, et lævigabis eos calce. |
| 0362 | verses[22].latin | Maledictus qui dormis cum sorore sua, filia patris sui, vel m… | Maledictus qui dormit cum sorore sua, filia patris sui, vel m… |
| 0362 | verses[23].latin | Maledictus qui dormis cum socru sua : et dicet omnis populus … | Maledictus qui dormit cum socru sua : et dicet omnis populus … |
| 0364 | verses[6].latin | Benedictus eris in ingrediens et egrediens. | Benedictus eris tu ingrediens et egrediens. |
| 0364 | verses[8].latin | …uper omnia opera manuum tuarum : benedictique tibi in terra, quam acceperis. | …uper omnia opera manuum tuarum : benedicetque tibi in terra, quam acceperis. |
| 0366 | verses[17].latin | Maledictum horreum tuum, et benedictæ reliquiæ tuæ. | Maledictum horreum tuum, et maledictæ reliquiæ tuæ. |
| 0367 | verses[24].latin | …minus imbrem terræ tuæ pulverem, et de coelum descendat super te cinis, donec contera… | …minus imbrem terræ tuæ pulverem, et de cœlo descendat super te cinis, donec contera… |
| 0370 | verses[32].latin | Filii tui et filiæ tuæ tradentur alteri populo, videntibus oculis tuis, et deficientibus ad conspectum eorum tota die, et non sit fortitudo in manibus tuis. | Filii tui et filiæ tuæ tradantur alteri populo, videntibus oculis tuis, et deficientibus ad conspectum eorum tota die, et non sit fortitudo in manu tua. |
| 0374 | verses[51].latin | …, ac fruges terræ tuæ : donec intereas, non relinquat tibi triticum, vinum, et armenta boum, et greges ovium : donec t… | …, ac fruges terræ tuæ : donec intereas, et non relinquat tibi triticum, vinum, et oleum armenta boum, et greges ovium : donec t… |
| 0375 | verses[54].latin | …invidebit fratri suo, et uxori, quæ cubas in sinu suo, | …invidebit fratri suo, et uxori, quæ cubat in sinu suo, |
| 0376 | verses[56].latin | …ec pedis vestigium figere, propter molliciem et teneritudinem nimiam, invidebit v… | …ec pedis vestigium figere, propter mollitiem et teneritudinem nimiam, invidebit v… |
| 0376 | verses[57].latin | Et illuvie secundarum quæ egreditur de medio fœminum ejus, et super liberis qui eadem h… | Et illuvie secundarum quæ egrediuntur de medio feminum ejus, et super liberis qui eadem h… |
| 0378 | verses[64].latin | …jus : et servies ibi diis alienis, quos ignoras et patres tui, lignis et lapidib… | …jus : et servies ibi diis alienis, quos et tu ignoras et patres tui, lignis et lapidib… |
| 0382 | verses[7].latin | …occurrentes nobis ad pugnam. Et percussi.us eos. | …occurrentes nobis ad pugnam. Et percussimus eos. |
| 0382 | verses[9].latin | …e ea : ut intelligatis universa quæ faciatis. | …e ea : ut intelligatis universa quæ facitis. |
| 0383 | verses[14].latin | Nec vobis solis ego hoc foedus ferio, et hoc juramentum confirmo, | Nec vobis solis ego hoc fœdus ferio, et hoc juramentum confirmo, |
| 0385 | commentary[1].french_commentary | …nge, est d'une amertume fort désagréable_. | …nge, est d'une amertume fort désagréable. |
| 0400 | verses[16].latin | …nsurgens fornicabitur post deos alienos terræ, ad quam ingreditur ut habitet in ea : ibi derelinquet me, et irritum faciet foedus, quod pepigi cum eo. | …nsurgens fornicabitur post deos alienos in terra, ad quam ingreditur ut habitet in ea : ibi derelinquet me, et irritum faciet fœdus, quod pepigi cum eo. |
| 0400 | verses[19].latin | …tud, et docete filios Israël : ut memoria teneant, et ore decantent, et sit mihi … | …tud, et docete filios Israël : ut memoriter teneant, et ore decantent, et sit mihi … |
| 0402 | verses[26].latin | Tollite librum istum, et ponite in latere Arcæ foederis Domini Dei vestri, ut sit ibi cont… | Tollite librum istum, et ponite eum in latere Arcæ fœderis Domini Dei vestri, ut sit ibi cont… |
| 0413 | verses[19].latin | …atus est : quia provocaverunt eum filii et filiæ. | …atus est : quia provocaverunt eum filii sui et filiæ. |
| 0414 | verses[22].latin | Ignis succensus est in furore meo, ardebit usque ad inferni novissima : dev… | Ignis succensus est in furore meo, et ardebit usque ad inferni novissima : dev… |
| 0422 | verses[41].latin | … ultionem hostibus meis, et his qui oderant me retribuam. | … ultionem hostibus meis, et his qui oderunt me retribuam. |
| 0423 | verses[42].latin | …cruore occisorum, et de captivitate, nudi inimicorum capitis. | …cruore occisorum, et de captivitate, nudati inimicorum capitis. |
| 0424 | verses[46].latin | …re et implere universa quæ scripta sunt in legis hujus. | …re et implere universa quæ scripta sunt legis hujus. |
| 0426 | verses[2].latin | a. Et ait : Dominus de Sinaï venit, et de… | . Et ait : Dominus de Sinaï venit, et de… |
| 0428 | verses[4].latin | …it nobis Moyses, hæreditatem multitudini Jacob. | …it nobis Moyses, hæreditatem multitudinis Jacob. |
| 0430 | verses[7].latin | …jutor illius contra adversarios ejus eris. | …jutor illius contra adversarios ejus erit. |

## fcbe08d26 Deuteronomy step 8: agent review, first 50 pages

131 fields.

| page | field | before | after |
|---|---|---|---|
| 0072 | commentary[1].french_commentary | …l le fit vis-à-vis de la Mer rouge, puis qu'alors il en était plus éloigné, qu'il ne l'eut jamais été. Il faut donc chercher quelques tempéraments pour lever ces difficultés. Le moyen le plus aisé et le plus naturel, est de reconnaître que les deux premiers versets de ce Livre, y ont été ajoutés par Esdras, ou par ceux qui ont partagé l'ouvrage de Moïse en cinq Livres. Ils ont cru que pour mettre le Lecteur au fait, et pour fixer son attention, il fallait insérer ici ce préambule, qui détermine l'endroit où était alors Moïse avec les Israélites. On a montré ailleurs, que la division des Écrits de Moïse était arbitraire, et qu'elle n'a été faite que depuis lui. Et nos meilleurs Critiques ne font pas difficulté de reconnaître, qu'il y a dans ses Livres des additions qu'on y a mises pour expliquer quelques endroits obscurs, ou pour suppléer ce qu'on croyait y manquer, pour une parfaite intelligence. Ce qui peut le plus favoriser cette conjecture, c'est que les deux versets dont il s'agit, n'ont point de liaison naturelle avec la fin du Livre des Nombres, ni avec le commencement du discours de Moïse. On peut fort bien retrancher ces deux passages, sans aucune diminution du sens. Voici la fin du Livre des Nombres. _Ce sont là les préceptes et les ordonnances que le Seigneur donna aux Israélites dans les plaines de Moab, qui sont sur le Jourdain, vis-à-vis de Jéricho._ Et voici le commencement du Deutéronome : _Ce sont là les paroles que Moïse dit à tout Israël au-delà du Jourdain, dans la plaine du Désert, vis-à-vis la Mer rouge entre Pharan et Tophel… à onze jours de chemin d'Oreb, par la route du mont Sehir, jusqu'à Cadès-barné._ On voit aisément, que ces paroles ne sont nullement nécessaires, après ce que Moïse a dit à la fin des Nombres ; et qu'ainsi ce ne peut être que pour donner une espèce de préambule au Deutéronome, qu'on les a placées ici ; et en les en ôtant, on joint d'une matière très naturelle le verset 3 de ce Li… | …l le fit vis-à-vis de la Mer rouge, puisqu'alors il en était plus éloigné, qu'il ne l'eût jamais été. Il faut donc chercher quelques tempéraments pour lever ces difficultés. Le moyen le plus aisé et le plus naturel, est de reconnaître que les deux premiers versets de ce Livre, y ont été ajoutés par Esdras, ou par ceux qui ont partagé l'ouvrage de Moïse en cinq Livres. Ils ont cru que pour mettre le Lecteur au fait, et pour fixer son attention, il fallait insérer ici ce préambule, qui détermine l'endroit où était alors Moïse avec les Israélites. On a montré ailleurs, que la division des Écrits de Moïse était arbitraire, et qu'elle n'a été faite que depuis lui. Et nos meilleurs Critiques ne font pas difficulté de reconnaître, qu'il y a dans ses Livres des additions qu'on y a mises pour expliquer quelques endroits obscurs, ou pour suppléer ce qu'on croyait y manquer, pour une parfaite intelligence. Ce qui peut le plus favoriser cette conjecture, c'est que les deux versets dont il s'agit, n'ont point de liaison naturelle avec la fin du Livre des Nombres, ni avec le commencement du discours de Moïse. On peut fort bien retrancher ces deux passages, sans aucune diminution du sens. Voici la fin du Livre des Nombres. _Ce sont là les préceptes et les ordonnances que le Seigneur donna aux Israélites dans les plaines de Moab, qui sont sur le Jourdain, vis-à-vis de Jéricho._ Et voici le commencement du Deutéronome : _Ce sont là les paroles que Moïse dit à tout Israël au-delà du Jourdain, dans la plaine du Désert, vis-à-vis la Mer rouge entre Pharan et Tophel… à onze jours de chemin d'Oreb, par la route du mont Sehir, jusqu'à Cadès-barné._ On voit aisément, que ces paroles ne sont nullement nécessaires, après ce que Moïse a dit à la fin des Nombres ; et qu'ainsi ce ne peut être que pour donner une espèce de préambule au Deutéronome, qu'on les a placées ici ; et en les en ôtant, on joint d'une manière très naturelle le verset 3 de ce Li… |
| 0073 | commentary[1].french_commentary | …oit, puisque, comme on l'a déjà remarqué ; il était au deçà, et non au delà de ce fleuve. Quelques Grammairiens soutiennent, que les Hébreux n'ont qu'un seul terme, pour signifier _au deçà_ et _au delà_, et qu'il n'y a que la suite du discours, qui puisse faire juger en quel sens on le doit prendre dans les divers endroits où il se trouve. Quelquefois l'Écriture en détermine la signification, en y ajoutant ces paroles, _à l'Occident_, ou _à l'Orient_ ; ^{(b)} mais d'autres fois elle le laisse dans son ambiguïté, et dans sa signification vague et incertaine. D'autres prétendent que le terme Hébreu, _Heber_, signifie toujours, _au delà_ ; que les anciens Interprètes ne l'ont jamais pris dans un autre sens, et qu'il est même impossible de lui donner deux significations aussi opposées que celles de _deçà_ et de _delà_, comme il est impossible que le même terme signifie, ouï, et non. Si donc il est incontestable q… | …oit, puisque, comme on l'a déjà remarqué, il était au deçà, et non au delà de ce fleuve. Quelques Grammairiens soutiennent, que les Hébreux n'ont qu'un seul terme, pour signifier _au deçà_ et _au delà_, et qu'il n'y a que la suite du discours, qui puisse faire juger en quel sens on le doit prendre dans les divers endroits où il se trouve. Quelquefois l'Écriture en détermine la signification, en y ajoutant ces paroles, _à l'Occident_, ou _à l'Orient_ ; ^{(b)} mais d'autres fois elle le laisse dans son ambiguïté, et dans sa signification vague et incertaine. D'autres prétendent que le terme Hébreu, _Heber_, signifie toujours, _au delà_ ; que les anciens Interprètes ne l'ont jamais pris dans un autre sens, et qu'il est même impossible de lui donner deux significations aussi opposées que celles de _deçà_ et de _delà_, comme il est impossible que le même terme signifie, oui, et non. Si donc il est incontestable q… |
| 0075 | commentary[2].french_commentary | … Cadès-barné, le long des montagnes de Schir. On peut aussi l'expliquer, en disan… | … Cadès-barné, le long des montagnes de Sehir. On peut aussi l'expliquer, en disan… |
| 0075 | commentary[4].french_commentary | …e d'Og. L'Hébreu de ce passage porte : _il battit og_ | …e d'Og. L'Hébreu de ce passage porte : _Il battit Og_ |
| 0075 | commentary[4].latin_quote | IN ASTAROT, ET IN EDRAI. | IN ASTAROT, ET IN EDRAÏ. |
| 0075 | verses[3].french | En la quatrième année, _depuis la sortie d'Égypte_,… | En la quarantième année, _depuis la sortie d'Égypte_,… |
| 0075 | verses[3].latin | Quadragesimo anno, undecimo mense, prima die mensis, locutus est Moyses ad filios Israel omnia quæ præceperat illi Dominus, ut … | Quadragesimo anno, undecimo mense, primâ die mensis, locutus est Moyses ad filios Israël omnia quæ præceperat illi Dominus, ut … |
| 0075 | verses[4].latin | Postquam percussit Sehon regem Amorrhoeorum, qui habitabat in Hesebon : et Og regem Basan, qui mansit in Astaroth, et in Edrai, | Postquàm percussit Sehon regem Amorrhæorum, qui habitabat in Hesebon : et Og regem Basan, qui mansit in Astaroth, et in Edraï, |
| 0077 | footnotes[(d)].text | Grec. | Grotius. |
| 0078 | commentary[2].french_commentary | L'Hébreu : ^{(a)} Des Princes de mille. Voyez Exode 18:21. | L'Hébreu : Des Princes de mille. Voyez Exode 18:21. |
| 0078 | commentary[3].french_commentary | …s ordres, ceux qui se trouvent coupables, ou qui font la ronde dans les places pu… | …s ordres, ceux qui se trouvent coupables ; ou qui font la ronde dans les places pu… |
| 0078 | footnotes[(g)].text | Les rabbins ; Rabbi Salomon Jarchi ; Bechai. Item Bert… | Rabbi Salomon Jarchi ; Bechai. Item Bert… |
| 0079 | commentary[2].french_commentary | …onnes appartient au Seigneur : pour vous ; ne jugez que du mérite de leur bonne ca… | …onnes appartient au Seigneur : pour vous, ne jugez que du mérite de leur bonne ca… |
| 0079 | verses[17].latin | …quam personam, quia Dei judicium est. Quod si difficile vobis visum aliquid fueri… | …quam personam, quia Dei judicium est. Quòd si difficile vobis visum aliquid fueri… |
| 0079 | verses[19].french | …eigneur notre Dieu nous l'avait commandé, Et étant venus à Cadès-barné, | …eigneur notre Dieu nous l'avait commandé. Et étant venus à Cadès-barné, |
| 0079 | verses[19].latin | … præceperat Dominus Deus noster nobis. Cumque venissemus in Cadesbarne, | … præceperat Dominus Deus noster nobis. Cùmque venissemus in Cadesbarne, |
| 0080 | commentary[2].french_commentary | …yez ce qu'on a dit, sur les Nombres 13:1 Il semble, par le verset suivant, que Moïse ne se défia pas de la demande du peuple, et qu'il ne pénétra pas le fond de leur intention. Il dit que leur proposition lui plut : _Cumque mihi sermo placuisset_. L'Hébreu à … | …yez ce qu'on a dit, sur les Nombres 13:1. Il semble, par le verset suivant, que Moïse ne se défia pas de la demande du peuple, et qu'il ne pénétra pas le fond de leur intention. Il dit que leur proposition lui plut : _Cùmque mihi sermo placuisset_. L'Hébreu à … |
| 0080 | verses[23].latin | Cumque mihi sermo placuisset, misi ex vobi… | Cùmque mihi sermo placuisset, misi ex vobi… |
| 0080 | verses[24].latin | Qui cum perrexissent, et ascendissent in montana, venerunt usque ad Vallem botri : et considerata terra, | Qui cùm perrexissent, et ascendissent in montana, venerunt usque ad Vallem botri : et consideratâ terrâ, |
| 0081 | verses[27].latin | Murmur astis in tabernaculis vestris, atque dixistis : Odit nos Dominus, et idcirco eduxit nos de terra Ægypti, ut traderet… | Murmurastis in tabernaculis vestris, atque dixistis : Odit nos Dominus, et idcircò eduxit nos de terra Ægypti, ut traderet… |
| 0081 | verses[28].latin | Quo ascendemus ? nuntii terruerunt cor nostrum, dicentes : Maxima multitudo est, et nobis statura procerior : urbes magnæ, et ad coelum usque munitæ : filios Enacim vidimus… | Quò ascendemus ? nuntii terruerunt cor nostrum, dicentes : Maxima multitudo est, et nobis staturâ procerior : urbes magnæ, et ad cœlum usque munitæ : filios Enacim vidimus… |
| 0082 | verses[34].latin | Cumque audisset Dominus vocem sermonum ves… | Cùmque audisset Dominus vocem sermonum ves… |
| 0082 | verses[37].latin | Nec miranda indignatio in populum, cum mihi quoque iratus Dominus propter vos… | Nec miranda indignatio in populum, cùm mihi quoque iratus Dominus propter vos… |
| 0082 | verses[39].latin | Parvuli vestri, de quibus dixistis, quod captivi ducerentur, et filii qui hodie… | Parvuli vestri, de quibus dixistis, quòd captivi ducerentur, et filii qui hodie… |
| 0083 | commentary[1].french_commentary | …r l'usage de la raison. Voyez Ésaïe 7:14 et 15:16 et ce qu'on a dit sur la Genèse 3:5. | …r l'usage de la raison. Voyez Ésaïe 7:14, 15 et 16 et ce qu'on a dit sur la Genèse 3:5. |
| 0083 | commentary[2].french_commentary | …'Horeb à Cadès-Barné. Voyez le verset 19 Cet ordre ne fut point sitôt exécuté. L… | …'Horeb à Cadès-Barné. Voyez le verset 19. Cet ordre ne fut point sitôt exécuté. L… |
| 0083 | verses[40].french | Mais pour vous, retournez, et allez vous-en dans le désert, par le chemin qu… | Mais pour vous, retournez, et allez-vous-en dans le désert, par le chemin qu… |
| 0083 | verses[41].latin | …us sicut præcepit Dominus Deus noster. Cumque instructi armis pergeretis in monte… | …us sicut præcepit Dominus Deus noster. Cúmque instructi armis pergeretis in monte… |
| 0083 | verses[42].french | Le Seigneur me dit : Dites leur : N'entreprenez point de monter et … | Le Seigneur me dit : Dites-leur : N'entreprenez point de monter et … |
| 0084 | commentary[1].french_commentary | …s l'un l'autre à monter. L'Arabe : Vous vous montâtes à la hâte. Louis de Dieu : Vous… | …s l'un l'autre à monter. L'Arabe : Vous montâtes à la hâte. Louis de Dieu : Vous… |
| 0084 | commentary[3].french_commentary | …t à l'extrémité des fleuves de l'Égypte,^{(e)} et l'abeille d'Assyrie_. On peut se souvenir de ce qu'on a dit, en parlant de la plaie des mouches dans l'Égypte ; et des mouches que Dieu dit qu'il env… | …t à l'extrémité des fleuves de l'Égypte, et l'abeille d'Assyrie_. On peut se souvenir de ce qu'on a dit, en parlant de la plaie des mouches dans l'Égypte^{(e)} ; et des mouches que Dieu dit qu'il env… |
| 0084 | verses[43].latin | …ntes imperio Domini, et tumentes superbia, ascendistis in montem. | …ntes imperio Domini, et tumentes superbiâ, ascendistis in montem. |
| 0084 | verses[44].latin | …vos, sicut solent apes persequi : et cecidit de Seïr usque Horma. | …vos, sicut solent apes persequi : et cecîdit de Seïr usque Horma. |
| 0084 | verses[45].latin | Cumque reversi ploraretis coram Domino, no… | Cúmque reversi ploraretis coram Domino, no… |
| 0085 | verses[1].latin | …litudinem, quæ ducit ad mare rubrum, sic ut mihi dixerat Dominus : et circuivimus… | …litudinem, quæ ducit ad mare rubrum, sicut mihi dixerat Dominus : et circuivimus… |
| 0085 | verses[46].french | Vous demeurâtes longtemps à Cadès-Barné. | Ainsi vous demeurâtes longtemps à Cadès-Barné. |
| 0086 | verses[5].latin | …que enim dabo vobis de terra eorum quantum potest unius pedis calcare vestigium, … | …que enim dabo vobis de terra eorum quantùm potest unius pedis calcare vestigium, … |
| 0086 | verses[6].latin | Cibos emetis ab eis pecunia, et comedetis : aquam emptam haurietis … | Cibos emetis ab eis pecuniâ, et comedetis : aquam emptam haurietis … |
| 0087 | verses[7].latin | …e manuum tuarum, novit iter tuum, quomodo transieris solitudinem hanc magnam, per… | …e manuum tuarum, novit iter tuum, quomodò transieris solitudinem hanc magnam, per… |
| 0087 | verses[8].latin | Cumque transissemus fratres nostros filios… | Cùmque transissemus fratres nostros filios… |
| 0088 | verses[9].latin | …pugnes contra Moabitas, nec ineas adversus eos praelium : non enim dabo tibi quid… | …pugnes contra Moabitas, nec ineas adversùs eos praelium : non enim dabo tibi quid… |
| 0089 | commentary[4].latin_quote | SICUT FECIT ISRÆL IN TERRA POSSESSIONIS SUÆ. | SICUT FECIT ISRAEL IN TERRA POSSESSIONIS SUÆ. |
| 0089 | footnotes[(c)].text | Nombres 13:33 Procera statura. l'Hébreu Viri mensurarum אנשי מדות | Nombres 13:33 Proceræ staturæ. l'Hébreu Viri mensurarum אנשי מדות |
| 0090 | verses[16].latin | Postquam autem universi ceciderunt pugnatores, | Postquàm autem universi ceciderunt pugnatores, |
| 0090 | verses[19].latin | …ne pugnes contra eos, nec movearis ad praelium : non enim dabo tibi de terra filio… | …ne pugnes contra eos, nec movearis ad prælium : non enim dabo tibi de terra filio… |
| 0091 | commentary[4].french_commentary | …implement _Zommim_ ; et le Chaldéen, _Chasbanim_. | …implement _Zommim_ ; et le Chaldéen, _Chusbanim_. |
| 0091 | commentary[5].french_commentary | …t voir ce qu'on a dit sur la Genèse 14:6 Quelques-uns soutiennent que le nom des… | …t voir ce qu'on a dit sur la Genèse 14:6. Quelques-uns soutiennent que le nom des… |
| 0091 | commentary[6].latin_quote | HÆVEOS QUOQUE QUI HABITABANT IN HAZERIM, USQ… | HEVÆOS QUOQUE QUI HABITABANT IN HAZERIM, USQ… |
| 0091 | verses[23].latin | Hæveos quoque, qui habitabant in Haserim usq… | Hevæos quoque, qui habitabant in Haserim usq… |
| 0092 | commentary[1].french_commentary | … dont on a parlé ci-devant Nombres 33:17 Pour Gaza, c'est une ville des Philisti… | … dont on a parlé ci-devant Nombres 33:17. Pour Gaza, c'est une ville des Philisti… |
| 0092 | verses[24].latin | …entem Arnon : ecce tradidi in manu tua Séhon regem Hesebon Amorrhæum, et terram ejus incipe possidere, et committe adversus eum proelium. | …entem Arnon : ecce tradidi in manu tua Sehon regem Hesebon Amorrhæum, et terram ejus incipe possidere, et committe adversùs eum prælium. |
| 0092 | verses[25].latin | …tuam in populos, qui habitant sub omni cælo : ut audito nomine tuo paveant, et in… | …tuam in populos, qui habitant sub omni cœlo : ut audito nomine tuo paveant, et in… |
| 0092 | verses[26].latin | …ergo nuntios de solitudine Cademoth ad Séhon regem Hesebon, verbis pacificis, dic… | …ergo nuntios de solitudine Cademoth ad Sehon regem Hesebon, verbis pacificis, dic… |
| 0092 | verses[27].french | …n ; nous ne nous détournerons ni à droit ni à gauche. | …n ; nous ne nous détournerons ni à droite ni à gauche. |
| 0092 | verses[27].latin | Transibimus per terram tuam, publica gradiemur via : non declinabimus neque … | Transibimus per terram tuam, publicâ gradiemur via : non declinabimus neque … |
| 0093 | commentary[4].french_commentary | Voyez Nombres 21:13 Cette ville était près du | Voyez Nombres 21:13. Cette ville était près du |
| 0093 | verses[28].latin | … vende nobis, ut vescamur : aquam pecunia tribue, et sic bibemus. Tantum est ut nobis concedas transitum, | … vende nobis, ut vescamur : aquam pecuniâ tribue, et sic bibemus. Tantùm est ut nobis concedas transitum, |
| 0094 | footnotes[(a)].text | Josué 13:9, 16 ; 2 Rois 14. | Josué 13:9, 16 ; 2 Rois 24. |
| 0094 | verses[35].latin | Absque jumentis, quæ in partem venere prædantium : et spoliis urbium quas c… | Absque jumentis, quæ in partem venêre prædantium : et spoliis urbium quas c… |
| 0094 | verses[36].latin | Ab Aroer, quæ est super ripam torrentis Arnon, … | Ab Aroër, quæ est super ripam torrentis Arnon, … |
| 0094 | verses[37].latin | …et urbibus montanis, universisque locis a quibus nos prohibuit Dominus Deus noste… | …et urbibus montanis, universisque locis à quibus nos prohibuit Dominus Deus noste… |
| 0095 | chapter_summary | …s Tribus de Ruben, de Gad, et de la demie Tribu de Manassé. Moïse ne peut obtenir … | …s Tribus de Ruben, de Gad, et de la demi-Tribu de Manassé. Moïse ne peut obtenir … |
| 0095 | commentary[2].french_commentary | Voyez, Nombres 21:33 ce qu'on a dit de la situation de cette… | Voyez, Nombres 21:33, ce qu'on a dit de la situation de cette… |
| 0095 | commentary[2].latin_quote | IN EDRAI. | IN EDRAÏ. |
| 0095 | verses[1].latin | …versi ascendimus per iter Basan : egressusque est Og rex Basan in occursum nobis cum populo suo, ad bellandum in Edrai. | …versi ascendimus per iter Basan : egressúsque est Og rex Basan in occursum nobis cum populo suo, ad bellandum in Edraï. |
| 0095 | verses[2].latin | Dixitque Dominus ad me : Ne timeas eum : quia in manu tua traditus est, cum omni populo ac terra sua : faciesque ei sicut fecisti Sehon regi Amorrhæ… | Dixítque Dominus ad me : Ne timeas eum : quia in manu tua traditus est, cum omni populo ac terra sua : faciésque ei sicut fecisti Sehon regi Amorrhæ… |
| 0095 | verses[3].french | …s les tuâmes tous sans en épargner aucun. | …s les tuâmes tous sans en épargner aucun, |
| 0095 | verses[3].latin | …n, et universum populum ejus : percussimusque eos usque ad internecionem. | …n, et universum populum ejus : percussimúsque eos usque ad internecionem, |
| 0096 | commentary[1].french_commentary | …it, que Basan, Argob, et la Trachonite, font un même pays. Cellarius ^{(e)} ne peut se persuader, que la Traconite, qui était un pays sauvage, dont l… | …it, que Basan, Argob, et la Trachonite, sont un même pays. Cellarius ^{(e)} ne peut se persuader, que la Trachonite, qui était un pays sauvage, dont l… |
| 0097 | commentary[1].french_commentary | …gna pars Judææ vicis dispergitur ; habens et oppida._ | …gna pars Judææ vicis dispergitur ; habent et oppida._ |
| 0097 | commentary[4].latin_quote | …TORRENTE ARNON, USQUE AD MONTEM HERMON. QUEM SIDONII SARION VOCANT, ET A TORRENTE ARNON, USOUE AD MONTEM HERMON. (9.) QUEM SIDONII SARION VOCANT, ETAMORRHÆI SANIR. | …TORRENTE ARNON, USQUE AD MONTEM HERMON. (9.) QUEM SIDONII SARION VOCANT, ET AMORRHÆI SANIR. |
| 0097 | verses[6].latin | Et delevimus eos, sicut feceramus Séhon regi Hesebon, disperdentes omnem civitatem, virosque ac mulieres et parvulos : | Et delevimus eos, sicut feceramus Sehon regi Hesebon, disperdentes omnem civitatem, virósque ac mulieres et parvulos : |
| 0097 | verses[8].latin | Tulimusque illo in tempore terram de manu duorum regum Amorrhæorum, qui erant trans Jordanem : a torrente Arnon, usque ad montem Hermon, | Tulimúsque illo in tempore terram de manu duorum regum Amorrhæorum, qui erant trans Jordanem : à torrente Arnon, usque ad montem Hermon, |
| 0098 | verses[10].latin | …Galaad et Basan, usque ad Selcha et Edrai, civitates regni Og in Basan. | …Galaad et Basan, usque ad Selcha et Edraï, civitates regni Og in Basan. |
| 0098 | verses[11].latin | …titudinis ad mensuram cubiti virilis manus. | …titudinis ad mensuram cubiti virilis manûs. |
| 0099 | commentary[2].french_commentary | …n homme, _ad mensuram cubiti virilis manus_. À la lettre : ^{(b)} _Selon la coudé… | …n homme, _ad mensuram cubiti virilis manûs_. À la lettre : ^{(b)} _Selon la coudé… |
| 0100 | verses[12].french | …e de Galaad : et j'en donnai les villes a la tribu de Ruben et de Gad. | …e de Galaad : et j'en donnai les villes à la tribu de Ruben et de Gad. |
| 0100 | verses[12].latin | Terramque possedimus tempore illo ab Aroer, quæ est super ripam torrentis Arnon, … | Terrámque possedimus tempore illo ab Aroër, quæ est super ripam torrentis Arnon, … |
| 0100 | verses[13].latin | …æ Tribui Manasse : omnem regionem, cunctaque Basan, vocatur terra gigantum. | …æ Tribui Manasse : omnem regionem, cunctáque Basan, vocatur terra gigantum. |
| 0101 | commentary[3].french_commentary | Voyez Nombres 32:41 On parlera encore de ces bourgs de Jaïr… | Voyez Nombres 32:41. On parlera encore de ces bourgs de Jaïr… |
| 0102 | verses[18].latin | …ti præcedite fratres vestros filios Israel, omnes viri robusti. | …ti præcedite fratres vestros filios Israël, omnes viri robusti. |
| 0102 | verses[19].latin | …t parvulis, atque jumentis. Novi enim quod plura habeatis pecora, et in urbibus r… | …t parvulis, atque jumentis. Novi enim quòd plura habeatis pecora, et in urbibus r… |
| 0103 | commentary[1].french_commentary | …Saint Jérôme, semblent avoir pris _Asedos_, et _Phasga_, comme deux villes différ… | …Saint Jérôme, semblent avoir pris _Asedot_, et _Phasga_, comme deux villes différ… |
| 0103 | commentary[2].french_commentary | … inflexible dans sa résolution ; et quoi qu'il eût pardonné à son serviteur la fa… | … inflexible dans sa résolution ; et quoiqu'il eût pardonné à son serviteur la fa… |
| 0103 | verses[20].latin | …tiam terram, quam daturus est eis trans Iordanem : tunc revertetur unusquisque in… | …tiam terram, quam daturus est eis trans Jordanem : tunc revertetur unusquisque in… |
| 0103 | verses[21].latin | Iosue quoque in tempore illo præcepi, dic… | Josue quoque in tempore illo præcepi, dic… |
| 0103 | verses[23].latin | Precatusque sum Dominum in tempore illo, dicens… | Precatúsque sum Dominum in tempore illo, dicens… |
| 0104 | commentary[1].french_commentary | …lis de fruits, la font regarder comme une paradis terrestre. La quatrième est moi… | …lis de fruits, la font regarder comme un paradis terrestre. La quatrième est moi… |
| 0104 | footnotes[(c)].text | …vre 16. κοίλη συρία ; ἰδίως ἡ τῷ Λιβάνῳ ἢ τῶ ἀντιλιβάνῳ ἀφωρισμένη. | …vre 16. κοίλη συρία ; ἰδίως ἡ τῷ Λιβάνῳ καὶ τῷ ἀντιλιβάνῳ ἀφωρισμένη. |
| 0104 | verses[24].latin | …tendere servo tuo magnitudinem tuam, manumque fortissimam : neque enim est alius Deus, vel in cælo, vel in terra, qui possit facere oper… | …tendere servo tuo magnitudinem tuam, manúmque fortissimam : neque enim est alius Deus, vel in cœlo, vel in terra, qui possit facere oper… |
| 0105 | verses[26].latin | Iratusque est Dominus mihi propter vos, nec e… | Iratúsque est Dominus mihi propter vos, nec e… |
| 0105 | verses[27].french | …asga, et portez vos yeux de tous côtés, regardez vers l'Occident, vers le Septen… | …asga, et portez vos yeux de tous côtés, et regardez vers l'Occident, vers le Septen… |
| 0105 | verses[27].latin | …er ad occidentem, et ad aquilonem, austrumque et orientem, et aspice : nec enim t… | …er ad occidentem, et ad aquilonem, austrúmque et orientem, et aspice : nec enim t… |
| 0105 | verses[28].latin | Precipe Josue, et corrobora eum atque confo… | Præcipe Josue, et corrobora eum atque confo… |
| 0105 | verses[29].latin | Mansimusque in valle, contra fanum Phogor. | Mansimúsque in valle, contra fanum Phogor. |
| 0106 | commentary[2].french_commentary | …breux se sont toujours extrêmement vanté de leur attachement à l'observation littérale de la Loi ; mais quelquefois ils ont porté cet attachement jusqu'à la superstition ; et on a raison de leur reprocher d'en avoir souvent abandonné l'esprit et le fond, pour n'en prendre que la lettre et les dehors : ils y ont mêlé tant de fausses traditions, qu'on ne peut guères considérer la Loi de Moïse, de la maniè… | …breux se sont toujours extrêmement vantés de leur attachement à l'observation littérale de la Loi ; mais quelquefois ils ont porté cet attachement jusqu'à la superstition ; et on a raison de leur reprocher d'en avoir souvent abandonné l'esprit et le fond, pour n'en prendre que la lettre et les dehors : ils y ont mêlé tant de fausses traditions, qu'on ne peut guère considérer la Loi de Moïse, de la maniè… |
| 0106 | verses[5].latin | Scitis quod docuerim vos præcepta atque justitias,… | Scitis quòd docuerim vos præcepta atque justitias,… |
| 0107 | commentary[1].french_commentary | … l'assemblée du peuple, la corde au col si ce qu'il proposait était agréée, on le déliait ; si non il était étranglé sur le champ. | … l'assemblée du peuple, la corde au col : si ce qu'il proposait était agréé, on le déliait ; sinon il était étranglé sur le champ. |
| 0107 | verses[8].latin | … sic inclyta, ut habeat ceremonias, justaque judicia, et universam legem, quam eg… | … sic inclyta, ut habeat ceremonias, justáque judicia, et universam legem, quam eg… |
| 0108 | verses[10].latin | …me omni tempore quo vivunt in terra, doceantque filios suos. | …me omni tempore quo vivunt in terra, docéantque filios suos. |
| 0108 | verses[11].latin | …d radices montis, qui ardebat usque ad cælum : erantque in eo tenebræ, et nubes, et caligo… | …d radices montis, qui ardebat usque ad cœlum : erántque in eo tenebræ, et nubes, et caligo… |
| 0108 | verses[9].latin | …itur temetipsum, et animam tuam sollicite. Ne obliviscaris verborum, quæ viderunt… | …itur temetipsum, et animam tuam sollicitè. Ne obliviscaris verborum, quæ viderunt… |
| 0109 | commentary[2].french_commentary | … renfermait cinq préceptes, dit Joseph, ; ^{(b)} et il y avait deux préceptes et demi, sur chaque page. ^{(c)} Les Hébreux veulent qu'il n'y ait eu que quatre préceptes dans la première Table, et six dans la seconde. ^{(d)} Voyez ce qu'on a dit sur l'Exode, chapitre 20, verset 1 Nous avons dit dans la Dissertation des… | … renfermait cinq préceptes, dit Joseph, ^{(b)} ; et il y avait deux préceptes et demi, sur chaque page. ^{(c)} Les Hébreux veulent qu'il n'y ait eu que quatre préceptes dans la première Table, et six dans la seconde. ^{(d)} Voyez ce qu'on a dit sur l'Exode, chapitre 20, verset 1. Nous avons dit dans la Dissertation des… |
| 0109 | verses[12].latin | Locutusque est Dominus ad vos de medio ignis. Vocem verborum ejus audistis, et formam penitus non vidistis. | Locutúsque est Dominus ad vos de medio ignis. Vocem verborum ejus audîstis, et formam penitùs non vidistis. |
| 0109 | verses[15].latin | Custodite igitur sollicite animas vestras. Non vidistis aliquam si… | Custodite igitur solicitè animas vestras. Non vidistis aliquam si… |
| 0109 | verses[16].latin | Ne forte decepti faciatis vobis sculptam similit… | Ne fortè decepti faciatis vobis sculptam similit… |
| 0109 | verses[17].latin | …m quæ sunt super terram, vel avium sub cælo volantium, | …m quæ sunt super terram, vel avium sub cœlo volantium, |
| 0110 | commentary[1].french_commentary | … Taureau, la tête de la première de leur Divinité, qui était Isis. Le Chien et le Chat étaient de même des Divinités communes à tout le pays ; mais il y en avait d'autres qui étaient particulières à certains cantons. Par exemple, à Thèbes, et à Saïs, on adorait la Brebis ; à Lycopolis, le Loup ; à Leontopolis, le Lion ; à Mendés, le Bouc ; à Héraclée, l'Ichneumon ; à Babylone, près de Memphis, le _Cebus_, qui est une espèce de Satyre, qui tient du Chien, et de l'Ours. À l'égard des oiseaux et des poissons, le culte de l'Épervier et de l'Ibis était répandu dans tout le pays : à Thèbes, on adorait l'Aigle et le Serpent Cnef, qui était le symbole de l'Immortalité. Les poissons Lepidetus et Oxyrinque étaient adorés universe… | … Taureau, la tête de la première de leurs Divinités, qui était Isis. Le Chien et le Chat étaient de même des Divinités communes à tout le pays ; mais il y en avait d'autres qui étaient particulières à certains cantons. Par exemple, à Thèbes, et à Saïs, on adorait la Brebis ; à Lycopolis, le Loup ; à Leontopolis, le Lion ; à Mendès, le Bouc ; à Héraclée, l'Ichneumon ; à Babylone, près de Memphis, le _Cebus_, qui est une espèce de Satyre, qui tient du Chien, et de l'Ours. À l'égard des oiseaux et des poissons, le culte de l'Épervier et de l'Ibis était répandu dans tout le pays : à Thèbes, on adorait l'Aigle et le Serpent Cnef, qui était le symbole de l'Immortalité. Les poissons Lepidotus et Oxyrinque étaient adorés universe… |
| 0111 | verses[19].latin | Ne forte elevatis oculis ad cælum, videas Solem et Lunam, et omnia astra cæli, et errore deceptus adores ea, et colas quæ creavit Dominus Deus tuus in ministerium cunctis gentibus, quæ sub cælo sunt. | Ne fortè elevatis oculis ad cœlum, videas Solem et Lunam, et omnia astra cœli, et errore deceptus adores ea, et colas quæ creavit Dominus Deus tuus in ministerium cunctis gentibus, quæ sub cœlo sunt. |
| 0111 | verses[20].latin | …ulit Dominus, et eduxit de fornace ferrea Ægypti, ut haberet populum hæreditarium… | …ulit Dominus, et eduxit de fornace ferreâ Ægypti, ut haberet populum hæreditarium… |
| 0112 | verses[21].latin | Iratusque est Dominus contra me propter sermo… | Iratúsque est Dominus contra me propter sermo… |
| 0113 | commentary[1].french_commentary | …} Sa Loi est nommée une Loi de feu^{(i)} Il dit lui-même qu'il est un feu qui dé… | …} Sa Loi est nommée une Loi de feu^{(i)}. Il dit lui-même qu'il est un feu qui dé… |
| 0113 | commentary[3].french_translation | J'atteste auj- | J'atteste au- |
| 0113 | footnotes[(h)].text | 2 Rois 22:9 et Jérémie 23:27 et alibi passim. | 2 Rois 22:9 et Jérémie 23:29 et alibi passim. |
| 0113 | footnotes[(m)].text | Voyez Psaumes 17. | Voyez Porphyre, _De abstinentia_, et ce qu'on dira sur le Psaume 17. |
| 0113 | verses[26].latin | Testes invoco hodie cælum et terram : cito perituros vos esse de terra, quam trans… | Testes invoco hodie cœlum et terram : citò perituros vos esse de terra, quam trans… |
| 0115 | commentary[1].french_commentary | …cienne. ^{(c)} _Nulla effigies, simulacraque nota Deorum_ _Majestate locum, et sacro implevere timore._ Les Perses^{(d)} n'avaient p… | …cienne. ^{(c)} _Nulla effigies, simulacráque nota Deorum_ _Majestate locum, et sacro implevêre timore._ Les Perses^{(d)} n'avaient p… |
| 0115 | footnotes[(d)].text | Hérodote, livre 1, chapitre 31 ; Diogène Laërce, dans le proème. | Hérodote, livre 1, chapitre 131 ; Diogène Laërce, dans le proème. |
| 0116 | commentary[2].french_commentary | …implement les extrémités de la terre, entant que nos sens nous la représentent c… | …implement les extrémités de la terre, en tant que nos sens nous la représentent c… |
| 0116 | verses[30].latin | …am te invenerint omnia quæ prædicta sunt ; novissimo tempore reverteris ad Dominum Deum tuum, et audies voce… | …am te invenerint omnia quæ prædicta sunt, novissimo tempore revertêris ad Dominum Deum tuum, et audies voce… |
| 0116 | verses[32].latin | … quo creavit Deus hominem super terram, a summo cælo usque ad summum ejus. Si facta est aliquando hujuscemodi res, aut unquam cognitum est ; | … quo creavit Deus hominem super terram, à summo cœlo usque ad summum ejus, si facta est aliquando hujuscemodi res, aut umquam cognitum est, |
| 0117 | verses[34].latin | …a, per pugnam, et robustam manum, extentumque brachium, et horribiles visiones, j… | …a, per pugnam, et robustam manum, extentúmque brachium, et horribiles visiones, j… |
| 0117 | verses[36].latin | De cælo te fecit audire vocem suam, ut docere… | De cœlo te fecit audire vocem suam, ut docere… |
| 0117 | verses[37].latin | …os, et elegit semen eorum post eos. Eduxitque te, præcedens in virtute sua magna, ex Ægypto, | …os, et elegit semen eorum post eos. Eduxítque te, præcedens in virtute suâ magnâ, ex Ægypto, |
| 0118 | commentary[3].french_commentary | …es qui ne sont pas de Moïse. Par exemple ; ce qu'il dit, _Que ces Villes étaient au delà du Jourdain du côté de l'Orient ;_ et ce qu'on lit aux versets _44, 45, 46 Voilà les Ordonnances que Moïse proposa… | …es qui ne sont pas de Moïse. Par exemple, ce qu'il dit, _Que ces Villes étaient au delà du Jourdain du côté de l'Orient ;_ et ce qu'on lit aux versets _44, 45, 46. Voilà les Ordonnances que Moïse proposa… |
| 0118 | verses[38].latin | …ationes maximas et fortiores te in introitu tuo : et introduceret te, daretque tibi terram earum in possessionem, … | …ationes maximas et fortiores te in introïtu tuo : et introduceret te, darétque tibi terram earum in possessionem, … |
| 0118 | verses[39].latin | … ergo hodie, et cogitato in corde tuo quod Dominus ipse sit Deus in cælo sursum, et in terra deorsum, et non sit alius. | … ergo hodie, et cogitato in corde tuo quòd Dominus ipse sit Deus in cœlo sursùm, et in terra deorsùm, et non sit alius. |
| 0118 | verses[41].french | …Villes au delà du Jourdain vers l'Orient. | …Villes au delà du Jourdain vers l'Orient, |
| 0118 | verses[41].latin | …ates trans Jordanem ad Orientalem plagam. | …ates trans Jordanem ad Orientalem plagam, |
| 0119 | footnotes[(a)].text | … naturel et des gens, livre 4, chapitre 1. | … naturel et des gens, livre 4, chapitre 2. |
| 0120 | commentary[4].french_commentary | …ainte, et fait partie des monts d'Hermon, Voyez, Deutéronome 3:8. | …ainte, et fait partie des monts d'Hermon. Voyez, Deutéronome 3:8. |

## f5d508c07 Deuteronomy step 8: checkpoint at 361 pages, restore four errata and repair note calls

670 fields.

| page | field | before | after |
|---|---|---|---|
| 0121 | commentary[2].latin_quote | VOCAVIT OMNEM ISRÆLEM. | VOCAVIT OMNEM ISRAELEM. |
| 0121 | verses[2].latin | Dominus Deus noster pepigit nobiscum foedus in Horeb. | Dominus Deus noster pepigit nobiscum fœdus in Horeb. |
| 0123 | verses[10].latin | …ia diligentibus me, et custodientibus precepta mea. | …ia diligentibus me, et custodientibus præcepta mea. |
| 0123 | verses[11].latin | …uia non erit impunitus, qui super re vana nomen ejus assumpserit. | …uia non erit impunitus, qui super re vanâ nomen ejus assumpserit. |
| 0123 | verses[8].latin | …tile, nec similitudinem omnium, quæ in cælo sunt desuper, et quæ in terra deorsum… | …tile, nec similitudinem omnium, quæ in cœlo sunt desuper, et quæ in terra deorsum… |
| 0124 | commentary[1].latin_quote | IDCIRCO PRÆCEPIT TIBI UT SERVARES DIEM SABBATHI… | IDCIRCÒ PRÆCEPIT TIBI UT SERVARES DIEM SABBATHI… |
| 0124 | verses[15].latin | Memento quod et ipse servieris in Ægypto, et eduxerit te inde Dominus Deus tuus in manu forti, et brachio extento. Idcirco præcepit tibi ut observares diem Sabbat… | Memento quòd et ipse servieris in Ægypto, et eduxerit te inde Dominus Deus tuus in manu forti, et brachio extento. Idcircò præcepit tibi ut observares diem Sabbat… |
| 0124 | verses[17].latin | Non occides. | Non occîdes. |
| 0124 | verses[18].latin | Neque moechaberis. | Neque mœchaberis. |
| 0124 | verses[19].latin | Furtumque non facies. | Furtúmque non facies. |
| 0124 | verses[20].latin | Nec loqueris contra proximum tuum falsum testimon… | Nec loquéris contra proximum tuum falsum testimon… |
| 0125 | commentary[2].french_commentary | …une longue addition, prise du chapitre 28:2 et suivants de ce Livre, touchant l'é… | …une longue addition, prise du chapitre 27:2 et suivants de ce Livre, touchant l'é… |
| 0125 | verses[22].latin | … ignis, et nubis, et caliginis voce magna, nihil addens amplius : et scripsit ea in duabus tabulis lap… | … ignis, et nubis, et caliginis voce magnâ, nihil addens ampliùs : et scripsit ea in duabus tabulis lap… |
| 0125 | verses[23].latin | Vos autem postquam audistis vocem de medio tenebrarum, et monte… | Vos autem postquàm audîstis vocem de medio tenebrarum, et monte… |
| 0125 | verses[24].latin | … de medio ignis, et probavimus hodie, quod loquente Deo cum homine, vixerit homo. | … de medio ignis, et probavimus hodie, quòd loquente Deo cum homine, vixerit homo. |
| 0126 | verses[25].latin | …is hic maximus ? Si enim audierimus ultra vocem Domini Dei nostri, moriemur. | …is hic maximus ? Si enim audierimus ultrà vocem Domini Dei nostri, moriemur. |
| 0126 | verses[27].latin | … dixerit Dominus Deus noster tibi : loquerisque ad nos, et nos audientes faciemus… | … dixerit Dominus Deus noster tibi : loquêrisque ad nos, et nos audientes faciemus… |
| 0126 | verses[28].latin | Quod cum audisset Dominus, ait ad me : Audivi v… | Quod cùm audisset Dominus, ait ad me : Audivi v… |
| 0126 | verses[31].latin | Tu vero hic sta mecum, et loquar tibi omnia mandat… | Tu verò hîc sta mecum, et loquar tibi omnia mandat… |
| 0127 | commentary[2].latin_quote | AUDI, ISRÆL. | AUDI, ISRAEL. |
| 0127 | verses[33].latin | … vester, ambulabitis ; ut vivatis et bene sit vobis, et protelentur dies in terra… | … vester, ambulabitis ; ut vivatis et benè sit vobis, et protelentur dies in terra… |
| 0128 | commentary[2].french_commentary | … qui la puisse diminuer. ^{(c)} _Nullum a se rivulum extra se duci patitur, cujus derivatione minuatur._ Enfin, aimer Dieu de tout son cœur, c'est l'aimer d'une manière désintéressée, se porter à le servir pour l'amour de lui-même ; c'est attacher son cœur à Dieu, parce qu'il est notre souverain bien, et notre dernière fin ; c'est avoir l'esprit occupé, et le cœur pénétré de ses grandeurs, et de ses bontés. Aimer Dieu _de toute son âme,_ c'est employer sa vie, ses sentiments, ses soins, sa santé, ses qualités de corps et d'esprit à son service, et vivre dans la disposition de lui sacrifier son sang, sa fortune, ses biens, son repos, sa réputation ; en un mot, tout ce qu'on estime le plus dans la vie. Enfin, d'aimer _de toutes ses forces,_ peut sign… | … qui la puisse diminuer. ^{(c)} _Nullum à se rivulum extra se duci patitur, cujus derivatione minuatur._ Enfin, aimer Dieu de tout son cœur, c'est l'aimer d'une manière désintéressée, se porter à le servir pour l'amour de lui-même ; c'est attacher son cœur à Dieu, parce qu'il est notre souverain bien, et notre dernière fin ; c'est avoir l'esprit occupé, et le cœur pénétré de ses grandeurs, et de ses bontés. Aimer Dieu _de toute son âme,_ c'est employer sa vie, ses sentiments, ses soins, sa santé, ses qualités de corps et d'esprit à son service, et vivre dans la disposition de lui sacrifier son sang, sa fortune, ses biens, son repos, sa réputation ; en un mot, tout ce qu'on estime le plus dans la vie. Enfin, l'aimer _de toutes ses forces,_ peut sign… |
| 0128 | verses[3].french | …soyez heureux, et que vous vous multipliez de plus en plus, selon la promesse qu… | …soyez heureux, et que vous vous multipliiez de plus en plus, selon la promesse qu… |
| 0129 | commentary[1].french_commentary | …er, à le servir, et à le faire connaître à tous ceux qui en sont capables : en sor… | …er, à le servir, et à le faire connaître, aimer, et servir de tous ceux qui en sont capables : en sor… |
| 0129 | commentary[3].french_commentary | …erre à force de coups : ^{(g)} ou, Vous ferez à leur égard comme une pierre à éguiser ; ^{(h)} vous leur répéterez souv… | …erre à force de coups : ^{(g)} ou, Vous serez à leur égard comme une pierre à aiguiser ; ^{(h)} vous leur répéterez souv… |
| 0129 | footnotes[(d)].text | בכל נסכך | בכל נכסך |
| 0129 | footnotes[(g)].text | Iud. de Dieu. | Louis de Dieu. |
| 0129 | footnotes[(h)].text | L'Hébreu à la lettre : vous les éguiserez. Horace se sert de la même comp… | L'Hébreu à la lettre : vous les aiguiserez. Horace se sert de la même comp… |
| 0130 | commentary[4].french_commentary | … à l'Épouse du Cantique : ^{(d)} _Mettez moi comme un sceau, comme une marque, su… | … à l'Épouse du Cantique : ^{(d)} _Mettez-moi comme un sceau, comme une marque, su… |
| 0130 | verses[10].latin | Cumque introduxerit te Dominus Deus tuus i… | Cúmque introduxerit te Dominus Deus tuus i… |
| 0130 | verses[11].french | …z point creusées, des vignes et des plans d'oliviers, que vous n'aurez point pla… | …z point creusées, des vignes et des plants d'oliviers, que vous n'aurez point pla… |
| 0130 | verses[8].latin | … ligabis ea quasi signum in manu tua, eruntque et movebuntur inter oculos tuos. | … ligabis ea quasi signum in manu tua, erúntque et movebuntur inter oculos tuos. |
| 0130 | verses[9].latin | Scribesque ea in limine et ostiis domus tuæ. | Scribésque ea in limine et ostiis domûs tuæ. |
| 0131 | commentary[1].french_commentary | …chet. Moïse veut qu'on lie ces préceptes sur la main, et qu'on y imprime le sceau. Vat… | …chet. Moïse veut qu'on lie ces préceptes, qu'on les enveloppe sur sa main, et qu'on y imprime le sceau. Vat… |
| 0131 | commentary[2].french_commentary | L'Hébreu porte ; ^{(a)} _Ils seront comme des totaphot entre vos yeux._ Les Septante ; ^{(b)} _ils seront immobiles devant vos yeux._… | L'Hébreu porte ^{(a)} : _Ils seront comme des totaphot entre vos yeux._ Les Septante ^{(b)} : _ils seront immobiles devant vos yeux._… |
| 0132 | verses[18].latin | …est et bonum in conspectu Domini, ut bene sit tibi : et ingressus possideas terra… | …est et bonum in conspectu Domini, ut benè sit tibi : et ingressus possideas terra… |
| 0132 | verses[19].french | … promettant d'exterminer de devant vous vos ennemis. | … promettant d'exterminer de devant vous tous vos ennemis. |
| 0132 | verses[20].latin | Cumque interrogaverit te filius tuus cras, dicens : Quid sibi volunt testimonia hæc, et cæremoniæ, atque judicia, quæ præcepit Dom… | Cùmque interrogaverit te filius tuus cras, dicens : Quid sibi volunt testimonia hæc, et ceremoniæ, atque judicia, quæ præcepit Dom… |
| 0133 | verses[24].latin | …et timeamus Dominum Deum nostrum, ut bene sit nobis cunctis diebus vitæ nostræ, s… | …et timeamus Dominum Deum nostrum, ut benè sit nobis cunctis diebus vitæ nostræ, s… |
| 0134 | commentary[3].french_commentary | …ues-uns de ces peuples aient été détruites, depuis le temps d'Abraham jusqu'à Moï… | …ues-uns de ces peuples aient été détruits, depuis le temps d'Abraham jusqu'à Moï… |
| 0134 | verses[1].latin | …es multas coram te, Hethæum et Gergezæum et, Amorrhæum, Chananæum, et Pherezæum, et Hevæum, et Jebusæum, septem gentes multo majoris numeri quam tu es, et robustiores te, | …es multas coram te, Hethæum et Gergezæum, et Amorrhæum, Chananæum, et Pheresæum, et Hevæum, et Jebusæum, septem gentes multò majoris numeri quàm tu es, et robustiores te, |
| 0135 | commentary[2].french_commentary | …a)} _misericordia in promptu, sed adversus omnes alios, hostile odium_. Mais il n… | …a)} _misericordia in promptu, sed adversùs omnes alios, hostile odium_. Mais il n… |
| 0136 | verses[4].latin | … ut magis serviat diis alienis : irascetur  que furor Domini, et delebit te cito. | … ut magis serviat diis alienis : irascetúrque furor Domini, et delebit te citò. |
| 0137 | commentary[2].french_commentary | …éjà ancienne dans le pays de Canaan. Joseph a voulu flatter les Romains, ^{(f)} lor… | …éjà ancienne dans le pays de Canaan. Josèphe a voulu flatter les Romains, ^{(f)} lor… |
| 0137 | commentary[3].french_commentary | …ur cela dans l'Exode, chapitre 19:5 et 6 Le peuple Juif a été choisi de Dieu, co… | …ur cela dans l'Exode, chapitre 19:5 et 6. Le peuple Juif a été choisi de Dieu, co… |
| 0137 | verses[5].french | … brûlez toutes leurs idoles en sculpture. | … brûlez toutes leurs idoles en sculpture ; |
| 0137 | verses[5].latin | Quin potius hæc facietis eis : Aras eorum subvertite, et confringite statuas, lucosque succidite, et sculptilia comburite. | Quin potiùs hæc facietis eis : Aras eorum subvertite, et confringite statuas, lucósque succidite, et sculptilia comburite. |
| 0138 | commentary[3].latin_quote | REDDENS ODENTIBUS SE STATIM. | REDDENS ODIENTIBUS SE STATIM. |
| 0138 | verses[10].latin | …erdat eos, et ultra non differat, protinus eis restituens quod merentur. | …erdat eos, et ultra non differat, protinùs eis restituens quod merentur. |
| 0138 | verses[7].latin | …s junctus est Dominus, et elegit vos ; cum omnibus sitis populis pauciores : | …s junctus est Dominus, et elegit vos ; cùm omnibus sitis populis pauciores : |
| 0139 | verses[14].latin | … Non erit apud te sterilis utriusque sexus, tam in hominibus, quam in gregibus tuis. | … Non erit apud te sterilis utriusque sexûs, tam in hominibus, quàm in gregibus tuis. |
| 0139 | verses[15].latin | Auferet Dominus a te omnem languorem : et infirmitates Æg… | Auferet Dominus à te omnem languorem : et infirmitates Æg… |
| 0140 | commentary[2].french_translation | De ces grandes tentations. | De ces grandes plaies. |
| 0140 | footnotes[(d)].text | …uos abnego nummos ; Et phtisis, et vomica putres, et dimidium crus Sunt tanti. Ov… | …uos abnego nummos ; Et phtisis, et vomicæ putres, et dimidium crus Sunt tanti. Ov… |
| 0140 | verses[17].latin | …n corde tuo : Plures sunt gentes istæ quam ego, quomodo potero delere eas ? | …n corde tuo : Plures sunt gentes istæ quàm ego, quomodo potero delere eas ? |
| 0140 | verses[19].latin | … oculi tui, et signa atque portenta, manumque robustam, et extentum brachium, ut … | … oculi tui, et signa atque portenta, manúmque robustam, et extentum brachium, ut … |
| 0141 | commentary[1].french_commentary | …lons, des guêpes ; d'un insecte avec un éguillon empoisonné, qui en voulait princ… | …lons, des guêpes ; d'un insecte avec un aiguillon empoisonné, qui en voulait princ… |
| 0141 | commentary[1].latin_quote | CRABONES MITTET. | CRABRONES MITTET. |
| 0141 | verses[22].latin | …Non poteris eas delere pariter : ne forte multiplicentur contra te bestiæ terræ. | …Non poteris eas delere pariter : ne fortè multiplicentur contra te bestiæ terræ. |
| 0141 | verses[23].latin | … tuo : et interficiet illos, donec penitus deleantur. | … tuo : et interficiet illos, donec penitùs deleantur. |
| 0142 | commentary[2].french_commentary | …riis Idolorum quæ apud Jamniam fuerunt, a quibus lex prohibet Judeos._ | …riis Idolorum quæ apud Jamniam fuerunt, à quibus lex prohibet Judæos._ |
| 0142 | verses[24].latin | …us tuas, et disperdes nomina eorum sub cælo : nullus poterit resistere tibi, done… | …us tuas, et disperdes nomina eorum sub cœlo : nullus poterit resistere tibi, done… |
| 0142 | verses[25].latin | …is tibi quidquam, ne offendas ; propterea quia abominatio est Domini Dei tui. | …is tibi quidquam, ne offendas ; proptereà quia abominatio est Domini Dei tui. |
| 0143 | verses[1].french | …s puissiez vivre, que vous vous multipliez _de plus en plus_, et que vous posséd… | …s puissiez vivre, que vous vous multipliiez _de plus en plus_, et que vous posséd… |
| 0144 | commentary[1].french_commentary | …que l'adversité. Voyez les versets 12-14 Enfin, après avoir guéri la présomption… | …que l'adversité. Voyez les versets 12-14. Enfin, après avoir guéri la présomption… |
| 0144 | commentary[2].french_commentary | … désert, en est une preuve. Il a sustente Moïse, et Élie, et Jésus-Christ sans qu… | … désert, en est une preuve. Il a sustenté Moïse, et Élie, et Jésus-Christ sans qu… |
| 0144 | verses[3].latin | Afflixit te penuria, et dedit tibi cibum manna, quod ignorabas tu et patres tui : ut ostenderet tibi quod non in solo pane vivat homo, sed in om… | Afflixit te penuriâ, et dedit tibi cibum manna, quod ignorabas tu et patres tui : ut ostenderet tibi quòd non in solo pane vivat homo, sed in om… |
| 0145 | footnotes[(c)].text | …tius, sur ce passage ; Jean Le Clerc ; Jansénius ; Drusius. | …tius, sur ce passage ; Jean Le Clerc ; Junius ; Drusius. |
| 0146 | commentary[1].french_commentary | …ur vous couvrir : _Vestis tua non veteraavit desuper te._ N'était-ce pas en effet… | …ur vous couvrir : _Vestis tua non veteravit desuper te._ N'était-ce pas en effet… |
| 0146 | footnotes[(b)].text | Exode 36:5 Plus offert populus quam necessarium est. | Exode 36:5 Plus offert populus quàm necessarium est. |
| 0148 | commentary[1].french_commentary | …enir ; le pays n'étant d'ailleurs arrosée d'aucune pluie. L'Arabie où les Hébreux… | …enir ; le pays n'étant d'ailleurs arrosé d'aucune pluie. L'Arabie où les Hébreux… |
| 0148 | footnotes[(c)].text | Ésaïe 20:17. | Ésaïe 60:17. |
| 0148 | verses[9].latin | …es panem tuum, et rerum omnium abundantia perfrueris : cujus lapides ferrum sunt, et de montibus ejus aeris metalla fodiuntur : | …es panem tuum, et rerum omnium abundantiâ perfruêris : cujus lapides ferrum sunt, et de montibus ejus æris metalla fodiuntur : |
| 0149 | verses[10].latin | Ut cum comederis, et satiatus fueris, benedic… | Ut cùm comederis, et satiatus fueris, benedic… |
| 0150 | footnotes[(d)].text | Luc 22:20 Similiter et calicem, postquam coenavit, etc. | Luc 22:20 Similiter et calicem, postquàm cœnavit, etc. |
| 0150 | verses[12].latin | Ne postquam comederis, et satiatus fueris, domos p… | Ne postquàm comederis, et satiatus fueris, domos p… |
| 0150 | verses[13].latin | Habuerisque armenta boum, et ovium greges, argenti et auri, cunctarumque rerum copiam, | Habuerísque armenta boum, et ovium greges, argenti et auri, cunctarúmque rerum copiam, |
| 0150 | verses[15].latin | …s, et scorpio, ac dipsas, et nullæ omnino aquæ : qui eduxit rivos de petra duriss… | …s, et scorpio, ac dipsas, et nullæ omninò aquæ : qui eduxit rivos de petra duriss… |
| 0151 | commentary[1].french_commentary | … par la queue, où il a quelquefois deux éguillons, qui sont creux, et remplis d'u… | … par la queue, où il a quelquefois deux aiguillons, qui sont creux, et remplis d'u… |
| 0152 | commentary[2].french_commentary | …ui est dit au verset 18. _Recorderis… quod ipse vires tibi præbuerit_. _Souvenez-… | …ui est dit au verset 18. _Recorderis… quòd ipse vires tibi præbuerit_. _Souvenez-… |
| 0152 | verses[17].french | …ras, qui m'ont procuré toutes ces choses. | …ras, qui m'ont procuré toutes ces choses ; |
| 0152 | verses[17].latin | …n corde tuo : Fortitudo mea et robur manus meæ, hæc mihi omnia præstiterunt ? | …n corde tuo : Fortitudo mea et robur manûs meæ, hæc mihi omnia præstiterunt : |
| 0152 | verses[18].latin | Sed recorderis Domini Dei tui, quod ipse vires tibi præbuerit, ut impleret… | Sed recorderis Domini Dei tui, quòd ipse vires tibi præbuerit, ut impleret… |
| 0152 | verses[19].latin | … adoraveris : ecce nunc prædico tibi, quod omnino dispereas. | … adoraveris : ecce nunc prædico tibi, quòd omninò dispereas. |
| 0153 | commentary[1].french_commentary | …i un mot lâché contre les Dieux, dit Joseph. ^{(b)} Que personne n'ait en particuli… | …i un mot lâché contre les Dieux, dit Josèphe. ^{(b)} Que personne n'ait en particuli… |
| 0153 | footnotes[(c)].text | …neve novos : sed ne advenas, nisi publice ascitos, privatim colunto. | …neve novos : sed ne advenas, nisi publicè ascitos, privatim colunto. |
| 0154 | verses[3].latin | Scies ergo hodie quod Dominus Deus tuus ipse transibit ante … | Scies ergo hodie quòd Dominus Deus tuus ipse transibit ante … |
| 0154 | verses[4].latin | Ne dicas in corde tuo, cum deleverit eos Dominus Deus tuus in conspectu tuo : Propter justitiam meam introduxit me Dominus ut terram hanc possiderem ; cum propter impietates suas istæ deletæ si… | Ne dicas in corde tuo, cùm deleverit eos Dominus Deus tuus in conspectu tuo : Propter justitiam meam introduxit me Dominus ut terram hanc possiderem ; cùm propter impietates suas istæ deletæ si… |
| 0155 | commentary[2].french_commentary | …leur pays les Israélites, pour sa gloire, il exige de ceux-ci une reconnaissance … | …leur pays les Israélites, pour sa gloire ; il exige de ceux-ci une reconnaissance … |
| 0155 | commentary[3].french_commentary | …à la lettre : ^{(a)} _Vous avez toujours._ | …à la lettre : ^{(a)} _Vous avez toujours_ |
| 0155 | verses[5].latin | …eas terras earum : sed quia egerunt impie, introeunte te deletæ sunt : et ut comp… | …eas terras earum : sed quia egerunt impiè, introeunte te deletæ sunt : et ut comp… |
| 0155 | verses[6].latin | Scito ergo quod non propter justitias tuas Dominus Deus tuus dederit tibi terram hanc optimam in possessionem, cum durissimæ cervicis sis populus. | Scito ergo quòd non propter justitias tuas Dominus Deus tuus dederit tibi terram hanc optimam in possessionem, cùm durissimæ cervicis sis populus. |
| 0155 | verses[7].latin | … Ægypto, usque ad locum istum, semper ad Dominum contendisti. | … Ægypto, usque ad locum istum, semper adversum Dominum contendisti. |
| 0155 | verses[9].french | … vous ; et que je demeurai toujours sur montagne pendant quarante jours et quara… | … vous ; et que je demeurai toujours sur la montagne pendant quarante jours et quara… |
| 0156 | verses[12].latin | …itque mihi : Surge, et descende hinc cito : quia populus tuus, quem eduxisti de Æ… | …itque mihi : Surge, et descende hinc citò : quia populus tuus, quem eduxisti de Æ… |
| 0156 | verses[13].latin | Rursumque ait Dominus ad me : Cerno quod populus iste duræ cervicis sit : | Rursumque ait Dominus ad me : Cerno quòd populus iste duræ cervicis sit : |
| 0156 | verses[14].latin | …teram eum, et deleam nomen ejus de sub coelo, et constituam te super gentem, quæ hac major et fortior sit. | …teram eum, et deleam nomen ejus de sub cœlo, et constituam te super gentem, quæ hâc major et fortior sit. |
| 0156 | verses[15].latin | …e ardente descenderem, et duas tabulas foederis utraque tenerem manu, | …e ardente descenderem, et duas tabulas fœderis utrâque tenerem manu, |
| 0156 | verses[16].latin | …ro, et fecisse vobis vitulum conflatilem ac deseruisse velociter viam ejus, quam… | …ro, et fecisse vobis vitulum conflatilem, ac deseruisse velociter viam ejus, quam… |
| 0157 | commentary[2].french_commentary | …ce chapitre, et au chapitre 10 verset 10 Après cette longue prière, Moïse ayant … | …ce chapitre, et au chapitre 10 verset 10. Après cette longue prière, Moïse ayant … |
| 0157 | verses[18].latin | Et procidi ante Dominum sicut prius, quadraginta diebus, et noctibus, pane… | Et procidi ante Dominum sicut priùs, quadraginta diebus, et noctibus, pane… |
| 0157 | verses[19].latin | …ui enim indignationem et iram illius, qua adversum vos concitatus, delere vos vol… | …ui enim indignationem et iram illius, quâ adversum vos concitatus, delere vos vol… |
| 0157 | verses[20].latin | Adversum Aaron quoque vehementer iratus, voluit… | Adversùm Aaron quoque vehementer iratus, voluit… |
| 0158 | verses[21].french | Je pris alors votre péché, c'est à dire, le veau que vous aviez fait ; et l… | Je pris alors votre péché, c'est-à-dire, le veau que vous aviez fait ; et l… |
| 0158 | verses[21].latin | …combussi, et in frusta comminuens, omninoque in pulverem redigens, projeci in tor… | …combussi, et in frusta comminuens, omninóque in pulverem redigens, projeci in tor… |
| 0159 | commentary[3].french_commentary | …eptante : ^{(c)} _Depuis le temps qu'il s'est fait connaître à vous._ On peut do… | …eptante : ^{(c)} _Depuis le temps qu'il a été connu de vous._ Ou, _qu'il s'est fait connaître à vous._ On peut do… |
| 0159 | footnotes[(a)].text | Psaume 77 Et tentaverunt Deum in cordibus suis, u… | Psaume 77. Et tentaverunt Deum in cordibus suis, u… |
| 0159 | verses[24].latin | Sed semper fuistis rebelles, a die qua nosse vos coepi. | Sed semper fuistis rebelles, à die quâ nosse vos coepi. |
| 0160 | verses[28].latin | Ne forte dicant habitatores terræ, de qua eduxisti nos : Non poterat Dominus introducere eos in terram, quam pollicitus est eis, et oderat illos : idcirco eduxit ut interficeret eos in solitudin… | Ne fortè dicant habitatores terræ, de qua eduxisti nos : Non poterat Dominus introducere eos in terram, quam pollicitus est eis, et oderat illos : idcircò eduxit ut interficeret eos in solitudin… |
| 0160 | verses[29].latin | Qui sunt populus tuus, et hereditas tua, quos eduxisti in fortitudin… | Qui sunt populus tuus, et hæreditas tua, quos eduxisti in fortitudin… |
| 0161 | verses[1].latin | …erunt, et ascende ad me in montem : faciesque arcam ligneam : | …erunt, et ascende ad me in montem : faciésque arcam ligneam : |
| 0161 | verses[2].latin | …abulis verba quæ fuerunt in his quas ante confregisti, ponesque eas in arca. | …abulis verba quæ fuerunt in his quas antè confregisti, ponésque eas in arca. |
| 0162 | commentary[1].french_commentary | en attendant qu'on en fit une plus riche, et plus précieuse. Ils… | en attendant qu'on en fît une plus riche, et plus précieuse. Ils… |
| 0162 | commentary[4].latin_quote | FILII AUTEM ISRÆL MOVERUNT CASTRA EX BEROTH FILIORUM JAC… | FILII AUTEM ISRAEL MOVERUNT CASTRA EX BEROTH FILIORUM JAC… |
| 0162 | verses[3].latin | Feci igitur arcam de lignis Settim. Cumque dolassem duas tabulas lapideas inst… | Feci igitur arcam de lignis Settim. Cúmque dolassem duas tabulas lapideas inst… |
| 0162 | verses[4].latin | Scripsitque in tabulis, juxta id quod prius scripserat, verba decem, quæ locutus e… | Scripsítque in tabulis, juxta id quod priùs scripserat, verba decem, quæ locutus e… |
| 0162 | verses[5].latin | Reversusque de monte, descendi, et posui tabula… | Reversúsque de monte, descendi, et posui tabula… |
| 0162 | verses[6].latin | Filii autem Israel moverunt castra ex Beroth filiorum Jac… | Filii autem Israël moverunt castra ex Beroth filiorum Jac… |
| 0163 | commentary[1].french_commentary | …sa harangue au peuple, dans le verset 10 Il est sans doute assez difficile de de… | …sa harangue au peuple, dans le verset 10. Il est sans doute assez difficile de de… |
| 0164 | commentary[2].french_translation | A Jétebatha, qui est une terre où il y a des e… | A Jétébatha, qui est une terre où il y a des e… |
| 0165 | verses[10].latin | Ego autem steti in monte, sicut prius, quadraginta diebus ac noctibus : exau… | Ego autem steti in monte, sicut priùs, quadraginta diebus ac noctibus : exau… |
| 0165 | verses[12].latin | Et nunc Israel, quid Dominus Deus tuus petit a te, nisi ut timeas Dominum Deum tuum, e… | Et nunc Israël, quid Dominus Deus tuus petit à te, nisi ut timeas Dominum Deum tuum, e… |
| 0166 | commentary[1].french_commentary | …ous promet toute sorte de biens, _Ut bene sit tibi,_ verset 13 Ce n'est pas qu'il ait besoin de vos services ; puisque tous les Cieux, toute la terre, et toutes les créatures sont à lui, verset 14. _En Domini Dei tui Coelum est, et Coelum Coeli, et terra, et omnia quæ in ea sunt._ Ce n'est donc que par un pur effet de sa bonté, qu'il a voulu choisir vos pères, et vous-mêmes, en vous séparant de toutes les nations, par une distinction toute gratuite, verset 15 _Et tamen patribus tuis conglutinatus e… | …ous promet toute sorte de biens, _Ut benè sit tibi,_ verset 13. Ce n'est pas qu'il ait besoin de vos services ; puisque tous les Cieux, toute la terre, et toutes les créatures sont à lui, verset 14. _En Domini Dei tui Coelum est, et Coelum Coeli, et terra, et omnia quæ in ea sunt._ Ce n'est donc que par un pur effet de sa bonté, qu'il a voulu choisir vos pères, et vous-mêmes, en vous séparant de toutes les nations, par une distinction toute gratuite, verset 15. _Et tamen patribus tuis conglutinatus e… |
| 0166 | verses[13].latin | Custodiasque mandata Domini, et cæremonias ejus, quas ego hodie præcipio tibi, ut bene tibi fit ? | Custodiásque mandata Domini, et cæremonias ejus, quas ego hodie præcipio tibi, ut benè tibi sit ? |
| 0167 | commentary[3].french_commentary | …u des Anges, et le Dominateur des Astres._ | …u des Anges, et le Dominateur des Astres,_ |
| 0167 | footnotes[(b)].text | Actes 7:51 Dura cervice, et incircumcisis cordibus et a… | Actes 7:51 Durâ cervice, et incircumcisis cordibus et a… |
| 0168 | commentary[2].french_commentary | Voyez ce qu'on a dit sur l'Exode 22:22 Dieu met les injures qu'on fait à la ve… | Voyez ce qu'on a dit sur l'Exode 22:22. Dieu met les injures qu'on fait à la ve… |
| 0168 | commentary[3].french_translation | Vous ne servirez, que lui seul. | Vous ne servirez que lui seul. |
| 0168 | verses[16].french | …rconcision du cœur, et ne vous endurcissiez pas davantage ; | …rconcision du cœur, et ne vous endurcissez pas davantage ; |
| 0168 | verses[16].latin | …, et cervicem vestram ne induretis amplius : | …, et cervicem vestram ne induretis ampliùs : |
| 0169 | commentary[3].french_commentary | L'Hébreu ; ^{(b)} _Gardez ce qu'il vous a ordonné de gard… | L'Hébreu ^{(b)} : _Gardez ce qu'il vous a ordonné de gard… |
| 0170 | commentary[1].french_commentary | …ans. Que le souvenir de ces choses passent de votre esprit dans le leur, et que de… | …ans. Que le souvenir de ces choses passe de votre esprit dans le leur, et que de… |
| 0170 | verses[2].latin | …magnalia ejus, et robustam manum, extentumque brachium ; | …magnalia ejus, et robustam manum, extentúmque brachium ; |
| 0170 | verses[4].latin | …omodo operuerint eos aquæ maris rubri, cum vos persequerentur, et deleverit eos D… | …omodo operuerint eos aquæ maris rubri, cùm vos persequerentur, et deleverit eos D… |
| 0171 | commentary[1].french_commentary | … suppléons, _vous le savez,_ du verset 2 sans cela cette phrase n'aurait point de … | … suppléons, _vous le savez,_ du verset 2. Sans cela cette phrase n'aurait point de … |
| 0171 | footnotes[(a)].text | …et domus vestræ : et passim ; domus Israel. | …et domus vestræ : et passim ; domus Israël. |
| 0171 | verses[6].latin | …antia eorum, quam habebant in medio Israel. | …antia eorum, quam habebant in medio Israël. |
| 0171 | verses[9].latin | Multoque in ea vivatis tempore : quam sub jur… | Multóque in ea vivatis tempore : quam sub jur… |
| 0172 | commentary[1].french_commentary | … avec vos pieds, comme un jardin potager_ Pour bien comprendre ce texte de Moïse… | … avec vos pieds, comme un jardin potager._ Pour bien comprendre ce texte de Moïse… |
| 0172 | footnotes[(b)].text | Pline, Histoire naturelle, livre 18 Si duodecim cubita non excessit, fames certa est ; nec minus, si sexdecim exuperavit. | Pline, Histoire naturelle, livre 18. Si duodecim cubita non excessit, fames certa est ; nec minùs, si sexdecim exuperavit. |
| 0172 | verses[11].latin | Sed montuosa est et campestris, de coelo expectans pluvias. | Sed montuosa est et campestris, de cœlo expectans pluvias. |
| 0172 | verses[12].latin | …per invisit, et oculi istius in ea sunt a principio anni usque ad finem ejus. | …per invisit, et oculi istius in ea sunt à principio anni usque ad finem ejus. |
| 0172 | verses[13].french | …ue je vous fais aujourd'hui, d'aimer le seigneur votre Dieu, et de le servir de t… | …ue je vous fais aujourd'hui, d'aimer le Seigneur votre Dieu, et de le servir de t… |
| 0173 | commentary[1].french_commentary | …es machines, comme on la lit dans Philon. ^{(a)} C'est, dit-il, une roue qu'un homme fai… | …es machines, comme on la lit dans Philon^{(a)}. C'est, dit-il, une roue qu'un homme fai… |
| 0173 | footnotes[(d)].text | …riam, et per universam Ægyptum, præterquam secundum Nili ripas, admodum difficilis est ; quoniam perpetuo instrumentis a bobus versatis haurienda est aqua ad ri… | …riam, et per universam Ægyptum, præterquàm secundùm Nili ripas, admodùm difficilis est ; quoniam perpetuò instrumentis à bobus versatis haurienda est aqua ad ri… |
| 0174 | commentary[1].french_commentary | …orah_, ^{(c)} qu'on entend de la pluie du Printemps, signifie la pluie de l'Automne. Il faut donner quelques preuves de ce … | …orah_, ^{(c)} qu'on entend de la pluie de l'Automne, signifie la pluie du Printemps. Il faut donner quelques preuves de ce … |
| 0174 | footnotes[(d)].text | Vindemiavit, לקש Tardavit. Job 11:14 Ita le Chaldéen. | Vindemiavit, לקש Tardavit. Job 24:6 Ita le Chaldéen. |
| 0175 | commentary[1].french_commentary | … nourriture, que l'Hébreu appelle _misphô,_ et qu'on portait en voyage sur sa mon… | … nourriture, que l'Hébreu appelle _mispho,_ et qu'on portait en voyage sur sa mon… |
| 0175 | commentary[2].french_commentary | …te : _Que votre cœur ne se dilate_^{(g)} | …te : _Que votre cœur ne se dilate_^{(g)}. |
| 0175 | footnotes[(a)].text | Belon, Observations, livre 1, chapitre 71 ; et Spon, Voyage d'Athènes, pages 109, 110. | Belon, Observations, livre 2, chapitre 71 ; et Spon, Voyage d'Athènes, pages 209, 210. |
| 0175 | verses[16].french | …our servir et adorer des dieux étrangers. | …our servir et adorer des dieux étrangers ; |
| 0175 | verses[16].latin | Cavete ne forte decipiatur cor vestrum, et recedatis a Domino, serviatisque diis alienis, et adoretis eos : | Cavete ne fortè decipiatur cor vestrum, et recedatis à Domino, serviatísque diis alienis, et adoretis eos : |
| 0175 | verses[17].latin | Iratusque Dominus claudat coelum, et pluviæ non descendant, nec terra det germen suum, pereatisque velociter de terra optima, quam Dom… | Iratúsque Dominus claudat coelum, et pluviæ non descendant, nec terra det germen suum, pereatísque velociter de terra optima, quam Dom… |
| 0176 | verses[19].french | … à vos enfants, afin qu'ils les méditent, _occupez-vous-en_ lorsque vous êtes ass… | … à vos enfants, afin qu'ils les méditent ; _occupez-vous-en_ lorsque vous êtes ass… |
| 0176 | verses[20].latin | Scribes ea super postes et januas domus tuæ : | Scribes ea super postes et januas domûs tuæ : |
| 0177 | verses[24].latin | … pes vester, vester erit. A deserto, et a Libano, a flumine magno Euphrate, usque ad mare o… | … pes vester, vester erit. A deserto, et à Libano, à flumine magno Euphrate, usque ad mare o… |
| 0178 | footnotes[(c)].text | Var. Malvenda ; Ainsworth. | Vatable ; Malvenda ; Ainsworth. |
| 0179 | footnotes[(d)].text | Monzon, Voyage, livre 1, chapitre 10. | Morizon, Voyage, livre 2, chapitre 10. |
| 0179 | verses[29].latin | Cum vero introduxerit te Dominus Deus tuus in te… | Cùm verò introduxerit te Dominus Deus tuus in te… |
| 0182 | commentary[4].french_commentary | …e vos Villes_ ; et de même, au verset 14 Dieu ne voulut pas fixer sa demeure dan… | …e vos Villes_ ; et de même, au verset 14. Dieu ne voulut pas fixer sa demeure dan… |
| 0182 | commentary[4].latin_quote | DE CUNCTIS TRIBUS VESTRIS. | DE CUNCTIS TRIBUBUS VESTRIS. |
| 0182 | footnotes[(c)].text | Voyez Genèse 28:19. | Voyez ce qu'on a dit sur la Genèse 28:19. |
| 0182 | verses[4].latin | Non facietis ita Domino Deo vestro. | Non facietis ita Domino Deo vestro : |
| 0183 | commentary[2].french_commentary | …. Les Septante semblent l'avoir entendu : ^{(g)} ici des louanges du Seigneur, et … | …. Les Septante semblent l'avoir entendu ^{(g)} ici des louanges du Seigneur, et … |
| 0183 | footnotes[(e)].text | Jérémie 7:12 et 2 Paralipomènes 6:5, 6 Voyez ci-après les verset 11 et 21 et les chapitres 14:23 et 16:2… | Jérémie 7:12 et 2 Paralipomènes 6:5, 6. Voyez ci-après les versets 11 et 21 et les chapitres 14:23 et 16:2… |
| 0184 | commentary[2].french_commentary | …-après les chapitres 15:10. 23:20. 28:20 On peut aussi l'expliquer en cet endroi… | …-après les chapitres 15:10. 23:20. 28:20. On peut aussi l'expliquer en cet endroi… |
| 0184 | commentary[3].latin_quote | …N FACIETIS IBI QUOD NOS HÎC FACIMUS HODIÉ, SINGULI QUOD SIBI RECTUM VIDETUR. | …N FACIETIS IBI QUOD NOS HÎC FACIMUS HODIE, SINGULI QUOD SIBI RECTUM VIDETUR. |
| 0184 | verses[8].latin | Non facietis ibi quæ nos hic facimus hodie, singuli quod sibi rectu… | Non facietis ibi quæ nos hîc facimus hodie, singuli quod sibi rectu… |
| 0185 | footnotes[(g)].text | Voyez Josué 5:10. | Voyez Fagius, Vatable, Grotius, Drusius, Jansénius. Voyez aussi Masius et Serarius sur Josué 5:10. |
| 0185 | verses[9].latin | Neque enim usque in presens tempus venistis ad requiem, et poss… | Neque enim usque in præsens tempus venistis ad requiem, et poss… |
| 0186 | commentary[2].french_commentary | Voyez le verset 6 Les anciens Interprètes Grecs avaient t… | Voyez le verset 6. Les anciens Interprètes Grecs avaient t… |
| 0187 | footnotes[(b)].text | Lévitique 17:1, 3-5. | Lévitique 17:3-5. |
| 0187 | verses[14].latin | Sed in eo, quem elegerit Dominus, in vna tribuum tuarum offeres hostias, et fa… | Sed in eo, quem elegerit Dominus, in una tribuum tuarum offeres hostias, et fa… |
| 0187 | verses[15].latin | …benedictionem Domini Dei tui, quam deditibi in urbibus tuis : sive immundum fuer… | …benedictionem Domini Dei tui, quam dedit tibi in urbibus tuis : sive immundum fuer… |
| 0188 | commentary[2].french_commentary | …le sang qu'on répandait, Lévitique 17:13 Mais on le répandait sans cérémonie, et… | …le sang qu'on répandait, Lévitique 17:13. Mais on le répandait sans cérémonie, et… |
| 0188 | commentary[3].french_commentary | …choisi, pour en faire des fêtes et des ré- | …choisi, pour en faire des fêtes et des re- |
| 0189 | commentary[2].french_commentary | …{(c)} que souvent sous le nom de premierné, l'Écriture entend ce qu'il y a de me… | …{(c)} que souvent sous le nom de premier-né, l'Écriture entend ce qu'il y a de me… |
| 0190 | footnotes[(b)].text | Verset 15, 16 Voyez Bonfrère. | Verset 15, 16. Voyez Bonfrère. |
| 0190 | verses[22].latin | …cut comeditur caprea et cervus, ita vesceris eis : et mundus et immundus in commu… | …cut comeditur caprea et cervus, ita vescêris eis : et mundus et immundus in commu… |
| 0190 | verses[23].latin | …uis enim eorum pro anima est : et idcirco non debes animam comedere cum carnibus … | …uis enim eorum pro anima est : et idcircò non debes animam comedere cum carnibus … |
| 0191 | verses[25].latin | Ut bene sit tibi, et filiis tuis post te, cum feceris quod placet in conspectu Domin… | Ut benè sit tibi, et filiis tuis post te, cùm feceris quod placet in conspectu Domin… |
| 0191 | verses[27].latin | …des in altari : carnibus autem ipse vesceris : | …des in altari : carnibus autem ipse vescêris : |
| 0191 | verses[28].latin | …audi omnia quæ ego præcipio tibi, ut bene sit tibi, et filiis tuis post te, in sempiternum, cum feceris quod bonum est et placitum in … | …audi omnia quæ ego præcipio tibi, ut benè sit tibi, et filiis tuis post te, in sempiternum, cùm feceris quod bonum est et placitum in … |
| 0191 | verses[29].latin | …ante faciem tuam gentes, ad quas ingredieris possidendas, et possederis eas, atqu… | …ante faciem tuam gentes, ad quas ingrediêris possidendas, et possederis eas, atqu… |
| 0191 | verses[30].latin | …erint introëunte subversæ, et requiras cæremonias earum, dicens : Sicut coluerunt… | …erint introëunte subversæ, et requiras ceremonias earum, dicens : Sicut coluerunt… |
| 0192 | commentary[3].french_commentary | Voyez ci-devant Deutéronome 4:2 N'y ajoutez rien, en faisant le contrai… | Voyez ci-devant Deutéronome 4:2. N'y ajoutez rien, en faisant le contrai… |
| 0192 | verses[32].latin | Quod præcipio tibi, hoc tantum facite Domino : nec addas quidquam, ne… | Quod præcipio tibi, hoc tantùm facite Domino : nec addas quidquam, ne… |
| 0193 | footnotes[(b)].text | …ïmonide, Traité Sanhédrin, chapitre 11, 22. | …ïmonide, Traité Sanhédrin, chapitre 11, 12. |
| 0194 | commentary[1].french_commentary | …it qu'un homme était vrai Prophète, lors qu'un autre vrai Prophète lui rendait té… | …it qu'un homme était vrai Prophète, lorsqu'un autre vrai Prophète lui rendait té… |
| 0195 | verses[4].french | … écoutez sa voix, servez-le, et attachez vous à lui seul. | … écoutez sa voix, servez-le, et attachez-vous à lui seul. |
| 0196 | verses[9].latin | Sed statim interficies. Sit primum manus tua super eum, et postea omnis populus mittat manum. | Sed statim interficies. Sit primùm manus tua super eum, et posteà omnis populus mittat manum. |
| 0198 | commentary[1].french_commentary | …deux témoins tenaient le linge dont on le stranglait. Il faut joindre à ce qui est dit ici, l'ordonnance, qui veut qu'on mène le coupable hors de la ville. ^{(a)} On vit la pratique de ce que Moïse ordonne, que les témoins jettent la première pierre au coupable, et qu'on le conduise hors de la ville, dans la mort de Saint Étienne, ^{(b)} premier Martyr de Jésus-Christ | …deux témoins tenaient le linge dont on l'étranglait. Il faut joindre à ce qui est dit ici, l'ordonnance, qui veut qu'on mène le coupable hors de la ville. ^{(a)} On vit la pratique de ce que Moïse ordonne, que les témoins jettent la première pierre au coupable, et qu'on le conduise hors de la ville, dans la mort de Saint Étienne, ^{(b)} premier Martyr de Jésus-Christ. |
| 0198 | verses[14].latin | Quære sollicite, et diligenter rei veritate perspecta, si inveneris certum esse quod dicitur,… | Quære solicitè, et diligenter rei veritate perspectâ, si inveneris certum esse quod dicitur,… |
| 0199 | commentary[2].french_commentary | …, jusqu'aux bêtes ; à plus forte raison sera-t-on mourir tout ce qu'il y a de per… | …, jusqu'aux bêtes ; à plus forte raison fera-t-on mourir tout ce qu'il y a de per… |
| 0201 | commentary[3].french_commentary | …ctitude rabbinique va jusqu'à douter si l'on pourra jamais en faire des jardins. ^… | …ctitude rabbinique va jusqu'à douter si on pourra jamais en faire des jardins. ^… |
| 0201 | verses[1].latin | Filii esto te Domini Dei vestri : non vos incidetis… | Filii estote Domini Dei vestri : non vos incidetis… |
| 0202 | commentary[2].french_commentary | …ez ce qu'on a dit sur le Lévitique 19:28 On peut aussi l'entendre, des incisions… | …ez ce qu'on a dit sur le Lévitique 19:28. On peut aussi l'entendre, des incisions… |
| 0202 | footnotes[(f)].text | Voyez Genèse 3. | Voyez ce qu'on a dit sur la Genèse 50:3. |
| 0203 | commentary[1].french_commentary | …coins de leurs têtes,_ comme parle Moïse. ^{(b)} Plutarque, ^{(c)} parlant des mêmes Ara… | …coins de leurs têtes,_ comme parle Moïse ^{(b)}. Plutarque, ^{(c)} parlant des mêmes Ara… |
| 0204 | verses[5].french | …èvre-cerf, le pygargue, l'oryx, le giraffe. | …èvre-cerf, le pygargue, l'oryx, le girafe. |
| 0205 | commentary[2].french_commentary | …yx, une seule corne au milieu du front. Appian semble lui en donner plusieurs. Pline dit, qu'il a le poil à rebours, et tourné vers la tête. On voit par Juvénal, ^{(d)} que l'on mangeait autrefois de cet animal. _Et Getulus Oryx hebeti lautissima cœna._ Horus l'Égyptien, dans ses Jéroglyphes, ^{(e)} dit, que cet animal a… | …yx, une seule corne au milieu du front. Oppien semble lui en donner plusieurs. Pline dit, qu'il a le poil à rebours, et tourné vers la tête. On voit par Juvénal, ^{(d)} que l'on mangeait autrefois de cet animal. _Et Getulus Oryx hebeti lautissima cœna._ Horus l'Égyptien, dans ses Hiéroglyphes, ^{(e)} dit, que cet animal a… |
| 0205 | commentary[3].french_commentary | …'en trouve que dans l'Inde Orientale, au delà du Gange. D'autres disent, qu'on n'en voit que dans l'Éthiopie ; mais plusieurs croient, que c'est un animal chimérique. Il y en a qui traduisent le Texte, par : _Caméléopard._ Ils disent, qu'il se trouve dans l'Abyssinie. Il a, dit-on, la tête et le col comme un Chameau, et la peau tachetée, comme un Léopard ; mais ses taches sont blanches, sur un fond roussâtre. Bochart^{(h)} ne croit pas que Moïse parle ici ni du Caméléopard, ni du Giraffe : car ces animaux étaient inconnus au… | …'en trouve que dans l'Inde Orientale, au-delà du Gange. D'autres disent, qu'on n'en voit que dans l'Éthiopie ; mais plusieurs croient, que c'est un animal chimérique. Il y en a qui traduisent le Texte, par : _Caméléopard._ Ils disent, qu'il se trouve dans l'Abyssinie. Il a, dit-on, la tête et le col comme un Chameau, et la peau tachetée, comme un Léopard ; mais ses taches sont blanches, sur un fond roussâtre. Bochart^{(h)} ne croit pas que Moïse parle ici ni du Caméléopard, ni du Girafe : car ces animaux étaient inconnus au… |
| 0205 | commentary[3].french_translation | Le Giraffe. | Le Girafe. |
| 0206 | commentary[3].french_commentary | Voyez Lévitique 11:5 L'Auteur de l'Épître qu'on a donnée sou… | Voyez Lévitique 11:5. L'Auteur de l'Épître qu'on a donnée sou… |
| 0206 | commentary[4].french_commentary | …, ni dans le Lévitique chapitre 11:9, 10 Mais Saint Barnabé dans son Épître, ^{(… | …, ni dans le Lévitique chapitre 11:9, 10. Mais Saint Barnabé dans son Épître, ^{(… |
| 0208 | verses[21].latin | … sanctus Domini Dei tui es. Non coques hædum in lacte matris suæ. | … sanctus Domini Dei tui es. Non coques hœdum in lacte matris suæ. |
| 0209 | commentary[1].french_commentary | …une nourriture plus solide. Juvénal, Satyre 11. _Hædulus, et toto grege mollior, inscius herbæ,_ _Necdum ausus virgas humilis mordere salicti._ _Qui plus lactis habet, quam sanguinis. …_ Mais nous croyons que Dieu défend de lui offrir la victime Paschale, tandis qu'elle tète encore. Voyez Exode 23:19 On pouvait offrir à Dieu les premiers-nés au bout de huit jours, Exode 22:30 On pouvait aussi faire d'autres offrandes d'animaux de cet âge, Lévitique 22:27 mais l'agneau, ou le chevreau Paschal, devait être sevré, _Masculus, annicu… | …une nourriture plus solide. Juvénal, Satire 11. _Hædulus, et toto grege mollior, inscius herbæ,_ _Necdum ausus virgas humilis mordere salicti._ _Qui plus lactis habet, quàm sanguinis. …_ Mais nous croyons que Dieu défend de lui offrir la victime Pascale, tandis qu'elle tète encore. Voyez Exode 23:19. On pouvait offrir à Dieu les premiers-nés au bout de huit jours, Exode 22:30. On pouvait aussi faire d'autres offrandes d'animaux de cet âge, Lévitique 22:27 mais l'agneau, ou le chevreau Pascal, devait être sevré, _Masculus, annicu… |
| 0209 | verses[23].french | … que son nom y soit invoqué, la dixième de votre froment, de votre vin, et de vo… | … que son nom y soit invoqué, la dixième partie de votre froment, de votre vin, et de vo… |
| 0209 | verses[24].latin | Cum autem longior fuerit via, et locus que… | Cùm autem longior fuerit via, et locus que… |
| 0209 | verses[25].latin | … in pretium rediges, portabisque manu tua, et proficisceris ad locum quem elegerit Dominus Deus … | … in pretium rediges, portabisque manu tuâ, et proficiscêris ad locum quem elegerit Dominus Deus … |
| 0210 | commentary[2].french_commentary | …ets 22-24, 28-29 et Deutéronome 26:12-13 Toute la différence qui est entre elles… | …ets 22-24, 28-29 et Deutéronome 26:12-13. Toute la différence qui est entre elles… |
| 0210 | footnotes[(a)].text | Voyez Deutéronome 26:12-13. | Voyez le verset 28 de ce chapitre et Deutéronome 26:12-13. |
| 0211 | commentary[1].french_commentary | …n la troisième et sixième année, on consommait ces dîmes sur les lieux, comme il est marqué aux versets 28 et 29 Voyez-en la pratique dans Tobie 1:7 Cette troisième année se prenait depuis… | …n la troisième et sixième année, on consumait ces décimes sur les lieux, comme il est marqué aux versets 28 et 29. Voyez-en la pratique dans Tobie 1:7. Cette troisième année se prenait depuis… |
| 0211 | footnotes[(b)].text | Rabbi Moses de Coizi, dans Munster. | Rabbi Moses de Cotzi, dans Munster. |
| 0211 | footnotes[(c)].text | … ; Grotius ; Bonfrère ; Fagius ; Drusius. | … ; Grotius ; Bonfrère ; Fagius ; Drusius, etc. |
| 0212 | footnotes[(a)].text | Cajetan ; Burgensis ; Pist. ; et d'autres. | Cajetan ; Burgensis ; Piscator ; et d'autres. |
| 0212 | verses[3].latin | A peregrino et advena exiges : civem et propinquum repetendi … | A peregrino et advenâ exiges : civem et propinquum repetendi … |
| 0213 | commentary[1].french_commentary | …e ; les festins qu'on faisait avec les dîmes, et quelques autres choses qui n'éta… | …e ; les festins qu'on faisait avec les décimes, et quelques autres choses qui n'éta… |
| 0213 | verses[4].latin | Et omnino indigens et mendicus non erit inter vos… | Et omninò indigens et mendicus non erit inter vos… |
| 0214 | commentary[1].french_commentary | …avoir trop peu pour les Étrangers ; quoi que la Loi, dans plusieurs occasions, or… | …avoir trop peu pour les Étrangers ; quoique la Loi, dans plusieurs occasions, or… |
| 0214 | footnotes[(a)].text | Mans. ; Fagius ; Vatable ; Oleaster. | Munster ; Fagius ; Vatable ; Oleaster. |
| 0215 | commentary[3].french_commentary | …si ce n'est en secret, et seulement lors que les aumônes qu'il reçoit des Hébreux… | …si ce n'est en secret, et seulement lorsque les aumônes qu'il reçoit des Hébreux… |
| 0216 | commentary[1].french_commentary | …aient à Rome. Juvénal, ^{(b)} _Cophino foenoque relicto, Arcanam Judæa tremens men… | …aient à Rome. Juvénal, ^{(b)} _Cophino fœnoque relicto, Arcanam Judæa tremens men… |
| 0216 | verses[9].latin | Cave ne forte subrepat tibi impia cogitatio, et dicas… | Cave ne fortè subrepat tibi impia cogitatio, et dicas… |
| 0217 | commentary[1].french_commentary | …de bonne foi, et libéralement, puisqu'ils les a comblé de ses bénédictions : il v… | …de bonne foi, et libéralement, puisqu'il les a comblé de ses bénédictions : il v… |
| 0217 | commentary[3].french_commentary | Quelque Exemplaires Latins portent : _In omni o… | Quelques Exemplaires Latins portent : _In omni o… |
| 0217 | verses[10].latin | Sed dabis ei : nec ages quippiam callide in ejus necessitatibus sublevandis : ut… | Sed dabis ei : nec ages quippiam callidè in ejus necessitatibus sublevandis : ut… |
| 0217 | verses[11].latin | …peres in terra habitationis tuæ : idcirco ego præcipio tibi, ut aperias manum fra… | …peres in terra habitationis tuæ : idcircò ego præcipio tibi, ut aperias manum fra… |
| 0218 | commentary[3].french_commentary | …reux pouvaient vendre leur liberté, lors qu'ils se trouvaient dans la dernière né… | …reux pouvaient vendre leur liberté, lorsqu'ils se trouvaient dans la dernière né… |
| 0218 | commentary[3].french_translation | Lors que votre frère vous aura été vendu. | Lorsque votre frère vous aura été vendu. |
| 0218 | verses[12].latin | Cum tibi venditus fuerit frater tuus Hebræ… | Cùm tibi venditus fuerit frater tuus Hebræ… |
| 0218 | verses[13].latin | …e donaveris, nequaquam vacuum abire patieris : | …e donaveris, nequaquam vacuum abire patiêris : |
| 0218 | verses[15].latin | Memento quod et ipse servieris in terra Ægypti, et liberaverit te Dominus Deus tuus ; et idcirco ego nunc præcipio tibi. | Memento quòd et ipse servieris in terra Ægypti, et liberaverit te Dominus Deus tuus ; et idcircò ego nunc præcipio tibi. |
| 0219 | commentary[5].latin_quote | …A MERCEDEM MERCENARII PER SEX ANNOS SERVVIVIT TIBI. | …A MERCEDEM MERCENARII PER SEX ANNOS SERVIVIT TIBI. |
| 0219 | verses[16].latin | Sin autem dixerit : Nolo egredi : eo quod diligat te, et domum tuam, et bene sibi apud te esse sentiat : | Sin autem dixerit : Nolo egredi : eò quòd diligat te, et domum tuam, et benè sibi apud te esse sentiat : |
| 0219 | verses[17].latin | …m, et perforabis aurem ejus in janua domus tuæ, et serviet tibi usque in æternum.… | …m, et perforabis aurem ejus in janua domûs tuæ, et serviet tibi usque in æternum.… |
| 0220 | verses[19].latin | …tis, et in ovibus tuis, quidquid est sexus masculini, sanctificabis Domino Deo tu… | …tis, et in ovibus tuis, quidquid est sexûs masculini, sanctificabis Domino Deo tu… |
| 0222 | commentary[1].french_commentary | …22 du même chapitre, et ici au verset 22 Ce qui montre clairement, qu'on ne les … | …22 du même chapitre, et ici au verset 22. Ce qui montre clairement, qu'on ne les … |
| 0222 | verses[22].latin | … urbis tuæ comedes illud : tam mundus quam immundus similiter vescentur eis, quasi caprea et cervo. | … urbis tuæ comedes illud : tam mundus quàm immundus similiter vescentur eis, quasi capreâ et cervo. |
| 0223 | commentary[2].french_commentary | …r dès le soir, en mangeant l'Agneau Paschal ; on les contraignit de hâter leur dé… | …r dès le soir, en mangeant l'Agneau Pascal ; on les contraignit de hâter leur dé… |
| 0223 | footnotes[(d)].text | …d solis occasum, quando egressus es de ÆGYPTO. | …d solis occasum, quando egressus es de Ægypto. |
| 0224 | commentary[1].french_commentary | …mières sont l'Agneau ou le Chevreau Paschal, qui s'immolaient, et qui se mangeaient par tous les Israélites le soir auquel commençait cette Fête. Les autres hosties, sont des bœufs ou des taureaux, qu'on immolait le jour de la Fête, et pendant l'octave, et qu'on offrait en holocauste : ainsi qu'il est ordonné dans les Nombres chapitre 28:19, 23-24 et comme on en voit la pratique bien marquée dans les Paralipomènes, ^{(b)} sous Ézéchias. Quelques-uns ^{(c)} croient que Moïse parle ici des victimes pacifiques, et de dévotion, qu'on immolait pendant l'octave de Pâque, et auxquels les particuliers pouvaient participer. C'est, dit-on, de ces sacrifices pacifiques dont veut parler l'Évangile, ^{(d)} lors qu'il dit que les Prêtres qui amenèrent Jésus à Pilate, ne voulurent pas entrer dans le Prétoire, de peur de contracter quelque souillure, et afin qu'ils pussent manger la Pâque. On suppose qu'alors l'Agneau Paschal était mangé dès la veille, et qu'ains… | …mières sont l'Agneau ou le Chevreau Pascal, qui s'immolaient, et qui se mangeaient par tous les Israélites le soir auquel commençait cette Fête. Les autres hosties, sont des bœufs ou des taureaux, qu'on immolait le jour de la Fête, et pendant l'octave, et qu'on offrait en holocauste : ainsi qu'il est ordonné dans les Nombres chapitre 28:19, 23-24 et comme on en voit la pratique bien marquée dans les Paralipomènes, ^{(b)} sous Ézéchias. Quelques-uns ^{(c)} croient que Moïse parle ici des victimes pacifiques, et de dévotion, qu'on immolait pendant l'octave de Pâque, et auxquels les particuliers pouvaient participer. C'est, dit-on, de ces sacrifices pacifiques dont veut parler l'Évangile, ^{(d)} lorsqu'il dit que les Prêtres qui amenèrent Jésus à Pilate, ne voulurent pas entrer dans le Prétoire, de peur de contracter quelque souillure, et afin qu'ils pussent manger la Pâque. On suppose qu'alors l'Agneau Pascal était mangé dès la veille, et qu'ains… |
| 0225 | commentary[2].french_commentary | …: _Vous êtes sortis de l'Égypte en grand hâte ;_ et il semble que c'est la vraie… | …: _Vous êtes sortis de l'Égypte en grande hâte ;_ et il semble que c'est la vraie… |
| 0225 | commentary[3].french_commentary | …ait choisi : on n'immolait l'Agneau Paschal que dans le Parvis du Temple ; ^{(g)}… | …ait choisi : on n'immolait l'Agneau Pascal que dans le Parvis du Temple ; ^{(g)}… |
| 0225 | verses[4].latin | … carnibus ejus quod immolatum est vespere in die prima, usque mane. | … carnibus ejus quod immolatum est vesperè in die prima, usque manè. |
| 0226 | commentary[1].french_commentary | …culté : mais on sait que du temps de Joseph, les Prêtres suffisaient à tout ce grand nombre. Leur habileté et leur grand usage dans leur profession ; la vaste étendue du parvis, la grandeur extraordinaire de l'Autel des Holocaustes, l'ordre qu'on gardait dans toute cette cérémonie, contribuaient à faire aisément et en peu d'heures, ce qui autrement aurait demandé beaucoup plus de temps. Il y a des Commentateurs^{(a)} qui soutiennent, que le précepte que nous lisons ici, ne regarde que le temps de paix, et lors que tout le peuple peut se trouver dans le lieu que le Seigneur a choisi ; mais que dans les temps de trouble, on pouvait faire la Pâque ailleurs, et là où se trouvait l'Arche. Par exemple, sous le règne d'Amon, prédécesseur de Josias, les Prêtres n'ayant point d'exercice de leur ministère dans le Temple de Jérusalem, avaient tiré l'Arche du Sanctuaire, et l'avaient emportée avec eux. Josias étant monté sur le Trône, ^{(b)} et voulant faire une Pâque solennelle, il leur ordonna de remettre l'Arche dans sa place ordinaire, et leur défendit de l'en ôter à l'avenir. Dira-t-on que pendant tout le temps de l'absence de l'Arche, et des Prêtres de Jérusalem, on ne célébra point la Pâque dans aucunes des villes de Juda ? C'est ce qui est a… | …culté : mais on sait que du temps de Josèphe, les Prêtres suffisaient à tout ce grand nombre. Leur habileté et leur grand usage dans leur profession ; la vaste étendue du parvis, la grandeur extraordinaire de l'Autel des Holocaustes, l'ordre qu'on gardait dans toute cette cérémonie, contribuaient à faire aisément et en peu d'heures, ce qui autrement aurait demandé beaucoup plus de temps. Il y a des Commentateurs^{(a)} qui soutiennent, que le précepte que nous lisons ici, ne regarde que le temps de paix, et lorsque tout le peuple peut se trouver dans le lieu que le Seigneur a choisi ; mais que dans les temps de trouble, on pouvait faire la Pâque ailleurs, et là où se trouvait l'Arche. Par exemple, sous le règne d'Amon, prédécesseur de Josias, les Prêtres n'ayant point d'exercice de leur ministère dans le Temple de Jérusalem, avaient tiré l'Arche du Sanctuaire, et l'avaient emportée avec eux. Josias étant monté sur le Trône, ^{(b)} et voulant faire une Pâque solennelle, il leur ordonna de remettre l'Arche dans sa place ordinaire, et leur défendit de l'en ôter à l'avenir. Dira-t-on que pendant tout le temps de l'absence de l'Arche, et des Prêtres de Jérusalem, on ne célébra point la Pâque dans aucune des villes de Juda ? C'est ce qui est a… |
| 0226 | footnotes[(b)].text | …nctuario Templi… Nequaquam enim eam ultra portabitis : nunc autem ministrate Domi… | …nctuario Templi… Nequaquam enim eam ultrà portabitis : nunc autem ministrate Domi… |
| 0226 | footnotes[(c)].text | בעבר בבוא השמש מועד צאתך ממצרים 70. ἐν τῷ καιρ… | בערב כבוא השמש מועד צאתך ממצרים 70. ἐν τῷ καιρ… |
| 0226 | verses[6].latin | … nomen ejus ibi : immolabis Phase vespere ad Solis occasum, quando egressus es de… | … nomen ejus ibi : immolabis Phase vesperè ad Solis occasum, quando egressus es de… |
| 0227 | commentary[1].french_translation | Vous la ferez cuire. Vous la ferez cuire. | Vous la ferez cuire. |
| 0227 | footnotes[(a)].text | Exode 12:8 Edent carnes nocte illa assas igni. 9 Non comedetis ex eo crudum quid, nec coctum aqua, sed tantum assum igni. | Exode 12:8 Edent carnes nocte illâ assas igni. 9 Non comedetis ex eo crudum quid, nec coctum aquâ, sed tantùm assum igni. |
| 0227 | footnotes[(b)].text | Rabbi Salomon ; Abinexra ; Kimhi, dans Bochart. Voyez 2 Parali… | Rabbi Salomon ; Abenezra ; Kimhi, dans Bochart. Voyez 2 Parali… |
| 0228 | commentary[1].french_commentary | …s aux jours de Fêtes, expliquent ce _mane consurgens_, du lendemain du septième jour de la Fête. Encore veulent-ils que ce jour-là-même fut appelé, _le jour de la retenue_ ; ^{(b)} parce que le peuple était, disent-ils, arrêté à Jérusalem, pour y faire ses aumônes et ses offrandes, qu'on avait attendu à recueillir jusqu'alors. Ils prétendent prouver qu'on demeurait sept jours entiers à la Fête de Pâque, par ce qui est dit dans les Paralipomènes, ^{(c)} _Que le peuple fit la solennité de la Pâque pendant sept jours_. Mais cela prouve-t-il que tout le peuple fut obligé à demeurer là ce nombre de jour… | …s aux jours de Fêtes, expliquent ce _manè consurgens_, du lendemain du septième jour de la Fête. Encore veulent-ils que ce jour-là-même fût appelé, _le jour de la retenue_ ; ^{(b)} parce que le peuple était, disent-ils, arrêté à Jérusalem, pour y faire ses aumônes et ses offrandes, qu'on avait attendu à recueillir jusqu'alors. Ils prétendent prouver qu'on demeurait sept jours entiers à la Fête de Pâque, par ce qui est dit dans les Paralipomènes, ^{(c)} _Que le peuple fit la solennité de la Pâque pendant sept jours_. Mais cela prouve-t-il que tout le peuple fût obligé à demeurer là ce nombre de jour… |
| 0228 | footnotes[(a)].text | …ins ; Ménochius ; Tirin ; Bonfrère ; et dans Fagius et Munster. | …ins ; Ménochius ; Tirin ; Bonfrère ; et les Hébreux dans Fagius et Munster. |
| 0229 | commentary[4].french_commentary | …rait pendant ces Fêtes selon sa dévotion ; pour en faire des festins en la présenc… | …rait pendant ces Fêtes selon sa dévotion, pour en faire des festins en la présenc… |
| 0229 | footnotes[(c)].text | Voyez numéro 11. | Voyez le verset 11. |
| 0229 | verses[10].latin | …omino Deo tuo, oblationem spontaneam manus tuæ, quam offeres juxta benedictionem … | …omino Deo tuo, oblationem spontaneam manûs tuæ, quam offeres juxta benedictionem … |
| 0229 | verses[9].latin | … hebdomadas numerabis tibi, ab ea die qua falcem in segetem miseris. | … hebdomadas numerabis tibi, ab ea die quâ falcem in segetem miseris. |
| 0230 | verses[12].latin | …uoniam servus fueris in Ægypto : custodiesque ac facies quæ præcepta sunt. | …uoniam servus fueris in Ægypto : custodiésque ac facies quæ præcepta sunt. |
| 0231 | verses[15].latin | … in loco quem elegerit Dominus : benedicetque tibi Dominus Deus tuus in cunctis f… | … in loco quem elegerit Dominus : benedicétque tibi Dominus Deus tuus in cunctis f… |
| 0231 | verses[17].latin | Sed offeret unusquisque secundum quod habuerit, juxta benedictionem Dom… | Sed offeret unusquisque secundùm quod habuerit, juxta benedictionem Dom… |
| 0232 | commentary[1].french_commentary | … cause de leur cruauté ; ^{(d)} _Adde quod Eunuchus nulla pietate movetur ;_ _Nec generi natisve … | … cause de leur cruauté ; ^{(d)} _Adde quòd Eunuchus nullâ pietate movetur ;_ _Nec generi natisve … |
| 0232 | footnotes[(a)].text | שפתים ושטרים | שפטים ושטרים |
| 0233 | commentary[1].french_commentary | puissent se trouver à la Synagogue le soir et le matin. Les vingt-trois Juges avaient leurs Tribunaux à la porte de la Ville, et à leurs pieds étaient trois rangs de Disciples, qui faisaient une étude particulière de la sagesse, et qui apprenaient la pratique, pour être en état de succéder, chacun à leur tour, aux Juges qui venaient à mourir. Dans les petits lieux qui avaient moins de cent vingt habitants, il n'y avait que trois Juges, ainsi qu'on l'a déjà remarqué. Ils exerçaient la Justice dans les lieux de leur Juridiction, avec la même autorité que les vingt-trois Juges : on leur conseillait toutefois, pour une plus grande sûreté, de prendre des Conseillers, ou Assesseurs, qui fussent jusqu'au nombre d'onze, ou de vingt et un, les trois y compris. Quelquefois les parties choisissaient trois Juges pour arbitres de leurs différents, même dans les Villes où il y avait une Chambre de vingt-trois Juges ; mais ces trois Juges ainsi choisis, n'étaient que pour l'exercice d'une Juridiction volontaire, et dans des cas singuliers. Croira qui voudra ces Remarques Rabbiniques : nous y ajoutons d'autant moins de créance, que Joseph ^{(a)} ne nous donne pas cette idée du … | pussent se trouver à la Synagogue le soir et le matin. Les vingt-trois Juges avaient leurs Tribunaux à la porte de la Ville, et à leurs pieds étaient trois rangs de Disciples, qui faisaient une étude particulière de la sagesse, et qui apprenaient la pratique, pour être en état de succéder, chacun à leur tour, aux Juges qui venaient à mourir. Dans les petits lieux qui avaient moins de cent vingt habitants, il n'y avait que trois Juges, ainsi qu'on l'a déjà remarqué. Ils exerçaient la Justice dans les lieux de leur Juridiction, avec la même autorité que les vingt-trois Juges : on leur conseillait toutefois, pour une plus grande sûreté, de prendre des Conseillers, ou Assesseurs, qui fussent jusqu'au nombre d'onze, ou de vingt et un, les trois y compris. Quelquefois les parties choisissaient trois Juges pour arbitres de leurs différends, même dans les Villes où il y avait une Chambre de vingt-trois Juges ; mais ces trois Juges ainsi choisis, n'étaient que pour l'exercice d'une Juridiction volontaire, et dans des cas singuliers. Croira qui voudra ces Remarques Rabbiniques : nous y ajoutons d'autant moins de créance, que Josèphe ^{(a)} ne nous donne pas cette idée du … |
| 0233 | verses[20].latin | Juste quod justum est persequeris, ut vivas et possideas terram, quam … | Justè quod justum est persequêris, ut vivas et possideas terram, quam … |
| 0235 | verses[2].french | Lorsqu'on aura trouvé parmi vous, dans une des… | Lorsque l'on aura trouvé parmi vous, dans une des… |
| 0235 | verses[2].latin | Cum reperti fuerint apud te intra unam por… | Cùm reperti fuerint apud te intra unam por… |
| 0237 | footnotes[(d)].text | …drins, livre 2, chapitre 13, article 11. | …drins, livre 2, chapitre 13, article 11. Voyez aussi Grotius, sur ce passage. |
| 0237 | footnotes[(e)].text | Grotius, sur ce passage ; et Akiba, dans Fagius ; et Maïmonide, dans … | Akiba, dans Fagius ; et Maïmonide, dans … |
| 0239 | commentary[1].french_commentary | …^{(b)} Les Hébreux l'entendent autrement. Lorsqu'il s'agira de discerner entre le… | …^{(b)} Les Hébreux l'entendent autrement : Lorsqu'il s'agira de discerner entre le… |
| 0240 | footnotes[(b)].text | Ita Gérard. et Juns. | Ita Gérard. et Jans. |
| 0240 | verses[9].latin | Veniesque ad sacerdotes Levitici generis, et ad judicem qui fuerit illo tempore : queresque ab eis, qui indicabunt tibi judicii… | Veniésque ad sacerdotes Levitici generis, et ad judicem qui fuerit illo tempore : quærésque ab eis, qui indicabunt tibi judicii… |
| 0241 | footnotes[(b)].text | …όπται πάντων καὶ δικασταὶ τῶν ἀμφισβητημάτων οἱ ἱερεῖς ἐτάχθησαν. | …όπται πάντων καὶ δικασταὶ τῶν ἀμφισβητημένων οἱ ἱερεῖς ἐτάχθησαν. |
| 0241 | footnotes[(d)].text | Ézéchiel 44:24 Et cum fuerit controversia, stabunt in judici… | Ézéchiel 44:24 Et cùm fuerit controversia, stabunt in judici… |
| 0242 | footnotes[(a)].text | 2 Paralipomènes 19:8. | 2 Paralipomènes 19:5. |
| 0242 | verses[11].latin | Juxta legem ejus ; sequerisque sententiam eorum, nec declinabis … | Juxta legem ejus ; sequêrisque sententiam eorum, nec declinabis … |
| 0242 | verses[12].latin | …etur homo ille, et auferes malum de Israel : | …etur homo ille, et auferes malum de Israël : |
| 0243 | commentary[2].french_commentary | … est soumise à la peine du retranchement… Alors celui qui était désobéissant, éta… | … est soumise à la peine du retranchement. Alors celui qui était désobéissant, éta… |
| 0243 | footnotes[(d)].text | Éditions de Sixte V, Royale, et de Plantin, de Paris et d'autres. | Éditions de Sixte V, Royale, et de Le Jay, de Paris et d'autres. |
| 0243 | verses[13].latin | Cunctusque populus audiens, timebit, ut nullus deinceps intumescat superbia. | Cunctúsque populus audiens, timebit, ut nullus deinceps intumescat superbiâ. |
| 0244 | verses[14].latin | Cum ingressus fueris terram, quam Dominus … | Cùm ingressus fueris terram, quam Dominus … |
| 0245 | commentary[1].french_commentary | … Les Princes qui succédèrent à Salomon, ne le firent qu'en faveur de la promesse… | … Les Princes qui succédèrent à Salomon, selon le droit de la naissance, ne le firent qu'en faveur de la promesse… |
| 0245 | commentary[2].french_commentary | …s que les Princes de son peuple fissent jamais de grandes expéditions militaires ; l'observance de ses Lois est presque incompatible avec le tumulte de la guerre ; de plus une cavalerie nombreuse serait à charge au peuple, et donnerait au Prince trop de fierté, et trop de co… | …s que les Princes de son peuple fissent toujours de grandes expéditions militaires ; l'observance de ses Lois étant presque incompatible avec le tumulte de la guerre ; de plus une cavalerie nombreuse aurait ruiné le peuple, et donné au Prince trop de fierté, et trop de co… |
| 0245 | verses[16].latin | Cumque fuerit constitutus, non multiplicabit sibi equos, nec reducet populum in Ægyptum, equitatus numero sublevatus, præsertim cum Dominus præceperit vobis, ut nequaquam amplius per eamdem viam revertamini. | Cúmque fuerit constitutus, non multiplicabit sibi equos, nec reducet populum in Ægyptum, equitatûs numero sublevatus, præsertim cùm Dominus præceperit vobis, ut nequaquàm ampliùs per eamdem viam revertamini. |
| 0246 | commentary[1].french_commentary | … y répandre les eaux du Nil. Ce fut, dit on, le Roi Sésostris qui fit faire tous … | … y répandre les eaux du Nil. Ce fut, dit-on, le Roi Sésostris qui fit faire tous … |
| 0246 | footnotes[(a)].text | … rabbins ; Rabbi Salomon ; Aben Ezra ; Bachai ; Nachmanni ; etc. | … rabbins ; Rabbi Salomon ; Aben Ezra ; Bechai ; Nachmanni ; etc. |
| 0246 | footnotes[(h)].text | …Uxor hebraïca, livre 1, chapitres 8 et 9 Voyez et Grotius et Drusius. | …Uxor hebraïca, livre 1, chapitres 8 et 9. Voyez aussi Grotius et Drusius. |
| 0247 | commentary[1].french_commentary | …Honoré, qui la leur défendirent en l'an 592. ^{(c)} Saint Justin le Martyr, ^{(d)} dit que de son temps, leurs Rabbins leur permettaient encore d'avoir quatre et cinq femmes à la fois. Léon de Modène dit qu'aujourd'hui les Juifs qui vivent dan… | …Honoré, qui la leur défendirent en l'an 393. ^{(c)} Saint Justin le Martyr, ^{(d)} dit que de son temps, leurs Rabbins leur permettaient encore d'avoir quatre et cinq femmes à la fois. Léon de Modène dit faussement, qu'aujourd'hui les Juifs qui vivent dan… |
| 0248 | commentary[1].french_commentary | …lheur des Princes et des Sujets. Il est presque impossible que les Rois fassent de ces amas d'or… | …lheur des Princes et des Sujets. Il est difficile que les Rois fassent de ces amas d'or… |
| 0248 | footnotes[(d)].text | …, quod ille digesserat coram filiis Israel. | …, quod ille digesserat coram filiis Israël. |
| 0248 | verses[18].latin | Postquam autem sederit in solio regni sui, describet sibi Deuteronomium legis hujus in volumine, accipiens exemplar a sacerdotibus Leviticæ tribus : | Postquàm autem sederit in solio regni sui, describet sibi Deuteronomium legis hujus in volumine, accipiens exemplar à sacerdotibus Leviticæ tribus : |
| 0248 | verses[19].latin | Et habebit secum, legetque illud omnibus diebus vitæ suæ, ut d… | Et habebit secum, legétque illud omnibus diebus vitæ suæ, ut d… |
| 0249 | commentary[1].french_commentary | …es Gloses et les Commentaires ; d'Alfrede Roi d'Angleterre, qui écrivit deux fois… | …es Gloses et les Commentaires ; d'Alfred Roi d'Angleterre, qui écrivit deux fois… |
| 0249 | footnotes[(d)].text | …suerunt ei diadema et testimonium, dederuntque in manu ejus tenendam legem. | …suerunt ei diadema et testimonium, dederúntque in manu ejus tenendam legem. |
| 0249 | footnotes[(h)].text | Panormitain, livre 2. | Panormita, livre 2. |
| 0249 | verses[20].latin | …re regnet ipse, et filii ejus super Israel. | …re regnet ipse, et filii ejus super Israël. |
| 0251 | footnotes[(e)].text | Voyez Exode 29:27, 28 Lévitique 7:32, 34 et passim. | Voyez Exode 29:27, 28 ; Lévitique 7:32, 34 et passim. |
| 0251 | verses[3].latin | Hoc erit judicium sacerdotum a populo, et ab his qui offerunt victimas… | Hoc erit judicium sacerdotum à populo, et ab his qui offerunt victimas… |
| 0252 | commentary[1].french_commentary | …ventricule des animaux qui ruminent. Joseph^{(c)} reconnaît aussi l'usage de donner aux Prêtres quelque chose des animaux que l'on tue pour son usage ; mais il ne met que l'épaule droite et la poitrine, comme dans les sacrifices pacifiques. On peut voir ce que nous avons dit sur le Lévitique, 17:3-5 Et quant au texte de ce passage, voici comme on le peut traduire : ^{(d)} _Voici le droit des Prêtres, qu'ils recevront du peuple, de tous ceux qui tuent un animal, soit que ce soit un bœuf, ou une brebis, il donnera au Prêtre, l'épaule, les mâchoires, et le ventricule._ Les mêmes termes qui sont ici traduits dans la Vulgate, par : _Ab his qui offerunt victimas : Ceux qui offrent des victimes_ ; sont mis ailleurs pour, tuer des animaux pour un festin. | …ventricule des animaux qui ruminent. Josèphe^{(c)} reconnaît aussi l'usage de donner aux Prêtres quelque chose des animaux que l'on tue pour son usage ; mais il ne met que l'épaule droite et la poitrine, comme dans les sacrifices pacifiques. On peut voir ce que nous avons dit sur le Lévitique, 17:3-5. Et quant au texte de ce passage, voici comme on le peut traduire : ^{(d)} _Voici le droit des Prêtres, qu'ils recevront du peuple, de tous ceux qui tuent un animal, soit que ce soit un bœuf, ou une brebis, il donnera au Prêtre, l'épaule, les mâchoires, et le ventricule._ Les mêmes termes qui sont ici traduits dans la Vulgate, par : _Ab his qui offerunt victimas : Ceux qui offrent des victimes_ ; sont mis ailleurs ^{(e)} pour, tuer des animaux pour un festin. |
| 0252 | commentary[2].french_commentary | …t au Temple à la Fête de la Pentecôte ; ^{(e)} mais ce n'est point de celles-là dont il… | …t au Temple à la Fête de la Pentecôte ; mais ce n'est point de celles-là dont il… |
| 0252 | footnotes[(d)].text | … מאת זבחי הזבח אם שור אם שה ונתן לכהן הזדע והלחיים והקבה | … מאת זבחי הזבח אם שור אם שה ונתן לכהן הזרע והלחיים והקבה |
| 0253 | commentary[3].french_commentary | … négligé, il ordonna que les Prêtres et et les Lévites serviraient par quartier, ^{… | … négligé, il ordonna que les Prêtres et les Lévites serviraient par quartier, ^{… |
| 0253 | footnotes[(b)].text | 1 Paralipomènes 23:24-25 et suivants. | 1 Paralipomènes 23, 24, 25 et suivants. |
| 0254 | commentary[2].french_commentary | …r du Temple, ou sur les décimes attribués au Grand-Prêtre. | …r du Temple, ou sur les décimes attribuées au Grand-Prêtre. |
| 0254 | commentary[3].latin_quote | …UOD IN URBE SUA, EX PATERNA EI SUCCESSIO NE DEBETUR. | …UOD IN URBE SUA, EX PATERNA EI SUCCESSIONE DEBETUR. |
| 0254 | footnotes[(c)].text | …Nicolas de Lyre ; Vatable ; Bonfrère ; Fst. ; Ainsworth ; et la plupart des autres. | …Nicolas de Lyre ; Vatable ; Bonfrère ; Fagius ; Ainsworth ; et la plupart des autres. |
| 0255 | commentary[2].french_commentary | … est puni de mort dans le Lévitique 20:2 Mais le second, dont il est parlé ici, … | … est puni de mort dans le Lévitique 20:2. Mais le second, dont il est parlé ici, … |
| 0255 | footnotes[(b)].text | Les rabbins ; Rabbi Salomon ; Kimhi ; et Aben Ezra, da… | Rabbi Salomon ; Kimhi ; et Aben Ezra, da… |
| 0256 | commentary[1].french_commentary | …rlent de cette cruelle coutume. Sophocles, ^{(f)} Platon, ^{(g)} Ennius, ^{(h)} Plutarque, ^{(i)} Quinte-Curce, Silius Italicus, ^{(k)} Lactance, ^{(l)} Minutius, ^{(m)} Tertullien, ^{(n)} Saint Augustin, ^{(o)} Saint Jérôme, ^{(p)} et plusieurs autres, la reconnaissent unanimement ; et si l'on trouve dans l'Histoire, que quelquefois on s'est contenté de faire passer entre deux feux, ou de faire sauter par-dessus les flammes, des personnes qu'on voulait purifier, ce ne peut être qu'un reste de l'ancienne et cruelle pratique qui régnait auparavant, de les faire brûler dans le feu ; de même qu'on a vu un sacrifice d'une biche substitué à celui d'une fille, à Laodicée de Syrie ; ^{(q)} et celui d'un bœuf au sacrifice d'un homme, dans l'Île de Chypre ; et des hommes de cire, immolés au lieu d'hommes vivants et réels, dans l'Égypte ; et un flambeau qu'on précipitait dans le Tybre à Rome, en la place d'un homme, ^{(r… | …rlent de cette cruelle coutume. Sophocle, ^{(f)} Platon, ^{(g)} Ennius, ^{(h)} Plutarque, ^{(i)} Quinte-Curce, Silius Italicus, ^{(k)} Lactance, ^{(l)} Minutius, ^{(m)} Tertullien, ^{(n)} Saint Augustin, ^{(o)} Saint Jérôme, ^{(p)} et plusieurs autres, la reconnaissent unanimement ; et si l'on trouve dans l'Histoire, que quelquefois on s'est contenté de faire passer entre deux feux, ou de faire sauter par-dessus les flammes, des personnes qu'on voulait purifier, ce ne peut être qu'un reste de l'ancienne et cruelle pratique qui régnait auparavant, de les faire brûler dans le feu ; de même qu'on a vu un sacrifice d'une biche substitué à celui d'une fille, à Laodicée de Syrie ; ^{(q)} et celui d'un bœuf au sacrifice d'un homme, dans l'Île de Chypre ; et des hommes de cire, immolés au lieu d'hommes vivants et réels, dans l'Égypte ; et un flambeau qu'on précipitait dans le Tibre à Rome, en la place d'un homme, ^{(r… |
| 0256 | footnotes[(b)].text | …38 Obtulerunt eis ad devorandum. 39. … Cumque immolarent filios suos idolis suis. | …38 Obtulerunt eis ad devorandum. 39. … Cúmque immolarent filios suos idolis suis. |
| 0256 | footnotes[(e)].text | … 18. 21 et 27. 20. 2. 23 et hic, verset 22. | … 18. 21 et 27. 20. 2. 23 et hic, verset 12. |
| 0257 | commentary[3].french_commentary | …pliqués sur cela dans le Lévitique 19:26 On peut l'entendre des Devins par l'ins… | …pliqués sur cela dans le Lévitique 19:26. On peut l'entendre des Devins par l'ins… |
| 0257 | commentary[4].french_commentary | Les Septante ^{(l)} l'entendent, aussibien que la Vulgate, des divinations qui… | Les Septante ^{(l)} l'entendent, aussi bien que la Vulgate, des divinations qui… |
| 0257 | footnotes[(g)].text | Abenexra. Kimchi. | Abenezra. Kimchi. |
| 0258 | commentary[3].french_commentary | …s serez humiliée, vous parlerez comme de-dessous la terre, vos paroles en sortiro… | …s serez humiliée, vous parlerez comme de dessous la terre, vos paroles en sortiro… |
| 0259 | footnotes[(d)].text | תמים תהיה עים יהוה אלהיך On voit par les Proverbes 2… | תמים תהיה עם יהוה אלהיך On voit par les Proverbes 2… |
| 0262 | verses[16].latin | Ut petisti à Domino Deo tuo in Horeb, quando co… | Ut petîsti à Domino Deo tuo in Horeb, quando co… |
| 0263 | commentary[1].latin_quote | UT PETISTI A DOMINO DEO TUO IN OREB. | UT PETÎSTI A DOMINO DEO TUO IN OREB. |
| 0263 | verses[21].french | Que si vous dites en vous même : Comment puis je discerner une parole que le Seigneur … | Que si vous dites en vous-même : Comment puis-je discerner une parole que le Seigneur … |
| 0264 | commentary[1].french_commentary | … comme on l'a vu sur le Deutéronome 13:2 Mais c'est une preuve incontestable, qu… | … comme on l'a vu sur le Deutéronome 13:2. Mais c'est une preuve incontestable, qu… |
| 0264 | footnotes[(a)].text | Jonas 3. 10 Et vidit Dominus opera eorum, quia conv… | Jonas 3:10. Et vidit Dominus opera eorum, quia conv… |
| 0265 | commentary[2].french_commentary | …s Og et Séhon, comme on l'a vu ci-devant, ^{(a)} il ordonne ici, qu'outre ces trois Villes qu'il avait marquées à l'Orient du Jourdain, on en établit encore trois autres, au couchant de ce fleuve, lors qu'on aurait fait la conquête de la Terr… | …s Og et Séhon, comme on l'a vu ci-devant ^{(a)}. Il ordonne ici, qu'outre ces trois Villes qu'il avait marquées à l'Orient du Jourdain, on en établît encore trois autres, au couchant de ce fleuve, lorsqu'on aurait fait la conquête de la Terr… |
| 0265 | commentary[3].french_commentary | On a déjà parlé sur le chapitre 11:6 des Nombres des précautions qu'on app… | On a déjà parlé sur le chapitre 35:6 des Nombres des précautions qu'on app… |
| 0266 | verses[4].latin | …serit proximum suum nesciens, et qui heri et nudiustertius nullum contra eum odium habuisse compr… | …serit proximum suum nesciens, et qui herì et nudiustertiùs nullum contra eum odium habuisse compr… |
| 0266 | verses[5].latin | …in silvam ad ligna cædenda, et in succissione lignorum securis fugerit manu, ferr… | …in silvam ad ligna cædenda, et in succisione lignorum securis fugerit manu, ferr… |
| 0267 | commentary[3].french_commentary | …ble insinuer qu'ils ne seraient jamais eu la peine de faire cet établissement, pa… | …ble insinuer qu'ils ne seraient jamais en la peine de faire cet établissement, pa… |
| 0268 | commentary[3].latin_quote | AUFERES INNOXIUM SANGUINEM DE ISRÆL. | AUFERES INNOXIUM SANGUINEM DE ISRAEL. |
| 0268 | verses[13].latin | …s, et auferes innoxium sanguinem de Israel, ut bene sit tibi. | …s, et auferes innoxium sanguinem de Israël, ut benè sit tibi. |
| 0269 | commentary[1].french_commentary | …els, ou par des amendes pécuniaires. Joseph ^{(e)} a pris cette Loi dans un sens assez singulier : Il dit, _qu'il n'est pas permis de changer les bornes ni de la terre des Israélites, ni de celle de leurs voisins, avec qui ils sont en paix ; mais qu'il faut les laisser dans l'état où elles sont, comme ayant été placées par l'ordre de Dieu même. Car l'envie que des hommes avares ont d'étendre leurs limites, est une source de guerres et de divisions ; et quiconque est capable de lever les bornes des terres, n'est pas éloigné de la disposition de transgresser toutes les autres Lois._ La Religion et le respect des Anciens envers les bornes des héritages, a été si loin, qu'ils leur ont offert des sacrifices et des offrandes. Denys d'Halycarnasse nous apprend, que Numa Pompilius Roi des Romains, ordonna qu'on présenterait aux bornes, de la bouillie, des gâteaux, et des prémices des fruits. Ovide assure qu'on leur immolait un agneau, et qu'on les arrosait de son sang. ^{(f)} | …els, ou par des amendes pécuniaires. Josèphe ^{(e)} a pris cette Loi dans un sens assez singulier : Il dit, _qu'il n'est pas permis de changer les bornes ni de la terre des Israélites, ni de celle de leurs voisins, avec qui ils sont en paix ; mais qu'il faut les laisser dans l'état où elles sont, comme ayant été placées par l'ordre de Dieu même. Car l'envie que des hommes avares ont d'étendre leurs limites, est une source de guerres et de divisions ; et quiconque est capable de lever les bornes des terres, n'est pas éloigné de la disposition de transgresser toutes les autres Lois._ La Religion et le respect des Anciens envers les bornes des héritages, a été si loin, qu'ils leur ont offert des sacrifices et des offrandes. Denys d'Halicarnasse nous apprend, que Numa Pompilius Roi des Romains, ordonna qu'on présenterait aux bornes, de la bouillie, des gâteaux, et des prémices des fruits. Ovide assure qu'on leur immolait un agneau, et qu'on les arrosait de son sang ^{(f)} : |
| 0270 | commentary[1].french_commentary | _Spargitur et caso communis terminus agno._ Juvénal nous… | _Spargitur et cæso communis terminus agno._ Juvénal nous… |
| 0270 | commentary[2].french_commentary | …faire serment, qu'il ne doit rien ^{(b)} | …faire serment, qu'il ne doit rien ^{(b)}. |
| 0270 | footnotes[(e)].text | כי יקום עד המס באיש לענות בו סרה | כי יקום עד חמס באיש לענות בו סרה |
| 0271 | commentary[1].french_commentary | …que soit la faute ou le crime, verset 15 On peut voir dans Démosthènes^{(a)} les étranges cérémonies qu'on emp… | …que soit la faute ou le crime, verset 15. On peut voir dans Démosthène^{(a)} les étranges cérémonies qu'on emp… |
| 0271 | commentary[2].french_commentary | …uite fait voir que l'accusation dont il est parlé ici, n'est pas seulement de l'idolâtrie ou … | …uite fait voir que l'accusation dont il s'agit, n'est pas seulement de l'idolâtrie ou … |
| 0272 | verses[1].latin | …jorem quàm tu habeas, adversarii exercitus multitudinem ; non timebis eos, quia D… | …jorem quàm tu habeas, adversarii exercitûs multitudinem ; non timebis eos, quia D… |
| 0273 | commentary[1].french_commentary | …passassent comme le dit Moïse, quoique n'en voyions pas la pratique dans les gue… | …passassent comme le dit Moïse, quoique nous n'en voyions pas la pratique dans les gue… |
| 0275 | commentary[1].french_commentary | … nommé, _la Maison_, par excellence. Joseph dit, qu'on ne pouvait contraindre personne à aller la guerre, qu'un an après qu'il avait commencé à loger dans sa nouvelle maison ; c'est aussi le sentiment des Rabbins, ^{(a)} qui se fondent sur ce qui est dit ci-après au Chapitre 24 verset 5 de ce Livre, que le nouveau marié demeurera un an avec sa femme, sans être obligé à aller la guerre ; ils en infèrent, que celui … | … nommé, _la Maison_, par excellence. Josèphe dit, qu'on ne pouvait contraindre personne à aller à la guerre, qu'un an après qu'il avait commencé à loger dans sa nouvelle maison ; c'est aussi le sentiment des Rabbins, ^{(a)} qui se fondent sur ce qui est dit ci-après au Chapitre 24 verset 5 de ce Livre, que le nouveau marié demeurera un an avec sa femme, sans être obligé à aller à la guerre ; ils en infèrent, que celui … |
| 0275 | footnotes[(c)].text | Deutéronome 6:9, 11, 20. | Deutéronome 6:9 et 11:20. |
| 0275 | verses[6].french | Y-a-t-il quelqu'un qui ait planté une vigne, et qui ne l'ait pas encore mis en l'état où tout le monde puisse mange… | Y a-t-il quelqu'un qui ait planté une vigne, et qui ne l'ait pas encore mise en l'état où tout le monde puisse mange… |
| 0276 | commentary[1].french_commentary | …nes et ordinaires, par opposition à la sainteté de la quatrième. Jonathan, et qu… | …nes et ordinaires, par opposition à la souillure des trois premières années, et à la sainteté de la quatrième. Jonathan, et qu… |
| 0276 | verses[7].latin | …dat et revertatur in domum suam, ne forte moriatur in bello, et alius homo accipi… | …dat et revertatur in domum suam, ne fortè moriatur in bello, et alius homo accipi… |
| 0277 | commentary[1].french_commentary | …ins. ^{(d)} Voyez ci-devant, le verset 2 Mais ceux qui en jouissaient, étaient e… | …ins. ^{(d)} Voyez ci-devant, le verset 2. Mais ceux qui en jouissaient, étaient e… |
| 0277 | footnotes[(b)].text | Philon, Des sacrifices. | Philon, Du courage. |
| 0278 | commentary[2].french_commentary | …ion qui se remarque entre les versets 10:11-14 de ce chapitre, avec les quatre versets suivants, fait bien voir que Dieu mettait une grande différence entre les peuples éloignés de la terre de Canaan, et les Cananéens. Il veut qu'on offre la paix aux premiers, et qu'au cas qu'ils s'opiniâtrent à faire la guerre, on mette à mort tous les mâles qu'on prendra dans leur pays ; mais qu'on réserve tout le butin, les femmes, et les enfants. Mais pour les Cananéens, il ne dit pas un mot qui insinue qu'il prétende, qu'on leur offre la paix. Il dit qu'on leur fera une guerre sanglante ; qu'on fera mourir tout ce qui a vie ; femmes, enfants, bestiaux. Il défend de faire alliance avec eux, ^{(c)} d'épouser de leurs filles ; enfin peut-on rien de plus clair que ce qu'on lit ici au verset 15. Après avoir dit qu'on offrira la paix aux villes qu'on voudra assiéger, et après avoir prescrit la manière dont on usera envers elles, Moïse conclut ainsi : _C'est ainsi que vous userez envers toutes les villes qui son… | …ion qui se remarque entre les versets 10, 11, 12, 13 et 14 de ce chapitre, avec les quatre versets suivants, fait bien voir que Dieu mettait une grande différence entre les peuples éloignés de la terre de Canaan, et les Cananéens. Il veut qu'on offre la paix aux premiers, et qu'au cas qu'ils s'opiniâtrent à faire la guerre, on mette à mort tous les mâles qu'on prendra dans leur pays ; mais qu'on réserve tout le butin, les femmes, et les enfants. Mais pour les Cananéens, il ne dit pas un mot qui insinue qu'il prétende, qu'on leur offre la paix. Il dit qu'on leur fera une guerre sanglante ; qu'on fera mourir tout ce qui a vie ; femmes, enfants, bestiaux. Il défend de faire alliance avec eux, ^{(c)} d'épouser de leurs filles ; enfin peut-on rien de plus clair que ce qu'on lit ici au verset 15. Après avoir dit qu'on offrira la paix aux villes qu'on voudra assiéger, et après avoir prescrit la manière dont on usera envers elles, Moïse conclut ainsi : _C'est ainsi que vous en userez envers toutes les villes qui son… |
| 0278 | footnotes[(c)].text | …rem de filiabus eorum accipies. De même Nombres 7:2-3. | …rem de filiabus eorum accipies. De même Deutéronome 7:2-3. |
| 0279 | commentary[1].french_commentary | …anéens, sont conditionnelles ; et suppose qu'ils ne se rendent pas aussitôt. Il l… | …anéens, sont conditionnelles ; et supposé qu'ils ne se rendent pas aussitôt. Il l… |
| 0279 | footnotes[(b)].text | Gemara, sur le titre Schebijt, chapitre 6. Voyez Selden, Du droit na… | Gemara, sur le titre Schebiit, chapitre 6. Voyez Selden, Du droit na… |
| 0280 | commentary[1].french_commentary | …aix qu'on leur aurait faites, s'ils ne s'étaient pas obstinés à soutenir la guerre ? On ne demande pas ce qu'on aurait pu faire en ce cas ; il s'agit de savoir ce qu'on fit en effet, et si la Loi qui ordonne de présenter des conditions de paix aux peuples qu'on attaque, regarde les Cananéens. Nous soutenons que non ; et tout ce que nous lisons dans Moïse et dans Josué, nous persuade qu'on ne leur fit aucune proposition ; qu'on les traita dans la dernière rigueur, et qu'on n'observa à leur égard, aucune des règles qui sont prescrites pour les autres guerres. Et quant à l'injustice qu'on trouve à attaquer des peuples, qui ne nous n'ont point fait de mal, et des pays qui n… | …aix qu'on leur aurait faites, s'ils ne se fussent pas opiniâtrés à soutenir la guerre ? On ne demande pas ce qu'on aurait pu faire en ce cas ; il s'agit de savoir ce qu'on fit en effet, et si la Loi qui ordonne de présenter des conditions de paix aux peuples qu'on attaque, regarde les Cananéens. Nous soutenons que non ; et tout ce que nous lisons dans Moïse et dans Josué, nous persuade qu'on ne leur fit aucune proposition ; qu'on les traita dans la dernière rigueur, et qu'on n'observa à leur égard, aucune des règles qui sont prescrites pour les autres guerres. Et quant à l'injustice qu'on trouve à attaquer des peuples, qui ne nous ont point fait de mal, et des pays qui n… |
| 0281 | footnotes[(g)].text | 3 Rois 9:15. | 3 Rois 9:14. |
| 0282 | commentary[2].french_commentary | … mourir tout ce qui avait vie, verset 16 Les règles communes de la guerre, veule… | … mourir tout ce qui avait vie, verset 16. Les règles communes de la guerre, veule… |
| 0282 | verses[14].french | … nourrirez des dépouilles de vos ennemis ; que le Seigneur votre Dieu vous aura do… | … nourrirez des dépouilles de vos ennemis, que le Seigneur votre Dieu vous aura do… |
| 0283 | verses[17].latin | Sed interficies in ore gladii, Hethæum, videlicet, et Amorrhæum, et Chananæum, … | Sed interficies in ore gladii, Hethæum videlicet, et Amorrhæum, et Chananæum, … |
| 0283 | verses[18].latin | Ne forte doceant vos facere cunctas abominatione… | Ne fortè doceant vos facere cunctas abominatione… |
| 0283 | verses[19].french | …ssent accroître le nombre de vos ennemis, | …ssent accroître le nombre de vos ennemis. |
| 0283 | verses[19].latin | … circumdederis ut expugnes eam, non succides arbores de quibus vesci potest, nec … | … circumdederis ut expugnes eam, non succîdes arbores de quibus vesci potest, nec … |
| 0284 | footnotes[(e)].text | …ερον φυτὸν, καὶ ἔνκαρπον μήτε βλάπτειν, nisi Oleigen. Apud Iamblic. | …ερον φυτὸν, καὶ ἔνκαρπον μήτε βλάπτειν, μήτε φθείρειν. Apud Iamblic. |
| 0284 | footnotes[(g)].text | …aix, livre 3, chapitre 11, article 11 etc. 12, article 2. | …aix, livre 3, chapitre 11, article 11 et chapitre 12, article 2. |
| 0286 | commentary[1].french_translation | Lors qu'on trouvera le corps d'un homme, qui … | Lorsqu'on trouvera le corps d'un homme, qui … |
| 0286 | footnotes[(b)].text | …daïques, livre 4, chapitre 8. De même Abram. | …daïques, livre 4, chapitre 8. De même Aben Ezra. |
| 0287 | commentary[1].french_commentary | …es Rabbins, _les Anciens de la Place_ ; ^{(a)} qui n'avaient aucun rang dans la Judicat… | …es Rabbins, _les Anciens de la Place_ ; qui n'avaient aucun rang dans la Judicat… |
| 0287 | footnotes[(a)].text | …ῖς πόνοις. Voyez Grotius sur ce passage. Σοὶ δ' αὖ ἐγὼ ῥέξω βοῦν ἤνιν εὐρυμέτωπον Ἀδμήτον ἣν οὔπω ὑπὸ ζυγὸν ἤγαγεν ἀνήρ. | …ῖς πόνοις. Voyez Grotius sur ce passage. |
| 0287 | verses[4].latin | … ad vallem asperam atque saxosam, quæ nunquam arata est, nec sementem recepit : e… | … ad vallem asperam atque saxosam, quæ numquam arata est, nec sementem recepit : e… |
| 0288 | commentary[2].french_commentary | … sens. L'Hébreu _Ethan_, ne se dit guères que d'un lieu de difficile accès, comme… | … sens. L'Hébreu _Ethan_, ne se dit guère que d'un lieu de difficile accès, comme… |
| 0288 | commentary[3].french_commentary | …s, ^{(c)} _où l'on ne labourera, ni ne semera jamais_. L'endroit où la génisse au… | …s, ^{(c)} _où l'on ne labourera, ni ne sèmera jamais_. L'endroit où la génisse au… |
| 0289 | commentary[1].french_commentary | …nsuite, et disaient ce qui suit, verset _8 Soyez favorable, Seigneur, à votre peuple d'Israël, et cetera._ Nous remarquons chez les Anciens, quelques espèces d'expiations, pareilles à peu près, à celles que Moïse prescrit ici. Voici une Loi des Athéniens sur ce sujet. ^{(b)} « S'il se trouve quelqu'un de la populace qui soit mort, sans que « personne ait eu soin de le faire enterr… | …nsuite, et disaient ce qui suit, verset 8. _Soyez favorable, Seigneur, à votre peuple d'Israël, et cetera._ Nous remarquons chez les Anciens, quelques espèces d'expiations, pareilles à peu près, à celles que Moïse prescrit ici. Voici une Loi des Athéniens sur ce sujet. ^{(b)} « S'il se trouve quelqu'un de la populace qui soit mort, sans que personne ait eu soin de le faire enterr… |
| 0289 | commentary[2].french_commentary | …dit sur le Deutéronome, Chapitre 17:9-12 Le Texte Hébreu porte : ^{(d)} _Selon l… | …dit sur le Deutéronome, Chapitre 17:9-12. Le Texte Hébreu porte : ^{(d)} _Selon l… |
| 0290 | footnotes[(a)].text | Voyez Psaumes 25:6 ; 72:13. | Voyez Psaumes 25:6 ; 72:13-14. |
| 0291 | verses[10].latin | …os Dominus Deus tuus in manu tua, captivosque duxeris, | …os Dominus Deus tuus in manu tua, captivósque duxeris, |
| 0292 | commentary[1].french_commentary | Soit que cette femme fut vierge, ou mariée, le Soldat Israélite… | Soit que cette femme fût vierge, ou mariée, le Soldat Israélite… |
| 0292 | footnotes[(c)].text | …ntiæ militari, ac juri victoriæ, si forte ea satiatus abstineat se ab ea Hebræus : s… | …ntiæ militari, ac juri victoriæ, si fortè eâ satiatus abstineat se ab ea Hebræus : s… |
| 0293 | commentary[1].french_commentary | … ni autre personne._ Anciennement ^{(m)}} dans les voyages de mer, on ne coupait … | … ni autre personne._ Anciennement ^{(m)} dans les voyages de mer, on ne coupait … |
| 0293 | footnotes[(b)].text | …ὶ δυσχερείας. Δυσχερὴς τοιοῦτός τις οἷος.... τοὺς ὄνυχας μεγάλους περιπατεῖν. Horace… | …ὶ δυσχερείας. Δυσχερὴς τοιοῦτός τις οἷος… τοὺς ὄνυχας μεγάλους περιπατεῖν. Horace… |
| 0296 | commentary[1].french_commentary | … faire condamner ceux-ci à rendre aux Israélites la portion qui leur était due co… | … faire condamner ceux-ci à rendre aux Ismaélites la portion qui leur était due co… |
| 0297 | commentary[1].french_commentary | …ü, à qui il appartenait par sa naissance ; montre l'estime qu'on en faisait. Nous … | …ü, à qui il appartenait par sa naissance, montre l'estime qu'on en faisait. Nous … |
| 0298 | commentary[2].french_commentary | …a mère présentent eux-mêmes leur enfant ; l'un ou l'autre, séparément, aurait pu se conduire par la passion ; ^{(c)} mais il est moralement impossible, qu'u… | …a mère présentent eux-mêmes leur enfant : l'un ou l'autre, séparément, aurait pu se conduire par la passion^{(c)} ; mais il est moralement impossible, qu'u… |
| 0298 | footnotes[(d)].text | Voyez Selden, Des Sanhédrins et Græ. | Voyez Selden, Des Sanhédrins et Grotius. |
| 0299 | commentary[1].french_commentary | …s, que Moïse n'a fait aucune Loi contre des parricides : mais on peut juger de la… | …s, que Moïse n'a fait aucune Loi contre les parricides : mais on peut juger de la… |
| 0299 | footnotes[(a)].tags[0] | greek | rabbis |
| 0299 | footnotes[(a)].tags[1] | commentators | classical |
| 0299 | footnotes[(a)].text | Sopater, dans Grotius. ὁ νόμος τοῦτο εἰδὼς ὡς εἰλικρινὴς γένοιτ' ἂν δικαστὴς ὁ πατὴρ, τοῦτο προσέταξε. | Josèphe, Antiquités judaïques, livre 16, chapitre 17. |
| 0299 | footnotes[(b)].tags[0] | rabbis | greek |
| 0299 | footnotes[(b)].tags[1] | classical | commentators |
| 0299 | footnotes[(b)].text | Josèphe, Antiquités judaïques, livre 16, chapitre 17. | Sopater, dans Grotius. ὁ νόμος τοῦτο εἰδὼς ὡς εἰλικρινὴς γένοιτ' ἂν δικαστὴς ὁ πατὴρ, τοῦτο προσέταξε. |
| 0299 | footnotes[(c)].text | …in carcerem ductus, ibi sit tantisper, dum paretur cu[...] flumen præcipitetur. | …in carcerem ductus, ibi sit tantisper, dùm paretur culeus, in quem conjectus, in flumen præcipitetur. |
| 0300 | commentary[3].french_commentary | … c'est-à-dire, qu'il veut que le mari qu'il l'a quittée, ne la regarde plus que com… | … c'est-à-dire, qu'il veut que le mari qui l'a quittée, ne la regarde plus que com… |
| 0300 | verses[23].french | …a point à cette potence, mais il sera enlevé le même jour ; parce que celui qui est … | …a point à cette potence, mais il sera enseveli le même jour ; parce que celui qui est … |
| 0301 | commentary[1].french_commentary | …xplique le Chaldéen : _Vous ensevelirez de jour même, celui qui aura été attaché à la potence, parce qu'il a été attaché pour avoir péché contre D… | …xplique le Chaldéen : _Vous ensevelirez le jour même, celui qui aura été attaché à la potence, parce qu'il y a été attaché pour avoir péché contre D… |
| 0301 | footnotes[(f)].text | Vas. ; Malvenda ; Grotius ; Nicolas de Lyre. | Vatable ; Malvenda ; Grotius ; Nicolas de Lyre. |
| 0303 | commentary[1].french_commentary | … autre ; comme il est marqué au verset 3 Et sous le nom de _frère_, on doit entendre toute sorte de personnes ; parent, compatriote, étranger, indiffér… | … autre ; comme il est marqué au verset 3. Et sous le nom de _frère_, on doit entendre toute sorte de personnes : parent, compatriote, étranger, indiffér… |
| 0303 | verses[1].french | Lorsque vous verrez le bœuf ou la brebi de votre frère égarez, vous ne passerez point votre chemin, m… | Lorsque vous verrez le bœuf ou la brebis de votre frère égarés, vous ne passerez point votre chemin, m… |
| 0305 | footnotes[(c)].text | נהתעלמת מהם וגו | והתעלמת מהם וגו |
| 0305 | verses[4].latin | …, aut bovem, cecidisse in via ; non despícies, sed sublevabis cum eo. | …, aut bovem, cecidisse in via ; non despicies, sed sublevabis cum eo. |
| 0305 | verses[5].latin | …este virili, nec vir utetur veste feminea : abominabilis enim apud Deum est qui f… | …este virili, nec vir utetur veste femineâ : abominabilis enim apud Deum est qui f… |
| 0306 | footnotes[(a)].text | …9, seconde classe, nouvelle édition. Illic assumere viros vestem muliebrem, gestumque femineum, sacrum putatur. | …9, seconde classe, nouvelle édition. Illìc assumere viros vestem muliebrem, gestúmque fœmineum, sacrum putatur. |
| 0306 | footnotes[(d)].text | …sceptro et natura virili, quod Ἀφρόδιτον* vocant ; cui viri in veste muliebri, et… | …sceptro et natura virili, quod Ἀφρόδιτον vocant ; cui viri in veste muliebri, et… |
| 0307 | commentary[2].french_commentary | …ues maléfices, qui se pratiquaient, lors qu'on pouvait attraper la mère dans son … | …ues maléfices, qui se pratiquaient, lorsqu'on pouvait attraper la mère dans son … |
| 0307 | footnotes[(a)].text | Lévitique 18:22 et 20:13 Qui dormierit cum masculo, coitu femineo ; uterque operatus est nefas, mort… | Lévitique 18:22 et 20:13. Qui dormierit cum masculo, coïtu fœmineo ; uterque operatus est nefas, mort… |
| 0307 | verses[7].latin | … patieris, captos tenens filios : ut bene sit tibi, et longo vivas tempore. | … patieris, captos tenens filios : ut benè sit tibi, et longo vivas tempore. |
| 0308 | verses[8].latin | Cum ædificaveris domum novam, facies murum… | Cùm ædificaveris domum novam, facies murum… |
| 0309 | commentary[2].french_commentary | … menace, et une peine contre ceux, qui semeront différentes choses dans le même champ. Si vous faites cela, et votre grain, et votre vin, seront sanctifiés et confisqués au profit du Temple ; ils seront perdus pour vous. D'autres l'expliquent ainsi : Ne plantez pas différentes choses dans vos champs et dans vos vignes, de peur que la terre épuisée par la trop grande variété, et par la trop grande quantité de fruits, ^{(d)} ne devienne en quelque sorte impure et souillée, et ne puisse plus rien produire dans la suite ; ou plutôt, ne semez pas diverses sortes de grains dans vos vignes, parce que tout ce mélange de fruits, de grains, de raisins, est sanctifié, et appartient au Seigneur ; il vous devient inutile : comme vous ne pouvez en user, que vous n'ayez présenté les prémices au Seigneur, et que vous ne pouvez les présenter toutes ensemble, parce qu'elles mûrissent en différents temps, vous planteriez, et vous semeriez inutilement. ^{(e)} Si vous prése… | … menace, et une peine contre ceux, qui sèmeront différentes choses dans le même champ. Si vous faites cela, et votre grain, et votre vin, seront sanctifiés et confisqués au profit du Temple ; ils seront perdus pour vous. D'autres l'expliquent ainsi : Ne plantez pas différentes choses dans vos champs et dans vos vignes, de peur que la terre épuisée par la trop grande variété, et par la trop grande quantité de fruits, ^{(d)} ne devienne en quelque sorte impure et souillée, et ne puisse plus rien produire dans la suite ; ou plutôt, ne semez pas diverses sortes de grains dans vos vignes, parce que tout ce mélange de fruits, de grains, de raisins, est sanctifié, et appartient au Seigneur ; il vous devient inutile : comme vous ne pouvez en user, que vous n'ayez présenté les prémices au Seigneur, et que vous ne pouvez les présenter toutes ensemble, parce qu'elles mûrissent en différents temps, vous planteriez, et vous sèmeriez inutilement. ^{(e)} Si vous prése… |
| 0310 | commentary[3].french_commentary | …ce qui a été dit sur le Lévitique 19:19. PNG | …ce qui a été dit sur le Lévitique 19:19. |
| 0310 | verses[10].french | Vous ne labourerez point avec un' bœuf et un âne attelés ensemble. | Vous ne labourerez point avec un bœuf et un âne attelés ensemble. |
| 0310 | verses[11].latin | Non indueris vestimento, quod ex lana linoque contextum est. | Non induêris vestimento, quod ex lana linóque contextum est. |
| 0310 | verses[12].latin | Funiculos in fimbriis facies per quatuor angulos pallii tui, quo operieris. | Funiculos in fimbriis facies per quattuor angulos pallii tui, quo operiêris. |
| 0310 | verses[13].latin | Si duxerit vir uxorem, et postea odio habuerit eam, | Si duxerit vir uxorem, et posteà odio habuerit eam, |
| 0311 | footnotes[(a)].text | ושם לה עלילות דברים והוצא עליה שם רע _Uxor Hebr. livre 3._ | ושם לה עלילות דברים והוצא עליה שם רע |
| 0312 | commentary[1].french_commentary | … par ces paroles : ^{(c)} _Quartum penitus ignoro… viam viri in adolescentula_ ; l'Hébreu : _in adolescentula_. Mais les Commentateurs Catholiques, ^{(d)} pour l'ordinaire, expliquent ces Lois dans le sens naturel, que le Texte de Moïse présente à l'esprit. Ils croient que les parents de la fille conservaient ce qui prouvait sa virginité. Et quelques Docteurs Juifs ^{(e)} assurent, que la nuit des noces, les amis de l'époux passaient la nuit à veiller à la porte de l'époux, et que le lendemain ils donnaient à la mère de l'épouse, les preuves de sa virginité. François Valésius ^{(f)} appuie cette opinion. Jean Leon, ^{(g)} et quelques autres, racontent… | … par ces paroles : ^{(c)} _Quartum penitùs ignoro… viam viri in adolescentia_ ; l'Hébreu : _in adolescentula_. Mais les Commentateurs Catholiques, ^{(d)} pour l'ordinaire, expliquent ces Lois dans le sens naturel, que le Texte de Moïse présente à l'esprit. Ils croient que les parents de la fille conservaient ce qui prouvait sa virginité. Et quelques Docteurs Juifs ^{(e)} assurent, que la nuit des noces, les amis de l'époux passaient la nuit à veiller à la porte de l'époux, et que le lendemain ils donnaient à la mère de l'épouse, les preuves de sa virginité. François Valésius ^{(f)} appuie cette opinion. Jean Léon, ^{(g)} et quelques autres, racontent… |
| 0313 | verses[18].latin | Apprehendentque Senes urbis illius virum, et verbe… | Apprehendéntque Senes urbis illius virum, et verbe… |
| 0313 | verses[19].latin | …n pessimum super virginem Israël : habebitque eam uxorem, et non poterit dimitter… | …n pessimum super virginem Israël : habebítque eam uxorem, et non poterit dimitter… |
| 0313 | verses[20].latin | Quod si verum est quod objicit, et non est … | Quòd si verum est quod objicit, et non est … |
| 0314 | footnotes[(a)].text | והציאו את הנער אל פתת בית אביו והקלוה | והציאו את הנער אל פתח בית אביה וסקלוה |
| 0314 | verses[21].latin | Ejicient eam extra fores domus patris sui, et lapidibus obruent viri … | Ejicient eam extra fores domûs patris sui, et lapidibus obruent viri … |
| 0316 | chapter_summary | …ersonnes de mauvaise vie. Défense de recvoir leur offrance. Usure défendue. Des vœux. Il est perm… | …ersonnes de mauvaise vie. Défense de recevoir leur offrande. Usure défendue. Des vœux. Il est perm… |
| 0317 | footnotes[(l)].text | Adde quod eunuchus nulla pietate movetur. | Adde quòd eunuchus nullâ pietate movetur. |
| 0318 | commentary[1].french_commentary | …atique des ordonnances du Seigneur, quoi qu'ils n'eussent aucun rang dans la Répu… | …atique des ordonnances du Seigneur, quoiqu'ils n'eussent aucun rang dans la Répu… |
| 0318 | footnotes[(d)].text | … composé de deux mots : ils traduisent, ἐκ πόρνης ou ἐκ πόρνης εἰς ἐκκλησίαν. | … composé de deux mots : ils traduisent, οὐκ εἰσελεύσεται ἐκ πόρνης εἰς ἐκκλησίαν. |
| 0319 | commentary[1].french_commentary | …d moecha nothis dedit ortum_, _Ut seges a spica, sic spurius est ab amica_, _Dant naturales, quæ nobis sunt spéciales_. Enfin, plusieurs interprètes prennent le nom de Mamzer, pour toutes sortes d'enfants illégitimes, et dont la naissance est souillée, de quelque manière que ce soit. Parmi les Athéniens, les bâtards ne sacrifiaient pas dans la ville, mais dans le Cynosarge, qui était un gymnase dédié à Hercule, parce que ce dieu lui-même n'était pas fort légitime. ^{(b)} Dans l'Église chrétienne, on exclut les bâtards des ordres sacrés. D'autres^{(c)} se persuadent, que le terme de Mamzer, signifie plutôt un étranger, qu'un bâtard ; parce qu'on voit dans l'Écriture, des bâtards, qui ont été non seulement du peuple de Dieu, mais aussi qui y ont eu des emplois considérables. Pharés et Zaram, fils de Thamar, sont à la vérité avant cette Loi, mais leur naissance n'a pas empêché qu'ils ne fussent dans une grande considération dans Israël. Jephté, qui fut juge d'Israël, était fils d'une femme de mauvaise vie. ^{(d)} On ne peut savoir précisément la signification du terme _Mamzer_, parce qu'on ne le trouve que deux fois dans toute l'Écriture, et qu'on n'y voit rien qui en puisse fixer sûrement le sens. Mais je ne vois rien qui empêche qu'on ne le prenne ici pour un étranger, de même que dans Zacharie 9:6 Dieu ne veut pas que l'étranger, tandis… | …d moecha nothis dedit ortum_, _Ut seges à spicâ, sic spurius est ab amicâ_, _Dant naturales, quæ nobis sunt spéciales_. Enfin, plusieurs interprètes prennent le nom de Mamzer, pour toutes sortes d'enfants illégitimes, et dont la naissance est souillée, de quelque manière que ce soit. Parmi les Athéniens, les bâtards ne sacrifiaient pas dans la ville, mais dans le Cynosarge, qui était un gymnase dédié à Hercule, parce que ce dieu lui-même n'était pas fort légitime. ^{(b)} Dans l'Église chrétienne, on exclut les bâtards des ordres sacrés. D'autres^{(c)} se persuadent, que le terme de Mamzer, signifie plutôt un étranger, qu'un bâtard ; parce qu'on voit dans l'Écriture, des bâtards, qui ont été non seulement du peuple de Dieu, mais aussi qui y ont eu des emplois considérables. Pharés et Zaram, fils de Thamar, sont à la vérité avant cette Loi, mais leur naissance n'a pas empêché qu'ils ne fussent dans une grande considération dans Israël. Jephté, qui fut juge d'Israël, était fils d'une femme de mauvaise vie. ^{(d)} On ne peut savoir précisément la signification du terme _Mamzer_, parce qu'on ne le trouve que deux fois dans toute l'Écriture, et qu'on n'y voit rien qui en puisse fixer sûrement le sens. Mais je ne vois rien qui empêche qu'on ne le prenne ici pour un étranger, de même que dans Zacharie 9:6. Dieu ne veut pas que l'étranger, tandis… |
| 0319 | footnotes[(a)].text | l'Hébreu, sur Manassé. | Les Hébreux, dans Münster. |
| 0320 | commentary[2].french_commentary | …é punissable envers les Israélites, quoi qu'ils fussent parents, et qu'Abraham eût délivré Loth et sa famille, de Sodome ; et quoi qu'ils sussent qu'Israël avait reçu ordre du Seigneur de les traiter en ami, et de ne leur pas déclarer la guerre. ^{(e)} De plus, ces deux peuples de concert, ^{(f)} avaient fait venir un Devin, pour attirer, s'il eût pu, sur les Israélites toutes sortes de malheurs et de malédictions, quoi qu'ils n'en eussent souffert aucun mauva… | …é punissable envers les Israélites, quoiqu'ils fussent parents, et qu'Abraham eût délivré Loth et sa famille, de Sodome ; et quoiqu'ils sussent qu'Israël avait reçu ordre du Seigneur de les traiter en ami, et de ne leur pas déclarer la guerre. ^{(e)} De plus, ces deux peuples de concert, ^{(f)} avaient fait venir un Devin, pour attirer, s'il eût pu, sur les Israélites toutes sortes de malheurs et de malédictions, quoiqu'ils n'en eussent souffert aucun mauva… |
| 0320 | verses[5].latin | …it Dominus Deus tuus audire Balaam, vertitque maledictionem ejus in benedictionem tuam, eo quod diligeret te. | …it Dominus Deus tuus audire Balaam, vertítque maledictionem ejus in benedictionem tuam, eò quòd diligeret te. |
| 0321 | verses[8].french | Ceux qui feront nés de ces deux peuples, entreront… | Ceux qui seront nés de ces deux peuples, entreront… |
| 0321 | verses[8].latin | Qui nati fuerint ex eis, tertia generatione intrabunt in ecclesiam Domi… | Qui nati fuerint ex eis, tertiâ generatione intrabunt in ecclesiam Domi… |
| 0322 | commentary[1].french_commentary | … de détester l'ingratitude, et la dureté, il ne permettait point de leur faire du… | … de détester l'ingratitude, et la dureté ; il ne permettait point de leur faire du… |
| 0322 | commentary[2].french_commentary | …de Justice, qu'à la troisième génération, c'est-à-dire, un Juif ne pouvait prendre que la petite fille de cette femme. D'autres soutienne… | …de Justice, qu'à la troisième génération ; c'est-à-dire, un Juif ne pouvait prendre que la petite-fille de cette femme. D'autres soutienne… |
| 0323 | verses[11].latin | …tetur, priusquam ad vesperam lavetur aqua : et post solis occasum regredietur in … | …tetur, priusquam ad vesperam lavetur aquâ : et post solis occasum regredietur in … |
| 0324 | commentary[1].french_commentary | …z toujours un piquet sur votre balance_ ou, _avec votre balance_. Les Hébreux portaient apparemment avec eux une balance à la ceinture, pour peser l'argent qu'ils donnaient, ou qu'ils recevaient ; de même que les Marchands Chinois et les Arméniens en portent encore aujourd'hui. Il paraît par quelques passages de l'Écriture, qu'on portait ordinairement sur soi des poids, et par conséquent une balance. ^{(b)} _N'ayez pas dans votre poche plusieurs poids ; un trop pesant, et un trop léger_. Les Cananéens portaient aussi des balances, mais des balances trompeuses : ^{(c)} _Canaan in manu ejus statéra dolosa_. Josèphe, ^{(d)} et après lui… | …z toujours un piquet sur votre balance_ ; ou, _avec votre balance_. Les Hébreux portaient apparemment avec eux une balance à la ceinture, pour peser l'argent qu'ils donnaient, ou qu'ils recevaient ; de même que les Marchands Chinois et les Arméniens en portent encore aujourd'hui. Il paraît par quelques passages de l'Écriture, qu'on portait ordinairement sur soi des poids, et par conséquent une balance. ^{(b)} _N'ayez pas dans votre poche plusieurs poids ; un trop pesant, et un trop léger_. Les Cananéens portaient aussi des balances, mais des balances trompeuses : ^{(c)} _Canaan in manu ejus statera dolosa_. Josèphe, ^{(d)} et après lui… |
| 0324 | verses[13].latin | Gerens paxillum in balteo. Cumque sederis, fodies per circuitum, et egesta humo operies, | Gerens paxillum in balteo. Cúmque sederis, fodies per circuitum, et egestâ humo operies, |
| 0325 | commentary[1].french_commentary | …e recevoir, et de protéger ceux qui se refugient auprès de nous. Les Lois permett… | …e recevoir, et de protéger ceux qui se réfugient auprès de nous. Les Lois permett… |
| 0326 | commentary[2].latin_quote | NON ERIT MERETRIX DE FILIABUS ISRÆL. | NON ERIT MERETRIX DE FILIABUS ISRAEL. |
| 0326 | footnotes[(a)].text | …am, Canon chronicus Ægyptiacus, page 173 Voir et notre Commentaire sur Genèse 38:16. | …am, Canon chronicus Ægyptiacus, page 173. Voir aussi notre Commentaire sur Genèse 38:16. |
| 0328 | commentary[1].french_commentary | …gneur, le gain honteux que les prostituées, et les prostituées pouvaient faire pa… | …gneur, le gain honteux que les prostitués, et les prostituées pouvaient faire pa… |
| 0329 | commentary[1].french_commentary | …es^{(d)} enseigne, que les Lois interdisaient l'entrée des Temples, aux hommes impurs. Quelques Interprètes soutiennent, qu'en cet endroit, on doit prendre le nom de chien à la lettre. Bochart s'est déclaré pour ce sentiment, et il l'appuie par un grand nombre de preuves. Il remarque d'abord, que les Législateurs n'ont point accoutumé d'employer des expressions figurées dans leurs Lois. Il fait voir, que les Égyptiens avaient un souverain respect pour les chiens, et qu'on les adorait dans tout le pays. ^{(e)} _Oppida tota canem venerantur_. Plusieurs peuples immolaient cet animal : les Sapéens, et les peuples des environs du mont Hæmus, l'offraient en sacrifice à Hécate. Ovide : _Exia canum trivia vidi libare Sapeos._ On l'offrait aussi dans l'Île de Samothrace, à Lacédémone, et dans la Carie ; mais on l'employait principalement dans les sacrifices d'expiation. Tous les Grecs se purifiaient avec un chien, en le faisant porter autour d'eux. ^{(f)} Isaïe^{(g)} semble insinuer, qu'on offrait aussi des sacrifices de chien, lorsqu'il dit : _Celui qui m'immole un bœuf, fait comme s'il m'offrait un homme ; et celui qui m'offre un mouton, comme s'il immolait un chien_. On laisse au Lecteur à juger de la force de ces raisons. Saint Augustin, ^{(h)} et quelques autres, ont prétendu que Dieu défendait ici de racheter les premiers-nés des chiens ; ce qui est une exception de la Loi, ^{(i)} qui veut qu'on rachète tous les premiers-nés de tous les animaux dont on n'offrait point à Dieu des sacrifices, comme l'âne, le pourceau, etc. Mais pourquoi Dieu permet-il qu'on rachète le premier-né d'un âne, en l'échangeant contre un brebis, ^{(k)} et qu'il ne permet pas la même chose du chien ? C'est apparemment parce que le chien était un animal trop vil, et trop méprisable, et parce que le prix n'aurait pas été assez considér… | …es^{(d)} enseigne, que les Lois interdisent l'entrée des Temples, aux hommes impurs. Quelques Interprètes soutiennent, qu'en cet endroit, on doit prendre le nom de chien à la lettre. Bochart s'est déclaré pour ce sentiment, et il l'appuie par un grand nombre de preuves. Il remarque d'abord, que les Législateurs n'ont point accoutumé d'employer des expressions figurées dans leurs Lois. Il fait voir, que les Égyptiens avaient un souverain respect pour les chiens, et qu'on les adorait dans tout le pays. ^{(e)} _Oppida tota canem venerantur_. Plusieurs peuples immolaient cet animal : les Sapéens, et les peuples des environs du mont Hæmus, l'offraient en sacrifice à Hécate. Ovide : _Exta canum triviæ vidi libare Sapæos._ On l'offrait aussi dans l'Île de Samothrace, à Lacédémone, et dans la Carie ; mais on l'employait principalement dans les sacrifices d'expiation. Tous les Grecs se purifiaient avec un chien, en le faisant porter autour d'eux. ^{(f)} Isaïe^{(g)} semble insinuer, qu'on offrait aussi des sacrifices de chien, lorsqu'il dit : _Celui qui m'immole un bœuf, fait comme s'il m'offrait un homme ; et celui qui m'offre un mouton, comme s'il immolait un chien_. On laisse au Lecteur à juger de la force de ces raisons. Saint Augustin, ^{(h)} et quelques autres, ont prétendu que Dieu défendait ici de racheter les premiers-nés des chiens ; ce qui est une exception de la Loi, ^{(i)} qui veut qu'on rachète tous les premiers-nés de tous les animaux dont on n'offrait point à Dieu des sacrifices, comme l'âne, le pourceau, etc. Mais pourquoi Dieu permet-il qu'on rachète le premier-né d'un âne, en l'échangeant contre une brebis, ^{(k)} et qu'il ne permet pas la même chose du chien ? C'est apparemment parce que le chien était un animal trop vil, et trop méprisable, et dont le prix n'aurait pas été assez considér… |
| 0329 | footnotes[(h)].text | … Cajetan ; Tostat ; Fagius ; Vatable ; Junius. | … Cajetan ; Tostat ; Fagius ; Vatable ; Jansénius. |
| 0330 | commentary[2].french_commentary | …comme ennemis. C'est un acte d'hostilité, contre eux, dit Saint Ambroise ; ^{(a)} c'est une manière de leur faire la guerre, que de les ruiner par l'usure : _cui enim jure inferuntur arma, huic legitimè indicantur usuræ… Ab hoc usuram exige, quem non sit crimen occidere_ : Principe qu'on ne voudrait pas néanmoins prendre à la rigueur. Les Lois de la guerre ne rendent pas l'usure permise envers un ennemi, quoi qu'elles permettent de les dépouiller de… | …comme ennemis. C'est un acte d'hostilité contre eux, dit Saint Ambroise ; ^{(a)} c'est une manière de leur faire la guerre, que de les ruiner par l'usure : _cui enim jure inferuntur arma, huic legitimè indicantur usuræ… Ab hoc usuram exige, quem non sit crimen occidere_ : Principe qu'on ne voudrait pas néanmoins prendre à la rigueur. Les Lois de la guerre ne rendent pas l'usure permise envers un ennemi, quoiqu'elles permettent de les dépouiller de… |
| 0330 | verses[19].french | …e ni de l'argent, ni du grain, ni quelqu'autre chose que ce soit ; | …e ni de l'argent, ni du grain, ni quelque autre chose que ce soit ; |
| 0330 | verses[20].latin | …omni opere tuo in terra, ad quam ingredieris possidendam. | …omni opere tuo in terra, ad quam ingrediêris possidendam. |
| 0330 | verses[21].latin | Cum votum voveris Domino Deo tuo, non tard… | Cùm votum voveris Domino Deo tuo, non tard… |
| 0332 | verses[1].french | … de cette femme, il la renverra hors de la maison. | … de cette femme, il la renverra hors de sa maison. |
| 0332 | verses[2].latin | Cumque egressa, alterum maritum duxerit, | Cùmque egressa, alterum maritum duxerit, |
| 0333 | commentary[2].french_commentary | …autre formule prise de Schikardus ^{(b)} | …autre formule prise de Schikardus ^{(b)}, |
| 0334 | commentary[2].french_commentary | …tère, que Dieu n'a toléré dans les Juifs ; qu'à cause de la dureté de leur cœur. C… | …tère, que Dieu n'a toléré dans les Juifs, qu'à cause de la dureté de leur cœur. C… |
| 0335 | verses[5].latin | Cum acceperit homo nuper uxorem, non proce… | Cùm acceperit homo nuper uxorem, non proce… |
| 0336 | footnotes[(c)].text | לא יחבל רחים ורחב 70. οὐκ ἐνεχυράσεις μύλον οὐδὲ ἐπιμύλι… | לא יחבל רחים ורכב 70. οὐκ ἐνεχυράσεις μύλον οὐδὲ ἐπιμύλι… |
| 0336 | footnotes[(h)].text | …norius, Des esclaves, page 248 Ut si aqua copia patiatur, fusuram balnearum susci… | …norius, Des esclaves, page 248 Ut si aquæ copia patiatur, fusuram balnearum susci… |
| 0337 | commentary[2].french_commentary | Chacun en particulier avait ses meules, et son mo… | Chaque particulier avait ses meules, et son mo… |
| 0337 | footnotes[(c)].text | Voyez Lévitique 13:14. | Voyez Lévitique 13 et 14. |
| 0337 | verses[7].latin | Si deprehensus fuerit homo sollicitans fratrem suum de filiis Israël, e… | Si deprehensus fuerit homo solicitans fratrem suum de filiis Israël, e… |
| 0337 | verses[8].latin | … juxta id quod præcepi eis, et imple solicitè. | … juxta id quod præcepi eis, et imple sollicitè. |
| 0337 | verses[9].latin | …erit Dominus Deus vester Mariæ in via, cum egrederemini de Ægypto. | …erit Dominus Deus vester Mariæ in via, cùm egrederemini de Ægypto. |
| 0338 | commentary[2].latin_quote | NON INGREDIERIS DOMUM EIUS. | NON INGREDIERIS DOMUM EJUS. |
| 0338 | verses[10].latin | Cum repetes a proximo tuo rem aliquam, quam debet tibi, non ingredieris domum eius, ut pignus auferas : | Cum repetes à proximo tuo rem aliquam, quam debet tibi, non ingrediêris domum ejus, ut pignus auferas : |
| 0338 | verses[13].latin | …estimento suo benedicat tibi, et habeas iustitiam coram Domino Deo tuo. | …estimento suo benedicat tibi, et habeas justitiam coram Domino Deo tuo. |
| 0339 | commentary[2].french_commentary | L'Hébreu : ^{(b)} _C'est-là ce qui soutient son âme_ ; ce qui le … | L'Hébreu : ^{(b)} _C'est là ce qui soutient son âme_ ; ce qui le … |
| 0339 | verses[18].latin | Memento quod servieris in Ægypto, et eruerit te Dom… | Memento quòd servieris in Ægypto, et eruerit te Dom… |
| 0339 | verses[19].latin | …oblitus manipulum reliqueris, non reverteris ut tollas illum : sed advenam, et pupillum, et viduam auferre patieris, ut benedicat tibi Dominus Deus tuus… | …oblitus manipulum reliqueris, non revertêris ut tollas illum : sed advenam, et pupillum, et viduam auferre patiêris, ut benedicat tibi Dominus Deus tuus… |
| 0340 | verses[22].latin | Memento quod et tu servieris in Ægypto, et idcirco præcipio tibi ut facias hanc rem. | Memento quòd et tu servieris in Ægypto, et idcircò præcipio tibi ut facias hanc rem. |
| 0342 | verses[3].latin | …adragenarium numerum non excedant : ne foede laceratus ante oculos tuos abeat frater… | …adragenarium numerum non excedant : ne fœdè laceratus ante oculos tuos abeat frater… |
| 0343 | commentary[1].french_commentary | tite récompensé de leurs travaux. Cette Loi est aussi u… | tite récompense de leurs travaux. Cette Loi est aussi u… |
| 0344 | commentary[1].french_commentary | …u naturels, un petit-fils, ou une petite fille, il n'y avait nulle obligation pour le frère vivant. C'est ainsi qu'ils limitent, autant qu'ils peuvent, cette Loi, qui leur paraît odieuse. Noëmi, dans ce qu'elle dit à Ruth, ^{(b)} semble supposer que tous les fils, non seulement qu'elle aurait eus alors, mais même ceux qu'elle aurait pu avoir dans la suite, auraient été tenus à cette loi envers ses belles filles. Le mariage de la veuve avec son beau-frère, se devait faire sans solennité, et seulement en vertu de la Loi ; ou plutôt, on ne devait point faire de mariage ; parce que la Loi voulait qu'une veuve sans enfants, passât pour la femme du frère de son mari. Cependant la coutume avait voulu, que le frère la prît en présence au moins de deux témoins, et qu'il lui donnât une pièce d'argent ; on y ajouta même la bénédiction nuptiale, et un écrit, pour l'assurance de la dot de la femme. Les Juifs d'aujourd'hui ^{(c)} ne pratiquent plus cette Loi, depuis la destruction du Temple, et leur éloignement de la Terre Sainte. Fagius assure qu'on ne la garda plus depuis la captivité de Babylo. ne, à cause de la confusion des héritage… | …u naturels, un petit-fils, ou une petite-fille, il n'y avait nulle obligation pour le frère vivant. C'est ainsi qu'ils limitent, autant qu'ils peuvent, cette Loi, qui leur paraît odieuse. Noëmi, dans ce qu'elle dit à Ruth, ^{(b)} semble supposer que tous les fils, non seulement qu'elle aurait eus alors, mais même ceux qu'elle aurait pu avoir dans la suite, auraient été tenus à cette loi envers ses belles-filles. Le mariage de la veuve avec son beau-frère, se devait faire sans solennité, et seulement en vertu de la Loi ; ou plutôt, on ne devait point faire de mariage ; parce que la Loi voulait qu'une veuve sans enfants, passât pour la femme du frère de son mari. Cependant la coutume avait voulu, que le frère la prît en présence au moins de deux témoins, et qu'il lui donnât une pièce d'argent ; on y ajouta même la bénédiction nuptiale, et un écrit, pour l'assurance de la dot de la femme. Les Juifs d'aujourd'hui ^{(c)} ne pratiquent plus cette Loi, depuis la destruction du Temple, et leur éloignement de la Terre Sainte. Fagius assure qu'on ne la garda plus depuis la captivité de Babylone, à cause de la confusion des héritage… |
| 0345 | commentary[1].french_commentary | …urquoi n'y possédera-t-il aucun héritage. | …urquoi n'y possédera-t-il aucun héritage ? |
| 0346 | commentary[1].french_commentary | …umiliantes, et elles lui devenaient mêmes ignominieuses dans cette rencontre. Les… | …umiliantes, et elles lui devenaient même ignominieuses dans cette rencontre. Les… |
| 0346 | commentary[2].french_commentary | …ns la Vulgate, est beaucoup plus naturel, Josèphe l'a pris de cette manière dans … | …ns la Vulgate, est beaucoup plus naturel. Josèphe l'a pris de cette manière dans … |
| 0346 | footnotes[(b)].text | Busbecq, Lettre 3 Id judici abominanda Veneris, indicium est. | Busbecq, Lettre 3. Id judici abominandæ Veneris indicium est. |
| 0347 | verses[12].latin | Abscides manum illius, nec flecteris super eam ulla misericordia. | Abscîdes manum illius, nec flectêris super eam ullâ misericordiâ. |
| 0348 | commentary[1].french_commentary | … servir de cette manière de parler, quoi que souvent ils fussent de plomb ou de c… | … servir de cette manière de parler, quoique souvent ils fussent de plomb ou de c… |
| 0348 | commentary[2].french_commentary | Voyez Exode 17:14 La circonstance qui est exprimée ici au… | Voyez Exode 17:14. La circonstance qui est exprimée ici au… |
| 0348 | verses[18].latin | Quomodo occurrerit tibi : et extremos agminis tui, qui lassi residebant, ceciderit, quando tu eras fame et labore con… | Quomodò occurrerit tibi : et extremos agminis tui, qui lassi residebant, cecîderit, quando tu eras fame et labore con… |
| 0348 | verses[19].latin | Cum ergo Dominus Deus tuus dederit tibi requiem, et subjecerit cunctas per circuitum nationes in terra quam tibi pollicitus est, delebis nomen ejus sub cælo. Cave ne obliviscaris. | Cùm ergo Dominus Deus tuus dederit tibi requiem, et subjecerit cunctas per circuitum nationes in terra quam tibi pollicitus est, delebis nomen ejus sub cœlo. Cave ne obliviscaris. |
| 0349 | commentary[1].french_commentary | …campagne, selon plusieurs Rabbins ; quoi que plusieurs autres, et divers Commentateurs, tiennent le contraire. On peut voir Saint Matthieu 23:23. Le maître ne pouvait toucher à son champ, ni à ses fruits, pour son usage, qu'il n'en eût offert premièrement les prémices, puis l'offrande, et enfin la dîme. Les termes de la Loi n'obligent dans la rigueur que pour la Terre de Canaan ; mais les Hébreux ont étendu cette obligation, aux pays des Syriens, et aux Terres d'Og et de Séhon, au-delà du Jourdain. On n'offrait pas toutes les prémices en espèce au Temple, Scaliger dit, ^{(a)} qu'on n'y présenta… | …campagne, selon plusieurs Rabbins ; quoique plusieurs autres, et divers Commentateurs, tiennent le contraire. On peut voir Saint Matthieu 23:23. Le maître ne pouvait toucher à son champ, ni à ses fruits, pour son usage, qu'il n'en eût offert premièrement les prémices, puis l'offrande, et enfin la dîme. Les termes de la Loi n'obligent dans la rigueur que pour la Terre de Canaan ; mais les Hébreux ont étendu cette obligation, aux pays des Syriens, et aux Terres d'Og et de Séhon, au-delà du Jourdain. On n'offrait pas toutes les prémices en espèce au Temple. Scaliger dit, ^{(a)} qu'on n'y présenta… |
| 0349 | verses[2].latin | …s primitias, et pones in cartallo ; pergesque ad locum quem Dominus Deus tuus ele… | …s primitias, et pones in cartallo ; pergésque ad locum quem Dominus Deus tuus ele… |
| 0349 | verses[3].latin | Accedesque ad Sacerdotem, qui fuerit diebus illis, et dices ad eum : Profiteor hodie coram Domino Deo tuo, quod ingressus sum in terram, pro qua jurav… | Accedésque ad Sacerdotem, qui fuerit diebus illis, et dices ad eum : Profiteor hodie coram Domino Deo tuo, quòd ingressus sum in terram, pro qua jurav… |
| 0350 | commentary[1].french_commentary | …romise à nos pères de nous donner_ ; et mettant son panier entre les mains du Pr… | …romise à nos pères de nous donner_ ; et en mettant son panier entre les mains du Pr… |
| 0351 | verses[5].latin | Et loqueris in conspectu Domini Dei tui : Syrus … | Et loquêris in conspectu Domini Dei tui : Syrus … |
| 0351 | verses[6].latin | Afflixeruntque nos Ægyptii, et persecuti sunt, im… | Afflixerúntque nos Ægyptii, et persecuti sunt, im… |
| 0352 | commentary[3].french_commentary | … déjà parlé sur le chapitre 12, verset 7 Strabon remarque, ^{(c)} que les Grecs … | … déjà parlé sur le chapitre 12, verset 7. Strabon remarque, ^{(c)} que les Grecs … |
| 0352 | footnotes[(c)].text | Strabon, livre 10, page 378. | Strabon, livre 10, page 318. |
| 0353 | commentary[2].french_commentary | …ux avaient tous les ans deux sortes de dîmes. La première dîme se donnait aux Lévites : ^{(b)} la seconde, ^{(c)} se portait à Jérusalem en espèce ; ou si le chemin était trop long, ou trop difficile, le particulier vendait ces dîmes, et en apportait le prix à Jérusalem, où il achetait des animaux, des pains et de l'huile, pour en faire un festin à sa famille et aux Lévites. Enfin, dans la troisième année, dont il est parlé dans ce verset, au lieu de se transporter dans la ville sainte, on permettait à chacun de faire ses festins de Religion, dans sa propre ville, et de distribuer ses dîmes aux pauvres du lieu, comme il le jug… | …ux avaient tous les ans deux sortes de décimes. La première décime se donnait aux Lévites : ^{(b)} la seconde, ^{(c)} se portait à Jérusalem en espèce ; ou si le chemin était trop long, ou trop difficile, le particulier vendait ces décimes, et en apportait le prix à Jérusalem, où il achetait des animaux, des pains et de l'huile, pour en faire un festin à sa famille et aux Lévites. Enfin, dans la troisième année, dont il est parlé dans ce verset, au lieu de se transporter dans la ville sainte, on permettait à chacun de faire ses festins de Religion, dans sa propre ville, et de distribuer ses décimes aux pauvres du lieu, comme il le jug… |
| 0353 | commentary[3].latin_quote | ATTULI QUOD SANCTIFICATUM EST DE DOMO MEA. | ABSTULI QUOD SANCTIFICATUM EST DE DOMO MEA. |
| 0353 | footnotes[(c)].text | …14:22-23 ; Tobie 1:7 ; Lévitique 27:30-31 etc. | …14:22-23 ; Tobie 1:7 ; Lévitique 27:30-32 etc. |
| 0354 | commentary[1].french_commentary | …ls lui en offraient les prémices, ils l' invoquaient, ils déploroient avec elle la mort de son Adonis. Les Hébreux, au contraire, viennent faire leurs offrandes au Temple du Seigneur ; ils déclaraient qu'ils tenaient de lui la terre qu'ils possèdent, qu… | …ls lui en offraient les prémices, ils l'invoquaient, ils déploraient avec elle la mort de son Adonis. Les Hébreux, au contraire, viennent faire leurs offrandes au Temple du Seigneur ; ils déclarent qu'ils tiennent de lui la terre qu'ils possèdent, qu… |
| 0354 | footnotes[(d)].text | …pencer, Des lois rituelles des Hébreux, chapitre 24, § 1. | …pencer, Des lois rituelles des Hébreux, livre 2, chapitre 24, § 1. |
| 0354 | footnotes[(f)].text | Ammien Marcellin, livre 22 Evenerat iisdem diebus Adonia ritu vete… | Ammien Marcellin, livre 22. Evenerat iisdem diebus Adonia ritu vete… |
| 0355 | commentary[1].french_commentary | …erset 13 le mot _brûler_, pour signifier ; chercher avec un soin extraordinaire. | …erset 13 le mot _brûler_, pour signifier, chercher avec un soin extraordinaire. |
| 0355 | footnotes[(a)].text | Voyez Deutéronome 29:17 Vidistis abominationem et sordes ; id e… | Voyez Deutéronome 29:17. Vidistis abominationem et sordes ; id e… |
| 0355 | footnotes[(d)].text | Voyez Exode 19:20. | Voyez Exode 19 et 20. |
| 0356 | chapter_summary | Monument qu'on doit dresser au de là du Jourdain, sur lequel on écrira les… | Monument qu'on doit dresser au-delà du Jourdain, sur lequel on écrira les… |
| 0356 | footnotes[(a)].text | אמרת היום להיות לך לאלהים… ויהוה האמירך … | האמרת היום להיות לך לאלהים… ויהוה האמירך … |
| 0357 | footnotes[(b)].text | Nicolas de Lyre et Vas. ; Grotius et Masius, sur Josué 8:32. | Nicolas de Lyre et Vatable ; Grotius et Masius, sur Josué 8:32. |
| 0358 | commentary[1].french_commentary | …s qui en sont des suites, comme le 29-33 Il n'est pas nécessaire qu'on y ait écr… | …s qui en sont des suites, comme le 29-33. Il n'est pas nécessaire qu'on y ait écr… |
| 0358 | verses[6].french | …, des holocaustes au Seigneur votre Dieu, | …, des holocaustes au Seigneur votre Dieu. |
| 0358 | verses[7].latin | Et immolabis hostias pacificas, comedesque ibi coram Domino Deo tuo, | Et immolabis hostias pacificas, comedésque ibi coram Domino Deo tuo, |
| 0358 | verses[8].latin | …per lapides omnia verba legis hujus plane et lucide. | …per lapides omnia verba legis hujus planè et lucidè. |
| 0359 | commentary[2].french_translation | Simeon, Lévi, etc. se tiendront sur la monta… | Siméon, Lévi, etc. se tiendront sur la monta… |
| 0359 | verses[11].latin | Præcepitque Moyses populo in die illo, dicens : | Præcepítque Moyses populo in die illo, dicens : |
| 0359 | verses[12].french | …ès que vous aurez passé le Jourdain, Simeon, Lévi, Juda, Issachar, Joseph, et Ben… | …ès que vous aurez passé le Jourdain, Siméon, Lévi, Juda, Issachar, Joseph, et Ben… |
| 0359 | verses[9].french | … ô Israël, et écoutez : Vous êtes devenus aujourd'hui le peuple du Seigneur votre… | … ô Israël, et écoutez : Vous êtes devenu aujourd'hui le peuple du Seigneur votre… |
| 0359 | verses[9].latin | Dixeruntque Moyses et Sacerdotes Levitici gene… | Dixerúntque Moyses et Sacerdotes Levitici gene… |
| 0360 | verses[14].latin | Et pronuntiabunt Levitæ, dicentque ad omnes viros Israël, excelsa voce : | Et pronuntiabunt Levitæ, dicéntque ad omnes viros Israël, excelsâ voce : |
| 0360 | verses[15].latin | …ionem Domini, opus manuum artificum, ponetque illud in abscondito. Et respondebit… | …ionem Domini, opus manuum artificum, ponétque illud in abscondito. Et respondebit… |
| 0361 | commentary[1].french_commentary | …'attendre à la malédiction de Dieu, quoi que peut être ils évitent la main des hommes. | …'attendre à la malédiction de Dieu, quoique peut-être ils évitent la main des hommes. |
| 0362 | verses[24].latin | Maledictus qui clam percusserit proximum suum : et dicet o… | Maledictus qui clàm percusserit proximum suum : et dicet o… |
| 0363 | verses[2].latin | Venientque super te universæ benedictiones is… | Veniéntque super te universæ benedictiones is… |
| 0363 | verses[4].latin | …ventris tui, et fructus terræ tuæ, fructusque jumentorum tuorum, greges armentoru… | …ventris tui, et fructus terræ tuæ, fructúsque jumentorum tuorum, greges armentoru… |
| 0364 | commentary[2].latin_quote | BENEDICTÆ RELIQUIÆ TUA. | BENEDICTÆ RELIQUIÆ TUÆ. |
| 0364 | commentary[4].french_commentary | …lés, abattus. Les Septante : ^{(d)} Brisez, froissez. Ce terme se trouve encore au verset 25… | …lés, abattus. Les Septante : ^{(d)} Brisés, froissés. Ce terme se trouve encore au verset 25… |
| 0364 | commentary[4].french_translation | Renversez. | Renversés. |
| 0364 | verses[7].latin | …nus inimicos tuos, qui consurgunt adversum te, corruentes in conspectu tuo : per … | …nus inimicos tuos, qui consurgunt adversùm te, corruentes in conspectu tuo : per … |
| 0364 | verses[8].latin | …uper omnia opera manuum tuarum : benedicetque tibi in terra, quam acceperis. | …uper omnia opera manuum tuarum : benedicétque tibi in terra, quam acceperis. |
| 0365 | verses[10].latin | Videbuntque omnes terrarum populi, quod nomen … | Videbúntque omnes terrarum populi, quod nomen … |
| 0365 | verses[12].latin | …uviam terræ tuæ in tempore suo : benedicetque cunctis operibus manuum tuarum. Et … | …uviam terræ tuæ in tempore suo : benedicétque cunctis operibus manuum tuarum. Et … |
| 0365 | verses[13].latin | …, et non in caudam : et eris semper supra, et non subter : si tamen audieris mand… | …, et non in caudam : et eris semper suprà, et non subter : si tamen audieris mand… |
| 0366 | commentary[3].french_commentary | …t souvent l'Hébreu, ^{(c)} par : La mort_. ^{(d)} Le Seigneur vous attachera la mort._ J'a… | …t souvent l'Hébreu, ^{(c)} par : La mort ^{(d)}. _Le Seigneur vous attachera la mort._ J'a… |
| 0366 | verses[15].latin | Quod si audire nolueris vocem Domini Dei tu… | Quòd si audire nolueris vocem Domini Dei tu… |
| 0366 | verses[21].latin | …s pestilentiam donec consumat te de terra, ad quam ingredieris possidendam. | …s pestilentiam donec consumat te de terrâ, ad quam ingrediêris possidendam. |
| 0366 | verses[22].latin | …ebri et frigore, ardore et æstu, et aëre, corrupto, ac rubigine, et persequatur d… | …ebri et frigore, ardore et æstu, et aëre corrupto, ac rubigine, et persequatur d… |
| 0367 | commentary[5].latin_quote | ÆRE CORRUPTO. | AERE CORRUPTO. |
| 0367 | verses[23].latin | Sit coelum, quod supra te est, æneum : et terra quam calcas, f… | Sit cœlum, quod suprà te est, æneum : et terra quam calcas, f… |
| 0368 | verses[27].french | …'Égypte, et vous serez attaqué d'une galle et d'une démangeaison incurables, dans… | …'Égypte, et vous serez attaqué d'une gale et d'une démangeaison incurables, dans… |
| 0369 | commentary[2].french_commentary | …riginal ^{(b)} signifie, dit-on, une galle sèche ; et le second, une galle remplie de pus, ou de matière. Mais t… | …riginal ^{(b)} signifie, dit-on, une gale sèche ; et le second, une gale remplie de pus, ou de matière. Mais t… |
| 0369 | commentary[2].french_translation | D'une galle et d'une démangeaison incurables. | D'une gale et d'une démangeaison incurables. |
| 0369 | commentary[3].french_commentary | …plutôt marquer, la fureur, la folie, la phrénésie. On se sert de ce terme pour marquer, les accès de phrénésie de Saül, et l'état où David feig… | …plutôt marquer, la fureur, la folie, la frénésie. On se sert de ce terme pour marquer, les accès de frénésie de Saül, et l'état où David feig… |
| 0369 | verses[28].latin | Percutiat te Dominus amentia et cæcitate ac furore mentis : | Percutiat te Dominus amentiâ et cæcitate ac furore mentis : |
| 0369 | verses[29].french | …i, comme fait l'aveugle dans l'obscurité, et que vous ne réussirez dans aucune de… | …i, comme fait l'aveugle dans l'obscurité dont il est toujours environné ; et que vous ne réussirez dans aucune de… |
| 0369 | verses[29].latin | … tenebris, et non dirigas vias tuas. Omnique tempore calumniam sustineas, et opprimaris violentia, nec habeas, qui liberet te. | … tenebris, et non dirigas vias tuas. Omníque tempore calumniam sustineas, et opprimaris violentiâ, nec habeas, qui liberet te. |
| 0370 | commentary[2].french_commentary | … obtenir de lui. Le Targum de Jérusalem ; Et vous n'aurez pas en main de quoi off… | … obtenir de lui. Le Targum de Jérusalem : Et vous n'aurez pas en main de quoi off… |
| 0370 | verses[32].latin | …et deficientibus ad conspectum eorum tota die, et non sit fortitudo in manu tua. | …et deficientibus ad conspectum eorum totâ die, et non sit fortitudo in manu tua. |
| 0371 | verses[40].latin | …bis in omnibus terminis tuis, et non ungeris oleo : quia defluent, et peribunt. | …bis in omnibus terminis tuis, et non ungêris oleo : quia defluent, et peribunt. |
| 0371 | verses[41].latin | Filios generabis et filias, et non frueris eis : quoniam ducentur in captivitat… | Filios generabis et filias, et non fruêris eis : quoniam ducentur in captivitat… |
| 0372 | commentary[2].french_commentary | …aux arbres dans les pays chauds, où ils font communs. | …aux arbres dans les pays chauds, où ils sont communs. |
| 0372 | footnotes[(c)].text | …Épître aux Romains, livre 2 ; et Cyprien. Contre les Juifs, livre 1, chapitre 21 … | …Épître aux Romains, livre 2 ; et Cyprien, Contre les Juifs, livre 1, chapitre 21 … |
| 0373 | commentary[1].french_commentary | …ux de la main de Dieu, et des effets de la grande colère. | …ux de la main de Dieu, et des effets de sa grande colère. |
| 0373 | verses[47].latin | Eo quod non servieris Domino Deo tuo in gaudio… | Eò quòd non servieris Domino Deo tuo in gaudio… |
| 0374 | verses[51].latin | …relinquat tibi triticum, vinum, et oleum armenta boum, et greges ovium : donec t… | …relinquat tibi triticum, vinum, et oleum, armenta boum, et greges ovium : donec t… |
| 0374 | verses[52].french | … que le Seigneur votre Dieu vous donnera. | … que le Seigneur votre Dieu vous donnera ; |
| 0374 | verses[52].latin | …a tua, quam dabit tibi Dominus Deus tuus. | …a tua, quam dabit tibi Dominus Deus tuus : |
| 0375 | verses[53].latin | … Deus tuus, in angustia et vastitate, qua opprimet te hostis tuus. | … Deus tuus, in angustia et vastitate, quâ opprimet te hostis tuus. |
| 0375 | verses[54].latin | Homo delicatus in te, et luxuriosus valde, invidebit fratri suo, et uxori, quæ cu… | Homo delicatus in te, et luxuriosus valdè, invidebit fratri suo, et uxori, quæ cu… |
| 0376 | verses[55].latin | …arnibus filiorum suorum quas comedet : eo quod nihil aliud habeat in obsidione, et penuria qua vastaverint te inimici tui intra portas… | …arnibus filiorum suorum quas comedet : eò quòd nihil aliud habeat in obsidione, et penuria quâ vastaverint te inimici tui intra portas… |
| 0376 | verses[56].french | La femme délicate, accoutumée à une ville molle, qui ne pouvait pas seulement ma… | La femme délicate, accoutumée à une vie molle, qui ne pouvait pas seulement ma… |
| 0376 | verses[57].latin | …dio feminum ejus, et super liberis qui eadem hora nati sunt : comedent enim eos clam propter rerum omnium penuriam in obsidione, et vastitate, qua opprimet te inimicus tuus intra portas … | …dio feminum ejus, et super liberis qui eâdem horâ nati sunt : comedent enim eos clàm propter rerum omnium penuriam in obsidione, et vastitate, quâ opprimet te inimicus tuus intra portas … |
| 0377 | commentary[2].french_commentary | …manière qui surprendra tous ceux qui en feront témoins. | …manière qui surprendra tous ceux qui en seront témoins. |
| 0377 | verses[62].latin | Et remanebitis pauci numero, qui prius eratis sicut astra cœli præ multitudin… | Et remanebitis pauci numero, qui priùs eratis sicut astra cœli præ multitudin… |
| 0377 | verses[63].latin | Et sicut ante lætatus est Dominus super vos, bene vobis faciens, vosque multiplicans : sic lætabitur disperdens vos atque subvertens, ut auferamini de terra, ad quam ingredieris possidendam. | Et sicut antè lætatus est Dominus super vos, benè vobis faciens, vósque multiplicans : sic lætabitur disperdens vos atque subvertens, ut auferamini de terra, ad quam ingrediêris possidendam. |
| 0378 | footnotes[(d)].text | …int Athanase, livre 1, De l'incarnation J. ; Saint Léon le Grand ; Saint Augustin, … | …int Athanase, livre 1, De l'incarnation ; Saint Léon le Grand ; Saint Augustin, … |
| 0378 | verses[64].french | …z là des Dieux étrangers, que vous ignorez vous et vos pères, _des Dieux_ de boi… | …z là des Dieux étrangers, que vous ignoriez vous et vos pères, _des Dieux_ de boi… |
| 0378 | verses[67].latin | Mane dices : Quis mihi det vesperum ? et vespere : Quis mihi det mane ? propter cordis tui formidinem, qua terreberis, et propter ea quæ tuis vide… | Manè dices : Quis mihi det vesperum ? et vesperè : Quis mihi det manè ? propter cordis tui formidinem, quâ terreberis, et propter ea quæ tuis vide… |
| 0379 | footnotes[(c)].text | …re 12, chapitre 2, et livre 13, chapitre 4, et livre 14, chapitre 17, et livre 18,… | …re 12, chapitre 2, et livre 13, chapitres 4 et 5, et livre 14, chapitre 17, et livre 18,… |
| 0379 | footnotes[(d)].text | …io Hierosolymitano, livre 5, chapitre 47 Plurimi venales, pauci emptores : quia … | …io Hierosolymitano, livre 5, chapitre 47. Plurimi venales, pauci emptores : quia … |
| 0379 | verses[68].latin | … per viam de qua dixit tibi ut eam amplius non videres. Ibi venderis inimicis tuis in servos et ancillas,… | … per viam de qua dixit tibi ut eam ampliùs non videres. Ibi vendêris inimicis tuis in servos et ancillas,… |
| 0380 | verses[3].latin | … viderunt oculi tui, signa illa, portentaque ingentia, | … viderunt oculi tui, signa illa, portentáque ingentia, |
| 0381 | commentary[1].french_commentary | …ments de Dieu sont toujours justes, quoi que cachés et impénétrables. Quelques-un… | …ments de Dieu sont toujours justes, quoique cachés et impénétrables. Quelques-un… |
| 0381 | footnotes[(a)].text | …Augustin, Question 50 sur le Deutéronome Nullo modo increpans et arguens hoc diceret, nisi ad eorum quoque culpam pertinere intelligi vellet, ne quisquam se ex hoc excusabilem putet : simul enim ostendit, et sine adjutorio Dei eos intelligere et obedire non posse… Et tamen si adjutorium Dei desit, non ideo excusabile esse hominis vitium ; quonia… | …Augustin, Question 50 sur le Deutéronome. Nullo modo increpans et arguens hoc diceret, nisi ad eorum quoque culpam pertinere intelligi vellet, ne quisquam se ex hoc excusabilem putet : simul enim ostendit, et sine adjutorio Dei eos intelligere et obedire non posse… Et tamen si adjutorium Dei desit, non ideò excusabile esse hominis vitium ; quonia… |
| 0382 | commentary[4].french_commentary | …eux manières : La première ; _Sans les bucherons_ ; c'est-à-dire, à leur exclusion ; eux non compris ; ils n'assistèrent point à l'assemblée. La seconde ; _Sans eux_, sans les compter, quoi qu'ils fussent présents. Il n'y a pas ju… | …eux manières : La première ; _Sans les bûcherons_ ; c'est-à-dire, à leur exclusion ; eux non compris ; ils n'assistèrent point à l'assemblée. La seconde ; _Sans eux_, sans les compter, quoiqu'ils fussent présents. Il n'y a pas ju… |
| 0382 | commentary[4].french_translation | Sans les bucherons, et les porteurs d'eau. | Sans les bûcherons, et les porteurs d'eau. |
| 0382 | verses[11].french | …eure avec vous dans le camp ; sans les bucherons, et les-porteurs d'eau ; | …eure avec vous dans le camp ; sans les bûcherons, et les porteurs d'eau ; |
| 0382 | verses[7].french | …ous êtes venus en ce lieu, Séhon Roi d'Hesebon, et Og Roi de Basan ont marché contr… | …ous êtes venus en ce lieu, Séhon Roi d'Hésébon, et Og Roi de Basan ont marché contr… |
| 0383 | commentary[4].french_commentary | … il la fit aussi avec sa postérité, quoi que ce Patriarche n'eût point encore d'e… | … il la fit aussi avec sa postérité, quoique ce Patriarche n'eût point encore d'e… |
| 0383 | verses[12].latin | Ut transeas in foedere Domini Dei tui, et in jurejurando q… | Ut transeas in fœdere Domini Dei tui, et in jurejurando q… |
| 0383 | verses[16].latin | Vos enim nostis quomodo habitaverimus in terra Ægypti, et quomodo transierimus per medium nationum, quas … | Vos enim nostis quomodò habitaverimus in terra Ægypti, et quomodò transierimus per medium nationum, quas … |
| 0384 | verses[18].latin | Ne forte sit inter vos vir aut mulier, familia a… | Ne fortè sit inter vos vir aut mulier, familia a… |
| 0386 | commentary[1].french_commentary | …cœur qu'il se livrera à ses désirs, pourjoindre celui qui a trop bu, à celui qui… | …cœur qu'il se livrera à ses désirs, pour joindre celui qui a trop bu, à celui qui… |
| 0386 | verses[20].french | …gneur effacera la mémoire de son nom de sous le ciel ; | …gneur effacera la mémoire de son nom de dessous le ciel ; |
| 0386 | verses[20].latin | Et Dominus non ignoscat ei : sed tunc quam maxime furor ejus fumet, et zelus contra homin… | Et Dominus non ignoscat ei : sed tunc quàm maximè furor ejus fumet, et zelus contra homin… |
| 0387 | commentary[2].french_commentary | …rse : _Disce : sed ira cadat naso, rugosaque sanna._ Et Plaute : _Fames et mora b… | …rse : _Disce : sed ira cadat naso, rugosáque sanna._ Et Plaute : _Fames et mora b… |
| 0387 | verses[22].latin | Dicetque sequens generatio, et filii qui nascentur deinceps, et peregrini, qui de longe venerint, videntes plagas terræ illius,… | Dicétque sequens generatio, et filii qui nascentur deinceps, et peregrini, qui de longè venerint, videntes plagas terræ illius,… |
| 0387 | verses[23].latin | …e et salis ardore comburens, ita ut ultra non seratur, nec virens quippiam germin… | …e et salis ardore comburens, ita ut ultrà non seratur, nec virens quippiam germin… |
| 0388 | verses[27].latin | Idcirco iratus est furor Domini contra terram i… | Idcircò iratus est furor Domini contra terram i… |
| 0389 | footnotes[(a)].text | Abenexra, Hiscuni, Sa, etc. | Abenezra, Hiscuni, Sa, etc. |
| 0390 | commentary[1].latin_quote | REDUCET TE DOMINUS DEUS DE CAPTIVITATE TUA | REDUCET TE DOMINUS DE CAPTIVITATE TUA |
| 0391 | verses[5].latin | … tibi, majoris numeri te esse faciet, quam fuerunt patres tui. | … tibi, majoris numeri te esse faciet, quàm fuerunt patres tui. |
| 0392 | commentary[3].french_commentary | On peut traduire l'Hébreu,^{(c)} par ; _Ce précepte n'est point séparé de vous ;_ ou, n'est point caché, n'est point si grand, si merveilleux, que vous n'y puissiez atteindre_, et n'est point éloigné_. Les Septante : ^{(d)} _Ce précepte n'est ni trop pesant, ni trop éloigné de vous_. Saint Paul^{(e)} applique ce passage à la Loi Évangélique, qui dans le fond est la même que celle de Moïse ; puisque le Fils de Dieu n'est pas venu pour détruire, mais pour perfectionner la loi des Juifs, les préceptes que Jésus-Christ nous a don… | On peut traduire l'Hébreu,^{(c)} par : _Ce précepte n'est point séparé de vous ;_ ou, n'est point caché, n'est point si grand, si merveilleux, que vous n'y puissiez atteindre_, et n'est point éloigné_. Les Septante : ^{(d)} _Ce précepte n'est ni trop pesant, ni trop éloigné de vous_. Saint Paul^{(e)} a appliqué ce passage à la Loi Évangélique, qui dans le fond est la même que celle de Moïse ; puisque le Fils de Dieu n'est pas venu pour détruire, mais pour perfectionner la loi des Juifs. Les préceptes que Jésus-Christ nous a don… |
| 0392 | verses[10].latin | … tui, et custodieris præcepta ejus, et cæremonias, quæ in hac lege conscripta sun… | … tui, et custodieris præcepta ejus, et ceremonias, quæ in hac lege conscripta sun… |
| 0393 | verses[12].latin | …œlo situm, ut possit dicere : Quis nostrum valet ad cœlum ascendere, ut deferat i… | …œlo situm, ut possit dicere : Quis nostrûm valet ad cœlum ascendere, ut deferat i… |
| 0393 | verses[13].french | …ions l'entendre, et faire ce qu'on nous a ordonné ? | …ions l'entendre, et faire ce qu'on nous ordonne ? |
| 0393 | verses[14].latin | Sed juxta te est sermo valde, in ore tuo, et in corde tuo, ut facias… | Sed juxta te est sermo valdè, in ore tuo, et in corde tuo, ut facias… |
| 0394 | verses[15].latin | Considera quod hodie proposuerim in conspectu tuo vit… | Considera quòd hodie proposuerim in conspectu tuo vit… |
| 0394 | verses[16].latin | … et vivas, atque multiplicet te, benedicatque tibi in terra, ad quam ingredieris possidendam. | … et vivas, atque multiplicet te, benedicátque tibi in terra, ad quam ingrediêris possidendam. |
| 0394 | verses[18].latin | Prædico tibi hodie quod pereas, et parvo tempore moreris in terra, ad quam Jordane transmisso, ingredieris possidendam. | Prædico tibi hodie quòd pereas, et parvo tempore morêris in terra, ad quam Jordane transmisso, ingrediêris possidendam. |
| 0394 | verses[19].latin | Testes invoco cœlum et terram, quod proposuerim vobis vitam et mortem, ben… | Testes invoco cœlum et terram, quòd proposuerim vobis vitam et mortem, ben… |
| 0396 | commentary[2].french_commentary | …ple dans la terre promise : _Præsertim cum Dominus dixerit : Principalement après… | …ple dans la terre promise : _Præsertim cùm Dominus dixerit : Principalement après… |
| 0396 | footnotes[(b)].text | Deutéronome 28:6 Psaume 120 (ult.). | Deutéronome 28:6 ; Psaume 120 (ult.). |
| 0396 | verses[2].french | Et il leur dit ? J'ai présentement six-vingts ans ; je n… | Et il leur dit : J'ai présentement six-vingts ans ; je n… |
| 0396 | verses[2].latin | …inti annorum sum hodie : non possum ultra egredi, et ingredi, præsertim cum et Dominus dixerit mihi : Non transibi… | …inti annorum sum hodie : non possum ultrà egredi, et ingredi, præsertim cùm et Dominus dixerit mihi : Non transibi… |
| 0396 | verses[4].latin | Facietque Dominus eis sicut fecit Séhon et Og Regibus Amorrhæorum, et terræ eorum, delebitque eos. | Faciétque Dominus eis sicut fecit Sehon et Og Regibus Amorrhæorum, et terræ eorum, delebítque eos. |
| 0396 | verses[5].latin | Cum ergo et hos tradiderit vobis, similite… | Cùm ergo et hos tradiderit vobis, similite… |
| 0397 | verses[7].french | …ce peuple dans la terre que le Seigneur à promise avec serment à leurs pères, et … | …ce peuple dans la terre que le Seigneur a promise avec serment à leurs pères, et … |
| 0398 | commentary[1].french_commentary | …et en faisant le tour des murailles de Jericho, ^{(c)} et lorsqu'on la porta au c… | …et en faisant le tour des murailles de Jéricho, ^{(c)} et lorsqu'on la porta au c… |
| 0399 | verses[12].latin | …num omni populo congregato, tam viris quam mulieribus, parvulis et advenis, qui s… | …num omni populo congregato, tam viris quàm mulieribus, parvulis et advenis, qui s… |
| 0399 | verses[13].french | …_encore_ aucune connaissance, puissent l'entendre, et qu'ils craignent le Seigneu… | …_encore_ aucune connaissance, puissent les entendre, et qu'ils craignent le Seigneu… |
| 0399 | verses[14].latin | Et ait Dominus ad Moysen. Ecce prope sunt dies mortis tuæ : voca Josue, et state in Tabernaculo testimoni, ut præcipiam ei. Abierunt ergo Moyses et Josue, et steterunt in Tabernaculo testimoni : | Et ait Dominus ad Moysen. Ecce propè sunt dies mortis tuæ : voca Josue, et state in Tabernaculo testimonii, ut præcipiam ei. Abierunt ergo Moyses et Josue, et steterunt in Tabernaculo testimonii : |
| 0399 | verses[15].latin | …bi in columna nubis, quæ stetit in introitu Tabernaculi. | …bi in columna nubis, quæ stetit in introïtu Tabernaculi. |
| 0400 | commentary[2].french_commentary | … au verset suivant, et au chapitre 32:20 On trouve souvent cette expression dans… | … au verset suivant, et au chapitre 32:20. On trouve souvent cette expression dans… |
| 0400 | verses[17].latin | …ictiones, ita ut dicat in illo die : Vere quia non est Deus mecum, invenerunt me … | …ictiones, ita ut dicat in illo die : Verè quia non est Deus mecum, invenerunt me … |
| 0401 | verses[20].latin | …tribus ejus, lacte et melle manantem : Cumque comederint, et saturati, crassique fuerint, avertentur ad deos alienos, et servient eis ; detrahentque mihi, et irritum facient pactum me… | …tribus ejus, lacte et melle manantem : Cúmque comederint, et saturati, crassique fuerint, avertentur ad deos alienos, et servient eis ; detrahéntque mihi, et irritum facient pactum me… |
| 0401 | verses[21].french | …foule sur eux, ce cantique portera contr'eux un témoignage, qui vivra dans la bou… | …foule sur eux, ce cantique portera contre eux un témoignage, qui vivra dans la bou… |
| 0401 | verses[23].latin | Præcepitque Dominus Josue filio Nun, et ait : C… | Præcepítque Dominus Josue filio Nun, et ait : C… |
| 0402 | footnotes[(c)].text | …bulæ lapideæ, quas posuerat in ea Moyses. | …bulæ lapideæ, quas posuerat in ea Moyses, etc. |
| 0402 | verses[25].latin | Præcepit Levitis, qui portabant Arcam foederis Domini, dicens : | Præcepit Levitis, qui portabant Arcam fœderis Domini, dicens : |
| 0403 | verses[27].latin | … ingrediente vobiscum, semper contentiose egistis contra Dominum : quanto magis cum mortuus fuero ? | … ingrediente vobiscum, semper contentiosè egistis contra Dominum : quantò magis cùm mortuus fuero ? |
| 0404 | verses[29].latin | Novi enim quod post mortem meam inique agetis, et declinabitis cito de via quam præcepi vobis : et occurren… | Novi enim quòd post mortem meam iniquè agetis, et declinabitis citò de via quam præcepi vobis : et occurren… |
| 0405 | commentary[1].french_commentary | ou plutôt, comme les exhalaisons, qui montant en l'air, se condensent, et forment les nuées, et viennent ensuite tomber en pluie. Les Septante traduisent : ^{(a)} _Que mes discours sententieux soient attendus comme la pluie._ Le Chaldéen : ^{(b)} _Que mon discours soit aussi doux, aussi agréable, que la pluie._ La parole est comparée à la pluie ; les Prédicateurs sont nommés des nuées. ^{(c)} Le Seigneur menace de ne pas laisser pleuvoir la pluie de la parole sur la terre. ^{(d)} Le Sage répandra les paroles de sa sagesse comme une pluie : ^{(e)} _Tanquam imbres mittet eloquia sapientiæ suæ._ Plusieurs Exemplaires latins portent : _Concrescat in pluviam doctrina mea._ | _Esto nunc Sol testis, et hæc mihi terra precanti._ |
| 0405 | commentary[1].french_translation | Que mes instructions soient comme une pluie, qui s'épaissit dans l'air ; | None |
| 0405 | commentary[1].latin_quote | CONCRESCAT UT PLUVIA DOCTRINA MEA. | None |
| 0405 | commentary[1].verse_ref | 2 | 1 |
| 0405 | commentary[2].french_commentary | On traduit l'Hébreu assez diversement : ^{(f)} _Comme une pluie douce tombe sur l'herbe, et comme une pluie véhémente sur les plantes_ ; ou, dans un sens tout contraire : _Comme une eau orageuse tombe sur l'herbe, et comme une pluie véhémente tombe sur l'herbe._ Cette variété justifie assez qu'on ne sait pas précisément la force des termes de l'Original. | ou plutôt, comme les exhalaisons, qui montant en l'air, se condensent, et forment les nuées, et viennent ensuite tomber en pluie. Les Septante traduisent : ^{(a)} _Que mes discours sententieux soient attendus comme la pluie._ Le Chaldéen : ^{(b)} _Que mon discours soit aussi doux, aussi agréable, que la pluie._ La parole est comparée à la pluie ; les Prédicateurs sont nommés des nuées. ^{(c)} Le Seigneur menace de ne pas laisser pleuvoir la pluie de la parole sur la terre. ^{(d)} Le Sage répandra les paroles de sa sagesse comme une pluie : ^{(e)} _Tanquam imbres mittet eloquia sapientiæ suæ._ Plusieurs Exemplaires latins portent : _Concrescat in pluviam doctrina mea._ |
| 0405 | commentary[2].french_translation | Comme la pluie qui tombe sur les plantes, et comme l'eau qui distille sur les herbes. | Que mes instructions soient comme une pluie, qui s'épaissit dans l'air ; |
| 0405 | commentary[2].latin_quote | QUASI IMBER SUPER HERBAM, ET QUASI STILLÆ SUPER GRAMINA. | CONCRESCAT UT PLUVIA DOCTRINA MEA. |
| 0405 | commentary[3].french_commentary | ou, selon Vatable, _Je louerai_, je célébrerai _le nom du Seigneur_. Ou enfin, j'invoque le nom du Seigneur, au commencement de cette harangue ; ou, en le joignant à ce qui précède ; que mes paroles soient comme la pluie qui tombe sur l'herbe, lorsque j'invoque le Seigneur. | On traduit l'Hébreu assez diversement : ^{(f)} _Comme une pluie douce tombe sur l'herbe, et comme une pluie véhémente sur les plantes_ ; ou, dans un sens tout contraire : _Comme une eau orageuse tombe sur l'herbe, et comme une pluie véhémente tombe sur l'herbe._ Cette variété justifie assez qu'on ne sait pas précisément la force des termes de l'Original. |
| 0405 | commentary[3].french_translation | Parce que j'invoquerai le nom du Seigneur ; ^{(g)} | Comme la pluie qui tombe sur les plantes, et comme l'eau qui distille sur les herbes. |
| 0405 | commentary[3].latin_quote | QUIA NOMEN DOMINI INVOCABO. | QUASI IMBER SUPER HERBAM, ET QUASI STILLÆ SUPER GRAMINA. |
| 0405 | commentary[3].verse_ref | 3 | 2 |
| 0405 | commentary[4].french_commentary | admirez sa magnificence, louez sa majesté, craignez sa présence. | ou, selon Vatable, _Je louerai_, je célébrerai _le nom du Seigneur_. Ou enfin, j'invoque le nom du Seigneur, au commencement de cette harangue ; ou, en le joignant à ce qui précède ; que mes paroles soient comme la pluie qui tombe sur l'herbe, lorsque j'invoque le Seigneur. |
| 0405 | commentary[4].french_translation | Célébrez la grandeur de notre Dieu ; | Parce que j'invoquerai le nom du Seigneur ; ^{(g)} |
| 0405 | commentary[4].latin_quote | DATE MAGNIFICENTIAM DEO NOSTRO. | QUIA NOMEN DOMINI INVOCABO. |
| 0405 | commentary[5].chapter |  | 32 |
| 0405 | commentary[5].commentary_id |  | 5 |
| 0405 | commentary[5].french_commentary |  | admirez sa magnificence, louez sa majesté, craignez sa présence. |
| 0405 | commentary[5].french_translation |  | Célébrez la grandeur de notre Dieu ; |
| 0405 | commentary[5].latin_quote |  | DATE MAGNIFICENTIAM DEO NOSTRO. |
| 0405 | commentary[5].verse_ref |  | 3 |
| 0405 | footnotes[(c)].text | Isaïe 60:8 Jude verset 11. | Isaïe 60:8 Jude verset 12. |
| 0405 | verses[2].french | …ur l'herbe, qui ne commence qu'à pousser. | …ur l'herbe, qui ne commence qu'à pousser ; |
| 0407 | verses[6].latin | Hæcine reddis Domino, popule stulte et insi… | Hæccine reddis Domino, popule stulte et insi… |
| 0408 | commentary[1].french_commentary | …otecteur destiné à sa conservation et à la garde, de même que chacun de nous a so… | …otecteur destiné à sa conservation et à sa garde, de même que chacun de nous a so… |
| 0408 | commentary[1].latin_quote | …OS POPULORUM, JUXTA NUMERUM FILIORUM ISRÆL. | …OS POPULORUM, JUXTA NUMERUM FILIORUM ISRAEL. |
| 0408 | footnotes[(b)].text | …yez Origène, Des principes, livre 1, et Contre Celse, pages 249 et 250 ; Eusèbe,… | …yez Origène, Des principes, livre 1, et livre 5 Contre Celse, pages 249 et 250 ; Eusèbe,… |
| 0409 | commentary[1].french_commentary | …as à ses fils, après le meurtre des Sichêmites : ^{(e)} _Nous sommes peu_, _Sumus… | …as à ses fils, après le meurtre des Sichémites : ^{(e)} _Nous sommes peu_, _Sumus… |
| 0409 | footnotes[(a)].text | …ת עמים למספר בני ישראל כי חלק יהוה עמו יקב חבל נחלתו | …ת עמים למספר בני ישראל כי חלק יהוה עמו יעקב חבל נחלתו |
| 0411 | commentary[1].french_commentary | …s petits, qu'en perçant le corps de la mer. Cette similitude marque parfaitement l'extrême affection de Dieu pour son peuple. On peut voir ailleurs ^{(a)} une expression pareille, où Dieu dit, _Qu'il a porté son peuple dans le Désert, comme sur les ailes des aigles._ On peut donner cet autre sens au passage que nous expliquons : ^{(b)} _Comme l'aigle fait son nid, couve ses petits, étend sur eux ses ailes, les prend et les porte sur ses ailes :_ (verset12.) _Ainsi le Seigneur a conduit son pe… | …s petits, qu'en perçant le corps de la mère. Cette similitude marque parfaitement l'extrême affection de Dieu pour son peuple. On peut voir ailleurs ^{(a)} une expression pareille, où Dieu dit, _Qu'il a porté son peuple dans le Désert, comme sur les ailes des aigles._ On peut donner cet autre sens au passage que nous expliquons : ^{(b)} _Comme l'aigle fait son nid, couve ses petits, étend sur eux ses ailes, les prend et les porte sur ses ailes :_ (verset 12.) _Ainsi le Seigneur a conduit son pe… |
| 0411 | commentary[4].french_translation | Pour succer le miel de la pierre, et pour tirer l… | Pour sucer le miel de la pierre, et pour tirer l… |
| 0411 | verses[13].french | …nger les fruits de la campagne, pour succer le miel de la pierre, et _tirer_ l'hu… | …nger les fruits de la campagne, pour sucer le miel de la pierre, et _tirer_ l'hu… |
| 0411 | verses[13].latin | …us agrorum, ut sugeret mel de petra, oleumque de saxo durissimo. | …us agrorum, ut sugeret mel de petra, oleúmque de saxo durissimo. |
| 0412 | footnotes[(b)].text | …entendent les Septante passim, sed hic, σιῶν ταύρων. Voyez saint Jérôme sur Isaïe … | …entendent les Septante passim, sed hic, υἱῶν ταύρων. Voyez saint Jérôme sur Isaïe … |
| 0413 | footnotes[(c)].text | אבית כשית ויטש אלה | עבית כשית ויטש אלה |
| 0413 | verses[17].latin | … Deo, diis quos ignorabant : novi recentesque venerunt, quos non coluerunt patres… | … Deo, diis quos ignorabant : novi recentésque venerunt, quos non coluerunt patres… |
| 0414 | commentary[2].french_commentary | … mépris. Voyez ci-devant, chapitre 31:17 Les Juifs eux-mêmes, ont reconnu que Di… | … mépris. Voyez ci-devant, chapitre 31:17. Les Juifs eux-mêmes, ont reconnu que Di… |
| 0414 | commentary[3].french_commentary | …la verrai sans compassion. Les Septante ; _je ferai voir ce qui leur arrivera dan… | …la verrai sans compassion. Les Septante : _je ferai voir ce qui leur arrivera dan… |
| 0414 | commentary[4].french_commentary | …, quæ aut nullas, aut malas habet leges_^{(c)} Cela marque admirablement les peu… | …, quæ aut nullas, aut malas habet leges_. ^{(c)} Cela marque admirablement les peu… |
| 0414 | commentary[4].french_translation | …mant un autre qui n'est point un peuple,. ^{(c)} | …mant un autre qui n'est point un peuple, |
| 0414 | footnotes[(a)].text | …ι τὸ πάλαι φίλον αὐτῷ φῦλον ἰουδαίων, ἀπολείᾳ κατέγνωστο. | …ι τὸ πάλαι φίλον αὐτῷ φῦλον ἰουδαίων, ἀπωλείᾳ κατέγνωστο. |
| 0414 | footnotes[(d)].text | … 31, Origène, Homélie 2 sur l'Exode, et livre 1 sur le Psaume 36, saint Clément d'Al… | … 31, Origène, Homélie 2 sur l'Exode, et Homélie 1 sur le Psaume 36, saint Clément d'Al… |
| 0415 | commentary[4].french_commentary | …yez ce qu'on a dit sur le chapitre 28:26 On dit principalement cela de ceux qui … | …yez ce qu'on a dit sur le chapitre 28:26. On dit principalement cela de ceux qui … |
| 0416 | commentary[1].french_commentary | …euples que le Roi d'Assyrie avait envoyé dans le pays de Samarie ; ^{(a)} ce qui… | …euples que le Roi d'Assyrie avait envoyés dans le pays de Samarie ; ^{(a)} ce qui… |
| 0416 | footnotes[(c)].text | אפיהם Furor meus illos; supple, conteret. | אפיהם Furor meus illos ; supple, conteret. |
| 0416 | footnotes[(e)].text | … Anima quæ per superbiam, (l'Hébreu elata manu,) aliquid commiserit … peribit de … | … Anima quæ per superbiam, (l'Hébreu elatâ manu,) aliquid commiserit … peribit de … |
| 0416 | verses[27].latin | …ropter iram inimicorum distuli : ne forte superbirent hostes eorum, et dicerent :… | …ropter iram inimicorum distuli : ne fortè superbirent hostes eorum, et dicerent :… |
| 0417 | commentary[1].french_commentary | caser d'injustice, avec ces paroles : _Je … | cuser d'injustice, avec ces paroles : _Je … |
| 0417 | commentary[2].french_commentary | …otre Dieu n'est pas comme les Dieux des nations. Vos ennemis eux-mêmes n'ignoren… | …otre Dieu n'est pas comme les Dieux des autres nations. Vos ennemis eux-mêmes n'ignoren… |
| 0418 | verses[30].latin | …tur unus mille, et duo fugent decem milla ? nonne ideo, quia Deus suus vendidit … | …tur unus mille, et duo fugent decem millia ? nonne ideo, quia Deus suus vendidit … |
| 0419 | commentary[2].french_commentary | …e ville infâme. On a vu au chapitre 29:10, que Moïse dit aux Hébreux de prendre g… | …e ville infâme. On a vu au chapitre 29:18, que Moïse dit aux Hébreux de prendre g… |
| 0419 | commentary[3].french_commentary | …yez ce qu'on a dit sur le chapitre 29:18 Le terrain où étaient autrefois situées… | …yez ce qu'on a dit sur le chapitre 29:18. Le terrain où étaient autrefois situées… |
| 0419 | footnotes[(b)].text | …e, Guerre des Juifs, livre 5, chapitre 5 Tacite, Histoires, livre 5 Cuncta sponte edita, aut manu sata, sive herba tenus aut flore, seu solitam in speciem adolevere, atra et inania velut in cinerem vane… | …e, Guerre des Juifs, livre 5, chapitre 5. Tacite, Histoires, livre 5. Cuncta sponte edita, aut manu sata, sive herbâ tenùs aut flore, seu solitam in speciem adolevêre, atra et inania velut in cinerem vane… |
| 0420 | footnotes[(a)].text | Adeò satis idoneus patientiæ sequester Deus : si injuriam apud eum deposueris, ultor est ; si dolorem, medicus est ; si mortem, resuscitator est. Quantum patientia licet, ut habeat Deum debitorem ? Tertu… | Adeo satis idoneus patientiæ sequester Deus : si injuriam apud eum deposueris, ultor est ; si dolorem, medicus est ; si mortem, resuscitator est. Quantùm patientiæ licet, ut habeat Deum debitorem ? Tertu… |
| 0420 | verses[36].latin | … in servis suis miserebitur : videbit quod infirmata sit manus, et clausi quoque … | … in servis suis miserebitur : videbit quòd infirmata sit manus, et clausi quoque … |
| 0421 | commentary[3].french_commentary | …, et dans des lieux de difficile accès, sont péris comme les autres : et tout de… | …, et dans des lieux de difficile accès, _clausi_, sont péris comme les autres : et tout de… |
| 0421 | footnotes[(e)].text | 2 Maccabées 7:6. | כי אזלת יד |
| 0421 | footnotes[(g)].text | …mie 23:14 ; Osée 7:15 ; Ecclésiastique 2. | …mie 23:14 ; Osée 7:15 ; Ecclésiastique 25:32. |
| 0423 | footnotes[(d)].text | השכיר חצי מדם וחרבי תאכל בשר מדם חלל ושבי… | אשכיר חצי מדם וחרבי תאכל בשר מדם חלל ושבי… |
| 0425 | chapter_summary | Bénédictions prophétiques de Moïse aux souze Tribus d'Israël. | Bénédictions prophétiques de Moïse aux douze Tribus d'Israël. |
| 0425 | verses[48].latin | Locutusque est Dominus ad Moysen in eadem die,… | Locutúsque est Dominus ad Moysen in eadem die,… |
| 0425 | verses[49].french | …ire, des passages ; sur la montagne de Nebo, qui est au pays de Moab, vis-à-vis d… | …ire, des passages ; sur la montagne de Nébo, qui est au pays de Moab, vis-à-vis d… |
| 0425 | verses[50].latin | Quem conscendens jungeris populis tuis, sicut mortuus est Aaro… | Quem conscendens jungêris populis tuis, sicut mortuus est Aaro… |
| 0425 | verses[52].latin | E contra videbis terram, et non ingredieris in eam, quam ego dabo filiis Israël. | E contra videbis terram, et non ingrediêris in eam, quam ego dabo filiis Israël. |
| 0426 | commentary[2].latin_quote | DOMINUS DE SINAÏ VENIT, ET DE SEIR ORTUS EST NOBIS. | DOMINUS DE SINAÏ VENIT, ET DE SEÏR ORTUS EST NOBIS. |
| 0426 | verses[2].latin | . Et ait : Dominus de Sinaï venit, et de Seir ortus est nobis : apparuit de monte Ph… | Et ait : Dominus de Sinaï venit, et de Seïr ortus est nobis : apparuit de monte Ph… |
| 0430 | commentary[2].french_commentary | …rinces. C'est dans ce sens qu'Onkélos l'explique : _Recevez, Seigneur, la prière de Juda… | …rinces. C'est dans ce sens qu'Onkélos l'a expliqué : _Recevez, Seigneur, la prière de Juda… |
| 0430 | commentary[3].french_commentary | …dont il devait partager le pays avec ses. frères. Mais toute la suite veut qu'on … | …dont il devait partager le pays avec ses frères. Mais toute la suite veut qu'on … |
| 0430 | footnotes[(e)].text | Comparez Nombres 1:23 et 26:14 Dans le premier ils sont 59300 et dans … | Comparez Nombres 1:23 et 26:14. Dans le premier ils sont 59300 et dans … |
| 0430 | verses[7].latin | … vocem Judæ, et ad populum suum introduceum : manus ejus pugnabunt pro eo, et ad… | … vocem Judæ, et ad populum suum introduc eum : manus ejus pugnabunt pro eo, et ad… |
| 0432 | commentary[1].french_commentary | …m de Tentation, se donne, non seulement a ce qui arriva à Raphidim ; mais à toute… | …m de Tentation, se donne, non seulement à ce qui arriva à Raphidim ; mais à toute… |

## 92ede25a2 Deuteronomy step 8: resolve 105 flags, repair page breaks and link distinct long-s notes

52 fields.

| page | field | before | after |
|---|---|---|---|
| 0133 | commentary[4].french_commentary | …stice est souvent mise pour la bonté que Dieu exerce envers ses serviteurs, et pour la justice qu'il leur rend, en les récompensant, et en punissant ceux qui les persécutent. ^{(e)} | …stice est souvent mise pour la bonté que |
| 0133 | footnotes[(e)].marker | (e) |  |
| 0133 | footnotes[(e)].tags[0] | verse |  |
| 0133 | footnotes[(e)].text | Voyez 1 Rois 26:23 ; Ésaïe 54:17 ; Job 33:26 ; Psaumes 17:21 etc. |  |
| 0140 | commentary[2].french_commentary | De ces _grandes plaies_, L'Hébreu : ^{(f)} _De ces_ plaies, dont Dieu frappa l'Égypte, pour… | L'Hébreu ^{(f)} : _De ces grandes tentations._ De ces plaies, dont Dieu frappa l'Égypte, pour… |
| 0150 | footnotes[(a)].text | …gite : hæc est enim voluntas Dei. Voyez et Timothée 4:4. | …gite : hæc est enim voluntas Dei. Voyez aussi 1 Timothée 4:4. |
| 0156 | verses[11].latin | Cumque transissent quadraginta dies, et to… | Cúmque transissent quadraginta dies, et to… |
| 0156 | verses[15].latin | Cumque de monte ardente descenderem, et du… | Cúmque de monte ardente descenderem, et du… |
| 0167 | commentary[1].french_commentary | …aré d'une façon bien positive auparavant ? | …aré d'une façon bien positive auparavant. |
| 0167 | commentary[3].french_commentary | …es temporelles. _Le Seigneur_ des Rois, ou plutôt : Le Seigneur des Monarques, des Puissances temporelles. Le Seigneur des Rois, disent Onkélos, et Jonathan. Quelques Hé… | …es temporelles. _Le Seigneur_ des Rois, disent Onkélos, et Jonathan. Quelques Hé… |
| 0197 | footnotes[(f)].text | Voyez Deutéronome 17:5. | Voyez le verset 10 et Deutéronome 17:5. |
| 0198 | footnotes[(f)].text | …hum, chapitre 1, et sur Isaïe, chapitre 57. | …hum, chapitre 1, et sur Isaïe, chapitre 27. |
| 0200 | commentary[1].french_commentary | … à la peine de mort, parce que ce violemment est comme si on niait que Dieu fût C… | … à la peine de mort, parce que ce violement est comme si on niait que Dieu fût C… |
| 0209 | commentary[1].french_commentary | …, pendant qu'ils sont en quelque sorte paitris du sang et du lait de leur mère, et… | …, pendant qu'ils sont en quelque sorte pétris du sang et du lait de leur mère, et… |
| 0216 | footnotes[(b)].text | … 57. Nec turba cessat Entheata Bellona, A matre doctus nec rogare Judæus. | … 57. Nec turba cessat Entheata Bellona, … A matre doctus nec rogare Judæus. |
| 0236 | footnotes[(b)].tags[0] | rabbis | commentators |
| 0236 | footnotes[(b)].tags[1] | commentators |  |
| 0236 | footnotes[(b)].text | Banfr. _Menach._ | Bonfrère ; Ménochius. |
| 0248 | footnotes[(e)].text | והיה בשבתו על כסא ממלכתו וכתב לו את משנה התורה… | והיה כשבתו על כסא ממלכתו וכתב לו את משנה התורה… |
| 0256 | footnotes[(o)].text | La Cité de Dieu, livre 7, chapitre 27. | La Cité de Dieu, livre 7, chapitre 17. |
| 0257 | footnotes[(h)].text | Les rabbins ; Rabbi Salomon ; Hiscuni ; Drusius ; Grot… | Rabbi Salomon ; Hiscuni ; Drusius ; Grot… |
| 0311 | footnotes[(b)].text | …ide, Moré Nebochim, partie 3 ; et Selden. | …ide, Moré Nebochim, partie 3 ; et Selden, Uxor Hebraica, livre 3. |
| 0311 | footnotes[(b)].titles[1].fr |  | Uxor Hebraica |
| 0311 | footnotes[(b)].titles[1].original |  | De uxore Hebraica |
| 0312 | footnotes[(h)].tags[1] | latin |  |
| 0312 | footnotes[(h)].text | Voir Severin. Pinæum, de notis virginit. expresse. | Voyez notamment Séverin Pineau sur les signes de la virginité. |
| 0319 | commentary[1].french_commentary | …icâ_, _Dant naturales, quæ nobis sunt spéciales_. Enfin, plusieurs interprètes pr… | …icâ_, _Dant naturales, quæ nobis sunt speciales_. Enfin, plusieurs interprètes pr… |
| 0325 | footnotes[(b)].text | Ainsi l'entendent Chaldéens, le Paraphraste ; les rabbins … | Ainsi l'entendent les Chaldéens, le Paraphraste ; les rabbins … |
| 0327 | footnotes[(g)].text | …, sur Baronius, Exercitation 2, section 29, et Grotius, sur ce passage. | …, sur Baronius, Exercitation 2, section 19, et Grotius, sur ce passage. |
| 0335 | footnotes[(d)].text | Proverbes 18:22 Voir dicta ad Juges 19:1. | Proverbes 18:22. Voyez ce qui a été dit sur Juges 19:1. |
| 0338 | commentary[3].french_commentary | …us ne vous coucherez point que vous ne le lui ayez rendu. On doit l'entendre à prop… | …us ne vous coucherez point que vous ne lui ayez rendu. On doit l'entendre à prop… |
| 0351 | commentary[2].verse_ref | 2 | 5 |
| 0351 | footnotes[(b)].text | …énius ; Fagius ; Cajetan ; Onkelos, et les rabbins plerique. | …énius ; Fagius ; Cajetan ; Onkelos, et la plupart des rabbins. |
| 0356 | commentary[1].verse_ref | 14 | 17-18 |
| 0358 | commentary[2].verse_ref | 3 | 4 |
| 0360 | commentary[1].french_commentary | … croient qu'au verset 12 la Tribu de Josèphe fait pour deux, savoir pour Éphraïm et … | … croient qu'au verset 12 la Tribu de Joseph fait pour deux, savoir pour Éphraïm et … |
| 0363 | commentary[2].french_commentary | Cela fut principalement accompli dans la… | votre postérité, vos enfants seront bénis. Cela fut principalement accompli dans la… |
| 0363 | commentary[2].french_translation | Le fruit de votre ventre, votre postérité, vos enfants seront bénis. | Le fruit de votre ventre, |
| 0365 | footnotes[(b)].text | Isaïe 9:14 Voir et 19:15. | Isaïe 9:14. Voyez aussi 19:15. |
| 0368 | verses[26].french | …es bêtes de la terre, sans que personne ne se mette en peine de les chasser. | …es bêtes de la terre, sans que personne se mette en peine de les chasser. |
| 0382 | commentary[4].french_commentary | …(d)} _Vos enfants, vos femmes, les étrangers qui sont au milieu de votre camp, depuis celui qui coupe le bois, jusqu'a celui qui porte l'eau._ | …(d)} _Vos enfants, vos femmes, les étran-_ |
| 0393 | verses[12].latin | Nec in cœlo situm, ut possit dicere : Quis nostrûm valet ad cœlum as… | Nec in cœlo situm, ut possis dicere : Quis nostrûm valet ad cœlum as… |
| 0397 | footnotes[(d)].text | L'Hébreu, dans Fagius. | Les Hébreux, dans Fagius. |
| 0401 | commentary[4].verse_ref | 21 | 23 |
| 0402 | commentary[1].verse_ref | 21 | 23 |
| 0408 | commentary[1].french_commentary | …angues formées à la confusion de Babel :opinion qui ne paraît point avoir d'autre fondement qu'une manière de lire des Septante, qui paraît d'autant plus défectueuse, qu'elle est contraire à l'Hébreu, au Caldéen, à la Vulgate, et aux anciennes Versions Grecques. Voici une nouvelle manière de traduire l… | …angues formées à la confusion de Babel : opinion qui ne paraît point avoir d'autre fondement qu'une manière de lire des Septante, qui paraît d'autant plus défectueuse, qu'elle est contraire à l'Hébreu, au Caldéen, à la Vulgate, et aux anciennes Versions Grecques. Voici une nouvelle manière de traduire l… |
| 0412 | footnotes[(b)].tags[4] | latin |  |
| 0412 | footnotes[(b)].text | Ainsi l'entendent les Septante passim, sed hic, υἱῶν ταύρων. Voyez saint Jérôme sur Is… | Ainsi l'entendent généralement les Septante, mais ici, υἱῶν ταύρων. Voyez saint Jérôme sur Is… |
| 0413 | footnotes[(a)].text | Verset 5. 26 Saint Jérôme le traduit par, rectissimu… | Versets 5 et 26. Saint Jérôme le traduit par, rectissimu… |
| 0419 | footnotes[(b)].text | …nania velut in cinerem vanescunt. Voyez et Solin, chapitre 44. | …nania velut in cinerem vanescunt. Voyez aussi Solin, chapitre 44. |
| 0421 | footnotes[(g)].tags[1] |  | latin |
| 0421 | footnotes[(g)].text | Voyez Isaïe 35:3 ; Jérémie 23:14 ; Osée 7:15 ; Ecclésiasti… | Voyez Isaïe 35:3. _Confortate manus dissolutas._ Jérémie 23:14 ; Osée 7:15 ; Ecclésiasti… |

## a2a70ed74 Correct Deuteronomy p. 97 note (c) to Lévitique 26:41 and record misprint

1 fields.

| page | field | before | after |
|---|---|---|---|
| 0167 | footnotes[(c)].text | Lévitique 26:4 Donec erubescat incircumcisa mens eorum… | Lévitique 26:41 Donec erubescat incircumcisa mens eorum… |

## 3a884e738 Deuteronomy: settle nine flags, check remaining links and preserve reviewed errata

52 fields.

| page | field | before | after |
|---|---|---|---|
| 0125 | reference_decisions[0].book |  | exodus |
| 0125 | reference_decisions[0].chapter |  | 20 |
| 0125 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0125 | reference_decisions[0].text |  | Exode, chapitre 20:27 |
| 0125 | reference_decisions[0].verse |  | 17 |
| 0125 | reference_decisions[0].why |  | Printed 20:27 does not exist. Calmet discusses the Samaritan altar at 20:17, Exodus file 321. |
| 0204 | footnotes[(g)].text | Pline, Histoire naturelle, livre 33, chapitre 8. | Pline, Histoire naturelle, livre 8, chapitre 33. |
| 0222 | reference_decisions[0].book |  | deuteronomy |
| 0222 | reference_decisions[0].chapter |  | 12 |
| 0222 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0222 | reference_decisions[0].text |  | chapitre 13:15 |
| 0222 | reference_decisions[0].verse |  | 15 |
| 0222 | reference_decisions[0].why |  | Printed 13:15-17 concerns a condemned city. The permission to eat meat is at 12:15-17. |
| 0243 | commentary[1].french_commentary | …uod agebat tunc interfectio_, dit Saint Grégoire. | …uod agebat tunc interfectio_, dit Saint Augustin. |
| 0291 | reference_decisions[0].book |  | deuteronomy |
| 0291 | reference_decisions[0].chapter |  | 7 |
| 0291 | reference_decisions[0].field |  | footnotes[1].text |
| 0291 | reference_decisions[0].text |  | Deutéronome 7:16 |
| 0291 | reference_decisions[0].verse |  | 3 |
| 0291 | reference_decisions[0].why |  | Printed 6:16 and normalized 7:16 do not mention marriage. The prohibition is at 7:3. |
| 0342 | footnotes[(c)].text | Élien, Histoires variées, livre 4, chapitre 25. | Élien, De la nature des animaux, livre 4, chapitre 25. |
| 0342 | footnotes[(c)].titles[0].fr | Histoires variées | De la nature des animaux |
| 0342 | footnotes[(c)].titles[0].original | Varia historia | De natura animalium |
| 0343 | footnotes[(e)].text | Code de Justinien, livre 5, titre 6, loi 8. | Code de Justinien, livre 5, titre 5, loi 8. |
| 0356 | chapter_summary | …nies qu'on observera, en prononçant les malédictions sur la montagne de Garizim, et les bénédictions sur le mont Hébal. | …nies qu'on observera, en prononçant les bénédictions sur la montagne de Garizim, et les malédictions sur le mont Hébal. |
| 0387 | reference_decisions[0].book |  | 2-kings |
| 0387 | reference_decisions[0].chapter |  | 22 |
| 0387 | reference_decisions[0].field |  | footnotes[1].text |
| 0387 | reference_decisions[0].text |  | 1 Rois 22 |
| 0387 | reference_decisions[0].why |  | Printed 1 Rois 22. The smoke in Psalm 17:9 occurs in 2 Rois 22:9. |
| 0407 | reference_decisions[0].book |  | deuteronomy |
| 0407 | reference_decisions[0].chapter |  | 32 |
| 0407 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0407 | reference_decisions[0].text |  | verset 6 |
| 0407 | reference_decisions[0].verse |  | 5 |
| 0407 | reference_decisions[0].why |  | Printed verse 6. The quoted corrupt generation occurs in verse 5. |
| 0421 | reference_decisions[0].aside |  | doubtful |
| 0421 | reference_decisions[0].field |  | footnotes[7].text |
| 0421 | reference_decisions[0].text |  | 1 Machabées 8:40 |
| 0421 | reference_decisions[0].why |  | Printed 8:40 does not exist. The survivors in 9:40 fit the other citations but the intended number is uncertain. |
| 0421 | reference_decisions[1].book |  | 1-machabees |
| 0421 | reference_decisions[1].chapter |  | 16 |
| 0421 | reference_decisions[1].field |  | footnotes[7].text |
| 0421 | reference_decisions[1].text |  | 16:8 |
| 0421 | reference_decisions[1].verse |  | 8 |
| 0421 | reference_decisions[1].why |  | The preceding reference names 1 Machabées. |
| 0424 | reference_decisions[0].book |  | psalms |
| 0424 | reference_decisions[0].chapter |  | 96 |
| 0424 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0424 | reference_decisions[0].text |  | Psaume quatre-vingt-seize, verset huit |
| 0424 | reference_decisions[0].verse |  | 7 |
| 0424 | reference_decisions[0].why |  | Printed verse eight. The command to the angels is in Psalm 96:7. |

## 2d3677c8c Correct Samaritan altar reference to Exode 20:17 and record printed 20:27

7 fields.

| page | field | before | after |
|---|---|---|---|
| 0125 | commentary[2].french_commentary | …ette addition, sur l'Exode, chapitre 20:27. | …ette addition, sur l'Exode, chapitre 20:17. |
| 0125 | reference_decisions[0].book | exodus |  |
| 0125 | reference_decisions[0].chapter | 20 |  |
| 0125 | reference_decisions[0].field | commentary[1].french_commentary |  |
| 0125 | reference_decisions[0].text | Exode, chapitre 20:27 |  |
| 0125 | reference_decisions[0].verse | 17 |  |
| 0125 | reference_decisions[0].why | Printed 20:27 does not exist. Calmet discusses the Samaritan altar at 20:17, Exodus file 321. |  |

## 2e76e2bde Correct food rules to Deutéronome 12:15-17 and record printed 13:15-17

7 fields.

| page | field | before | after |
|---|---|---|---|
| 0222 | commentary[1].french_commentary | …nne rien de semblable dans le chapitre 13:15-17 il dit au contraire, que l'on pou… | …nne rien de semblable dans le chapitre 12:15-17 il dit au contraire, que l'on pou… |
| 0222 | reference_decisions[0].book | deuteronomy |  |
| 0222 | reference_decisions[0].chapter | 12 |  |
| 0222 | reference_decisions[0].field | commentary[0].french_commentary |  |
| 0222 | reference_decisions[0].text | chapitre 13:15 |  |
| 0222 | reference_decisions[0].verse | 15 |  |
| 0222 | reference_decisions[0].why | Printed 13:15-17 concerns a condemned city. The permission to eat meat is at 12:15-17. |  |

## a89214ae9 Apply five approved Deuteronomy references and three preface corrections

35 fields.

| page | field | before | after |
|---|---|---|---|
| 0291 | footnotes[(b)].text | Exode 34:15 ; Deutéronome 7:16. | Exode 34:15 ; Deutéronome 7:3. |
| 0291 | reference_decisions[0].book | deuteronomy |  |
| 0291 | reference_decisions[0].chapter | 7 |  |
| 0291 | reference_decisions[0].field | footnotes[1].text |  |
| 0291 | reference_decisions[0].text | Deutéronome 7:16 |  |
| 0291 | reference_decisions[0].verse | 3 |  |
| 0291 | reference_decisions[0].why | Printed 6:16 and normalized 7:16 do not mention marriage. The prohibition is at 7:3. |  |
| 0387 | footnotes[(b)].text | Psaume 17:9 et 1 Rois 22, Job 41. | Psaume 17:9 et 2 Rois 22, Job 41. |
| 0387 | reference_decisions[0].book | 2-kings |  |
| 0387 | reference_decisions[0].chapter | 22 |  |
| 0387 | reference_decisions[0].field | footnotes[1].text |  |
| 0387 | reference_decisions[0].text | 1 Rois 22 |  |
| 0387 | reference_decisions[0].why | Printed 1 Rois 22. The smoke in Psalm 17:9 occurs in 2 Rois 22:9. |  |
| 0407 | commentary[1].french_commentary | ci l'Hébreu de tout le verset 6. ^{(a)} _Il s'est corrompu, eux qui ne … | ci l'Hébreu de tout le verset 5. ^{(a)} _Il s'est corrompu, eux qui ne … |
| 0407 | reference_decisions[0].book | deuteronomy |  |
| 0407 | reference_decisions[0].chapter | 32 |  |
| 0407 | reference_decisions[0].field | commentary[0].french_commentary |  |
| 0407 | reference_decisions[0].text | verset 6 |  |
| 0407 | reference_decisions[0].verse | 5 |  |
| 0407 | reference_decisions[0].why | Printed verse 6. The quoted corrupt generation occurs in verse 5. |  |
| 0421 | footnotes[(h)].tags[1] | bad-ref |  |
| 0421 | footnotes[(h)].text | …1:21 ; 4 Rois 9:8 ; 14:26 ; 1 Machabées 8:40 ; 16:8 ; 2 Machabées 12:11. | …1:21 ; 4 Rois 9:8 ; 14:26 ; 1 Machabées 9:40 ; 16:8 ; 2 Machabées 12:11. |
| 0421 | reference_decisions[0].aside | doubtful |  |
| 0421 | reference_decisions[0].field | footnotes[7].text |  |
| 0421 | reference_decisions[0].text | 1 Machabées 8:40 |  |
| 0421 | reference_decisions[0].why | Printed 8:40 does not exist. The survivors in 9:40 fit the other citations but the intended number is uncertain. |  |
| 0421 | reference_decisions[1].book | 1-machabees |  |
| 0421 | reference_decisions[1].chapter | 16 |  |
| 0421 | reference_decisions[1].field | footnotes[7].text |  |
| 0421 | reference_decisions[1].text | 16:8 |  |
| 0421 | reference_decisions[1].verse | 8 |  |
| 0421 | reference_decisions[1].why | The preceding reference names 1 Machabées. |  |
| 0424 | commentary[1].french_commentary | …is du Psaume quatre-vingt-seize, verset huit, où nous lisons : _Que tous ses Anges … | …is du Psaume quatre-vingt-seize, verset sept, où nous lisons : _Que tous ses Anges … |
| 0424 | reference_decisions[0].text | Psaume quatre-vingt-seize, verset huit | Psaume quatre-vingt-seize, verset sept |
| 0424 | reference_decisions[0].why | Printed verse eight. The command to the angels is in Psalm 96:7. | The command to the angels is in Psalm 96:7. The print gives verse eight. |

## 181c33545 Review last 27 Deuteronomy pages against Vienna and record misprints

74 fields.

| page | field | before | after |
|---|---|---|---|
| 0431 | commentary[3].french_commentary | …oïse exprime par ces mots : _Viro sancto._ | …oïse exprime par ces mots : _Viro sancto_ |
| 0431 | footnotes[(c)].text | ידיו רב לו ועצר מצריו תהיה | ידיו רב לו ועזר מצריו תהיה |
| 0433 | footnotes[(c)].text | Vatal. | Vatable. |
| 0433 | verses[10].french | …igneur_, qui offriront de l'encens dans le temps de votre fureur, et qui mettront l'holocau… | …igneur_, qui offriront de l'encens dans _le temps de_ votre fureur, et qui mettront l'holocau… |
| 0434 | footnotes[(e)].text | Josué 15:63 et Psaume 77:68 Jérusalem est mise dans Juda ; et Juges… | Josué 15:63 et Psaume 77:68. Jérusalem est mise dans Juda ; et Juges… |
| 0434 | verses[12].latin | Et Benjamin ait Amantissimus Domini habitabit confidente… | Et Benjamin ait : Amantissimus Domini habitabit confidente… |
| 0436 | footnotes[(a)].text | ממגד תבואת שמש וממג גרש ירחים | ממגד תבואת שמש וממגד גרש ירחים |
| 0438 | footnotes[(a)].text | 3 Rois 22:11 ; Psaumes 43:6 ; Jérémie 34:21 ; Zacharie 1:19 ; 1 Machabées 7:4… | 3 Rois 22:11 ; Psaumes 43:6 ; Ézéchiel 34:21 ; Zacharie 1:19 ; 1 Machabées 7:4… |
| 0439 | footnotes[(a)].text | Voyez Genèse 49:13. | Voyez Genèse 49:14-15. |
| 0440 | footnotes[(b)].text | Voyez Pline, livre 5, chapitre 19 Strabon, livre 16 Josèphe, Guerre des Juifs, livre 2, cha… | Voyez Pline, livre 5, chapitre 19 ; Strabon, livre 16 ; Josèphe, Guerre des Juifs, livre 2, cha… |
| 0441 | verses[20].latin | …atitudine Gad : quasi leo requievit, cepitque brachium et verticem. | …atitudine Gad : quasi leo requievit, cepítque brachium et verticem. |
| 0442 | footnotes[(b)].text | Juges 14:14. | Juges 14:5, 14. |
| 0442 | verses[21].latin | Et vidit principatum suum, quod in parte sua Doctor esset repositus : … | Et vidit principatum suum, quòd in parte sua Doctor esset repositus : … |
| 0443 | commentary[4].french_commentary | …{(f)} _Porte-chaussures d'airain_. Celle que Vulcain | …{(f)} _Porte-chaussures d'airain_. Celles que Vulcain |
| 0444 | footnotes[(h)].text | Plaute, Bacchid. | Plaute, Les Bacchides. |
| 0445 | footnotes[(d)].text | בגאותו שקחים | בגאותו שחקים |
| 0445 | verses[26].french | …y a point de Dieu comme celui d'Israël, qui a eu le cœur si droit. Votre protecteur est … | …y a point de Dieu comme celui d'Israël, _qui a eu_ le cœur si droit. Votre protecteur est … |
| 0445 | verses[26].latin | …us alius ut Deus rectissimi : ascensor cæli auxiliator tuus. Magnificentia ejus discurrunt nubes. | …us alius ut Deus rectissimi : ascensor cœli auxiliator tuus. Magnificentiâ ejus discurrunt nubes. |
| 0446 | verses[27].latin | … et subter brachia sempiterna : ejiciet a facie tua inimicum, dicetque : Conterere. | … et subter brachia sempiterna : ejiciet à facie tua inimicum, dicétque : Conterere. |
| 0446 | verses[28].latin | Habitabit Israel confidenter, et solus. Oculus Jacob in terra frumenti et vini, coelique caligabunt rore. | Habitabit Israël confidenter, et solus. Oculus Jacob in terra frumenti et vini, cœlique caligabunt rore. |
| 0448 | verses[1].latin | Ascendit ergo Moyses de campestribus Moab super monte… | Ascendit ergò Moyses de campestribus Moab super monte… |
| 0449 | verses[2].french | Tout Nephtali, toute la terre d'Éphraïm et de Mana… | Tout Nephthali, toute la terre d'Éphraïm et de Mana… |
| 0449 | verses[2].latin | Et universum Nephtali, terramque Ephraïm et Manasse, et omnem terram… | Et universum Nephthali, terrámque Ephraïm et Manasse, et omnem terram… |
| 0450 | footnotes[(b)].text | Hilaire, sur Matthieu, Chapitre 20, no 10 Si quis conditionem et mortis, et sepul… | Hilaire, sur Matthieu, chapitre 20, no 10. Si quis conditionem et mortis, et sepul… |
| 0450 | footnotes[(c)].text | Ibidem, sur Matthieu, Chapitre 17, no 2. | Ibidem, sur Matthieu, chapitre 17, no 2. |
| 0450 | footnotes[(d)].text | Voyez les Notes sur Saint Hilaire, page 709 et 710 de la nouvelle édition. | Voyez les Notes sur Saint Hilaire, pages 709 et 710 de la nouvelle édition. |
| 0450 | footnotes[(e)].text | Ambroise, sur Caïn et Abel, livre 1, Chapitre 2, no 8 Non legimus de eo sicut de cæteris, qui… | Ambroise, sur Caïn et Abel, livre 1, chapitre 2, no 8. Non legimus de eo sicut de cæteris, qui… |
| 0450 | reference_decisions[0].book |  | psalms |
| 0450 | reference_decisions[0].chapter |  | 67 |
| 0450 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0450 | reference_decisions[0].text |  | Psaume 68 |
| 0450 | reference_decisions[0].verse |  | 19 |
| 0450 | reference_decisions[0].why |  | The Chaldean paraphrase uses Hebrew Psalm 68. The ascent and captives quoted here are in Vulgate Psalm 67:19. |
| 0450 | reference_decisions[1].book |  | canticle-of-canticles |
| 0450 | reference_decisions[1].chapter |  | 1 |
| 0450 | reference_decisions[1].field |  | commentary[1].french_commentary |
| 0450 | reference_decisions[1].text |  | chapitre premier verset 5 du Cantique des Cantiques |
| 0450 | reference_decisions[1].verse |  | 5 |
| 0450 | reference_decisions[1].why |  | Calmet cites the Chaldean paraphrase on this verse. |
| 0450 | verses[4].latin | Dixitque Dominus ad eum : Hæc est terra, pro… | Dixítque Dominus ad eum : Hæc est terra, pro… |
| 0450 | verses[5].latin | Mortuusque est ibi Moyses servus Domini, in te… | Mortuúsque est ibi Moyses servus Domini, in te… |
| 0451 | footnotes[(b)].text | …me, sur Amos, chapitre 8. Cujus sepultura locus, quia in cœlum ascenderat, non po… | …me, sur Amos, chapitre 8. Cujus sepulturæ locus, quia in cœlum ascenderat, non po… |
| 0452 | footnotes[(a)].text | Quid. l'Hébreu, dans Munster. | Quelques Hébreux, dans Munster. |
| 0453 | verses[10].latin | Et non surrexit ultra Propheta in Israël sicut Moyses, quem n… | Et non surrexit ultrà Propheta in Israël sicut Moyses, quem n… |
| 0453 | verses[8].latin | Fleueruntque eum filii Israël in campestribus M… | Fleverúntque eum filii Israël in campestribus M… |
| 0453 | verses[9].latin | Josue vero filius Nun repletus est Spiritu sapient… | Josue verò filius Nun repletus est Spiritu sapient… |
| 0455 | commentary[1].french_commentary | …x de tous les hommes, leur dit : ^{(a)} "Lorsque je parle aux autres Prophètes, "je ne me manifeste à eux qu'en visions ou en songes ; mais il n'en est pas de "même de mon serviteur Moïse, qui est le serviteur très fidèle de ma maison ; "je lui parle familièrement, et face à face, et non pas par figures, et par éni- mes. Ce grand homme ^{(b)} a été aimé de Dieu et des hommes, et sa mémoire est en bénédiction : le Seigneur lui a donné une gloire égale à celle des "Saints ; il l'a rendu grand et redoutable à ses ennemis, et il a lui-même apaisé "les monstres par ses paroles. Dieu l'a élevé en honneur devant les Rois, et lui "a prescrit ses Ordonnances devant son peuple, et lui a fait voir sa gloire : Il "l'a sanctifié dans sa foi et dans sa douceur, et il l'a choisi d'entre tous les "hommes : il l'a écouté, et entendu sa voix, et il l'a fait entrer dans la nuée, "pour lui donner sa loi de vie et de science, en présence de tout son peuple. "Voilà ce que le Saint-Esprit nous appren… | …x de tous les hommes, leur dit : ^{(a)} « Lorsque je parle aux autres Prophètes, je ne me manifeste à eux qu'en visions ou en songes ; mais il n'en est pas de même de mon serviteur Moïse, qui est le serviteur très fidèle de ma maison ; je lui parle familièrement, et face à face, et non pas par figures, et par énigmes. » Ce grand homme ^{(b)} « a été aimé de Dieu et des hommes, et sa mémoire est en bénédiction : le Seigneur lui a donné une gloire égale à celle des Saints ; il l'a rendu grand et redoutable à ses ennemis, et il a lui-même apaisé les monstres par ses paroles. Dieu l'a élevé en honneur devant les Rois, et lui a prescrit ses Ordonnances devant son peuple, et lui a fait voir sa gloire : Il l'a sanctifié dans sa foi et dans sa douceur, et il l'a choisi d'entre tous les hommes : il l'a écouté, et entendu sa voix, et il l'a fait entrer dans la nuée, pour lui donner sa loi de vie et de science, en présence de tout son peuple. » Voilà ce que le Saint-Esprit nous appren… |
| 0456 | commentary[1].french_commentary | … les oppositions qui s'y remarquent, ne sont pas moins admirables, et nous font admirer la profondeur de la sagesse de … | … les oppositions qui s'y remarquent, ne font pas moins admirer la profondeur de la sagesse de … |
| 0456 | footnotes[(b)].text | … 1 ; Stromates, livre 5 ; Saint Justin, Seconde Apologie ; Tertullien, Apologéti… | … 1 ; Stromates, livre 5 ; Saint Justin, Exhortation aux Grecs et Seconde Apologie ; Tertullien, Apologéti… |
| 0456 | footnotes[(b)].titles[3].fr | Seconde Apologie | Exhortation aux Grecs |
| 0456 | footnotes[(b)].titles[3].original | Apologia secunda | Parænesis ad Græcos |
| 0456 | footnotes[(b)].titles[4].fr | Apologétique | Seconde Apologie |
| 0456 | footnotes[(b)].titles[4].original | Apologeticum | Apologia secunda |
| 0456 | footnotes[(b)].titles[5].fr | De Noé et de l'arche | Apologétique |
| 0456 | footnotes[(b)].titles[5].original | De Noe et arca | Apologeticum |
| 0456 | footnotes[(b)].titles[6].fr | Thérapeutique | De Noé et de l'arche |
| 0456 | footnotes[(b)].titles[6].original | Graecarum affectionum curatio | De Noe et arca |
| 0456 | footnotes[(b)].titles[7].fr |  | Thérapeutique |
| 0456 | footnotes[(b)].titles[7].original |  | Graecarum affectionum curatio |
| 0456 | reference_decisions[0].aside |  | other_work |
| 0456 | reference_decisions[0].field |  | footnotes[1].text |
| 0456 | reference_decisions[0].text |  | chapitre 47 |
| 0456 | reference_decisions[0].why |  | Chapter 47 of Tertullian’s Apologeticum. |
| 0457 | commentary[1].french_commentary | …e du Nil, comme du sein de son origine, et y est exposé dans un coffre de jonc, par ses … | …e du Nil, comme du sein de son origine, y ayant été exposé dans un coffre de jonc, par ses … |
| 0457 | footnotes[(g)].tags[1] | latin | title |
| 0457 | footnotes[(g)].text | Voir Tulle, livre 3, De natura Deorum. | Voyez Cicéron, De la nature des dieux, livre 3. |
| 0457 | footnotes[(g)].titles[0].fr |  | De la nature des dieux |
| 0457 | footnotes[(g)].titles[0].original |  | De natura deorum |
| 0457 | footnotes[(h)].tags[3] |  | title |
| 0457 | footnotes[(h)].text | Diodore de Sicile apud Justin Martyr, Parænesi ad Græcos. παρὰ μὲν τοῖς Ἰουδαίοις μωσῆν τὸν καλ… | Diodore de Sicile dans Justin Martyr, Exhortation aux Grecs. παρὰ μὲν τοῖς Ἰουδαίοις μωσῆν τὸν καλ… |
| 0457 | footnotes[(h)].titles[0].fr |  | Exhortation aux Grecs |
| 0457 | footnotes[(h)].titles[0].original |  | Parænesis ad Græcos |
| 0458 | footnotes[(a)].text | Préparation évangélique, livre 9, Chapitre 4. | Préparation évangélique, livre 9, chapitre 4. |
| 0458 | footnotes[(b)].text | … De animalibus sacris, tome 1, livre 2, Chapitre 34 et Huet, Demonstratio Evangelica, proposition 4, Chapitre 3 et suivants. | … De animalibus sacris, tome 1, livre 2, chapitre 34 et Huet, Demonstratio Evangelica, proposition 4, chapitre 3 et suivants. |

## 05de1ef21 Settle Deuteronomy references and languages, check samples and validate long s note IDs

477 fields.

| page | field | before | after |
|---|---|---|---|
| 0072 | reference_decisions[0].book |  | deuteronomy |
| 0072 | reference_decisions[0].chapter |  | 1 |
| 0072 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0072 | reference_decisions[0].text |  | verset 3 |
| 0072 | reference_decisions[0].verse |  | 3 |
| 0076 | language_decisions[0].field |  | commentary[3].french_commentary |
| 0076 | language_decisions[0].text |  | Simon bâtit Adjada, dans la Sephela |
| 0078 | language_decisions[0].field |  | footnotes[3].text |
| 0078 | language_decisions[0].lang |  | la |
| 0078 | language_decisions[0].text |  | habitantium in Iabes, etc |
| 0085 | reference_decisions[0].book |  | deuteronomy |
| 0085 | reference_decisions[0].chapter |  | 2 |
| 0085 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0085 | reference_decisions[0].text |  | Chapitre suivant, verset 14 |
| 0085 | reference_decisions[0].verse |  | 14 |
| 0087 | reference_decisions[0].book |  | deuteronomy |
| 0087 | reference_decisions[0].chapter |  | 2 |
| 0087 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0087 | reference_decisions[0].text |  | verset 29 |
| 0087 | reference_decisions[0].verse |  | 29 |
| 0087 | reference_decisions[1].aside |  | doubtful |
| 0087 | reference_decisions[1].field |  | footnotes[3].text |
| 0087 | reference_decisions[1].text |  | Psaumes 10:9-10 |
| 0087 | reference_decisions[1].why |  | Psalm 10 has no verses 9 and 10 in this numbering. The reference to the eyes is ambiguous. |
| 0087 | reference_decisions[2].book |  | psalms |
| 0087 | reference_decisions[2].chapter |  | 16 |
| 0087 | reference_decisions[2].field |  | footnotes[3].text |
| 0087 | reference_decisions[2].text |  | 16:2 |
| 0087 | reference_decisions[2].verse |  | 2 |
| 0087 | reference_decisions[3].book |  | psalms |
| 0087 | reference_decisions[3].chapter |  | 32 |
| 0087 | reference_decisions[3].field |  | footnotes[3].text |
| 0087 | reference_decisions[3].text |  | 32:18 |
| 0087 | reference_decisions[3].verse |  | 18 |
| 0087 | reference_decisions[4].book |  | psalms |
| 0087 | reference_decisions[4].chapter |  | 33 |
| 0087 | reference_decisions[4].field |  | footnotes[3].text |
| 0087 | reference_decisions[4].text |  | 33:16 |
| 0087 | reference_decisions[4].verse |  | 16 |
| 0097 | reference_decisions[0].book |  | deuteronomy |
| 0097 | reference_decisions[0].chapter |  | 1 |
| 0097 | reference_decisions[0].field |  | commentary[2].french_commentary |
| 0097 | reference_decisions[0].text |  | verset 1 du chapitre 1 |
| 0097 | reference_decisions[0].verse |  | 1 |
| 0101 | language_decisions[0].field |  | commentary[1].french_commentary |
| 0101 | language_decisions[0].text |  | Gessuri et de Machati |
| 0105 | reference_decisions[0].book |  | deuteronomy |
| 0105 | reference_decisions[0].chapter |  | 3 |
| 0105 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0105 | reference_decisions[0].text |  | verset 23 |
| 0105 | reference_decisions[0].verse |  | 23 |
| 0108 | reference_decisions[0].book |  | deuteronomy |
| 0108 | reference_decisions[0].chapter |  | 4 |
| 0108 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0108 | reference_decisions[0].text |  | verset 12 |
| 0108 | reference_decisions[0].verse |  | 12 |
| 0109 | reference_decisions[0].aside |  | other_work |
| 0109 | reference_decisions[0].field |  | footnotes[2].text |
| 0109 | reference_decisions[0].text |  | chapitre 6 |
| 0109 | reference_decisions[0].why |  | Continuation of the preceding historical citation about the tablets. |
| 0109 | reference_decisions[1].aside |  | other_work |
| 0109 | reference_decisions[1].field |  | footnotes[3].text |
| 0109 | reference_decisions[1].text |  | chapitre 19 |
| 0109 | reference_decisions[1].why |  | Continuation of the preceding historical citation about the tablets. |
| 0121 | language_decisions[0].field |  | commentary[0].french_commentary |
| 0121 | language_decisions[0].text |  | Araba de Moab |
| 0134 | reference_decisions[0].book |  | deuteronomy |
| 0134 | reference_decisions[0].chapter |  | 3 |
| 0134 | reference_decisions[0].field |  | footnotes[4].text |
| 0134 | reference_decisions[0].text |  | verset 11 |
| 0134 | reference_decisions[0].verse |  | 11 |
| 0136 | reference_decisions[0].book |  | deuteronomy |
| 0136 | reference_decisions[0].chapter |  | 20 |
| 0136 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0136 | reference_decisions[0].text |  | chapitre 20:10 |
| 0136 | reference_decisions[0].verse |  | 10 |
| 0136 | reference_decisions[1].book |  | deuteronomy |
| 0136 | reference_decisions[1].chapter |  | 23 |
| 0136 | reference_decisions[1].field |  | commentary[0].french_commentary |
| 0136 | reference_decisions[1].text |  | 23:6 |
| 0136 | reference_decisions[1].verse |  | 6 |
| 0140 | language_decisions[0].field |  | footnotes[3].text |
| 0140 | language_decisions[0].lang |  | la |
| 0140 | language_decisions[0].text |  | Et phtisis, et vomicæ putres, et dimidium crus |
| 0144 | reference_decisions[0].book |  | 1-kings |
| 0144 | reference_decisions[0].chapter |  | 9 |
| 0144 | reference_decisions[0].field |  | footnotes[3].text |
| 0144 | reference_decisions[0].text |  | chapitre 9 |
| 0144 | reference_decisions[1].aside |  | other_work |
| 0144 | reference_decisions[1].field |  | footnotes[3].text |
| 0144 | reference_decisions[1].text |  | chapitre 38 |
| 0144 | reference_decisions[1].why |  | Augustine, De vera religione. |
| 0148 | reference_decisions[0].aside |  | other_work |
| 0148 | reference_decisions[0].field |  | footnotes[0].text |
| 0148 | reference_decisions[0].text |  | chapitre 35 |
| 0148 | reference_decisions[0].why |  | Citation of Solin. |
| 0149 | reference_decisions[0].aside |  | other_work |
| 0149 | reference_decisions[0].field |  | footnotes[2].text |
| 0149 | reference_decisions[0].text |  | verset 425 |
| 0149 | reference_decisions[0].why |  | Citation of Πολυχάλκος. Odyssée, livre 15. |
| 0157 | reference_decisions[0].book |  | deuteronomy |
| 0157 | reference_decisions[0].chapter |  | 10 |
| 0157 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0157 | reference_decisions[0].text |  | chapitre 10 verset 10 |
| 0157 | reference_decisions[0].verse |  | 10 |
| 0158 | commentary[4].french_commentary | …it le même que celui qui porte le nom d'Em- | …it le même que celui qui porte le nom d'_Em-_ |
| 0158 | reference_decisions[0].book |  | deuteronomy |
| 0158 | reference_decisions[0].chapter |  | 9 |
| 0158 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0158 | reference_decisions[0].text |  | versets 18 |
| 0158 | reference_decisions[0].verse |  | 18 |
| 0158 | reference_decisions[1].book |  | deuteronomy |
| 0158 | reference_decisions[1].chapter |  | 10 |
| 0158 | reference_decisions[1].field |  | commentary[0].french_commentary |
| 0158 | reference_decisions[1].text |  | verset 10 du chapitre suivant |
| 0158 | reference_decisions[1].verse |  | 10 |
| 0159 | language_decisions[0].field |  | commentary[1].french_commentary |
| 0159 | language_decisions[0].lang |  | la |
| 0159 | language_decisions[0].text |  | Rebelles fuistis |
| 0160 | reference_decisions[0].book |  | deuteronomy |
| 0160 | reference_decisions[0].chapter |  | 9 |
| 0160 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0160 | reference_decisions[0].nth |  | 2 |
| 0160 | reference_decisions[0].text |  | verset 18 |
| 0160 | reference_decisions[0].verse |  | 18 |
| 0163 | language_decisions[0].field |  | commentary[0].french_commentary |
| 0163 | language_decisions[0].text |  | à Bené-Jacan |
| 0163 | reference_decisions[0].book |  | deuteronomy |
| 0163 | reference_decisions[0].chapter |  | 10 |
| 0163 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0163 | reference_decisions[0].text |  | verset 10 |
| 0163 | reference_decisions[0].verse |  | 10 |
| 0173 | reference_decisions[0].aside |  | other_work |
| 0173 | reference_decisions[0].field |  | footnotes[3].text |
| 0173 | reference_decisions[0].text |  | chapitre 36 |
| 0173 | reference_decisions[0].why |  | Solinus on irrigation. |
| 0183 | language_decisions[0].field |  | footnotes[8].text |
| 0183 | language_decisions[0].lang |  | la |
| 0183 | language_decisions[0].text |  | Levantes manus puras sine ira, etc |
| 0183 | reference_decisions[0].book |  | deuteronomy |
| 0183 | reference_decisions[0].chapter |  | 12 |
| 0183 | reference_decisions[0].field |  | footnotes[4].text |
| 0183 | reference_decisions[0].text |  | versets 11 |
| 0183 | reference_decisions[0].verse |  | 11 |
| 0183 | reference_decisions[1].book |  | deuteronomy |
| 0183 | reference_decisions[1].chapter |  | 14 |
| 0183 | reference_decisions[1].field |  | footnotes[4].text |
| 0183 | reference_decisions[1].text |  | chapitres 14:23 |
| 0183 | reference_decisions[1].verse |  | 23 |
| 0183 | reference_decisions[2].book |  | deuteronomy |
| 0183 | reference_decisions[2].chapter |  | 16 |
| 0183 | reference_decisions[2].field |  | footnotes[4].text |
| 0183 | reference_decisions[2].text |  | 16:2 |
| 0183 | reference_decisions[2].verse |  | 2 |
| 0183 | reference_decisions[3].book |  | deuteronomy |
| 0183 | reference_decisions[3].chapter |  | 12 |
| 0183 | reference_decisions[3].field |  | commentary[1].french_commentary |
| 0183 | reference_decisions[3].text |  | versets 11 |
| 0183 | reference_decisions[3].verse |  | 11 |
| 0190 | reference_decisions[0].book |  | deuteronomy |
| 0190 | reference_decisions[0].chapter |  | 12 |
| 0190 | reference_decisions[0].field |  | footnotes[1].text |
| 0190 | reference_decisions[0].text |  | Verset 15 |
| 0190 | reference_decisions[0].verse |  | 15 |
| 0196 | language_decisions[0].field |  | footnotes[0].text |
| 0196 | language_decisions[0].lang |  | la |
| 0196 | language_decisions[0].text |  | Philo, _de victimas offerentibus |
| 0202 | reference_decisions[0].book |  | 1-thessalonians |
| 0202 | reference_decisions[0].chapter |  | 4 |
| 0202 | reference_decisions[0].field |  | footnotes[1].text |
| 0202 | reference_decisions[0].text |  | 1 Thessaloniciens 4:12 |
| 0202 | reference_decisions[0].verse |  | 13 |
| 0202 | reference_decisions[0].why |  | Printed 1 Thessaloniciens 4:12. The local Vulgate has Ut non contristemini at verse 13. |
| 0205 | language_decisions[0].field |  | commentary[1].french_commentary |
| 0205 | language_decisions[0].lang |  | la |
| 0205 | language_decisions[0].text |  | Et Getulus Oryx hebeti lautissima cœna |
| 0208 | language_decisions[0].field |  | commentary[0].french_commentary |
| 0208 | language_decisions[0].text |  | Tout reptile, volatile |
| 0211 | reference_decisions[0].book |  | deuteronomy |
| 0211 | reference_decisions[0].chapter |  | 14 |
| 0211 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0211 | reference_decisions[0].text |  | versets 28 |
| 0211 | reference_decisions[0].verse |  | 28 |
| 0216 | reference_decisions[0].aside |  | other_work |
| 0216 | reference_decisions[0].field |  | footnotes[0].text |
| 0216 | reference_decisions[0].text |  | chapitres 7 |
| 0216 | reference_decisions[0].why |  | Citation of ιλάλληλον eorum, etc. Vatable. Voyez Buxtorf, Synagogue juive. |
| 0222 | reference_decisions[0].book |  | deuteronomy |
| 0222 | reference_decisions[0].chapter |  | 12 |
| 0222 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0222 | reference_decisions[0].nth |  | 1 |
| 0222 | reference_decisions[0].text |  | verset 22 |
| 0222 | reference_decisions[0].verse |  | 22 |
| 0225 | reference_decisions[0].aside |  | other_work |
| 0225 | reference_decisions[0].field |  | footnotes[7].text |
| 0225 | reference_decisions[0].text |  | chapitre 5 |
| 0225 | reference_decisions[0].why |  | Citation of Ainsi l'entendent Maïmonide ; et la Misna, De Pascha. |
| 0230 | reference_decisions[0].aside |  | other_work |
| 0230 | reference_decisions[0].field |  | footnotes[4].text |
| 0230 | reference_decisions[0].text |  | chapitres 10 |
| 0230 | reference_decisions[0].why |  | Citation of Ésaïe 58:13 Voyez Buxtorf, Synagogue judaïque. |
| 0236 | reference_decisions[0].book |  | deuteronomy |
| 0236 | reference_decisions[0].chapter |  | 16 |
| 0236 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0236 | reference_decisions[0].text |  | verset 18 du chapitre précédent |
| 0236 | reference_decisions[0].verse |  | 18 |
| 0241 | reference_decisions[0].book |  | deuteronomy |
| 0241 | reference_decisions[0].chapter |  | 21 |
| 0241 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0241 | reference_decisions[0].text |  | chapitre 21 verset 5 |
| 0241 | reference_decisions[0].verse |  | 5 |
| 0242 | reference_decisions[0].aside |  | other_work |
| 0242 | reference_decisions[0].field |  | footnotes[1].text |
| 0242 | reference_decisions[0].text |  | chapitre 1 |
| 0242 | reference_decisions[0].why |  | Citation of Buxtorf, Synagogue judaïque. |
| 0247 | reference_decisions[0].aside |  | other_work |
| 0247 | reference_decisions[0].field |  | footnotes[0].text |
| 0247 | reference_decisions[0].text |  | chapitre 3 |
| 0247 | reference_decisions[0].why |  | Citation of Maïmonide, Halachoth Melachim. |
| 0247 | reference_decisions[1].aside |  | other_work |
| 0247 | reference_decisions[1].field |  | footnotes[0].text |
| 0247 | reference_decisions[1].text |  | chapitre 2 |
| 0247 | reference_decisions[1].why |  | Citation of Halachoth Melachim, chapitre 3. Voyez Schikard, De jure regis. |
| 0256 | footnotes[(e)].text | Voyez Lévitique 18. 21 et 27. 20. 2. 23 et hic, verset 12. | Voyez Lévitique 18:21 et 27 ; 20:2, 23 et hic, verset 12. |
| 0256 | reference_decisions[0].book |  | deuteronomy |
| 0256 | reference_decisions[0].chapter |  | 18 |
| 0256 | reference_decisions[0].field |  | footnotes[4].text |
| 0256 | reference_decisions[0].text |  | verset 12 |
| 0256 | reference_decisions[0].verse |  | 12 |
| 0257 | language_decisions[0].field |  | commentary[0].french_commentary |
| 0257 | language_decisions[0].lang |  | la |
| 0257 | language_decisions[0].text |  | in Trullo |
| 0265 | reference_decisions[0].book |  | deuteronomy |
| 0265 | reference_decisions[0].chapter |  | 19 |
| 0265 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0265 | reference_decisions[0].text |  | verset 8 |
| 0265 | reference_decisions[0].verse |  | 8 |
| 0270 | language_decisions[0].field |  | commentary[0].french_commentary |
| 0270 | language_decisions[0].lang |  | la |
| 0270 | language_decisions[0].text |  | Et sacrum effodit medio de limite saxum |
| 0273 | reference_decisions[0].aside |  | other_work |
| 0273 | reference_decisions[0].field |  | footnotes[2].text |
| 0273 | reference_decisions[0].text |  | chapitre 5 |
| 0273 | reference_decisions[0].why |  | Citation of 6 ; et Fagius, sur ce passage. Voyez et Schickard, Jus regium. |
| 0276 | reference_decisions[0].aside |  | other_work |
| 0276 | reference_decisions[0].field |  | footnotes[1].text |
| 0276 | reference_decisions[0].text |  | chapitre 5 |
| 0276 | reference_decisions[0].why |  | Citation of Voyez Schickard, Jus regium. |
| 0278 | reference_decisions[0].book |  | deuteronomy |
| 0278 | reference_decisions[0].chapter |  | 20 |
| 0278 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0278 | reference_decisions[0].text |  | versets 10 |
| 0278 | reference_decisions[0].verse |  | 10 |
| 0278 | reference_decisions[1].book |  | exodus |
| 0278 | reference_decisions[1].chapter |  | 34 |
| 0278 | reference_decisions[1].field |  | footnotes[2].text |
| 0278 | reference_decisions[1].text |  | 34:15 |
| 0278 | reference_decisions[1].verse |  | 15 |
| 0278 | reference_decisions[2].book |  | exodus |
| 0278 | reference_decisions[2].chapter |  | 34 |
| 0278 | reference_decisions[2].field |  | footnotes[2].text |
| 0278 | reference_decisions[2].text |  | verset 16 |
| 0278 | reference_decisions[2].verse |  | 16 |
| 0282 | reference_decisions[0].aside |  | other_work |
| 0282 | reference_decisions[0].field |  | footnotes[0].text |
| 0282 | reference_decisions[0].text |  | chapitre 6 |
| 0282 | reference_decisions[0].why |  | Citation of Maïmonide, Halachoth Malachim. |
| 0289 | reference_decisions[0].book |  | deuteronomy |
| 0289 | reference_decisions[0].chapter |  | 21 |
| 0289 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0289 | reference_decisions[0].text |  | verset 7 |
| 0289 | reference_decisions[0].verse |  | 7 |
| 0289 | reference_decisions[1].book |  | deuteronomy |
| 0289 | reference_decisions[1].chapter |  | 21 |
| 0289 | reference_decisions[1].field |  | commentary[0].french_commentary |
| 0289 | reference_decisions[1].text |  | verset 8 |
| 0289 | reference_decisions[1].verse |  | 8 |
| 0290 | reference_decisions[0].book |  | deuteronomy |
| 0290 | reference_decisions[0].chapter |  | 21 |
| 0290 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0290 | reference_decisions[0].text |  | verset 8 |
| 0290 | reference_decisions[0].verse |  | 8 |
| 0296 | language_decisions[0].field |  | commentary[0].french_commentary |
| 0296 | language_decisions[0].text |  | Bereschit Rabba |
| 0296 | reference_decisions[0].aside |  | other_work |
| 0296 | reference_decisions[0].field |  | footnotes[0].text |
| 0296 | reference_decisions[0].text |  | chapitre 24 |
| 0296 | reference_decisions[0].why |  | Citation of Selden, De successionibus in bona. |
| 0297 | reference_decisions[0].aside |  | other_work |
| 0297 | reference_decisions[0].field |  | footnotes[0].text |
| 0297 | reference_decisions[0].text |  | chapitres 5 |
| 0297 | reference_decisions[0].why |  | Citation of Selden, De successionibus in bona. |
| 0298 | reference_decisions[0].aside |  | other_work |
| 0298 | reference_decisions[0].field |  | footnotes[0].text |
| 0298 | reference_decisions[0].text |  | chapitre 3 |
| 0298 | reference_decisions[0].why |  | Citation of Buxtorf, Synagogue judaïque. |
| 0299 | language_decisions[0].field |  | commentary[0].french_commentary |
| 0299 | language_decisions[0].lang |  | la |
| 0299 | language_decisions[0].text |  | virgis sanguineis |
| 0302 | language_decisions[0].field |  | commentary[0].french_commentary |
| 0302 | language_decisions[0].lang |  | la |
| 0302 | language_decisions[0].text |  | à Deo |
| 0302 | reference_decisions[0].aside |  | other_work |
| 0302 | reference_decisions[0].field |  | footnotes[3].text |
| 0302 | reference_decisions[0].text |  | chapitre 10 |
| 0302 | reference_decisions[0].why |  | Citation of Tertullien, Contre les Juifs. |
| 0306 | reference_decisions[0].aside |  | other_work |
| 0306 | reference_decisions[0].field |  | footnotes[2].text |
| 0306 | reference_decisions[0].text |  | chapitre 4 |
| 0306 | reference_decisions[0].why |  | Citation of Maïmonide, dans Grotius ; et Julius Firmicus. |
| 0307 | reference_decisions[0].aside |  | other_work |
| 0307 | reference_decisions[0].field |  | footnotes[4].text |
| 0307 | reference_decisions[0].text |  | chapitre 4 |
| 0307 | reference_decisions[0].why |  | Citation of Guillaume de Paris, Des lois. |
| 0309 | reference_decisions[0].aside |  | other_work |
| 0309 | reference_decisions[0].field |  | footnotes[6].text |
| 0309 | reference_decisions[0].text |  | chapitre 13 |
| 0309 | reference_decisions[0].why |  | Citation of Des lois. |
| 0312 | reference_decisions[0].aside |  | other_work |
| 0312 | reference_decisions[0].field |  | footnotes[5].text |
| 0312 | reference_decisions[0].text |  | chapitre 25 |
| 0312 | reference_decisions[0].why |  | Citation of François Valès, De la philosophie sacrée. |
| 0313 | reference_decisions[0].book |  | deuteronomy |
| 0313 | reference_decisions[0].chapter |  | 22 |
| 0313 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0313 | reference_decisions[0].text |  | ℣. 21 |
| 0313 | reference_decisions[0].verse |  | 21 |
| 0317 | reference_decisions[0].aside |  | doubtful |
| 0317 | reference_decisions[0].field |  | footnotes[7].text |
| 0317 | reference_decisions[0].text |  | verset 2 |
| 0317 | reference_decisions[0].why |  | Grotius on Potiphar. The chapter intended for verse 2 is unclear. |
| 0327 | reference_decisions[0].aside |  | other_work |
| 0327 | reference_decisions[0].field |  | footnotes[5].text |
| 0327 | reference_decisions[0].text |  | chapitre 9 |
| 0327 | reference_decisions[0].why |  | Citation of Tertullien, De la pudicité. |
| 0330 | reference_decisions[0].aside |  | other_work |
| 0330 | reference_decisions[0].field |  | footnotes[0].text |
| 0330 | reference_decisions[0].text |  | Tobie, chapitre 15 |
| 0330 | reference_decisions[0].why |  | Ambrose, De Tobia. |
| 0333 | reference_decisions[0].aside |  | other_work |
| 0333 | reference_decisions[0].field |  | footnotes[1].text |
| 0333 | reference_decisions[0].text |  | chapitre 3 |
| 0333 | reference_decisions[0].why |  | Citation of Schickard, Du droit royal. |
| 0334 | reference_decisions[0].aside |  | other_work |
| 0334 | reference_decisions[0].field |  | footnotes[1].text |
| 0334 | reference_decisions[0].text |  | chapitre 29 |
| 0334 | reference_decisions[0].why |  | Citation of Buxtorf, Synagogue judaïque. |
| 0336 | language_decisions[0].field |  | commentary[2].french_commentary |
| 0336 | language_decisions[0].lang |  | la |
| 0336 | language_decisions[0].text |  | Et torrere parant flammis, et frangere saxo |
| 0337 | reference_decisions[0].aside |  | other_work |
| 0337 | reference_decisions[0].field |  | footnotes[0].text |
| 0337 | reference_decisions[0].text |  | verset 686 |
| 0337 | reference_decisions[0].why |  | Citation of τα γὰρ ψυχὴ πέλεται δειλοῖσι βροτοῖσι. Hésiode, oper. et dies. |
| 0341 | reference_decisions[0].aside |  | other_work |
| 0341 | reference_decisions[0].field |  | footnotes[2].text |
| 0341 | reference_decisions[0].text |  | chapitre 20 |
| 0341 | reference_decisions[0].why |  | Citation of Buxtorf, Synagogue judaïque. |
| 0342 | reference_decisions[0].aside |  | other_work |
| 0342 | reference_decisions[0].field |  | footnotes[0].text |
| 0342 | reference_decisions[0].text |  | chapitre 17 |
| 0342 | reference_decisions[0].why |  | Citation of Maïmonide, Halach Sanhédrin. |
| 0343 | reference_decisions[0].aside |  | other_work |
| 0343 | reference_decisions[0].field |  | footnotes[6].text |
| 0343 | reference_decisions[0].nth |  | 1 |
| 0343 | reference_decisions[0].text |  | chapitre 14 |
| 0343 | reference_decisions[0].why |  | Citation of Voir Selden, De successione in bona. |
| 0345 | footnotes[(b)].text | Nombres 27:4. | Nombres 27:3. |
| 0346 | reference_decisions[0].aside |  | other_work |
| 0346 | reference_decisions[0].field |  | footnotes[0].text |
| 0346 | reference_decisions[0].text |  | chapitre 229 |
| 0346 | reference_decisions[0].why |  | Citation of Achmet, Onirocritique. |
| 0347 | reference_decisions[0].book |  | deuteronomy |
| 0347 | reference_decisions[0].chapter |  | 25 |
| 0347 | reference_decisions[0].field |  | commentary[2].french_commentary |
| 0347 | reference_decisions[0].text |  | verset 11 |
| 0347 | reference_decisions[0].verse |  | 11 |
| 0357 | reference_decisions[0].book |  | exodus |
| 0357 | reference_decisions[0].chapter |  | 20 |
| 0357 | reference_decisions[0].field |  | commentary[2].french_commentary |
| 0357 | reference_decisions[0].text |  | chapitres 20 |
| 0360 | reference_decisions[0].book |  | deuteronomy |
| 0360 | reference_decisions[0].chapter |  | 27 |
| 0360 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0360 | reference_decisions[0].nth |  | 1 |
| 0360 | reference_decisions[0].text |  | verset 14 |
| 0360 | reference_decisions[0].verse |  | 14 |
| 0360 | reference_decisions[1].book |  | deuteronomy |
| 0360 | reference_decisions[1].chapter |  | 27 |
| 0360 | reference_decisions[1].field |  | commentary[0].french_commentary |
| 0360 | reference_decisions[1].text |  | verset 12 |
| 0360 | reference_decisions[1].verse |  | 12 |
| 0365 | reference_decisions[0].book |  | isaie |
| 0365 | reference_decisions[0].chapter |  | 19 |
| 0365 | reference_decisions[0].field |  | footnotes[1].text |
| 0365 | reference_decisions[0].text |  | 19:15 |
| 0365 | reference_decisions[0].verse |  | 15 |
| 0374 | reference_decisions[0].book |  | ezechiel |
| 0374 | reference_decisions[0].chapter |  | 17 |
| 0374 | reference_decisions[0].field |  | footnotes[1].text |
| 0374 | reference_decisions[0].text |  | verset 12 |
| 0374 | reference_decisions[0].verse |  | 12 |
| 0378 | reference_decisions[0].aside |  | other_work |
| 0378 | reference_decisions[0].field |  | footnotes[3].text |
| 0378 | reference_decisions[0].text |  | chapitre 11 |
| 0378 | reference_decisions[0].why |  | Citation of Saint Irénée, livre 4 ; Tertullien, Contre les Juifs. |
| 0379 | language_decisions[0].field |  | footnotes[3].text |
| 0379 | language_decisions[0].lang |  | la |
| 0379 | language_decisions[0].text |  | Plurimi venales, pauci emptores |
| 0383 | reference_decisions[0].book |  | deuteronomy |
| 0383 | reference_decisions[0].chapter |  | 27 |
| 0383 | reference_decisions[0].field |  | commentary[2].french_commentary |
| 0383 | reference_decisions[0].text |  | chapitres 27 |
| 0383 | reference_decisions[1].book |  | deuteronomy |
| 0383 | reference_decisions[1].chapter |  | 29 |
| 0383 | reference_decisions[1].field |  | commentary[2].french_commentary |
| 0383 | reference_decisions[1].text |  | verset 14 |
| 0383 | reference_decisions[1].verse |  | 14 |
| 0384 | language_decisions[0].field |  | commentary[1].french_commentary |
| 0384 | language_decisions[0].text |  | jus de Rosch |
| 0389 | reference_decisions[0].book |  | psalms |
| 0389 | reference_decisions[0].chapter |  | 147 |
| 0389 | reference_decisions[0].field |  | footnotes[2].text |
| 0389 | reference_decisions[0].text |  | Psaume 147:20 |
| 0389 | reference_decisions[0].verse |  | 9 |
| 0389 | reference_decisions[0].why |  | Psaume 147:20 refers to Non fecit taliter omni nationi in Vulgate numbering. |
| 0397 | reference_decisions[0].book |  | deuteronomy |
| 0397 | reference_decisions[0].chapter |  | 27 |
| 0397 | reference_decisions[0].field |  | commentary[2].french_commentary |
| 0397 | reference_decisions[0].text |  | chapitres 27 |
| 0397 | reference_decisions[1].book |  | deuteronomy |
| 0397 | reference_decisions[1].chapter |  | 32 |
| 0397 | reference_decisions[1].field |  | footnotes[2].text |
| 0397 | reference_decisions[1].text |  | Chapitre 32:48 |
| 0397 | reference_decisions[1].verse |  | 48 |
| 0402 | reference_decisions[0].book |  | deuteronomy |
| 0402 | reference_decisions[0].chapter |  | 31 |
| 0402 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0402 | reference_decisions[0].text |  | Verset 22 |
| 0402 | reference_decisions[0].verse |  | 22 |
| 0405 | reference_decisions[0].book |  | jude |
| 0405 | reference_decisions[0].chapter |  | 1 |
| 0405 | reference_decisions[0].field |  | footnotes[2].text |
| 0405 | reference_decisions[0].text |  | verset 12 |
| 0405 | reference_decisions[0].verse |  | 12 |
| 0413 | reference_decisions[0].book |  | deuteronomy |
| 0413 | reference_decisions[0].chapter |  | 33 |
| 0413 | reference_decisions[0].field |  | footnotes[0].text |
| 0413 | reference_decisions[0].text |  | Versets 5 |
| 0413 | reference_decisions[0].verse |  | 5 |
| 0414 | reference_decisions[0].book |  | psalms |
| 0414 | reference_decisions[0].chapter |  | 36 |
| 0414 | reference_decisions[0].field |  | footnotes[3].text |
| 0414 | reference_decisions[0].text |  | Psaume 36 |
| 0419 | reference_decisions[0].aside |  | other_work |
| 0419 | reference_decisions[0].field |  | footnotes[1].text |
| 0419 | reference_decisions[0].text |  | chapitre 44 |
| 0419 | reference_decisions[0].why |  | Citation of atra et inania velut in cinerem vanescunt. Voyez aussi Solin. |
| 0426 | reference_decisions[0].book |  | psalms |
| 0426 | reference_decisions[0].chapter |  | 67 |
| 0426 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0426 | reference_decisions[0].text |  | versets 9 |
| 0426 | reference_decisions[0].verse |  | 9 |
| 0428 | reference_decisions[0].book |  | deuteronomy |
| 0428 | reference_decisions[0].chapter |  | 33 |
| 0428 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0428 | reference_decisions[0].text |  | versets 3 |
| 0428 | reference_decisions[0].verse |  | 3 |
| 0451 | reference_decisions[0].aside |  | other_work |
| 0451 | reference_decisions[0].field |  | footnotes[2].text |
| 0451 | reference_decisions[0].text |  | chapitre 25 |
| 0451 | reference_decisions[0].why |  | Citation of Saint Isidore, De vita et morte sanctorum. |
| 0458 | reference_decisions[0].aside |  | other_work |
| 0458 | reference_decisions[0].field |  | footnotes[1].text |
| 0458 | reference_decisions[0].nth |  | 2 |
| 0458 | reference_decisions[0].text |  | chapitre 3 |
| 0458 | reference_decisions[0].why |  | Huet, Demonstratio Evangelica. |
