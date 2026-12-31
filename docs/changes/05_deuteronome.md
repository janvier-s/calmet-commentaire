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
