# Judith closing report

Pages 35 to 165 correspond to Vienna images 427 to 557 in the 1712 volume.
All 131 pages matched at offset 392. The final comparison with main shows changes on 129 pages.
Gemini read the errata. Sonnet read scans where Gemini struggled with the script,
including Greek. The Vienna OCR ran locally.

## What changed

- Applied all three errata from Vienna image 757. On dissertation p20, printed p350,
  the correction reads “nous n’aurions, selon Joseph, aucun”. This edit is in the
  untracked raw_json in the main checkout. On pp93 and 94 the corrections are
  “Elaï” and “que le père de Judith”. No other introductory work was requested.
- Checked all 444 notes, including 134 Greek, 10 Hebrew, 112 Latin and 67 flagged
  references. These groups overlap. Text changed in 211 notes, with metadata alone
  changed in five more. No empty notes or unresolved old-ref, abbrev or bad-ref tags remain.
  The second reading of p47 (f) resolved the one rescan request.
- The alignment matched 82.6% of words. Reviewed 60 A, 40 N and 173 B candidates,
  all six blocks missing from the text comparison and none missing from the OCR.
  Two blocks belonged to the same lost paragraph on p101, two to the verse columns
  and two to notes. The comparison pass changed 39 pages. Restoring the continuation
  of 8:12 moved the existing comment on 8:16 to the second slot on p101.
- Of 194 italic flags on 95 pages, changed 187 spans on 91 pages and declined seven.
  The same report exposed wording errors on pp97, 103, 109, 116, 119 and 132.
  On p103 the scans read “non pas pour nous perdre, mais pour nous instruire”.
- [Reference decisions](18_judith_refs.md) cover all 31 final rows.
  The [Judith checklist](../../scripts/TODO.md#judith) records the final review.

## Editorial choices

I retained modern spelling and agreement in “divers supplices” (84), “commanda” (89) and “jetés” (99).
On p138 the review restored “Rendez-lui tous vos actions de grâces”. Both scans
read tous. I read it as the people being addressed, matching omnes in the Latin. On p147 the type and the Greek support
“fonder”. Both scans support 3398 on p162. The two printed (a) markers on p142 keep
their existing distinct labels in the edited text.

In the Greek I read κύκλῳ for κύπλω on p37 (c), τελευταῖοι for τελαῖοι on p37 (e)
and νυκτὸς for νυκτὶς on p131 (d). On p73 (c) I expanded the author of
*Contre Ctésiphon* as Eschine. On p119 (c) I used chant 3 for the line beginning
“Οὐ νέμεσις”. The final review below records later decisions.

## Second review

Sonnet and Gemini read all 131 pages, with no failed pages. They agreed on 69 applied changes.
Opus settled another 69. The run left 35 proposals open, reported 17 problems and settled 24 queue
items. The two batches are logged in the main checkout under `docs/agent_review/18_judith.json`.
The counts describe the run before the corrections below.

- On p38 I used hauts for the walls. On p39 the gate lemma belongs to 1:3.
  The marginal date on p45 now sits in the annotation for 1:12 on p44.
- On p59 I separated the end of 3:13 from 3:14 and on p156 the end of 16:12 from 16:13.
  On p114 the commentary starts at “Elle les peigna”. Its first sentence had been in the translation.
- On p72 the king of Hésébon is Séhon, as in Nombres 21:26. On p107 I retained the correction
  to Léandre. On p135 the calls now match the Greek references to the heart and the bed.
  On p149 “avec elle” refers to Judith.
- On p154 (c) the two short strokes in πονούντων match. The closer scan and Calmet’s
  “travail” support this reading. On pp103 and 151 I retained the unusual printed forms
  νουθέτεσιν and ὑπειφώνει for the editor. I left the erratum on p94 intact.
- All 346 chapter and verse pairs are unique. Judith 7:24-25 and 13:29-31 are on pp92 and 138.
  The next scans show the same verses above the chapter heading. No duplicates were added.

## Final review

The owner reviewed all 29 cards in chat. The review restored the printed Iliad book 4
on p44 and corrected Greek readings including νουθέτησιν on p103 and ὑπεφώνει on p151.
On p154 (b) the local Septuagint confirms 2 Rois 5:22 for the quoted Greek.

The editor queue is empty. All seven scan alerts were false positives.
Gemini read both scans. Sonnet checked enlargements of pp130 and 139.

- Both copies have “dans la plaine” on p36, “se fit mordre” on p105 and “se para de” on p132.
- The full list in 3:1 on p55 is present. The OCR repeated “la Mésopotamie” and
  pulled 3348 from the margin. The date is already in the verse annotation.
- On p130 the clearer Vienna copy shows the same italic a in both instances of
  Bagoas. In the other copy the ink joins the letters before (c).
- On p139 the OCR put part of 13:29-31 in the chapter summary. Those verses appear
  once each on p138. The summary keeps the modern spelling Holopherne for printed
  Holofernes. The large initial A in “Alors” at 14:1 is roman, as is the rest of the word.

## Post-audit clean-up

A scan-backed clean-up after the independent review updated 56 pages (details in git diff):

- **Owner decisions:** p44 (e) changed from Iliad 4 (`Δ,`) to Iliad 1 (Achilles' sceptre oath, 1.233-239), and `data/18_judith/errata.json` updated to match; p77 restored printed `Cimon`; p80 (d) restored printed wording as `Judith 3:13.`; p116 (d) restored printed `Matthieu 7:22.`.
- **Card-review regression:** p55 (e) restored `Σαμουλίς` for printed `Σαμȣλίς` (was changed to `Σαμυλίς`).
- **Print discrepancies:** p77 added the 9-dot break in the Martial quotation; p94 restored `S. Fulgence` (twice) and removed stray italics in note (c); p138 v.21 `sæculum` and v.28 `ita est,`; p153 v.8 French `Mérari`; p156 comm[1] set `cette armée` and `ennemis` roman inside the Syriac quotation.
- **Name spelling:** unified French `Holofernes` (pp63, 78 including summary and Greek quote, 80, 81, 92, 129, 136, 139, 145; Latin ablative `Holoferne` kept on pp83, 89, 125) and `Ecbatanes` (pp35, 38, 40), plus `Ussérius` (p37), `Hésébon` (p72, 5 places including `Hésé-`), and `Cisson` (p81), matching the print.
- **Greek slips and accents:** p47 (e) `ἠκολούθησαν`; p51 (e) `πεδίον`, `τοῦ τε`; p51 (f) `πάντων`, `ὑψηλοτάτῳ`, `χιόνι` (`ἀνεκλείπτον` kept as printed); p61 (a) `ἀφανισμὸν`; p63 (a) `ὅλον`; p65 (c) `παντὸς`; p73 (b) `πόλεις`; p93 (a) `παρεμβολὴν`; p111 (a) `ἀμφαδὸν`; p118 (b) `τυροῦ`; p122 (a) `σοῦ`; p127 (a) `Οὗ` (rough breathing); p132 (b) `Στόρεσαν`; p145 (a) `ἀλλὰ`; p147 (d) `ἀγαθὰ`; p156 (b) `ἐπτοήθησαν` and restored printed `ἐνετράπησαν` (both scans read `ἐνετράπησαν`); p160 (a, b) `ἄσκησιν`.
- **Punctuation:** corrected 33 commentary marks across 29 pages (plus p154 `french_translation` and p147 `latin_quote`), 7 verse marks (p87 v7:5 la, p107 v9:3 la, p112 v9:18 fr, p115 v10:4 la, p124 v11:13 fr, p126 v11:20 fr, p129 v12:9 fr), and 5 footnote marks across all 444 notes (p40 (a) `lit :`, p51 (c) `eis_.`, p53 (a) `lit :`, p103 (a) `corrompu,`, p154 (d) `Latinum,`), all checked on the Vienna scan.

## Kraken comparison

The original training split excluded nine Judith pages from this draw. The stock model supplied
line shapes on 12 other Vienna pages. After the review, 440 of 906 lines could be labelled from
the text. The stock model missed 30 of 4,283 words (0.70%). Round 12 missed 21 (0.49%).
Both scores use exactly the same lines. They do not measure performance on the omitted lines.
The original test sets and model weights are unchanged.

The read-only training audit found 330 saved line labels on nine Judith pages.
Five changed on pp132, 140 and 146. One on p128 no longer aligns after the Latin correction.
Recheck those six before reusing the labels. The audit and both score files are in the main
checkout under `scripts/cache/judith_close_20261229_hLRcq6w1/`.

## Verification

The test suite had 709 Python passes, four skips and 54 JavaScript passes. The two fields with unmatched underscores
still span the page turn between pp93 and 94. Note order is unchanged.
Both scans agreed with ten random aligned passages on pp63, 67, 71, 72, 97, 120,
140, 142, 145 and 155 and ten additional lines chosen independently of alignment
on pp37, 50, 76, 83, 122, 137, 144, 151, 152 and 165, allowing for modern spelling.

## Later rules (January 2027)

16 print slips are now in `errata.json`. The open card (p. 77 Cimon) is closed as kept. Text unchanged.

## Field changes by commit

## 25b782cae judith: apply the three printed errata and record the dissertation correction

2 fields.

| page | field | before | after |
|---|---|---|---|
| 0093 | commentary[2].french_commentary | Dans l'ancienne Vulgate, au lieu d'Elai, _fils de Jamnor_, on lit _Helchias_, f… | Dans l'ancienne Vulgate, au lieu d'Elaï, _fils de Jamnor_, on lit _Helchias_, f… |
| 0094 | commentary[1].french_commentary | …ques Commentateurs ^{(d)} ont voulu que Judith ait été de la tribu de Ruben, par… | …ques Commentateurs ^{(d)} ont voulu que le père de Judith ait été de la tribu de Ruben, par… |

## e41c81abc judith: restore the footnotes from both scans and clear stale tags

233 fields.

| page | field | before | after |
|---|---|---|---|
| 0036 | footnotes[(e)].tags[0] | classical | greek |
| 0036 | footnotes[(e)].tags[1] | abbrev | classical |
| 0036 | footnotes[(e)].tags[3] | uncertain |  |
| 0036 | footnotes[(e)].text | Idem. lib. 1. cap. 102. [UNCERTAIN GREEK] | Le même, livre 1, chapitre 102. Στρατευσάμενος ἐπὶ τοὺς Πέρσας, πρώτοισι τε τουτοῖσι ἐπεθήκατο, καὶ πρώτους Μήδων ὑπεικόους ἐποίησε. Μετὰ δὲ ἔχων δύο ταῦτα ἔθνεα… κατεστρέφετο τὴν Ἀσίαν, ἀπ᾿ ἄλλου, ἐπ᾿ ἄλλο ἰὼν ἔθνος. |
| 0037 | footnotes[(a)].text | Infra ℣. 5. | Ci-après, verset 5. |
| 0037 | footnotes[(c)].text | Hérodote, livre 1, chapitre 98. Οἰκοδομήθην τείχεα μεγάλα ἰσχυρὰ ἑπτὰ κύκλῳ ἑστηκότα. μιμησάμενοι δὶ ἀπὸ τοῦ τάδε· ὡς ὁ ἕτερος τοῦ ἑτέρου κύκλος ταῖσι προμαχεῶσι μόνοισι ὑψηλότερος. Τὸ μὲν τὶ καὶ τὸ χωρίον συμμαχέει, πυλεῶνός ἐὸν, | Hérodote, livre 1, chapitre 98. Οἰκοδομέει τείχεα μεγάλα ἕτερον ἑτέρῳ κύκλῳ ἐνεστῶτα. μεμηχάνηται δὲ οὕτω τὸ τεῖχος ὥστε ὁ ἕτερος τοῦ ἑτέρου κύκλος τοῖσι προμαχεῶσι μούνοισι ἐστὶ ὑψηλότερος. Τὸ μὲν τὶ κου καὶ τὸ χωρίον συμμαχέει, κολωνὸς ἐὼν, |
| 0037 | footnotes[(e)].text | Hérodote, au même endroit. Τῷ μὲν δὴ πρώτῳ κύκλῳ αἱ προμαχεῶνες εἰσὶ λευκαὶ, τῷ δὲ δευτέρῳ, μέλαιναι· τρίτῳ δὲ κύκλῳ, φοινικέαι· τετάρτῳ δὲ, κυάνεαι· πέμπτῳ δὲ, σανδαράκιναι. δὶ δὲ ὃς τέτακται αἱ προμαχεῶνες, ὁ μὲν κασσιτέρῳ περιηργυρωμένος, ὁ δὲ κατακεχρυσωμένος ἔχων τὰς προμαχεῶνας. | Hérodote, au même endroit. Τοῦ μὲν δὴ πρώτου κύκλου οἱ προμαχεῶνες εἰσὶ λευκοὶ, τοῦ δὲ δευτέρου, μέλανες ; τρίτου δὲ κύκλου, φοινίκεοι ; τετάρτου δὲ κυάνεοι. πέμπτου δὲ σανδαρακίνοι… δύο δὲ οἱ τελευταῖοι εἰσι ὁ μὲν καταργυρωμένους, ὁ δὲ κατακεχρυσωμένους ἔχων τοὺς προμαχεῶνας. |
| 0038 | footnotes[(a)].text | אבעבועה | אעבת |
| 0039 | footnotes[(a)].text | Πύργους αὐτῆς ἴσους ἐπὶ τῆς πόλεως αὐτῆς πηχῶν ἑκατὸν, καὶ τὸ Πλάτος αὐτῆς ἐθεμελίωσε εἰς πήχεις ἑξήκοντα. καὶ ἐποίησε τὰς πύλας αὐτῆς πύλας διεγειρομένας εἰς ὕψος πηχῶν ἑβδομήκοντα, καὶ τὸ Πλάτος αὐτῆς πηχῶν τεσσαράκοντα. Ita et versio antiqua Latina in Manuscripto Sancti Germani Pratensis. | Πύργους αὐτοῦ ἔστησε ἐπὶ ταῖς πύλαις αὐτῆς πηχῶν ἑκατὸν, καὶ τὸ Πλάτος αὐτῆς ἐθεμελίωσε εἰς πήχεις ἑξήκοντα. καὶ ἐποίησε τὰς πύλας αὐτῆς πύλας διεγειρομένας εἰς ὕψος πηχῶν ἑβδομήκοντα, καὶ τὸ Πλάτος αὐτῶν πήχεις τεσσαράκοντα. De même dans l'ancienne version latine, manuscrit de Saint-Germain-des-Prés. |
| 0040 | footnotes[(a)].text | …enne Vulgate lit ; _Filiorum Israël Chesseut_, ce qui paraît fautif. | …enne Vulgate lit ; _Filiorum Israël Chesleut_, ce qui paraît fautif. |
| 0040 | footnotes[(b)].text | La même Version Latine ne lit pas le Perse ; mais seulement la Cilicie, et c… | La même Version Latine ne lit pas la Perse ; mais seulement la Cilicie, et c… |
| 0041 | footnotes[(c)].text | Ptolémée, livre 6 ; Strabon, livre 11. Ἐςὶ δὲ ἡ Ὑρκανία τὰ μὲν πλεῖα πεδίας ἐν παραλίᾳ τῶν κασπίων πυλῶν ἐς δεξιὰ πλέοντι. | Ptolémée, livre 6 ; Strabon, livre 11. Ἔστι δὲ καὶ ὄρος μέγα ὑπὲρ τῶν κασπίων πυλῶν ἐν ἀριστερᾷ καλούμενον ἰασόνειον. |
| 0041 | footnotes[(e)].text | Genèse 14:1-9. | Genèse 14:1, 9. |
| 0042 | footnotes[(f)].text | …vre 14, chapitre 17, livre 15, chapitre 2, livre 18, chapitre 3, et Guerre des Ju… | …vre 14, chapitre 17, livre 15, chapitre 11, livre 18, chapitre 3, et Guerre des Ju… |
| 0043 | footnotes[(b)].text | Quercum. אילון צערים | Quercum. חצר אילון |
| 0043 | footnotes[(d)].text | …3 ; et Ptolémée, livre 6, chapitre 15. Χάλκη. | …3 ; et Ptolémée, livre 6, chapitre 15. Χέλλη. |
| 0044 | footnotes[(a)].tags[3] | abbrev |  |
| 0044 | footnotes[(a)].text | Κᾶκα ἦν ἀκοῦσαι αὐτῶν ὡς ἀνὴρ ἴσος; Ali. ὡς ἀνὴρ εἷς. Ita et Syr. et Complut. \| νῦν ἰωτῶν τὸν μέγισον, ὅρκον ἐπέλασεν ὁμοῦσαι. | Ἄλλα ἦν ἐναντίον αὐτῶν ὡς ἀνὴρ ἴσος ; d’autres lisent ὡς ἀνὴρ εἷς. De même le Syriaque et l’édition de Complute. |
| 0044 | footnotes[(b)].text | Hérodote, livre 4, chapitre 68. Τὰς δὲ βασιληίδας ἱστίας νόμῳ Σκύθαι ἐπίορκον ὀμνύναι. | Hérodote, livre 4, chapitre 68. Τὰς δὲ Βασιληίας ἱστίας νόμος Σκύθῃσι ταμάλιστα ἐστὶ ὀμνύναι, τότε ἐπεὰν τὸν μέγιστον, ὅρκον ἐθέλωσι ὀμνύναι. |
| 0044 | footnotes[(e)].text | Homère, Iliade, livre A. | Homère, Iliade, chant 4. |
| 0045 | footnotes[(a)].text | …Ennius, Achille, Serva cives, deffende hôtes, cum potes deffendere. | …Ennius, Achille, Serva cives, deffende hostes, cum potes deffendere. |
| 0047 | footnotes[(a)].text | Πάντας τὰς θεράποντας αὐτοῦ, καὶ πάντας τὰς μεγιστᾶνας. | Πάντας τοὺς θεράποντας αὐτοῦ, καὶ πάντας τοὺς μεγιστάνας. |
| 0047 | footnotes[(d)].text | Sallust. Fragment. | Salluste, Fragment. |
| 0047 | footnotes[(e)].text | Καὶ συντέλειαν πάσης τῆς κακίας τῆς γῆς ἐκ τῶ σόματ αὐτοῦ ; ἡ ἀυτὴ ἐκκλησία ἐλεοφόρησε τὰ καὶ ἐποίησεν, ὃς ἦν δευτερεύων τῆ λόγῳ τῶ στόματος αὐτοῦ. | Καὶ συνετέλεσε πᾶσαν τὴν κακίαν τῆς γῆς ἐκ τοῦ στόματος αὐτοῦ ; καὶ αὐτοὶ ἔκριναν ὀλοθροῦσαι πᾶσαν σάρκα, οἱ οὐκ ἐκολούθησαν τῷ λόγῳ τοῦ στόματος αὐτοῦ. |
| 0047 | footnotes[(f)].tags[3] | uncertain |  |
| 0047 | footnotes[(f)].text | Adricgg*. ὄντα μετὰ αὐτὸν. Ita versio antiqua Latina. | Δεύτερον ὄντα μετὰ αὐτοῦ. De même l'ancienne version latine. |
| 0048 | footnotes[(a)].tags[2] | abbrev |  |
| 0048 | footnotes[(a)].text | Polyb. lib. 32. apud Athen. lib. x. c. 11. Εἰσήγαγεν τῆ λανη, et τεχνιτικὲς ἀγῶνας. | Polybe, livre 32, dans Athénée, livre 10, chapitre 11. Εἰσαγαγεῖν τὴν ἰακὴν, καὶ τεχνητικὴν ἀσωτίαν. |
| 0048 | footnotes[(d)].text | In Appendice Olim. 66. nunc. 48. | Dans l'Appendice, autrefois 66, maintenant 48. |
| 0048 | footnotes[(e)].text | ℣. 11. et 15. | Versets 13 et 15. |
| 0048 | footnotes[(f)].text | Μυριάδας δώδεκα δὶς. Édition romaine alibi Χιλιάδας δώδεκα δὶς. L'ancienne Vulgate lit de même cent vi… | Μυριάδων δέκα δύο. Édition romaine. Ailleurs, Χιλιάδας δέκα δύο. L'ancienne Vulgate lit de même cent vi… |
| 0049 | footnotes[(a)].text | Συναγαγέτωσαν αὐτοῖς ὁμαλίζων γῆν καὶ ὕδωρ. | Ἐπαγγελεῖς αὐτοῖς ἑτοιμάζειν γῆν καὶ ὕδωρ. |
| 0049 | footnotes[(c)].text | Hérodote, livre 4, chapitre 126. Διαιτῶν τῷ σῷ δεσπότῃ Περσῶν φέρων γῆν καὶ ὕδωρ. | Hérodote, livre 4, chapitre 126. Δεσπότῃ τῷ σῷ δῶρα φέρων γῆν καὶ ὕδωρ. |
| 0050 | footnotes[(b)].text | Ci-dessus, chapitre 7, verset 11. | Ci-dessus, chapitre 1, versets 7 et 11. |
| 0051 | footnotes[(a)].text | Καὶ κτῆνος, ὁ ἐσώσατο. | Καὶ πολὺς ὁ ἐπίμικτος. |
| 0051 | footnotes[(d)].tags[0] | classical | greek |
| 0051 | footnotes[(d)].tags[1] | latin | classical |
| 0051 | footnotes[(d)].tags[2] |  | latin |
| 0051 | footnotes[(d)].text | Ptolémée, livre 5. _Battaiallæ._ | Ptolémée, livre 5. Βακταϊαλλη. |
| 0051 | footnotes[(e)].text | Strabon, livre 12. Ἡ μὲν Βαγδανία, μεταξὺ τῶν δυῖν Ἀργαίων ὄρων, καὶ τῆ Τάφρου. | Strabon, livre 12. Ἡ μὲν Βαγδανία πεδιόν ἐξαίσιον μεταξὺ πίπτον τοῦτε Ἀργαίου ὄρους, καὶ τοῦ ταύρου. |
| 0051 | footnotes[(f)].text | Strabon, livre 12. Κάτω μὲν ὑπὸ τῆ μεγάλης κορυφῆς ἵδρυται, τῆ ἀναμέσον χιόνι τῆ ἀμφότερα ἔχοντι, Θ. page 170. | Strabon, livre 12. Κεῖται ὑπὸ τῷ ἀργαίῳ ὄρει παντων ὑψηλωτάτῳ, καὶ ἀνεκλείπτον χίονι τὴν ἀκρωρείαν ἔχοντι, etc. page 370. |
| 0052 | footnotes[(a)].text | Ptolémée, livre 6. Klyn κώμη. | Ptolémée, livre 6. Ἄγγη κώμη. |
| 0052 | footnotes[(c)].text | Pline, livre 6, chapitre 3. Militis, à Semiramide condita haud procul Euphr… | Pline, livre 6, chapitre 3. Milita, à Semiramide condita haud procul Euphr… |
| 0052 | footnotes[(g)].text | Anton. Libéral. apud Ortel. Vide de Phtya. | Antoninus Liberalis, dans Ortelius. Voyez aussi Polybe. |
| 0053 | footnotes[(a)].text | Ἐπὶ τοῦ χειμάρρῳ Ἀβρωνᾶ, ἕως τοῦ ἐλθεῖν ἐπὶ θάλασσαν. L'… | Ἐπὶ τοῦ χειμάῤῥου Ἀβρωνᾶ, ἕως τοῦ ἐλθεῖν ἐπὶ θάλασσαν. L'… |
| 0053 | footnotes[(b)].text | Grotius hic. | Grotius, sur ce passage. |
| 0054 | footnotes[(a)].text | Ἐκύκλωσε πάσας τὰς υἱὸς Μαδιὰμ, καὶ ἐνέπρησε τὰ σκηνώματα αὐτῶν, καὶ τὰς μάνδρας αὐτῶν. | Ἐκύκλωσε πάντας τοὺς υἱοὺς Μαδιὰν, καὶ ἐνέπρησε τὰ σκηνώματα αὐτῶν, καὶ ἐπρονόμευσε τὰς μάνδρας αὐτῶν. |
| 0055 | footnotes[(a)].tags[0] | hebrew | greek |
| 0055 | footnotes[(a)].tags[1] |  | hebrew |
| 0055 | footnotes[(a)].text | צור Tsyr. | צור Τύρος. |
| 0055 | footnotes[(b)].text | L'Hébreu עכו Juges 1:31. Acc, Pline, livre 5, chapitre 19. | L'Hébreu עכו Juges 1:31. Ace, Pline, livre 5, chapitre 19. |
| 0055 | footnotes[(c)].text | …mènes 26:6. Voyez aussi 1 Machabées 4:15. | …mènes 26:6. Voyez aussi 1 Machabées 4:15 ; 5:58 etc. Voyez aussi Ptolémée et Pline. |
| 0055 | footnotes[(e)].tags[1] | abbrev |  |
| 0055 | footnotes[(e)].text | Ptolom. lib. 5. Σαμαλις | Ptolémée, livre 5. Σαμουλίς. |
| 0056 | footnotes[(a)].text | Hérodote, livre 7, chapitre 72. Λίγυες οἱ μετὰ Μυσοὶ, etc. Voyez Sicar. et Grotius. | Hérodote, livre 7, chapitre 72. Λιγύες καὶ μαντιήνοι, etc. Voyez Serarius et Grotius. |
| 0056 | footnotes[(d)].text | Strabon, livre 15. Εἰμὶ δ᾽ ἐγὼ Κῦρος Βασιλεὺς Βασιλέων. | Strabon, livre 15. Ἐνθάδ᾽ ἐγὼ κεῖμαι Κύρος Βασιλεὺς Βασιλήων. |
| 0057 | footnotes[(a)].text | Genèse 13:9 ; 24:51 ; Proverbes 15:11. | Genèse 13:9 ; 24:51 ; Proverbes 15:11 etc. |
| 0058 | footnotes[(b)].text | Serra, πρίων, une scie, se trouve dans les Auteurs Latins, pour des défilés, ou une chaîne de montagnes. Voyez Saumaise sur Solin, et Ducange Glossar. voce, serra. | Serra, πρίον, une scie, se trouve dans les Auteurs Latins, pour des défilés, ou une chaîne de montagnes. Voyez Saumaise sur Solin, et Du Cange, Glossaire, au mot serra. |
| 0058 | footnotes[(c)].tags[5] | abbrev |  |
| 0058 | footnotes[(c)].text | Δαλαίας. Vulgata Antiq. contra Priones magni, contra Idumæos. | Ἀπενάντι τοῦ Πρίονος τοῦ μεγάλου τῆς Ἰουδαίας. Ancienne Vulgate : contra Prionos magni, contra Idumæos. |
| 0060 | footnotes[(a)].text | Κατεστρατοπέδευσαν ἀναμέσον Γαβαὶ, καὶ πόλεως Σκυθῶν. _Antiq. vers. Latina, obsedit inter Gaba et Cythiorum civitatem._ | Κατεστρατοπέδευσεν ἀναμέσον Γαβαὶ, καὶ σκυθῶν πόλεως. Ancienne version latine : _obsedit inter Gabe et Cythiorum civitatem._ |
| 0061 | footnotes[(a)].text | Ita le Grec. Οἱ τρέμοντες ἐπὶ πᾶσιν οἷς ἐποίησεν, καὶ ἔδεισαν περὶ τῆς ἱερουσαλὴμ καὶ τοῦ ναοῦ κυρίου τοῦ θεοῦ αὐτῶν. | Ainsi le Grec. Ὃν τρόπον ἐσκύλευσε πάντα τὰ ἱερὰ αὐτῶν, καὶ ἔδωκεν αὐτὰ εἰς ἀφανίσμον. |
| 0061 | footnotes[(b)].text | …αν ἀναβεβηκότες ἐκ τῆς αἰχμαλωσίας, καὶ προσφάτως πᾶς ὁ λαὸς συνεληλυθὼς τῆς Ἰουδαίας, καὶ τὰ σκεύη, καὶ τὸ θυσιαστήριον, καὶ ἡ τράπεζα ἡγιασμένα ἦν ἐκ τῆς βεβηλώσεως. | …αν ἀναβεβηκότες ἐκ τῆς αἰχμαλωσίας, καὶ νεωστὶ πᾶς ὁ λαὸς συνελέλεκτο τῆς Ἰουδαίας, καὶ τὰ σκεύη, καὶ τὸ θυσιαστήριον, καὶ ὁ οἶκος ἐκ τῆς βεβηλώσεως ἡγιασμένα ἦν. |
| 0062 | footnotes[(a)].text | …lexandre, Histoire de l'Ancien Testament, tome s. | …lexandre, Histoire de l'Ancien Testament. |
| 0062 | footnotes[(b)].text | Voyez chapitre 23. Nuper autem reversi ex dispersione qua dispersi fuerant, adunati sunt… et iterum possident Jérusalem, ubi sunt sancta eorum. | Voyez Judith 5:23. Nuper autem reversi ex dispersione qua dispersi fuerant, adunati sunt… et iterum possident Jerusalem, ubi sunt sancta eorum. |
| 0062 | footnotes[(c)].text | Voyez ce chapitre 17, verset 5. II. XV. 9. | Voyez Judith 4:5, 11 ; 15:9. |
| 0063 | footnotes[(a)].tags[3] | abbrev |  |
| 0063 | footnotes[(a)].text | _Joseph Antiq. lib._ 10. _cap._ 4. Καὶ τὸν ναὸν ἅγιον, et τὴν πόλιν ζηλῶσαι, et μηδὲ μέρη τὰ λοιπὰ τῆς γῆς, et χάριν τὶ τῆς σωτηρίας, ἑαυτῶν τῷ Θεῷ, et διατηρεῖν αὐτὸν ἐνδυμῇ πρὸς ὅλον τὸν βίον. | Josèphe, Antiquités judaïques, livre 10, chapitre 4. Καὶ τὸν ναὸν ἥγνισε, καὶ τὴν πόλιν ἐκάθηρε, καὶ πρὸς μόνῳ τὸ λοιπὸν ἦν τῷ, χάριν τὲ τῆς σωτηρίας, ἐκτίνειν τῷ Θεῷ, καὶ διατηρεῖν αὐτὸν εὐμενῆ πρὸς ὁλὸν τὸν βίον. |
| 0063 | footnotes[(e)].text | Κώμας Bible de l'édition de Complute. Kômas. | Κῶνας. Bible de Complute : Κῶμας. |
| 0063 | footnotes[(g)].text | Ortelius in Thes. | Ortelius, dans son Trésor. |
| 0064 | footnotes[(a)].text | Genèse 33:18. _Transivit in Salem ci-vitatem Sichimorum._ | Genèse 33:18. _Transivit in Salem civitatem Sichimorum._ |
| 0065 | footnotes[(a)].text | Στενῆς τῆς ἀναβάσεως οὔσης ἐπ᾽ ἄνδρας δύο μόνως διὰ. Ita et vetus Latina antiqua. | Στενῆς τῆς παραβάσεως οὔσης ἐπ᾽ ἄνδρας τοὺς πάντας δύο. De même l'ancienne version latine. |
| 0065 | footnotes[(c)].text | Καὶ ἡ γερουσία πάντος δήμου Ἰσραὴλ, διέκαθητο ἐν Ἱερουσαλήμ. | Καὶ ἡ γερουσία πάντος δήμου Ἰσραὴλ, οἳ ἐκάθηντο ἐν Ἱερουσαλήμ. |
| 0065 | footnotes[(d)].text | Αὐτοὶ καὶ αἱ γυναῖκες ἀυτῶν, καὶ τὰ νήπια αὐτῶν, καὶ τὰ κτήνη ἀυτῶν ; καὶ πᾶς πάροικος καὶ μισθωτὸς, καὶ ἀργυρώνητος αὐτῶν, ἐπέθεντο σάκκους ἐπὶ τὰς ὀσφύας ἀυτῶν. L'ancienne Vulgate ne parle ni des … | Αὐτοὶ καὶ αἱ γυναῖκες αὐτῶν, καὶ τὰ νήπια αὐτῶν, καὶ τὰ κτήνη αὐτῶν; καὶ πᾶς πάροικος ἢ μισθωτὸς, καὶ ἀργυρώνητος αὐτῶν, ἐπέθεντο σάκκους ἐπὶ τὰς ὀσφύας αὐτῶν. L'ancienne Vulgate ne parle ni des … |
| 0067 | footnotes[(b)].text | Καὶ ἦν σποδὸς ἐπὶ τὰς μίτρας αὐτῶν. | Καὶ ἦν σποδὸς ἐπὶ τὰς κιδάρεις αὐτῶν. |
| 0068 | footnotes[(a)].text | …ὰς διόδους τῆς ὀρεινῆς συνέκλεισαν, καὶ τείχη ᾠκοδόμησαν ἐπ' ἀκρῶν ὀρέων ὑψηλῶν, καὶ ἔθηκαν ἐν τοῖς πεδίοις σκάνδαλα. _Antiqua vers. Quòd posuissent in campis offendicula._ | …ὰς διόδους τῆς ὀρεινῆς συνέκλεισαν, καὶ ἐτείχισαν πᾶσαν κορυφὴν ὄρους ὑψηλοῦ, καὶ ἔθηκαν ἐν τοῖς πεδίοις σκάνδαλα. Ancienne version : Quod posuissent in campis offendicula. |
| 0069 | footnotes[(b)].text | Κατοικοῦντες ἐν δυσμαῖς. Ancienne version : Qui hab… | Κατοικοῦντας ἐν δυσμαῖς. Ancienne version : Qui hab… |
| 0071 | footnotes[(a)].text | Καὶ κατεσοφίσατο αὐτὸς ἐν πόνῳ, καὶ ἐν πλίνθῳ. | Καὶ κατεσοφίσατο αὐτοὺς ἐν πόνῳ, καὶ ἐν πλίνθῳ. |
| 0071 | footnotes[(b)].text | Exode 1:10. לכו נתחכמה לו. Δεῦτε κατασοφισώμεθα αὐτὸς. | Exode 1:10. נתחכמה לו. Les Septante : Δεῦτε οὖν κατασοφισώμεθα αὐτούς. |
| 0073 | footnotes[(b)].tags[6] | abbrev |  |
| 0073 | footnotes[(b)].text | Καὶ ὁ ναὸς τῷ Θεῷ ἀυτῶν ἐγενήθη εἰς ἔδαφος, καὶ αἱ πόλεις ἀυτῶν ὑπερήφθησαν ὑπὸ τῶν ἐχθρῶν ἀυτῶν. ἔδαφος πατέβαλεν. Æschil. scontra Ctesiphont. Hesych. Vide Thesaur. L. G. Henrici Stephani. Ioseph lib. X. Antiq. cap. 11, de Excidio Templi à Nabuchodonosor Καλαμήσεται ταῦτα καὶ ἐς Βασιλέα, πάντα πλὴν εἰς ἔδαφος καθελῶν. | Καὶ ὁ ναὸς τοῦ θεοῦ αὐτῶν ἐγενήθη εἰς ἔδαφος, καὶ αἱ πολεῖς αὐτῶν ἐκρατήθησαν ὑπὸ τῶν ὑπεναντίων. |
| 0073 | footnotes[(c)].text | Thucydide, livre 3. ὥσπερ δῑ καθελόντες ἀυτὴν εἰς ἔδαφος πᾶσαν, ca τὴν θεμελίων. Solo testatur. Plutarque Ἐξανδραποδισάμενοι τὴν πόλιν εἰς | Thucydide, livre 3. ὕστερον δὲ καθελόντες ἀυτὴν ἐς ἔδαφος πᾶσαν ἐκ τῶν θεμελίων. Solo tenùs. Plutarque. Ἐξανδραποδισάμενος τὴν πόλιν εἰς ἔδαφος κατέβαλε. Eschine, Contre Ctésiphon. Hésychius. Voyez le Trésor de la langue grecque d’Henri Estienne. Josèphe, Antiquités judaïques, livre 10, chapitre 11, sur la destruction du Temple par Nabuchodonosor : Καταπρῆσαι ναὸν καὶ τὰ Βασιλεῖα, τήντε πόλιν εἰς ἔδαφος καθελεῖν. |
| 0074 | footnotes[(a)].text | 1 Machabées 3:51. Τὰ ἅγια ὃς κατεπατήθη, καὶ βεβήλωται. | 1 Machabées 3:51. Τὰ ἅγια σου καταπεπάτηται, καὶ βεβήλωται. |
| 0074 | footnotes[(c)].text | 3 Machabées 2:14. Ἡμᾶς κατεπατήσαμεν τὸν ἅγιον οἶκον τῆς ἁγιωσύνης, ὡς καὶ καταπατῆται οἱ ἅγιοι οἶκοι τῶν ἐθνῶν. | 3 Machabées 2:14. Ἡμεῖς κατεπατήσαμεν τὸν οἶκον τοῦ ἁγιασμοῦ, ὡς καταπατοῦνται αἱ οἰκίαι τῶν προσοχθισμάτων. |
| 0076 | footnotes[(a)].text | Καταβήσομαι αὐτῷ, κ᾽ ἔσονται εἰς κατάβρωμα πάσῃ τῇ στρατιᾷ, etc. | Ἀναβησόμεθα, καὶ ἔσονται εἰς κατάβρωμα πάσης τῆς στρατίας, etc. |
| 0076 | footnotes[(b)].text | …s devorare._ Voyez aussi Nombres 22:4. Iste deIebit hic populus, quemodo solet bos herbas usque ad radices c… | …s devorare._ Voyez aussi Nombres 22:4. Ita delebit hic populus, quomodo solet bos herbas usque ad radices c… |
| 0077 | footnotes[(c)].text | Cicéron, dans Quinte-Curce, livre 8. | Cléon, dans Quinte-Curce, livre 8. |
| 0078 | footnotes[(a)].text | Σὺ Ἀχιὼρ καὶ οἱ μισθωτοὶ τῆς Ἐφραὶμ. | Σὺ Ἀχιὼρ καὶ οἱ μισθωτοὶ τοῦ Ἐφραὶμ. |
| 0079 | footnotes[(a)].text | … Syriaque : _Ils ne soutiendront pas le bennissement de nos chevaux._ | … Syriaque : _Ils ne soutiendront pas le hennissement de nos chevaux._ |
| 0080 | footnotes[(a)].text | …i sont retournés de la captivité._ Ἐν μιν τῶν πόλεων τῶν ἀναβάντων. | …i sont retournés de la captivité._ Ἐν μιᾷ τῶν πόλεων τῶν ἀναβάσεων. |
| 0080 | footnotes[(b)].text | Voyez Brocard ; Adrichomius ; et recentiores plerósque. | Voyez Brocard ; Adrichomius ; et la plupart des modernes. |
| 0081 | footnotes[(c)].text | Βαιτουλία, ἡ νῦν Ἰουδαίων πόλις. | Βαιτυλέια , ἡ τῶν Ἰουδαίων πόλις. |
| 0081 | footnotes[(f)].text | _saint Jérôme, Vie d'Hilarion, dans la nouvelle édition, tome_ 4. _partie_ 2. _page_ 84. _Cum infinito agmine profequentium n venit Bethuliam. Ita manuscrits. Sed édition Betilium._ | Saint Jérôme, Vie d'Hilarion, dans la nouvelle édition, tome 4, partie 2, page 84. _Cum infinito agmine prosequentium venit Bethuliam._ Ainsi les manuscrits. Mais l'édition porte _Betilium._ |
| 0081 | footnotes[(g)].text | …re_ 5, _chapitre_ 16. _Édition Valois. Βετυλία._ | …re_ 5, _chapitre_ 16. _Édition Valois. Βηθελία._ |
| 0083 | footnotes[(a)].text | …ha de tribu Simeon, et Carmi qui et Gotheniel, et Charn filius Mechiel. _ | …ha de tribu Simeon, et Carmi qui et Gothoniel, et Charu filius Mechiel._ |
| 0085 | footnotes[(a)].text | Εποιησε πότον τοῖς πρεσβυτέροις. L'Hébreu המעט revient à la lettre à Πότος. | Ἐποίησε πότον τοῖς πρεσβυτέροις. L'Hébreu משתה revient à la lettre à Πότος. |
| 0085 | footnotes[(b)].text | Expleto jejunio refecerunt. ℣. 20. | Expleto jejunio refecerunt. Verset 20. |
| 0085 | footnotes[(d)].text | Voyez Matthieu 4:23. | Voyez notre Commentaire sur saint Matthieu 4:23. |
| 0086 | footnotes[(a)].text | Ita et édition ancienne Latina. | De même l'ancienne édition latine. |
| 0086 | footnotes[(b)].text | Χωρὶς τῆς ἀποσκευῆς, καὶ τῶν ἀνδρῶν οἱ ἦσαν μετ' αὐτῶν, πλῆθος πολὺ σφόδρα. | Χωρὶς τῆς ἀποσκευῆς, καὶ τῶν ἀνδρῶν οἳ ἦσαν πεζοὶ ἐν αὐτοῖς, πλῆθος πολὺ σφόδρα. |
| 0087 | footnotes[(b)].tags[5] | abbrev |  |
| 0087 | footnotes[(b)].text | Νῦν ἐκλείξουσι ὑμῖν τὸ πρόσωπον τῆς γῆς. Complut. Εxxλelσoυσι Antiq. vers. Lat. Desicientem facient, etc. Legit. Εxκλείψουσι. | Νῦν ἐκλείξουσι οὗτοι τὸ πρόσωπον τῆς γῆς. Édition de Complute : Ἐκκλείσουσι. Ancienne version latine : Deficientem facient, etc. Elle a lu Ἐκλείψουσι. |
| 0089 | footnotes[(a)].text | Ita Syrus. | Ainsi le Syriaque. |
| 0089 | footnotes[(d)].text | …'ancienne Vulgate met simplement : Il envoya au midi, et au septentrion, et le r… | …'ancienne Vulgate met simplement : Il en envoya au midi, et au septentrion, et le r… |
| 0091 | footnotes[(a)].text | Antiqua versio. Diebus viginti et quatuor. | Ancienne version : Diebus viginti et quatuor. |
| 0093 | footnotes[(a)].text | Εἰς τὰς παρεμβολὰς. Le Syriaque : _In tentorium._ | Εἰς τὴν ἑαυτοῦ παρέμβολην. Le Syriaque : _In tentorium._ |
| 0094 | footnotes[(d)].text | …auteur de l'Histoire scolastique. Voyez et Denys le Chartreux ; et Estius, sur Jud… | …auteur de l'Histoire scolastique. Voyez aussi Denys le Chartreux ; et Estius, sur Jud… |
| 0095 | footnotes[(a)].text | …tre 12 ; Salian ; Ménochius ; Tirin ; Matiana. | …tre 12 ; Salian ; Ménochius ; Tirin ; Mariana. |
| 0096 | footnotes[(a)].text | Ἐποίησεν ἑαυτῇ σκηνὴν ἐπὶ δώματος. κτλ. _Vers. antiq._ Fecis sibi tabernaculum. | Ἐποίησεν ἑαυτῇ σκηνὴν ἐπὶ δώματος. τοῦ οἴκου αὐτῆς. Ancienne version : Fecit sibi tabernaculum. |
| 0096 | footnotes[(d)].text | Infra Judith 10:2. | Ci-après, Judith 10:2. |
| 0098 | footnotes[(b)].text | Ieronym. ad Salvinam. | Saint Jérôme, à Salvina. |
| 0099 | footnotes[(b)].text | Ita Syrus. | Ainsi le Syriaque. |
| 0100 | footnotes[(a)].text | Ὑμεῖς δὲ μὴ ἐνεχυράζετε τὰς βουλὰς τῶ Κυρίου τῶ Θεῶ ἡμῶν. Ὅτι ἐκ ὡς ἄνθρωπος ὁ Θεὸς ἀπειληθῆναι, οὐδὲ ὡς υἱὸς ἀνθρώπου διακρινθῆναι. _Antiqua versio. Vos autem voluntatem ignoratis Domini Dei nostri, quoniam non sicut homo Deus minatur, nec sicut filius hominis transmutatur._ | Ὑμεῖς δὲ μὴ ἐνεχυράζετε τὰς βουλὰς τοῦ Κυρίου τοῦ Θεοῦ ἡμῶν. Ὅτι οὐκ ὡς ἄνθρωπος ὁ Θεὸς ἀπειληθῆναι, οὐδὲ ὡς υἱὸς ἀνθρώπου διαιτηθῆναι. Ancienne version : Vos autem voluntatem ignorantes Domini Dei nostri, quoniam non sicut homo Deus minatur, nec sicut filius hominis transmutatur. |
| 0101 | footnotes[(b)].text | Εὐπρόσδεκτοι εἰς ἀδελφοὺς ἡμῶν, ὅτι ἐξ ἡμῶν κρέμαται ἡ ψυχὴ αὐτῶν. Le Syriaque alludit : Εὐπρόσδεκτοι : Recevons nos frères, parce que leur v… | Ἐπιδειξώμεθα τοῖς ἀδελφοῖς ἡμῶν, ὅτι ἐξ ἡμῶν κρέμαται ἡ ψυχὴ αὐτῶν. Le Syriaque a lu : Ἐπιδεχώμεθα : Recevons nos frères, parce que leur v… |
| 0103 | footnotes[(a)].text | … porte une négation qu'il faut effacer. Ori à (Essacez à) καθὼς ἐπείρασεν αὐτοὺς ἐν ἀληθείᾳ τῆς καρδίας αὐτῶν, ὀυμὰς ὡς ἐξεδίωξεν, ἀλλ' εἰς νουθεσίαν μαστιγοῖ Κυριὸς τοὺς ἐγγίζοντας αὐτῷ. Antiqua vers. _Quia sic illos combussit interrogatione cordis eorum._ | … porte une négation qu'il faut effacer. Ὅτι οὐ (Effacez οὐ) καθὼς ἐκείνους ἐπύρωσεν εἰς ἐτασμὸν τῆς καρδίας αὐτῶν, καὶ ἡμᾶς οὐκ ἐξεδίκησε, ἀλλ᾽ εἰς νουθέτεσιν μαστιγοῖ Κύριος τοὺς ἐγγίζοντας αὐτῷ. Ancienne version : Quia sic illos combussit interrogatione cordis eorum. |
| 0103 | footnotes[(b)].tags[0] | versions | greek |
| 0103 | footnotes[(b)].tags[1] | explanation | versions |
| 0103 | footnotes[(b)].tags[2] |  | explanation |
| 0103 | footnotes[(b)].text | …e : Vous l'avez dit d'un bon cœur ; Ἀγαθὴ καρδία ἐλάλησας. | …e : Vous l'avez dit d'un bon cœur ; Ἀγαθῇ καρδίᾳ ἐλάλησας. |
| 0103 | footnotes[(c)].text | … pensées de votre cœur sont bonnes._ יצר' _jetzer_, en Hébreu signifie la pensée, l'imagination, aussi bien que la formation d'une chose qui se fait en pressant, comme la cire, la terre, le limon. Voyez Genèse 6:5. et VIII. II. | … pensées de votre cœur sont bonnes._ יצר _Jezer_, en Hébreu signifie la pensée, l'imagination, aussi bien que la formation d'une chose qui se fait en pressant, comme la cire, la terre, le limon. Voyez Genèse 6:5 et 8:11. |
| 0105 | footnotes[(a)].text | הברה Socia. Græc : Μετὰ τῆς Ἅβρας μου. | חברה Socia. Le Grec : Μετὰ τῆς Ἅβρας μου. |
| 0105 | footnotes[(c)].text | Genèse 24:61. Αναβᾶσα Ρεβέκκα καὶ αἱ Ἅβραι ἀυτῆς. | Genèse 24:61. Ἀναστᾶσα Ῥεβέκκα καὶ αἱ Ἅβραι αὐτῆς. |
| 0105 | footnotes[(f)].text | …Eustathe ; et Ménandre, dans Suidas. Ἅβρᾳ, ὑπηρέτις, γυναικὸς κόρη, τὸ ἔντιμον. Voyez Soter sur Judith 10, question 1. | …Eustathe ; et Ménandre, dans Suidas. Ἅβρα, οἰκότριψ, γυναικὸς κόρη, καὶ ἔντιμος. Voyez Serarius sur Judith 10, question 1. |
| 0105 | footnotes[(g)].text | Hésychius, Ἅβρᾳ, δέλη, παιδίσκη. | Hésychius, Ἅβρα, δούλη, παλλάκη. |
| 0106 | footnotes[(a)].text | Καὶ ἐγύμνωσε τὸν ἐνδεδυμένον σάκκον. Grotius corrige ainsi : Καὶ γυμνασαμένη τὸν ἐνδεδυμένον σάκκον : Elle quitta les habits dont el… | Καὶ ἐγύμνωσε ὃν ἐνεδιδύσκετο σάκκον. Grotius corrige ainsi : Καὶ γυμνωσαμένη ἐνεδιδύσκετο σάκκον : Elle quitta les habits dont el… |
| 0107 | footnotes[(f)].text | Οἱ ἕξουσι μίτρην παρθένου εἰς μιασμόν. Grotius hic : _Scripserat_, Ἕξουσι μίτρην. Musæus de Lisandro. Ὁ δ᾽ αὐτίκα λύσατο μίτρην. Le Syriaque lit : _Ils lui avaient déliez les cheveux pour la souiller_. Ce qui prouve que sa traduction est fa… | Οἱ ἔλυσαν μήτραν παρθένου εἰς μίασμα. Grotius, sur ce passage : Scripserat, Ἔλυσαν μίτραν. Musée, sur Lisandre. Ὁ δ᾽ αὐτίκα λύσατο μίτρην. Le Syriaque lit : Ils lui avaient délié les cheveux pour la souiller. Ce qui prouve que sa traduction est fa… |
| 0108 | footnotes[(a)].tags[3] | abbrev |  |
| 0108 | footnotes[(a)].text | Καὶ τὴν κραμνὴν ἀνδῶν, ἢ ἠδίκουν τὴν αἰδῶ τῷ ἀνδῶν εἰς αἷμα. Syr. _Stratum ipsorum quod accepit sanguinem… | Καὶ τὴν στρωμνὴν αὐτῶν, ἣ ᾐδέσατο τὴν ἀπάτην αὐτῶν εἰς αἷμα. Le Syriaque : _Stratum ipsorum quod accepit sanguinem… |
| 0109 | footnotes[(b)].tags[1] | uncertain |  |
| 0111 | footnotes[(a)].tags[5] | abbrev |  |
| 0111 | footnotes[(a)].text | Homère : _Hi δόλῳ ἠὲ βίῃ, ἠὲ ἀμφαδὸν ἠὲ κρυφηδόν._ Voyez Grotius, _Du droit de la guerre et de la paix, livre 3, chapitre 1_, question 110, article 1 et 3 ; Soto, _De Justitia_, v. question 6, article 2 ; Lessius, _livre 2, De Justitia, chapitre 42_ ; Grotius, au lieu cité. | Homère : _Ἠὲ δόλῳ ἠὲ βίῃ, ἢ ἄμφαδον ἠὲ κρυφηδὸν._ Voyez Grotius, _Du droit de la guerre et de la paix_, livre 3, chapitre 1. |
| 0111 | footnotes[(b)].text | Voyez au besoin saint Augustin, _Livres Du mensonge et Contre le mensonge._ saint Thomas, _secunda Secundæ._ | Voyez au besoin saint Augustin, _Du mensonge_ et _Contre le mensonge_ ; saint Thomas, deuxième partie de la deuxième partie, question 110, articles 1 et 3 ; Soto, _De la justice_, livre 5, question 6, article 2 ; Lessius, _De la justice_, livre 2, chapitre 42 ; Grotius, au lieu cité. |
| 0111 | footnotes[(c)].text | Nombres 25. et XXXI. | Nombres 25 et 31. |
| 0113 | footnotes[(a)].text | Ἐξέλεισεν μύρῳ παχεῖ. | Ἐχρίσατο μύρῳ παχεῖ. |
| 0115 | footnotes[(a)].text | … 8. Thraso Qui minùs quàm Hercules servivit Omphalæ. Gnat. Exemplum placet ; utinam tibi comminisci geri videam sandalio caput. Voyez Lucien ;… | … 8. Thraso Qui minùs quàm Hercules serviret Omphalæ. Gnat. Exemplum placet ; utinam tibi commitigari videam sandalio caput. Voyez Lucien ;… |
| 0115 | footnotes[(b)].text | Voyez au besoin Martinium voce sandalium. | Voyez au besoin Martinius, au mot sandalium. |
| 0115 | footnotes[(c)].text | Περιέθετο τὰς χλιδῶνας, καὶ τὰ ψέλια, καὶ τοὺς δακτυ… | Περιέθετο τοὺς χλιδῶνας, καὶ τὰ ψέλια, καὶ τοὺς δακτυ… |
| 0115 | footnotes[(d)].text | Hesych. Χλιδῶνας, κόσμον ἐν μὲν γυναιξὶν κλιδῶνας φερὰν, ἢ τὰς τραχήλους. Χλιδῶσιν; χλιδώσας παρὰ τὰς ᾠδὰς ἔχον. | Hésychius. Χλιδῶνες, κόσμοι ὧν αἱ γυναῖκες εἰώθασι φορεῖν, καὶ τοὺς τραχήλους. Χλιδόσπουν; χλιδῶνας παρὰ τοὺς πόδας ἔχων. |
| 0116 | footnotes[(f)].text | Κεμος, Uter, un outre, ἄκος, un sac, une poche. | Ἄσκος, Uter, un outre, πήρα, un sac, une poche. |
| 0117 | footnotes[(a)].text | Κοκοπυτίνην ὄνε. | Ἀσκοπυτίνην ὄινου. |
| 0117 | footnotes[(b)].text | Πλήρη ἰωλήσεων ἀλφίτων. | Πήραν ἐπλήρωσεν ἀλφίτων. |
| 0118 | footnotes[(b)].text | Καὶ ἄρτων καθαρῶν. Grotius. Κρίνινος. | Καὶ ἄρτων καθαρῶν. Grotius. Ἄρτων καὶ τύρου. |
| 0118 | footnotes[(c)].text | Badvell. hic. | Baduellus, sur ce passage. |
| 0118 | footnotes[(d)].text | Saint Thomas, secunda Secundæ, question 110, article 3, ad 3 ; Tostat, sur l'Exode 1, question 6 ; N… | Saint Thomas, deuxième partie de la deuxième partie, question 110, article 3, réponse à la troisième objection ; Tostat, sur l'Exode 1, question 6 ; N… |
| 0119 | footnotes[(b)].text | Rabban ; Hugues de Saint-Cher ; Glossa. | Rabban ; Hugues de Saint-Cher ; La Glose. |
| 0119 | footnotes[(c)].text | Homer. Iliad. χ. Οὓς τέκεν ἠΰκομος Θέτις ἀργυρόπεζα θεάων, Τοὺς δ᾽ ἄμφι τρητοῖσι γυναικῶν παῖδες Ἀχαιῶν. | Homère, Iliade, chant 3. Οὐ νέμεσις τρῶας καὶ ἐϋκνήμιδας Ἀχαιοὺς, Τοιῇ δ' ἀμφὶ γυναικὶ πολὺν χρόνον ἄλγεα πάσχειν. |
| 0120 | footnotes[(a)].text | …ivre 8 ; Quinte-Curce, livre 3 ; Procope de Gaza, Guerre des Perses, livre 2 ; Ammien Ma… | …ivre 8 ; Quinte-Curce, livre 3 ; Procope, Guerre des Perses, livre 2 ; Ammien Ma… |
| 0120 | footnotes[(b)].text | Hérodien, livre 1, Ubi de Lucio Vero et Comodo, et livre 2, Ubi de Pertinace, et livre 7, Ubi de Alexandri nece ; Tiraquel, sur le livre 1, Genialium dierum. | Hérodien, livre 1, où il est question de Lucius Verus et de Commode, livre 2, où il est question de Pertinax, et livre 7, sur la mort d'Alexandre ; Tiraqueau, sur le livre 1 des Jours de loisir. |
| 0120 | footnotes[(c)].text | Le Grec ℣. 3. et 4. suppose qu'il faisait encore nuit ; Οὐκ αναγελωψιδος τῷ Κόσμῳ ην νυνὶ εωργ. | Le Grec, versets 3 et 4, suppose qu'il faisait encore nuit : Οὐκ ἀναγγελῶ ψεῦδος τῷ Κυρίῳ μου ἐν τῇ νυκτὶ ταύτῃ. |
| 0121 | footnotes[(a)].text | Horace, Épodes 2. | Horace, Épode 9. |
| 0122 | footnotes[(a)].text | Τελείωσιν πρᾶγμα ποιήσει μετὰ σὲ ὁ Θεὸς, καὶ ἐκ ἀποτεύξεται ὁ Κύριος με τῶν ἐπιτηδευμάτων αὐτῷ. Antiqua versio. _Consummatam rem faciet Dominus tecum._ | Τελείως πρᾶγμα ποιήσει μετὰ σοὺ ὁ Θεὸς, καὶ οὐκ ἀποπεσεῖται ὁ Κύριός μου τῶν ἐπιτηδευμάτων αὐτοῦ. Ancienne version : Consummatam rem faciet Dominus tecum. |
| 0122 | footnotes[(d)].tags[1] | bad-ref |  |
| 0123 | footnotes[(a)].text | Καὶ ἐπιπεσεῖται θάνατος ἐπ’ αὐτοὺς. | Καὶ ἐπιπεσεῖται θάνατος ἐπὶ πρόσωπον αὐτῶν. |
| 0124 | footnotes[(a)].text | Ita et l'ancienne version italique. | De même l'ancienne version italique. |
| 0124 | footnotes[(b)].text | Ἐβουλεύσαντο ἐπιβαλεῖν τὰς χεῖρας ἀυτῶν, καὶ πάντα ὅσα ἀπεδίλατο αὐτοῖς ὁ Θεὸς ἐν τοῖς νόμοις ἀυτῶ μὴ φαγεῖν, διέγνωσαν καταναλῶσαι. | Ἐβουλεύσαντο ἐπιβαλλεῖν τοῖς κτήνεσι αὐτῶν, καὶ πάντα ὅσα διεστείλατο αὐτοῖς ὁ Θεὸς ἐν τοῖς νομοῖς αὐτοῦ μὴ φαγεῖν, διέγνωσαν δαπανῆσαι. |
| 0124 | footnotes[(d)].text | Τὰς ἀπαρχὰς ἀυτῶν καὶ τὰς ἀποδεκατώσεις. | Τοὺς μετοικίσαντας αὐτοῖς τὴν ἄφεσιν παρὰ τῆς γερουσίας. |
| 0125 | footnotes[(a)].text | De même Auctor, sermon 49, Appendice, tome 5, nouvelle… | De même l’auteur du, sermon 49, Appendice, tome 5, nouvelle… |
| 0126 | footnotes[(a)].text | α’υτὸ ἐδὴ ἰδὼν ἐλάλησα, καὶ τὸ πεπρωμένον. | Ὅτι ταῦτα ἐλαλήθη μοι, κατὰ πρόγνωσιν μου. |
| 0127 | footnotes[(a)].text | Τὸ ἱμάτιον et ἀργυρώματα αὐτῆς, καὶ οὐκ ἔsτί ταμιεῖον αὐτῆς, ἀπὸ τῶν ὑπολειμμάτων αὐτῆς, ἀλλ' ὅτι εἶπε αὐτῇ κλίνην. Je pense qu'il faut lire : Κλινητήριον αὐτὴν, καὶ δῶμα αὐτῇ, etc. | Οὖ ἐτίθετο τὰ ἀργυρώματα ἀυτοῦ, καὶ συνέταξε καταστρῶσαι ἀυτῇ, ἀπὸ τῶν ὀψόποιημάτων ἀυτοῦ, καὶ τοῦ ὄινου ἀυτοῦ πίνειν. Je pense qu'il faut lire : Καταστρῶσαι ἀυτὴν, καὶ δοῦναι ἀυτῇ, etc. |
| 0127 | footnotes[(b)].text | ἵνα μὴ γένωμαι σκάνδαλον, Le Syriaque : Ne sit mihi in scandalum. | Ἵνα μὴ γένηται σκάνδαλον. Le Syriaque : Ne sit mihi in scandalum. |
| 0129 | footnotes[(a)].tags[4] | abbrev |  |
| 0129 | footnotes[(a)].text | Ἐβαπτίζετο ἐν τῆ παρεμβολῆ ἐν τῆ πηγῆ τῶν ὑδάτων… Sõrus rois Sec's. Diodor. lib. 1. Le Syriaque ne lit pas, dans le camp. | Ἐβαπτίζετο ἐν τῇ παρεμβολῇ ἐπὶ τῆς πηγῆς τοῦ ὕδατος. Le Syriaque ne lit pas, dans le camp. |
| 0129 | footnotes[(c)].text | Ἐώθει γὰρ ἐξ ἐγερθεὶς λαβῶν αὐτὸς τὰς ἐπιστολὰς ἀναγινώσκειν… ἵνα etc. | Ἕωθεν μὲν γὰρ ἐγερθέντα λαβεῖν αὐτὸν ἔδει τὰς πανταχόθεν ἀπεσταλμένας ἐπιστολὰς… ἔπειτα λουσάμενον… θῦσαι τοῖς θεοῖς. Diodore de Sicile, livre 1. |
| 0129 | footnotes[(d)].text | Ἐποίησεν πότον τοῖς δούλοις ἀυτῶ μόνοις, κ' ἐκ ἐκάλεσεν εἰς τὴν κλῆσιν ἐσένα τῶν πρὸς ταῖς χρείαις. Le Syriaque :… | Ἐποίησε πότον τοῖς δούλοις αὐτοῦ μόνοις, καὶ οὐκ ἐκάλεσε εἰς τὴν κλῆσιν οὐδένα τῶν πρὸς ταῖς χρείαις. Le Syriaque :… |
| 0130 | footnotes[(a)].text | Τὸ ἐλθεῖν πρὸς ἡμᾶς, καὶ φαγεῖν, καὶ πιεῖν μεθ' ἡμῶν. Mais au ℣. 11. il parle autrement. Οὐκ ὁμιλήσαντες ἀυτῇ. | Τοῦ ἐλθεῖν πρὸς ἡμᾶς, καὶ φαγεῖν, καὶ πιεῖν μεθ' ἡμῶν. Mais au verset 11 il parle autrement : Οὐκ ὁμιλήσαντες αὐτῇ. |
| 0130 | footnotes[(b)].text | … livre 13, chapitre 4. _Babilone nata una in horto Bagoæ ; ita enim vocant spadones._ | … livre 13, chapitre 4. _Babilone nata uno in horto Bagou ; ita enim vocant spadones._ |
| 0130 | footnotes[(c)].text | …0 ; Plutarque, De la fortune d'Alexandre, etc. | …0 ; Plutarque, De la fortune d'Alexandre ; Josèphe, Antiquités judaïques, livre 17, chapitre 3. |
| 0130 | footnotes[(e)].text | Εἶναι Βαγώαν τῷ Διόχῳ, ὃς ἦν ἐφεστηκὼς ἐπὶ πάντων τῶν αὐτῷ, μεῖζον τῆς γυναικὸς… ἢ ἐπὶ τῆς οἰκίας αὐτ. | Εἶπε Βαγώᾳ τῷ εὐνούχῳ, ὃς ἦν ἐφεστηκὼς ἐπὶ πάντων τῶν αὐτοῦ, πεῖσον τὴν γυναῖκα… ἣ ἔστι παρὰ σοι. |
| 0130 | footnotes[(f)].text | Esther 1:10. II, 21. VI. 2. | Esther 1:10 ; 2:21 ; 6:2. |
| 0131 | footnotes[(a)].text | Esther 12:6. _Aman Amadathi Bugæus._ Item livre 7, et Cicéron, action 5, Contre Verrès. | Esther 12:6. _Aman Amadathi Bugaus._ |
| 0131 | footnotes[(c)].text | Herodot. lib 5. cap. 18. Εἴωθε δὲ Πέρσαισι, σμὰ. Ἡμῖν νόμος Περσέων ἐστὶ, δεῖπνα κροτέειν γυναῖκας μίγα, τάς τε δὴ γαμετὰς, κ τὰς παλλακὰς παρεῖναι. Vide et Just. | Hérodote, livre 5, chapitre 18. Εἶπον οἱ Πέρσαι. Ἡμῖν νόμος Περσῇσι ἐπεὰν δεῖπνον προτιθώμεθα μέγα, τότε καὶ τὰς παλλακὰς, καὶ τὰς κουριδίας γυναῖκας ἐσάγεσθαι παρέδρους. Voyez aussi Justin, livre 7, et Cicéron, troisième action contre Verrès. |
| 0131 | footnotes[(d)].tags[2] | abbrev |  |
| 0131 | footnotes[(d)].text | Athen. Dipnosop. lib. 12. cap 2. Τῆς δὲ νυκτὸς ἀθέους, κ πάμφοροι διατελοῦσι λύ. ται καλοῦμεναι. Χρῶνται δὲ αὐταῖς, καὶ πολέμοις ὁ Βασιλεὺς, etc. | Athénée, Les Deipnosophistes, livre 12, chapitre 2. Τῆς δὲ νυκτὸς ᾄδουσαι, καὶ ψάλλουσαι διατελοῦσι λύχνων καιομένων. Χρῆται δὲ ἀυταῖς, καὶ πολλάκις ὁ Βασιλεὺς, etc. |
| 0132 | footnotes[(a)].text | Εἰρήκει αυτῃ κατέναντι Ολοφερνη χρυσοπορφυρα κώδια, ἁ ἵλαβεν παρὰ Βαγώᾳ, ὡς ἐναποκειμένην αυτην δίαιταν αὐτῆς, ὡς τὸ ἰδεῖν κατακλινομένην επ' αὐτῶν. | Ἔστρωσε ἀυτῇ κατέναντι Ὁλοφέρνου χαμαὶ τὰ κωδία, ἃ ἔλαβε παρὰ βαγώου, ἐις τὴν καθημερινὴν δίαιταν ἀυτῆς, ἐις τὸ ἐσθεῖν κατακλινομένην ἐπ᾽ ἀυτῶν. |
| 0132 | footnotes[(b)].text | Homer. Iliad. 1… Στρωσαν λιτ' επ' ἐσχάρῃ, Κώεσι τ' ἐνίδοι, λευκοισι λεόντων ιδεισι. | Homère, Iliade, chant Ι. … Στορεσὰν λέχος ὡς ἐκέλευε, Κώεά τε ῥῆγός τε, λινοῖό τε λεπτὸν ἄωτον. |
| 0133 | footnotes[(a)].tags[2] | abbrev |  |
| 0133 | footnotes[(a)].text | Heraclides Cuman. apud Athen. lib. 1. cap. 10. Καὶ οἱ μὲν χαμαὶ καθήμενοι, ὁ δὲ ἐπὶ κλίνης χρυσοποδὸς καθηγήσατο. | Héraclide de Cumes, dans Athénée, livre 5, chapitre 10. Καὶ οἱ μὲν χαμαὶ καθήμενοι, ὁ δὲ ἐπὶ κλίνης χρυσόποδος κατακείμενος. |
| 0134 | footnotes[(a)].text | Καὶ Ολοφέρνης προπεπτωκὼς ἐπὶ τὴν κλίνην αὐτοῦ, ἦν τῷ οἴνῳ περικεχυμένος. | Καὶ Ὁλοφέρνης προπεπτωκὼς ἐπὶ τὴν κλίνην ἀυτοῦ, ἦν γὰρ περικεχυμένος ἀυτῷ ὁ οἶνος. |
| 0135 | footnotes[(a)].text | Εἴπων Ἰεδὶθ τῇ δούλῃ αὐτῆς, εἴπως ἔξω τῆς αὐτῆς. | Εἶπεν Ἰουδὶθ τῇ δούλῃ αὐτῆς, στῆναι ἔξω τοῦ κοιτῶνος αὐτῆς. |
| 0135 | footnotes[(b)].text | Εἴπεν ἐν τῇ καρδίᾳ αὐτῆς. | Εἶπεν ἐν τῇ καρδίᾳ αὐτῆς. |
| 0135 | footnotes[(c)].text | …νι τῆς κλίνης. Il faut lire : τῷ κίονι. Ita le Syriaque et l'ancienne Vulgate. Ad c… | …νι τῆς κλίνης. Il faut lire : τῷ κίονι. Ainsi le Syriaque et l'ancienne Vulgate. Ad c… |
| 0136 | footnotes[(a)].text | Κάνουν. Hésychius : αἱ τῆς ἀσπίδος ἱμάντες ἀφ᾽ ὧν ὁ τελαμὼν ἐξῆπται. Voyez Henri Estienne, Thesaurus ; et Ser. sur ce passage. | Κάνων. Hésychius : αἱ τῆς ἀσπίδος ῥάβδοι ἀφ᾿ ὧν ὁ τελαμὼν ἐξῆπτο. Voyez le Trésor d’Henri Estienne et Serarius sur ce passage. |
| 0136 | footnotes[(b)].text | Καβέλας καὶ ἀκινάκην αὐτό. | Καθεῖλε τὸν ἀκινάκην αὐτοῦ. |
| 0139 | footnotes[(a)].text | …νοντες ἐπὶ τὸ πεδίον εἰς τὴν προφυλακὴν ὑμῶν Ασσουρ, καὶ ὅ καταβήσεσθε. Vous mettrez un chef à la tête de la … | …νοντες ἐπὶ τὸ πεδίον εἰς τὴν προφυλακὴν υἱῶν Ἀσσοὺρ, καὶ οὐ καταβήσετε. Vous mettrez un chef à la tête de la … |
| 0140 | footnotes[(a)].tags[0] | classical | greek |
| 0140 | footnotes[(a)].tags[1] | commentators | classical |
| 0140 | footnotes[(a)].tags[2] | latin | commentators |
| 0140 | footnotes[(a)].tags[3] | explanation | latin |
| 0140 | footnotes[(a)].tags[4] |  | explanation |
| 0140 | footnotes[(a)].text | … _Énéide_, livre 12. Et Diis communibus Grammaticus. Servius. Dii communes sunt qui à cunctis Græcis et Latinis coluntur, id est, qui cæli certas partes non habent, sed general… | … _Énéide_, livre 12. Et Diis communibus aras Gramineas. Servius. Dii communes sunt qui à Græcis Ἄζωνοι dicuntur, id est, qui cœli certas partes non habent, sed general… |
| 0141 | footnotes[(b)].text | Supra Judith 5:5. | Ci-dessus, Judith 5:5. |
| 0141 | footnotes[(d)].text | Grotius hic. Ostenditur magnus Ammonitæ fervor pro … | Grotius, sur ce passage. Ostenditur magnus Ammonitæ fervor pro … |
| 0141 | footnotes[(e)].text | …t Thomas, 1-2, question 105, article 3, ad 1. | …t Thomas, 1-2, question 105, article 3, réponse à la première objection. |
| 0142 | footnotes[(a)].text | Supra Judith 6. | Ci-dessus, Judith 6. |
| 0142 | footnotes[(b)].tags[7] | abbrev |  |
| 0142 | footnotes[(b)].text | Ἐξῆλθον κατὰ συνάγματὰ ἐπὶ τὰς ἀναβάσεις τῆς ὄρους. Versio Édit. Rom. Exierunt per spiras ad ascensionem montis. Le Syriaque l'a entendu des escadrons des ennemis. Συναγμ, Helych. Βάθρον, τάγμα, ἀγέλη. Antiq. vers. Lat. Exierunt secundum spiras ascensionis montis. | Ἐξήλθοσαν κατὰ σπείρας ἐπὶ τὰς ἀναβάσεις τοῦ ὄρους. Version de l'édition romaine : Exiverunt per spiras ad ascensionem montis. Le Syriaque l'a entendu des escadrons des ennemis. Σπείρα, Hésychius : Πλῆθος, στράτευμα, τάγματα. Ancienne version latine : Exierunt secundùm spiras ascensionis montis. |
| 0143 | footnotes[(a)].text | …hénée, livre 5, chapitre 10. Ὁ Βασιλεὺς ἐκεῖνος δι᾽ αὐτῶν ἐκ ὁρᾶτο. ὄντας ὁρᾶσθαι τῶ παρακαλύμματι τῆ. ἐπὶ τῆ θύρα. | …hénée, livre 5, chapitre 10. Ὁ Βασιλεὺς αὐτοὺς ὁρᾷ διὰ τοῦ παρακαλύμματος τοῦ ἐπὶ τῇ θύρᾳ; ἐκεῖνοι δὲ αὐτὸν οὐκ ὁρῶσι. |
| 0145 | footnotes[(a)].text | Καὶ οὐκ ἦν ἄνθρωπῳ πρὸς τὸν πλησίον αὐτοῦ μεῖναι, ἀλλὰ σπεύδοντες ὁμοθυμαδὸν ἔφυγον, etc. Grotius veut que saint Jérôme ait lu dans le Grec σπεύδοντες, au lieu de σπεύδοντες, parce qu'il traduit ; _inclinato capite_, comme s'il avait traduit sur le Grec, et non sur… | Καὶ οὐκ ἦν ἄνθρωπος μένων κατὰ πρόσωπον τοῦ πλησίον ἔτι, ἀλλα ἐκχυθέντες ὁμοθυμαδὸν ἔφευγον, etc. Grotius veut que saint Jérôme ait lu dans le Grec ἐκκλιθέντες, au lieu de ἐκχυθέντες, parce qu’il traduit ; _inclinato capite_, comme s’il avait traduit sur le Grec, et non sur… |
| 0145 | footnotes[(b)].text | Voyez Judith 7:8. | Voyez le Grec de Judith 7:8. |
| 0147 | footnotes[(a)].text | Κώμας καὶ ἐπαύλεις. Aliàs. Καὶ αἱ πόλεις. | Κῶμαι καὶ ἐπαύλεις. Ailleurs : Καὶ αἱ πόλεις. |
| 0147 | footnotes[(d)].text | Τὰ ἀγαθὰ ἃ ἐποίησε, etc. L'édition de Complute : Τὰ ἀγαθὰ ἃ ἐποίησε. | Τοῦ θεάσασθαι τὰ ἀγαθὰ, etc. Édition de Complute : Τοῦ θεμελιῶσαι τὰ ἀγάθα. |
| 0148 | footnotes[(b)].text | Ἐλαφυρόλει πᾶς ὁ λαὸς τὴν παρεμβολὴν | Ἐλαφύρευσε πᾶς ὁ λαὸς τὴν παρεμβολὴν ἐφ᾽ ἡμέρας τριακόντα. |
| 0149 | footnotes[(a)].text | …α τὰ ἀργυρώματα, καὶ τὰς κλίνας, καὶ τὰ ἐκπώματα, καὶ πάντα τὰ σκεύη αὐτῆς. | …α τὰ ἀργυρώματα, καὶ τὰς κλίνας, καὶ τὰ ὁλκία, καὶ πάντα τὰ σκευάσματα αὐτοῦ. |
| 0149 | footnotes[(c)].text | Plutar. Symposiac. Probl. 5. | Plutarque, Propos de table, question 5. |
| 0150 | footnotes[(e)].text | …livre 15, chapitre 4. Olea honorem Romanæ majestati magnum tribuit, turmas equitum idibus J… | …livre 15, chapitre 4. Olea honorem Romana majestas magnum tribuit, turmas equitum idibus J… |
| 0151 | footnotes[(a)].text | Τὴν ἐξομολόγησιν ταύτην εἰς παντὶ Ισραὴλ, καὶ ἐπεφάνη πᾶς ὁ λαὸς τὴν αἴνεσιν ταύτην. | Τὴν ἐξομολόγησιν ταύτην ἐν παντὶ Ἰσραὴλ, καὶ ὑπειφώνει πᾶς ὁ λαὸς τὴν αἴνεσιν ταύτην. |
| 0152 | footnotes[(b)].text | Osée 12:5. | Ci-dessus, Judith 9:10. |
| 0152 | footnotes[(f)].text | Εἰς παρεμβολὰς ἐν μέσῳ λαοῦ. Le Grec. | Εἰς παρεμβολὰς ἐν μέσῳ λαοῦ. Grotius. |
| 0153 | footnotes[(a)].tags[0] | latin | hebrew |
| 0153 | footnotes[(a)].tags[1] |  | latin |
| 0153 | footnotes[(a)].text | [HEBREW] Vallis, et torrents. | נחל Vallis, et torrens. |
| 0153 | footnotes[(b)].text | Τὸ πλῆθος αὐτῶν ἐνέφραξε χαράδρας. Syriaque. Multitudine ipsorum obstrux… | Τὸ πλῆθος αὐτῶν ἐνέφραξε χειμάῤῥους. Syriaque. Multitudine ipsorum obstrux… |
| 0153 | footnotes[(e)].text | Τὰς τε διώρυγας ἀναχώσας, καὶ τὰ πότιμα τῶν ὑδάτων ἐπιχέων, etc. | Τάς τε διώρυγας ἀναστομῶν, καὶ τὰ πότιμα τῶν ὑδάτων ἐμφράττειν, etc. |
| 0153 | footnotes[(f)].text | Nocco cum accusat. Plaute, Miles gloriosus, acte 9. Te non nociturum esse hominem nune de hac re neminem. | Noceo avec l’accusatif. Plaute, Le Soldat fanfaron, acte 5. Te non nociturum esse hominem nunc de hac re neminem. |
| 0153 | footnotes[(g)].text | Le Grec : ἠθέτησεν αὐτὸν. Ita et le Syriaque : Frustratus est eos. | Le Grec : ἠθέτησεν αὐτούς. De même le Syriaque : Frustratus est eos. |
| 0154 | footnotes[(b)].tags[1] | uncertain |  |
| 0154 | footnotes[(b)].text | 2 Rois 5*:18. Ἐν τῆ κοιλάδι τῶν τιτάνων. | 2 Rois 23:13. Ἐν τῇ κοιλάδι τῶν τιτάνων. |
| 0154 | footnotes[(c)].text | Εἰς ὕψος τῶν πονούντων ἐν Ισραήλ. La Vulgate lit, Exultationem ; pe… | Εἰς ὕψος τῶν ποιούντων ἐν Ἰσραήλ. La Vulgate lit, Exultationem ; pe… |
| 0155 | footnotes[(a)].tags[2] | abbrev |  |
| 0155 | footnotes[(a)].text | Herodot. lib. 2. cap. 98. Κέεται ἴδιον καὶ Βασιλέως γυναικὶ εἰς ὑποδήματα ἐξαίρετον πόλις, ἣ καλέεται Ἀίγυπτίη Ἀντυλλα. | Hérodote, livre 2, chapitre 98. Ἄντυλλα ἐοῦσα λογίμη πόλις, ἐς ὑποδήματα ἐξαίρετος δίδοται τοῦ ἀεὶ Βασιλεύοντος Αἰγύπτου τῇ γυναικὶ. |
| 0156 | footnotes[(a)].text | Ἐξέστη Πέρσης τὴν νίκην αὐτῆς, καὶ δεῖ τῇ θελήσει αὐτῆς ἐφράχθησαν. Aliàs. Ἐξέστη χθησαν. | Ἔφριξαν Πέρσαι τὴν τόλμην αὐτῆς, καὶ Μῆδοι τὸ θράσος αὐτῆς ἐῤῥάχθησαν. Ailleurs : Ἐταράχθησαν. |
| 0156 | footnotes[(b)].text | Τότε ἠλάλαξεν δῑ ζητοῦντές με, καὶ ἐβόησαν οἱ δὲ ἀσθενεῖς με, καὶ ἐταράχθησαν; ἤραν τὴν φωνὴν αὐτῶν, καὶ ἐστράφησαν. | Τότε ἠλάλαξαν οἱ ταπεινοί μου, καὶ ἐφοβήθησαν οἱ ἀσθενοῦντες μου, καὶ ἐπτοηθήσαν; ὕψωσαν τὴν φωνὴν αὐτῶν, καὶ ἀνετράπησαν. |
| 0157 | footnotes[(a)].text | Ἀπέστειλας τὸ πνεῦμα σὺ, καὶ ᾠκοδόμηται. De même Vigile de Thapse, Dispute de s… | Ἀπέστειλας τὸ πνεῦμα σου, καὶ ᾠκοδόμησε. De même Vigile de Thapse, Dispute de s… |
| 0158 | footnotes[(b)].text | …ρὸν πᾶσα θυσία εἰς ὀσμὴν εὐωδίας, καὶ ἐλαχιστον πᾶν στέαρ εἰς ὁλοκαύτωμα σοι. | …ρὸν πᾶσα θυσία εἰς ὀσμὴν εὐωδίας, καὶ ἐλάχιστον πᾶν στέαρ εἰς ὁλοκαύτωμα σοι. |
| 0158 | footnotes[(c)].text | Ainsi l'entendent les Pères, et plerique interpretes. Voyez saint Thomas, sur ce passage, question 1, 2 ; Tirin ; etc. Voyez aussi les Essais… | Ainsi l'entendent les Pères, et la plupart des interprètes. Voyez Serarius, sur ce passage, questions 1 et 2 ; Tirin ; etc. Voyez aussi les Essais… |
| 0160 | footnotes[(a)].text | …nt Athanase, Synopsis. Ὑποστρέψασα εἰς τὴν ἰδίαν ἑαυτῆς, τὴν ἀυτὴν εἶχεν ἄσκησιν. | …nt Athanase, Synopsis. Ὑποστρέψασα εἰς τὸν οἶκον ἑαυτῆς, τὴν αὐτὴν εἶχεν ἀσκήσιν. |
| 0160 | footnotes[(b)].text | Suidas, Historicus, sur Judith. Ἀρετὴν ἠ ἄσκησιν. | Suidas, sur Judith. Ἀρετὴν καὶ ἀσκήσιν. |
| 0161 | footnotes[(c)].text | Marduim, Chronologie de l'Ancien Testament. | Hardouin, Chronologie de l'Ancien Testament. |
| 0162 | footnotes[(a)].text | Ainsi l'entend Author Chronologiæ Biblicæ, dans Vitré, imprimé l'an 1662. | Ainsi l’entend l’auteur de la Chronologie biblique, dans Vitré, imprimée en 1662. |
| 0162 | footnotes[(b)].text | Voyez Serrarius, sur ce passage, question 19 ; Sel… | Voyez Serarius, sur ce passage, question 19 ; Sel… |
| 0162 | footnotes[(d)].text | Apud Selden loco citato. | Dans Selden, au lieu cité. |
| 0163 | footnotes[(a)].text | Dans Scaliger, livre 7, De emendatione temporum, pages 633 et 651. | Dans Scaliger, livre 7, De la correction du temps, pages 633 et 652. |
| 0163 | footnotes[(e)].text | Bellarmin, De Verbo Dei, livre 1, chapitre 12. | Bellarmin, Du Verbe de Dieu, livre 1, chapitre 12. |

## 59582070d judith: recover the missing paragraph on p101, lost phrases and misread words

52 fields.

| page | field | before | after |
|---|---|---|---|
| 0040 | commentary[1].french_commentary | …tres. Le Texte Grec raconte cette guerre d'une manière fort différente de la Vulgate. Il dit que Nabuchodonosor, la douzième année de son règne, fit la guerre à Arphaxad, dans le grand _champ, qui est dans les confins de Ragau_ ; que _tous ceux qui habitaient les montagnes, les peuples qui étaient sur l'Euphrate, sur le Tigre, et sur l'Hydaspe, et dans les campagnes d'Irioh, Roi des Elyméens, et divers autres pe… | …tres. Le Texte Grec raconte cette guerre-ci d'une manière fort différente de la Vulgate. Il dit que Nabuchodonosor, la douzième année de son règne, fit la guerre à Arphaxad, dans le grand _champ, qui est dans les confins de Ragau_ ; que _tous ceux qui habitaient les montagnes, les peuples qui étaient sur l'Euphrate, sur le Tigre, et sur l'Hydaspe, et dans les campagnes d'Irioch, Roi des Elyméens, et divers autres pe… |
| 0046 | verses[1].latin | …, vigesima et secunda die mensis primi, sum est verbum in domo Nabuchodonosor Reg… | …, vigesima et secunda die mensis primi, factum est verbum in domo Nabuchodonosor Reg… |
| 0047 | commentary[2].french_commentary | …oit tenir ce qui y a été résolu : _Abditas Principis sensus exquirere illicitum_,… | …oit tenir ce qui y a été résolu : _Abditos Principis sensus exquirere illicitum_,… |
| 0051 | commentary[1].french_commentary | … marque _Battaiallé_ dans la Syrie Casioride. ^{(d)} Strabon ^{(e)} place aussi d… | … marque _Battaiallé_ dans la Syrie Casiotide. ^{(d)} Strabon ^{(e)} place aussi d… |
| 0052 | commentary[1].french_commentary | … que la campagne _Bagdania_. De _Bectiles_, ou _Bactalat_, il est aisé de faire _… | … que la campagne _Bagdania_. De _Bectilet_, ou _Bactalat_, il est aisé de faire _… |
| 0053 | commentary[3].french_commentary | …^{(b)} qui croient qu'il faut lire _Jephteth_, ou _Jephléti_, au lieu de Japheth.… | …^{(b)} qui croient qu'il faut lire _Jephleth_, ou _Jephléti_, au lieu de Japheth.… |
| 0054 | commentary[3].french_commentary | …dans Tyr, dans Sidon, dans Sur, dans Ocime, et dans Jemnaa : Que ceux d'Ascalon, … | …dans Tyr, dans Sidon, dans Sur, dans Ocine, et dans Jemnaa : Que ceux d'Ascalon, … |
| 0056 | commentary[1].french_commentary | … Cilicie ; d'autres, les peuples de _Lyge_, marqués dans Hérodote,^{(a)} comme é… | … Cilicie ; d'autres, les peuples de _Lygie_, marqués dans Hérodote,^{(a)} comme é… |
| 0056 | commentary[2].french_commentary | …e titre ordinaire qu'on lui donnait : _Hac dicit Rex magnus, Rex Assyriorum_, dis… | …e titre ordinaire qu'on lui donnait : _Hæc dicit Rex magnus, Rex Assyriorum_, dis… |
| 0063 | commentary[2].french_commentary | …si célèbre, dans l'Arabie Pétrée, et du fort de Juda.^{(i)} Enfin _les campagnes … | …si célèbre, dans l'Arabie Pétrée, et du sort de Juda.^{(i)} Enfin _les campagnes … |
| 0073 | commentary[2].french_commentary | …ent exprimé au ℣. 23. _Mais depuis peu, s'étant retournés vers le Seigneur leur Di… | …ent exprimé au ℣. 23. _Mais depuis peu, étant retournés vers le Seigneur leur Di… |
| 0077 | commentary[1].french_commentary | …vectus, et Deorum à suis honoribus cultum._ Alexandre le Grand ayant conçu le des… | …vectus, et Deorum à suis honoribus cultus._ Alexandre le Grand ayant conçu le des… |
| 0080 | verses[5].latin | …inet, abscedat à te, si verba mea hæc puras impleri non posse. | …inet, abscedat à te, si verba mea hæc putas impleri non posse. |
| 0081 | commentary[1].french_commentary | …rquer la même ville, sous le nom de _Bétylie_.^{(g)} C'était, dit-il, un gros lie… | …rquer la même ville, sous le nom de _Béthélie_.^{(g)} C'était, dit-il, un gros lie… |
| 0083 | commentary[2].french_commentary | …que portent : _Ozias, fils de Micha, Abrus, fils de Gothoniel, et Charmis, fils d… | …que portent : _Ozias, fils de Micha, Abris, fils de Gothoniel, et Charmis, fils d… |
| 0090 | verses[11].annotations | An dum. 3548. | An du m. 3348. |
| 0094 | commentary[1].french_commentary | …Manassé, époux de Judith, était fils d'Ashitob, fils de Melchis, fils d'Eliab, fils de Nathaël, fils de Surisoda, fils de Siméon, fil… | …Manassé, époux de Judith, était fils d'Achitob, fils de Melchis, fils d'Eliab, fils de Nathahel, fils de Surisoda, fils de Siméon, fil… |
| 0096 | commentary[2].french_translation | Elle s'était fait au haut de la maison une chambre secrète. | Elle s'était fait au haut de sa maison une chambre secrète. |
| 0096 | verses[5].french | Elle s'était fait au haut de la maison une chambre secrète, où elle de… | Elle s'était fait au haut de sa maison une chambre secrète, où elle de… |
| 0101 | commentary[1].french_commentary | Tout le reste de ce Chapitre est si peu semblable à la Vulgate dans le Grec, et dans le Syriaque, que nous sommes obligés de le donner ici tout entier, comme il se lit dans ces versions : « C'est pourquoi attendons notre salut de sa part ; appelons-le à notre secours, et il nous écoutera, s'il le juge à propos ; parce que de notre temps, on n'a vu parmi nous ni tribu, ni famille, ni ville, ni peuple d'entre nous, qui adore les Divinités faites de la main des hommes, comme il s'est pratiqué dans les temps passés. D'où vient aussi que nos Pères ont été livrés à l'épée, et au pillage, et qu'ils ont succombé d'une manière si funeste sous la main de leurs ennemis. Mais pour nous, nous n'avons connu aucun autre Dieu que lui. Ainsi nous avons lieu d'espérer qu'il ne nous méprisera point, ni notre peuple ; car si une fois nous sommes pris nous autres, toute la Judée sera aussi livrée, et notre Temple sera pillé ; et le Seigneur vengera sur notre sang la profanation des choses saintes, et la perte de nos frères, et la captivité du peuple ; et il fera tomber sur nos têtes la désolation de ce pays, qui est notre héritage ; nous en porterons la peine au milieu des Nations auxquelles nous serons assujettis ; nous serons dans le mépris, et un sujet de scandale en présence de ceux qui seront nos maîtres, parce que notre servitude ne leur sera point agréable ; ^{(a)} et le Seigneur fera qu'elle tourne à notre ignominie. Et à présent faisons voir à nos frères ^{(b)} que leur vie dépend de nous, et que la conservation des choses saintes, du Temple, et de l'Autel, sont appuyés sur nous ; (leur conservation dépend de notre résistance.) Et après cela, rendons grâces à Dieu, ^{(c)} qui | Ces Magistrats ne paraissent pas avoir jusque-là fait le moindre effort, pour se défendre. Il n'y avait point eu de sang répandu. Il ne s'agissait que de souffrir la soif, ou d'y trouver quelque remède. On n'avait point attaqué les gardes Assyriennes, qui gardaient les fontaines. C'est donc avec grande raison que Judith les reprend de leur précipitation, et de leur peu de courage. |
| 0101 | commentary[1].french_translation | Humilions nos âmes devant lui. | None |
| 0101 | commentary[1].latin_quote | IDEO HUMILIEMUS EI ANIMAS NOSTRAS. | None |
| 0101 | commentary[1].verse_ref | 16 | 12 |
| 0101 | commentary[2].chapter |  | 8 |
| 0101 | commentary[2].commentary_id |  | 2 |
| 0101 | commentary[2].french_commentary |  | Tout le reste de ce Chapitre est si peu semblable à la Vulgate dans le Grec, et dans le Syriaque, que nous sommes obligés de le donner ici tout entier, comme il se lit dans ces versions : « C'est pourquoi attendons notre salut de sa part ; appelons-le à notre secours, et il nous écoutera, s'il le juge à propos ; parce que de notre temps, on n'a vu parmi nous ni tribu, ni famille, ni ville, ni peuple d'entre nous, qui adore les Divinités faites de la main des hommes, comme il s'est pratiqué dans les temps passés. D'où vient aussi que nos Pères ont été livrés à l'épée, et au pillage, et qu'ils ont succombé d'une manière si funeste sous la main de leurs ennemis. Mais pour nous, nous n'avons connu aucun autre Dieu que lui. Ainsi nous avons lieu d'espérer qu'il ne nous méprisera point, ni notre peuple ; car si une fois nous sommes pris nous autres, toute la Judée sera aussi livrée, et notre Temple sera pillé ; et le Seigneur vengera sur notre sang la profanation des choses saintes, et la perte de nos frères, et la captivité du peuple ; et il fera tomber sur nos têtes la désolation de ce pays, qui est notre héritage ; nous en porterons la peine au milieu des Nations auxquelles nous serons assujettis ; nous serons dans le mépris, et un sujet de scandale en présence de ceux qui seront nos maîtres, parce que notre servitude ne leur sera point agréable ; ^{(a)} et le Seigneur fera qu'elle tourne à notre ignominie. Et à présent faisons voir à nos frères ^{(b)} que leur vie dépend de nous, et que la conservation des choses saintes, du Temple, et de l'Autel, sont appuyés sur nous ; (leur conservation dépend de notre résistance.) Et après cela, rendons grâces à Dieu, ^{(c)} qui |
| 0101 | commentary[2].french_translation |  | Humilions nos âmes devant lui. |
| 0101 | commentary[2].latin_quote |  | IDEO HUMILIEMUS EI ANIMAS NOSTRAS. |
| 0101 | commentary[2].verse_ref |  | 16 |
| 0109 | commentary[2].french_commentary | …ter le dessein que j'ai conçu : Frappez le Prince, et ses serviteurs, par les pa… | …ter le dessein que j'ai conçu : Frappez et le Prince, et ses serviteurs, par les pa… |
| 0114 | commentary[3].french_commentary | …Tunc crines ancillulæ disponebant, et misellis crispantibus vertex arctabatur inn… | …Tunc crines ancillulæ disponebant, et mitellis crispantibus vertex arctabatur inn… |
| 0117 | commentary[2].french_commentary | … farine. On en prenait pour l'ordinaire la provision, quand on allait en campagne… | … farine. On en prenait pour l'ordinaire sa provision, quand on allait en campagne… |
| 0122 | verses[5].french | Vive Nabuchodonosor Roi de la terre, et la puissance qui est en vous, pour châtie… | Vive Nabuchodonosor Roi de la terre, et sa puissance qui est en vous, pour châtie… |
| 0126 | commentary[2].french_commentary | …nouveau secours,_) _et pour attirer sur eux qui ont méprisé mon Seigneur, une pe… | …nouveau secours,_) _et pour attirer sur ceux qui ont méprisé mon Seigneur, une pe… |
| 0127 | commentary[1].french_commentary | Le Grec : ^{(a)} Où étaient ses meubles d'argent. Le Syriaque ne me… | Le Grec : ^{(a)} _Où étaient ses argenteries_, ses vases, ses meubles d'argent. Le Syriaque ne me… |
| 0131 | verses[14].french | Je ferai tout ce qu'il trouvera bon, qui lui paraîtra le meilleur ; car ce qu… | Je ferai tout ce qu'il trouvera bon, et qui lui paraîtra le meilleur ; car ce qu… |
| 0132 | commentary[1].french_commentary | …ndre que dans le moins mauvais sens que les propositions renferment. On n'est pas… | …ndre que dans le moins mauvais sens que ses propositions renferment. On n'est pas… |
| 0132 | verses[16].latin | Cor autem Holofernis concupiscentia est : erat enim ardens in concupiscenti… | Cor autem Holofernis concussum est : erat enim ardens in concupiscenti… |
| 0135 | commentary[1].french_commentary | …lui avait dit de demeurer à la porte de la tente, à elle ; ^{(a)} afin que quand … | …lui avait dit de demeurer à la porte de sa tente, à elle ; ^{(a)} afin que quand … |
| 0138 | verses[22].latin | …rantes Dominum, dixerunt ad eam : Benedictus sis Dominus in virtute sua, quia per te ad … | …rantes Dominum, dixerunt ad eam : Benedixit te Dominus in virtute sua, quia per te ad … |
| 0138 | verses[25].french | …es présentée devant Dieu, pour empêcher la ruine. | …es présentée devant Dieu, pour empêcher sa ruine. |
| 0140 | verses[6].french | …corporé au peuple d'Israël, comme toute la race l'est encore aujourd'hui. | …corporé au peuple d'Israël, comme toute sa race l'est encore aujourd'hui. |
| 0142 | commentary[2].latin_quote | USQUE IN HODIENUM DIEM. | USQUE IN HODIERNUM DIEM. |
| 0143 | verses[9].latin | …ietudinem arte moliebantur, ut non ab extrinsecus citantibus, sed à sonantibus Holofernes … | …ietudinem arte moliebantur, ut non ab excitantibus, sed à sonantibus Holofernes … |
| 0146 | verses[6].french | …ce ayant choisi les plus braves d'entre les jeunes gens, leur fit prendre les arm… | …ce ayant choisi les plus braves d'entre ses jeunes gens, leur fit prendre les arm… |
| 0147 | commentary[3].french_commentary | …Édition de Complute : _Ils vinrent pour sonder les biens que le Seigneur avait fa… | …Édition de Complute : _Ils vinrent pour fonder les biens que le Seigneur avait fa… |
| 0152 | commentary[1].french_commentary | …n Dieu guerrier : ^{(d)} _Dominus sicut sortis egredietur, sicut vir præliator su… | …n Dieu guerrier : ^{(d)} _Dominus sicut fortis egredietur, sicut vir præliator su… |
| 0153 | verses[6].latin | …cisurum gladio, infantes meos dare in pradam, et virgines in captivitatem. | …cisurum gladio, infantes meos dare in prædam, et virgines in captivitatem. |
| 0155 | commentary[1].french_commentary | …tait une coiffure superbe, dont elle se relève que la beauté du bandeau, qui liait, et qui l'un n'est point contraire à l'autre. Le … | …tait une coiffure superbe, dont elle se couvrit la tête. Ici elle ne relève que la beauté du bandeau, qui liait, et qui arrêtait cette coiffure. L'un n'est point contraire à l'autre. Le … |
| 0156 | commentary[3].french_commentary | …laves fugitifs._ Le Grec, et la Vulgate le peuvent très naturellement prendre en … | …laves fugitifs._ Le Grec, et la Vulgate se peuvent très naturellement prendre en … |
| 0160 | verses[25].latin | … in Bethulia, et præclarior erat universa terra Israël. | … in Bethulia, et præclarior erat universæ terræ Israël. |
| 0165 | commentary[1].french_commentary | …ne sont point capables d'ébranler sa confiance. Elle s'arme de courage ; elle se r… | …ne sont point capables d'ébranler sa constance. Elle s'arme de courage ; elle se r… |

## a5a56a770 judith: correct 187 spans of italics checked against the print

120 fields.

| page | field | before | after |
|---|---|---|---|
| 0036 | commentary[2].french_commentary | …ésolurent enfin de déférer la Royauté à Déjocès, ^{(c)} qui jusqu'alors les avait jugés avec la réputation de Juge intègre, et équitable. Il gouverna cinquante-trois ans, selon Hérodote. ^{(d)} Ce fut lui qui commença la ville d'Ecbatanes. Phraortes son fils, et son successeur, l'augmenta, et l'embellit. C'est ce dernier que l'Écriture nomme ici Arphaxad. _Il avait assujetti à son Empire un grand nombre de Nations_, dit l'Écriture. Hérodote ^{(e)} nous apprend qu'il assujettit premièrement les Perses à son Empire, et qu'avec les Mèdes, et les Perses, il vainquit le reste des peuples d'Asie, passant successivement d'une Nation à une autre, toujours suivi de la victoire, jusqu'à ce qu'enfin étant venu attaquer Ninive, et l'Empire des Assyriens, il fut vaincu, et mis à mort la vingt-deuxième année de son règne. Le Grec, le Syriaque, et l'ancienne ve… | …ésolurent enfin de déférer la Royauté à _Déjocès_, ^{(c)} qui jusqu'alors les avait jugés avec la réputation de Juge intègre, et équitable. Il gouverna cinquante-trois ans, selon Hérodote. ^{(d)} Ce fut lui qui commença la ville d'Ecbatanes. Phraortes son fils, et son successeur, l'augmenta, et l'embellit. C'est ce dernier que l'Écriture nomme ici Arphaxad. _Il avait assujetti à son Empire un grand nombre de Nations_, dit l'Écriture. Hérodote ^{(e)} nous apprend qu'_il assujettit premièrement les Perses à son Empire, et qu'avec les Mèdes, et les Perses, il vainquit le reste des peuples d'Asie, passant successivement d'une Nation à une autre, toujours suivi de la victoire, jusqu'à ce qu'enfin étant venu attaquer Ninive, et l'Empire des Assyriens, il fut vaincu, et mis à mort la vingt-deuxième année de son règne_. Le Grec, le Syriaque, et l'ancienne ve… |
| 0037 | commentary[1].french_commentary | …agau, comme on le verra ci-après.^{(a)} Nabuchodonosor est le même que Ptolémée appelle _Saosd… | …agau, comme on le verra ci-après.^{(a)} _Nabuchodonosor_ est le même que Ptolémée appelle _Saosd… |
| 0039 | commentary[2].french_commentary | …)} et le Syriaque portent que ces tours étaient sur les murs, et avaient cent coudées de haut ; que le fondement des murs était de soixante coudées, et ses portes de soixante-dix coudées de haut, et de quarante coudées de large. Cette situation des tours sur les murs… | …)} et le Syriaque portent que ces tours _étaient sur les murs, et avaient cent coudées de haut ; que le fondement des murs était de soixante coudées, et ses portes de soixante-dix coudées de haut, et de quarante coudées de large_. Cette situation des tours sur les murs… |
| 0039 | verses[3].french | …de largeur ; et il fit faire les portes de la ville de même hauteur que les tours. | …de largeur ; et il fit faire les portes _de la ville_ de même hauteur que les tours. |
| 0039 | verses[4].french | Après cela il se glorifiait de sa puissance, comme étant invincible par la force de… | Après cela il se glorifiait _de sa puissance_, comme étant invincible par la force de… |
| 0040 | commentary[1].french_commentary | …rt différente de la Vulgate. Il dit que Nabuchodonosor, la douzième année de son règne, fit la guerre à Arphaxad, dans le grand _champ, qui est dans les confins de Ragau_ ; que _tous ceux qui habitaient les montagnes, les peuples qui étaient sur l'Euphrate, sur le Tigre, et sur l'Hydaspe, et dans les campagnes d'Irioch, Roi des Elyméens, et divers autres peuples_, se trouvèrent à cette guerre, dans l'armée des _enfants de Chélèul_. Il ne dit point distinctement de quel côté ces divers peuples se rangèrent ; et on ignore qui étaient ces _enfants de Chélèul_ ; ^{(a)} si c'était l'armée des Assyriens, ou celle des Mèdes. Il ajoute que Nabuchodonosor envoya à tous les habitants de la Perse, ^{(b)} et à tous les peuples d'Occident ; à ceux qui demeuraient à _Damas, et dans la Cilicie, dans les monts Liban, et Antiliban_ ; à _ceux qui habitent les côtes de la mer, et autres_, que nous verrons ci-après aux versets 8. et 9. mais que _tous ces peuples négligèrent d'obéir à ce Prince, et ne voulurent point aller à la guerre avec lui_. Cela n'empêcha pas qu'il ne livrât le combat à Arphaxad, la dix-septième année de son règne. Il gagna la _victoire, et battit l'armée d'Arphaxad_. Il renversa sa cavalerie, et se rendit maître de ses chariots, et se saisit de ses places. Il arriva jusqu'à Ecbatane, la prit, la pilla ; et tous les ornements de cette ville ne servirent alors qu'à sa plus grande confusion. _Arphaxad lui-même tomba entre les mains de Nabuchodonosor dans les montagnes de Ragau. Il le perça de flèches, et le fit mourir_. Il revint ensuite victorieux avec toute son armée, et s'abandonna à la fainéantise, et à la débauche. Ils se mirent à faire bonne chère lui, et son armée, pendant cent et vingt jours. Cela n'est point dans la Vulgate. Si l… | …rt différente de la Vulgate. Il dit que _Nabuchodonosor, la douzième année de son règne, fit la guerre à Arphaxad, dans le grand champ, qui est dans les confins de Ragau_ ; que _tous ceux qui habitaient les montagnes, les peuples qui étaient sur l'Euphrate, sur le Tigre, et sur l'Hydaspe, et dans les campagnes d'Irioch, Roi des Elyméens, et divers autres peuples, se trouvèrent à cette guerre, dans l'armée des enfants de Chélèul_. Il ne dit point distinctement de quel côté ces divers peuples se rangèrent ; et on ignore qui étaient ces _enfants de Chélèul_ ; ^{(a)} si c'était l'armée des Assyriens, ou celle des Mèdes. Il ajoute que _Nabuchodonosor envoya à tous les habitants de la Perse,_ ^{(b)} _et à tous les peuples d'Occident ; à ceux qui demeuraient à Damas, et dans la Cilicie, dans les monts Liban, et Antiliban_ ; à _ceux qui habitent les côtes de la mer, et autres_, que nous verrons ci-après aux versets 8. et 9. mais que _tous ces peuples négligèrent d'obéir à ce Prince, et ne voulurent point aller à la guerre avec lui_. Cela n'empêcha pas qu'_il ne livrât le combat à Arphaxad, la dix-septième année de son règne. Il gagna la victoire, et battit l'armée d'Arphaxad_. _Il renversa sa cavalerie, et se rendit maître de ses chariots, et se saisit de ses places. Il arriva jusqu'à Ecbatane, la prit, la pilla ; et tous les ornements de cette ville ne servirent alors qu'à sa plus grande confusion_. _Arphaxad lui-même tomba entre les mains de Nabuchodonosor dans les montagnes de Ragau. Il le perça de flèches, et le fit mourir_. _Il revint ensuite victorieux avec toute son armée, et s'abandonna à la fainéantise, et à la débauche. Ils se mirent à faire bonne chère lui, et son armée, pendant cent et vingt jours_. Cela n'est point dans la Vulgate. Si l… |
| 0041 | commentary[1].french_commentary | …uchodonosor. _La campagne de Ragau_, ou _Ragay_, est apparemment celle qui est aux environs de la ville de _Raga_, ou _Rages_, dont on a parlé dans le Commentaire sur Tobie. ^{(a)} Ce fut dans ces plaines, au pays de Médie, qu'Arphaxad fut entièrement défait. Il avait déjà souffert divers échecs sur le Tigre, sur l'Euphrate, et à _Jadason_. Peut-être que ce dernier terme est mis pour le fleuve d'_Hydaspe_, marqué dans le Grec. Ce fleuve est mis près de Suses par Quinte-Curce : ^{(b)} mais il y a apparence qu'il l'a confondu avec le _Choaspe_ ; car, du consentement de tous les Anciens, l'_Hydaspe_ est un fleuve des Indes. On pourrait di… | …uchodonosor. _La campagne de Ragau_, ou Ragay, est apparemment celle qui est aux environs de la ville de _Raga_, ou _Rages_, dont on a parlé dans le Commentaire sur Tobie. ^{(a)} Ce fut dans ces plaines, au pays de Médie, qu'Arphaxad fut entièrement défait. Il avait déjà souffert divers échecs sur le Tigre, sur l'Euphrate, et à _Jadason_. Peut-être que ce dernier terme est mis pour le fleuve d'_Hydaspe_, marqué dans le Grec. Ce fleuve est mis près de Suses par Quinte-Curce : ^{(b)} mais il y a apparence qu'il l'a confondu avec le Choaspe ; car, du consentement de tous les Anciens, l'Hydaspe est un fleuve des Indes. On pourrait di… |
| 0041 | commentary[2].french_commentary | …s tâché de faire voir sur la Genèse, qu'_Ellasar_ devait être, ou dans, ou près l'Assyrie. Le Grec, et le Syriaque lisent : _Arioch_, (ou _Irioch_,) _Roi des Elyméens_. On sait que les Elyméens, ou le pays d'Elam, étaient tout voisins de la Médie, s'ils n'étaient pas enfermés dans ses limites. Grotius veut qu'Erioch soit la ville d'_Orocane_, dans la Médie. ^{(f)} Ptolémée parle aussi d'_Aracca_, dans la Susiane. ^{(g)} Les fils de Chéléul, dont nous parle le Grec, nous sont ent… | …s tâché de faire voir sur la Genèse, qu'Ellasar devait être, ou dans, ou près l'Assyrie. Le Grec, et le Syriaque lisent : _Arioch_, (ou _Irioch_,) _Roi des Elyméens_. On sait que les Elyméens, ou le pays d'Elam, étaient tout voisins de la Médie, s'ils n'étaient pas enfermés dans ses limites. Grotius veut qu'Erioch soit la ville d'_Orocane_, dans la Médie. ^{(f)} Ptolémée parle aussi d'_Aracca_, dans la Susiane. ^{(g)} _Les fils de Chéléul_, dont nous parle le Grec, nous sont ent… |
| 0042 | commentary[4].french_commentary | Le Grec : _Dans la haute Galilée, etc_. Le grand champ d'Esdrélon ne se … | Le Grec : Dans la haute Galilée_, etc_. Le grand champ d'Esdrélon ne se … |
| 0043 | commentary[1].french_commentary | …lon Brocard. Sérarius veut que le nom d'Esdrélon, soit venu par corruption de celui de Jezraël. En effet dans l'Hébreu, il est ordinai… | …lon Brocard. Sérarius veut que le nom d'_Esdrélon_, soit venu par corruption de celui de _Jezraël_. En effet dans l'Hébreu, il est ordinai… |
| 0043 | commentary[2].french_commentary | La terre de Jessé, est le pays de Gessen, dans la basse Égypte, où Joseph plaça son père, et ses frères, lorsqu'ils vinrent demeurer dans ce pays. ^{(c)} Voici ce que porte le Grec, qui est bien plus étendu que la Vulgate : _Il envoya à Béthané, à Chellus, à Cadés, et sur le fleuve d'Égypte, à Taphné, à Ramessé, au pays de Gessen, jusqu'au-dessus de Tanis, et de Memphis, et à tous ceux qui habitent l'Égypte, jusqu'aux confins de l'Éthiopie._ Béthané, peut marquer la Batanée, ou le pays de Basan, au-delà du Jourdain. Chellus, est un canton de la Palmyrène, nommé Chellon au Chapitre suivant. ^{(d)} Cadés, est apparemment la célèbre ville de ce… | La terre de _Jessé_, est le pays de Gessen, dans la basse Égypte, où Joseph plaça son père, et ses frères, lorsqu'ils vinrent demeurer dans ce pays. ^{(c)} Voici ce que porte le Grec, qui est bien plus étendu que la Vulgate : Il envoya _à Béthané, à Chellus, à Cadés, et sur le fleuve d'Égypte, à Taphné, à Ramessé, au pays de Gessen, jusqu'au-dessus de Tanis, et de Memphis, et à tous ceux qui habitent l'Égypte, jusqu'aux confins de l'Éthiopie. Béthané_, peut marquer la Batanée, ou le pays de Basan, au-delà du Jourdain. _Chellus_, est un canton de la Palmyrène, nommé Chellon au Chapitre suivant. ^{(d)} _Cadés_, est apparemment la célèbre ville de ce… |
| 0044 | commentary[1].french_commentary | …e regardèrent comme leur égal_, ^{(a)} (_comme un homme qui n'avait rien à leur commander_, ou, suivant d'autres Exemplaires, _ils… | …e regardèrent comme leur égal_, ^{(a)} (comme un homme qui n'avait rien à leur commander, ou, suivant d'autres Exemplaires, _ils… |
| 0044 | commentary[2].french_commentary | …donna contre Holofernes. Nabuchodonosor jure par _son Trône, et par son Royaume_ ; serment… | …donna contre Holofernes. Nabuchodonosor _jure par son Trône, et par son Royaume_ ; serment… |
| 0045 | commentary[1].french_commentary | defendere, se prend en ce sens, même dans les meilleurs Auteurs Latins ; An du m. 3347. ^{(a)} et dans l'Écriture, on l'emploie souvent de la même sorte. Par exemple : ^{(b)} Moïse défendit les filles de Jétro : ^{(c)} Samgar défendit Israël ; et ci-après, dans Judith : ^{(d)} Le Seigneur les défend ; et dans Isaïe : ^{(e)} jugez les pauvres, défendez la veuve. Tertullien lisait autrefois dans le De… | _defendere_, se prend en ce sens, même dans les meilleurs Auteurs Latins ; An du m. 3347. ^{(a)} et dans l'Écriture, on l'emploie souvent de la même sorte. Par exemple : ^{(b)} _Moïse défendit les filles de Jétro :_ ^{(c)} Samgar défendit Israël ; et ci-après, dans Judith : ^{(d)} _Le Seigneur les défend ;_ et dans Isaïe : ^{(e)} _jugez les pauvres, défendez la veuve_. Tertullien lisait autrefois dans le De… |
| 0046 | commentary[1].french_commentary | … commençaient l'année sainte au mois de Nisan, qui est le premier du printemps. C'est… | … commençaient l'année sainte au mois de _Nisan_, qui est le premier du printemps. C'est… |
| 0047 | commentary[1].french_commentary | …e Grec dit que le Prince assembla^{(a)} tous ses serviteurs, et tous ses Grands. | …e Grec dit que le Prince assembla^{(a)} _tous ses serviteurs, et tous ses Grands_. |
| 0047 | commentary[3].french_commentary | …rec de ce verset : Nabuchodonosor^{(e)} représenta lui-même la malice de toute la terre ; c'est-à-dire, il exagéra l'insulte que tous les peuples avaient faite à ses Envoyés, et à lui-même, en refusant de se ranger sous ses étendards ; ou plutôt, il déclara que son intention était de punir sévèrement tous les peuples, qui avaient refusé de lui obéir ; et les Conseillers conclurent à exterminer toute chair, qui n'avait pas obéi aux ordres de ce Prince. | …rec de ce verset : Nabuchodonosor^{(e)} _représenta lui-même la malice de toute la terre ;_ c'est-à-dire, il exagéra l'insulte que tous les peuples avaient faite à ses Envoyés, et à lui-même, en refusant de se ranger sous ses étendards ; ou plutôt, il déclara que son intention était de punir sévèrement tous les peuples, qui avaient refusé de lui obéir ; _et les Conseillers conclurent à exterminer toute chair, qui n'avait pas obéi aux ordres de ce Prince_. |
| 0047 | commentary[4].french_commentary | …était le second après le Roi_. Le nom d'Holofernes est Persan, selon les uns,^{(g)} de même que ceux de Tisaphernes, Intaphernes, etc. D'autres^{(h)} veulent qu'il soit… | …était le second après le Roi_. Le nom d'_Holofernes_ est Persan, selon les uns,^{(g)} de même que ceux de _Tisaphernes, Intaphernes_, etc. D'autres^{(h)} veulent qu'il soit… |
| 0048 | commentary[2].french_commentary | …e cavaliers ; c'est-à-dire, douze mille, ou, suivant d'autres Exemplaires, ^{(f)} cent vingt mille._ Mais le prem… | …e cavaliers ; c'est-à-dire, douze mille,_ ou, suivant d'autres Exemplaires_, ^{(f)} cent vingt mille._ Mais le prem… |
| 0049 | commentary[1].french_commentary | …les tributs, les personnes, les places. L'eau désignait la chose la plus nécessaire à… | …les tributs, les personnes, les places. _L'eau_ désignait la chose la plus nécessaire à… |
| 0050 | commentary[2].french_commentary | …raux, et les subalternes. L'armée était de cent vingt mille hommes de pied, et de douze mille archers à cheval. Les principales forces des armées des … | …raux, et les subalternes. L'armée était _de cent vingt mille hommes de pied, et de douze mille archers à cheval_. Les principales forces des armées des … |
| 0051 | commentary[1].french_commentary | …nd nombre, qu'on ne les pouvait compter._ Ils partirent de Ninive ; et après trois jours de marche, ils arrivèrent à Bectilet ; ^{(b)} et de Bectilet, ils campèrent près de la montagne, qui est à la gauche de la haute Cilicie. Ce que l'Écriture appelle troupe ramassée, sont les valets, les vivandiers, les manœuvres, les femmes, les esclaves ; en un mot, tout ce qui ne portait point les armes. Moïse ^{(c)} se sert de la même expression, en parlant de la sortie des Israélites de l'Égypte. Il dit qu'une troupe ramassée d'Égyptiens sortit avec eux. On ne connaît point exactement l'endroit, nommé Bectilet, où ils arrivèrent après trois jours de marche. Ptolémée marque _Battaiallé_ dans la Syrie Casiotide. ^{(d)} Strabon ^{(e)} place aussi dans la Cappadoce la grande campagne de _Bagdania_, entre les monts Argée, et Taurus. Tout cela est à la gauche, c'est-à-dire, au septentrion de la haute Cilicie, et revient fort bien à la Vulgate, qui ne parle point de _Bectilet_, mais qui met le mont _Angé_, qui est à la gauche de la haute Cilicie. On sait que chez les Hébreux, la gauch… | …nd nombre, qu'on ne les pouvait compter. Ils partirent de Ninive ; et après trois jours de marche, ils arrivèrent à Bectilet ;_ ^{(b)} _et de Bectilet, ils campèrent près de la montagne, qui est à la gauche de la haute Cilicie_. Ce que l'Écriture appelle _troupe ramassée_, sont les valets, les vivandiers, les manœuvres, les femmes, les esclaves ; en un mot, tout ce qui ne portait point les armes. Moïse ^{(c)} se sert de la même expression, en parlant de la sortie des Israélites de l'Égypte. Il dit qu'une troupe ramassée d'Égyptiens sortit avec eux. On ne connaît point exactement l'endroit, nommé _Bectilet_, où ils arrivèrent après trois jours de marche. Ptolémée marque _Battaiallé_ dans la Syrie Casiotide. ^{(d)} Strabon ^{(e)} place aussi dans la Cappadoce la grande campagne de _Bagdania_, entre les monts Argée, et Taurus. Tout cela est à la gauche, c'est-à-dire, au septentrion de la haute Cilicie, et revient fort bien à la Vulgate, qui ne parle point de _Bectilet_, mais qui met le mont _Angé, qui est à la gauche de la haute Cilicie_. On sait que chez les Hébreux, la gauch… |
| 0051 | verses[11].french | …nt toute la face de la terre, comme des nuées de sauterelles. | …nt toute la face de la terre, comme des _nuées de_ sauterelles. |
| 0052 | commentary[2].french_commentary | …e : mais il est plus croyable que c'est _Mélite_, ville de Cappadoce, bâtie par Sémirami… | …e : mais il est plus croyable que c'est Mélite, ville de Cappadoce, bâtie par Sémirami… |
| 0053 | commentary[2].french_commentary | …niatur ad mare._ Le Grec porte : ^{(a)} _Depuis le torrent d'Abrona_, jusqu'à la mer. D'_Abrona_, o… | …niatur ad mare._ Le Grec porte : ^{(a)} Depuis le torrent _d'Abrona_, jusqu'à la mer. D'_Abrona_, o… |
| 0054 | commentary[1].french_commentary | …entrion de ces Provinces. Si au lieu de Japheth, on lisait Saphar, ou Sapha, ou Saphta, il serait aisé d'expliquer ce passage,… | …entrion de ces Provinces. Si au lieu de _Japheth_, on lisait _Saphar_, ou _Sapha_, ou _Saphta_, il serait aisé d'expliquer ce passage,… |
| 0054 | commentary[2].french_commentary | Le Grec dit ^{(a)} qu'il enveloppa tous les enfants de Madian, qu'il brûla toutes leurs tentes, et pilla tous les parcs, où ils avaient leur bétail. Le pays de Madian est à l'orient de la… | Le Grec dit ^{(a)} _qu'il enveloppa tous les enfants de Madian, qu'il brûla toutes leurs tentes, et pilla tous les parcs, où ils avaient leur bétail_. Le pays de Madian est à l'orient de la… |
| 0054 | commentary[3].french_commentary | …s. Le Grec est plus étendu. Il porte qu'Holofernes brûla les moissons de froment de ceux de Damas, enleva tous leurs troupeaux, dépouilla leurs villes, ravagea tout ce qui était dans leurs champs, et passa au fil de l'épée tous leurs jeunes hommes : Que la frayeur se répandit dans tout le pays maritime, dans Tyr, dans Sidon, dans Sur, dans Ocine, et dans Jemnaa : Que ceux d'Ascalon, et d'Azot, furent frappés d'une très grande crainte. Tout le monde connaît Tyr, et Sidon. S… | …s. Le Grec est plus étendu. Il porte qu'_Holofernes brûla les moissons de froment de ceux de Damas, enleva tous leurs troupeaux, dépouilla leurs villes, ravagea tout ce qui était dans leurs champs, et passa au fil de l'épée tous leurs jeunes hommes : Que la frayeur se répandit dans tout le pays maritime, dans Tyr, dans Sidon, dans Sur, dans Ocine, et dans Jemnaa : Que ceux d'Ascalon, et d'Azot, furent frappés d'une très grande crainte_. Tout le monde connaît Tyr, et Sidon. S… |
| 0055 | commentary[1].french_commentary | … ou _Acco_, ou Ptolémaïs. _Jemnaa_, est _Jamnia_,^{(c)} ou _Jabnia_, ou _Jamnés_, ville maritime de la Palestine. Le Syriaque entend _Lebna_, au midi du partage de Juda. _Ascalon_, et _Azot_ sont dans le pays des Philis… | … ou _Acco_, ou Ptolémaïs. _Jemnaa_, est Jamnia,^{(c)} ou Jabnia, ou _Jamnés_, ville maritime de la Palestine. Le Syriaque entend _Lebna_, au midi du partage de Juda. Ascalon, et _Azot_ sont dans le pays des Philis… |
| 0055 | commentary[2].french_commentary | …plée pour la plupart, des descendants d'Aram, père des Syriens. C'est ce qui lui fai… | …plée pour la plupart, des descendants d'_Aram_, père des Syriens. C'est ce qui lui fai… |
| 0055 | commentary[3].french_commentary | …cette partie de la Syrie, où est située Samul de Ptolémée,^{(e)} assez près de Damas,… | …cette partie de la Syrie, où est située _Samul_ de Ptolémée,^{(e)} assez près de Damas,… |
| 0058 | commentary[2].french_commentary | …ui rendît à lui seul le culte suprême ; que toutes les Nations, les langues, et les tribus l'invoquassent comme seul Dieu, selon le Grec. Voilà de quoi est capable le cœur humain, lorsque l'orgueil, et l'ambition s'en sont emparés, et que la prospérité l'a aveuglé au point de s'oublier soi-même. Le Grec ajoute ici qu'Holofernes vint devant Esdrélon, près Dothaïa, qui est vis-à-vis de la grande Scie de la Judée. ^{(b)} Esdrélon est, comme on l'a déjà dit, la vallée de Jezraël. _Dotaïa_, est Dothaïm, au septentrion de Samarie, et au midi de la vallée de Jezraël. ^{(c)} La grande Scie de la Judée est la chaîne de montagnes, qui sépare … | …ui rendît à lui seul le culte suprême ; _que toutes les Nations, les langues, et les tribus l'invoquassent comme seul Dieu_, selon le Grec. Voilà de quoi est capable le cœur humain, lorsque l'orgueil, et l'ambition s'en sont emparés, et que la prospérité l'a aveuglé au point de s'oublier soi-même. Le Grec ajoute ici qu'Holofernes _vint devant Esdrélon, près Dothaïa, qui est vis-à-vis de la grande Scie de la Judée_. ^{(b)} Esdrélon est, comme on l'a déjà dit, la vallée de Jezraël. _Dotaïa_, est _Dothaïm_, au septentrion de Samarie, et au midi de la vallée de Jezraël. ^{(c)} _La grande Scie de la Judée_ est la chaîne de montagnes, qui sépare … |
| 0059 | commentary[1].french_commentary | …s, dira-t-on, comment faire _Rama_ de l'Idumée ? Ces deux mots, et ces deux choses sont … | …s, dira-t-on, comment faire _Rama_ de l'_Idumée ?_ Ces deux mots, et ces deux choses sont … |
| 0060 | commentary[1].french_commentary | …s_, ^{(a)} ou _Scythopolis_, autrement, _Bethsan_, près du Jourdain, à quelque distance d… | …s_, ^{(a)} ou _Scythopolis_, autrement, Bethsan, près du Jourdain, à quelque distance d… |
| 0061 | commentary[2].french_commentary | …nologie que nous suivons. Il dit ^{(b)} que tout récemment les Israélites étaient de retour de la Captivité, et que depuis peu, le peuple de Judée s'était rassemblé : Que les vases sacrés, l'Autel, et le Temple, avaient été | …nologie que nous suivons. Il dit ^{(b)} _que tout récemment les Israélites étaient de retour de la Captivité, et que depuis peu, le peuple de Judée s'était rassemblé : Que les vases sacrés, l'Autel, et le Temple, avaient été_ |
| 0062 | commentary[1].french_commentary | sanctifiés de la souillure qu'ils avaient soufferte. Tout cela marque, ce semble, assez clairement le retour de la Captivité de Babylone ; et en effet plusieurs Interprètes^{(a)} placent cette Histoire après ce temps. Achior parle ci-après, dans le même sens.^{(b)} Le grand-Prêtre Éliacim paraît seul à la tête des affaires, agit, donne ses ordres, envoie par tout le pays, ou y va lui-même, pourvoit à tout, comme Chef de la République, sans qu'il soit fait aucune mention du Roi Manassé, que nous supposons avoir alors été dans le Royaume de Juda.^{(c)} Enfin tout le pays paraît peuplé de Juifs, et d'Israélites, vivants en paix, et unis d'intérêts entre eux, obéissants au grand-Prêtre, reconnaissants, et adorant le Dieu de leurs Pères. Ces circonstances conviennent-elles au temps du règne de Manassé, où le reste des dix tribus avait été emmené depuis un assez grand nombre d'années, à Babylone, et où leur pays devait être peuplé de Cuthéens, et d'Étrangers, envoyés par Salmanasar, et par Assaradon ? Mais on peut répondre à cela, que cette captivité, cette dispersion, cette profanation, et ce rétablissement du Temple, doivent s'entendre, non pas de la grande captivité de Babylone, et de ce qui la suivit ; mais d'une dispersion passagère, qui arriva dans le pays, lorsque Manassé fut pris par les Chaldéens.^{(d)} L'Écriture nous apprend que ce Prince s'étant abandonné aux dernières abominations, jusqu'à ériger des Autels aux Idoles dans le Temple du Seigneur, Dieu le livra aux Généraux des Assyriens, qui le prirent, l'enchaînèrent, et le menèrent à Babylone. Ce fut dans cette occasion que le pays fut désolé, le peuple dispersé, et le Temple profané : mais cette disgrâce ne fut pas longue ; Manassé rentra dans lui-même, reconnut sa faute, et en fit pénitence ; Dieu le fit revenir dans ses États ; il y répara, autant qu'il put, le scandale qu'il y avait causé ; il abattit les Autels qu'il avait fait bâtir dans le Temple de Jérusalem,^{(e)} rétablit l'Autel du Seigneur, et y fit immoler des victimes, comme auparavant. Voilà ce que le Grec… | _sanctifiés de la souillure qu'ils avaient soufferte_. Tout cela marque, ce semble, assez clairement le retour de la Captivité de Babylone ; et en effet plusieurs Interprètes^{(a)} placent cette Histoire après ce temps. Achior parle ci-après, dans le même sens.^{(b)} Le grand-Prêtre Éliacim paraît seul à la tête des affaires, agit, donne ses ordres, envoie par tout le pays, ou y va lui-même, pourvoit à tout, comme Chef de la République, sans qu'il soit fait aucune mention du Roi Manassé, que nous supposons avoir alors été dans le Royaume de Juda.^{(c)} Enfin tout le pays paraît peuplé de Juifs, et d'Israélites, vivants en paix, et unis d'intérêts entre eux, obéissants au grand-Prêtre, reconnaissants, et adorant le Dieu de leurs Pères. Ces circonstances conviennent-elles au temps du règne de Manassé, où le reste des dix tribus avait été emmené depuis un assez grand nombre d'années, à Babylone, et où leur pays devait être peuplé de Cuthéens, et d'Étrangers, envoyés par Salmanasar, et par Assaradon ? Mais on peut répondre à cela, que cette captivité, cette dispersion, cette profanation, et ce rétablissement du Temple, doivent s'entendre, non pas de la grande captivité de Babylone, et de ce qui la suivit ; mais d'une dispersion passagère, qui arriva dans le pays, lorsque Manassé fut pris par les Chaldéens.^{(d)} L'Écriture nous apprend que ce Prince s'étant abandonné aux dernières abominations, jusqu'à ériger des Autels aux Idoles dans le Temple du Seigneur, Dieu le livra aux Généraux des Assyriens, qui le prirent, l'enchaînèrent, et le menèrent à Babylone. Ce fut dans cette occasion que le pays fut désolé, le peuple dispersé, et le Temple profané : mais cette disgrâce ne fut pas longue ; Manassé rentra dans lui-même, reconnut sa faute, et en fit pénitence ; Dieu le fit revenir dans ses États ; il y répara, autant qu'il put, le scandale qu'il y avait causé ; il abattit les Autels qu'il avait fait bâtir dans le Temple de Jérusalem,^{(e)} _rétablit l'Autel du Seigneur, et y fit immoler des victimes_, comme auparavant. Voilà ce que le Grec… |
| 0063 | commentary[1].french_commentary | …nt dans l'humiliation, et la pénitence, sans penser à autre chose, qu'à rendre grâces à Dieu de sa délivrance, et à ne s'attirer point de nouveaux châtiments pour le reste de sa vie. C'est ainsi qu'en parle Josèphe.^{(a)}… | …nt dans l'humiliation, et la pénitence, _sans penser à autre chose, qu'à rendre grâces à Dieu de sa délivrance, et à ne s'attirer point de nouveaux châtiments pour le reste de sa vie_. C'est ainsi qu'en parle Josèphe.^{(a)}… |
| 0063 | commentary[2].french_commentary | …'armée des Assyriens. Le Grec dit qu'on envoya dans toute la frontière de Samarie, à Konas, à Béthoron, à Bel-men, à Jéricho, à Choba, à Aisora, aux campagnes de Salem. Cette ville de Konas,^{(e)} pourrait être Kana de Galilée : … | …'armée des Assyriens. Le Grec dit qu'on _envoya dans toute la frontière de Samarie, à Konas, à Béthoron, à Bel-men, à Jéricho, à Choba, à Aisora, aux campagnes de Salem_. Cette ville de _Konas_,^{(e)} pourrait être Kana de Galilée : … |
| 0064 | commentary[2].french_commentary | Le Grec dit qu'il écrivit à Béthulua, et à Béthomesthaïm. La première, est Béthulie, dans la tribu de Siméon, dont on parlera ci-après. Béthomesthaïm, est Besamés, ou, selon la prononciation Syriaque, _… | Le Grec dit qu'il écrivit à _Béthulua, et à Béthomesthaïm_. La première, est Béthulie, dans la tribu de Siméon, dont on parlera ci-après. _Béthomesthaïm_, est _Besamés_, ou, selon la prononciation Syriaque, _… |
| 0065 | commentary[1].french_commentary | …ommes de front._ C'est ce qu'il a nommé la Scie de la Judée, au Chapitre précédent.^{(b)} Cette exp… | …ommes de front._ C'est ce qu'il a nommé _la Scie de la Judée_, au Chapitre précédent.^{(b)} Cette exp… |
| 0065 | commentary[2].french_commentary | et par le Sénat de tout le peuple d'Israël, qui avait sa séance à Jérusalem, ajoute le Grec.^{(c)} | et par _le Sénat de tout le peuple d'Israël, qui avait sa séance à Jérusalem_, ajoute le Grec.^{(c)} |
| 0065 | verses[9].french | …, et ils couvrirent d'un cilice l'Autel même du Seigneur. | …, et ils couvrirent d'un cilice l'Autel _même_ du Seigneur. |
| 0067 | commentary[1].french_commentary | … Seigneur étaient ceints avec des sacs, et offraient les holocaustes du sacrifice perpétuel, les hosties pacifiques, et les offrandes du peuple, ayant leurs bonnets chargés de cendre.^{(b)} Sur les bonnets des Prêtres, on peut voir le Commentaire, _Exode 28:4. pag. 387._ L'ancienne Vulgate lit ; _Præcincti cil… | … Seigneur étaient ceints avec des sacs, _et offraient les holocaustes du sacrifice perpétuel, les hosties pacifiques, et les offrandes du peuple, ayant leurs bonnets chargés de cendre_.^{(b)} Sur les bonnets des Prêtres, on peut voir le Commentaire, _Exode 28:4._ pag. 387. L'ancienne Vulgate lit ; _Præcincti cil… |
| 0070 | commentary[3].french_commentary | … court dans la Vulgate : _On les chassa, c'est-à-dire, les Chaldéens chassèrent Abraham, et les siens de devant leurs Dieux, de devant les Dieux de Chaldée._ ^{(b)} _ils vinrent à Charan, et y deme… | … court dans la Vulgate : _On les chassa,_ c'est-à-dire, les Chaldéens chassèrent Abraham, et les siens _de devant leurs Dieux,_ de devant les Dieux de Chaldée. ^{(b)} _ils vinrent à Charan, et y deme… |
| 0071 | commentary[2].french_commentary | Le Grec : ^{(a)} _il les surprit ; il les trompa ; il les engagea adroitement dans l'esclavage, etc._ Le Texte de Moïse dans l'Exode, … | Le Grec : ^{(a)} _il les surprit ;_ il les trompa ; il les engagea adroitement dans l'esclavage_, etc._ Le Texte de Moïse dans l'Exode, … |
| 0071 | verses[12].french | …ôté et d'autre, et ayant fait comme une double muraille, ils passèrent à pied sec au t… | …ôté et d'autre, et ayant fait comme une _double_ muraille, ils passèrent à pied sec au t… |
| 0071 | verses[13].french | …l, de qui la postérité pût apprendre un si grand événement. | …l, de qui la postérité pût apprendre un _si grand_ événement. |
| 0072 | verses[16].french | …eu combattait pour eux, et il demeurait toujours vainqueur. | …eu combattait pour eux, et il demeurait _toujours_ vainqueur. |
| 0073 | commentary[2].french_commentary | …eu a été mis par terre ;_ (à la lettre, _réduit au pavé_ ;) _et leurs villes ont été prises par les ennemis._ Cet endroit est un de ceux que l'on oppose avec plus de confiance contre la vérité de cette Histoire. On prétend que ceci marque démonstrativement la captivité de Babylone, et la destruction du Temple. Le retour de la captivité n'est pas moins clairement exprimé au ℣. 23. _Mais depuis peu, étant retournés vers le Seigneur leur Dieu, ils se sont réunis après cette dispersion, ils ont repeuplé ces montagnes ; et ils possèdent de nouveau Jérusalem, où est leur Temple._ Le Grec ajoute que ce pays était désert avant leur retour. Cette expression du … | …eu a été mis par terre ;_ (à la lettre, réduit au pavé ;) _et leurs villes ont été prises par les ennemis._ Cet endroit est un de ceux que l'on oppose avec plus de confiance contre la vérité de cette Histoire. On prétend que ceci marque démonstrativement la captivité de Babylone, et la destruction du Temple. Le retour de la captivité n'est pas moins clairement exprimé au ℣. 23. _Mais depuis peu, étant retournés vers le Seigneur leur Dieu, ils se sont réunis après cette dispersion, ils ont repeuplé ces montagnes ; et ils possèdent de nouveau Jérusalem, où est leur Temple._ Le Grec ajoute que ce pays _était désert_ avant leur retour. Cette expression du … |
| 0074 | commentary[1].french_commentary | …ortent expressément renverser, détruire jusqu'à terre, jusqu'aux fondements : mais l'Écriture dit ici simplement que le Temple a été réduit au pavé, c'est-à-dire, _foulé aux pieds_, comme… | …ortent expressément renverser, détruire _jusqu'à terre, jusqu'aux fondements :_ mais l'Écriture dit ici simplement que le Temple _a été réduit au pavé_, c'est-à-dire, _foulé aux pieds_, comme… |
| 0074 | verses[24].french | …mmis quelque faute contre son Dieu ; et si cela est, allons les attaquer, parce que leur Di… | …mmis quelque faute contre son Dieu ; et _si cela est_, allons les attaquer, parce que leur Di… |
| 0075 | commentary[1].french_commentary | il pas, pour dire que le Temple a été réduit au pavé, profané, désolé ? Lorsque Josias monta… | il pas, pour dire que le Temple a été _réduit au pavé_, profané, désolé ? Lorsque Josias monta… |
| 0076 | commentary[3].french_commentary | … Holofernes._ Cette manière de parler : _Ils seront la nourriture, le pain de l'armée, etc._ Nous les dévorerons comme du pai… | … Holofernes._ Cette manière de parler : Ils seront la nourriture, le pain de l'armée_, etc._ Nous les dévorerons comme du pai… |
| 0078 | commentary[1].french_commentary | … les mercenaires d'Éphraïm ? ^{(a)} _ { _toi, et ceux d'Éphraïm, qui n'êtes tous que des serviteurs à gages ; ou bien, toi, et tous ceux qui sont aux gages d'Éphraïm, ou plutôt des Juifs : qui sont payés, pour les vanter._} Le Syriaque : _Toi, Achior, et tous le… | … les mercenaires d'Éphraïm ? ^{(a)} _ { toi, et ceux d'Éphraïm, qui n'êtes tous que des serviteurs à gages ; ou bien, toi, et tous ceux qui sont aux gages d'Éphraïm, ou plutôt des Juifs : qui sont payés, pour les vanter.} Le Syriaque : _Toi, Achior, et tous le… |
| 0079 | commentary[2].french_commentary | …e s'arrêteront pas en notre présence ; (ils prendront la fuite ;) et ils périront certainement._ Ainsi l'a dit le Roi Nabuchodonosor, Seigneur de toute la terre ; _car il a dit, et la parole de sa bouche ne sera point sans effet. Pour toi, Achior, mercenaire d'Ammon, qui as proféré ces paroles au jour de ton iniquité,^{(b)} tu ne paraîtras point devant moi depuis ce jour, jusqu'à celui que je punirai cette race sortie d'Égypte ; (il désigne les Juifs d'une manière insultante.) Alors le fer de mes armes te pénétrer… | …e s'arrêteront pas en notre présence ; (_ils prendront la fuite ;_) et ils périront certainement. Ainsi l'a dit le Roi Nabuchodonosor, Seigneur de toute la terre ; car il a dit, et la parole de sa bouche ne sera point sans effet. Pour toi, Achior, mercenaire d'Ammon, qui as proféré ces paroles au jour de ton iniquité,^{(b)} tu ne paraîtras point devant moi depuis ce jour, jusqu'à celui que je punirai cette race sortie d'Égypte ; (_il désigne les Juifs d'une manière insultante_.) Alors le fer de mes armes te pénétrer… |
| 0080 | commentary[2].french_commentary | …ayant décampé, pour marcher à Béthulie, s'avança jusqu'à la hauteur qui est au-dessus de Dothaïm, depuis Belma, jusqu'à Chelmon, vis-à-vis d'Esdrélon. Tous ces lieux sont assez voisins de la tribu de Zabulon. On a déjà parlé de Dothaïm, et d'Esdrélon. ^{(d)} Chelmon, ou plutôt Selmon, ^{(e)} est une montagne près de Sichem ; ou bien, c'est Cedmon, ville de ce pays-là, qui a donné son nom au torrent de Cadumim. ^{(f)} Belma ; apparemment la même que Beelmaïm, | …ayant décampé, pour marcher à Béthulie, _s'avança jusqu'à la hauteur qui est au-dessus de Dothaïm, depuis Belma, jusqu'à Chelmon, vis-à-vis d'Esdrélon_. Tous ces lieux sont assez voisins de la tribu de Zabulon. On a déjà parlé de Dothaïm, et d'Esdrélon. ^{(d)} _Chelmon_, ou plutôt _Selmon_, ^{(e)} est une montagne près de Sichem ; ou bien, c'est _Cedmon_, ville de ce pays-là, qui a donné son nom au torrent de _Cadumim._ ^{(f)} _Belma ;_ apparemment la même que _Beelmaïm_, |
| 0081 | commentary[1].french_commentary | … Grec dit qu'étant sortis de leur camp, ils allèrent dans le vallon près de _Béthulie_, et que leur armée s'étendait en largeur _au-dessus de Dothaïm, jusqu'à Betléem_, (ou Beltem) et en longueur _depuis Béthulie, jusqu'à Cyamon, qui est… | … Grec dit qu'étant sortis de leur camp, _ils allèrent dans le vallon près de Béthulie, et que leur armée s'étendait en largeur au-dessus de Dothaïm, jusqu'à Betléem_, (ou Beltem) _et en longueur depuis Béthulie, jusqu'à Cyamon, qui est… |
| 0083 | commentary[2].french_commentary | …s de Melchiel._ ^{(a)} On voit en effet Chabri au nombre des Chefs du pays, ci-après, … | …s de Melchiel._ ^{(a)} On voit en effet _Chabri_ au nombre des Chefs du pays, ci-après, … |
| 0084 | verses[17].french | …âce, de voir vous-même la perte de ceux qui ont voulu vous faire périr. | …âce, de voir vous-même la perte de ceux _qui ont voulu vous faire périr_. |
| 0085 | commentary[1].french_commentary | …ël à leur secours pendant toute la nuit. La Vulgate remarque qu'ils ne mangèrent qu'après avoir fini leur jeûne,^{(b)} c'est-à-dire, à la nuit_. Les Hébreux ne mangent point pendant t… | …ël à leur secours pendant toute la nuit._ La Vulgate remarque qu'ils ne mangèrent _qu'après avoir fini leur jeûne,^{(b)}_ c'est-à-dire, à la nuit. Les Hébreux ne mangent point pendant t… |
| 0087 | commentary[2].french_commentary | …dirent l'un à l'autre : Ils rongeront, (ou, selon l'Édition de Complute, ils enfermeront, ou ils couvriront) to… | …dirent l'un à l'autre : Ils rongeront, (_ou, selon l'Édition de Complute_, ils enfermeront, ou ils couvriront) to… |
| 0088 | verses[6].french | …que la fontaine dont les eaux coulaient dans la ville, avait du côté du midi un aqueduc, qui … | …que la fontaine dont les eaux coulaient _dans la ville_, avait du côté du midi un aqueduc, qui … |
| 0089 | commentary[1].french_commentary | …fants d'Ammon ; ^{(b)} (_ le Syriaque : _les Moabites,) et avec eux, cinq mille hommes d'infanterie Assyrienne. Ils allèrent camper dans le vallon, et se saisirent des eaux, et des fontaines des enfants d'Israël. Les Iduméens, et les Ammonites, ^{(c)} (et douze mille Assyriens) ^{(d)} se campèrent sur les hauteurs, vis-à-vis Dothaïm. Ils envoyèrent aussi de leurs troupes au midi, et à l'orient, vers Ecrébel ; (_ le Syriaque : _Ekarbat,) qui est à l'opposite de Cusch, sur le torrent de Mochmur. (_ … | …fants d'Ammon ; ^{(b)} (_ le Syriaque : les Moabites_,) et avec eux, cinq mille hommes d'infanterie Assyrienne. Ils allèrent camper dans le vallon, et se saisirent des eaux, et des fontaines des enfants d'Israël. Les Iduméens, et les Ammonites, ^{(c)} (et douze mille Assyriens) ^{(d)} se campèrent sur les hauteurs, vis-à-vis Dothaïm. Ils envoyèrent aussi de leurs troupes au midi, et à l'orient, vers Ecrébel ; (_ le Syriaque : _Ekarbat,)_ qui est à l'opposite _de Cusch, sur le torrent de Mochmur. (_ … |
| 0091 | commentary[1].french_commentary | …igueur._ Le Syriaque porte que le siège dura deux mois, et quatre jours. Le récit de la Vulgate ne marque pas u… | …igueur._ Le Syriaque porte que le siège _dura deux mois, et quatre jours_. Le récit de la Vulgate ne marque pas u… |
| 0091 | commentary[2].french_commentary | à la lettre, _qu'il nous a vendus entre leurs mains. Ainsi nous demeurons … | à la lettre, qu'il nous a vendus _entre leurs mains. Ainsi nous demeurons … |
| 0092 | commentary[1].french_commentary | … ce malheur n'arrive point aujourd'hui ; c'est-à-dire, que nous ne périssions pas, et que nous ne voyions pas périr devant nos yeux nos femmes, et nos enfants._ | … ce malheur n'arrive point aujourd'hui ;_ c'est-à-dire, que nous ne périssions pas, et que nous ne voyions pas périr devant nos yeux nos femmes, et nos enfants. |
| 0092 | commentary[2].french_commentary | …ienne version Latine, mais seulement qu'ils crièrent à haute voix. Ces versions ne lisent point du tout l… | …ienne version Latine, mais seulement qu'_ils crièrent à haute voix_. Ces versions ne lisent point du tout l… |
| 0093 | commentary[1].french_commentary | …demeurèrent dans une grande humiliation, ou affliction._ | …demeurèrent dans une grande humiliation,_ ou affliction. |
| 0093 | commentary[2].french_commentary | Dans l'ancienne Vulgate, au lieu d'Elaï, _fils de Jamnor_, on lit _Helchias_, fils d'_Hanno_ ; et entre Achitob, et Melchias, … | Dans l'ancienne Vulgate, au lieu d'_Elaï, fils de Jamnor_, on lit _Helchias, fils d'Hanno_ ; et entre Achitob, et Melchias, … |
| 0094 | commentary[1].french_commentary | …l est malaisé de sauver ce qu'il dit de Sarasaddaï, fils d'Israël. Nous ne connaissons auc… | …l est malaisé de sauver ce qu'il dit de _Sarasaddaï_, fils d'Israël. Nous ne connaissons auc… |
| 0095 | verses[3].french | …ent les gerbes dans son champ, l'ardeur du soleil lui donna sur la tête, et il mourut dan… | …ent les gerbes dans son champ, l'ardeur _du soleil_ lui donna sur la tête, et il mourut dan… |
| 0096 | commentary[2].french_commentary | …Elle s'était fait une tente sur le toit, ou sur la plate-forme de sa maison._ Les Juifs éloignés de Jér… | …Elle s'était fait une tente sur le toit,_ ou sur la plate-forme _de sa maison._ Les Juifs éloignés de Jér… |
| 0096 | commentary[3].french_commentary | … dit ci-après, ^{(d)} que Judith quitta les habits de son veuvage, lorsqu'elle voulut sortir de la ville. | … dit ci-après, ^{(d)} que Judith quitta _les habits de son veuvage_, lorsqu'elle voulut sortir de la ville. |
| 0097 | commentary[1].french_commentary | …urs de fêtes, _pour servir comme de haie à la Loi_, qui ne veut pas qu'on jeûne les jours … | …urs de fêtes, _pour servir comme de haie_ à la Loi, qui ne veut pas qu'on jeûne les jours … |
| 0098 | commentary[1].french_commentary | …t qu'il ait cru devoir ajouter au Texte les veilles de Sabbat, et de néoménies, parce que de son temps elles étaient en usage parmi les Juifs, quoiqu'elles ne fussent pas dans l'Original dont il se servait, non plus que dans celui de saint Jérôme, et du Syriaque. Enfin on peut encore donner cette autre raison de la dispense du jeûne aux veilles des fêtes ; c'est que dans Israël, les jours de solennités commençaient entre les deux vêpres ; ^{(a)} c'est-à-dire, depuis la neuvième… | …t qu'il ait cru devoir ajouter au Texte _les veilles de Sabbat, et de néoménies_, parce que de son temps elles étaient en usage parmi les Juifs, quoiqu'elles ne fussent pas dans l'Original dont il se servait, non plus que dans celui de saint Jérôme, et du Syriaque. Enfin on peut encore donner cette autre raison de la dispense du jeûne aux veilles des fêtes ; c'est que dans Israël, les jours de solennités commençaient _entre les deux vêpres ;_ ^{(a)} c'est-à-dire, depuis la neuvième… |
| 0102 | verses[20].french | … contre nous, et les couvrira de honte, en se déclarant notre Seigneur et notre Dieu. | … contre nous, et les couvrira de honte, _en se déclarant notre_ Seigneur et notre Dieu. |
| 0106 | commentary[2].french_commentary | …rme _defensio_ en cet endroit, signifie la vengeance ; de même que _defendere_, se venger, ci-… | …rme _defensio_ en cet endroit, signifie _la vengeance ;_ de même que _defendere_, se venger, ci-… |
| 0107 | verses[3].french | …us prie, Seigneur mon Dieu, cette veuve désolée. | …us prie, Seigneur mon Dieu, cette veuve _désolée_. |
| 0109 | commentary[1].french_commentary | …e jugement est établi sur la prévoyance. Tout plaît, et vos résolutions sont toujours certaines, que vous en avez prévu les moyens sûrs, et infaillibles._ Le Syriaque : _Vos voies sont préparées… | …e jugement est établi sur la prévoyance._ Tout plaît, et vos résolutions sont toujours certaines, que vous en avez prévu les moyens sûrs, et infaillibles. Le Syriaque : _Vos voies sont préparées… |
| 0110 | verses[12].french | Faites, Seigneur, que la tête de ce superbe soit coupée de sa propre … | Faites, Seigneur, que _la tête_ de ce superbe soit coupée de sa propre … |
| 0112 | verses[16].french | …ce des chevaux ; et dès le commencement du monde, les superbes ne vous ont point plu ; m… | …ce des chevaux ; et dès le commencement _du monde_, les superbes ne vous ont point plu ; m… |
| 0113 | commentary[2].french_commentary | …e porter. Le Grec dit qu'elle descendit dans sa maison, où elle avait accoutumé de passer les jours de Sabbat, et les jours de fête ; et qu'elle enveloppa son cilice. Elle le roula, pour le serrer. Elle ne… | …e porter. Le Grec dit qu'elle descendit _dans sa maison, où elle avait accoutumé de passer les jours de Sabbat, et les jours de fête ; et qu'elle enveloppa son cilice_. Elle le roula, pour le serrer. Elle ne… |
| 0114 | commentary[1].french_commentary | …d'un gland, d'où lui est venu le nom de myrobalanum ; car myron signifie _un parfum_, et balanon, _un gland_. Ce gland était vert, et mince, et d'un… | …d'un gland, d'où lui est venu le nom de _myrobalanum ;_ car _myron_ signifie _un parfum_, et _balanon_, un gland. Ce gland était vert, et mince, et d'un… |
| 0115 | commentary[1].french_commentary | Le Grec, et le Latin portent : Elle prit des sandales. Mais les sandales étaient autrefois un… | Le Grec, et le Latin portent : _Elle prit des sandales_. Mais les sandales étaient autrefois un… |
| 0115 | verses[4].french | Dieu même lui ajouta encore un nouvel éclat, parce que tout cet ajustement n'… | Dieu même lui ajouta encore un _nouvel_ éclat, parce que tout cet ajustement n'… |
| 0117 | verses[7].french | …, et ils ne pouvaient assez admirer son extraordinaire beauté. | …, et ils ne pouvaient assez admirer son _extraordinaire_ beauté. |
| 0118 | commentary[1].french_commentary | …rmée de Saül.^{(a)} Le Grec lit :^{(b)} _Elle lui donna à porter des pains purs_ ; peut-être des pains sans levain ;^{(c)} ou des pains à son usage, appelés _purs_, par opposition au pain des Gentils, qui était souillé, par rapport à Judith ; ou enfin des pains blancs. Le Syriaque lit comme la Vulgate : _Du pain, et du fromage_ ; ce qui fait un meilleur sens. Le Grec… | …rmée de Saül.^{(a)} Le Grec lit :^{(b)} Elle lui donna à porter _des pains purs_ ; peut-être des pains sans levain ;^{(c)} ou des pains à son usage, appelés _purs_, par opposition au pain des Gentils, qui était souillé, par rapport à Judith ; ou enfin des pains blancs. Le Syriaque lit comme la Vulgate : Du pain, et du fromage ; ce qui fait un meilleur sens. Le Grec… |
| 0119 | commentary[2].french_commentary | … annoncer, et il vous comblera de biens._ Et ils détachèrent cent hommes de leurs troupes, dont ils la firent accompagner, et mener avec sa servante à la tente d'Holofernes. Alors on s'assembla de tout le camp, aussitôt qu'on eut appris sa venue ; et elle se vit environnée de toutes parts, jusqu'à ce qu'on l'eût annoncée à Holofernes. Ils admiraient tous sa beauté, et ils regardaient avec étonnement les enfants d'Israël, à cause d'elle, se disant les uns aux autres : _Qui méprisera un peuple, chez qui il y a de pareilles femmes ? Il ne faut pas en laisser un seul en vie._ L'ancienne Vulgate lit tout autrement : _Il est bon de laisser en vie de la race de ces femmes, afin que ceux qui naîtront d'elles, puissent posséder toute la terre ; car avec leurs femmes, ils pourraient surprendre toute la terre._ ^{(c)} Et ceux qui dormaient auprès d'Holofernes, et tous ses | … annoncer, et il vous comblera de biens. Et ils détachèrent cent hommes de leurs troupes, dont ils la firent accompagner, et mener avec sa servante à la tente d'Holofernes. Alors on s'assembla de tout le camp, aussitôt qu'on eut appris sa venue ; et elle se vit environnée de toutes parts, jusqu'à ce qu'on l'eût annoncée à Holofernes. Ils admiraient tous sa beauté, et ils regardaient avec étonnement les enfants d'Israël, à cause d'elle, se disant les uns aux autres : Qui méprisera un peuple, chez qui il y a de pareilles femmes ? Il ne faut pas en laisser un seul en vie._ L'ancienne Vulgate lit tout autrement : _Il est bon de laisser en vie de la race de ces femmes, afin que ceux qui naîtront d'elles, puissent posséder toute la terre ; car avec leurs femmes, ils pourraient surprendre toute la terre._ ^{(c)} _Et ceux qui dormaient auprès d'Holofernes, et tous ses_ |
| 0120 | commentary[1].french_commentary | serviteurs sortirent de sa tente, et introduisirent Judith. Or Holofernes reposait sur son lit, sous un pavillon de pourpre en broderie d'or, orné d'émeraudes, et de pierres précieuses. On lui annonça Judith ; et il sortit devant sa tente, précédé de serviteurs, qui portaient devant lui des lampes, ou des flambeaux d'argent ; et on amena Judith devant lui. Il semble par la Vulgate, que Judith e… | _serviteurs sortirent de sa tente, et introduisirent Judith. Or Holofernes reposait sur son lit, sous un pavillon de pourpre en broderie d'or, orné d'émeraudes, et de pierres précieuses. On lui annonça Judith ; et il sortit devant sa tente, précédé de serviteurs, qui portaient devant lui des lampes, ou des flambeaux d'argent ; et on amena Judith devant lui_. Il semble par la Vulgate, que Judith e… |
| 0122 | commentary[2].french_commentary | …_Dieu fera parfaitement votre affaire, (il l'achèvera, il l'accomplira,) et mon Seigneur ne verra point ses de… | …_Dieu fera parfaitement votre affaire, (_il l'achèvera, il l'accomplira_,) et mon Seigneur ne verra point ses de… |
| 0123 | commentary[1].french_commentary | … différent dans les versets 7. 8. et 9. Nous avons appris ce qu'Achior vous a dit ; car nos citoyens l'ont reçu, et il leur a raconté ce qu'il a exposé devant vous. C'est pourquoi, mon Seigneur, ne méprisez point ses avis ; mais conservez-les dans votre cœur, parce qu'ils sont vrais ; car notre Nation n'est jamais exposée aux châtiments, et le glaive n'a aucun pouvoir contre elle, qu'ils n'aient offensé leur Dieu. Ainsi, que mon Seigneur ne perde point courage, et n'abandonne pas son entreprise ;^{(a)} parce que la mort tombera sur eux, et qu'ils ont commis le péché, qui a attiré sur eux la colère de leur Dieu. Ceci est bien contraire à ce que Judit… | … différent dans les versets 7. 8. et 9. _Nous avons appris ce qu'Achior vous a dit ; car nos citoyens l'ont reçu, et il leur a raconté ce qu'il a exposé devant vous. C'est pourquoi, mon Seigneur, ne méprisez point ses avis ; mais conservez-les dans votre cœur, parce qu'ils sont vrais ; car notre Nation n'est jamais exposée aux châtiments, et le glaive n'a aucun pouvoir contre elle, qu'ils n'aient offensé leur Dieu. Ainsi, que mon Seigneur ne perde point courage, et n'abandonne pas son entreprise ;_^{(a)} _parce que la mort tombera sur eux, et qu'ils ont commis le péché, qui a attiré sur eux la colère de leur Dieu_. Ceci est bien contraire à ce que Judit… |
| 0124 | commentary[2].french_commentary | …s de boire le sang ; mais il dit ^{(b)} qu'ils ont résolu de prendre leurs animaux, et de manger les choses qui leur sont défendues par leurs Lois. Grotius croit qu'elle veut dire qu'ils… | …s de boire le sang ; mais il dit ^{(b)} _qu'ils ont résolu de prendre leurs animaux, et de manger les choses qui leur sont défendues par leurs Lois_. Grotius croit qu'elle veut dire qu'ils… |
| 0125 | verses[14].french | Car votre servante adore toujours son Dieu, même à présent qu'elle est avec vous : et lorsque je serai sortie du camp, je prierai le Seigneur, | Car votre servante adore _toujours_ son Dieu, même à présent qu'elle est avec vous : et lorsque je serai sortie _du camp_, je prierai le Seigneur, |
| 0126 | commentary[1].french_commentary | …par ma science de prédire l'avenir. J'ai prévu ce malheur par une pénétration dans les choses futures, qui m'est propre, et acquise._ Elle flatte Holofernes, en lui faisant … | …par ma science de prédire l'avenir. J'ai_ prévu ce malheur par une pénétration dans les choses futures, qui m'est propre, et acquise. Elle flatte Holofernes, en lui faisant … |
| 0126 | commentary[2].french_commentary | …rer de nouvelles forces ;_ (Le Syrien : _un nouveau secours,_) _et pour attirer sur ceux qui ont mépr… | …rer de nouvelles forces ;_ (Le Syrien : un nouveau secours,) _et pour attirer sur ceux qui ont mépr… |
| 0127 | commentary[1].french_commentary | …nt cela. Il dit seulement qu'Holofernes ordonna qu'on y préparât un lit pour elle, et qu'on lui donnât de ses mets, et du vin qu'il buvait. | …nt cela. Il dit seulement qu'Holofernes _ordonna qu'on y préparât un lit pour elle, et qu'on lui donnât de ses mets, et du vin qu'il buvait_. |
| 0127 | verses[2].french | … donne, de peur d'attirer l'indignation de Dieu sur moi ; mais je mangerai de ce que j'… | … donne, de peur d'attirer l'indignation _de Dieu_ sur moi ; mais je mangerai de ce que j'… |
| 0131 | commentary[1].french_commentary | … à Judith, en lui disant qu'elle devait devenir comme les filles Assyriennes, qui servaient Nabuchodonosor. Je sais qu'on ne doit pas confondre le… | … à Judith, en lui disant qu'elle devait _devenir comme les filles Assyriennes, qui servaient Nabuchodonosor_. Je sais qu'on ne doit pas confondre le… |
| 0132 | commentary[2].french_commentary | Le Grec ajoute,^{(a)} qu'étant entrée, sa servante étendit par terre des peaux de moutons, avec leur laine, qu'elle avait reçues auparavant de Bagoas, pour manger dessus tous les jours ; et qu'elle mangea assise, ou couchée sur ces peaux. Le Syriaque dit que ces peaux lui avai… | Le Grec ajoute,^{(a)} qu'étant entrée, _sa servante étendit par terre des peaux de moutons, avec leur laine, qu'elle avait reçues auparavant de Bagoas, pour manger dessus tous les jours ; et qu'elle mangea_ assise, ou _couchée sur ces peaux_. Le Syriaque dit que ces peaux lui avai… |
| 0133 | verses[20].french | …'il but du vin plus qu'il n'en avait bu en aucun repas dans toute sa vie. | …'il but du vin plus qu'il n'en avait bu _en aucun repas_ dans toute sa vie. |
| 0134 | commentary[2].french_commentary | …udith, qui y resta seule. 2°. L'Eunuque ferma la porte en dehors, ^{(b)} en sorte que personne n'y pouva… | …udith, qui y resta seule. 2°. L'Eunuque _ferma la porte en dehors_, ^{(b)} en sorte que personne n'y pouva… |
| 0136 | verses[12].french | Puis elles sortirent toutes deux, selon leur coutume, comme pour al… | Puis elles sortirent _toutes_ deux, selon leur coutume, comme pour al… |
| 0140 | commentary[1].french_commentary | comme pour descendre dans le vallon, et pour attaquer la garde avancée des ennemis ; ne descendez pourtant pas. | _comme pour descendre dans le vallon, et pour attaquer la garde avancée des ennemis ; ne descendez pourtant pas_. |
| 0140 | verses[3].french | … et s'en aillent éveiller leur Général, afin qu'il donne les ordres pour le combat. | … et s'en aillent éveiller leur Général, _afin qu'il donne les ordres_ pour le combat. |
| 0142 | commentary[3].french_commentary | …par troupes, à la montée de la montagne, ou plutôt, à la descente._ D'autres traduisent : _Ils sortirent, e… | …par troupes, à la montée de la montagne,_ ou plutôt, à la descente. D'autres traduisent : _Ils sortirent, e… |
| 0146 | commentary[1].french_commentary | 4. Alors les guerriers des enfants d'Israël se mirent à les poursuivre. | 4. _Alors les guerriers des enfants d'Israël se mirent à les poursuivre_. |
| 0147 | commentary[2].french_commentary | …onséquent, qu'il faut entendre ici, par le Sénat des enfants d'Israël, les principaux Juges de Jérusalem, ou … | …onséquent, qu'il faut entendre ici, par _le Sénat des enfants d'Israël_, les principaux Juges de Jérusalem, ou … |
| 0147 | commentary[3].french_commentary | …r Judith, et pour lui souhaiter la paix, ou pour la saluer._ L'Édition de Complute : _Ils vinrent po… | …r Judith, et pour lui souhaiter la paix,_ ou pour la saluer. L'Édition de Complute : _Ils vinrent po… |
| 0149 | commentary[1].french_commentary | …h. Le Syriaque dit qu'on donna à Judith la tente, le lit, les meubles, et les animaux, qui avaient appartenu à Holofernes. Il… | …h. Le Syriaque dit qu'on donna à Judith _la tente, le lit, les meubles, et les animaux_, qui avaient appartenu à Holofernes. Il… |
| 0150 | commentary[1].french_commentary | …et du tambour dans leurs solennités. Le _thyrse_, est le mot dont le Grec se sert ici. C… | …et du tambour dans leurs solennités. Le thyrse, est le mot dont le Grec se sert ici. C… |
| 0151 | commentary[1].french_commentary | …e Judith composa cette hymne, ^{(a)} ou cette _confession_, pour tout Israël, et que tout le peuple y répondit, ou la répéta apparemment par refrain. … | …e Judith composa cette hymne, ^{(a)} ou _cette confession_, pour tout Israël, et que _tout le peuple y répondit_, ou la répéta apparemment par refrain. … |
| 0152 | commentary[1].french_commentary | …r Dieu, l'appelaient communément ^{(a)} le Dieu des armées, le Dieu des vertus, le Seigneur des tr… | …r Dieu, l'appelaient communément ^{(a)} _le Dieu des armées_, le Dieu des vertus, le Seigneur des tr… |
| 0154 | commentary[1].french_commentary | …l'ordinaire les soldats, sous le nom de jeunes gens.^{(a)} Le Traducteur Grec, et le Latin de cet Ouvrage ayant à marquer deux fois le nom de géants, ou d'hommes d'une force, et d'une grandeur extraordinaires, ont employé la première fois le nom de Titans, géants fameux dans la fable, qui étaient fils du Ciel, et de la terre, et qui employèrent leurs forces pour détrôner Jupiter. Les Septante se sont servis du même terme de Titans, pour signifier les Réphaïm, géants célèbres dans l'Écriture. C'est au second Livre des Rois,^{(b)} où ils lisent : _Dans la vallée des Titans_, au lieu de la vallée des Réphaïms, qu'on lit dans l'Hébreu. Le Syriaque en cet endroit, traduit : _Ce ne sont point les fils des puissants, qui les ont blessés à mort, ni des hommes d'une grandeur extraordinaire, qui les ont terrassés_. On a déjà remarqué que le Traducteur G… | …l'ordinaire les soldats, sous le nom de _jeunes gens_.^{(a)} Le Traducteur Grec, et le Latin de cet Ouvrage ayant à marquer deux fois le nom de géants, ou d'hommes d'une force, et d'une grandeur extraordinaires, ont employé la première fois le nom de Titans, géants fameux dans la fable, qui étaient fils du Ciel, et de la terre, et qui employèrent leurs forces pour détrôner Jupiter. Les Septante se sont servis du même terme de Titans, pour signifier _les Réphaïm_, géants célèbres dans l'Écriture. C'est au second Livre des Rois,^{(b)} où ils lisent : _Dans la vallée des Titans_, au lieu de la vallée _des Réphaïms_, qu'on lit dans l'Hébreu. Le Syriaque en cet endroit, traduit : Ce ne sont point _les fils des puissants,_ qui les ont blessés à mort_, ni des hommes d'une grandeur extraordinaire,_ qui les ont terrassés. On a déjà remarqué que le Traducteur G… |
| 0154 | commentary[2].french_commentary | …_des enfants d'Israël_. Le Grec :^{(c)} _Pour l'élévation de ceux qui sont dans le travail, et l'affliction, dans Israël_. Le Syriaque : _Pour la gloire des affl… | …_des enfants d'Israël_. Le Grec :^{(c)} Pour l'élévation de ceux qui sont dans le travail, et l'affliction, dans Israël. Le Syriaque : _Pour la gloire des affl… |
| 0155 | commentary[2].french_commentary | …rec : _D'une robe de lin, ou d'une stole de lin._ La stole était un habit long, commun au… | …rec : _D'une robe de lin, ou d'une stole_ de lin. La stole était un habit long, commun au… |
| 0157 | commentary[2].french_commentary | …Texte de leurs Livres sacrés, le nom de Jéhovah, ils le prononcent par Adonaï, qui signifie mon Seigneur. Saint Jérôme a imité en cela leur resp… | …Texte de leurs Livres sacrés, le nom de _Jéhovah_, ils le prononcent par _Adonaï_, qui signifie _mon Seigneur_. Saint Jérôme a imité en cela leur resp… |
| 0157 | commentary[3].french_commentary | … avez envoyé votre Esprit, et il a bâti, il a édifié, il a formé le monde._ Le Psalmiste dit à peu près la même cho… | … avez envoyé votre Esprit, et il a bâti,_ il a édifié, il a formé le monde. Le Psalmiste dit à peu près la même cho… |
| 0159 | commentary[3].french_commentary | …Judith, _un anathème_, ou un monument d'oubli, c'est-à-dire, contre l'ou- | …Judith, _un anathème_, ou un monument d'_oubli_, c'est-à-dire, contre l'ou- |
| 0160 | commentary[3].french_commentary | …iété. Suidas ^{(b)} dit de même qu'elle continua sa vertu, et son exercice. Ils veulent dire qu'elle vécut depuis … | …iété. Suidas ^{(b)} dit de même qu'elle _continua sa vertu, et son exercice_. Ils veulent dire qu'elle vécut depuis … |
| 0161 | commentary[2].french_commentary | …ue Manassé son époux, fut enterré entre Dothaïm, et Bélamon : ^{(a)} mais nous avons réfuté cette pré… | …ue Manassé son époux, fut enterré entre _Dothaïm_, et _Bélamon :_ ^{(a)} mais nous avons réfuté cette pré… |

## a348ce04e judith: restore the missing words confirmed by both scans in the local OCR report

6 fields.

| page | field | before | after |
|---|---|---|---|
| 0097 | commentary[1].french_commentary | … preuve dans l'Histoire de Saül.^{(b)} Mais depuis ce Législateur, on établit quelques jeûnes, en mémoire des malheurs arrivés dans Israël.^{(c)} ^{(d)} Mais on demande pourquoi Judith n… | … preuve dans l'Histoire de Saül.^{(b)} Moïse n'ordonne de s'affliger, et de jeûner, qu'au jour de l'Expiation.^{(c)} Mais depuis ce Législateur, on établit quelques jeûnes, en mémoire des malheurs arrivés dans Israël.^{(d)} Mais on demande pourquoi Judith n… |
| 0103 | commentary[1].french_commentary | …nsi il nous éprouve ; non pas pour nous instruire, parce que nous sommes ses ami… | …nsi il nous éprouve ; non pas pour nous perdre, mais pour nous instruire, parce que nous sommes ses ami… |
| 0109 | commentary[1].french_commentary | …ncertés par vos ennemis. Le Grec : _Tout votre jugement est établi sur la prévoyance._ Tout plaît, et vos résolutions sont toujours certaines, que vous en avez prévu les moyens sûrs,… | …ncertés par vos ennemis. Le Grec : _Toutes vos voies sont préparées, et votre jugement est établi sur la prévoyance._ Tout est prêt à agir quand il vous plaît, et vos résolutions sont toujours certaines, quant à l’exécution ; parce que vous en avez prévu les moyens sûrs,… |
| 0116 | commentary[1].french_commentary | res, et si relevées méritaient bien d'être favorisées par d'heureux succès, et même par des m… | res, et si relevées méritaient bien que le souverain Maître de la nature, les favorisât par d'heureux succès, et même par des m… |
| 0119 | commentary[1].french_commentary | …fort sérieusement, et où personne n'apercevait de raillerie. Ni la Prophétie, ni le … | …fort sérieusement, et où personne n'aperçoit de raillerie. Ni la Prophétie, ni le … |
| 0132 | commentary[2].french_commentary | … mêmes peuples servent à manger sur des tapis. Dans le Targum sur | … mêmes peuples servent à manger sur des peaux, et mangent assis sur des tapis. Dans le Targum sur |

## dc0547367 judith: check references against the Vulgate and match titles to their notes

66 fields.

| page | field | before | after |
|---|---|---|---|
| 0058 | footnotes[(c)].tags[1] | rabbis | versions |
| 0058 | footnotes[(c)].tags[2] | versions | latin |
| 0058 | footnotes[(c)].tags[3] | title |  |
| 0058 | footnotes[(c)].tags[4] | latin |  |
| 0058 | footnotes[(c)].titles[0].fr | Antiq |  |
| 0058 | footnotes[(c)].titles[0].original | Antiquitates Judaicae |  |
| 0063 | footnotes[(a)].titles[0].fr | Antiq. lib | Antiquités judaïques |
| 0063 | footnotes[(i)].text | Nombres 33:17 ; Josué 6:10 ; 15:3. | Nombres 33:17 ; Josué 11:10 ; 15:3. |
| 0069 | footnotes[(a)].tags[0] | commentators | versions |
| 0069 | footnotes[(a)].tags[1] | title | latin |
| 0069 | footnotes[(a)].tags[2] | latin |  |
| 0069 | footnotes[(a)].titles[0].fr | Chanaan |  |
| 0069 | footnotes[(a)].titles[0].original | Geographia sacra seu Phaleg et Chanaan |  |
| 0073 | footnotes[(b)].tags[1] | rabbis |  |
| 0073 | footnotes[(b)].tags[2] | classical |  |
| 0073 | footnotes[(b)].tags[3] | commentators |  |
| 0073 | footnotes[(b)].tags[4] | title |  |
| 0073 | footnotes[(b)].tags[5] | latin |  |
| 0073 | footnotes[(b)].titles[0].fr | Antiq |  |
| 0073 | footnotes[(b)].titles[0].original | Antiquitates Judaicae |  |
| 0073 | footnotes[(c)].tags[3] |  | title |
| 0073 | footnotes[(c)].titles[0].fr |  | Antiquités judaïques |
| 0073 | footnotes[(c)].titles[0].original |  | Antiquitates Judaicae |
| 0073 | footnotes[(d)].tags[3] | title |  |
| 0073 | footnotes[(d)].titles[0].fr | Histoire |  |
| 0073 | footnotes[(d)].titles[0].original | Historiae |  |
| 0087 | footnotes[(b)].tags[1] | rabbis | versions |
| 0087 | footnotes[(b)].tags[2] | versions | latin |
| 0087 | footnotes[(b)].tags[3] | title |  |
| 0087 | footnotes[(b)].tags[4] | latin |  |
| 0087 | footnotes[(b)].titles[0].fr | Antiq |  |
| 0087 | footnotes[(b)].titles[0].original | Antiquitates Judaicae |  |
| 0103 | footnotes[(c)].text | … terre, le limon. Voyez Genèse 6:5 et 8:11. | … terre, le limon. Voyez Genèse 6:5 et 8:21. |
| 0111 | footnotes[(a)].tags[3] | title |  |
| 0111 | footnotes[(a)].tags[4] | latin |  |
| 0111 | footnotes[(a)].titles[0].fr | De Justitia |  |
| 0111 | footnotes[(a)].titles[0].original | De iustitia et iure |  |
| 0111 | footnotes[(b)].titles[2].fr |  | De la justice |
| 0111 | footnotes[(b)].titles[2].original |  | De iustitia et iure |
| 0119 | footnotes[(b)].titles[0].fr | Glossa | La Glose |
| 0120 | footnotes[(b)].titles[0].fr | Genialium dierum | Jours de loisir |
| 0121 | footnotes[(a)].titles[0].fr | Épodes | Épode |
| 0131 | footnotes[(a)].tags[1] | classical | latin |
| 0131 | footnotes[(a)].tags[2] | title |  |
| 0131 | footnotes[(a)].tags[3] | latin |  |
| 0131 | footnotes[(a)].text | Esther 12:6. _Aman Amadathi Bugaus._ | Esther 12:6. _Aman Amadathi Bugæus._ |
| 0131 | footnotes[(a)].titles[0].fr | Contre Verrès |  |
| 0131 | footnotes[(a)].titles[0].original | In Verrem |  |
| 0131 | footnotes[(b)].text | Esther 1:11. | Esther 1:12. |
| 0131 | footnotes[(c)].tags[2] |  | title |
| 0131 | footnotes[(c)].titles[0].fr |  | contre Verrès |
| 0131 | footnotes[(c)].titles[0].original |  | In Verrem |
| 0132 | footnotes[(b)].titles[0].fr | Iliad | Iliade |
| 0136 | footnotes[(a)].tags[3] | title |  |
| 0136 | footnotes[(a)].titles[0].fr | Thesaurus |  |
| 0136 | footnotes[(a)].titles[0].original | Thesaurus geographicus |  |
| 0142 | footnotes[(b)].tags[1] | rabbis | versions |
| 0142 | footnotes[(b)].tags[2] | versions | commentators |
| 0142 | footnotes[(b)].tags[3] | commentators | latin |
| 0142 | footnotes[(b)].tags[4] | title | explanation |
| 0142 | footnotes[(b)].tags[5] | latin |  |
| 0142 | footnotes[(b)].tags[6] | explanation |  |
| 0142 | footnotes[(b)].titles[0].fr | Antiq |  |
| 0142 | footnotes[(b)].titles[0].original | Antiquitates Judaicae |  |
| 0154 | footnotes[(a)].text | Genèse 14:14 ; Josué 6:23 ; 4 Rois 13:12 ; Judith 16:4 ; et passim. | Genèse 14:24 ; Josué 6:23 ; 4 Rois 8:12 ; Judith 16:6 ; et passim. |
| 0163 | footnotes[(e)].titles[0].fr | De Verbo Dei | Du Verbe de Dieu |

## 74267dbae judith: review the scans of pages 52 and 60 with three readers

2 fields.

| page | field | before | after |
|---|---|---|---|
| 0060 | commentary[1].french_commentary | …Gabaa_, on entend _Gabaa de Saül_, près de Jérusalem, il faudra que le camp d'Holof… | …Gabaa_, on entend _Gabaa de Saül_, près Jérusalem, il faudra que le camp d'Holof… |
| 0060 | commentary[1].verse_ref | 14 | 14 |

## 7ca34a24f judith: apply the remaining 129 pages of the scan review and save queue decisions

192 fields.

| page | field | before | after |
|---|---|---|---|
| 0036 | commentary[1].verse_ref | 1 | 1 |
| 0036 | commentary[2].french_commentary | …monde 3347. suivant la supputation d'Usserius. Ce fut cette année qu'il vainquit … | …monde 3347. suivant la supputation d'Ussérius. Ce fut cette année qu'il vainquit … |
| 0036 | commentary[2].verse_ref | 1 | 1 |
| 0038 | commentary[3].latin_quote | …UAGINTA, ET IN ALTITUDINEM CUBITORUM TRICINTA. | …UAGINTA, ET IN ALTITUDINEM CUBITORUM TRIGINTA. |
| 0039 | verses[4].latin | Et gloriabatur, quasi potens in potentia exercitûs sui, et in gloriâ quadrigarum… | Et gloriabatur, quasi potens in potentiâ exercitûs sui, et in gloriâ quadrigarum… |
| 0040 | commentary[1].french_commentary | …guerre, dans l'armée des enfants de Chélèul_. Il ne dit point distinctement de quel côté ces divers peuples se rangèrent ; et on ignore qui étaient ces _enfants de Chélèul_ ; ^{(a)} si c'était l'armée des Assy… | …guerre, dans l'armée des enfants de Chéléul_. Il ne dit point distinctement de quel côté ces divers peuples se rangèrent ; et on ignore qui étaient ces _enfants de Chéléul_ ; ^{(a)} si c'était l'armée des Assy… |
| 0041 | commentary[1].french_commentary | …s Indes. On pourrait dire aussi que _Jadson_ est mis ici pour les monts _Jasons_… | …s Indes. On pourrait dire aussi que _Jadason_ est mis ici pour les monts _Jasons_… |
| 0041 | commentary[1].verse_ref | 5 | 5 |
| 0041 | commentary[2].verse_ref | 6 | 6 |
| 0041 | verses[7].latin | …tabant in Cilicia, et Damasco, et Libano. | …tabant in Cilicia, et Damasco, et Libano, |
| 0042 | commentary[1].verse_ref | 6 | 6 |
| 0042 | commentary[2].verse_ref | 7 | 7 |
| 0042 | commentary[3].french_commentary | …lo, et Cedam_. Les Cedmonéens, et Cédémonth sont connus dans l'Écriture. ^{(d)} L… | …lo, et Cedam_. Les Cedmonéens, et Cédémoth sont connus dans l'Écriture. ^{(d)} L… |
| 0042 | commentary[3].verse_ref | 8 | 8 |
| 0042 | commentary[4].verse_ref | 8 | 8 |
| 0042 | footnotes[(b)].text | Voyez Pline ; Polybe ; Denys d'Halicarnasse. | Voyez Pline ; Polybe ; Denys. |
| 0042 | footnotes[(e)].text | Voyez Judith 7:3 ; Juges 5:21. | Voyez ci-après Judith 7:3 ; Juges 5:21. |
| 0043 | commentary[2].french_commentary | …on Italique : _Jusqu'à Jérusalem, à Ecbanates, à Celéto, à Cadés, sur le fleuve d'Égypte, à… | …on Italique : _Jusqu'à Jérusalem, à Ecbatanes, à Celléto, à Cadés, sur le fleuve d'Égypte, à… |
| 0044 | footnotes[(a)].text | Ἄλλα ἦν ἐναντίον αὐτῶν ὡς ἀνὴρ ἴσος ; d’autres lisent ὡς ἀνὴρ εἷς. De même le Syriaque et l’édition de Complute. | Ἄλλα ἦν ἐναντίον αὐτῶν ὡς ἀνὴρ ἴσος ; d'autres lisent ὡς ἀνὴρ εἷς. De même le Syriaque et l'édition de Complute. |
| 0044 | footnotes[(e)].text | Homère, Iliade, chant 4. | Homère, Iliade, chant 1. |
| 0045 | commentary[1].french_commentary | _defendere_, se prend en ce sens, même dans les meilleurs Auteurs Latins ; An du m. 3347. ^{(a)} et dans l'Écriture, on l'emploie souvent de la même sorte. Par exemple : ^{(b)} _Moïse défendit les filles de Jétro :_ ^{(c)} Samgar défendit Israël ; et ci-après, dans Judith : ^{(d)} _Le Seigneur les défend ;_ et dans Isaïe : ^{(e)} _jugez les pauvres, défendez la veuve_. Tertullien lisait autrefois dans le Deutéronome : ^{(f)} _Mihi defensam, et ego defendam_ ; au lieu de ce qu'on y lit aujourd'hui : _Mihi vindictam, et ego retribuam_. On lisait aussi autrefois dans le Psaume huitième : _Ut destruas inimicum, et defensorem_ ; au lieu de : _Inimicum, et u… | _deffendere_, se prend en ce sens, même dans les meilleurs Auteurs Latins ; An du m. 3347. ^{(a)} et dans l'Écriture, on l'emploie souvent de la même sorte. Par exemple : ^{(b)} _Moïse défendit les filles de Jétro :_ ^{(c)} Samgar défendit Israël ; et ci-après, dans Judith : ^{(d)} _Le Seigneur les défend ;_ et dans Isaïe : ^{(e)} _jugez les pauvres, défendez la veuve_. Tertullien lisait autrefois dans le Deutéronome : ^{(f)} _Mihi defensam, et ego deffendam_ ; au lieu de ce qu'on y lit aujourd'hui : _Mihi vindictam, et ego retribuam_. On lisait aussi autrefois dans le Psaume huitième : _Ut destruas inimicum, et deffensorem_ ; au lieu de : _Inimicum, et u… |
| 0045 | commentary[1].verse_ref | 12 | 12 |
| 0050 | commentary[2].french_commentary | … de Crassus. Et Virgile : ^{(a)} _Fidentemque fugâ Parthum, versisque sagittis._ | … de Crassus. Et Virgile : ^{(a)} _Fidentémque fugâ Parthum, versisque sagittis._ |
| 0051 | commentary[1].french_commentary | …ois jours de marche. Ptolémée marque _Battaiallé_ dans la Syrie Casiotide. ^{(d)} Strabon ^{(e)} place aussi dans la Cappadoce la grande campagne de _Bagdania_, entre les monts Argée, et Taurus. Tout cela est à la gauche, c'est-à-dire, au septentrion de la haute Cilicie, et revient fort bien à la Vulgate, qui ne parle point de _Bectilet_, mais qui met le mont _Angé, qui est à la gauche de la haute Cilicie_. On sait que chez les Hébreux, la gauche signifie le septentrion ; et le mont Angé, selon toutes les apparences, est le même que le mont Argée. Sa situation est directement à la gauche de la haute Cilicie. La Vulgate l'appelle _la grande montagne d'Angé_. En effet elle est la plus haute de toutes celles de ces contrées. Strabon assure qu'elle est toujours couverte de neige, et que ceux qui peuvent parvenir à son sommet, ce qui n'arrive que très rarement, et très difficilement, voient, quand l'air est serein, les deux mers, le Pont-Euxin, et la mer de Cilicie. ^{(f)} Le Grec ne dit rien de cette montagne d'Angé ; et c'est ce qui nous confirme dans le sentiment, que _Bectilet_, ou, comme l'appelle le Syriaque, _Beiktili-_ | …ois jours de marche. Ptolémée marque _Bactaïallé_ dans la Syrie Casiotide. ^{(d)} Strabon ^{(e)} place aussi dans la Cappadoce la grande campagne de _Bagdania_, entre les monts Argée, et Taurus. Tout cela est à la gauche, c'est-à-dire, au septentrion de la haute Cilicie, et revient fort bien à la Vulgate, qui ne parle point de _Bectilet_, mais qui met le mont _Angé, qui est à la gauche de la haute Cilicie_. On sait que chez les Hébreux, la gauche signifie le septentrion ; et le mont Angé, selon toutes les apparences, est le même que le mont Argée. Sa situation est directement à la gauche de la haute Cilicie. La Vulgate l'appelle _la grande montagne d'Angé_. En effet elle est la plus haute de toutes celles de ces contrées. Strabon assure qu'elle est toujours couverte de neige, et que ceux qui peuvent parvenir à son sommet, ce qui n'arrive que très rarement, et très difficilement, voient, quand l'air est serein, les deux mers, le Pont-Euxin, et la mer de Cilicie. ^{(f)} Le Grec ne dit rien de cette montagne d'Angé ; et c'est ce qui nous confirme dans le sentiment, que _Bectilet_, ou, comme l'appelle le Syriaque, _Betkcti-_ |
| 0051 | commentary[1].verse_ref | 11 | 11 |
| 0055 | commentary[1].french_commentary | …fleuve Chaboras, jusqu'au golfe Persique, l'Arabie, le pays de Madian ; et revint… | …fleuve Chaboras, jusqu'au golfe Persique ; l'Arabie, le pays de Madian ; et revint… |
| 0056 | verses[3].latin | … colles, et campi, et armenta boum, gregesque ovium, et caprarum, equorúmque, et … | … colles, et campi, et armenta boum, gregésque ovium, et caprarum, equorúmque, et … |
| 0057 | commentary[1].verse_ref | 3 | 3 |
| 0057 | commentary[2].verse_ref | 7 | 7 |
| 0057 | commentary[3].verse_ref | 10 | 10 |
| 0057 | verses[12].latin | Nam et civitates corum destruxit, et lucos eorum excidit. | Nam et civitates eorum destruxit, et lucos eorum excîdit. |
| 0057 | verses[7].french | Il descendit ensuite des montagnes avec la cavalerie, et de grandes troupes ; il … | Il descendit ensuite des montagnes avec sa cavalerie, et de grandes troupes ; il … |
| 0057 | verses[7].latin | …inuit omnem civitatem, et omnem inhabitatem terræ. | …inuit omnem civitatem, et omnem inhabitantem terram. |
| 0058 | commentary[1].verse_ref | 10 | 10 |
| 0058 | commentary[2].french_commentary | …lofernes _vint devant Esdrélon, près Dothaïa, qui est vis-à-vis de la grande Scie… | …lofernes _vint devant Esdrélon, près Dotaïa, qui est vis-à-vis de la grande Scie… |
| 0058 | commentary[2].verse_ref | 13 | 13 |
| 0058 | verses[13].latin | … potuissent Holofernis potentiâ subjugarî. | … potuissent Holofernis potentiâ subjugari. |
| 0059 | commentary[1].latin_quote | …EMQUE MESOPOTAMIAM, VENIT AD IDUMÆOS, INTERRAM GABAA. | …EMQUE MESOPOTAMIAM, VENIT AD IDUMÆOS, IN TERRAM GABAA. |
| 0059 | commentary[1].verse_ref | 14 | 14 |
| 0059 | verses[15].latin | Accépitque civitates eorum, et sedit ibi per t… | Accepítque civitates eorum, et sedit ibi per t… |
| 0064 | commentary[1].verse_ref | 3 | 3 |
| 0064 | commentary[2].french_commentary | …rlera ci-après. _Béthomesthaïm_, est _Besamés_, ou, selon la prononciation Syria… | …rlera ci-après. _Béthomesthaïm_, est _Betsamés_, ou, selon la prononciation Syria… |
| 0064 | commentary[2].verse_ref | 5 | 5 |
| 0066 | commentary[1].verse_ref | 9 | 9 |
| 0066 | commentary[2].verse_ref | 10 | 10 |
| 0066 | commentary[3].verse_ref | 11 | 11 |
| 0066 | verses[10].latin | …eum Israël unanimiter, ne darentur in pradam infantes eorum, et uxores eorum in d… | …eum Israël unanimiter, ne darentur in prædam infantes eorum, et uxores eorum in d… |
| 0068 | commentary[1].verse_ref | 1 | 1 |
| 0068 | commentary[2].verse_ref | 2 | 2 |
| 0068 | verses[2].latin | … nimio exarsit in iracundia magna, vocavitque omnes Principes Moab et duces Ammon… | … nimio exarsit in iracundia magna, vocavítque omnes Principes Moab et duces Ammon… |
| 0070 | commentary[3].french_commentary | …de devant les Dieux de Chaldée. ^{(b)} _ils vinrent à Charan, et y demeurèrent un… | …de devant les Dieux de Chaldée. ^{(b)} _Ils vinrent à Charan, et y demeurèrent un… |
| 0070 | verses[8].latin | Deserentes itaque cæremonias patrum suorum, quæ in multitudi… | Deserentes itaque ceremonias patrum suorum, quæ in multitudi… |
| 0071 | commentary[1].french_commentary | _Égypte, etc_. Achior n'est pas tout à fai… | _gypte, etc_. Achior n'est pas tout à fai… |
| 0072 | commentary[2].french_commentary | Ces Princes d'Hésebon sont Og, et Basan ; mais surtout ce dernier, qui était R… | Ces Princes d'Hésebon sont Og, et Séhon ; mais surtout ce dernier, qui était R… |
| 0072 | commentary[2].latin_quote | HETHEUM, ET HEVÆUM, ET AMORRHÆUM, ET OMNES PO… | HETHÆUM, ET HEVÆUM, ET AMORRHÆUM, ET OMNES PO… |
| 0072 | verses[15].latin | …er annos quadraginta annonam de cœlo confessi sunt. | …er annos quadraginta annonam de cœlo consecuti sunt. |
| 0076 | verses[28].latin | Ut ergo agnoscas Achior quoniam fallit nos, ascendamus i… | Ut ergo agnoscat Achior quoniam fallit nos, ascendamus i… |
| 0076 | verses[29].latin | Ut scias omnis gens, quoniam Nabuchodonosor Deus… | Ut sciat omnis gens, quoniam Nabuchodonosor Deus… |
| 0077 | commentary[1].french_commentary | … ^{(a)} lui proposèrent de faire une Loi ; qui défendit sous peine d'être jeté dans la fosse aux lions, de demander aucune chose ni à Dieu, ni aux hommes, si ce n'est à lui, pendant l'espace d'un mois. Darius Condomanus marchait comme un Dieu au milieu de son armée, dit Quinte-Curce : ^{(b)} _Rex curru paulò antè vectus, et Deorum à suis honoribus cultus._ Alexandre le Grand ayant conçu le dessein d'exiger les honneurs divins, comme on les rendait aux Rois de Perse ses prédécesseurs, il se trouva des âmes assez lâches, pour louer cette impiété, et pour avancer que l'usage de mettre les Rois au-dessus de la condition des hommes mortels, était non seulement pieuse, mais aussi prudente, et avantageuse : ^{(c)} _Persas non piè tantùm, sed etiam prudenter, Reges suos inter Deos colère ; Majestatem enim Imperii salutis ess… | … ^{(a)} lui proposèrent de faire une Loi, qui défendît sous peine d'être jeté dans la fosse aux lions, de demander aucune chose ni à Dieu, ni aux hommes, si ce n'est à lui, pendant l'espace d'un mois. Darius Condomanus marchait comme un Dieu au milieu de son armée, dit Quinte-Curce : ^{(b)} _Rex curru paulò antè vectus, et Deorum à suis honoribus cultus._ Alexandre le Grand ayant conçu le dessein d'exiger les honneurs divins, comme on les rendait aux Rois de Perse ses prédécesseurs, il se trouva des âmes assez lâches, pour louer cette impiété, et pour avancer que l'usage de mettre les Rois au-dessus de la condition des hommes mortels, était non seulement pieuse, mais aussi prudente, et avantageuse : ^{(c)} _Persas non piè tantùm, sed etiam prudenter, Reges suos inter Deos colere ; Majestatem enim Imperii salutis ess… |
| 0077 | commentary[1].verse_ref | 29 | 29 |
| 0078 | commentary[1].french_commentary | …us les mercenaires d'Éphraïm ? ^{(a)} _ { toi, et ceux d'Éphraïm, qui n'êtes tous que des serviteurs à gages ; ou bien, toi, et tous ceux qui sont aux gages d'Éphraïm, ou plutôt des Juifs : qui sont payés, pour les vanter.} Le Syriaque : _Toi, Achior, et tous les… | …us les mercenaires d'Éphraïm ? ^{(a)} _ (toi, et ceux d'Éphraïm, qui n'êtes tous que des serviteurs à gage ; ou bien, toi, et tous ceux qui sont aux gages d'Éphraïm, ou plutôt des Juifs : qui sont payés, pour les vanter.) Le Syriaque : _Toi, Achior, et tous les… |
| 0080 | commentary[1].verse_ref | 3 | 3 |
| 0080 | commentary[2].latin_quote | UT PERDUCENT EUM IN BETHULIAM. | UT PERDUCERENT EUM IN BETHULIAM. |
| 0080 | commentary[2].verse_ref | 7 | 7 |
| 0080 | footnotes[(d)].text | Judith 7:3. | Judith 3:10. |
| 0081 | commentary[1].french_commentary | …vons dans ce canton-là le torrent de _Caamon_, ou de _Cadumin_, qui est le même q… | …vons dans ce canton-là le torrent de _Cadmon_, ou de _Cadumin_, qui est le même q… |
| 0081 | commentary[1].verse_ref | 7 | 7 |
| 0081 | footnotes[(c)].text | Βαιτυλέια , ἡ τῶν Ἰουδαίων πόλις. | Βαιτυλέια, ἡ τῶν Ἰουδαίων πόλις. |
| 0082 | commentary[1].verse_ref | 7 | 7 |
| 0082 | commentary[2].verse_ref | 8 | 8 |
| 0082 | verses[8].latin | … accipientes eum servi Holofernis, profesti sunt per campestria ; sed cùm appropi… | … accipientes eum servi Holofernis, profecti sunt per campestria ; sed cùm appropi… |
| 0084 | verses[13].latin | …emadmodum ipse Holofernes iratus jusseris eum Israelitis hac de causa tradi : ut,… | …emadmodum ipse Holofernes iratus jusserit eum Israelitis hac de causa tradi : ut,… |
| 0084 | verses[16].french | …ant tout le jour, ils consolèrent Achior. | …ant tout le jour, ils consolèrent Achior, |
| 0084 | verses[16].latin | …opulorum completâ, consolati sunt Achior. | …opulorum completâ, consolati sunt Achior, |
| 0084 | verses[18].french | … ses serviteurs en liberté, reconnaissez aussi pour votre Dieu, au milieu de nou… | … ses serviteurs en liberté, reconnaissez-le aussi pour votre Dieu, au milieu de nou… |
| 0086 | commentary[1].french_commentary | … cheval._ Il n'est pas impossible qu'il y ait quelque faute dans les nombres de … | … cheval._ Il n'est pas impossible qu'il n'y ait quelque faute dans les nombres de … |
| 0086 | verses[2].latin | …um, quos occupaverat captivitas, et abduxit fuerant de provinciis et urbibus univer… | …um, quos occupaverat captivitas, et abducti fuerant de provinciis et urbibus univer… |
| 0087 | verses[3].french | Ils se mirent tous en état de combat contre les Israélites ; et ils vinrent par … | Ils se mirent tous en état de combattre les Israélites ; et ils vinrent par … |
| 0089 | commentary[1].french_commentary | _neurs voisines, pour les observer ; afin … | _teurs voisines, pour les observer ; afin … |
| 0092 | verses[17].latin | …rum nostrorum, qui ulciscitur nos secundum peccata nostra, ut jam tradatis civita… | …rum nostrorum, qui ulciscitur nos secundùm peccata nostra, ut jam tradatis civita… |
| 0092 | verses[22].latin | …his clamoribus, et his fletibus lassati fuissent ; | …his clamoribus, et his fletibus lassati siluissent ; |
| 0093 | commentary[1].verse_ref | 25 | 25 |
| 0093 | commentary[2].french_commentary | …, fils d'Oziel, fils d'Elcia, fils d'Elim, fils de Chelcia, fils d'Eliab, fils de… | …, fils d'Oziel, fils d'Elcia, fils d'Eliu, fils de Chelcia, fils d'Eliab, fils de… |
| 0093 | commentary[2].verse_ref | 1 | 1 |
| 0093 | verses[1].french | …fils de Joseph, fils d'Ozias, fils d'Elai, fils de Jamnor, fils de Gédéon, fils d… | …fils de Joseph, fils d'Ozias, fils d'Elaï, fils de Jamnor, fils de Gédéon, fils d… |
| 0093 | verses[1].latin | …dox, filii Joseph, filii Oziæ, filii Elai, filii Jamnor, filii Gedeon, filii Raph… | …dox, filii Joseph, filii Oziæ, filii Elaï, filii Jamnor, filii Gedeon, filii Raph… |
| 0094 | commentary[1].french_commentary | … fils de Raphaïm, fils d'Achito, fils d'Élie, fils d'Eliab, fils de Nathanaël, fils de Samaliel, fils de Saladaï, fils d'Israël._ Le Syriaque est encore différent : _Judith fille de Mérari, fils d'Uz, fils de Jos… | … fils de Raphaïm, fils d'Achito, fils d'Eliu, fils d'Eliab, fils de Nathanaël, fils de Samaliel, fils de Saladaï, fils d'Israël._ Le Syriaque est encore différent : _Judith, fille de Mérari, fils d'Uz, fils de Jos… |
| 0095 | commentary[1].french_commentary | …t par Salathiel, et Manassé par Sarisadai. Ainsi on concilie toutes les variétés … | …t par Salathiel, et Manassé par Sarisadaï. Ainsi on concilie toutes les variétés … |
| 0097 | footnotes[(d)].text | …irent contre celle de Benjamin, le vingtquatre de Sebet. Le jeûne en mémoire de la prise de l'Arche, et de la mort du grand-Prêtre Héli, le dix de Jar. Le jeûne pour la mort de, Samuel, au vingt-neuf du même mois. Le jeûne pour la mort d'Aaron, le premier du mois Ab. Le jeûne à cause de la mort de Moïse, le septième d'Adar. Le jeûne pour le schisme des dix tribus, le vingt-trois de Sivan. Le jeûne pour la mort des Espions de la terre Promise, le sept d'Elul. On n'assure pas que tous ces jeûnes soient plus anciens que Judith ; mais on ne doute pas que dès lors, il n'y en eut déjà un nombre d'établis, comme on en … | …irent contre celle de Benjamin, le vingt-quatre de Sebet. Le jeûne en mémoire de la prise de l'Arche, et de la mort du grand-Prêtre Héli, le dix de Jar. Le jeûne pour la mort de Samuel, au vingt-neuf du même mois. Le jeûne pour la mort d'Aaron, le premier du mois Ab. Le jeûne à cause de la mort de Moïse, le septième d'Adar. Le jeûne pour le schisme des dix tribus, le vingt-trois de Sivan. Le jeûne pour la mort des Espions de la terre Promise, le sept d'Elul. On n'assure pas que tous ces jeûnes soient plus anciens que Judith ; mais on ne doute pas que dès lors, il n'y en eût déjà un nombre d'établis, comme on en … |
| 0098 | commentary[1].french_commentary | L'incertitude de l'heure précise où la Lu… | l'incertitude de l'heure précise où la Lu… |
| 0098 | commentary[1].verse_ref | 6 | 6 |
| 0098 | commentary[2].verse_ref | 7 | 7 |
| 0098 | commentary[3].verse_ref | 8 | 8 |
| 0099 | commentary[1].french_commentary | … citò ad levem marcescit auram, levíque slatu corrumpitur ; maximè ubi ætas consentit ad vitium, et maritalis deest autoritas, cujus umbra tu tamen uxoris est._ | … citò ad levem marcescit auram, levíque flatu corrumpitur ; maximè ubi ætas consentit ad vitium, et maritalis deest autoritas, cujus umbra tutamen uxoris est._ |
| 0100 | verses[14].latin | … quia patiens Dominus est, in hoc ipso pæniteamus, et indulgentiam ejus fusis lac… | … quia patiens Dominus est, in hoc ipso pœniteamus, et indulgentiam ejus fusis lac… |
| 0102 | verses[19].latin | …uis : nos autem alterum Deum nescimus prater ipsum. | …uis : nos autem alterum Deum nescimus præter ipsum. |
| 0102 | verses[20].latin | Expellemus humiles consolationem ejus, et exqu… | Expectemus humiles consolationem ejus, et exqu… |
| 0104 | commentary[1].verse_ref | 25 | 25 |
| 0104 | commentary[2].verse_ref | 31 | 31 |
| 0104 | verses[27].french | …ces fléaux dont Dieu nous châtie, comme les serviteurs, nous sont envoyés pour no… | …ces fléaux dont Dieu nous châtie, comme ses serviteurs, nous sont envoyés pour no… |
| 0104 | verses[27].latin | Sed reputantes peccatis nostris hec ipsa supplicia minora esse, flagella Domini, quibus quasi servi corripimur, ad emendationem, et non ad perditionem noftram eveniße credamus. | Sed reputantes peccatis nostris hæc ipsa supplicia minora esse, flagella Domini, quibus quasi servi corripimur, ad emendationem, et non ad perditionem nostram evenisse credamus. |
| 0107 | commentary[1].french_commentary | …é de Dieu, qui permit que cet attentat fut vengé d'une manière si violente. Mais … | …é de Dieu, qui permit que cet attentat fût vengé d'une manière si violente. Mais … |
| 0107 | commentary[1].verse_ref | 2 | 2 |
| 0107 | commentary[2].verse_ref | 2 | 2 |
| 0107 | commentary[3].verse_ref | 3 | 3 |
| 0107 | footnotes[(f)].text | … Scripserat, Ἔλυσαν μίτραν. Musée, sur Lisandre. Ὁ δ᾽ αὐτίκα λύσατο μίτρην. Le Syr… | … Scripserat, Ἔλυσαν μίτραν. Musée, sur Léandre. Ὁ δ᾽ αὐτίκα λύσατο μίτρην. Le Syr… |
| 0110 | commentary[1].verse_ref | 7 | 7 |
| 0110 | commentary[2].latin_quote | PROMITTUNT DEIJ CERE GLADIO CORNV ALTARIS TUI. | PROMITTUNT DEJICERE GLADIO CORNU ALTARIS TUI. |
| 0110 | commentary[2].verse_ref | 11 | 11 |
| 0110 | commentary[3].verse_ref | 13 | 13 |
| 0111 | commentary[1].french_commentary | …mis : ^{(a)} _Dolus, an virtus quis in hôte requirat ?_ On peut déguiser, dissimuler, feindre, cacher ses desseins ; personne n'est obligé de découvrir son secret. Si l'ennemi prend le change, et explique en un sens, ce que son adversaire entend en un autre, on n'en fait un crime à personne : mais qu'on forge exprès des mensonges ; qu'on cherche directement à tromper, à séduire l'ennemi ; qu'on aille lui donner des louanges flatteuses, et lui inspirer de mauvais conseils ; qu'on lui expose l'état de la ville tout autre qu'il n'est pas ; qu'on fasse même intervenir la Religion dans tout cela, et qu'on assure qu'on ne parle, que parce qu'on est animé de l'esprit de Dieu, et rempli du zèle de sa Religion, comme le fait Judith dans tout le chapitre 11 c'est ce que la morale chrétienne, et l… | …mis : ^{(a)} _Dolus, an virtus quis in hoste requirat ?_ On peut déguiser, dissimuler, feindre, cacher ses desseins ; personne n'est obligé de découvrir son secret. Si l'ennemi prend le change, et explique en un sens, ce que son adversaire entend en un autre, on n'en fait un crime à personne : mais qu'on forge exprès des mensonges ; qu'on cherche directement à tromper, à séduire l'ennemi ; qu'on aille lui donner des louanges flatteuses, et lui inspirer de mauvais conseils ; qu'on lui expose l'état de la ville tout autre qu'il n'est pas ; qu'on fasse même intervenir la Religion dans tout cela, et qu'on assure qu'on ne parle, que parce qu'on est animé de l'esprit de Dieu, et rempli du zèle de sa Religion, comme le fait Judith dans tout le chapitre 11, c'est ce que la morale chrétienne, et l… |
| 0111 | commentary[1].verse_ref | 13 | 13 |
| 0111 | verses[15].latin | …m hoc memoriale nominis tui, cùm manus fœminæ dejecerit eum. | …m hoc memoriale nominis tui, cùm manus feminæ dejecerit eum. |
| 0113 | commentary[3].french_commentary | …s_, par opposition aux huiles de senteur, qui étaient liquides, et qu'on versait en gouttes. Quelques Exemplaires lisaient, _Myro optimo_, avant les corrections romaines : mais la vraie leçon est celle que nous avons ; car quoiqu'il y ait de l'huile, ou du parfum de myrrhe, | …s_, par opposition aux huiles de senteurs, qui étaient liquides, et qu'on versait en gouttes. Quelques Exemplaires lisaient, _Myrtho optimo_, avant les corrections romaines : mais la vraie leçon est celle que nous avons ; car quoiqu'il y ait de l'huile, ou du parfum de myrte, |
| 0116 | verses[5].latin | … palathas, et panes, et caseum, et profesta est. | … palathas, et panes, et caseum, et profecta est. |
| 0117 | commentary[1].verse_ref | 5 | 5 |
| 0117 | commentary[2].french_commentary | …fie proprement de la farine d'orge broyée, desséchée, et rôtie au feu.^{(b)} On le prend aussi pour de… | …fie proprement de la farine d'orge broyé, desséché, et rôti au feu.^{(b)} On le prend aussi pour de… |
| 0117 | commentary[2].verse_ref | 5 | 5 |
| 0117 | commentary[3].verse_ref | 5 | 5 |
| 0117 | commentary[4].verse_ref | 5 | 5 |
| 0121 | commentary[1].french_commentary | …t un rideau de lit, nommé en Grec _conopæon_, inventé dans les pays chauds, pour se délivrer de l'importunité des cousins. C'était sous ce pavillon qu'Holofernes dormait. Judith l'emporta à Béthulie, après avoir coupé la tête à ce Général. Les Romains n'auraient eu garde de souffrir dans leurs armées une délicatesse pareille à celle d'Holofernes. Horace parlant de la victoire d'Auguste sur Antoine, dit que le soleil vit avec une espèce d'horreur, un pavillon dans le camp de ce dernier : ^{(a)} _Intérque signa (turpè !) militaria,_ _Sol aspicit conopæum._ | …t un rideau de lit, nommé en Grec _conopœon_, inventé dans les pays chauds, pour se délivrer de l'importunité des cousins. C'était sous ce pavillon qu'Holofernes dormait. Judith l'emporta à Béthulie, après avoir coupé la tête à ce Général. Les Romains n'auraient eu garde de souffrir dans leurs armées une délicatesse pareille à celle d'Holofernes. Horace parlant de la victoire d'Auguste sur Antoine, dit que le soleil vit avec une espèce d'horreur, un pavillon dans le camp de ce dernier : ^{(a)} _Intérque signa (turpè !) militaria,_ _Sol aspicit conopœum._ |
| 0121 | commentary[1].verse_ref | 16 | 16 |
| 0121 | commentary[2].french_commentary | …der cela avec ce qui a été dit ci-devant. ^{(b)} | …der cela avec ce qui a été dit ci-devant, ^{(b)} |
| 0121 | commentary[2].verse_ref | 3 | 3 |
| 0121 | verses[1].latin | …oli pavere in corde tuo : quoniam ego nunquam nocui viro, qui voluit servire Nabu… | …oli pavere in corde tuo : quoniam ego numquam nocui viro, qui voluit servire Nabu… |
| 0122 | commentary[3].french_commentary | …Nabuchodonosor. Manière de serment usitée parmi les peuples d'Orient, de jurer pa… | …Nabuchodonosor. Manière de serment usité parmi les peuples d'Orient, de jurer pa… |
| 0122 | verses[5].latin | …ium animarum errantium : quoniam non solum homines serviunt illi per te, sed et b… | …ium animarum errantium : quoniam non solùm homines serviunt illi per te, sed et b… |
| 0125 | footnotes[(a)].text | De même l’auteur du, sermon 49, Appendice, tome 5, nouvelle … | De même l'auteur du sermon 49, Appendice, tome 5, nouvelle … |
| 0126 | commentary[1].verse_ref | 16 | 16 |
| 0126 | commentary[2].verse_ref | 20 | 20 |
| 0126 | commentary[3].french_commentary | Il est malaisé de croire qu'Holophernes parle sérieusement ; ou il ne savait pas que le Dieu d'Israël ne souffrait pas qu'on adorât aucun autre Dieu avec lui. Sa conversion aurait été un trop grand obstacle à sa fortune. Il voulut apparemment par là flatter Judith, voyant qu'elle paraissait femme de piété, et attachée à sa Religion. Il cherche à s'insinuer dans son esprit, et à gagner son cœur ; car, comme remarque l'Écriture, il en avait été épris dès qu'il l'avait vu : ^{(b)} _Cúmque intrasset ante faciem ejus, statim captus est in suis oculis Holofernes._ Il lève adroitement la difficulté qu'il prévoyait devoir nuire à passion, en déclarant à Judith, que la … | Il est malaisé de croire qu'Holofernes parle sérieusement ; ou il ne savait pas que le Dieu d'Israël ne souffrait pas qu'on adorât aucun autre Dieu avec lui. Sa conversion aurait été un trop grand obstacle à sa fortune. Il voulut apparemment par là flatter Judith, voyant qu'elle paraissait femme de piété, et attachée à sa Religion. Il cherche à s'insinuer dans son esprit, et à gagner son cœur ; car, comme remarque l'Écriture, il en avait été épris dès qu'il l'avait vu : ^{(b)} _Cúmque intrasset ante faciem ejus, statim captus est in suis oculis Holofernes._ Il lève adroitement la difficulté qu'il prévoyait devoir nuire à sa passion, en déclarant à Judith, que la … |
| 0126 | commentary[3].verse_ref | 21 | 21 |
| 0128 | commentary[1].french_commentary | …ndaliser ses frères : ^{(a)} _Non enim æsti nostra dignum est fingere_, disait-il. | …ndaliser ses frères : ^{(a)} _Non enim ætati nostræ dignum est fingere_, disait-il. |
| 0128 | commentary[1].verse_ref | 2 | 2 |
| 0128 | commentary[2].verse_ref | 5 | 5 |
| 0129 | commentary[2].french_commentary | …chez les Juifs. Nous la remarquons même en Égypte, dès le temps de Moïse. Pharaon allait tous les matins sur le Nil, pour s'y laver. ^{(b)} C'est un des premiers exercices des Rois d'Égypte, selon la remarque de Diodore de Sicile. ^{(c)} Dès qu'il se lève, il reçoit les Lettres qu… | …chez les Juifs. Nous la remarquons même dans l'Égypte, dès le temps de Moïse. Pharaon allait tous les matins sur le Nil, pour s'y laver. ^{(b)} C'est un des premiers exercices des Rois d'Égypte, selon la remarque de Diodore de Sicile. ^{(c)} D'abord qu'il se lève, il reçoit les Lettres qu… |
| 0130 | verses[11].latin | Factum est enim apud Assyrios, si femina irr… | Fœdum est enim apud Assyrios, si femina irr… |
| 0131 | verses[13].latin | Cui Judith respondit : Quia ego sum, ut contradicam Domino meo ? | Cui Judith respondit : Quæ ego sum, ut contradicam Domino meo ? |
| 0133 | verses[20].latin | …s est Holofernes ad eam, bibitque vinum nimis, quantum numquam biberat in vita s… | …s est Holofernes ad eam, bibitque vinum multum nimis, quantum numquam biberat in vita s… |
| 0134 | commentary[2].french_commentary | 1°. Le Grec explique tout ceci plus distinct… | Le Grec explique tout ceci plus distinct… |
| 0134 | commentary[2].latin_quote | DIXIT PUELLE SUÆ UT STARET FORIS. | DIXIT PUELLÆ SUÆ UT STARET FORIS. |
| 0135 | commentary[2].french_commentary | …ourtant qu'elle ne pria que de cœur. ^{(c)} | …ourtant qu'elle ne pria que de cœur. ^{(b)} |
| 0135 | commentary[3].french_commentary | Le Grec porte : ^{(b)} _La règle du lit_ ; mais c'est une fa… | Le Grec porte : ^{(c)} _La règle du lit_ ; mais c'est une fa… |
| 0135 | verses[7].latin | … erigas : et hoc, quod credens per te poße fieri cogitavi, perficiam. | … erigas : et hoc, quod credens per te posse fieri cogitavi, perficiam. |
| 0135 | verses[8].latin | Et cum hæc dixißet, acceßit ad columnam, quæ erat ad caput lectul… | Et cum hæc dixisset, accessit ad columnam, quæ erat ad caput lectul… |
| 0135 | verses[9].latin | Cúmque evaginaßet illum, apprehendit comam capitis ejus… | Cúmque evaginasset illum, apprehendit comam capitis ejus… |
| 0136 | footnotes[(a)].text | …᾿ ὧν ὁ τελαμὼν ἐξῆπτο. Voyez le Trésor d’Henri Estienne et Serarius sur ce passag… | …᾿ ὧν ὁ τελαμὼν ἐξῆπτο. Voyez le Trésor d'Henri Estienne et Serarius sur ce passag… |
| 0136 | verses[11].french | … donna à sa servante la tête d'Holofernes, lui commandant de la mettre dans son s… | … donna à sa servante la tête d'Holoferne, lui commandant de la mettre dans son s… |
| 0137 | commentary[1].verse_ref | 14 | 14 |
| 0137 | commentary[2].verse_ref | 20 | 20 |
| 0137 | verses[19].latin | …um, et ecce conopeum illius, in quo recubabat in ebrietate sua, ubi per manum femi… | …um, et ecce conopeum illius, in quo recumbebat in ebrietate sua, ubi per manum femi… |
| 0138 | commentary[1].verse_ref | 20 | 20 |
| 0138 | commentary[2].verse_ref | 27 | 27 |
| 0138 | verses[21].french | Rendez-lui toutes vos actions de grâces, parce qu'il est… | Rendez-lui tous vos actions de grâces, parce qu'il est… |
| 0138 | verses[28].latin | … et tibi interitum minabatur, dicens : Cum captus fuerit populus Israël, gladio p… | … et tibi interitum minabatur, dicens : Cùm captus fuerit populus Israël, gladio p… |
| 0139 | commentary[1].french_commentary | …tête un Capitaine, et faites une sortie_ ; | …tête un Capitaine, et faites une sortie_, |
| 0140 | commentary[4].french_commentary | … ; ou il s'était imaginé que le Seigneur le Dieu d'Israël était de ces Divinités… | … ; ou il s'était imaginé que le Seigneur, le Dieu d'Israël était de ces Divinités… |
| 0143 | verses[10].latin | Nullus enim audebat cubiculum viriùs Assyriorum pulsando, aut intrando aper… | Nullus enim audebat cubiculum virtutis Assyriorum pulsando, aut intrando aper… |
| 0143 | verses[9].french | 9 Ceux qui étaient dans la tente vinrent à la porte de sa chambre ; et ils tâchaient, en y faisant quelque bruit, d'interrompre son sommeil, afin qu'Holophernes fût plutôt éveillé par ce bruit co… | Ceux qui étaient dans la tente vinrent à la porte de sa chambre ; et ils tâchaient, en y faisant quelque bruit, d'interrompre son sommeil, afin qu'Holofernes fût plutôt éveillé par ce bruit co… |
| 0145 | footnotes[(a)].text | …ιθέντες, au lieu de ἐκχυθέντες, parce qu’il traduit ; _inclinato capite_, comme s’il avait traduit sur le Grec, et non sur le Caldéen. | …ιθέντες, au lieu de ἐκχυθέντες, parce qu'il traduit ; _inclinato capite_, comme s'il avait traduit sur le Grec, et non sur le Chaldéen. |
| 0146 | commentary[2].french_commentary | …thomaste_, apparemment _Betsamés_, _Cobai_, ou _Cocab_, et _Chola_. Quelques Exemplaires ajoutent _Bébai_. Ces lieux nous sont inconnus, et le S… | …thomaste_, apparemment _Betsamés_, _Cobaï_, ou _Cocab_, et _Chola_. Quelques Exemplaires ajoutent _Bébaï_. Ces lieux nous sont inconnus, et le S… |
| 0148 | commentary[1].verse_ref | 11 | 11 |
| 0148 | commentary[2].french_commentary | Le Grec paraît plus incroyable.^{(b)} _Tout le peuple pilla le camp pen… | Le Grec paraît plus incroyable : ^{(b)} _Tout le peuple pilla le camp pen… |
| 0148 | commentary[2].verse_ref | 13 | 13 |
| 0148 | commentary[3].verse_ref | 14 | 14 |
| 0148 | verses[13].french | Trente jours suffisent à peine au peuple d'Israël, pour rec… | Trente jours suffirent à peine au peuple d'Israël, pour rec… |
| 0150 | footnotes[(e)].text | …ire naturelle, livre 15, chapitre 4. Olea honorem Romana majestas magnum tribuit,… | …ire naturelle, livre 15, chapitre 4. Oleæ honorem Romana majestas magnum tribuit,… |
| 0152 | commentary[1].verse_ref | 3 | 3 |
| 0152 | commentary[2].verse_ref | 4 | 4 |
| 0152 | commentary[3].verse_ref | 5 | 5 |
| 0152 | footnotes[(g)].text | … 41:25 ; Jérémie 1:13-15 ; 3:12 ; 3:18, passim ; Ézéchiel 1:4 ; 8:3 etc. | … 41:25 ; Jérémie 1:13-15 ; 3:12 ; 3:18, et passim ; Ézéchiel 1:4 ; 8:3 etc. |
| 0156 | commentary[1].french_commentary | …èrent jusque près du camp d'Holofernes. ils jetèrent quelques cris mais l'épouvante les ayant pris, ils re… | …èrent jusque près du camp d'Holofernes. Ils jetèrent quelques cris : mais l'épouvante les ayant pris, ils re… |
| 0158 | commentary[3].french_commentary | …é, et vivant, était réellement brûlé de sa | …é, et vivant, était réellement brûlé de la |
| 0160 | commentary[1].verse_ref | 23 | 23 |
| 0160 | commentary[2].verse_ref | 24 | 24 |
| 0160 | commentary[3].french_commentary | …anase, ^{(a)} dit qu'étant retournée à Bethulie, elle continua dans ses exercices… | …anase, ^{(a)} dit qu'étant retournée à Béthulie, elle continua dans ses exercices… |
| 0160 | commentary[3].verse_ref | 26 | 26 |
| 0160 | commentary[4].verse_ref | 27 | 27 |
| 0160 | commentary[5].verse_ref | 28 | 28 |
| 0160 | verses[26].french | … connut point d'homme, tout le reste de la vie. | … connut point d'homme, tout le reste de sa vie. |
| 0160 | verses[26].latin | Erat enim virtuti castitas adjuncta, ita ut non … | Erat etiam virtuti castitas adjuncta, ita ut non … |
| 0161 | commentary[1].verse_ref | 28 | 28 |
| 0161 | commentary[2].verse_ref | 28 | 28 |
| 0161 | commentary[3].verse_ref | 29 | 29 |
| 0161 | commentary[4].verse_ref | 30 | 30 |
| 0161 | verses[29].latin | Luxitque illum omnis populus diebus septem. | Luxitque illam omnis populus diebus septem. |
| 0162 | commentary[1].verse_ref | 30 | 30 |
| 0162 | commentary[2].french_commentary | …driers des Juifs. ^{(b)} Léon de Modène (^{(c)}) dit pourtant qu'il y en a qui croient qu'on célébrait la fête de la victoire de Judith, le jour de la Dédicace, ou du renouvellement du Temple par Judas Machabée, le vingt-cinq de Casleu ; et dans quelques Rituels Hébreux, ^{(d)} on lit pour ce jour-là une hymne, où il est fait mention de la victoire remportée par Judith sur Holofernes. Saint Thomas, (^{(e)}) ou l'Auteur du Commentaire sur les Mach… | …driers des Juifs. ^{(b)} Léon de Modène ^{(c)} dit pourtant qu'il y en a qui croient qu'on célébrait la fête de la victoire de Judith, le jour de la Dédicace, ou du renouvellement du Temple par Judas Machabée, le vingt-cinq de Casleu ; et dans quelques Rituels Hébreux, ^{(d)} on lit pour ce jour-là une hymne, où il est fait mention de la victoire remportée par Judith sur Holofernes. Saint Thomas, ^{(e)} ou l'Auteur du Commentaire sur les Mach… |
| 0162 | commentary[2].verse_ref | 31 | 31 |
| 0162 | footnotes[(a)].text | Ainsi l’entend l’auteur de la Chronologie biblique, dans … | Ainsi l'entend l'auteur de la Chronologie biblique, dans … |
| 0164 | commentary[1].french_commentary | …'oubli, et le non-usage. Du temps de Joseph, on célébrait encore la fête de la vict… | …'oubli, et le non-usage. Du temps de Josèphe, on célébrait encore la fête de la vict… |
| 0164 | commentary[1].verse_ref | 31 | 31 |

## de318982c judith: correct the calls for Simon and Luke on page 74, keeping printed note order

1 fields.

| page | field | before | after |
|---|---|---|---|
| 0074 | commentary[1].french_commentary | … au grand-Prêtre Simon cette prière :^{(b)} _Que les méchants ne puissent pas se glorifier, en disant : Nous avons foulé aux pieds le Temple saint, de même qu'on foule aux pieds les lieux profanes_. Et le Sauveur prédisant la prise de Jérusalem par les Romains,^{(c)} dit que _Jérusalem sera foulée aux pi… | … au grand-Prêtre Simon cette prière :^{(c)} _Que les méchants ne puissent pas se glorifier, en disant : Nous avons foulé aux pieds le Temple saint, de même qu'on foule aux pieds les lieux profanes_. Et le Sauveur prédisant la prise de Jérusalem par les Romains,^{(b)} dit que _Jérusalem sera foulée aux pi… |

## 3f54282d2 judith: resolve disputed readings, citations and comments across page turns

43 fields.

| page | field | before | after |
|---|---|---|---|
| 0038 | commentary[3].french_commentary | …cinquante coudées de Roi, ^{(c)} et hautes de deux cents coudées. ^{(d)} Ctésias … | …cinquante coudées de Roi, ^{(c)} et hauts de deux cents coudées. ^{(d)} Ctésias … |
| 0039 | commentary[3].verse_ref | 2 | 3 |
| 0044 | verses[12].annotations | None | An du M. 3347. |
| 0045 | commentary[1].french_commentary | …ême dans les meilleurs Auteurs Latins ; An du m. 3347. ^{(a)} et dans l'Écriture, on l'emploie … | …ême dans les meilleurs Auteurs Latins ; ^{(a)} et dans l'Écriture, on l'emploie … |
| 0059 | commentary[1].french_commentary | …agnes qui séparent la Judée de l'Idumée. L'Apamée, dont il parle ici, est la petite Province de ce nom, dans la Syrie, dont la Capitale était Apamée, sur l'Oronte. Ptolémée parle de l'Apamène, où il met les villes de Nazabe, de Telmisse, et d'Émèse. La Mésopotamie en cet endroit, est apparemment le pays d'entre l'Oronte, et l'Éleuthère. Cette description du voyage d'Holofernes, paraît fort difficile à concilier avec ce qui précède ; car quand on le prendrait pour une récapitulation des conquêtes, et des courses d'Holofernes, il est visible qu'étant venu camper à Esdrélon, près de Dothaïm, et des montagnes d'Éphraïm, il n'a pu en même temps aller dans l'Idumée, et dans le canton de Gabaa, ce dernier étant au septentrion de Jérusalem, et assez près des montagnes d'Éphraïm, et l'Idumée étant au midi de la Judée, bien loin de là. Je voudrais donc lire _Rama_, au lieu de l'Idumée ; et alors tout s'accorderait aisément. De Dothaïm, Holofernes s'avança vers la Judée, et alla se poster à _Rama_, située sur le chemin des terres de Juda, et dans les montagnes dont on a parlé ; et de là il vint dans le canton de Gabaa, sur la même route. Mais, dira-t-on, comment faire _Rama_ de l'_Idumée ?_ Ces deux mots, et ces deux choses sont si différentes ? En Chaldéen, et en Hébreu, la différence est très peu sensible. Il y a dans les Livres des Rois ^{(a)} des exemples, où les Copistes ont mis _Edom_, pour _Aram_. _Aram_, et _Rama_, sont très semblables. Les lettres _Daleth_, et _Resch_, se confondent dans un grand nombre de noms propres Hébreux. On lit presque indifféremment _Adarezer_, ou _Adad-ezer_. | …agnes qui séparent la Judée de l'Idumée. |
| 0059 | commentary[1].french_translation | Ayant donc parcouru la Syrie de Sobal, toute l'Apamée, et toute la Mésopotamie, il vint au pays d'Idumée, dans la terre de Gabaa. | None |
| 0059 | commentary[1].latin_quote | PERTRANSIENS SYRIAM SOBAL, ET OMNEM APAMEAM, OMNEMQUE MESOPOTAMIAM, VENIT AD IDUMÆOS, IN TERRAM GABAA. | None |
| 0059 | commentary[1].verse_ref | 14 | 13 |
| 0059 | commentary[2].chapter |  | 3 |
| 0059 | commentary[2].commentary_id |  | 2 |
| 0059 | commentary[2].french_commentary |  | L'Apamée, dont il parle ici, est la petite Province de ce nom, dans la Syrie, dont la Capitale était Apamée, sur l'Oronte. Ptolémée parle de l'Apamène, où il met les villes de Nazabe, de Telmisse, et d'Émèse. La Mésopotamie en cet endroit, est apparemment le pays d'entre l'Oronte, et l'Éleuthère. Cette description du voyage d'Holofernes, paraît fort difficile à concilier avec ce qui précède ; car quand on le prendrait pour une récapitulation des conquêtes, et des courses d'Holofernes, il est visible qu'étant venu camper à Esdrélon, près de Dothaïm, et des montagnes d'Éphraïm, il n'a pu en même temps aller dans l'Idumée, et dans le canton de Gabaa, ce dernier étant au septentrion de Jérusalem, et assez près des montagnes d'Éphraïm, et l'Idumée étant au midi de la Judée, bien loin de là. Je voudrais donc lire _Rama_, au lieu de l'Idumée ; et alors tout s'accorderait aisément. De Dothaïm, Holofernes s'avança vers la Judée, et alla se poster à _Rama_, située sur le chemin des terres de Juda, et dans les montagnes dont on a parlé ; et de là il vint dans le canton de Gabaa, sur la même route. Mais, dira-t-on, comment faire _Rama_ de l'_Idumée ?_ Ces deux mots, et ces deux choses sont si différentes ? En Chaldéen, et en Hébreu, la différence est très peu sensible. Il y a dans les Livres des Rois ^{(a)} des exemples, où les Copistes ont mis _Edom_, pour _Aram_. _Aram_, et _Rama_, sont très semblables. Les lettres _Daleth_, et _Resch_, se confondent dans un grand nombre de noms propres Hébreux. On lit presque indifféremment _Adarezer_, ou _Adad-ezer_. |
| 0059 | commentary[2].french_translation |  | Ayant donc parcouru la Syrie de Sobal, toute l'Apamée, et toute la Mésopotamie, il vint au pays d'Idumée, dans la terre de Gabaa. |
| 0059 | commentary[2].latin_quote |  | PERTRANSIENS SYRIAM SOBAL, ET OMNEM APAMEAM, OMNEMQUE MESOPOTAMIAM, VENIT AD IDUMÆOS, IN TERRAM GABAA. |
| 0059 | commentary[2].verse_ref |  | 14 |
| 0077 | commentary[1].french_commentary | …ur avoir adoré le Roi de Perse. ^{(e)} Cimon l'Athénien ne put rien faire avec Artaxercès, parce qu'il ne put se résoudre à se … | …ur avoir adoré le Roi de Perse. ^{(e)} Conon l'Athénien ne put rien faire avec Artaxerxès, parce qu'il ne put se résoudre à se … |
| 0077 | footnotes[(f)].tags[0] | fathers | classical |
| 0077 | footnotes[(h)].text | Martial, Épigrammes, livre 10, 62. | Martial, Épigrammes, livre 10, 72. |
| 0080 | footnotes[(d)].text | Judith 3:10. | Voyez le commentaire sur Judith 3:13. |
| 0114 | commentary[2].french_commentary | C'est ce qu'Ovide appelle _Colligere inc… | Elle les peigna, et les mit en différentes tresses. C'est ce qu'Ovide appelle _Colligere inc… |
| 0114 | commentary[2].french_translation | Elle sépara ses cheveux. Elle les peigna, et les mit en différentes tresses. | Elle sépara ses cheveux. |
| 0117 | footnotes[(c)].text | … in morem laterum figurantes, ut diu illasa permaneant, calcant atque compingunt. | … in morem laterum figurantes, ut diu illæsæ permaneant, calcant atque compingunt. |
| 0128 | footnotes[(a)].text | 2 Machabées 6:21-23. | 2 Machabées 6:21-24. |
| 0132 | footnotes[(b)].text | Homère, Iliade, chant Ι. … Στορεσὰν λέχος ὡς ἐκέλευε, Κώεά τε ῥ… | Homère, Iliade, chant 9. … Στορεσὰν λέχος ὡς ἐκέλευε, Κώεά τε ῥ… |
| 0138 | verses[21].annotations | An dum. 3348. | An du M. 3348. |
| 0149 | commentary[1].french_commentary | …n donna aux femmes qui étaient avec elles. Elle se couronna d'une branche d'olivi… | …n donna aux femmes qui étaient avec elle. Elle se couronna d'une branche d'olivi… |
| 0154 | footnotes[(c)].text | Εἰς ὕψος τῶν ποιούντων ἐν Ἰσραήλ. La Vulgate lit, Exulta… | Εἰς ὕψος τῶν πονούντων ἐν Ἰσραήλ. La Vulgate lit, Exulta… |
| 0156 | commentary[1].french_commentary | …pirent de rage de voir une telle audace. Le Grec est assez différent. Il ne parle point des Assyriens : ^{(b)} _Alors mon pauvre peuple a commencé à crier ; mes faibles citoyens ont été troublés ; ils ont élevé leurs voix, et s'en sont retournés._ Elle veut marquer apparemment ce qui se passa lors de la première sortie de ceux de Béthulie. Ils s'avancèrent jusque près du camp d'Holofernes. Ils jetèrent quelques cris : mais l'épouvante les ayant pris, ils revinrent à la ville, et n'osèrent plus attaquer l'ennemi, jusqu'à ce qu'ils lui virent prendre la fuite. Le Syriaque l'explique en un autre sens : _Alors cette armée consternée a commencé à crier : ils ont jeté des cris, mes faibles ennemis ; ils sont tombés par terre ; ils ont élevé leurs voix ; ils ont été froissés._ Cela ne peut s'entendre que des ennemis. Elle les appelle ses faibles, ses consternés, ses abattus, par une espèce de compassion méprisante. On peut fort bien donner ce sens au Grec, et je ne doute pas que ce ne soit la vraie explication du passage. | …pirent de rage de voir une telle audace. |
| 0156 | commentary[1].french_translation | Alors le camp des Assyriens a été rempli d'hurlements, quand mes pauvres citoyens ont commencé à paraître. | None |
| 0156 | commentary[1].latin_quote | TUNC ULULAVERUNT CASTRA ASSYRIORUM, QUANDO APPARUERUNT HUMILES MEI. | None |
| 0156 | commentary[1].verse_ref | 13 | 12 |
| 0156 | commentary[2].french_commentary | Des enfants encore tendres, encore jeunes. Ils n'ont fait aucune résistance ; des enfants les auraient percés. Le Syriaque est assez singulier : _Ils les ont percés, comme si c'eussent été des jeunes filles._ Ils se sont laissés mettre à mort sans combat. | Le Grec est assez différent. Il ne parle point des Assyriens : ^{(b)} _Alors mon pauvre peuple a commencé à crier ; mes faibles citoyens ont été troublés ; ils ont élevé leurs voix, et s'en sont retournés._ Elle veut marquer apparemment ce qui se passa lors de la première sortie de ceux de Béthulie. Ils s'avancèrent jusque près du camp d'Holofernes. Ils jetèrent quelques cris : mais l'épouvante les ayant pris, ils revinrent à la ville, et n'osèrent plus attaquer l'ennemi, jusqu'à ce qu'ils lui virent prendre la fuite. Le Syriaque l'explique en un autre sens : _Alors cette armée consternée a commencé à crier : ils ont jeté des cris, mes faibles ennemis ; ils sont tombés par terre ; ils ont élevé leurs voix ; ils ont été froissés._ Cela ne peut s'entendre que des ennemis. Elle les appelle ses faibles, ses consternés, ses abattus, par une espèce de compassion méprisante. On peut fort bien donner ce sens au Grec, et je ne doute pas que ce ne soit la vraie explication du passage. |
| 0156 | commentary[2].french_translation | Les enfants des jeunes femmes les ont percés de coups. | Alors le camp des Assyriens a été rempli d'hurlements, quand mes pauvres citoyens ont commencé à paraître. |
| 0156 | commentary[2].latin_quote | FILII PUELLARUM COMPUNXERUNT EOS. | TUNC ULULAVERUNT CASTRA ASSYRIORUM, QUANDO APPARUERUNT HUMILES MEI. |
| 0156 | commentary[2].verse_ref | 14 | 13 |
| 0156 | commentary[3].french_commentary | J'aimerais mieux suivre le Syriaque : _ils les ont tués comme des esclaves fugitifs._ Le Grec, et la Vulgate se peuvent très naturellement prendre en ce sens. Des esclaves surpris dans | Des enfants encore tendres, encore jeunes. Ils n'ont fait aucune résistance ; des enfants les auraient percés. Le Syriaque est assez singulier : _Ils les ont percés, comme si c'eussent été des jeunes filles._ Ils se sont laissés mettre à mort sans combat. |
| 0156 | commentary[3].french_translation | Ils les ont tués comme de petits garçons qui s'enfuient. | Les enfants des jeunes femmes les ont percés de coups. |
| 0156 | commentary[3].latin_quote | SICUT PUEROS FUGIENTES OCCIDERUNT EOS. | FILII PUELLARUM COMPUNXERUNT EOS. |
| 0156 | commentary[4].chapter |  | 16 |
| 0156 | commentary[4].commentary_id |  | 4 |
| 0156 | commentary[4].french_commentary |  | J'aimerais mieux suivre le Syriaque : _ils les ont tués comme des esclaves fugitifs._ Le Grec, et la Vulgate se peuvent très naturellement prendre en ce sens. Des esclaves surpris dans |
| 0156 | commentary[4].french_translation |  | Ils les ont tués comme de petits garçons qui s'enfuient. |
| 0156 | commentary[4].latin_quote |  | SICUT PUEROS FUGIENTES OCCIDERUNT EOS. |
| 0156 | commentary[4].verse_ref |  | 14 |

## 2b1143f2d judith: record the first five chat review decisions

3 fields.

| page | field | before | after |
|---|---|---|---|
| 0036 | footnotes[(e)].text | …τουτοῖσι ἐπεθήκατο, καὶ πρώτους Μήδων ὑπεικόους ἐποίησε. Μετὰ δὲ ἔχων δύο ταῦτα ἔθ… | …τουτοῖσι ἐπεθήκατο, καὶ πρώτους Μήδων ὑπηκόους ἐποίησε. Μετὰ δὲ ἔχων δύο ταῦτα ἔθ… |
| 0044 | footnotes[(e)].text | Homère, Iliade, chant 1. | Homère, Iliade, chant 4. |
| 0047 | footnotes[(e)].text | …στόματος αὐτοῦ ; καὶ αὐτοὶ ἔκριναν ὀλοθροῦσαι πᾶσαν σάρκα, οἱ οὐκ ἐκολούθησαν τῷ … | …στόματος αὐτοῦ ; καὶ αὐτοὶ ἔκριναν ὀλοθρεῦσαι πᾶσαν σάρκα, οἱ οὐκ ἐκολούθησαν τῷ … |

## 03614e149 judith: record two more chat review decisions

2 fields.

| page | field | before | after |
|---|---|---|---|
| 0055 | footnotes[(e)].text | Ptolémée, livre 5. Σαμουλίς. | Ptolémée, livre 5. Σαμυλίς. |
| 0057 | footnotes[(c)].text | Καὶ ἐδέξαντο ἀυτὸν μετὰ στεφάνων, καὶ χορῶν, καὶ τυμπάν… | Καὶ ἐδέξαντο αὐτὸν μετὰ στεφάνων, καὶ χορῶν, καὶ τυμπάν… |

## 0c2a14d2d judith: record two more chat review decisions

1 field.

| page | field | before | after |
|---|---|---|---|
| 0073 | footnotes[(c)].text | …ucydide, livre 3. ὕστερον δὲ καθελόντες ἀυτὴν ἐς ἔδαφος πᾶσαν ἐκ τῶν θεμελίων. Solo tenùs. Plutarque. Ἐξανδραποδισάμενος τὴν πόλιν εἰς ἔδαφος κατέβαλε. Eschine, Contre Ctésiphon. Hésychius. Voyez le Trésor de la langue grecque d’Henri Estienne. Josèphe, Antiquités juda… | …ucydide, livre 3. ὕστερον δὲ καθελόντες αὐτὴν ἐς ἔδαφος πᾶσαν ἐκ τῶν θεμελίων. Solo tenùs. Plutarque. Ἐξανδραποδισάμενος τὴν πόλιν εἰς ἔδαφος κατέβαλε. Eschine, Contre Ctésiphon. Hésychius. Voyez le Trésor de la langue grecque d'Henri Estienne. Josèphe, Antiquités juda… |

## ec391b353 judith: remove a stray stop in a Greek note from chat review

1 field.

| page | field | before | after |
|---|---|---|---|
| 0096 | footnotes[(a)].text | Ἐποίησεν ἑαυτῇ σκηνὴν ἐπὶ δώματος. τοῦ οἴκου αὐτῆς. Ancienne version : Fec… | Ἐποίησεν ἑαυτῇ σκηνὴν ἐπὶ δώματος τοῦ οἴκου αὐτῆς. Ancienne version : Fec… |

## 8ac7d9aec judith: correct a Greek breathing from chat review

1 field.

| page | field | before | after |
|---|---|---|---|
| 0096 | footnotes[(f)].text | …ὶ νουμηνιῶν, καὶ ἑορτῶν, καὶ Χαρμοσύνων ὄικου Ἰσραὴλ. | …ὶ νουμηνιῶν, καὶ ἑορτῶν, καὶ Χαρμοσύνων οἴκου Ἰσραὴλ. |

## 2357ed03c judith: use correct Greek for ten printer slips, per review instruction

14 fields.

| page | field | before | after |
|---|---|---|---|
| 0103 | footnotes[(a)].text | … καὶ ἡμᾶς οὐκ ἐξεδίκησε, ἀλλ᾽ εἰς νουθέτεσιν μαστιγοῖ Κύριος τοὺς ἐγγίζοντας αὐτῷ… | … καὶ ἡμᾶς οὐκ ἐξεδίκησε, ἀλλ᾽ εἰς νουθέτησιν μαστιγοῖ Κύριος τοὺς ἐγγίζοντας αὐτῷ… |
| 0105 | commentary[1].verse_ref | 32 | 32 |
| 0105 | footnotes[(d)].text | Exode 2:5. Αἱ Ἅβραι ἀυτῆς παρεπορεύοντο παρὰ τὸν ποταμὸν. | Exode 2:5. Αἱ Ἅβραι αὐτῆς παρεπορεύοντο παρὰ τὸν ποταμὸν. |
| 0117 | footnotes[(a)].text | Ἀσκοπυτίνην ὄινου. | Ἀσκοπυτίνην οἴνου. |
| 0124 | footnotes[(b)].text | Ἐβουλεύσαντο ἐπιβαλλεῖν τοῖς κτήνεσι αὐτῶν, καὶ πάντα ὅσα διεστείλατο αὐτοῖς ὁ Θεὸς ἐν τοῖς νομοῖς αὐτοῦ μὴ φαγεῖν, διέγνωσαν δαπανῆσαι. | Ἐβουλεύσαντο ἐπιβαλεῖν τοῖς κτήνεσι αὐτῶν, καὶ πάντα ὅσα διεστείλατο αὐτοῖς ὁ Θεὸς ἐν τοῖς νόμοις αὐτοῦ μὴ φαγεῖν, διέγνωσαν δαπανῆσαι. |
| 0127 | commentary[1].verse_ref | 1 | 1 |
| 0127 | commentary[2].verse_ref | 2 | 2 |
| 0127 | footnotes[(a)].text | …αὶ συνέταξε καταστρῶσαι ἀυτῇ, ἀπὸ τῶν ὀψόποιημάτων ἀυτοῦ, καὶ τοῦ ὄινου ἀυτοῦ πίν… | …αὶ συνέταξε καταστρῶσαι ἀυτῇ, ἀπὸ τῶν ὀψοποιημάτων ἀυτοῦ, καὶ τοῦ ὄινου ἀυτοῦ πίν… |
| 0130 | footnotes[(a)].text | …ais au verset 11 il parle autrement : Οὐκ ὁμιλήσαντες αὐτῇ. | …ais au verset 11 il parle autrement : Οὐχ ὁμιλήσαντες αὐτῇ. |
| 0131 | footnotes[(d)].text | … διατελοῦσι λύχνων καιομένων. Χρῆται δὲ ἀυταῖς, καὶ πολλάκις ὁ Βασιλεὺς, etc. | … διατελοῦσι λύχνων καιομένων. Χρῆται δὲ αὐταῖς, καὶ πολλάκις ὁ Βασιλεὺς, etc. |
| 0132 | footnotes[(a)].text | …ὴν καθημερινὴν δίαιταν ἀυτῆς, ἐις τὸ ἐσθεῖν κατακλινομένην ἐπ᾽ ἀυτῶν. | …ὴν καθημερινὴν δίαιταν ἀυτῆς, ἐις τὸ ἐσθίειν κατακλινομένην ἐπ᾽ ἀυτῶν. |
| 0151 | commentary[1].verse_ref | 1 | 1 |
| 0151 | commentary[2].verse_ref | 2 | 2 |
| 0151 | footnotes[(a)].text | …ολόγησιν ταύτην ἐν παντὶ Ἰσραὴλ, καὶ ὑπειφώνει πᾶς ὁ λαὸς τὴν αἴνεσιν ταύτην. | …ολόγησιν ταύτην ἐν παντὶ Ἰσραὴλ, καὶ ὑπεφώνει πᾶς ὁ λαὸς τὴν αἴνεσιν ταύτην. |

## 6f06bd4ce judith: move misplaced Greek breathings to the second vowel

3 fields.

| page | field | before | after |
|---|---|---|---|
| 0127 | footnotes[(a)].text | Οὖ ἐτίθετο τὰ ἀργυρώματα ἀυτοῦ, καὶ συνέταξε καταστρῶσαι ἀυτῇ, ἀπὸ τῶν ὀψοποιημάτων ἀυτοῦ, καὶ τοῦ ὄινου ἀυτοῦ πίνειν. Je pense qu'il faut lire : Καταστρῶσαι ἀυτὴν, καὶ δοῦναι ἀυτῇ, etc. | Οὖ ἐτίθετο τὰ ἀργυρώματα αὐτοῦ, καὶ συνέταξε καταστρῶσαι αὐτῇ, ἀπὸ τῶν ὀψοποιημάτων αὐτοῦ, καὶ τοῦ οἴνου αὐτοῦ πίνειν. Je pense qu'il faut lire : Καταστρῶσαι αὐτὴν, καὶ δοῦναι αὐτῇ, etc. |
| 0132 | footnotes[(a)].text | Ἔστρωσε ἀυτῇ κατέναντι Ὁλοφέρνου χαμαὶ τὰ κωδία, ἃ ἔλαβε παρὰ βαγώου, ἐις τὴν καθημερινὴν δίαιταν ἀυτῆς, ἐις τὸ ἐσθίειν κατακλινομένην ἐπ᾽ ἀυτῶν. | Ἔστρωσε αὐτῇ κατέναντι Ὁλοφέρνου χαμαὶ τὰ κωδία, ἃ ἔλαβε παρὰ βαγώου, εἰς τὴν καθημερινὴν δίαιταν αὐτῆς, εἰς τὸ ἐσθίειν κατακλινομένην ἐπ᾽ αὐτῶν. |
| 0134 | footnotes[(a)].text | …αὶ Ὁλοφέρνης προπεπτωκὼς ἐπὶ τὴν κλίνην ἀυτοῦ, ἦν γὰρ περικεχυμένος ἀυτῷ ὁ οἶνος. | …αὶ Ὁλοφέρνης προπεπτωκὼς ἐπὶ τὴν κλίνην αὐτοῦ, ἦν γὰρ περικεχυμένος αὐτῷ ὁ οἶνος. |

## b390a3866 judith: join a line break from chat review

1 field.

| page | field | before | after |
|---|---|---|---|
| 0139 | commentary[1].french_commentary | …obliger à aller à la tente d'Holopherne. Lorsqu'ils le verront mort, ne doutez pa… | …obliger à aller à la tente d'Holopherne. Lorsqu'ils le verront mort, ne doutez pa… |

## c62c31257 judith: correct the 2 Kings reference on page 154 from chat review

1 field.

| page | field | before | after |
|---|---|---|---|
| 0154 | footnotes[(b)].text | 2 Rois 23:13. Ἐν τῇ κοιλάδι τῶν τιτάνων. | 2 Rois 5:22. Ἐν τῇ κοιλάδι τῶν τιτάνων. |
