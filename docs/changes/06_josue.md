# 06_josue: changes made while closing the book

## Review and decisions (January 2027)

- Paired review applied to all 347 commentary pages (Sonnet and Opus; Codex readers on part of pages 80 to 175). The intro was read separately in step 7.
- All open cards settled from the print, the Vulgate or the sense. Plain slips of the print are listed in `data/06_josue/errata.json`.
- p. 217 (g): kept "livre 5, chapitre 22". The print seems to read "l. 1. c. XI", but Josephus names Ecdippe in book 5.
- p. 228: kept Wisdom 12:11.
- Ten random pages (65, 83, 106, 139, 198, 305, 313, 358, 365, 404) read against the scans: no error found.

## 1d415ef7b Bring Joshua page files to the schema and fill the empty Hebrew note on p. 100

253 fields.

| page | field | before | after |
|---|---|---|---|
| 0066 | commentary[1].verse_ref | 1 | 1 |
| 0067 | commentary[1].verse_ref | 1 | 1 |
| 0067 | commentary[2].verse_ref | 2 | 2 |
| 0068 | commentary[1].verse_ref | 2 | 2 |
| 0068 | commentary[2].verse_ref | 3 | 3 |
| 0069 | commentary[1].verse_ref | 4 | 4 |
| 0070 | commentary[1].verse_ref | 4 | 4 |
| 0070 | commentary[2].verse_ref | 4 | 4 |
| 0070 | commentary[3].verse_ref | 4 | 4 |
| 0070 | commentary[4].verse_ref | 5 | 5 |
| 0074 | commentary[1].verse_ref | 11 | 11 |
| 0074 | commentary[2].verse_ref | 11 | 11 |
| 0074 | commentary[3].verse_ref | 13 | 13 |
| 0074 | commentary[4].verse_ref | 14 | 14 |
| 0076 | commentary[1].verse_ref | 15 | 15 |
| 0076 | commentary[2].verse_ref | 17 | 17 |
| 0076 | commentary[3].verse_ref | 18 | 18 |
| 0077 | commentary[1].verse_ref | 1 | 1 |
| 0077 | commentary[2].verse_ref | 1 | 1 |
| 0077 | commentary[3].verse_ref | 1 | 1 |
| 0078 | commentary[1].verse_ref | 1 | 1 |
| 0078 | commentary[2].verse_ref | 1 | 1 |
| 0078 | commentary[3].verse_ref | 1 | 1 |
| 0079 | commentary[1].verse_ref | 1 | 1 |
| 0085 | commentary[1].verse_ref | 5 | 5 |
| 0086 | commentary[1].verse_ref | 5 | 5 |
| 0087 | commentary[1].verse_ref | 5 | 5 |
| 0088 | commentary[1].verse_ref | 5 | 5 |
| 0091 | commentary[1].verse_ref | 12 | 12 |
| 0091 | commentary[2].verse_ref | 14 | 14 |
| 0091 | commentary[3].verse_ref | 14 | 14 |
| 0093 | commentary[1].verse_ref | 18 | 18 |
| 0093 | commentary[2].verse_ref | 21 | 21 |
| 0093 | commentary[3].verse_ref | 22 | 22 |
| 0094 | commentary[1].verse_ref | 1 | 1 |
| 0094 | commentary[2].verse_ref | 1 | 1 |
| 0095 | commentary[1].verse_ref | 2 | 2 |
| 0095 | commentary[2].verse_ref | 3 | 3 |
| 0097 | commentary[1].verse_ref | 4 | 4 |
| 0097 | commentary[2].verse_ref | 4 | 4 |
| 0097 | commentary[3].verse_ref | 4 | 4 |
| 0099 | commentary[1].verse_ref | 6 | 6 |
| 0099 | commentary[2].verse_ref | 7 | 7 |
| 0099 | commentary[3].verse_ref | 8 | 8 |
| 0100 | footnotes[(b)].tags[0] |  | hebrew |
| 0100 | footnotes[(b)].text |  | גשו הנה |
| 0101 | commentary[1].verse_ref | 10 | 10 |
| 0101 | commentary[2].verse_ref | 10 | 10 |
| 0104 | commentary[1].verse_ref | 15 | 15 |
| 0113 | commentary[1].verse_ref | 14 | 14 |
| 0113 | commentary[2].verse_ref | 15 | 15 |
| 0113 | commentary[3].verse_ref | 19 | 19 |
| 0113 | commentary[4].verse_ref | 19 | 19 |
| 0116 | commentary[1].verse_ref | 1 | 1 |
| 0116 | commentary[2].verse_ref | 1 | 1 |
| 0119 | commentary[1].verse_ref | 2 | 2 |
| 0120 | commentary[1].verse_ref | 2 | 2 |
| 0125 | commentary[1].verse_ref | 9 | 9 |
| 0125 | commentary[2].verse_ref | 9 | 9 |
| 0132 | commentary[1].verse_ref | 1 | 1 |
| 0132 | commentary[2].verse_ref | 2 | 2 |
| 0132 | commentary[3].verse_ref | 2 | 2 |
| 0133 | commentary[1].verse_ref | 2 | 2 |
| 0133 | commentary[2].verse_ref | 3 | 3 |
| 0133 | commentary[3].verse_ref | 4 | 4 |
| 0133 | commentary[4].verse_ref | 4 | 4 |
| 0134 | commentary[1].verse_ref | 4 | 4 |
| 0134 | commentary[2].verse_ref | 4 | 4 |
| 0134 | commentary[3].verse_ref | 5 | 5 |
| 0137 | commentary[1].verse_ref | 7 | 7 |
| 0137 | commentary[2].verse_ref | 9 | 9 |
| 0137 | commentary[3].verse_ref | 9 | 9 |
| 0138 | commentary[1].verse_ref | 11 | 11 |
| 0138 | commentary[2].verse_ref | 15 | 15 |
| 0140 | commentary[1].verse_ref | 17 | 17 |
| 0140 | commentary[2].verse_ref | 17 | 17 |
| 0140 | commentary[3].verse_ref | 18 | 18 |
| 0141 | commentary[1].verse_ref | 18 | 18 |
| 0141 | commentary[2].verse_ref | 19 | 19 |
| 0146 | commentary[1].verse_ref | 1 | 1 |
| 0147 | commentary[1].verse_ref | 1 | 1 |
| 0147 | commentary[2].verse_ref | 1 | 1 |
| 0147 | commentary[3].verse_ref | 1 | 1 |
| 0147 | commentary[4].verse_ref | 1 | 1 |
| 0149 | commentary[1].verse_ref | 2 | 2 |
| 0149 | commentary[2].verse_ref | 3 | 3 |
| 0152 | commentary[1].verse_ref | 7 | 7 |
| 0152 | commentary[2].verse_ref | 9 | 9 |
| 0152 | commentary[3].verse_ref | 9 | 9 |
| 0152 | commentary[4].verse_ref | 11 | 11 |
| 0155 | commentary[1].verse_ref | 14 | 14 |
| 0157 | commentary[1].verse_ref | 15 | 15 |
| 0157 | commentary[2].verse_ref | 19 | 19 |
| 0159 | commentary[1].latin_quote |  | None |
| 0160 | commentary[1].verse_ref | 24 | 24 |
| 0160 | commentary[2].verse_ref | 24 | 24 |
| 0162 | commentary[1].verse_ref | 25 | 25 |
| 0162 | commentary[2].verse_ref | 26 | 26 |
| 0163 | commentary[1].verse_ref | 1 | 1 |
| 0163 | commentary[2].verse_ref | 2 | 2 |
| 0164 | commentary[1].verse_ref | 2 | 2 |
| 0164 | commentary[2].verse_ref | 2 | 2 |
| 0165 | commentary[1].verse_ref | 2 | 2 |
| 0165 | commentary[2].verse_ref | 3 | 3 |
| 0168 | commentary[1].verse_ref | 11 | 11 |
| 0168 | commentary[2].verse_ref | 12 | 12 |
| 0169 | commentary[1].verse_ref | 13 | 13 |
| 0169 | commentary[2].verse_ref | 13 | 13 |
| 0169 | commentary[3].verse_ref | 14 | 14 |
| 0171 | commentary[1].verse_ref | 17 | 17 |
| 0177 | commentary[1].verse_ref | 30 | 30 |
| 0177 | commentary[2].verse_ref | 31 | 31 |
| 0177 | commentary[3].verse_ref | 31 | 31 |
| 0178 | commentary[1].verse_ref | 31 | 31 |
| 0180 | commentary[1].verse_ref | 32 | 32 |
| 0180 | commentary[2].verse_ref | 33 | 33 |
| 0180 | commentary[3].verse_ref | 34 | 34 |
| 0183 | commentary[1].verse_ref | 4 | 4 |
| 0183 | commentary[2].verse_ref | 4 | 4 |
| 0186 | commentary[1].verse_ref | 6 | 6 |
| 0186 | commentary[2].verse_ref | 7 | 7 |
| 0186 | commentary[3].verse_ref | 8 | 8 |
| 0186 | commentary[4].verse_ref | 9 | 9 |
| 0189 | commentary[1].verse_ref | 15 | 15 |
| 0191 | commentary[1].verse_ref | 15 | 15 |
| 0191 | commentary[2].verse_ref | 15 | 15 |
| 0191 | commentary[3].verse_ref | 16 | 16 |
| 0191 | commentary[4].verse_ref | 16 | 16 |
| 0193 | commentary[1].verse_ref | 18 | 18 |
| 0193 | commentary[2].verse_ref | 18 | 18 |
| 0193 | commentary[3].verse_ref | 21 | 21 |
| 0196 | commentary[1].verse_ref | 23 | 23 |
| 0196 | commentary[2].verse_ref | 25 | 25 |
| 0202 | commentary[1].verse_ref | 10 | 10 |
| 0202 | commentary[2].verse_ref | 10 | 10 |
| 0202 | commentary[3].verse_ref | 11 | 11 |
| 0202 | commentary[4].verse_ref | 12 | 12 |
| 0207 | commentary[1].verse_ref | 15 | 15 |
| 0207 | commentary[2].verse_ref | 16 | 16 |
| 0208 | commentary[1].verse_ref | 18 | 18 |
| 0208 | commentary[2].verse_ref | 21 | 21 |
| 0212 | commentary[1].verse_ref | 33 | 33 |
| 0212 | commentary[2].verse_ref | 37 | 37 |
| 0213 | commentary[1].verse_ref | 37 | 37 |
| 0213 | commentary[2].verse_ref | 38 | 38 |
| 0213 | commentary[3].verse_ref | 40 | 40 |
| 0219 | commentary[2].chapter |  | 11 |
| 0219 | commentary[2].commentary_id |  | 2 |
| 0219 | commentary[2].french_commentary |  | Les Cananéens de l'Orient, sont ceux qui habitaient le long du Jourdain au midi de la mer de Tibériade ; et les Cananéens du couchant sont les Phéniciens qui demeuraient le long de la mer Méditerranée, depuis Dor, en s'avançant au septentrion vers le Liban. |
| 0219 | commentary[2].french_translation |  | Les Cananéens d'orient et à l'occident. |
| 0219 | commentary[2].latin_quote |  | CANANÆUM QUOQUE AB ORIENTE ET OCCIDENTE. |
| 0219 | commentary[2].verse_ref |  | 3 |
| 0219 | commentary[3].chapter | 11 |  |
| 0219 | commentary[3].commentary_id | 3 |  |
| 0219 | commentary[3].french_commentary | Les Cananéens de l'Orient, sont ceux qui habitaient le long du Jourdain au midi de la mer de Tibériade ; et les Cananéens du couchant sont les Phéniciens qui demeuraient le long de la mer Méditerranée, depuis Dor, en s'avançant au septentrion vers le Liban. |  |
| 0219 | commentary[3].french_translation | Les Cananéens d'orient et à l'occident. |  |
| 0219 | commentary[3].latin_quote | CANANÆUM QUOQUE AB ORIENTE ET OCCIDENTE. |  |
| 0219 | commentary[3].verse_ref | 3 |  |
| 0219 | commentary[3].chapter |  | 11 |
| 0219 | commentary[3].commentary_id |  | 3 |
| 0219 | commentary[3].french_commentary |  | Le mont Hermon était à l'orient du Liban, et des sources du Jourdain. On lui donne divers noms dans l'Écriture ; par exemple, _Sanir, Syrion, Baal-Hermon_. Les Hévéens, dont on parle ici, étaient au pied de cette montagne, au-delà du Jourdain. La terre de _Maspha_ prenait son nom d'une ville, ou plutôt d'une montagne nommée _Maspha-Galaad_, ^{(b)} et qui était apparemment la demeure de Jephté Juge d'Israël. Il est parlé des hauteurs, ou de _Ramath-Masphé_, ou _Maspha_, dans un autre endroit de Josué : ^{(c)} elle était à la tribu de Gad. Je pense que cet endroit prit son nom de l'alliance que Laban et Jacob y firent ensemble. On trouve alors pour la première fois le nom de _Mizpha_, ^{(d)} qui signifie, une guérite, ou une hauteur où l'on place une sentinelle. |
| 0219 | commentary[3].french_translation |  | Les Hévéens qui habitaient au pied du mont Hermon, dans le pays de Maspha. |
| 0219 | commentary[3].latin_quote |  | HEVÆUM QUI HABITABAT AD RADICES HERMON, IN TERRA MASPHA. |
| 0219 | commentary[3].verse_ref |  | 3 |
| 0219 | commentary[4].chapter | 11 |  |
| 0219 | commentary[4].commentary_id | 4 |  |
| 0219 | commentary[4].french_commentary | Le mont Hermon était à l'orient du Liban, et des sources du Jourdain. On lui donne divers noms dans l'Écriture ; par exemple, _Sanir, Syrion, Baal-Hermon_. Les Hévéens, dont on parle ici, étaient au pied de cette montagne, au-delà du Jourdain. La terre de _Maspha_ prenait son nom d'une ville, ou plutôt d'une montagne nommée _Maspha-Galaad_, ^{(b)} et qui était apparemment la demeure de Jephté Juge d'Israël. Il est parlé des hauteurs, ou de _Ramath-Masphé_, ou _Maspha_, dans un autre endroit de Josué : ^{(c)} elle était à la tribu de Gad. Je pense que cet endroit prit son nom de l'alliance que Laban et Jacob y firent ensemble. On trouve alors pour la première fois le nom de _Mizpha_, ^{(d)} qui signifie, une guérite, ou une hauteur où l'on place une sentinelle. |  |
| 0219 | commentary[4].french_translation | Les Hévéens qui habitaient au pied du mont Hermon, dans le pays de Maspha. |  |
| 0219 | commentary[4].latin_quote | HEVÆUM QUI HABITABAT AD RADICES HERMON, IN TERRA MASPHA. |  |
| 0219 | commentary[4].verse_ref | 3 |  |
| 0219 | commentary[4].chapter |  | 11 |
| 0219 | commentary[4].commentary_id |  | 4 |
| 0219 | commentary[4].latin_quote |  | EGRESSI SUNT OMNES CUM TURMIS SUIS POPU- |
| 0219 | commentary[4].verse_ref |  | 4 |
| 0219 | commentary[5].chapter | 11 |  |
| 0219 | commentary[5].commentary_id | 5 |  |
| 0219 | commentary[5].latin_quote | EGRESSI SUNT OMNES CUM TURMIS SUIS POPU- |  |
| 0219 | commentary[5].verse_ref | 4 |  |
| 0220 | commentary[1].verse_ref | 4 | 4 |
| 0220 | commentary[2].verse_ref | 4 | 4 |
| 0220 | commentary[3].verse_ref | 5 | 5 |
| 0224 | commentary[1].verse_ref | 10 | 10 |
| 0224 | commentary[2].verse_ref | 11 | 11 |
| 0224 | commentary[3].verse_ref | 12 | 12 |
| 0224 | commentary[4].verse_ref | 12 | 12 |
| 0224 | commentary[5].verse_ref | 13 | 13 |
| 0228 | commentary[1].verse_ref | 19 | 19 |
| 0228 | commentary[2].verse_ref | 20 | 20 |
| 0228 | commentary[3].verse_ref | 21 | 21 |
| 0235 | commentary[1].verse_ref | 4 | 4 |
| 0235 | commentary[2].verse_ref | 4 | 4 |
| 0235 | commentary[3].verse_ref | 4 | 4 |
| 0235 | commentary[4].verse_ref | 5 | 5 |
| 0235 | commentary[5].verse_ref | 5 | 5 |
| 0242 | commentary[1].verse_ref | 1 | 1 |
| 0242 | commentary[2].verse_ref | 1 | 1 |
| 0261 | commentary[1].verse_ref | 6 | 6 |
| 0261 | commentary[2].verse_ref | 6 | 6 |
| 0262 | commentary[1].verse_ref | 6 | 6 |
| 0262 | commentary[2].verse_ref | 7 | 7 |
| 0262 | commentary[3].verse_ref | 8 | 8 |
| 0262 | commentary[4].verse_ref | 9 | 9 |
| 0269 | commentary[1].verse_ref | 1 | 1 |
| 0269 | commentary[2].verse_ref | 2 | 2 |
| 0271 | commentary[2].french_translation |  | None |
| 0277 | commentary[1].verse_ref | 16 | 16 |
| 0277 | commentary[2].verse_ref | 17 | 17 |
| 0281 | commentary[2].french_translation |  | None |
| 0281 | commentary[3].french_translation |  | None |
| 0283 | commentary[1].french_translation |  | None |
| 0283 | commentary[3].french_translation |  | None |
| 0283 | commentary[4].french_translation |  | None |
| 0290 | commentary[2].french_translation |  | None |
| 0290 | commentary[3].french_translation |  | None |
| 0290 | commentary[7].french_translation |  | None |
| 0307 | commentary[1].verse_ref | 10 | 10 |
| 0319 | commentary[1].verse_ref | 4 | 4 |
| 0319 | commentary[2].verse_ref | 5 | 5 |
| 0319 | commentary[3].verse_ref | 6 | 6 |
| 0326 | commentary[1].verse_ref | 28 | 28 |
| 0326 | commentary[2].verse_ref | 28 | 28 |
| 0326 | commentary[3].verse_ref | 28 | 28 |
| 0327 | commentary[1].verse_ref | 1 | 1 |
| 0330 | commentary[3].french_translation |  | None |
| 0342 | commentary[1].verse_ref | 30 | 30 |
| 0342 | commentary[2].verse_ref | 30 | 30 |
| 0343 | commentary[1].french_translation |  | None |
| 0343 | commentary[1].latin_quote |  | None |
| 0343 | commentary[6].french_translation |  | None |
| 0344 | commentary[4].french_translation |  | None |
| 0347 | commentary[1].french_translation |  | None |
| 0347 | commentary[2].french_translation |  | None |
| 0347 | commentary[3].french_translation |  | None |
| 0351 | commentary[1].verse_ref | 3 | 3 |
| 0359 | commentary[1].verse_ref | 3 | 3 |
| 0359 | commentary[2].verse_ref | 4 | 4 |
| 0359 | commentary[3].verse_ref | 5 | 5 |
| 0367 | commentary[5].french_translation |  | None |
| 0370 | commentary[1].verse_ref | 42 | 42 |
| 0371 | commentary[1].verse_ref | 1 | 1 |
| 0371 | commentary[2].verse_ref | 4 | 4 |
| 0380 | commentary[1].latin_quote |  | None |
| 0399 | commentary[1].verse_ref | 25 | 25 |
| 0399 | commentary[2].verse_ref | 26 | 26 |
| 0399 | commentary[3].verse_ref | 26 | 26 |
| 0400 | commentary[1].verse_ref | 26 | 26 |
| 0400 | commentary[2].verse_ref | 27 | 27 |
| 0403 | commentary[1].verse_ref | 29 | 29 |
| 0404 | commentary[1].verse_ref | 29 | 29 |
| 0406 | commentary[1].verse_ref | 29 | 29 |
| 0409 | commentary[1].verse_ref | 31 | 31 |
| 0409 | commentary[2].verse_ref | 32 | 32 |
| 0409 | commentary[3].verse_ref | 32 | 32 |

## 7d450b6bf Apply the one Joshua erratum the 1720 print missed

1 fields.

| page | field | before | after |
|---|---|---|---|
| 0214 | commentary[1].french_commentary | … en sont encore une preuve ; on y met Bersabé, Aïalon, Gaderot, Soco Thamna etc. Simo… | … en sont encore une preuve ; on y met Betsamés, Aïalon, Gaderot, Soco Thamna etc. Simo… |

## b0daf7356 Read Joshua's Greek, Hebrew and Latin footnotes against the Vienna prints

528 fields.

| page | field | before | after |
|---|---|---|---|
| 0066 | footnotes[(b)].tags[1] |  | latin |
| 0066 | footnotes[(b)].text | כי בעוד שלשה ימים אתם עברים את הירדן | כי בעוד שלשת ימים אתם עברים את הירדן Quia adhuc tres dies, et vos transibitis Jordanem. |
| 0066 | footnotes[(c)].tags[1] | latin |  |
| 0066 | footnotes[(c)].text | _Quia adhuc tres dies, et vos tranfibitis Jordanem._ saint Augustin, Question 2 sur Josué. | saint Augustin, Question 2 sur Josué. |
| 0067 | footnotes[(d)].tags[0] | rabbis |  |
| 0067 | footnotes[(d)].tags[1] | explanation |  |
| 0070 | footnotes[(b)].tags[1] | versions | latin |
| 0070 | footnotes[(b)].tags[2] | latin |  |
| 0070 | footnotes[(b)].text | …itabat in Gabaon : omnes enim bellando cepit. Domini enim sententia fuerat ut ind… | …itabat in Gabaon : omnes enim bellando cœpit. Domini enim sententia fuerat ut ind… |
| 0071 | footnotes[(f)].text | ἵνα συνῇς ἐν πᾶσιν οἷς ἂν πράσσῃς | ἵνα συνῇς ἐν πᾶσι οἷς ἂν πράξῃς |
| 0072 | footnotes[(a)].tags[1] | versions | rabbis |
| 0072 | footnotes[(a)].tags[2] | commentators | versions |
| 0072 | footnotes[(a)].tags[3] |  | commentators |
| 0072 | footnotes[(a)].text | למען תשכיל בכל אשר תלך le Chaldéen ; Ribera ; Drusius ; Vatable ; le Syriaque ; l'A… | למען תשכיל בכל אשר תלך le Chaldéen ; les rabbins ; Drusius ; Vatable ; le Syriaque ; l'A… |
| 0074 | footnotes[(a)].text | נתן לכם את הארץ הזות | מניח לכם ונתן לכם את הארץ הזות |
| 0076 | footnotes[(a)].tags[1] | latin |  |
| 0076 | footnotes[(a)].text | Ita Talmudiri, Kimhi, etc. | Ita Talmudici, Kimchi, etc. |
| 0077 | footnotes[(d)].tags[0] | latin | fathers |
| 0077 | footnotes[(d)].tags[1] |  | title |
| 0077 | footnotes[(d)].text | in locis ad Setim. | Des lieux hébreux ad Setim. |
| 0077 | footnotes[(d)].titles[0].fr |  | Des lieux hébreux |
| 0077 | footnotes[(d)].titles[0].original |  | De locis Hebraicis |
| 0078 | footnotes[(d)].text | חרש חרשים | אנשים מרגלים חרש |
| 0079 | footnotes[(a)].text | זונה πόρνη 70. ὡς ἔκλυε γυναικὸς πόρνης. | אישה זונה 70. εἰς οἰκίαν γυναικὸς πόρνης. |
| 0079 | footnotes[(g)].text | Zun. פן diversari, ou divertere, alere, cibare… | Zun. זון diversari, ou divertere, alere, cibare… |
| 0080 | footnotes[(a)].tags[2] | latin |  |
| 0080 | footnotes[(a)].text | Herodot. l. 2. c. 35. Ἐν Οἰσι αἱ μὲν γυναῖκες ἀγοράζουσιν ὴ καπηλεύουσιν, οἱ δὲ ἄνδρες κατ' οἶκον ὄντες ὑφαίνουσιν. à la 14. istius. | Hérodote, livre 2, chapitre 35. Ἐν τοῖσι αἱ μὲν γυναῖκες ἀγοράζουσι καὶ καπηλεύουσι, οἱ δὲ ἄνδρες κατ' οἴκους ἐόντες ὑφαίνουσι. καὶ τὰ ἑξῆς. |
| 0080 | footnotes[(b)].text | …ienne. Ἐκεῖ γὰρ οἱ μὲν ἄρσενες κατὰ στέγας οἰκουροῦσιν ἱστουργοῦντες, αἱ δὲ ξύννομοι τἀ'ξω βίον τροφεῖα πορσύνουσιν ἀεί. | …ienne. Ἐκεῖ γὰρ οἱ μὲν ἄρσενες κατὰ στέγος θακοῦσι ἱστουργοῦντες, αἱ δὲ σύννομοι τὰ 'ξω βίον τροφεῖα πορσύννουσι ἄει. |
| 0080 | footnotes[(i)].tags[1] | versions | latin |
| 0080 | footnotes[(i)].tags[2] | latin |  |
| 0081 | footnotes[(a)].tags[3] | uncertain |  |
| 0081 | footnotes[(a)].text | Porphyre, De l'abstinence, livre 4 : πλὴν καπηλικῶς διαζῆν οὐ κεκώλυκεν ὁ νόμος, καὶ ὅμως ἐπονείδιστον τῷ μισεῖν*. | Porphyre, De l'abstinence, livre 4 : τὸ ἐν καπηλίοις διαζῆν οὐ κεκώλυκεν ὁ νόμος, καὶ ὅμως ἐπονείδιστον τῷ μετρίῳ. |
| 0082 | footnotes[(c)].text | וישכבו שמה 70. καὶ ἔλυσαν ἐκεῖ. Als. καὶ κατέλυσαν int. | וישכבו שמה 70. κατέλυσαν ἐκεῖ. Als. κατέπαυσαν ἐκεῖ. |
| 0082 | footnotes[(d)].tags[1] | verse | versions |
| 0082 | footnotes[(d)].tags[2] | versions | latin |
| 0082 | footnotes[(d)].tags[3] | latin |  |
| 0082 | footnotes[(d)].text | Verset 20. _Intressi sunt huc per noctem._ L'Hébreu : באו הלילה | Verset 2. _Ingressi sunt huc per noctem._ L'Hébreu : באו הנה הלילה |
| 0083 | footnotes[(b)].text | וַתַּצְפְּנוֹ _Abscondit eum._ | תצפנו _Abscondit eum._ |
| 0084 | footnotes[(a)].text | ויהי, חושך לסגר, בחשך והאנשים יצאו. | ויהי, השער לסגר, בחשך והאנשים יצאו. |
| 0085 | footnotes[(d)].text | Platon, La République, livres 2 et 5 ; Xénophon, livre 4. Voyez Plutarque, Des contradictions des stoïciens ; et Quintilien, livre 12, chapitre 1. Voy… | Platon, La République, livres 1, 2 et 5 ; Xénophon, livre 4. Voyez Plutarque, Des contradictions des stoïciens ; et Quintilien, livre 12, chapitre 1. Voy… |
| 0089 | footnotes[(a)].text | על הגג HaGag. | העלתה הגגה |
| 0089 | footnotes[(d)].text | פשתי העץ 70. et τῆ λινοκαλάμη. Alii. ἐν τοῖς ξύλοις τῆς λινοκαλάμης | בפשתי העץ 70. ἐν τῇ λινοκαλάμῃ. Alius. ἐν τοῖς ξύλοις τῆς λινοκαλάμης |
| 0090 | footnotes[(a)].tags[2] | latin | versions |
| 0090 | footnotes[(a)].tags[3] | abbrev | latin |
| 0090 | footnotes[(a)].text | ימסו כל ישבי הארץ Aqu. Sym. ἐκτετήκασι : liquefacti sunt. Th. κατέῤῥησαν. consternati sunt. | נמגו כל ישבי הארץ Aquila, Symmaque ἐκτετήκασι : liquefacti sunt. Théodotion κατέῤῥησαν. consternati sunt. |
| 0092 | footnotes[(a)].text | תקות חוט השני. et σπαρτίον τὸ κόκκινον. le manuscrit d'Alexandrie. | תקות חוט השני. 70. τὸ σπαρτίον τὸ κόκκινον τοῦτὸ. |
| 0093 | footnotes[(a)].tags[1] | commentators |  |
| 0093 | footnotes[(a)].tags[2] | latin |  |
| 0093 | footnotes[(a)].text | בחלון אשר הורדתנו בו In fenestra in qua nos demisisti. Masius ; Bonfrère. | תקשרי בחלון אשר הורדתנו בו |
| 0093 | footnotes[(c)].tags[2] | versions | commentators |
| 0093 | footnotes[(c)].tags[3] | commentators |  |
| 0093 | footnotes[(c)].tags[4] | explanation |  |
| 0093 | footnotes[(c)].text | Masius ; Le Clerc : ותקשר חוט השני Les anciens interprètes : ἔδησαν τὸ σπαρτίον τὸ κόκκινον. Ils lièrent le signal de… | Masius ; Le Clerc : תקות חוט Les anciens interprètes : ἔδησαν τὸ σημεῖον τὸ κόκκινον. Ils lièrent le signal de… |
| 0094 | footnotes[(a)].text | וישכם יהושע בבקר | וישכם בבקר |
| 0095 | footnotes[(a)].text | ויהי מקצה שלשת ימים | ויהי מקצת שלשת ימים |
| 0095 | footnotes[(e)].tags[1] | latin |  |
| 0095 | footnotes[(e)].text | הכהנים הלוים Sacerdotes Levitæ. | כהנים הלויים Sacerdotes Levitæ. |
| 0096 | footnotes[(b)].text | כאלפים אמה במדה | באלפאים אמה במדה |
| 0099 | footnotes[(b)].tags[0] | rabbis | commentators |
| 0099 | footnotes[(b)].tags[1] | latin |  |
| 0099 | footnotes[(b)].text | Ita Talmudici, Seder. | Ita Talmudici, Serarius. |
| 0103 | footnotes[(a)].tags[0] | greek | hebrew |
| 0103 | footnotes[(a)].tags[1] | fathers | greek |
| 0103 | footnotes[(a)].tags[3] | abbrev | latin |
| 0103 | footnotes[(a)].tags[4] | uncertain |  |
| 0103 | footnotes[(a)].text | [UNCERTAIN HEBREW] Symmach. ἄσκομα ἓν, καὶ πάντα κατὰ λιχνίαν καὶ Aq. Theod. εἰς σωρὸν. Un monceau. | מי הירדן הכרתון המים הירדים מלמעלה ויעמדו נד אחד Symmaque ἄσκωμα ἕν, utrum unum ; quasi legisset נאד Aquila, Théodotion εἷς σωρὸς. Un monceau. |
| 0103 | footnotes[(c)].tags[0] | commentators | hebrew |
| 0103 | footnotes[(c)].tags[1] | latin |  |
| 0103 | footnotes[(c)].tags[2] | uncertain |  |
| 0103 | footnotes[(c)].text | נטבלו בקצה המים Ita et Sytar. et Menoch. | נטבלו בקצה המים |
| 0103 | footnotes[(d)].tags[1] | latin | commentators |
| 0103 | footnotes[(d)].text | θερισμὸς πυρῶν. Ita et Sytar. etc. | ὡσεὶ ἡμέραι θερισμοῦ πυρῶν. Ita et Serarius et Menochius. |
| 0103 | footnotes[(e)].tags[0] | uncertain | hebrew |
| 0105 | footnotes[(e)].tags[4] | abbrev |  |
| 0105 | footnotes[(e)].text | קס נד אחד קמו המים הירדים מלמעלה Sym. ἄσκωμα ἓν. Un outre. Le Caldéen, קמו נד אחד Les Septante traduisent aussi נד par un… | ויעמדו המים הירדים מלמעלה קמו נד אחד Symmaque ἄσκωμα ἑν. Un outre. Le Caldéen, רוקבה חד. Les Septante traduisent aussi נד par un… |
| 0106 | footnotes[(a)].text | מאד באדם העיר אשר מצד צרתן | הרחק מאד באדם העיר אשר מצד צרתן |
| 0106 | footnotes[(e)].text | ים הערבה ים המלח | על ים הערבה ים המלח |
| 0107 | footnotes[(d)].tags[0] | uncertain | hebrew |
| 0107 | footnotes[(e)].text | Λαὸς διέβαινεν ἐξ ἐναντίας Ἱεριχώ. | λαὸς ἐιστήκει ἀπέναντι Ἰεριχὼ. |
| 0108 | footnotes[(c)].text | Vatable ; manuscrit ; Pagnin ; Junius ; et Tremellius. | Vatable ; Masius ; Pagnin ; Junius ; et Tremellius. |
| 0108 | footnotes[(d)].text | הכין עשתי עשרה אבנים | הכין עתים עשרה אבנים |
| 0109 | footnotes[(c)].tags[2] | latin | title |
| 0109 | footnotes[(c)].tags[3] |  | latin |
| 0109 | footnotes[(c)].text | Euseb. in locis, Voce Αδγαλ et Galgala. | Eusèbe Des lieux hébreux, Voce βουνὸς et Galgala. |
| 0109 | footnotes[(c)].titles[0].fr |  | Des lieux hébreux |
| 0109 | footnotes[(c)].titles[0].original |  | De locis Hebraicis |
| 0112 | footnotes[(a)].tags[0] | uncertain | hebrew |
| 0112 | footnotes[(b)].tags[0] | uncertain | hebrew |
| 0114 | footnotes[(a)].text | מקצה מזרח יריחו | בקצה מזרח יריחו |
| 0117 | footnotes[(g)].text | וּמַס לְבָבָם וְלֹא הָיָה בָהֶם עוֹד רוּחַ | ימס לבבם ולא היה עוד רוח |
| 0117 | footnotes[(k)].text | Καὶ κατεπλάγησαν τῇ διανοίᾳ ἀυτῶν, καὶ κατεπλάγη, καὶ οὐκ ἦν ἐν αὐτοῖς φρόνησις οὐδεμία. | Καὶ κατετάκησαν αἱ διάνοιαι αὐτῶν, καὶ κατεπλάγησαν, καὶ οὐκ ἦν ἐν αὐτοῖς φρόνησις οὐδεμία. |
| 0118 | footnotes[(c)].tags[1] | latin | greek |
| 0118 | footnotes[(c)].tags[2] |  | versions |
| 0118 | footnotes[(c)].text | עשה לך חרבות צרים. _fac tibi cultros acutos._ | חרבות צרים Les Septante, μαχαίρας πετρίνας. |
| 0118 | footnotes[(m)].text | Λιθῷ Αἰθιοπικῷ ὀξέϊ ταμόντες παρὰ πάντα τὸν νέκυν. Hérodote, livre 2, chapitre 86. | Λίθῷ ἀιθιοπικῷ ὀξέϊ παραχίσαντες παρὰ τὴν λαπάρην. Hérodote, livre 2, chapitre 86. |
| 0119 | footnotes[(a)].tags[1] | fathers | commentators |
| 0119 | footnotes[(a)].tags[2] | classical | abbrev |
| 0119 | footnotes[(a)].tags[3] | commentators |  |
| 0119 | footnotes[(a)].text | Vide Julian. l. 6. Epigr. apud Bonfr. Anãs is ἀχθέντας θῆγε γένυν καλάμῳ. Idem Eÿgr. seqs. et Nilus Κρύβδεν δηλαῖος καλάμῳ. | Vide Julian. l. 6. Epigr. apud Bonfr. Λαᾶν ὃς ἀμβλεῖαν θῆγε γένυν καλάμον. Idem Epigr. sequ. καὶ λίθος ἐυχιδέον θηγαλέος καλάμων. |
| 0120 | footnotes[(c)].tags[3] | latin |  |
| 0120 | footnotes[(c)].text | …ullien, Contre les Juifs. Ita rabbi Levi, Gerson, etc. | …ullien, Contre les Juifs. Ita rabbi Levi Ben Gerson, etc. |
| 0120 | footnotes[(f)].text | … Augustin, Question 6 sur Josué. Contemptorum filios circumcidere, quòd inobedientes erant ut legi Dei. | … Augustin, Question 6 sur Josué. Contempserunt filios circumcidere, quòd inobedientes erant legi Dei. |
| 0122 | footnotes[(a)].text | Καὶ ἔσται ὁ λαὸς ὃν περιέτεμεν ὁ Ἰησοῦς. | Καὶ οὗτος ὁ λαὸς ὃν περιέτεμεν ὁ Ἰησοῦς. |
| 0122 | footnotes[(b)].text | וזה הדבר אשר מל יהושע | זה הדבר אשר מל יהושע |
| 0123 | footnotes[(c)].tags[1] | versions | greek |
| 0123 | footnotes[(c)].tags[2] | latin | versions |
| 0123 | footnotes[(c)].text | הקים את בניהם תחתם 70. TV. _ut dedit substituens eos illorum._ | את בניהם הקים תחתם 70. Τοὺς υἱοὺς αὐτῶν ἀντεκατέστησεν ἀντὶ τούτων. |
| 0125 | footnotes[(a)].tags[1] | verse | greek |
| 0125 | footnotes[(a)].tags[2] | latin | verse |
| 0125 | footnotes[(a)].text | Genèse 34:14. לא נוכל הדבר הזה לתת את־אחותנו לאיש אשר־לו ערלה etc. id est, _non possumus dare sororem nostram viro incircumciso._ | Genèse 34:14. כי חרפת הוא לנו ἐστὶ γὰρ ὄνειδος ἡμῖν. |
| 0125 | footnotes[(d)].text | …tés judaïques, livre 5, chapitre 1. Γαλγὰλ, σημαίνει δὲ τὴν ἐλευθερίαν ὄνομα. | …tés judaïques, livre 5, chapitre 1. Γαλγόλ, σημαίνει δὲ τοῦτο ἐλευθέριον ὄνομα. |
| 0126 | footnotes[(b)].text | Exode 12:25. _Cum introieritis Terram quam Dominus daturus est vobis… observabitis cæremonias istas._ | Exode 12:25. _Cum introïeritis Terram quam Dominus daturus est vobis… observabitis ceremonias istas._ |
| 0126 | footnotes[(d)].text | מעבור הארץ _abur haaretz._ | מעבור הארץ |
| 0127 | footnotes[(d)].tags[3] | commentators |  |
| 0127 | footnotes[(d)].text | Καὶ ἔφαγον ἀπὸ τῆ σίτου τῆς γῆς τῇ ἐπαυρίον. τῇ μίξει, ἔλυμα ἢ νέα. Alius εριλῶν Τestum. in Aquila ex conjecl. D. Bern. de Montfaucon in Exaplis. | Καὶ ἔφαγον ἀπὸ τοῦ σίτου τῆς γῆς τῇ ἐπαυρίον τοῦ πάσχα, ἄζυμα καὶ νέα. Alius φρύκτον Tostum. is est Aquila ex conject. D. Bern. de Montfaucon in Exaplis. |
| 0128 | footnotes[(b)].text | וישבתו המן ממחרת באכלם מעבור הארץ | וישבת המן ממחרת באכלם מעבור הארץ |
| 0128 | footnotes[(c)].text | Ἐκαρπίσαντο δὲ τῆς χώρας τῶν φοινίκων ἐν τῷ ἐνιαυτῷ ἐκείνῳ. | Ἐκαρπίσαντο δὲ τὴν χώραν τῶν φοινίκων ἐν τῷ ἐνιαυτῷ ἐκείνῳ. |
| 0128 | footnotes[(d)].text | בְּיריחו | בוריחו |
| 0129 | footnotes[(b)].tags[3] | explanation |  |
| 0129 | footnotes[(b)].text | Ὁ δὲ εἶπεν ἀυτῷ ἐγὼ ἀρχιστράτηγος δυνάμεως κυρίου νῦν παραγέγονα. Ils ont lu dans l'Hébreu : לא כי אני שר צבא יהוה. Au lieu de לא אדני כי אני שר צבא יהוה. | Ὁ δὲ εἶπεν ἀυτῷ ὅτι ἐγὼ ἀρχιστράτηγος δυνάμεως κυρίου. Ils ont lu dans l'Hébreu : ויאמר לו כי אני שר צבא יהוה. Au lieu de ויאמר לא. |
| 0131 | footnotes[(b)].text | Tertullien, cum slupet cœlum et aret annus, nudipedalia de… | Tertullien, cum stupet cœlum et aret annus, nudipedalia de… |
| 0131 | footnotes[(c)].text | … De l'abstinence des animaux, livre 2. τò ἐκ μοι καθαρὰ δὲ εἶναι, ϗ ἀκάλυπτα πέδιλα, etc. | … De l'abstinence des animaux, livre 2. τὰ ἐν ποσὶ καθαρὰ δεῖ εἶναι, καὶ ἀκηλίδωτα πέδιλα, etc. |
| 0131 | footnotes[(d)].text | A'rrian. ἐς τὰ ἱερὰ κράαν ουδ'αρχὴ θεοῦ ἐστι·, πλὴν ὅτι πνεύματι δ'οὐδὶ ἀπομύξασθαι ὅλον ὡς νόμισμα, ϗ μύξα. | Ἀλλὰ καὶ εἰς τὰ ἱερὰ ἡμε͂ν συνέρχῃ τοιοῦτος, ὅπου πτύσαι οὐ νενόμισται οὐδὲ ἀπομύξασθαι ὅλος ὢν πτύσμα, καὶ μύξα. |
| 0132 | footnotes[(a)].text | וירחו סגרת ומסגרת | ויריחו סגרת ומסגרת |
| 0134 | footnotes[(a)].text | שבעה שופרות היובלים Aquila : σάλπιγγες ἀφέσεως. Symmaque : σάλπιγγες κεράτιναι. | שבעה שופרות היובלים Aquila : σαλπίγγας ἀφέσεως. Symmaque : σαλπίγγας κεράτινας. |
| 0134 | footnotes[(f)].text | וביום השביעי תסבו את העיר שבע פעמים | וביום השביעי תסבו תא העיר שבע פעמים |
| 0135 | footnotes[(h)].text | ונפלה חומת העיר תחתיה | נפלה חומת העיר תחתיה |
| 0135 | footnotes[(i)].text | καὶ πεσεῖται αὐτόματα τὰ τείχη τῆς πόλεως. | πεσεῖται αὐτόματα τὰ τείχη τῆς πόλεως. |
| 0136 | footnotes[(c)].text | … עברו וסבו את העיר והחלוץ יעבר לפני ארון יהוה | … עברו וסבו את העיר והחלוץ יעבר לפני ארון |
| 0137 | footnotes[(d)].text | Nombres 10:25. Novissimi Castrorum profesti sunt filii Dan. L'Hébreu : Colligens … | Nombres 10:25. Novissimi Castrorum profecti sunt filii Dan. L'Hébreu : Colligens … |
| 0137 | footnotes[(f)].tags[0] | hebrew | greek |
| 0137 | footnotes[(f)].text | וכל העם הלך אחרי הארון. Voyez le Syriaque ; et l'Arabe ; et d'… | ὁ λοιπὸς ὄχλος ἅπας ὀπίσω. Voyez le Syriaque ; et l'Arabe ; et d'… |
| 0137 | footnotes[(g)].text | וילכו הלוך ותקוע בשופרות. καὶ οὕτως ταῖς κερατίναις. | הלך ותקוע בשופרות πορευόμενος καὶ σαλπίζοντες ταῖς κερατίναις. |
| 0138 | footnotes[(a)].text | ויבאו המחנה וילנו במחנה Saint Épiphane, Contre les héré… | ויבאו המחנה וילינו במחנה Saint Épiphane, Contre les héré… |
| 0140 | footnotes[(c)].text | וכל אשר אתה בבית יהיה חיה לה 70. καὶν P'adé διὸ σέραν σιωαωάση ἀυτὴν, | רק רהב תחיה היא וכל אשר אתה בבית. 70. πλὴν Ῥαὰβ τὴν πόρνην περιποιήσασθε ἀυτὴν, καὶ πάντα ὅσα ἐστὶν ἀυτῆς. |
| 0140 | footnotes[(d)].tags[1] | greek |  |
| 0140 | footnotes[(d)].text | ἢ μὴδε ἴση ἀυτῆς. ורק אתם שמרו מן החרם פן תחרימו ולקחתם מן… | ורק אתם שמרו מן החרם פן תחרימו ולקחתם מן… |
| 0142 | footnotes[(a)].tags[2] | versions |  |
| 0142 | footnotes[(a)].tags[3] | explanation |  |
| 0142 | footnotes[(a)].text | Πᾶν χαλκὸν καὶ σίδηρον. Ils ont lu וכל נחשת au lieu de וכלי נח… | Πᾶς χαλκὸς καὶ σίδηρος. Ils ont lu וכל נחשת au lieu de וכלי נח… |
| 0143 | footnotes[(f)].tags[1] | commentators |  |
| 0143 | footnotes[(f)].text | Zonar. l. 2. Πόλιν ἀνάστασιν γέμου, ἐξικατέραν ἐξοικίσας ἐκ τῶν παλαιῶν ἀναστήσαιτο. | Zonare, livre 2. Πᾶσα ἀνάστατος γέγονε, καὶ ἐπάρατον ἐψεφίσθη τὸ ἐπ ἀυτὴν κατοικῆσαι τίνα. |
| 0144 | footnotes[(a)].text | Strabo. l. 13. Εἴτε ὴ κατεσκάφθη etc. μίμνηνται κατὰ παλαιὰν ἔθος, καθάπερ ὴ ὁ τῆς ἐξελῶν τὴν Σιδόνας… θεὸς ἔθετο κατὰ τηχθῆναι τῶν νῦν. | Strabon, livre 13. Εἴτε καὶ κατηρασμένου τοῦ Ἀγαμέμνονος κατὰ παλαιὸν ἔθος, καθάπερ καὶ ὁ Κροῖσος ἐξελὼν τὴν Σιδήνην.... ἀρὰς ἔθετο κατὰ τῶν τειχοῦντων τὸν τόπον. |
| 0144 | footnotes[(c)].tags[2] | latin |  |
| 0144 | footnotes[(c)].tags[3] | abbrev |  |
| 0144 | footnotes[(c)].text | Diodor. l. 11. et Lycurg. orat. contra Leocrat. Pausan in Phocicis τὰ καθεκάυθεντα ἱερα μὴ ἀνακτίσαι σφίσιν ἐδόξει, ἀλλὰ εἰς τὸν αὖτα ἀπολιπεῖν αἰῶνα, τῆς ἔχθρας ὑπομνήματα. | Diodore, livre 11, et Lycurgue, Discours contre Léocrate. Pausanias, La Phocide. τὰ κατακαυθέντα ἱερὰ μὴ ἀνιστάναι σφίσιν ἔδοξε, ἀλλὰ εἰς τὸν πάντα ὑπολείπεσθαι χρόνον, τοῦ ἔχθους ὑπομνήματα. |
| 0144 | footnotes[(e)].text | Καὶ ἐποίησεν ὄντως, ἀζὰν (Al. Κάζαρ) ὁ ἐκ Βαιθὴλ, ἐν τῷ Ἀβειρὰμ τῷ πρωτοτόκῳ ἀυτῶ ἐθεμελίωσεν ἀυτὴν, ἐν τῷ τῇ διασωθείσῃ ἐλαχίστῳ ἐπέστησε τὰς πύλας ἀυτῆς. | Καὶ ἐποίησε ὅυτως, ὠζὰν (Al. Ἀζάζαν) ὁ ἐκ Βαιθὴλ, ἐν τῷ Ἀβειρὼμ τῷ πρωτοτόκῳ ἀυτοῦ ἐθεμελίωσεν ἀυτὴν, καὶ ἐν τῷ διασωθέντι ἐλαχίστῳ ἐπέστησε τὰς πύλας ἀυτῆς. |
| 0145 | footnotes[(a)].tags[1] | latin | rabbis |
| 0145 | footnotes[(a)].tags[2] | abbrev | classical |
| 0145 | footnotes[(a)].text | Joseph de Bello Jud. l. 5. chapitre 4. παρὰ γὰρ πόλιν ἀναχεομένην, παρὰ τὴν παλαιὰν ἀναβλύζουσαν δὲ τῆ νεοχμώτῳ, ἧς πηγὴ δαψιλεστέρα, ἣν ποτίζει ἀρ- δεῖν, ἣν Ἐλισᾶις ποτίμῳ ἔθηκε διηγήσεως. | Josèphe, Guerre des Juifs, livre 5, chapitre 4. παρὰ μέν τοι τὴν ἱεριχοῦντα, ἔστι πηγὴ δαψιλής τε, καὶ πρὸς ἀρδείας λιπαροτάτη, παρὰ τὴν παλαιὰν ἀναβλύζουσα πόλιν, ἣν Ἰησοῦς πρώτην εἷλε δορίκτητον. |
| 0147 | footnotes[(c)].text | …πλημμέλησαν οἱ υἱοὶ Ἰσραὴλ πλημμέλειαν, ἢ ἐνοσφίσαντο ἀπὸ τοῦ ἀναθέματος. | …πλημμέλησαν οἱ υἱοὶ Ἰσραὴλ πλημμέλειαν, καὶ ἐνοσφίσαντο ἀπὸ τοῦ ἀναθέματος. |
| 0148 | footnotes[(b)].text | וַיִּשְׁלַח אֲנָשִׁים הָעָי | וישלח אנשים העי |
| 0148 | footnotes[(c)].tags[6] | explanation |  |
| 0148 | footnotes[(c)].text | Genèse 12:8 ; 13:3. ἀγγαὶ, sed hic ut καὶ Ira et Eusèbe et saint Jérôme, Des lieux hébreux. Josèphe legit ἀιναν. | Genèse 12:8 ; 13:3. ἀγγαϊ, sed hic, εις γαϊ. Ita et Eusèbe et saint Jérôme, Des lieux hébreux. Josèphe legit ἄϊναν. |
| 0148 | footnotes[(g)].tags[2] | explanation |  |
| 0148 | footnotes[(g)].text | Aquila ; Symmaque : οἶκος ἀδικίας. La maison de l'injustice. Théodotion : ἔνοικος ἀδικίας. La maison d'injustice. | Aquila ; Symmaque : οἶκον ἀνώφελους. La maison de l'injustice. Théodotion : οἶκον ἀδικίας. La maison d'injustice. |
| 0150 | footnotes[(d)].tags[2] | versions |  |
| 0150 | footnotes[(d)].tags[3] | explanation |  |
| 0150 | footnotes[(d)].text | κατεκόπτον ἀυτοὺς ἀπὸ τῆς πύλης, ἕως συνέτριψαν ἀυτοὺς. Ils ont pu lire, והשברום | κατεδίωξαν ἀυτοὺς ἀπὸ τῆς πύλης, ἕως συνέτριψαν ἀυτοὺς. Ils ont pu lire, עה השבירום |
| 0151 | footnotes[(d)].text | Iliad. Σ. Ἀμφιπολησαι δὲ χερσὶν ἰλὺν αισχαλοεσσαν Χεύατο κακκεφαλης, χαριεῖ δ' ᾔσχυνε πρόσωπον | Iliad. Σ. Ἀμφοτέρῃσι δὲ χερσίν ἐλὼν κόνιν αἰθαλόεσσαν Χεύατε κακκεφαλῆς, χαρίεν δ' ᾔχυνε πρόσωπον Νεκταρέῳ δὲ χιτῶνι μέλαιν' ἀμφίζανε τέφρη. |
| 0151 | footnotes[(e)].tags[0] | greek | classical |
| 0151 | footnotes[(e)].tags[1] | classical |  |
| 0151 | footnotes[(e)].text | Νεκτάρεον δὲ χιτῶνα μέλαιν ἀμφίζανε τέφρη. Virgile, Énéide, livre 12. | Virgile, Énéide, livre 12. |
| 0153 | footnotes[(b)].text | והיו חרם 70. ἐγενήθησαν ἀνάθεμα. | כי היו לחרם. 70. ἐγενεθήσαν ἀνάθεμα. |
| 0153 | footnotes[(c)].tags[1] | rabbis | latin |
| 0153 | footnotes[(c)].tags[2] | latin |  |
| 0153 | footnotes[(c)].tags[3] | explanation |  |
| 0153 | footnotes[(c)].text | זמן ית עמא Cita populum. | זמון ית עמא Cita populum. |
| 0154 | footnotes[(b)].text | ἁγιασον τὸν λαὸν. | ἅγνισον τὸν λαὸν. |
| 0154 | footnotes[(c)].text | והשבט אשר ילכדנו יהוה. 70. Σουαὴ φυλὴν ἣ ἂν διαδείξῃ κύριος. | והיה השבט אשר ילכדנו יהוה. 70. καὶ ἔσται ἡ φυλὴ ἣ ἂν δείξῃ κύριος. |
| 0155 | footnotes[(d)].tags[1] | versions | latin |
| 0155 | footnotes[(d)].tags[2] | latin |  |
| 0155 | footnotes[(d)].text | …verbes 18:18. Contradictiones comprimit fors, et inter potentes quoque dijudicat. | …verbes 18:18. Contradictiones comprimit sors, et inter potentes quoque dijudicat. |
| 0155 | footnotes[(e)].text | …omélie 23 sur Josué. Nobis ab Apostolis fors dubia designat, quia ubi ex fide integra, et oratione præmissa fors ducitur, ea quæ Dei voluntas continet in occulto, fors hominibus declarat in manifesto. | …omélie 23 sur Josué. Nobis ab Apostolis sors ducta designat, quia ubi ex fide integra, et oratione præmissa sors ducitur, ea quæ Dei voluntas continet in occulto, sors hominibus declarat in manifesto. |
| 0158 | footnotes[(a)].tags[1] | explanation |  |
| 0158 | footnotes[(a)].text | אדרת שנער peut-être אדרת שער Un manteau velu. | הדרת שנער peut-être אהרת שער Un manteau velu. |
| 0158 | footnotes[(b)].tags[2] | explanation |  |
| 0158 | footnotes[(b)].text | Aquila : στολὴν Βαβυλωνιακήν. Symmaque : ἔνδυμα σινάp. Un habit de sennar. Les Septante : Ψίλ… | Aquila : στόλην βαβυλωνικήν. Symmaque : ἔνδυμα σεννὰρ. Un habit de sennar. Les Septante : Ψίλ… |
| 0158 | footnotes[(d)].text | Genèse 25:25. באדרת שער | Genèse 25:25. כאדרת שער |
| 0158 | footnotes[(e)].text | Zacharie 13:4. nec operientur pallio faccino (אדרת שער) ut mentiantur. | Zacharie 13:4. nec operientur pallio saccino (אדרת שער) ut mentiantur. |
| 0158 | footnotes[(f)].tags[0] | verse |  |
| 0158 | footnotes[(g)].tags[2] | rabbis | classical |
| 0158 | footnotes[(g)].tags[3] | title | latin |
| 0158 | footnotes[(g)].tags[4] | latin |  |
| 0158 | footnotes[(g)].tags[5] | abbrev |  |
| 0158 | footnotes[(g)].text | Antiq. l. 5. c. 1. χλαμύδα βασίλειον, ἐκ χρυσοῦ πᾶσαν ὑφασμένην. At Theodoret legi χλᾶιδα. | Antiquités judaïques, livre 5, chapitre 1. χλαμύδα βασίλειον, ἐκ χρυσοῦ πᾶσαν ὑφασμένην. At Theodoret legit χλάνιδα. |
| 0158 | footnotes[(g)].titles[0].fr | Antiq. l |  |
| 0158 | footnotes[(g)].titles[0].original | Antiquitates Judaicae |  |
| 0158 | footnotes[(h)].tags[0] |  | commentators |
| 0158 | footnotes[(h)].text | Voyez B ns. cr. sur ce passage. | Voyez Bonfrerius sur ce passage. |
| 0158 | footnotes[(l)].text | …phoretis et Pétrone. Plumato amictus auro Babylonico. | …phoretis et Pétrone. Plumato amictus aureo Babylonico. |
| 0159 | footnotes[(c)].text | Χιτῶνα ποικίλον μίαν κώδην. Glossa Cyrill. κώδης χιτὼν ἐξ ἐρίων. Lucifer : stolam variam optimam. Int. Origen. dextralia pura. | ψίλην ποικίλην μίαν κάλην. Glossa Cyrill. στόλην στρατιώτικην. Lucifer : stolam variam optimam. Interp. Origen. dextralia pura. |
| 0159 | footnotes[(i)].text | πρὸς πάντας πρεσβυτέρας Ισραὴλ. | πρὸς πάντας πρεσβυτέρους Ἰσραὴλ. |
| 0160 | footnotes[(c)].tags[2] | latin |  |
| 0160 | footnotes[(c)].text | …be, Des lieux hébreux, primo loco in Acher, etc. | …be, Des lieux hébreux, primo loco in Achor, etc. |
| 0161 | footnotes[(b)].text | מה עכרתנו יעכרך יהוה _Quid turbâsti nos ? turbet te Do… | מה עכרתנו יעכרתך יהוה _Quid turbâsti nos ? turbet te Do… |
| 0161 | footnotes[(c)].text | τὶ ἐλύπησας ἡμᾶς; ἐξολοθρεύσαι σε κύριος, κατὰ τὴν σήμερον. | τὶ ὠλέθρευσας ἡμᾶς ; ἐξολοθρεύσαι σὲ κύριος, κατὰ καὶ σήμερον. |
| 0166 | footnotes[(a)].text | ואתם תארבו לעיר מאחרי העיר אל תרחיקו מן העיר מאד והייתם כלכם נכנים | ראו אתם ארבים לעיר מאחרי העיר אל תרחיקו מן העיר מאד והיתם כלכם נכנים |
| 0166 | footnotes[(c)].text | כי נסים אנחנו לפניהם כאשר בראשנה ונחנו נסים | כי יצאו לקראתנו כאשר בראשנה ונסנו |
| 0168 | footnotes[(a)].tags[3] | latin |  |
| 0168 | footnotes[(a)].text | Les Septante : ידעו ויבאו מנך העיר etc. _Prævias tñs, πόλεως ἀπὸ ἀνατολῶν._ | ידשו ויבאו נגד העיר. Les Septante : ἐξ ἐναντίας τῆς πόλεως ἀπὸ ἀνατολῶν. |
| 0169 | footnotes[(a)].text | ואת עקבו מן לעיר | ואת עקבו מים לעיר |
| 0171 | footnotes[(a)].tags[0] | greek | hebrew |
| 0171 | footnotes[(a)].tags[1] | versions | greek |
| 0171 | footnotes[(a)].tags[2] | uncertain | versions |
| 0171 | footnotes[(a)].text | ויעזבו את העיר פתוחה 70. κατέλιπον τὴν πό… | יעזבו את העיר פתוחה 70. κατέλιπον τὴν πό… |
| 0172 | footnotes[(e)].text | כדון. les Septante : οὐκ τῷ γαίσῳ. Josèphe ; Symmaque, dans Théodoret ; et Aquila : ἀκινάκῃ. De même les Septante, 1 Rois 17:6 et 4… | נטה בכידון. les Septante : σὺν τῷ γαισῷ. Josèphe ; Symmaque, dans Théodoret ; et Aquila : ἀσπίδα. De même les Septante, 1 Rois 17:6 et 4… |
| 0173 | footnotes[(d)].tags[3] | explanation |  |
| 0173 | footnotes[(d)].text | ἄντεινον καὶ χεῖρα ἐν τῇ χειρὶ. Suidas, _γαῖσον, ὁ αἰχμή_. Pollux. _δόρυ ἀκοντίζειν_, Livio, Gellio, Virgile. _Gæsus est t… | ἔκτεινον τὴν χεῖρα σου τῷ γαισῷ. Suidas, _γαῖσος, ὁ κόντος_. Pollux. _δόρυ ὁλοσίδηρον_, Livio, Gellio, Virgile. _Gæsus est t… |
| 0173 | footnotes[(e)].tags[1] | versions | latin |
| 0173 | footnotes[(e)].tags[2] | latin |  |
| 0173 | footnotes[(e)].text | Ecclésiastique 46:3. _Jastando contra civitates Rombhaas._ | Ecclésiastique 46:3. _Jactando contra civitates Romphæas._ |
| 0173 | footnotes[(f)].text | Job 41:20. _deridebis vibrantem hastam_ L'Hébreu : וְרַעַשׁ כִּידוֹן _concutientem Cidon._ | Job 41:20. _deridebit vibrantem hastam._ L'Hébreu : לרעש כידון _concutientem Cidon._ |
| 0173 | footnotes[(g)].tags[1] |  | latin |
| 0174 | footnotes[(e)].text | יצאו מן העיר לקראתם | יצאו מין העיר לקראתם |
| 0174 | footnotes[(f)].tags[3] | latin |  |
| 0174 | footnotes[(f)].text | עד בלתי נשאר להם שריד ופליט. 70. sive ne μὴ κατελείφθησαν ἀυτῶν σεσωσμένοι ἢ διαφεύγοντες. | עד אלתי השאיר להם שריד ופליט. 70. ἕως τοῦ μὴ καταλειφθῆναι ἀυτῶν σεσωσμένον καὶ διαφεύγοντα. |
| 0175 | commentary[3].french_commentary | L'Hébreu : ^{(c)} _il le pendit à un bois_, ou à un ar- | L'Hébreu : ^{(d)} _il le pendit à un bois_, ou à un ar- |
| 0175 | footnotes[(a)].tags[0] | verse | commentators |
| 0175 | footnotes[(a)].text | 1 Esdras 2:28 ; 2 Esdras 7:32 ; 11:31. | Grotius, sur ce passage. |
| 0175 | footnotes[(b)].text | ותשמה תל עולם שממה עד היום הזה | ושימה תל עולם שממה עד היום הזה |
| 0175 | footnotes[(c)].tags[0] | hebrew | verse |
| 0175 | footnotes[(c)].text | תלה על העץ | 1 Esdras 2:28 ; 2 Esdras 7:31 et 11:31. |
| 0175 | footnotes[(d)].marker |  | (d) |
| 0175 | footnotes[(d)].tags[0] |  | hebrew |
| 0175 | footnotes[(d)].text |  | תלה על העץ |
| 0176 | footnotes[(b)].text | ἐπὶ ξύλου διδύμου. | ἐπὶ ξύλον διδύμον. |
| 0179 | footnotes[(a)].tags[2] | latin |  |
| 0179 | footnotes[(a)].tags[3] | abbrev |  |
| 0179 | footnotes[(a)].text | Demosth. orat. contra Neæram. τὰ δὲ ἄρρητα ἱερὰ ὁ βασιλεὺς ἔθυε, et τὰς παρέδρους ἐφῄρει, et γυνὴ δαρεῖα ἐκείνῳ βασίλισσα ἦν. | Démosthène, Discours contre Nééra. τὰς δὲ θυσίας ἁπάσας ὁ βασιλεὺς ἔθυε, καὶ τὰς σεμνοτάτας καὶ ἀῤῥήτους ἡ γυνὴ ἀυτοῦ ἐποίει εἰκότως βασιλίσσα οὖσα. |
| 0179 | footnotes[(c)].text | Tostat ; bit. ; Drusius ; Masius ; Serarius ; Cajetan. | Drusius ; Masius ; Serarius ; Cajetan. |
| 0182 | footnotes[(b)].text | וכל החרם היום הגדול אל מול הלבנון | ובכל חוף הים הגדול אל מול הלבנון |
| 0183 | footnotes[(b)].tags[4] | explanation |  |
| 0183 | footnotes[(b)].text | Ils ont lu ויצודו au lieu de ויצטירו. Les Septante portent dans l'édition du Complute, ἐπισιτισάμενοι ; mais on croit qu'il faut lire avec l'édition Romaine ἐσιτισάμενοι Masius ; Drusius ; et d'autres. | Ils ont lu ויצטידו au lieu de ויצטירו. Les Septante portent dans l'édition du Complute, ἐπεστήσαντο ; mais on croit qu'il faut lire avec l'édition Romaine ἐπεσιτίσαντο Masius ; Drusius ; et d'autres. |
| 0183 | footnotes[(d)].tags[0] | greek | hebrew |
| 0183 | footnotes[(d)].tags[1] | versions | greek |
| 0183 | footnotes[(d)].tags[2] |  | versions |
| 0183 | footnotes[(d)].text | ἐπιρίψαντες 70. ἐπὶ τῶν ὤμων αὐτῶν. Alii ἐπὶ τῶν ὄνων αὐτῶν. | לחמוריהם. 70. ἐπὶ τῶν ὤμων αὐτῶν. Alii ἐπὶ τῶν ὀνῶν αὐτῶν. |
| 0184 | footnotes[(b)].text | מטלאות 70. καταπεπελματωμένα. _Alius : ἐμβάλματα ἔχοντα._ | נעלות מטלאות 70. καταπεπελματωμένα. _Alius : ἐπιβλήματα ἔχοντα._ |
| 0184 | footnotes[(d)].text | ἄρτος ἐν εὐρῶτι, et βεβρωμένος. A. ἔυχμος et | ξηρὸς καὶ εὐρωτιῶν καὶ βιβρωμένος. A. ξηρὸς καὶ ἐψαθυρωμένος. S. ξηρὸς καπυρὸς. T. ξηρὸς καὶ βεβρωμένος. |
| 0184 | footnotes[(e)].tags[1] | greek |  |
| 0184 | footnotes[(e)].tags[2] | latin |  |
| 0184 | footnotes[(e)].text | וכל לחם צידם יבש היה נקדים _Ita Syrus et Arabs. S. ἔυχμος καῦσός. T. ἔυχμος et βεβρωμένος._ | כל לחם צידם יבש היה נקדים |
| 0184 | footnotes[(f)].text | יבש הוה כסיס | יבש הוה כסים |
| 0185 | footnotes[(d)].text | Lévitique ; Munster, au mot. חררא | Lévita ; Munster, au mot. חררא |
| 0186 | footnotes[(a)].text | …ode 34:15 ; Deutéronome 7:2. Percuties eos usque ad internecionem, non inibis cum… | …ode 34:15 ; Deutéronome 7:2. Percuties eas usque ad internecionem, non inibis cum… |
| 0188 | footnotes[(g)].tags[1] | rabbis | versions |
| 0188 | footnotes[(g)].tags[2] | versions | commentators |
| 0188 | footnotes[(g)].tags[3] | commentators |  |
| 0188 | footnotes[(g)].text | וַיִּקְחוּ מִצֵּידָם Voyez Jonathan ; Junius ; la version de Genève. | ויקחו מצידם Voyez Jonathan ; Junius ; etc. |
| 0191 | footnotes[(a)].text | Josue tamen pacem quam dederat reuocandam non censuit, quia srnata erat Sacramenti religione, ne dum al… | Josue tamen pacem quam dederat revocandam non censuit, quia firmata erat Sacramenti religione, ne dum al… |
| 0198 | footnotes[(c)].text | כי השלימו יושבי גבעון את ישראל ויהיו בקרבם | כי השלימו ישבי גבעון את ישראל ויהיו בקרבם |
| 0199 | footnotes[(b)].tags[1] | versions | greek |
| 0199 | footnotes[(b)].tags[2] | latin | versions |
| 0199 | footnotes[(b)].text | וְהִיא עִיר גְדוֹלָה כְּאַחַת עָרֵי הַמַּמְלָכָה 70. Sed et ipsa erat civitas regalis inter civitates regias. | כאחת ערי הממלכה. Les Septante : ὡσεὶ καὶ μία τῶν μητροπόλεων τῶν βασιλέων. |
| 0199 | footnotes[(e)].tags[4] | explanation |  |
| 0199 | footnotes[(e)].text | …èbe la mettent à 22. milles de Jérusalem Sozomène à 32. milles. L'Itinéraire de Bordeaux 32. milles. Voyez Cellarius, livre 3, chapitre 17, page 347 et Bonfrère * | …èbe la mettent à 22. milles de Jérusalem. Sozomène à 31. milles. L'Itinéraire de Bordeaux 32. milles. Voyez Cellarius, livre 3, chapitre 17, page 346 et Bonfrère, Onomasticon. |
| 0199 | footnotes[(e)].titles[1].fr |  | Onomasticon |
| 0199 | footnotes[(e)].titles[1].original |  | Onomasticon |
| 0199 | footnotes[(g)].tags[1] | latin | title |
| 0199 | footnotes[(g)].text | Ieronym. in locis. | Saint Jérôme, Des lieux hébreux. |
| 0199 | footnotes[(g)].titles[0].fr |  | Des lieux hébreux |
| 0199 | footnotes[(g)].titles[0].original |  | De locis Hebraicis |
| 0201 | footnotes[(a)].text | ויהם יהוה לפני ישראל | ויהמם יהוה לפני ישראל |
| 0201 | footnotes[(b)].text | ἐξέστησεν αὐλοὺς. | ἐξέστησεν ἀυτους. |
| 0201 | footnotes[(f)].tags[0] | rabbis | latin |
| 0201 | footnotes[(f)].tags[1] | latin |  |
| 0201 | footnotes[(f)].text | …ues, chapitre_ 4, _collatum cum_ livre 20, _Guerre des Juifs, chapitre_ 20. | …ues, chapitre_ 4, _collatum cum_ livre 2, _Guerre des Juifs, chapitre_ 20. |
| 0203 | footnotes[(b)].text | …בגבעון דום וירח בעמק אילון les Septante v'im. Aquila : αἰτῶ. Symmaque : αἰτῶ. Voyez la nouvelle édition. | …בגבעון דום וירח בעמק אילון les Septante στήτω. Aquila : σιώπα. Symmaque : παῦσον. Voyez la nouvelle édition des Hexaples. |
| 0204 | footnotes[(a)].text | עד נקם גויו אויביו. Ius sumture è διδόντος αὐτῷ. Symmaque et l'Arabe. | עד יקם גוי אויביו. ἕως ἠμύνατο ὁ θεὸς τοὺς ἐχθοὺς ἀυτῶν. Symmaque et l'Arabe. |
| 0204 | footnotes[(d)].text | …it apud rectissimum Rex. Hébreu Erit in Ischuron Rex, voyez aussi Isaïe 44:2. | …it apud rectissimum Rex. Hébreu Erit in Jeschuron Rex, voyez aussi Isaïe 44:2. |
| 0205 | footnotes[(a)].text | בַחֲצִי הַשָמָיִם | בחצו השמים |
| 0206 | footnotes[(e)].tags[1] |  | greek |
| 0206 | footnotes[(e)].text | לשמע יהוה בקול איש כי יהוה נלחם לישראל | לשמע יהוה בקול איש. ὥστε ἐπακοῦσαι θεὸν φωνῆς ἀνθρώπου. |
| 0208 | footnotes[(b)].text | בשלום לא חרץ לבני ישראל… ושבו… לאיש את לשנו | ישבו… בשלום לא חרץ לבני ישראל לאיש את לשנו |
| 0209 | footnotes[(b)].text | Οὐκ ἔγρυξεν υἱὸς Ἰσραὴλ ἐπὶ τῇ γλώσσῃ. | οὐκ ἐγρυξεν τῶν υἱῶν Ἰσραὴλ οὐδὲ εἷς τῇ γλώσσῃ ἀυτοῦ. |
| 0211 | footnotes[(d)].tags[2] | title |  |
| 0211 | footnotes[(d)].tags[3] | abbrev |  |
| 0211 | footnotes[(d)].text | Joseph. l. 8. Antiq. c. II. γάζαραν τῆν τῆς Παλαισίνης χθεσιν. | Josèphe, livre 8 des Antiquités, chapitre 11. γάζαραν τὴν τῆς παλαιστινῶν χώρας. |
| 0211 | footnotes[(d)].titles[0].fr | Antiq |  |
| 0211 | footnotes[(d)].titles[0].original | Antiquitates Judaicae |  |
| 0214 | footnotes[(a)].text | ארץ ההר והנגב והשפלה והאשדות Voyez aussi Deutéronome 1:7 ; Josué 11:2 ; 11:16 ; 12:8 ; Juges 1:9 ; 2 Paralipo… | אל הארץ ההר והנגב והשפלה והאשדות Voyez aussi Deutéronome 1:7 ; Josué 9:1 ; 11:16 ; 12:8 ; Juges 1:9 ; 2 Paralipo… |
| 0215 | footnotes[(d)].tags[1] |  | greek |
| 0215 | footnotes[(d)].tags[2] |  | versions |
| 0215 | footnotes[(d)].text | פעם אחת. _Semel._ | פעם אחת. Les Septante : εἰσάπαξ. |
| 0218 | footnotes[(a)].tags[1] | explanation |  |
| 0218 | footnotes[(a)].text | Ils ont apparemment lu מצודון, au lieu de מידון. | Ils ont apparemment lu מצידון, au lieu de מצפון. |
| 0218 | footnotes[(b)].text | εἰς τὴν ἄκραν ἀπ' ἀνατολῶν χενέρεθ. בערבה נגד כנרות | εἰς τὴν ἄραβα ἀπέναντι χενέρεθ. בערבה נגב כנרות |
| 0219 | footnotes[(a)].text | εἰς ταμίλια. נפת דור | εἰς ναφεθδώρ. בנפות דור |
| 0220 | footnotes[(a)].tags[3] | explanation |  |
| 0220 | footnotes[(a)].text | …n, La Cité de Dieu, livre 16, chapitre 2. Græci dicunt hyperbolen, quæ utique tropica est, non propria, quo tamen modo cæteris tropis uti solet Scripturam nullus qui amen didicit ambigit. | …n, La Cité de Dieu, livre 16, chapitre 21. Græci dicunt hyperbolen, quæ utique tropica est, non propria, quo tamen modo cæteris tropis uti solere Scripturam nullus qui eam didicit ambigit. |
| 0221 | footnotes[(a)].text | …uges 4:10. Qui accitis Zabulon, et Nephthali, ascendit cum decem millibus pugnato… | …uges 4:10. Qui accitis Zabulon, et Nephtali, ascendit cum decem millibus pugnato… |
| 0222 | footnotes[(b)].text | עד צידון רבה ועד משרפות מים ובקעת מצפה מזרחה | וירדפום עד צידון רבה ועד מצרפות מים ועד בקעת מצפה |
| 0223 | footnotes[(c)].text | Homère, Odyssée, livre O. ἐν ῥα Σιδῶνι πολυχάλκῳ | Homère, Odyssée, livre O. ἐκ μὲν Σιδῶνος πολυχάλκου |
| 0223 | footnotes[(d)].text | … chapitre 19. Sidon artifex vitri, Thebanque Bœtiarum parents. | … chapitre 19. Sidon artifex vitri, Thebarumque Bœtiarum parens. |
| 0224 | footnotes[(c)].text | רק כל הערים העמדות על תלם לא שרפם ישראל | רק כל הערים העמדות על תלם לא שרפם |
| 0225 | footnotes[(b)].text | … civitas in excelso suo_. Hébreu על תלה by _Super tumulo suo_. | … civitas in excelso suo_. Hébreu על תלה _Super tumulo suo_. |
| 0225 | footnotes[(d)].text | Καὶ πάντα τὰ σκῦλα ἀυτῆς. | Καὶ πάντα τὰ σκύλα ἀυτῆς. |
| 0225 | footnotes[(e)].text | …rum igne combures ; non concupisces arge tum et aurum de quibus facta sunt, etc_. | …rum igne combures ; non concupisces argentum et aurum de quibus facta sunt, etc_. |
| 0226 | footnotes[(c)].text | מן ההר החלק העולה שעיר ועד בעל גד Symmaque : ἀπὸ ὄρους λείου. Les Septante : ἀπὸ ὄρους χαλκῆ. | מין ההר החלק העולה שעיר ועד בעל גד Symmaque : ἀπὸ ὄρους λείου. Les Septante : ἀπὸ ὄρους χελκὰ. |
| 0227 | footnotes[(d)].text | les rabbins ; Nicolas de Lyre ; M. of. ; Serarius ; Bonfrère ; etc. | les rabbins ; Nicolas de Lyre ; Masius ; Serarius ; Bonfrère ; etc. |
| 0227 | footnotes[(e)].tags[1] | versions | latin |
| 0227 | footnotes[(e)].tags[2] | latin |  |
| 0227 | footnotes[(e)].text | _Josué 14:7._ Quatuoraginta annorum eram quando dimisit me Moyses… Hodie ostoginta quinque annorum sum, sic valens … | _Josué 14:7._ Quadraginta annorum eram quando misit me Moyses… Hodie octoginta quinque annorum sum, sic valens … |
| 0230 | footnotes[(c)].tags[0] | greek | hebrew |
| 0230 | footnotes[(c)].text | πλὴν Haza, ou Gaza. | עזה Haza, ou Gaza. |
| 0230 | footnotes[(d)].tags[1] | classical |  |
| 0230 | footnotes[(d)].text | Steph. μητρὶ τῶν φύρων Πέζαν ἐστὶς μαλία. | Steph. μεχρὶ νῦν σύροι Ἄζαν ἀυτὴν καλοῦσι. |
| 0232 | footnotes[(c)].text | נחל ארנון Voyez Drusius, sur ce passage. | מנחל ארנון Voyez Drusius, sur ce passage. |
| 0234 | footnotes[(a)].text | מדבר הערבה | ים הערבה |
| 0236 | footnotes[(a)].text | מבעל גד בבקעת הלבנון ועד ההר החלק העולה שעירה | מבעל גד בבקעה הלבנון ועד ההר החלק העולה שעירה |
| 0238 | footnotes[(e)].tags[1] | old-ref |  |
| 0240 | footnotes[(c)].text | Βασιλέα Δὼρ, τῆς ναφεδδώρ. | Βασιλέα Ἀδὼρ, τοῦ ναφαθδώρ. |
| 0240 | footnotes[(d)].text | 3 Rois 9:12-13. גליל וארץ | 3 Rois 9:12-13. בארץ גלול |
| 0240 | footnotes[(f)].text | גלגל לגוים les Septante, édition romaine : γαλιλαίας γωείμ. | גוים לגלגל les Septante, édition romaine : γωεὶμ τῆς γαλιλαίας. |
| 0241 | footnotes[(a)].tags[2] | abbrev |  |
| 0241 | footnotes[(a)].text | Strabo lib. 16. ὑπὸ φυλῶν ἐποικύμενα μικτῶν, Ἰδαίων, Φοινίκων, Ἀράβων, Αἰγυπτίων, ἐκτὸς αἰγυπτίων ἐθνῶν, ἐκ Ἀράβων, ἐκ φοινίκων; etc. | Strabon, livre 16. ὑπὸ φυλῶν οἰκούμενα μικτῶν, ἔκτε αἰγυπτίων ἐθνῶν, καὶ Ἀραβίων, καὶ φοινίκων ; οἱ οὗτοι γὰρ οἱ γαλιλαίαν ἔχοντες. |
| 0242 | footnotes[(a)].text | הארץ נשארה הרבה מאד לרשתה | והארץ נשארה הרבה מאד לרשתה |
| 0243 | footnotes[(c)].text | Josué 18:18. Et pertransibit usque ad tumulos qui sunt è regione ascensus Adommim. L'Hébreu : Usque ad Geliloth. etc. Et Josué 22:10. Ad tumulos Jordanis. L'Hébreu : Ad Gel… | Josué 18:18. Et pertransivit usque ad tumulos qui sunt è regione ascensus Adommim. L'Hébreu : Usque ad Geliloth. etc. Et Josué 22:10-11. Ad tumulos Jordanis. L'Hébreu : Ad Gel… |
| 0243 | footnotes[(f)].text | ימין השיחור אשר על פני מצרים ועד גבול עקרון | ימין השיחור אשר על פני מצרים ועל גבול עקרון |
| 0244 | footnotes[(c)].text | Dionys. Afer Σείρις δέτ᾽ αἰγλήεις καλέεται, ὃς δ᾽ ἐπώνυμος Ε᾽ναιέταιν τριβέβλα μετ᾽ ὄνομα τέλεσε βροτοῖς. | Dionys. Afer Σεῖρις ὑπ᾽ αἰθιόπων κικλήσεται, οἱ δὲ συήνης Ἐνναέται στρεφθέντι μετ᾽ οὔνομα νεῖλον ἔθεντο. |
| 0244 | footnotes[(d)].tags[3] | explanation |  |
| 0244 | footnotes[(d)].text | …es, livre 4. _Et viridem Ægyptum nigrâ facundat arenâ._ Sic notat : _nam antea Ni… | …es, livre 4. _Et viridem Ægyptum nigrâ fecundat arenâ._ Sic notat : _nam antea Ni… |
| 0244 | footnotes[(e)].text | Homère, Odyssée, Δ, vers 477. ὡς Αἰγύπτοιο διϊπετέος ποταμοῖο. | Homère, Odyssée, Δ. Ἂψ δ᾽ εἰς αἰγύπτοιο διϊπετέος ποταμοῖο στῆσα νέας. |
| 0244 | footnotes[(h)].tags[2] |  | abbrev |
| 0244 | footnotes[(h)].text | Νιγάραις ζεῦ Νείλου. Poëta quidam apud Athen. l. 5. | Αἰγύπτιε ζεῦ Νεῖλε. Poëta quidam apud Athen. l. 5. |
| 0245 | footnotes[(c)].text | Ierom. in Amos vi. _Ab Hemath usque ad torrentem, inter quam et pelusium rivus Nili, sive torrents ex Eremo veniens, mare ingreditur._ | Ierom. in Amos vi. _Ab Hemat usque Rinocoruram, inter quam et pelusium rivus Nili, sive torrens ex Eremo veniens, mare ingreditur._ |
| 0246 | footnotes[(d)].text | … flumina intrant in mare. L'Hébreu : כל הנחלים | … flumina intrant in mare. L'Hébreu : כל נחלים |
| 0247 | footnotes[(h)].tags[1] | uncertain |  |
| 0247 | footnotes[(h)].text | סרנים* | חמשת סרני פלשתים |
| 0253 | footnotes[(b)].text | נסיכי סוחון ישבי הארץ | נסכי סיחון ישבי הארץ |
| 0253 | footnotes[(e)].text | …ναν ἐν ῥομφαίᾳ ἐν τῇ τροπῇ. Alias ἐν τῇ φόνῳ. In impetu. | …ναν ἐν ῥομφαίᾳ ἐν τῇ τροπῇ. Alias ἐν τῇ ῥοπῇ. In impetu. |
| 0254 | footnotes[(a)].text | …: αἱ πόλεις καὶ αἱ ἐπαύλεις. Symmaque : κῶμαι καὶ ἀγροὶ αὐτῶν. | …: αἱ πόλεις καὶ αἱ ἐπαύλεις. Symmaque : πόλεις καὶ ἀγροὶ αὐτῶν. |
| 0254 | footnotes[(b)].tags[1] | fathers |  |
| 0254 | footnotes[(b)].tags[2] | versions |  |
| 0254 | footnotes[(b)].text | …hébreux : καὶ φέρεται ἀπ᾽ αὐτῆς ποταμὸς ἰὼν ἐπὶ τῷ Ἰορδάνην. | …hébreux : καὶ φέρεται ἀπ᾽ αὐτῆς ποταμὸς μέγιστος ἐπὶ τὸν Ἰορδάνην ἐκπίπτων. |
| 0256 | footnotes[(e)].text | צפון יתר ממלכות סיחון | וצפון יתר ממלכות סיחון |
| 0258 | footnotes[(a)].tags[1] | latin | greek |
| 0258 | footnotes[(a)].text | ראשי אבות המטות principes patrum tribuum. | ראשי אבות המטות ἄρχοντες πατριῶν φυλῶν. |
| 0260 | footnotes[(b)].tags[0] | greek | hebrew |
| 0260 | footnotes[(b)].tags[1] | versions | greek |
| 0260 | footnotes[(b)].tags[2] | uncertain | versions |
| 0260 | footnotes[(b)].text | [UNCERTAIN HEBREW] 70. περάσματα ἀντὶ τῶν κτήσεων ἀντὶ. | מגרשיהם למקניהם ולקנינם 70. τὰ προάστεια αὐτῶν τοῖς κτήνεσιν αὐτῶν. |
| 0262 | footnotes[(b)].text | Καὶ ἀπεκρίθησαν αὐτῷ λόγον κατὰ τὸν νοῦν. Les Septante, édition romaine : ἀπεκρί… | Καὶ ἀπεκρίθησαν αὐτῷ λόγον κατὰ τὸν νοῦν αὐτοῦ. Les Septante, édition romaine : ἀπεκρί… |
| 0262 | footnotes[(d)].text | ἐγὼ δὲ προσετέθην ἐπακολουθεῖν κυρίῳ. | ἐγὼ δὲ προσετέθην ἐπακολουθήσαι κυρίῳ. |
| 0263 | footnotes[(b)].tags[1] | uncertain |  |
| 0263 | footnotes[(c)].tags[1] | latin | abbrev |
| 0263 | footnotes[(c)].text | Voyez Drusius, Prætort. sacra. | Voyez Drusius, Proverb. sacra. |
| 0263 | footnotes[(d)].text | εἰς τὸ εἰσπορεύεσθαι, ἢ ἐκπορεύεσθαι. | εἰς τὸν πόλεμον ἐξελθεῖν, καὶ εἰσελθεῖν. |
| 0266 | footnotes[(a)].text | קרית ארבע Arboç. | קרית ארבע |
| 0266 | footnotes[(b)].tags[4] | explanation |  |
| 0266 | footnotes[(b)].text | …ques sur la Genèse, et Des lieux hébreux. | …ques sur la Genèse, et Des lieux hébreux, à Arbog. |
| 0267 | footnotes[(d)].text | שם חברון לפנים קרית ארבע האדם הגדל בענקי… | ושם חברון לפנים קרית ארבע האדם הגדל בענקי… |
| 0267 | footnotes[(g)].tags[2] | versions |  |
| 0267 | footnotes[(g)].tags[3] | explanation |  |
| 0267 | footnotes[(g)].text | καὶ τὸ ὄνομα χεβρὼν ἦν ἔμπροσθεν πόλις ἀρβοκ μητρόπολις τῶν ἐνακίμ ἐστιν. Il semble qu'ils aient lu au lieu de האדם | τὸ δὲ ὄνομα χεβρὼν τὸ πρότερον πόλις ἀρβαὸ μητρόπολις τῶν ἐνακὶμ ἄυτη. Il semble qu'ils aient lu העיר au lieu de האדם |
| 0269 | footnotes[(a)].text | מן הלשון המלח נגבה | מין הלשון הפנה נגבה |
| 0272 | footnotes[(b)].text | Ἐπὶ κατὰ Νότῳ γέ φάραγξι. | ἥ ἐστι κατὰ λίβα τῇ φάραγγι. |
| 0273 | footnotes[(e)].text | גיא בן | גי בן הנם |
| 0274 | footnotes[(b)].text | מעין מי נפתות | מעין מי נפתוח |
| 0275 | footnotes[(f)].text | ועבר תמנה 70. περιελεύσεται ἐπὶ λίβα. | ועבר תמנה 70. παρελεύσεται ἐπὶ λίβα. |
| 0275 | footnotes[(g)].text | ונסב הגבול אל כתף עקרון צפונה ותאר הגבול שכרונה | יצא הגבול אל כתף עקרון צפונה ותאר הגבול שקרונה |
| 0276 | footnotes[(f)].text | Deutéronome 6:7. ושננתם לבניך | Deutéronome 6:7. שננתם לבניך |
| 0277 | footnotes[(d)].text | קְנַז בֶּן אֲחִי כָלֵב | עתניאל בן קנז אחי כלב |
| 0278 | footnotes[(c)].text | ויהי בבואה ותסיתהו לשאול מאת אביה שדה ותצנח מעל החמור | ויהי בביאה ותסיתהו לשאול מאת אביה שדה וגו |
| 0279 | footnotes[(c)].text | Juges 4:21. ותצנח בארץ | Juges 4:21. תצנח בארץ |
| 0279 | footnotes[(g)].tags[3] | versions | latin |
| 0279 | footnotes[(g)].tags[4] | latin |  |
| 0279 | footnotes[(g)].tags[5] | explanation |  |
| 0279 | footnotes[(g)].text | … ἀπὸ τῆς ὄνου. Ils ont apparemment lu ותצעק, ingemuit, de même que Saint Jérôme, au lieu de ותצנח. Le Traducteur d'Origène lit : Exclamavit de monte, ἀπὸ τῆς ὄρους. | … ἀπὸ τῆς ὄνου. Ils ont apparemment lu ותאנח, ingemuit, de même que Saint Jérôme, au lieu de ותצנח. Le Traducteur d'Origène lit : Exclamavit de monte, ἀπὸ τοῦ ὄρους. |
| 0280 | footnotes[(c)].text | ארץ הנגב נתתני ונתתה לי גלות מים | כי ארץ נגב נתתני ונתתה לי גלות מים |
| 0280 | footnotes[(d)].text | ὅτι εἰς γῆν ναγὲβ δεδώκας μὲ ; δός μοι τὼ γολαθμαῒν | εἰς γῆν ναγὲβ δεδώκας μέ ; δὸς μοι τὴν γωλαθμαΐν |
| 0280 | footnotes[(e)].text | Symmaque : κτᾶσιν ἐν ὑψηλοτέροις, καὶ κτᾶσιν κατωτέροις. | Symmaque : κτᾶσιν ἐν ὑψηλοτέροις, καὶ κτῆσιν ἐν κοιλοτέροις. |
| 0284 | footnotes[(f)].text | בַּשְּׁפֵלָה אֶשְׁתָּאֹל | בשפלה אשתאול |
| 0287 | footnotes[(d)].tags[1] | bad-ref |  |
| 0289 | footnotes[(b)].tags[2] | versions | commentators |
| 0289 | footnotes[(b)].tags[3] | commentators |  |
| 0289 | footnotes[(b)].tags[4] | explanation |  |
| 0289 | footnotes[(b)].text | Les Imprimés portent _Rusia_, μίλια; et Saint Jérôme a lu _Raphain_ ; c'est ce qui a fait que ni Bonfrere … | Les Imprimés portent _Rufia_, ῥουφία ; et Saint Jérôme a lu _Raphaïm_ ; c'est ce qui a fait que ni Bonfrere … |
| 0289 | footnotes[(c)].text | τὸ ἔσχατον ἐκ ταύτης. | ἣ καὶ ὅριον ἐστι παλαιστίνης. |
| 0291 | footnotes[(b)].text | 2 Machabées 11:5 ἱερουσαλὴμ ἀπέχοντα ὡσεὶ σταδίους πέντε. | 2 Machabées 11:5 ἱεροσολύμων ἀπέχοντι ὡσεὶ σταδίους πέντε. |
| 0291 | footnotes[(i)].text | ארבע ou ארבה | ארבה ou ארבע |
| 0292 | footnotes[(d)].tags[1] | old-ref |  |
| 0295 | footnotes[(c)].tags[0] | verse | rabbis |
| 0295 | footnotes[(c)].tags[1] | rabbis | latin |
| 0295 | footnotes[(c)].tags[2] | latin |  |
| 0295 | footnotes[(c)].text | ℣. 21. Jebusæum autem habitatorem Jérusalem, non deleverunt filii Benjamin, habitavitque Jebusæus cum filiis Benjamin in Jérusalem, usque in præsentem diem. | ℣. 21. Jebusæum autem habitatorem Jerusalem, non deleverunt filii Benjamin, habitavitque Jebusæus cum filiis Benjamin in Jerusalem, usque in præsentem diem. |
| 0296 | footnotes[(b)].text | Joseph de Bello Jud. lib. 4 cap. 6. εἶχε τῇ ἴδιον κλείθρῳ ὑπὸ τῆς κάτω πόλεως. Et lib. 3. c. 5. παντελῶς ἦν ἀπαρτήτως δ' εχερίμω τὸ ὁμέ. quær. | Joseph de Bello Jud. lib. 4 cap. 6. εἴγε καὶ τῷ ἔθνει κλείουσι τινὲς ἤδη τὴν κοινὴν πόλιν. Et lib. 3. c. 5. πατρίῳ ἔθει πᾶν ἀπαραιτήτως δεχομένην τὸ ὁμόφυλον. |
| 0297 | footnotes[(b)].tags[0] | versions | hebrew |
| 0297 | footnotes[(b)].tags[1] | latin | versions |
| 0297 | footnotes[(b)].tags[2] |  | latin |
| 0297 | footnotes[(b)].text | … _Aquæ ejus._ L'Hébreu : _Aquæ Jericho._ | … _Aquæ ejus._ L'Hébreu : _Aquæ Jericho._ מי יריחו |
| 0297 | footnotes[(c)].tags[1] | uncertain |  |
| 0297 | footnotes[(c)].text | מי יריחו 4 Rois 2:19-20. | 4 Rois 2:19-20. |
| 0300 | footnotes[(a)].tags[2] | commentators | versions |
| 0300 | footnotes[(a)].tags[3] |  | commentators |
| 0300 | footnotes[(a)].text | Συριῶ αλ גבול סב. περιόδευεται τὸ ὅριον. Voyez Serarius ; Bonfrère… | ונסב הגבול. Les Septante : παρελεύσεται τὸ ὅριον. Voyez Serarius ; Bonfrère… |
| 0301 | footnotes[(a)].text | נחל קנה χαρραφὼν Κἀνὰ. | נחל קנה χειμαῤῥούν Κανὰ. |
| 0308 | footnotes[(a)].text | באשר יפגעו. נגשו | באשר יפגעון |
| 0308 | footnotes[(b)].tags[1] |  | abbrev |
| 0308 | footnotes[(b)].tags[2] |  | old-ref |
| 0308 | footnotes[(b)].text | 2. M cc. XII. 29. | 2. Macc. XII. 29. |
| 0308 | footnotes[(d)].text | …, livre 1, page 40. Σκύθαι τὴν Παλαιστίνων κατέδραμον· ἦς τὴν Βασὰν κατῴκησαν ἐξ ἀυτῶν κληθεῖσαν Σκυθόπολιν. | …, livre 1, page 40. Σκύθαι τὴν Παλαιστίνην κατέδραμον καὶ τὴν βαισάν κατήχον τὴν ἐξ ἀυτῶν κληθείσαν Σκυθόπολιν. |
| 0310 | footnotes[(a)].text | שלשת הפנת | שלשת הנפת |
| 0310 | footnotes[(b)].tags[1] |  | versions |
| 0310 | footnotes[(b)].text | τὸ τρίτον τῆς Ναφιτ καὶ τὰς κώμας αὐτῆς. | 70. τὸ τρίτον τῆς Ναφὲθ, καὶ τὰς κώμας ἀυτῆς. |
| 0310 | footnotes[(d)].text | …לא יכלו בני מנשה להוריש את הערים האלה ויואל הכנעני לשבת בארץ הזאת | …לא יכלו בני מנשה להוריש את הערים האלה ויאל הקנעני לשבת בארץ הזאת |
| 0311 | footnotes[(c)].text | διεγόγγυζον δῑ υἱοὶ Ιωσὴφ τῷ Ἰησοῦ λέγοντες. | ἀντεῖπαν δὲ υἱοὶ Ιωσὴφ τῷ Ἰησοῦ λέγοντες. |
| 0312 | footnotes[(d)].tags[1] | bad-ref |  |
| 0313 | footnotes[(a)].text | לא ימצא לנו ההר ורכב ברזל בכל הכנעני ישב בארץ העמק | לא ימצא לנו ההר ורכב ברזל בכל הכנעני ושב בארץ העמק |
| 0314 | footnotes[(a)].text | אשר בעמק יזרעאל | אשר בעמק יזראל |
| 0315 | footnotes[(a)].text | עם רב אתה וכח לך לא יהיה לך גורל אחד (vous la couperez.) והיה לך תוצאתיו כי אחד כי כי רכב ברזל הוא וכרתו תוריש את הכנעני (Les Septante et la Vulgate ont lu וכרתו) | עם רב אתה וכח לך לא יהיה לך גורל אחד כי הר יהיה לך כי יער הוא ובראתו (Les Septante et la Vulgate ont lu כרתתו vous la couperez.) והיה לך תוצאתיו כי תוריש את הכנעני |
| 0316 | footnotes[(b)].tags[0] |  | commentators |
| 0316 | footnotes[(b)].text | …oyez ce qu'on a dit sur la Genèse_ xiv. 8. _Usser. ad an. 2560._ | …oyez ce qu'on a dit sur la Genèse_ xiv. 18. _Et Usser. ad an. 2560._ |
| 0319 | footnotes[(a)].text | הארץ שבעה חלקים ויהודה יעמד על גבלו מנגד ובית יוסף יעמדו על גבלו מצפון ואתם תכתבו את | יהודה יעמד על גבלו מנגד ובית יאסף יעמד על גבלו מצפון ואתם תכתבו את הארץ שבעה חלקים |
| 0321 | footnotes[(a)].text | ויכתבו לערים לשבעה חלקים על ספר | ויכתבוה לערים לשבעה הלקים על ספר |
| 0322 | footnotes[(a)].text | קצה ההר | קצה הדר |
| 0322 | footnotes[(b)].text | אל גלילות אשר נכח מעלה אדמים | יצא אל גלילות אשר נכח מעלה אדמים |
| 0330 | footnotes[(b)].text | ἐπαύλεις. חצריהם | ἐπαύλεις. חצרים |
| 0334 | footnotes[(d)].text | חוף הים | ופנע כרמל הימה |
| 0334 | footnotes[(h)].text | …ivre 5, chapitre 17. Promontorium Carmelum, et in monte oppidum eodem nomine. | …ivre 5, chapitre 17. Promontorium Carmelium, et in monte oppidum eodem nomine. |
| 0335 | footnotes[(b)].tags[2] | old-ref |  |
| 0336 | footnotes[(b)].text | …uerre des Juifs, livre 2, chapitre 37. Saint Zabulon διείλουν δὲ ἀπὸ ἐθνῶν τὴν πτολεμαΐδα. | …uerre des Juifs, livre 2, chapitre 37. S. Σαβουλων, διορίζει δὲ ἀπὸ τοῦ ἔθνους τὴν πτόλεμαιδα. |
| 0336 | footnotes[(h)].tags[1] | abbrev | rabbis |
| 0336 | footnotes[(h)].tags[2] |  | classical |
| 0336 | footnotes[(h)].text | Lib. 3 de Bello, c. 4. Εἰς κάτω καλουμένην γαλιλαίαν ἀπὸ Τιβεριάδος, μέχρι χαβωλῶνος, ἣν τῇ πτολεμαΐδι, ἐπίκειμαι γῆθεν, τὸ μῆκος ἐκτετάμενα. | Josèphe, Guerre des Juifs, livre 3, chapitre 4. τῆς κάτω καλουμένης γαλιλαίας ἀπὸ Τιβεριάδος, μέχρι χαβουλώνης, ἐν τοῖς παραλίοις, πτολεμαΐς γείτον, τὸ μῆκος ἐκτείνεται. |
| 0336 | footnotes[(i)].tags[1] |  | greek |
| 0336 | footnotes[(i)].text | Abran, עברן Acran, עכרן etc. | Abran, עברן Acran, עכרן ἀκρὰν. |
| 0338 | footnotes[(h)].text | Strabon, livre 16. _Ὅμηρος δ᾽ οὐδὲ μνήμην τῆς Τύρου._ | Strabon, livre 16. _Ὅμηρος δὲ οὐδὲ μέμνηται τῆς Τύρου._ |
| 0339 | footnotes[(a)].text | Strabon, livre 16. τύρος ἐστὶν ὅλως νῆσος… συνῆπται δὲ χώματι πρὸς τὴν ἤπει… | Strabon, livre 16. τύρος ἐστὶν ὅλη νῆσος… συνῆπται δὲ χώματι πρὸς τὴν ἤπει… |
| 0339 | footnotes[(h)].tags[1] | abbrev | rabbis |
| 0339 | footnotes[(h)].text | Joseph ibidem pag. 1042. θύλας ἔχοντα τὸν εὐρύχωρον, τῆι τε χρυσῆι κιόνι, τὸν ἐν τῶι Διὸς, ἀνέθηκεν. | Josèphe, au même endroit, page 1042. οὗτος ἔχωσε τὸν εὐρύχωρον, τόν τε χρυσοῦν κίονα, τὸν ἐν τοῖς τοῦ Διὸς, ἀνέθηκεν. |
| 0340 | footnotes[(a)].text | Josèphe, Antiquités judaïques, livre 8. Τῶν παραχρῆμα ἡμῖν ἀποστελλόντων, ἢ διὰ τὸ νῆσον οἰκεῖν δεόμεθα, τροφῶν. | Josèphe, Antiquités judaïques, livre 8. ὅπως παράσχης ἡμῖν ἀντὶ τούτων σῖτον, οὗ διὰ τὸ νῆσον οἰκεῖν δεόμεθα, φροντίσον. |
| 0341 | footnotes[(c)].tags[0] | uncertain | hebrew |
| 0342 | footnotes[(a)].tags[1] | old-ref |  |
| 0342 | footnotes[(e)].tags[2] | latin | abbrev |
| 0342 | footnotes[(e)].tags[3] | abbrev |  |
| 0342 | footnotes[(e)].text | Eustat. Orat. de Laud Constant. etc. μέχρι τε Λίβανε καὶ Λ'φακων ἱδρυμένον. ἐν τῷ ὄρει τῷδε ἐν τῷ μέσω πόλεως, τελευτῶσιν ἐς τὸν ἐντὸς, ἄχρις δακρύων ἀφοσίωσις ἐν ἀκορίαις. | Eusèbe, Orat. de Laud. Constant. ἄλσος ἦν καὶ τέμενος ; τὸ δὲ ἦν ἔξω πάτου, τριοδώντε καὶ λεωφόρων ἐκτὸς, αἰσχρῳ δαίμονι ἀφροδίτης ἐν ἀκρορείας μέρει τοῦ λίβανου ἐν Ἀφάκαις ἱδρυμένον. |
| 0344 | footnotes[(b)].text | … Rome et dans les éditions d'Alde ; Καὶ Ἰαρδάνης ἀπὸ ἀνατολῶν ἡλίου. | … Rome et dans les éditions d'Alde ; Καὶ ὁ Ἰορδάνης ἀπὸ ἀνατολῶν ἡλίου. |
| 0344 | footnotes[(c)].tags[3] | explanation |  |
| 0344 | footnotes[(c)].text | ערי מבצר הצדים צר וחמת 70. והיו ערי מבצר הצדים צר וחמת Αἱ πόλεις αἱ τειχήρεις τῶν τυρίων, τύρος, καὶ Ἀμαθ. Ils ont au lieu de צורים | ערי מבצר הצידים צר וחמת 70. αἱ πόλεις τειχήρεις τῶν τυρίων, τύρος, καὶ ἄμμαθ. Ils ont lu צורים au lieu de צידים |
| 0348 | footnotes[(d)].text | ἐξέθλιψαν ἀπ᾽ αὐτῶν τὰ ὅρια τῆς μερίδος αὐτῶν. | καὶ ἔθλιψαν ἀπ᾽ αὐτῶν τὸ ὅριον τῆς μερίδος αὐτῶν. |
| 0348 | footnotes[(e)].tags[0] | greek | hebrew |
| 0348 | footnotes[(e)].tags[1] | uncertain | greek |
| 0348 | footnotes[(e)].text | ויקראו ללשם דן ἐκάλεσαν τὸ ὄνομα τῇ πόλει, Ἀδη. | ויקראו לשם דן ἐκάλεσαν τὸ ὄνομα τῇ λέσεν, Δάν. |
| 0349 | footnotes[(a)].tags[1] | explanation |  |
| 0349 | footnotes[(a)].text | תמנת חרס par une transposition de lettres, _Cherés, Serech_, ou _Sareh_. | תמנת סרח |
| 0350 | footnotes[(a)].tags[2] | uncertain |  |
| 0350 | footnotes[(b)].text | ὁ ἀγχιστεύων τὸ αἷμα. | ὑπὸ τοῦ ἀγχιστεύοντος τὸ αἷμα. |
| 0350 | footnotes[(c)].tags[1] | uncertain |  |
| 0350 | footnotes[(d)].text | …ttenuatus frater tuus vendiderit possessunculam suam, et voluerit propinquus eju… | …ttenuatus frater tuus vendiderit possessiunculam suam, et voluerit propinquus eju… |
| 0352 | footnotes[(b)].tags[1] | latin |  |
| 0352 | footnotes[(b)].text | וְדִבֶּר אֶת דְּבָרָיו. _verb. dicet verba sua._ | ודבר את דבריו |
| 0354 | footnotes[(a)].tags[1] | uncertain |  |
| 0354 | footnotes[(b)].tags[1] | uncertain |  |
| 0356 | footnotes[(a)].text | ראשי אבות הלוים 70. ἀρχιφύλου τῶν υἱῶν Λευὶ | ראשי אבות הלוים 70. ἀρχιπατριῶται τῶν υἱῶν Λευὶ |
| 0357 | footnotes[(b)].text | … super Israel, ad docendum et judicandum. | … super Israel, ad docendum et judicandum eos. |
| 0358 | footnotes[(a)].text | …bibus sunt, semper possunt redimi, 34. Si quis autem redimere non voluerit, quia possessio sempiterna est. | …bibus sunt, semper possunt redimi, 34. Suburbana autem earum non veneant, quia possessio sempiterna est. |
| 0358 | footnotes[(e)].text | Nombres 15:19-20. Cùm ergo itis in terram quam dabo vobis, et comederitis de panibus regionis illius, separabitis primitias Domino de cibis vestris, etc. Voyez aussi Deutéronome 12:11 ; 12:19. Cave ne derelinquas Leviten, i… | Nombres 15:19-20. Cùm veneritis in terram quam dabo vobis, et comederitis de panibus regionis illius, separabitis primitias Domino de cibis vestris, etc. Voyez aussi Deutéronome 12:12 ; 12:19. Cave ne derelinquas Leviten, i… |
| 0361 | footnotes[(b)].tags[1] | abbrev | title |
| 0361 | footnotes[(b)].text | Saint Jérôme, in lo is. | Saint Jérôme, Des lieux hébreux. |
| 0361 | footnotes[(b)].titles[0].fr |  | Des lieux hébreux |
| 0361 | footnotes[(b)].titles[0].original |  | De locis Hebraicis |
| 0363 | footnotes[(c)].tags[1] | latin |  |
| 0363 | footnotes[(c)].text | ויתנו להם את עיר מקלט הרצח. _Et dederunt eis civitatem interfectionis_. | ויתנו להם את עיר מקלט הרצח. |
| 0363 | footnotes[(d)].text | καὶ ἔδωκαν αὐτοῖς τὴν πόλιν φυγαδευτήριον τῶν φονευσάντων. | καὶ ἔδωκαν ἀυτοῖς τῆν πόλιν τοῦ φυγαδευτηρίου τὴν τοῦ φονεύοντος. |
| 0366 | footnotes[(a)].tags[2] | versions |  |
| 0366 | footnotes[(a)].tags[3] | explanation |  |
| 0366 | footnotes[(a)].text | …page 275. où l'on remarque que ces mots במדבר… ואת מקלט הרצח ne se lisent point dans quelques exempl… | …page 275. où l'on remarque que ces mots את עיר מקלט הרצח… במדבר ne se lisent point dans quelques exempl… |
| 0366 | footnotes[(d)].text | ומטה ראובן את בצר ואת מגרשיה ואת יהצה ואת מגרשיה ואת קדמות ואת מגרשיה ואת מופעת ואת מגרשיה ערים ארבע | ומטה ראובן את בצר ואת מגרשיה ואת יהצר ואת מגרשיה את קדמות ואת מגרשיה ואת מפעת ואת מגרשיה ערים ארבע |
| 0367 | footnotes[(a)].text | Καὶ πόλεις τῷ Ισραὴλ τὴν Ιεριχὼ ἐν τῆς φύλης Τυβὲν, τὴν πόλιν τῷ φυγαδευτήριον τῷ φονεύσαντος τὴν Βόσωρ ἐν τῇ ἐρήμῳ, τὰ ἀφωρισμένα ἀυτῆς, καὶ τὴν Ιαζὴρ, καὶ τὰ περισπόρια ἀυτῆς, καὶ τὴν Κέδων ἐν τῇ πεδινῇ, τὰ περισπόρια ἀυτῆς, καὶ τὴν Μαφὰ, καὶ τὰ περισπόρια ἀυτῆς, τέσσαρες πό… | Καὶ πόλεις τοῦ ἰορδάνου τὴν ἱεριχὼ ἐκ τῆς φύλης Τουβὴν, τὴν πόλιν τὸ φυγαδευτήριον τοῦ φονεύσαντος τὴν Βόσωρ καὶ τὰ περισπόρια ἀυτῆς, καὶ τὴν Ἰαζὴρ, καὶ τὰ περισπόρια ἀυτῆς, καὶ τὴν Κέδσων καὶ τὰ περισπόρια ἀυτῆς καὶ τὴν Μασφὰ, καὶ τὰ περισπόρια ἀυτῆς, τέσσαρες πό… |
| 0367 | footnotes[(b)].text | Deutéronome 4:43. במדבר בארץ המישר Et Josué 20:8. במדבר במישר Bosor in solitudine quæ sita est in terra campestri. Et Jérémie 48:21. | Deutéronome 4:43. במדבר בארץ המישר Bosor in solitudine quæ sita est in terra campestri. Et Josué 20:8. בצר במדבר במישר Bosor quæ sita est in campestri solitudine. Et Jérémie 48:21. |
| 0370 | footnotes[(a)].text | Juges 1:34. Arclavitque Amorrhæus filios Dan in monte, n… | Juges 1:34. Arctavitque Amorrhæus filios Dan in monte, n… |
| 0372 | footnotes[(a)].text | רנה לאחיכם | הניח לאחיכם |
| 0372 | footnotes[(f)].text | L'Hébreu אל אלהי הרוחות ; les Septante et tis τινες ἀυτῶν. | L'Hébreu אל אהליהם ; les Septante εἰς τοὺς ὄικους ἀυτῶν. |
| 0373 | footnotes[(b)].text | בנכסין סגיאין ובמקנה רב מאד בכסף וגו 70. ἐν χρήμασι πολλοῖς,… ἐν κτήσει ἀναρίθμῳ. | בנכסים רבים ובמקנה רב מאד בכסף ובזהב 70. ἐν χρήμασι πολλοῖς..... καὶ κτήνη πολλὰ σφόδρα, καὶ ἀργύριον καὶ χρυσόν. |
| 0375 | footnotes[(a)].tags[2] | title |  |
| 0375 | footnotes[(a)].tags[3] | abbrev |  |
| 0375 | footnotes[(a)].text | Joseph. Antiq. l. V. c. 1. Διάβδον ῦν τόν Ἰάρδανον, ᾤκισαν βωμὸν ὑψηλὸν… Βῶμον ὑπὲρ τῆς ὄχθης Ἰαρδάνου. | Josèphe, Antiquités, livre 5, chapitre 1. Διαβάσα οὖν τὸν ποταμόν ἥτε ρουβήλος φύλη… βωμὸν ὑπὲρ τῆς ὄχθης ἵδρυονται τοῦ Ἰορδάνου. |
| 0375 | footnotes[(a)].titles[0].fr | Antiq. l |  |
| 0375 | footnotes[(a)].titles[0].original | Antiquitates Judaicae |  |
| 0375 | footnotes[(b)].tags[1] | latin |  |
| 0375 | footnotes[(b)].text | Judai in Sederholam, dans Serarius. | Judæi in Sedersolam, dans Serarius. |
| 0375 | footnotes[(d)].tags[0] | verse |  |
| 0375 | footnotes[(d)].tags[1] | latin |  |
| 0375 | footnotes[(d)].text | Hic sed ℣. 14. | Hic ad ℣. 14. |
| 0375 | footnotes[(f)].text | מזבח גדול למראה | מזבח גדל למראה |
| 0376 | footnotes[(b)].text | נשיא אחד נשיא אחד לשבט מטות ישראל הוא ואיש ראש לבית אבותם בית אבותם המה לאלפי ישראל | עשרה נשאים עמו נשיא אחד נשיא אחד לבית אב לכל מטות ישראל ואיש ראש בית אבותם המה לאלפי ישראל |
| 0377 | footnotes[(d)].text | …ו את עון פעור אשר לא יטהרנו ממנו עד היום הזה | …ו את עון פעור אשר לא יטהרנו ממנו עד היום |
| 0379 | footnotes[(a)].tags[3] | explanation |  |
| 0379 | footnotes[(a)].text | והוא איש אחד לא גוע בעונו Saint Je-rôme a lu _uinam_ au lieu de לא _non_. | והוא איש אחד לא גוע בעונו Saint Jérôme a lu _utinam_ לו au lieu de לא _non_. |
| 0379 | footnotes[(b)].text | Καὶ ἦν εἷς ἐν μόνοις, μὴ ἕτερος ἀπέθανεν ἐν τῇ ἁμαρτίᾳ ἀυτῶ. | Καὶ οὗτος εἷς μόνος, μὴ οὗτος μόνος ἀπέθανε ἐν τῇ ἁμαρτία ἀυτοῦ. |
| 0379 | footnotes[(d)].text | ὁ Θεὸς, ὁ Θεὸς Κύριος ἦν. | ὁ Θεὸς ὁ Θεὸς Κύριός ἐστι. |
| 0379 | footnotes[(e)].text | להעלות עליו עולה ומנחה וגם לעשות עליו זבחי שלמים | להעלות עליו עולה ומנחה ועים לעשות עליו זבחי שלמים |
| 0382 | footnotes[(a)].text | למזבח כי עד הוא בינינו כי ה׳ האלהים | ויקראו למזבח כי עד הוא בינותינו כי יהוה האלהים |
| 0382 | footnotes[(b)].text | ἐπωνόμασεν τὸν βωμὸν, καὶ εἶπεν ὅτι μαρτύριόν ἐστιν ἀναμέσον ἀυτῶν, ὅτι κύριος ὁ Θεὸς ἀυτῶν ἐστι. Édition romaine : ἐπωνόμασεν Γαλαὰδ τῷ βωμῷ. | ἐπωνόμασαν τὸν βωμὸν, καὶ εἶπαν ὅτι μαρτύριόν ἐστι ἀναμέσον ἀυτῶν, ὅτι κύριος ὁ Θεὸς ἀυτῶν ἐστι. Édition romaine : ἐπωνόμασεν Ἰησοῦς τὸν βωμὸν. |
| 0384 | footnotes[(a)].tags[1] | explanation |  |
| 0384 | footnotes[(a)].text | …שארים האלה בנחלה לשבטיכם מן הירדן וכל הגוים אשר הכרתי והים הגדול מבוא השמש. Il y a une section dans ce Texte, il faut joindre le… | …שארים האלה בנחלה לשבטיכם מן הירדן וכל הגים אשר הכרתי והים הגדל מבוא השמש. Il y a une trajection dans ce Texte, il faut joindre le… |
| 0385 | footnotes[(a)].tags[0] | uncertain | hebrew |
| 0385 | footnotes[(c)].text | …nus, vocabit me, vir meus, et non vocabis me Baali. | …nus, vocabit me, vir meus, et non vocabit me Baali. |
| 0386 | footnotes[(c)].text | …miniscentur et convertentur ad Dominum. ויזכרו וישבו | …miniscentur et convertentur ad Dominum. יזכירו וישבו |
| 0386 | footnotes[(g)].text | Voyez Josèphe, Contre Apion, livre 1. ἐννοίας ἔχοντες ὁμοίας, | Voyez Josèphe, Contre Apion, livre 1. ξενικοὺς ὅρκους ὀμνύειν. |
| 0387 | footnotes[(b)].text | …פח ולמוקש ולשטט בצדיכם ולצנינים בעיניכם un filet. Saint Jérôme a lu פחח une fosse, au lieu de פח | …פח ולמוקש ולשטט בצדיכם ולצנינים בעיניכם Saint Jérôme a lu פחת une fosse, au lieu de פח un filet. |
| 0388 | footnotes[(b)].text | בכל לבבכם ובכל נפשכם ודעתם | וידעתם בכל לבבכם ובכל נפשכם |
| 0393 | footnotes[(a)].tags[1] | versions | greek |
| 0393 | footnotes[(a)].tags[2] | latin | versions |
| 0393 | footnotes[(a)].text | בעלי יריחו 70. habitatores Iericho. | בעלי יריחו 70. κατοικοῦντες Ἰεριχώ. |
| 0393 | footnotes[(b)].text | …, 39 ; 20:5 ; et 1 Rois 23:11-12. ou בעל עיר signifie les habitants d'une ville. | …, 39 ; 20:5 ; et 1 Rois 23:11-12. ou בעלי עיר signifie les habitants d'une ville. |
| 0394 | footnotes[(c)].text | הואלתי להלחם את הצרעה לפניכם ואגרש אותם מפניכם שני מלכי האמרי | ואשלח לפניכם את הצרעה ותגרש אותם מפניכם שני מלכי האמרי |
| 0395 | footnotes[(e)].tags[2] | old-ref |  |
| 0395 | footnotes[(e)].text | Vide Josué 22:2-3 et 23:3-4, 8. athæreatis Domino Deo vestro, quod fecisti… | Vide Josué 22:2-3 et 23:3-4, 8. adhæreatis Domino Deo vestro, quod fecisti… |
| 0396 | footnotes[(a)].tags[0] | rabbis | greek |
| 0396 | footnotes[(a)].tags[1] | latin | rabbis |
| 0396 | footnotes[(a)].tags[2] |  | latin |
| 0396 | footnotes[(a)].text | Philon, _de laudibus et clarissimis livre de Præmiis et pœnis._ | Philon, περὶ ἀποικίας _et clarissimè livre de Præmiis et pœnis._ |
| 0399 | footnotes[(b)].text | …tuus._ Lévitique 26:1. _Nec titulos erigatis, nec insignem lapidem ponetis in ter… | …tuus._ Lévitique 26:1. _Nec titulos erigetis, nec insignem lapidem ponetis in ter… |
| 0399 | footnotes[(e)].text | Genèse 35:4. _Infosdit ea subter Terebinthum, quæ est post … | Genèse 35:4. _Infodit ea subter Terebinthum, quæ est post … |
| 0400 | footnotes[(a)].text | והנה האבן הזאת תהיה בנו לעדה כי היא שמעה … | הנה האבן הזאת תהיה בנו לעדה כי היא שמעה … |
| 0401 | footnotes[(a)].text | פן תכחשׁון באלהיכם etc. | פן תכחשון באלהיכם |
| 0405 | footnotes[(b)].tags[1] | latin | commentators |
| 0405 | footnotes[(b)].tags[2] |  | latin |
| 0407 | footnotes[(c)].tags[0] | verse | versions |
| 0407 | footnotes[(c)].tags[1] | versions | latin |
| 0407 | footnotes[(c)].tags[2] | latin |  |
| 0407 | footnotes[(c)].tags[3] | explanation |  |
| 0407 | footnotes[(c)].text | …ans l'Hébreu du chapitre 2, verset 9. Thânnat-hares. | …ans l'Hébreu du chapitre 2, verset 9. Thamnat-hares. |
| 0408 | footnotes[(b)].text | תמנת סרח Thamnath-Saré. | תמנת סרח Thamnash-Saré. |
| 0409 | footnotes[(d)].text | …a fratres tuos, quam tuli de manu Amorrhæi in gladio et arcu meo. | …a fratres tuos, quam tuli de manu Amorrhai in gladio et arcu meo. |

## b816c4156 Write out the last Joshua abbreviations

17 fields.

| page | field | before | after |
|---|---|---|---|
| 0119 | footnotes[(a)].tags[1] | commentators | fathers |
| 0119 | footnotes[(a)].tags[2] | abbrev | classical |
| 0119 | footnotes[(a)].tags[3] |  | commentators |
| 0119 | footnotes[(a)].tags[4] |  | title |
| 0119 | footnotes[(a)].text | Vide Julian. l. 6. Epigr. apud Bonfr. Λαᾶν ὃς ἀμβλεῖαν θῆγε γένυν καλάμον. Idem Epigr. sequ. καὶ λίθος ἐυχιδέον θηγαλέος καλάμων. | Voyez Julien, Épigrammes, livre 6, chez Bonfrère. Λαᾶν ὃς ἀμβλεῖαν θῆγε γένυν καλάμον. Le même, épigramme suivante. καὶ λίθος ἐυχιδέον θηγαλέος καλάμων. |
| 0244 | footnotes[(h)].tags[2] | abbrev |  |
| 0244 | footnotes[(h)].text | Αἰγύπτιε ζεῦ Νεῖλε. Poëta quidam apud Athen. l. 5. | Αἰγύπτιε ζεῦ Νεῖλε. Un poète chez Athénée, livre 5. |
| 0263 | footnotes[(c)].tags[1] | abbrev |  |
| 0263 | footnotes[(c)].text | Voyez Drusius, Proverb. sacra. | Voyez Drusius, Proverbes sacrés. |
| 0296 | footnotes[(b)].tags[1] | latin | rabbis |
| 0296 | footnotes[(b)].tags[2] | abbrev | classical |
| 0296 | footnotes[(b)].text | Joseph de Bello Jud. lib. 4 cap. 6. εἴγε καὶ τῷ ἔθνει κλείουσι τινὲς ἤδη τὴν κοινὴν πόλιν. Et lib. 3. c. 5. πατρίῳ ἔθει πᾶν ἀπαραιτήτως δεχομένη… | Josèphe, Guerre des Juifs, livre 4, chapitre 6. εἴγε καὶ τῷ ἔθνει κλείουσι τινὲς ἤδη τὴν κοινὴν πόλιν. Et livre 3, chapitre 5. πατρίῳ ἔθει πᾶν ἀπαραιτήτως δεχομένη… |
| 0308 | footnotes[(b)].tags[1] | abbrev |  |
| 0308 | footnotes[(b)].tags[2] | old-ref |  |
| 0308 | footnotes[(b)].text | 2. Macc. XII. 29. | 2 Maccabées 12:29. |
| 0342 | footnotes[(e)].tags[2] | abbrev |  |
| 0342 | footnotes[(e)].text | Eusèbe, Orat. de Laud. Constant. ἄλσος ἦν καὶ τέμενος ; τὸ δὲ ἦν ἔξω πά… | Eusèbe, Discours à la louange de Constantin. ἄλσος ἦν καὶ τέμενος ; τὸ δὲ ἦν ἔξω πά… |

## 702d49414 Correct Joshua's words against the Vienna 1720 print

77 fields.

| page | field | before | after |
|---|---|---|---|
| 0067 | commentary[2].french_commentary | …« ge de trente, l'eau du Jourdain coupe les marais, qui s'étendent « | …« ge de trente, l'eau du Jourdain coupe ses marais, qui s'étendent « |
| 0068 | commentary[2].french_commentary | …nt les anciens habitants, et se mettant à leur place. La permission ou la promess… | …nt les anciens habitants, et se mettant en leur place. La permission ou la promess… |
| 0077 | commentary[2].french_commentary | …agnes de Moab ; c'est dans cette plaine qu'était la ville d'Abila, ou _Abel-satim_,… | …agnes de Moab ; c'est dans cette plaine où était la ville d'Abila, ou _Abel-satim_,… |
| 0078 | commentary[1].french_commentary | … second remarquable par son zèle et par la qualité de fils du grand Prêtre Eleaza… | … second remarquable par son zèle et par sa qualité de fils du grand Prêtre Eleaza… |
| 0079 | commentary[1].french_commentary | …auchée, dont la vie et le désordre auraient dû leur faire horreur ? et en quelle s… | …auchée, dont la vie et le désordre aurait dû leur faire horreur ? et en quelle s… |
| 0081 | commentary[1].french_commentary | …otius prend le terme de l'original dans la signification commune, pour une femme … | …otius prend le terme de l'original dans sa signification commune, pour une femme … |
| 0090 | commentary[3].french_commentary | …eu, ou à un pays ; il domine au ciel et sur la terre. Voilà la confession de cette … | …eu, ou à un pays ; il domine au ciel et en la terre. Voilà la confession de cette … |
| 0091 | commentary[2].french_commentary | Avant de s'engager envers Rahab par la religion du serment, ils exigent d'elle le secret ; qu'elle ne les découvrira point, ni avant, ni après leur fuite ; et qu'elle ne révélera à personne les conditions et le signal dont ils seront convenus, de peur que les autres citoyens de Jéricho en ayant connaissance, ne veuillent s'en servir, et qu'alors les Hébreux étant hors d'état de distinguer ce qui appartiendrait à Rahab, d'avec ce qui serait aux autres bourgeois, ils n'enveloppassent l'innocent avec le coupable ; celui à qui l'on aurait promis la vie, avec ceux à qui Dieu aurait ordonné de l'ôter. On voit ici comme dans plusieurs autres exemples de l'Écriture, les précautions et les réserves que les Anciens apportaient, avant de se lier par le serment, et de déclar… | Avant que de s'engager à Rahab par la religion du serment, ils exigent d'elle le secret ; qu'elle ne les découvrira point, ni avant, ni après leur fuite ; et qu'elle ne révélera à personne les conditions et le signal dont ils seront convenus, de peur que les autres citoyens de Jéricho en ayant connaissance, ne veuillent s'en servir, et qu'alors les Hébreux étant hors d'état de distinguer ce qui appartiendrait à Rahab, d'avec ce qui serait aux autres bourgeois, ils n'enveloppassent l'innocent avec le coupable ; celui à qui l'on aurait promis la vie, avec ceux à qui Dieu aurait ordonné de l'ôter. On voit ici comme dans plusieurs autres exemples de l'Écriture, les précautions et les réserves que les Anciens apportaient, avant que de se lier par le serment, et de déclar… |
| 0093 | commentary[1].french_commentary | …gnal. La suite peut assez naturellement le traduire en ce sens. _In fenestra per … | …gnal. La suite peut assez naturellement se traduire en ce sens. _In fenestra per … |
| 0101 | commentary[1].french_commentary | …tre, qu'ils passeront le Jourdain à pied sec. Ou plus simplement : Une preuve que le… | …tre, qu'ils passeront le Jourdain à pieds secs. Ou plus simplement : Une preuve que le… |
| 0116 | commentary[1].french_commentary | … tous les peuples cananéens ; et d'autres fois en particulier, pour les descendants d'Émor fils de Canaan : on sait qu'il y en avait en deçà et au-delà du Jourdain ; ceux d'au-delà de ce fleuve avaient été détruits par Moïse ; restaient ceux d'en deçà, qui sont désignés par _ceux qui d… | … tous les peuples cananéens ; et d'autrefois en particulier, pour les descendants d'Émor fils de Canaan : on sait qu'il y en avait en deçà et au-delà du Jourdain ; ceux d'au-delà de ce fleuve avaient été détruits par Moïse ; restaient ceux de deçà, qui sont désignés par _ceux qui d… |
| 0117 | commentary[2].french_translation | Ils furent tous abattus de frayeur, et tout découragés. | Ils furent tout abattus de frayeur, et tout découragés. |
| 0122 | commentary[3].french_commentary | Dans un endroit du camp de Galgal, auquel on donna ce nom à cause de l'événement. | Dans un endroit du camp de Galgal, à qui on donna ce nom à cause de l'événement. |
| 0127 | commentary[1].french_commentary | …s'ensuivrait pas qu'on n'eût mangé jusque-là que du vieux grain. Les Israélites tuèr… | …s'ensuivrait pas qu'on n'eût mangé jusqu'alors que du vieux grain. Les Israélites tuèr… |
| 0137 | commentary[1].french_commentary | …e l'armée, dans la place qu'ils avaient coutume de garder en marchant dans le désert. | …e l'armée, dans la place qu'ils avaient accoutumé de garder en marchant dans le désert. |
| 0137 | commentary[3].french_commentary | …l n'y avait que les prêtres qui eussent le droit d'en sonner dans ces rencontres, e… | …l n'y avait que les prêtres qui eussent droit d'en sonner dans ces rencontres, e… |
| 0144 | commentary[2].french_commentary | …mais ils en ont altéré les noms ;^{(e)} _Ozan_ (ou _Azozan_) _de Béthel l'ayant … | …mais ils en ont altéré les noms ;^{(e)} et _Ozan_ (ou _Azozan_) _de Béthel l'ayant … |
| 0147 | commentary[4].french_commentary | …dra Achan ; voilà cinq personnes pour un espace de 265 ans ; ainsi on ne peut gu… | …dra Achan ; voilà cinq personnes pour une espace de 265 ans ; ainsi on ne peut gu… |
| 0156 | commentary[2].french_commentary | …u de pierres, comme un monument éternel de son crime, de son ignominie et de son… | …u de pierres, comme un monument éternel et de son crime, de son ignominie et de son… |
| 0159 | commentary[3].french_commentary | …i on donne le nom de langue, à cause de la forme. C'est une conjecture un peu har… | …i on donne le nom de langue, à cause de sa forme. C'est une conjecture un peu har… |
| 0160 | commentary[2].french_commentary | …in, et il remarque que c'est de ce lieu que le Sauveur fait mention dans l'Évangile… | …in, et il remarque que c'est de ce lieu dont le Sauveur fait mention dans l'Évangile… |
| 0161 | commentary[2].french_commentary | …aucoup d'apparence que son supplice, et la confession ingénue lui méritèrent la m… | …aucoup d'apparence que son supplice, et sa confession ingénue lui méritèrent la m… |
| 0174 | commentary[3].french_commentary | …^{(f)} _jusqu'à ce qu'il ne leur en restât aucun de pris vif,_ ou d'échappé ; c'es… | …^{(f)} _jusqu'à ce qu'il ne leur en resta aucun de pris vif,_ ou d'échappé ; c'es… |
| 0174 | verses[20].french | …it semblant de fuir, et qui marchaient de côté du désert, tournèrent visage contr… | …it semblant de fuir, et qui marchaient du côté du désert, tournèrent visage contr… |
| 0176 | commentary[1].french_commentary | …t qu'on fit mourir le roi de Haï, avant de le pendre, parce que dans Israël on n… | …t qu'on fit mourir le roi de Haï, avant que de le pendre, parce que dans Israël on n… |
| 0176 | commentary[2].french_commentary | …et la célébration de la Pâque, et avant de commencer la guerre. Joseph ^{(g)} re… | …et la célébration de la Pâque, et avant que de commencer la guerre. Joseph ^{(g)} re… |
| 0182 | commentary[2].french_commentary | …rranée ; les peuples qui habitaient sur les côtes sont les Phéniciens, les Tyrien… | …rranée ; les peuples qui habitaient sur ses côtes sont les Phéniciens, les Tyrien… |
| 0194 | commentary[1].french_commentary | …ivent coupeurs de bois et puiseurs d'eau à toute l'assemblée._ Les Gabaonites auraient pu prévenir ce châtiment, en déclarant sincèrement qui ils étaient, et en se rendant de bonne foi ; ils sont traités comme ceux qui sont pris à la guerre, à qui on conserve la vie pour en tirer des services. On les oblige à servir toute la multitude, à fournir de l'eau et du bois au camp et au Tabernacle ; au camp, tandis qu'Israël y demeura, et dans les marches de l'armée ; au Tabernacle, aussitôt qu'il fut fixé en un lieu, et que les Israélites furent entrés dans leur partage. On croit que le service que les Gabaonites rendaient aux Israélites, n'était pas tout à fait gratuit ; ^{(a)} on les payait de leurs services ; mais ils ne pouvaient se dispenser de servir, et demeuraient dans la condition et dans le métier le plus bas et le plus méprisable ; les porteurs d'eau et les coupeurs de bois sont les plus m… | …ivent coupeurs de bois et puiseurs d'eaux à toute l'assemblée._ Les Gabaonites auraient pu prévenir ce châtiment, en déclarant sincèrement qui ils étaient, et en se rendant de bonne foi ; ils sont traités comme ceux qui sont pris à la guerre, à qui on conserve la vie pour en tirer des services. On les oblige à servir toute la multitude, à fournir de l'eau et du bois au camp et au Tabernacle ; au camp, tandis qu'Israël y demeura, et dans les marches de l'armée ; au Tabernacle, aussitôt qu'il fut fixé en un lieu, et que les Israélites furent entrés dans leur partage. On croit que le service que les Gabaonites rendaient aux Israélites, n'était pas tout à fait gratuit ; ^{(a)} on les payait de leurs services ; mais ils ne pouvaient se dispenser de servir, et demeuraient dans la condition et dans le métier le plus bas et le plus méprisable ; les porteurs d'eaux et les coupeurs de bois sont les plus m… |
| 0194 | commentary[2].french_commentary | …ués à l'anathème ; ou vous méritez toutes sortes de malédictions, pour nous avoir engagé… | …ués à l'anathème ; ou vous méritez toute sorte de malédictions, pour nous avoir engagé… |
| 0196 | commentary[1].french_commentary | …s étaient exercées par le peuple. C'étaient les Juifs qui portaient le bois au Temple, et on avait pourvu à ce qu'on n'y manquât pas d'eau, par des sources qu'on y conduisit. Jos… | …s étaient exercées par le peuple. C'était les Juifs qui portaient le bois au Temple, et on avait pourvu à ce qu'on n'y manquât pas d'eaux, par des sources qu'on y conduisit. Jos… |
| 0197 | commentary[1].french_translation | …ue le Seigneur aurait choisi, comme ils sont encore jusqu'à présent. | …ue le Seigneur aurait choisi, comme ils font encore jusqu'à présent. |
| 0197 | verses[27].french | …ue le Seigneur aurait choisi, comme ils sont encore jusqu'à présent. | …ue le Seigneur aurait choisi, comme ils font encore jusqu'à présent. |
| 0205 | commentary[1].french_commentary | …on ne saurait prendre trop de précautions pour lui ôter tout sujet de douter des … | …on ne saurait prendre trop de précaution pour lui ôter tout sujet de douter des … |
| 0205 | commentary[4].french_translation | Jamais jour ni avant, ni après, ne fut si long que celui… | Jamais jour ni devant, ni après, ne fut si long que celui… |
| 0207 | commentary[1].french_commentary | …retourna_, comme s'il y avait : _il voulait s'en retourner_ ; il se disposait à s'… | …retourna_, comme s'il y avait : _il voulut s'en retourner_ ; il se disposait à s'… |
| 0212 | commentary[2].french_commentary | …out la guerre et le feu, sans laisser de garnisons dans toutes les villes, de pe… | …out la guerre et le feu, sans laisser des garnisons dans toutes les villes, de pe… |
| 0213 | commentary[2].french_commentary | …e place. Il l'avait apparemment laissée de côté en venant de Lachis et d'Eglon à H… | …e place. Il l'avait apparemment laissée à côté en venant de Lachis et d'Eglon à H… |
| 0214 | commentary[1].french_commentary | … que ces villes étaient voisines de leur pays : et les villes que l'on place dan… | … que ces villes étaient voisines de leurs pays : et les villes que l'on place dan… |
| 0215 | commentary[1].french_commentary | …nvoya à toute la terre de Gessé, ou de Gosen, jusqu'aux confins de l'Éthiopie, c'… | …nvoya à toute la terre de Gessé, ou de Gessen, jusqu'aux confins de l'Éthiopie, c'… |
| 0224 | commentary[1].french_commentary | l'on ait établi un autre roi à sa place en son absence. On dit que c'é… | l'on ait établi un autre roi en sa place en son absence. On dit que c'é… |
| 0232 | commentary[1].french_commentary | …)} et en effet, il n'est jamais sans eau. Les Septante traduisent ici ^{(b)} _La… | …)} et en effet, il n'est jamais sans eaux. Les Septante traduisent ici ^{(b)} _La… |
| 0234 | commentary[3].french_commentary | …nt au-dessous, ou même les sources d'eau qui en sortaient. ^{(e)} L'Auteur Sacré… | …nt au-dessous, ou même les sources d'eaux qui en sortaient. ^{(e)} L'Auteur Sacré… |
| 0241 | commentary[1].french_commentary | …de Païens mêlés aux Juifs, ou parce que les habitants étaient des peuples ramassé… | …de Païens mêlés aux Juifs, ou parce que ses habitants étaient des peuples ramassé… |
| 0249 | commentary[2].french_commentary | … villes du nom d'Aphec, comme on l'a vu au chapitre précédent. ^{(a)} On croit que celle dont il est parlé à cet endroit était dans la tribu d'Aser.… | … villes du nom d'Aphec, comme on l'a vu sur le chapitre précédent. ^{(a)} On croit que celle dont il est parlé dans cet endroit était dans la tribu d'Aser.… |
| 0249 | commentary[3].french_commentary | …urdain et au commencement des montagnes de l'Hermon, au-dessous du passage ou de l'en… | …urdain et au commencement des montagnes Hermon, au-dessous du passage ou de l'en… |
| 0251 | verses[15].french | …e Moïse fit aux enfants de Ruben, selon les familles et ses maisons. | …e Moïse fit aux enfants de Ruben, selon ses familles et ses maisons. |
| 0258 | verses[1].latin | …derunt filii Israël in terra Chanaan, quod dederunt eis Eleazar Sacerdos et Josué … | …derunt filii Israël in terra Chanaan, quam dederunt eis Eleazar Sacerdos et Josué … |
| 0264 | commentary[2].french_commentary | …esse et sa valeur, il lui souhaita toutes sortes de bénédictions et de bonheur ; il pria… | …esse et sa valeur, il lui souhaita toute sorte de bénédictions et de bonheur ; il pria… |
| 0264 | commentary[3].french_commentary | …lot qui leur était échu ; c'était à eux de s'en mettre en possession, et d'en chasser les ennemis, s'ils y étaient … | …lot qui leur était échu ; c'était à eux à s'en mettre en possession, et à en chasser les ennemis, s'ils y étaient … |
| 0268 | commentary[1].french_commentary | Avant d'entrer dans l'examen de ce Chapitre, i… | Avant que d'entrer dans l'examen de ce Chapitre, i… |
| 0286 | commentary[4].french_commentary | … lisent que deux villes dans ce verset, à savoir _Sacarim et Gadera_. | … lisent que deux villes dans ce verset, savoir _Sacarim et Gadera_. |
| 0290 | commentary[4].french_commentary | … est fort différente d'une autre ville du même nom dans la tribu d'Issachar, dont… | … est fort différente d'une autre ville de même nom dans la tribu d'Issachar, dont… |
| 0290 | commentary[7].french_commentary | …aut l'entendre d'une seconde ville de Bessur, à mille pas d'Éleuthéropolis. Nous … | …aut l'entendre d'une seconde ville de Betsur, à mille pas d'Éleuthéropolis. Nous … |
| 0291 | commentary[1].french_commentary | …hâteau près de Jérusalem, fort différent des deux Betsurs, dont on a parlé : Mais Cellarius remarque fort bien qu'il faut que les nombres soient corrompus dans cet endroit du Texte des Machabées, puisque les mêmes Livres,^{(c)} et Joseph,^{(d)} parlent toujours de Betsur, comme d'une ville très forte, sur les frontières de la Judée, et de l'Idumée ; que Joseph qui nous a décrit avec tant d'exactitude Jérusalem, et tous ses environs, n'aurait pas manqué de nous parler du château de Betsur, s'il n'en eût été éloigné que de ci… | …hâteau près de Jérusalem, fort différente des deux Betsurs, dont on a parlé : Mais Cellarius remarque fort bien qu'il faut que les nombres soient corrompus dans cet endroit du Texte des Machabées, puisque les mêmes Livres,^{(c)} et Joseph,^{(d)} parlent toujours de Bessur, comme d'une ville très forte, sur les frontières de la Judée, et de l'Idumée ; que Joseph qui nous a décrit avec tant d'exactitude Jérusalem, et tous ses environs, n'aurait pas manqué de nous parler du château de Bessur, s'il n'en eût été éloigné que de ci… |
| 0292 | commentary[2].french_commentary | … Sel est la même que Ségor, qui échappa à l'incendie des autres villes criminelle… | … Sel est la même que Ségor, qui échappa de l'incendie des autres villes criminelle… |
| 0295 | commentary[1].french_commentary | … la tribu de Juda, et les Jébuséens avaient apparemment repris cette ville, et s'y… | … la tribu de Juda, et les Jébuséens avait apparemment repris cette ville, et s'y… |
| 0300 | commentary[2].french_translation | Tourne vers l'orient à Thanath-Silo. | Tourne vers l'orient à Thanath-Sélo. |
| 0305 | commentary[1].french_commentary | …partie de la même famille, un autre lot en deçà de ce fleuve. Les parts ne furent p… | …partie de la même famille, un autre lot au-deçà de ce fleuve. Les parts ne furent p… |
| 0305 | commentary[2].french_commentary | Le pays au-delà du Jourdain fut possédé par les descendant… | Le pays de delà le Jourdain fut possédé par les descendant… |
| 0308 | commentary[2].french_commentary | …ait à six cent stades de Jérusalem, qui sont environ 37. lieues ; on la place sur… | …ait à six cent stades de Jérusalem, qui font environ 37. lieues ; on la place sur… |
| 0314 | verses[17].french | …grandes forces. Vous ne serez pas obligés de vous contenter d'une seule part. | …grandes forces. Vous ne serez pas obligé de vous contenter d'une seule part. |
| 0315 | commentary[1].french_commentary | …u vous la couperez,) _et ses issues, ou les avenues seront à vous, lorsque vous a… | …u vous la couperez,) _et ses issues, ou ses avenues seront à vous, lorsque vous a… |
| 0318 | commentary[4].latin_quote | ELIGITE DE SINGULIS TRIBUS TERNOS VIROS. | ELIGITE DE SINGULIS TRIBUBUS TERNOS VIROS. |
| 0332 | commentary[5].french_translation | Le quatrième partage échut par sort, fut celui d'Issachar. | Le quatrième partage échu par sort, fut celui d'Issachar. |
| 0332 | verses[17].french | Le quatrième partage échut par sort, fut celui _de la tribu_ d'Iss… | Le quatrième partage échu par sort, fut celui _de la tribu_ d'Iss… |
| 0336 | commentary[6].french_commentary | …ibu d'Aser ; supposé pourtant que ce soient deux villes ; car il n'est pas sans ex… | …ibu d'Aser ; supposé pourtant que ce soit deux villes ; car il n'est pas sans ex… |
| 0357 | commentary[1].french_commentary | …ites, des Juges et des Maîtres, à qui il pouvait s'adresser dans ses difficultés, et qu'il pouvait consulter pour apprendre le vrai sens … | …ites, des Juges et des Maîtres, à qui ils pouvaient s'adresser dans leurs difficultés, et qu'ils pouvaient consulter pour apprendre le vrai sens … |
| 0366 | commentary[1].french_commentary | …aint Jérôme n'avait pas ce passage dans les exemplaires Hébreux, et que s'il l'a … | …aint Jérôme n'avait pas ce passage dans ses exemplaires Hébreux, et que s'il l'a … |
| 0378 | commentary[3].french_translation | …seul homme, et plût à Dieu que lui seul eût péri pour l'expiation de son crime. | …seul homme, et plût à Dieu que lui seul fût péri pour l'expiation de son crime. |
| 0378 | verses[20].french | …seul homme. Et plût à Dieu que lui seul eût péri pour l'expiation de son crime. | …seul homme. Et plût à Dieu que lui seul fût péri pour l'expiation de son crime. |
| 0380 | commentary[1].french_commentary | …on de leurs pères, on remarque toujours en eux, la vanité de vouloir passer pour u… | …on de leurs pères, on remarque toujours dans eux, la vanité de vouloir passer pour u… |
| 0389 | commentary[1].french_commentary | …_ ; les uns ^{(a)} à celles qui étaient en deçà du Jourdain ; les autres ^{(b)} au… | …_ ; les uns ^{(a)} à celles qui étaient au deçà du Jourdain ; les autres ^{(b)} au… |
| 0402 | commentary[1].french_commentary | …nussent la puissance du Seigneur, et qu'elles apprissent qu'il n'est pas aisé de com… | …nussent la puissance du Seigneur, et qu'ils apprissent qu'il n'est pas aisé de com… |
| 0403 | commentary[1].french_commentary | …r la force de sa grâce, par la vertu de la croix et par l'efficacité de sa vocati… | …r la force de sa grâce, par la vertu de sa croix et par l'efficacité de sa vocati… |
| 0404 | commentary[1].french_commentary | …ruitiers, ou des arbustes qui sont dans les champs. III. Il est permis de cueilli… | …ruitiers, ou des arbustes qui sont dans ses champs. III. Il est permis de cueilli… |
| 0405 | commentary[1].french_commentary | …-vous donc, et ne dites pas que vous le serez après ; car nous viendrons au plus … | …-vous donc, et ne dites pas que vous le ferez après ; car nous viendrons au plus … |
| 0409 | commentary[3].french_commentary | …n peu avant sa mort à Joseph par-dessus les autres frères. ^{(d)} On a expliqué s… | …n peu avant sa mort à Joseph par-dessus ses autres frères. ^{(d)} On a expliqué s… |

## 7898d2bcd Unify Joshua's proper names

20 fields.

| page | field | before | after |
|---|---|---|---|
| 0067 | footnotes[(d)].text | …Jourdain, et du même lac à la mer de Tiberiade, c'est-à-dire 120. stades. | …Jourdain, et du même lac à la mer de Tibériade, c'est-à-dire 120. stades. |
| 0074 | commentary[3].french_commentary | …le pays qui a été conquis sur les Rois Sehon et Og. | …le pays qui a été conquis sur les Rois Séhon et Og. |
| 0078 | commentary[1].french_commentary | … par sa qualité de fils du grand Prêtre Eleazar. Mais comme l'Écriture ne nous appr… | … par sa qualité de fils du grand Prêtre Éléazar. Mais comme l'Écriture ne nous appr… |
| 0089 | commentary[3].french_commentary | …ortes de la ville aussitôt que ceux de Jericho furent sortis pour aller après les… | …ortes de la ville aussitôt que ceux de Jéricho furent sortis pour aller après les… |
| 0090 | verses[10].french | …héens qui étaient au-delà du Jourdain, Sehon et Og, que vous avez fait mourir. | …héens qui étaient au-delà du Jourdain, Séhon et Og, que vous avez fait mourir. |
| 0090 | verses[10].latin | …rum regibus, qui erant trans Jordanem, Sehon et Og, quos interfecistis. | …rum regibus, qui erant trans Jordanem, Séhon et Og, quos interfecistis. |
| 0133 | commentary[2].french_commentary | …le ; les tribus de Ruben, de Gad, et Simeon les suivaient : après eux venaient le… | …le ; les tribus de Ruben, de Gad, et Siméon les suivaient : après eux venaient le… |
| 0174 | verses[20].french | … d'un autre ; surtout après que les Israëlites, qui avaient fait semblant de fuir… | … d'un autre ; surtout après que les Israélites, qui avaient fait semblant de fuir… |
| 0187 | verses[10].french | …éens, qui étaient au-delà du Jourdain, Sehon Roi d'Hesebon, et Og Roi de Basan, q… | …éens, qui étaient au-delà du Jourdain, Séhon Roi d'Hesebon, et Og Roi de Basan, q… |
| 0187 | verses[10].latin | …morrhæorum qui fuerunt trans Jordanem, Sehon Regi Hesebon, et Og Regi Basan, qui … | …morrhæorum qui fuerunt trans Jordanem, Séhon Regi Hesebon, et Og Regi Basan, qui … |
| 0229 | commentary[2].french_commentary | …te ville était à quatre milles selon Eusébe, ou huit milles de Diospolis, selon s… | …te ville était à quatre milles selon Eusèbe, ou huit milles de Diospolis, selon s… |
| 0255 | verses[27].french | …t de Saphon, et le reste du Royaume de Sehon Roi d'Hésebon : son pays se termine … | …t de Saphon, et le reste du Royaume de Séhon Roi d'Hésebon : son pays se termine … |
| 0255 | verses[27].latin | …ocoth, et Saphon reliquam partem regni Sehon Regis Hesebon : hujus quoque finis, … | …ocoth, et Saphon reliquam partem regni Séhon Regis Hesebon : hujus quoque finis, … |
| 0286 | commentary[2].french_commentary | …rim._ Elle est attribuée à Juda et à Simeon. On croit qu'il y avait deux villes d… | …rim._ Elle est attribuée à Juda et à Siméon. On croit qu'il y avait deux villes d… |
| 0287 | verses[41].french | Gideroth, Bethdagon, Naama et Maceda, qui toutes font seize villes avec le… | Gideroth, Bethdagon, Naama et Macéda, qui toutes font seize villes avec le… |
| 0287 | verses[41].latin | Et Gideroth et Bethdagon et Naama et Maceda ; civitates sedecim, et villæ earum. | Et Gideroth et Bethdagon et Naama et Macéda ; civitates sedecim, et villæ earum. |
| 0289 | footnotes[(b)].text | …haïm_ ; c'est ce qui a fait que ni Bonfrere ni Cellarius n'ont point entendu cet … | …haïm_ ; c'est ce qui a fait que ni Bonfrère ni Cellarius n'ont point entendu cet … |
| 0305 | commentary[1].french_commentary | …haut ; on croit que _Jési_ des Paralipoménes c'est le même que _Jazer_ du Livre d… | …haut ; on croit que _Jési_ des Paralipomènes c'est le même que _Jazer_ du Livre d… |
| 0308 | commentary[2].french_commentary | …e, au-dessous de sa sortie du lac de Tiberiade ; on lui donna le nom de Scytopoli… | …e, au-dessous de sa sortie du lac de Tibériade ; on lui donna le nom de Scytopoli… |
| 0330 | commentary[5].french_commentary | …it pas la situation de _Mérahala_. Bonfrere soutient que Zabulon ne s'étendait pa… | …it pas la situation de _Mérahala_. Bonfrère soutient que Zabulon ne s'étendait pa… |

## debe8f85e Check Joshua's changed references against the Vulgate

2 fields.

| page | field | before | after |
|---|---|---|---|
| 0195 | footnotes[(b)].text | 2 Paralipomènes 2:17-18 ; 13:2. | 2 Paralipomènes 2:17-18 ; 1 Paralipomènes 22:2. |
| 0227 | footnotes[(f)].text | Exode 23:29 ; Sagesse 12:10 et livre 12.) | Exode 23:29 ; Sagesse 12:10-12. |

## dfc94e7f1 Restore Joshua's missing passages, words and italics from the print

68 fields.

| page | field | before | after |
|---|---|---|---|
| 0066 | commentary[1].french_commentary | … contrariété ; par exemple qu'ils passeraient le Jourdain le troisième jour après leur décampement de Sethim ; préparez des vivres pour trois jours de marche, car le troisième jour de votre départ, vous passerez le Jourdain. Ou préparez des vivres, car dans trois jours vous vous approcherez du Jourdain pour le passer ;^{(c)} ou enfin ce commandement de faire provision de vivres ne fut publié que lorsqu'on fut arrivé sur le Jourdain ; ainsi il faudrait placer les ℣. 10. et 11. de ce chapitre après le ℣. 1. du chapitre 3. Ces divers sentiments ont leurs défenseurs. Le premier nous paraît le plus commode. Au reste il n'est pas extraordinaire de voir quelques légères transpositions dans les récits des Auteurs. | … contrariété ; par exemple qu'ils passeront le Jourdain le troisième jour après leur décampement de Sethim ; préparez des vivres pour trois jours de marche, car le troisième jour de votre départ, vous passerez le Jourdain. Ou préparez des vivres, car dans trois jours vous vous approcherez du Jourdain pour le passer ;^{(c)} ou enfin ce commandement de faire provision de vivres ne fut publié que lorsqu'on fut arrivé sur le Jourdain ; ainsi il faudrait placer les ℣. 10. et 11. de ce chapitre après le ℣. 1. du chapitre 3. Ces divers sentiments ont leurs défenseurs. Le premier nous paraît le plus commode. Au reste il n'est pas extraordinaire de voir quelques légères transpositions dans les récits des Auteurs sacrés. Comme ils écrivaient des choses très connues de leurs temps, ils n'avaient pas la même exactitude à remarquer précisément les menues circonstances, qu'auraient eu des Auteurs plus éloignés, et plus nouveaux. |
| 0069 | commentary[1].french_commentary | …ban au lieu du Liban, (et sous le nom d'Antiliban ils entendent les montagnes qui s'étend… | …ban au lieu du Liban, (et sous le nom d'_Antiliban_ ils entendent les montagnes qui s'étend… |
| 0071 | verses[6].latin | Confortare et esto robustissimus enim sorte divides populo huic terram… | Confortare et esto robustus enim sorte divides populo huic terram… |
| 0072 | verses[9].french | …point, et ne vous épouvantez point, car où que vous alliez, le Seigneur votre Dieu… | …point, et ne vous épouvantez point, car en quelque part que vous alliez, le Seigneur votre Dieu… |
| 0088 | commentary[1].french_commentary | …ers sa patrie : De plus elle était persuée des justes prétentions des Hébreux, e… | …ers sa patrie : De plus elle était persuadée des justes prétentions des Hébreux, e… |
| 0105 | commentary[1].french_commentary | … ce pays-là au commencement du printemps sont souvent marquées dans l'Écriture s… | … ce pays-là au commencement du printemps. Les pluies du printemps sont souvent marquées dans l'Écriture s… |
| 0106 | commentary[2].french_commentary | L'Hébreu porte :^{(e)} Dans la mer d'Araba, dans la mer de sel. Le nom d'Araba se trouve souvent dans l'Écriture, pour… | L'Hébreu porte :^{(e)} _Dans la mer d'Araba, dans la mer de sel._ Le nom d'_Araba_ se trouve souvent dans l'Écriture, pour… |
| 0116 | commentary[1].french_commentary | …ignifie en toute rigueur ni en deçà, ni au-delà, mais seulement _du côté_ ; et qu'on la met indifféremment pour en deçà et au-delà, suivant que la suite du discours l… | …ignifie en toute rigueur ni en deçà, ni en delà, mais seulement _du côté_ ; et qu'on la met indifféremment pour en deçà et deçà et delà, suivant que la suite du discours l… |
| 0119 | commentary[1].french_commentary | …n s'en servait aussi pour tailler les rouleaux des écrivains, ^{(a)} pour armer le… | …n s'en servait aussi pour tailler les roseaux des écrivains, ^{(a)} pour armer le… |
| 0129 | commentary[2].french_commentary | …} celui qui tira Israël de l'Égypte ; l'Ange de la face du Seigneur qui nous a sauvés, celui dont il est dit : ^{(e)} _Et le … | …} celui qui tira Israël de l'Égypte ; l'_Ange de la face du Seigneur qui nous a sauvés_, celui dont il est dit : ^{(e)} _Et le … |
| 0140 | commentary[1].french_commentary | …on brûle et on démolit la ville, on consume tout ce qu'on rencontre, à l'exceptio… | …on brûle et on démolit la ville, on consomme tout ce qu'on rencontre, à l'exceptio… |
| 0140 | verses[18].french | Mais pour vous, gardez-vous bien de toucher à rien de cette … | Mais pour vous, donnez-vous bien de toucher à rien de cette … |
| 0154 | commentary[1].french_commentary | …ssemblée. Le Syriaque l'entend de même. L'Hébreu simplement par, ^{(a)} _Préparez… | …ssemblée. Le Syriaque l'entend de même. Pagnin et Montanus traduisent l'Hébreu simplement par, ^{(a)} _Préparez… |
| 0158 | commentary[2].french_commentary | …is les uns veulent qu'ils aient été tissés de différentes couleurs, les autres qu… | …is les uns veulent qu'ils aient été tissus de différentes couleurs, les autres qu… |
| 0162 | commentary[1].french_commentary | … en le cachant ce jour-là. On sait que la violation du Sabbat fut autrefois punie dans le d… | … en le cachant ce jour-là. On sait que le violement du Sabbat fut autrefois punie dans le d… |
| 0164 | commentary[2].french_commentary | … sed palam et armatum populum Romanum, hôtes suos ulcisci_. Ils ne cherchaient po… | … sed palam et armatum populum Romanum, hostes suos ulcisci_. Ils ne cherchaient po… |
| 0172 | commentary[1].french_commentary | …e entreprise, et ayant aperçu de leur visage les Israélites qui fuyaient, se mirent… | …e entreprise, et ayant aperçu de leur ville les Israélites qui fuyaient, se mirent… |
| 0174 | verses[20].french | …squ'au ciel, ne purent plus fuir d'un côé ni d'un autre ; surtout après que les Israélites, qui avaient fait semblant de fuir, et qui marchaient du côté du désert, tournèrent visage contre eux, et attquèrent vivement ceux qui les poursuivai… | …squ'au ciel, ne purent plus fuir d'un côté ni d'un autre ; surtout après que les Israélites, qui avaient fait semblant de fuir, et qui marchaient du côté du désert, tournèrent visage contre eux, et attaquèrent vivement ceux qui les poursuivai… |
| 0183 | verses[4].french | …our mettre le vin, qui avaient été rompues et recousues ; | …our mettre le vin, qui avaient été rompus et recousus ; |
| 0196 | commentary[1].french_commentary | …ité. On lit dans Esdras ^{(c)} que l'on tira au sort pour l'offrande du bois, entre les _Prêtres, les Lévites et le … | …ité. On lit dans Esdras ^{(c)} que l'on _tira au sort pour l'offrande du bois_, entre les _Prêtres, les Lévites et le … |
| 0197 | chapter_summary | Gabaon est affligée par cinq Rois Cananéens : Josué va p… | Gabaon est assiégée par cinq Rois Cananéens : Josué va p… |
| 0197 | commentary[2].french_commentary | Les Septante au lieu d'Adonisédec, lisent _Adonibesech_, qui est le nom d… | Les Septante au lieu d'_Adonisédec_, lisent _Adonibesech_, qui est le nom d… |
| 0199 | commentary[4].french_commentary | … fort connue dans l'Écriture ; c'est là qu'Amasias, roi de Juda, fut mis à mort pa… | … fort connue dans l'Écriture ; c'est là où'Amasias, roi de Juda, fut mis à mort pa… |
| 0200 | commentary[3].french_commentary | Le nom d'Amorrhéens se met souvent au lieu de _Cananéens_. … | Le nom d'_Amorrhéens_ se met souvent au lieu de _Cananéens_. … |
| 0206 | commentary[2].french_commentary | …ni, et de sa protection toute-puissante. | …ni, et de sa protection toute-puissante. Le Caldéen traduit : _En sorte que l'oraison d'un homme fut reçue devant le Seigneur._ |
| 0209 | verses[25].french | …rainte, ayez de la fermeté, armez vous du courage ; car c'est ainsi que le Seigne… | …rainte, ayez de la fermeté, armez vous de courage ; car c'est ainsi que le Seigne… |
| 0211 | verses[31].french | …à Lachis avec tout Israël ; et ayant posé son armée autour de la ville, il comme… | …à Lachis avec tout Israël ; et ayant posté son armée autour de la ville, il comme… |
| 0212 | commentary[2].french_commentary | …s ; mais après ce premier feu, ceux qui avaient échappé au péril, retournant dans leurs villes, n… | …s ; mais après ce premier feu, ceux qui étaient échappé du péril, retournant dans leurs villes, n… |
| 0213 | commentary[1].french_commentary | …famine. Mais Dieu permit qu'ils en laissassent beaucoup dans le pays sans les rédui… | …famine. Mais Dieu permit qu'ils en laissèrent beaucoup dans le pays sans les rédui… |
| 0223 | commentary[2].french_commentary | pour les rendre inutiles à tout outrage, et surtout à la guerre. Dieu ne vo… | pour les rendre inutiles à tout ouvrage, et surtout à la guerre. Dieu ne vo… |
| 0229 | commentary[4].french_commentary | … passée en proverbe. Les Israélites avouaient eux-mêmes qu'en comparaison de ces h… | … passée en proverbe. Les Israélites avouent eux-mêmes qu'en comparaison de ces h… |
| 0229 | verses[22].french | …m dans le pays des enfants d'Israël, hormis les villes de Gaza, de Geth, et d'Azot… | …m dans le pays des enfants d'Israël, hors les villes de Gaza, de Geth, et d'Azot… |
| 0232 | commentary[1].french_commentary | … grecs ^{(d)} lisent _Aroër_, au lieu d'Arnon. | … grecs ^{(d)} lisent _Aroër_, au lieu d'_Arnon_. |
| 0252 | commentary[1].french_commentary | ou _Jassa_, ou Debus, ou Dibon, elle fut donnée aux Lév… | ou _Jassa_, ou _Jasa_ ; ville située entre Médaba et Debus, ou Dibon, elle fut donnée aux Lév… |
| 0255 | commentary[1].french_commentary | mée sur le bord méridional de l'Arnon, vis-à-vis d'Aroër, ville de la tribu de… | tuée sur le bord méridional de l'Arnon, vis-à-vis, ou presque vis-à-vis d'Aroër, ville de la tribu de… |
| 0256 | verses[30].french | …e Jaïr, qui sont dans le pays de Basan, au nombre de soixante. | …e Jaïr, qui sont dans le pays de Basan, _au nombre_ de soixante. |
| 0262 | commentary[3].french_commentary | …son guide et lui. Les Septante : ^{(d)} _J'ai continué à suivre le Seigneur,_ ou, _j'ai résolu de le suivre._ | …son guide et lui. Les Septante : ^{(d)} J'ai continué à suivre le Seigneur, ou, j'ai résolu de le suivre. |
| 0268 | commentary[1].french_commentary | …mportance pour les anciens Hébreux tant avant qu'après la captivité, puisqu'il co… | …mportance pour les anciens Hébreux tant devant qu'après la captivité, puisqu'il co… |
| 0272 | commentary[3].french_commentary | …qui est placée vis-à-vis de la montée d'Adommim. J'aimerais mieux prendre _Galgal_, ou … | …qui est placée vis-à-vis de la montée d'_Adommim_. J'aimerais mieux prendre _Galgal_, ou … |
| 0272 | commentary[5].french_commentary | … sur les confins de Juda et de Benjamin. | … sur les confins de Juda et de Benjamin. C'était une simple fontaine, et non pas une ville. |
| 0273 | commentary[1].french_commentary | ou enfin la fontaine du champ du Foulon, C'était une simple fontaine, et non pas une ville, dont il est quelquefois parlé dans l'É… | ou la fontaine du Foulon, ou enfin la fontaine du champ du Foulon, dont il est quelquefois parlé dans l'É… |
| 0279 | commentary[2].french_commentary | …demandait. D'autres, ^{(f)} _Elle attendait étant montée sur son âne_. les Septan… | …demandait. D'autres, ^{(f)} _Elle attendit étant montée sur son âne_. les Septan… |
| 0282 | commentary[2].french_commentary | Je pense que c'est la même qu'Assemona, où les Israélites campèrent dans le dé… | Je pense que c'est la même qu'_Assemona_, où les Israélites campèrent dans le dé… |
| 0290 | commentary[6].french_commentary | …ant ℣. 10. Comme cette ville était frontalière des Philistins, ils s'en rendirent … | …ant ℣. 10. Comme cette ville était frontière des Philistins, ils s'en rendirent … |
| 0290 | verses[58].french | Halhul, Bethsur, Gédor, | Halhul, Bessur, Gédor, |
| 0295 | commentary[1].french_commentary | …ant au même Chapitre^{(c)} on nous dit, que les enfants de Benjamin ne chassèrent point les Jébuséens de Jérusalem ; mais que les Jébuséens y demeurèrent avec eux jusqu'aujourd'hui. Enfin nous voyons que longtemps après, … | …ant au même Chapitre^{(c)} on nous dit, _que les enfants de Benjamin ne chassèrent point les Jébuséens de Jérusalem ; mais que les Jébuséens y demeurèrent avec eux jusqu'aujourd'hui._ Enfin nous voyons que longtemps après, … |
| 0304 | commentary[2].french_translation | La tribu de Manassé eut dix portions, entre le pays de Galaad et de Basan. | La tribu de Manassé eut dix portions, outre le pays de Galaad et de Basan. |
| 0305 | commentary[1].french_commentary | …rquer en disant, qu'on partagea le pays en deçà du Jourdain en dix parts, sans com… | …rquer en disant, qu'on partagea le pays de deçà du Jourdain en dix parts, sans com… |
| 0308 | verses[11].french | …bitants de Thenac avec leurs villages ; et la troisième partie de la ville de No… | …bitants de Thenac avec leurs villages ; les habitants de Mageddo avec leurs villages ; et la troisième partie de la ville de No… |
| 0319 | commentary[1].french_commentary | …uppose avec assez de raison, qu'on joignait à ces députés d'habiles Arpenteurs, o… | …uppose avec assez de raison, qu'on joignit à ces députés d'habiles Arpenteurs, o… |
| 0329 | commentary[1].french_commentary | Nous croyons que c'est la même qu'Asemona, Josué 15:4. et Nombres 34:4-5. | Nous croyons que c'est la même qu'_Asemona_, Josué 15:4. et Nombres 34:4-5. |
| 0329 | verses[6].french | Beth-lebaoth, Sarohen, qui toutes sont treize villes avec leurs villages. | Beth-lebaoth, Sarohen, qui _toutes_ sont treize villes avec leurs villages. |
| 0336 | commentary[4].french_commentary | …e sa Vie, sous le nom du village de Chabolo ; ^{(g)} et il dit ailleurs ^{(h)} qu… | …e sa Vie, sous le nom du village de Chabalo ; ^{(g)} et il dit ailleurs ^{(h)} qu… |
| 0342 | commentary[2].french_commentary | … selon toutes les apparences la ville d'Aphec dans la Célésyrie au-delà de l'Antiliba… | … selon toutes les apparences la ville d'_Aphec_ dans la Célésyrie au-delà de l'Antiliba… |
| 0351 | commentary[1].french_commentary | … sang du pécheur_. Et ailleurs : ^{(b)} _Je vous louerai, Seigneur, qui me donnez la vengeance de mes ennemi… | … sang du pécheur_. Et ailleurs : ^{(b)} Je vous louerai, Seigneur, _qui me donnez la vengeance de mes ennemi… |
| 0363 | commentary[4].french_commentary | … la tribu d'Éphraïm. Quant à la ville d'Eltheco, ou _Eltecon_, ou _Eltecé_, nous en avo… | … la tribu d'Éphraïm. Quant à la ville d'_Eltheco_, ou _Eltecon_, ou _Eltecé_, nous en avo… |
| 0364 | verses[26].french | …th, qui étaient dans un degré inférieur aux _Prêtres_. | …th, qui étaient dans un degré inférieur _aux Prêtres_. |
| 0374 | commentary[2].french_commentary | …laad pour tout le pays des Israélites d'au-delà du Jourdain, comme on met ailleurs … | …laad pour tout le pays des Israélites d'de delà du Jourdain, comme on met ailleurs … |
| 0376 | commentary[2].french_commentary | …t chef de maison des pères dans les milliers d'Israël._ C'est-à-dire, tous les députés étaient chefs des principales familles des tribus ; ce n'étaient pas les Princes des tribus, mais les chefs de quelques-unes des grandes familles de la tribu, ou même de quelques-unes des principales villes d'Israël ; car ce nom de _milliers d'Israël_, se dit quelquefois ^{(c)} d… | …t chef de maison des pères dans les milles d'Israël._ C'est-à-dire, tous les députés étaient chefs des principales familles des tribus ; ce n'étaient pas les Princes des tribus, mais les chefs de quelques-unes des grandes familles de la tribu, ou même de quelques-unes des principales villes d'Israël ; car ce nom _de milles d'Israël_, se dit quelquefois ^{(c)} d… |
| 0377 | commentary[2].french_commentary | …'aujourd'hui ? Il semble que Phinées veuille implicitement leur faire ce reproche. P… | …'aujourd'hui ? Il semble que Phinées veut implicitement leur faire ce reproche. P… |
| 0388 | verses[15].french | …ous a donnée, et qu'il vous fasse périr malheureusement. | …ous a donnée, et qu'il vous fasse périr _malheureusement_. |
| 0389 | commentary[1].chapter | 23 | 24 |
| 0389 | commentary[1].french_translation | None | Josué assembla toutes les tribus d'Israël, et fit venir les Anciens et les Princes. |
| 0389 | commentary[1].latin_quote | None | CONGREGAVITQUE JOSUE OMNES TRIBUS ISRAEL.... ET VOCAVIT MAJORES NATU AC PRINCIPES. |
| 0389 | commentary[1].verse_ref | 16 | 1 |
| 0398 | verses[25].french | Josué fit donc alliance _de la part du_ Seigneur en ce jour-là avec le peuple, et il lui… | Josué fit donc alliance _de la part du Seigneur_ en ce jour-là avec le peuple, et il lui… |
| 0400 | verses[27].french | …e pierre que vous voyez vous servira de monument et de témoignage qu'elle a entendu toutes les… | …e pierre que vous voyez vous servira de _monument et de_ témoignage qu'elle a entendu toutes les… |
| 0403 | commentary[1].french_commentary | …ar la vertu de sa croix et par l'efficacité de sa vocation, a su attirer tout le mo… | …ar la vertu de sa croix et par l'efficace de sa vocation, a su attirer tout le mo… |

## d4ca49cec Settle Joshua's open references and doubtful Latin

459 fields.

| page | field | before | after |
|---|---|---|---|
| 0066 | reference_decisions[0].book |  | josue |
| 0066 | reference_decisions[0].chapter |  | 1 |
| 0066 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0066 | reference_decisions[0].text |  | versets 10 |
| 0066 | reference_decisions[0].verse |  | 10 |
| 0066 | reference_decisions[1].book |  | josue |
| 0066 | reference_decisions[1].chapter |  | 1 |
| 0066 | reference_decisions[1].field |  | commentary[0].french_commentary |
| 0066 | reference_decisions[1].text |  | ℣. 10 |
| 0066 | reference_decisions[1].verse |  | 10 |
| 0067 | reference_decisions[0].aside |  | other_work |
| 0067 | reference_decisions[0].field |  | footnotes[3].text |
| 0067 | reference_decisions[0].text |  | chapitre 9 |
| 0067 | reference_decisions[0].why |  | Josephus, Jewish War |
| 0074 | reference_decisions[0].book |  | josue |
| 0074 | reference_decisions[0].chapter |  | 1 |
| 0074 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0074 | reference_decisions[0].text |  | ℣. 1 |
| 0074 | reference_decisions[0].verse |  | 1 |
| 0083 | language_decisions[0].field |  | footnotes[0].text |
| 0083 | language_decisions[0].lang |  | la |
| 0083 | language_decisions[0].text |  | Volens eripere eum, etc |
| 0088 | reference_decisions[0].book |  | josue |
| 0088 | reference_decisions[0].chapter |  | 2 |
| 0088 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0088 | reference_decisions[0].text |  | ℣. 6 |
| 0088 | reference_decisions[0].verse |  | 6 |
| 0094 | reference_decisions[0].book |  | josue |
| 0094 | reference_decisions[0].chapter |  | 3 |
| 0094 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0094 | reference_decisions[0].text |  | ℣. 2 |
| 0094 | reference_decisions[0].verse |  | 2 |
| 0100 | reference_decisions[0].book |  | josue |
| 0100 | reference_decisions[0].chapter |  | 3 |
| 0100 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0100 | reference_decisions[0].text |  | ℣. 17 |
| 0100 | reference_decisions[0].verse |  | 17 |
| 0100 | reference_decisions[1].book |  | josue |
| 0100 | reference_decisions[1].chapter |  | 4 |
| 0100 | reference_decisions[1].field |  | commentary[0].french_commentary |
| 0100 | reference_decisions[1].text |  | ℣. 9 |
| 0100 | reference_decisions[1].verse |  | 9 |
| 0100 | reference_decisions[2].book |  | josue |
| 0100 | reference_decisions[2].chapter |  | 3 |
| 0100 | reference_decisions[2].field |  | commentary[0].french_commentary |
| 0100 | reference_decisions[2].text |  | ℣. 15 |
| 0100 | reference_decisions[2].verse |  | 15 |
| 0107 | reference_decisions[0].book |  | josue |
| 0107 | reference_decisions[0].chapter |  | 4 |
| 0107 | reference_decisions[0].field |  | commentary[2].french_commentary |
| 0107 | reference_decisions[0].text |  | ℣. 3. 5. 8. 9. 10. du Chapitre suivant |
| 0107 | reference_decisions[0].verse |  | 3 |
| 0115 | language_decisions[0].field |  | commentary[0].french_commentary |
| 0115 | language_decisions[0].text |  | Lorichius Adamarius |
| 0118 | language_decisions[0].field |  | footnotes[7].text |
| 0118 | language_decisions[0].lang |  | la |
| 0118 | language_decisions[0].text |  | Mollia qui ruptâ secuit genitalia testâ |
| 0119 | reference_decisions[0].aside |  | other_work |
| 0119 | reference_decisions[0].field |  | footnotes[6].text |
| 0119 | reference_decisions[0].text |  | chapitre 28 |
| 0119 | reference_decisions[0].why |  | Diaz |
| 0127 | language_decisions[0].field |  | footnotes[3].text |
| 0127 | language_decisions[0].lang |  | la |
| 0127 | language_decisions[0].text |  | is est Aquila ex conject |
| 0130 | reference_decisions[0].book |  | josue |
| 0130 | reference_decisions[0].chapter |  | 6 |
| 0130 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0130 | reference_decisions[0].text |  | ℣. 2. du chapitre suivant |
| 0130 | reference_decisions[0].verse |  | 2 |
| 0132 | reference_decisions[0].book |  | josue |
| 0132 | reference_decisions[0].chapter |  | 5 |
| 0132 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0132 | reference_decisions[0].text |  | Chapitre précédent, ℣. 13 |
| 0132 | reference_decisions[0].verse |  | 13 |
| 0135 | reference_decisions[0].book |  | josue |
| 0135 | reference_decisions[0].chapter |  | 6 |
| 0135 | reference_decisions[0].field |  | footnotes[3].text |
| 0135 | reference_decisions[0].text |  | ℣. 16 |
| 0135 | reference_decisions[0].verse |  | 16 |
| 0139 | reference_decisions[0].book |  | josue |
| 0139 | reference_decisions[0].chapter |  | 6 |
| 0139 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0139 | reference_decisions[0].text |  | ℣. 5 |
| 0139 | reference_decisions[0].verse |  | 5 |
| 0139 | reference_decisions[1].book |  | josue |
| 0139 | reference_decisions[1].chapter |  | 6 |
| 0139 | reference_decisions[1].field |  | commentary[1].french_commentary |
| 0139 | reference_decisions[1].text |  | ℣. 10 |
| 0139 | reference_decisions[1].verse |  | 10 |
| 0168 | reference_decisions[0].book |  | josue |
| 0168 | reference_decisions[0].chapter |  | 8 |
| 0168 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0168 | reference_decisions[0].text |  | ℣. 13 |
| 0168 | reference_decisions[0].verse |  | 13 |
| 0169 | reference_decisions[0].book |  | josue |
| 0169 | reference_decisions[0].chapter |  | 8 |
| 0169 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0169 | reference_decisions[0].text |  | ℣. 10 |
| 0169 | reference_decisions[0].verse |  | 10 |
| 0171 | reference_decisions[0].book |  | josue |
| 0171 | reference_decisions[0].chapter |  | 8 |
| 0171 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0171 | reference_decisions[0].text |  | ℣. 25 |
| 0171 | reference_decisions[0].verse |  | 25 |
| 0173 | reference_decisions[0].book |  | 1-kings |
| 0173 | reference_decisions[0].chapter |  | 17 |
| 0173 | reference_decisions[0].field |  | footnotes[1].text |
| 0173 | reference_decisions[0].text |  | ℣. 45 |
| 0173 | reference_decisions[0].verse |  | 45 |
| 0173 | reference_decisions[0].why |  | the verse quoted is David's word to Goliath |
| 0185 | reference_decisions[0].book |  | josue |
| 0185 | reference_decisions[0].chapter |  | 9 |
| 0185 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0185 | reference_decisions[0].text |  | ℣. 12 |
| 0185 | reference_decisions[0].verse |  | 12 |
| 0186 | reference_decisions[0].book |  | josue |
| 0186 | reference_decisions[0].chapter |  | 9 |
| 0186 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0186 | reference_decisions[0].text |  | ℣. 7 |
| 0186 | reference_decisions[0].verse |  | 7 |
| 0195 | reference_decisions[0].book |  | josue |
| 0195 | reference_decisions[0].chapter |  | 9 |
| 0195 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0195 | reference_decisions[0].text |  | ℣. 21 |
| 0195 | reference_decisions[0].verse |  | 21 |
| 0199 | reference_decisions[0].book |  | josue |
| 0199 | reference_decisions[0].chapter |  | 9 |
| 0199 | reference_decisions[0].field |  | footnotes[3].text |
| 0199 | reference_decisions[0].text |  | chapitre 9:3 |
| 0199 | reference_decisions[0].verse |  | 3 |
| 0203 | reference_decisions[0].book |  | josue |
| 0203 | reference_decisions[0].chapter |  | 10 |
| 0203 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0203 | reference_decisions[0].text |  | ℣. 13 |
| 0203 | reference_decisions[0].verse |  | 13 |
| 0216 | reference_decisions[0].book |  | josue |
| 0216 | reference_decisions[0].chapter |  | 11 |
| 0216 | reference_decisions[0].field |  | footnotes[8].text |
| 0216 | reference_decisions[0].text |  | ℣. 10 |
| 0216 | reference_decisions[0].verse |  | 10 |
| 0219 | reference_decisions[0].book |  | josue |
| 0219 | reference_decisions[0].chapter |  | 11 |
| 0219 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0219 | reference_decisions[0].text |  | verset 22 |
| 0219 | reference_decisions[0].verse |  | 22 |
| 0223 | language_decisions[0].field |  | footnotes[3].text |
| 0223 | language_decisions[0].lang |  | la |
| 0223 | language_decisions[0].text |  | Sidon artifex vitri, Thebarumque Bœtiarum parens |
| 0236 | reference_decisions[0].book |  | josue |
| 0236 | reference_decisions[0].chapter |  | 7 |
| 0236 | reference_decisions[0].field |  | commentary[2].french_commentary |
| 0236 | reference_decisions[0].text |  | chapitre 7 |
| 0237 | reference_decisions[0].book |  | josue |
| 0237 | reference_decisions[0].chapter |  | 19 |
| 0237 | reference_decisions[0].field |  | commentary[2].french_commentary |
| 0237 | reference_decisions[0].text |  | chapitre 19:4 |
| 0237 | reference_decisions[0].verse |  | 4 |
| 0238 | reference_decisions[0].book |  | josue |
| 0238 | reference_decisions[0].chapter |  | 12 |
| 0238 | reference_decisions[0].field |  | commentary[4].french_commentary |
| 0238 | reference_decisions[0].text |  | ℣. 22 |
| 0238 | reference_decisions[0].verse |  | 22 |
| 0239 | reference_decisions[0].book |  | josue |
| 0239 | reference_decisions[0].chapter |  | 12 |
| 0239 | reference_decisions[0].field |  | commentary[4].french_commentary |
| 0239 | reference_decisions[0].nth |  | 2 |
| 0239 | reference_decisions[0].text |  | ℣. 18 |
| 0239 | reference_decisions[0].verse |  | 18 |
| 0239 | reference_decisions[1].book |  | josue |
| 0239 | reference_decisions[1].chapter |  | 12 |
| 0239 | reference_decisions[1].field |  | commentary[4].french_commentary |
| 0239 | reference_decisions[1].text |  | ℣. 23 |
| 0239 | reference_decisions[1].verse |  | 23 |
| 0249 | reference_decisions[0].book |  | josue |
| 0249 | reference_decisions[0].chapter |  | 13 |
| 0249 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0249 | reference_decisions[0].text |  | ℣. 5 |
| 0249 | reference_decisions[0].verse |  | 5 |
| 0259 | reference_decisions[0].book |  | josue |
| 0259 | reference_decisions[0].chapter |  | 18 |
| 0259 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0259 | reference_decisions[0].text |  | chapitre 18 |
| 0262 | language_decisions[0].field |  | footnotes[4].text |
| 0262 | language_decisions[0].lang |  | la |
| 0262 | language_decisions[0].text |  | Dominus juravit et ait |
| 0264 | reference_decisions[0].book |  | josue |
| 0264 | reference_decisions[0].chapter |  | 11 |
| 0264 | reference_decisions[0].field |  | commentary[2].french_commentary |
| 0264 | reference_decisions[0].text |  | chapitre 11 |
| 0264 | reference_decisions[1].book |  | judges |
| 0264 | reference_decisions[1].chapter |  | 1 |
| 0264 | reference_decisions[1].field |  | commentary[2].french_commentary |
| 0264 | reference_decisions[1].text |  | ℣. 9 |
| 0264 | reference_decisions[1].verse |  | 9 |
| 0265 | reference_decisions[0].book |  | josue |
| 0265 | reference_decisions[0].chapter |  | 15 |
| 0265 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0265 | reference_decisions[0].text |  | chapitre 15:13 |
| 0265 | reference_decisions[0].verse |  | 13 |
| 0270 | reference_decisions[0].book |  | numbers |
| 0270 | reference_decisions[0].chapter |  | 32 |
| 0270 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0270 | reference_decisions[0].text |  | chapitre 32:8 |
| 0270 | reference_decisions[0].verse |  | 8 |
| 0270 | reference_decisions[1].aside |  | other_work |
| 0270 | reference_decisions[1].field |  | footnotes[2].text |
| 0270 | reference_decisions[1].text |  | Abdias, chapitres 2 |
| 0270 | reference_decisions[1].why |  | Saint Jerome on Abdias, his own books |
| 0271 | language_decisions[0].field |  | footnotes[0].text |
| 0271 | language_decisions[0].lang |  | la |
| 0271 | language_decisions[0].text |  | Eusèbe, In Carca, quod malè confundit cum Carcar Juges 8 |
| 0272 | reference_decisions[0].book |  | josue |
| 0272 | reference_decisions[0].chapter |  | 18 |
| 0272 | reference_decisions[0].field |  | commentary[2].french_commentary |
| 0272 | reference_decisions[0].text |  | chapitre 18:18 |
| 0272 | reference_decisions[0].verse |  | 18 |
| 0276 | language_decisions[0].field |  | commentary[3].french_commentary |
| 0276 | language_decisions[0].text |  | Kariat Senna |
| 0277 | language_decisions[0].field |  | commentary[1].french_commentary |
| 0277 | language_decisions[0].lang |  | la |
| 0277 | language_decisions[0].text |  | Nil agit exemplum litem quod lite resolvit |
| 0277 | reference_decisions[0].book |  | judges |
| 0277 | reference_decisions[0].chapter |  | 1 |
| 0277 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0277 | reference_decisions[0].text |  | ℣. 13 |
| 0277 | reference_decisions[0].verse |  | 13 |
| 0279 | language_decisions[0].field |  | footnotes[4].text |
| 0279 | language_decisions[0].lang |  | la |
| 0279 | language_decisions[0].text |  | Confixit se super asinum |
| 0279 | reference_decisions[0].book |  | judges |
| 0279 | reference_decisions[0].chapter |  | 1 |
| 0279 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0279 | reference_decisions[0].text |  | ℣. 14 |
| 0279 | reference_decisions[0].verse |  | 14 |
| 0280 | language_decisions[0].field |  | commentary[1].french_commentary |
| 0280 | language_decisions[0].lang |  | la |
| 0280 | language_decisions[0].text |  | Golgot superiorem, et Golgot inferiorem |
| 0281 | reference_decisions[0].book |  | josue |
| 0281 | reference_decisions[0].chapter |  | 21 |
| 0281 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0281 | reference_decisions[0].text |  | chapitre 21:15 |
| 0281 | reference_decisions[0].verse |  | 16 |
| 0281 | reference_decisions[0].why |  | printed 21:15; Jeta stands at Josue 21:16 |
| 0284 | reference_decisions[0].book |  | 2-esdras |
| 0284 | reference_decisions[0].chapter |  | 11 |
| 0284 | reference_decisions[0].field |  | commentary[2].french_commentary |
| 0284 | reference_decisions[0].text |  | Esdras 11:29 |
| 0284 | reference_decisions[0].verse |  | 29 |
| 0285 | language_decisions[0].field |  | commentary[4].french_commentary |
| 0285 | language_decisions[0].text |  | Thano, Ilathot, et Meani |
| 0285 | language_decisions[1].field |  | commentary[4].french_commentary |
| 0285 | language_decisions[1].text |  | Zano, Adiathaïm et Enaim |
| 0285 | reference_decisions[0].book |  | josue |
| 0285 | reference_decisions[0].chapter |  | 15 |
| 0285 | reference_decisions[0].field |  | commentary[4].french_commentary |
| 0285 | reference_decisions[0].text |  | ℣. 34 |
| 0285 | reference_decisions[0].verse |  | 34 |
| 0286 | language_decisions[0].field |  | commentary[8].french_commentary |
| 0286 | language_decisions[0].text |  | Bosedoth et Ideadalea |
| 0286 | language_decisions[1].field |  | commentary[9].french_commentary |
| 0286 | language_decisions[1].text |  | Chabra, Maches, Machos |
| 0286 | language_decisions[2].field |  | commentary[9].french_commentary |
| 0286 | language_decisions[2].text |  | Chabba, Chamas, Chaslos |
| 0287 | language_decisions[0].field |  | commentary[5].french_commentary |
| 0287 | language_decisions[0].text |  | Jana, et Nasib |
| 0287 | language_decisions[1].field |  | commentary[6].french_commentary |
| 0287 | language_decisions[1].text |  | Ceila, Aciezi, Cesib, Bathesan, Alem |
| 0287 | language_decisions[2].field |  | commentary[6].french_commentary |
| 0287 | language_decisions[2].text |  | Mareza, Edom |
| 0291 | commentary[1].french_commentary | et dont il est si souvent parlé dans les… | ^{(a)} et dont il est si souvent parlé dans les… |
| 0291 | language_decisions[0].field |  | commentary[2].french_commentary |
| 0291 | language_decisions[0].text |  | Théco, Ephrata |
| 0291 | language_decisions[1].field |  | commentary[2].french_commentary |
| 0291 | language_decisions[1].text |  | Bethléem, Phagor, et Oëthan, Coulon, Thatam, Tobis, Carem, Galem, Thether, Manocho |
| 0293 | language_decisions[0].field |  | commentary[0].french_commentary |
| 0293 | language_decisions[0].text |  | Thaco, Ephrata |
| 0293 | language_decisions[1].field |  | commentary[0].french_commentary |
| 0293 | language_decisions[1].text |  | Bethléem, Phagor, Athan, Culon, Tami, Soris, Ceram, Gallim, Bether, et Manocho |
| 0293 | reference_decisions[0].book |  | josue |
| 0293 | reference_decisions[0].chapter |  | 15 |
| 0293 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0293 | reference_decisions[0].text |  | ℣. 34 |
| 0293 | reference_decisions[0].verse |  | 34 |
| 0293 | reference_decisions[1].book |  | josue |
| 0293 | reference_decisions[1].chapter |  | 15 |
| 0293 | reference_decisions[1].field |  | commentary[0].french_commentary |
| 0293 | reference_decisions[1].text |  | ℣. 56 |
| 0293 | reference_decisions[1].verse |  | 56 |
| 0293 | reference_decisions[2].book |  | josue |
| 0293 | reference_decisions[2].chapter |  | 15 |
| 0293 | reference_decisions[2].field |  | commentary[0].french_commentary |
| 0293 | reference_decisions[2].nth |  | 1 |
| 0293 | reference_decisions[2].text |  | ℣. 55 |
| 0293 | reference_decisions[2].verse |  | 55 |
| 0293 | reference_decisions[3].book |  | josue |
| 0293 | reference_decisions[3].chapter |  | 15 |
| 0293 | reference_decisions[3].field |  | commentary[0].french_commentary |
| 0293 | reference_decisions[3].text |  | ℣. 23 |
| 0293 | reference_decisions[3].verse |  | 23 |
| 0293 | reference_decisions[4].book |  | josue |
| 0293 | reference_decisions[4].chapter |  | 15 |
| 0293 | reference_decisions[4].field |  | commentary[0].french_commentary |
| 0293 | reference_decisions[4].text |  | ℣. 24 |
| 0293 | reference_decisions[4].verse |  | 24 |
| 0293 | reference_decisions[5].book |  | josue |
| 0293 | reference_decisions[5].chapter |  | 15 |
| 0293 | reference_decisions[5].field |  | commentary[0].french_commentary |
| 0293 | reference_decisions[5].nth |  | 2 |
| 0293 | reference_decisions[5].text |  | ℣. 55 |
| 0293 | reference_decisions[5].verse |  | 55 |
| 0294 | language_decisions[0].field |  | commentary[0].french_commentary |
| 0294 | language_decisions[0].text |  | et Zamri, Ethan, Eman, Chalcal et Dara |
| 0294 | reference_decisions[0].book |  | josue |
| 0294 | reference_decisions[0].chapter |  | 15 |
| 0294 | reference_decisions[0].field |  | footnotes[0].text |
| 0294 | reference_decisions[0].text |  | Versets 32 |
| 0294 | reference_decisions[0].verse |  | 32 |
| 0295 | reference_decisions[0].book |  | judges |
| 0295 | reference_decisions[0].chapter |  | 1 |
| 0295 | reference_decisions[0].field |  | footnotes[2].text |
| 0295 | reference_decisions[0].text |  | ℣. 21 |
| 0295 | reference_decisions[0].verse |  | 21 |
| 0295 | reference_decisions[0].why |  | Judges 1:21, the book of the note's passage |
| 0298 | reference_decisions[0].book |  | josue |
| 0298 | reference_decisions[0].chapter |  | 16 |
| 0298 | reference_decisions[0].field |  | commentary[3].french_commentary |
| 0298 | reference_decisions[0].text |  | ℣. 5 |
| 0298 | reference_decisions[0].verse |  | 5 |
| 0298 | reference_decisions[1].book |  | josue |
| 0298 | reference_decisions[1].chapter |  | 16 |
| 0298 | reference_decisions[1].field |  | commentary[3].french_commentary |
| 0298 | reference_decisions[1].text |  | ℣. 7 |
| 0298 | reference_decisions[1].verse |  | 7 |
| 0302 | reference_decisions[0].book |  | judges |
| 0302 | reference_decisions[0].chapter |  | 1 |
| 0302 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0302 | reference_decisions[0].text |  | ℣. 29 |
| 0302 | reference_decisions[0].verse |  | 29 |
| 0308 | reference_decisions[0].book |  | josue |
| 0308 | reference_decisions[0].chapter |  | 17 |
| 0308 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0308 | reference_decisions[0].text |  | versets 10 |
| 0308 | reference_decisions[0].verse |  | 10 |
| 0308 | reference_decisions[1].book |  | josue |
| 0308 | reference_decisions[1].chapter |  | 17 |
| 0308 | reference_decisions[1].field |  | commentary[0].french_commentary |
| 0308 | reference_decisions[1].text |  | ℣. 11 |
| 0308 | reference_decisions[1].verse |  | 11 |
| 0315 | reference_decisions[0].book |  | josue |
| 0315 | reference_decisions[0].chapter |  | 17 |
| 0315 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0315 | reference_decisions[0].text |  | ℣. 15 |
| 0315 | reference_decisions[0].verse |  | 15 |
| 0316 | reference_decisions[0].book |  | josue |
| 0316 | reference_decisions[0].chapter |  | 18 |
| 0316 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0316 | reference_decisions[0].text |  | ℣. 3 |
| 0316 | reference_decisions[0].verse |  | 3 |
| 0323 | reference_decisions[0].book |  | josue |
| 0323 | reference_decisions[0].chapter |  | 15 |
| 0323 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0323 | reference_decisions[0].text |  | ℣. 5 |
| 0323 | reference_decisions[0].verse |  | 5 |
| 0324 | language_decisions[0].field |  | commentary[3].french_commentary |
| 0324 | language_decisions[0].text |  | Gabaa Benjamin |
| 0328 | reference_decisions[0].book |  | josue |
| 0328 | reference_decisions[0].chapter |  | 19 |
| 0328 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0328 | reference_decisions[0].text |  | ℣. 6 |
| 0328 | reference_decisions[0].verse |  | 6 |
| 0329 | commentary[3].french_commentary | …est nommée Bathuël, 1 Paralipomènes 4:300. On examinera ailleurs si c'est la même… | …est nommée Bathuël, 1 Paralipomènes 4:30. On examinera ailleurs si c'est la même… |
| 0333 | reference_decisions[0].book |  | josue |
| 0333 | reference_decisions[0].chapter |  | 21 |
| 0333 | reference_decisions[0].field |  | commentary[7].french_commentary |
| 0333 | reference_decisions[0].text |  | chapitre 21:29 |
| 0333 | reference_decisions[0].verse |  | 29 |
| 0337 | language_decisions[0].field |  | commentary[2].french_commentary |
| 0337 | language_decisions[0].lang |  | la |
| 0337 | language_decisions[0].text |  | Bacchus amat montes |
| 0337 | language_decisions[1].field |  | footnotes[3].text |
| 0337 | language_decisions[1].lang |  | la |
| 0337 | language_decisions[1].text |  | Cana usque ad Sidon majorem |
| 0343 | reference_decisions[0].book |  | josue |
| 0343 | reference_decisions[0].chapter |  | 15 |
| 0343 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0343 | reference_decisions[0].text |  | ℣. 62 |
| 0343 | reference_decisions[0].verse |  | 62 |
| 0345 | language_decisions[0].field |  | commentary[0].french_commentary |
| 0345 | language_decisions[0].text |  | et Hasor |
| 0346 | reference_decisions[0].book |  | judges |
| 0346 | reference_decisions[0].chapter |  | 1 |
| 0346 | reference_decisions[0].field |  | commentary[2].french_commentary |
| 0346 | reference_decisions[0].text |  | ℣. 35 |
| 0346 | reference_decisions[0].verse |  | 35 |
| 0346 | reference_decisions[1].book |  | josue |
| 0346 | reference_decisions[1].chapter |  | 19 |
| 0346 | reference_decisions[1].field |  | footnotes[5].text |
| 0346 | reference_decisions[1].text |  | ℣. 3 |
| 0346 | reference_decisions[1].verse |  | 3 |
| 0355 | language_decisions[0].field |  | commentary[1].french_commentary |
| 0355 | language_decisions[0].lang |  | la |
| 0355 | language_decisions[0].text |  | Dispeream si |
| 0356 | language_decisions[0].field |  | commentary[0].french_commentary |
| 0356 | language_decisions[0].text |  | Caath, Gerson, et Mérari |
| 0361 | language_decisions[0].field |  | commentary[4].french_commentary |
| 0361 | language_decisions[0].text |  | Asa et Tany |
| 0362 | language_decisions[0].field |  | commentary[2].french_commentary |
| 0362 | language_decisions[0].text |  | et Bahurim |
| 0365 | language_decisions[0].field |  | commentary[2].french_commentary |
| 0365 | language_decisions[0].text |  | Remmono et Thabor |
| 0365 | reference_decisions[0].book |  | josue |
| 0365 | reference_decisions[0].chapter |  | 19 |
| 0365 | reference_decisions[0].field |  | commentary[2].french_commentary |
| 0365 | reference_decisions[0].text |  | ℣. 15 |
| 0365 | reference_decisions[0].verse |  | 15 |
| 0366 | reference_decisions[0].book |  | josue |
| 0366 | reference_decisions[0].chapter |  | 21 |
| 0366 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0366 | reference_decisions[0].text |  | ℣. 34 |
| 0366 | reference_decisions[0].verse |  | 34 |
| 0379 | language_decisions[0].field |  | commentary[1].french_commentary |
| 0379 | language_decisions[0].text |  | El, Elohim, Jéhovah |
| 0389 | commentary[2].chapter | 23 | 24 |
| 0389 | commentary[2].verse_ref | 16 | 1 |
| 0390 | commentary[1].chapter | 23 | 24 |
| 0390 | commentary[1].verse_ref | 16 | 1 |
| 0390 | reference_decisions[0].book |  | josue |
| 0390 | reference_decisions[0].chapter |  | 24 |
| 0390 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0390 | reference_decisions[0].text |  | ℣. 25 |
| 0390 | reference_decisions[0].verse |  | 25 |
| 0390 | reference_decisions[1].book |  | josue |
| 0390 | reference_decisions[1].chapter |  | 24 |
| 0390 | reference_decisions[1].field |  | commentary[0].french_commentary |
| 0390 | reference_decisions[1].text |  | ℣. 26 |
| 0390 | reference_decisions[1].verse |  | 26 |
| 0393 | language_decisions[0].field |  | commentary[0].french_commentary |
| 0393 | language_decisions[0].lang |  | la |
| 0393 | language_decisions[0].text |  | Sic quondam Orion manibus violasse Dianam |
| 0394 | reference_decisions[0].book |  | josue |
| 0394 | reference_decisions[0].chapter |  | 24 |
| 0394 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0394 | reference_decisions[0].text |  | ℣. 11 |
| 0394 | reference_decisions[0].verse |  | 11 |
| 0396 | reference_decisions[0].book |  | ezechiel |
| 0396 | reference_decisions[0].chapter |  | 23 |
| 0396 | reference_decisions[0].field |  | footnotes[5].text |
| 0396 | reference_decisions[0].text |  | versets 8 |
| 0396 | reference_decisions[0].verse |  | 8 |
| 0405 | language_decisions[0].field |  | footnotes[1].text |
| 0405 | language_decisions[0].lang |  | la |
| 0405 | language_decisions[0].text |  | Abraham Zachin in Jochasim, et Rabbi Godolias in Catena |
| 0405 | reference_decisions[0].aside |  | other_work |
| 0405 | reference_decisions[0].field |  | footnotes[1].text |
| 0405 | reference_decisions[0].text |  | chapitre 24 |
| 0405 | reference_decisions[0].why |  | Serarius |
| 0408 | language_decisions[0].field |  | commentary[0].french_commentary |
| 0408 | language_decisions[0].lang |  | la |
| 0408 | language_decisions[0].text |  | mons Testaceus |

## f8e4b3f04 Read Joshua's preface, chronological table and dissertations against the print

4 fields.

| page | field | before | after |
|---|---|---|---|
| 0161 | language_decisions[0].field |  | commentary[1].french_commentary |
| 0161 | language_decisions[0].text |  | Mah acheretann, yeakareteca Jehova |
| 0365 | language_decisions[1].field |  | commentary[2].french_commentary |
| 0365 | language_decisions[1].text |  | Cafeleth Thabor |

## c277e8443 Add Joshua to the finished books and fix what its tests found

7 fields.

| page | field | before | after |
|---|---|---|---|
| 0354 | commentary[1].french_commentary | … Les Septante, ^{(c)} _ils séparèrent,_ ils divisèrent_. | … Les Septante, ^{(c)} _ils séparèrent,_ _ils divisèrent_. |
| 0364 | commentary[8].french_commentary | Les Paralipomènes : ^{(g)} _Hucuc, Ro-_ | Les Paralipomènes : ^{(g)} _Hucuc, Rohob._ |
| 0364 | language_decisions[0].field |  | commentary[7].french_commentary |
| 0364 | language_decisions[0].text |  | Hucuc, Rohob |
| 0365 | commentary[1].french_commentary | _hob._ On connaît _Hucuca_ dans la tribu de Nep… | On connaît _Hucuca_ dans la tribu de Nep… |
| 0372 | commentary[1].french_commentary | …culi, hic habitabo, quoniam elegi eam._ Voici le lieu de mon repos_, etc. | …culi, hic habitabo, quoniam elegi eam._ _Voici le lieu de mon repos_, etc. |
| 0373 | footnotes[(e)].editorial_commentary_id |  | 3 |

## fe681ccc1 Check the first 16 Joshua review pages and correct the quotation of Joshua 11:19-20

16 fields.

| page | field | before | after |
|---|---|---|---|
| 0065 | footnotes[(a)].text | Les rabbins, dans les manuscrits ; Vatable, etc. | Les rabbins, chez Münster ; Vatable, etc. |
| 0066 | commentary[1].french_commentary | An. 2553. fait un discours suivi, et sans s'engager à faire une préface étudiée à son ouvrage, il vient naturellement de ce qui s'était passé sous Moïse, à ce qui arriva sous son gouvernement dans la conquête du pays de Canaan. Cette manière d'écrire est d'un esprit juste, exact et élevé au-dessus de la vanité de faire remarquer ce qu'il compose. Il conduit l'attention d'événements en événements sans distraire le lecteur, et sans même l'avertir que c'est un nouvel historien qui parle ; il croit son lecteur assez au fait de ce qu'il va dire, en ne faisant qu'un tissu de ce qui a été rapporté auparavant, avec ce qu'il rapporte lui-même. La manière ancienne de transcrire les Livres saints avait du rapport avec le goût de ceux qui les composaient : on ne distinguait pas les ouvrages par chapitres, et souvent on n'intitulait pas les livres ; on les écrivait bout à bout, en les joignant aux précédents par une conjonction, comme on le voit ici. Dieu parla à Josué après le deuil de la mort de Moïse, et après le retour des espions envoyés dans la terre de Canaan.^{(a)} Moïse mourut au commencement du douzième mois de l'année sainte, son deuil dura trente jours. Après ce terme, Josué envoya les espions dans le pays de Canaan ; ils revinrent le quatrième jour, alors Dieu parla à Josué, et lui dit d'ordonner au peuple de préparer des vivres, et que dans trois jours ils passeraient le Jourdain.^{(b)} On fut encore trois jours à Sethim pour se préparer au départ ; on en partit le huit ; on demeura campé sur le bord du Jourdain tout le neuf, et on passa le Jourdain le dix de Nisan. Si l'on prend à la lettre ce qui est porté aux versets 10. et 11. de ce chapitre, il faudra dire que Josué s'est mépris en disant au peuple qu'il passerait le Jourdain dans trois jours, puisqu'il ne le passa qu'à six jours de là. Mais on peut lui donner divers sens favorables qui sauvent cette contrariété ; par exemple qu'ils passeront le Jourdain le troisième jour après leur décampement de Sethim ; préparez des vivres pour trois jours de… | fait un discours suivi, et sans s'engager à faire une préface étudiée à son ouvrage, il vient naturellement de ce qui s'était passé sous Moïse, à ce qui arriva sous son gouvernement dans la conquête du pays de Canaan. Cette manière d'écrire est d'un esprit juste, exact et élevé au-dessus de la vanité de faire remarquer ce qu'il compose. Il conduit l'attention d'événements en événements sans distraire le lecteur, et sans même l'avertir que c'est un nouvel historien qui parle ; il croit son lecteur assez au fait de ce qu'il va dire, en ne faisant qu'un tissu de ce qui a été rapporté auparavant, avec ce qu'il rapporte lui-même. La manière ancienne de transcrire les Livres saints avait du rapport avec le goût de ceux qui les composaient : on ne distinguait pas les ouvrages par chapitres, et souvent on n'intitulait pas les livres ; on les écrivait bout à bout, en les joignant aux précédents par une conjonction, comme on le voit ici. Dieu parla à Josué après le deuil de la mort de Moïse, et après le retour des espions envoyés dans la terre de Canaan.^{(a)} Moïse mourut au commencement du douzième mois de l'année sainte, son deuil dura trente jours. Après ce terme, Josué envoya les espions dans le pays de Canaan ; ils revinrent le quatrième jour, alors Dieu parla à Josué, et lui dit d'ordonner au peuple de préparer des vivres, et que dans trois jours ils passeraient le Jourdain.^{(b)} On fut encore trois jours à Sethim pour se préparer au départ ; on en partit le huit ; on demeura campé sur le bord du Jourdain tout le neuf, et on passa le Jourdain le dix de Nisan. Si l'on prend à la lettre ce qui est porté aux versets 10. et 11. de ce chapitre, il faudra dire que Josué s'est mépris en disant au peuple qu'il passerait le Jourdain dans trois jours, puisqu'il ne le passa qu'à six jours de là. Mais on peut lui donner divers sens favorables qui sauvent cette contrariété ; par exemple qu'ils passeront le Jourdain le troisième jour après leur décampement de Sethim : préparez des vivres pour trois jours de… |
| 0067 | commentary[2].french_commentary | …mont Liban, ou plutôt dans l'Antiliban. » Il semble, dit Joseph, ^{(b)} qu'il tire son ori- « gine de Panion, mais la vérité est qu'il vient par dessous terre d'une « autre source nommée _Phiala_, c'est-à-dire _le bassin_, distante de six « vingt stades de Césarée à la main droite, et proche du chemin qui va « à la Trachonite. La rondeur de ce réservoir est ce qui lui a fait don- « ner le nom de bassin ; il est toujours rempli d'une manière si égale, « qu'on ne voit jamais l'eau ni diminuer ni s'accroître. On avait tou- « jours ignoré jusqu'à Hérode le Tétrarque, que cette fontaine fût la « source du Jourdain : mais ce Prince y ayant fait jeter de la paille, « on trouva cette paille dans les eaux de Panion, d'où l'on ne doutait « point auparavant que ce fleuve ne vînt. Après que le Jourdain « est sorti de Panion, ^{(c)} il va tomber à quelque distance de là dans « le lac de Semechon ; ^{(d)} ce lac est long de soixante stades, et lar- « ge de trente, l'eau du Jourdain coupe ses marais, qui s'étendent « | …mont Liban, ou plutôt dans l'Antiliban. « Il semble, dit Josèphe, ^{(b)} qu'il tire son origine de Panion, mais la vérité est qu'il vient par dessous terre d'une autre source nommée _Phiala_, c'est-à-dire _le bassin_, distante de six vingt stades de Césarée à la main droite, et proche du chemin qui va à la Trachonite. La rondeur de ce réservoir est ce qui lui a fait donner le nom de bassin ; il est toujours rempli d'une manière si égale, qu'on ne voit jamais l'eau ni diminuer ni s'accroître. On avait toujours ignoré jusqu'à Hérode le Tétrarque, que cette fontaine fût la source du Jourdain : mais ce Prince y ayant fait jeter de la paille, on trouva cette paille dans les eaux de Panion, d'où l'on ne doutait point auparavant que ce fleuve ne vînt. Après que le Jourdain est sorti de Panion, ^{(c)} il va tomber à quelque distance de là dans le lac de Semechon ; ^{(d)} ce lac est long de soixante stades, et large de trente, l'eau du Jourdain coupe ses marais, qui s'étendent |
| 0069 | verses[4].french | …depuis le Liban, jusqu'au grand fleuve de l'Euphrate, tout le pays des Héthéens, ju… | …depuis le Liban, jusqu'au grand fleuve d'Euphrate, tout le pays des Héthéens, ju… |
| 0069 | verses[4].latin | …rra Hethæorum usque ad mare magnum contrà solis occasum, erit terminus vester. | …rra Hethæorum usque ad mare magnum contra solis occasum, erit terminus vester. |
| 0070 | footnotes[(b)].text | Josué 11:20. Non fuit civitas quæ se traderet filiis Israël, præter Hevæum qui habitabat in Gabaon : omnes enim bellando cœpit. Domini enim sententia fuerat ut ind… | Josué 11:19-20. Non fuit civitas quæ se traderet filiis Israël, præter Hevæum qui habitabat in Gabaon : omnes enim bellando cepit. Domini enim sententia fuerat ut ind… |
| 0071 | verses[6].latin | Confortare et esto robustus enim sorte divides populo huic terram pro, qua juravi patribus suis, ut traderem e… | Confortare et esto robustus : tu enim sorte divides populo huic terram pro qua juravi patribus suis, ut traderem e… |
| 0073 | commentary[1].french_commentary | Il est parlé dans Homère, et qui y sont n… | il est parlé dans Homère, et qui y sont n… |
| 0073 | footnotes[(e)].text | Serarius, Prœcip. | Serarius, Procope. |
| 0074 | footnotes[(a)].text | מניח לכם ונתן לכם את הארץ הזות | מניח לכם ונתן לכם את הארץ הזאת |
| 0075 | verses[15].latin | Donec det Dominus requiem fratribus veftris ficut et vobis dedit, et possideant ipsi … | Donec det Dominus requiem fratribus vestris sicut et vobis dedit, et possideant ipsi … |
| 0076 | footnotes[(c)].text | Vaiab. | Vatable. |
| 0077 | footnotes[(a)].text | Vatable ; manuscrits ; Bonfrère ; Grotius. | Vatable ; Masius ; Bonfrère ; Grotius. |
| 0077 | verses[1].latin | …iderate terram urbemque Jericho. Qui per gentes ingressi sunt domum mulieris mere… | …iderate terram urbemque Jericho. Qui pergentes ingressi sunt domum mulieris mere… |
| 0078 | commentary[3].french_commentary | …niers temps de la République des Juifs, c'était un jardin de baume qu'on y cultiva… | …niers temps de la République des Juifs, était un jardin de baume qu'on y cultiva… |
| 0083 | footnotes[(c)].text | _Voyez_ SOTR., question 1. | _Voyez_ Serarius, question 1. |

## 172ef03e6 Review 30 Joshua pages and restore the missing line on page 94

45 fields.

| page | field | before | after |
|---|---|---|---|
| 0081 | commentary[1].french_commentary | …en cela de la délicatesse des Grecs. Joseph ^{(d)} ne parle de Rahab que comme d'un… | …en cela de la délicatesse des Grecs. Josèphe ^{(d)} ne parle de Rahab que comme d'un… |
| 0082 | commentary[1].french_commentary | An. 2533. cé que cette femme avait quitté depuis l… | cé que cette femme avait quitté depuis l… |
| 0085 | commentary[1].french_commentary | …int de fraude par ses paroles, et qui ne_ An.2553. _cause point de mal à son prochain_, comme pour marquer que le crime du mensonge consistait dans le dommage qu'il fait aux autres, _ut crimen mendacii in incommodo haberetur alieno_. Saint Clément d'Alexandrie dit ^{(a)} qu'un chrétien exprimera toujours par ses paroles ce qu'il a dans le cœur, en présence de ceux qui sont dignes de l'entendre, à moins que pour l'utilité du prochain, il ne soit obligé de faire quelque chose qu'il ne ferait point sans cela, comme lorsqu'un médecin ment, ou plutôt lorsqu'il dit une fausseté pour sauver un malade. C'est ainsi qu'en usa saint Paul, à ce qu'il prétend, lorsqu'il fit prendre la circoncision à saint Timothée, quoiqu'il crût, et qu'il enseignât partout l'inutilité de cette cérémonie. Un saint Abbé dont Cassien ^{(b)} nous a rapporté le sentiment, disait que le mensonge pouvait être considéré comme l'ellébore ; que de même qu'on ne prend ce remède que dans un danger extrême, ainsi on ne doit user du mensonge que dans la dernière nécessité ; hors de ce cas, le mensonge est aussi dangereux… | …int de fraude par ses paroles, et qui ne cause point de mal à son prochain_, comme pour marquer que le crime du mensonge consistait dans le dommage qu'il fait aux autres, _ut crimen mendacii in incommodo haberetur alieno_. Saint Clément d'Alexandrie dit ^{(a)} qu'un chrétien exprimera toujours par ses paroles ce qu'il a dans le cœur, en présence de ceux qui sont dignes de l'entendre, à moins que pour l'utilité du prochain, il ne soit obligé de faire quelque chose qu'il ne ferait point sans cela, comme lorsqu'un médecin ment, ou plutôt lorsqu'il dit une fausseté pour sauver un malade. C'est ainsi qu'en usa saint Paul, à ce qu'il prétend, lorsqu'il fit prendre la circoncision à saint Timothée, quoiqu'il crût, et qu'il enseignât partout l'inutilité de cette cérémonie. Un saint Abbé dont Cassien ^{(b)} nous a rapporté le sentiment, disait que le mensonge pouvait être considéré comme l'ellébore ; que de même qu'on ne prend ce remède que dans un danger extrême, ainsi on ne doit user du mensonge que dans la dernière nécessité ; hors ce cas, le mensonge est aussi dangereux… |
| 0086 | footnotes[(a)].text | Jean 2:20-21. | Jean 2:19-21. |
| 0088 | commentary[1].french_commentary | …de la connaissance de la vraie Religion. ℣. 6. | …de la connaissance de la vraie Religion. |
| 0089 | footnotes[(e)].text | …oot, Animadversiones, livre 2, chapitre 2, § 8. Arabi. | …oot, Animadversiones, livre 2, chapitre 1, § 8. Arabi. |
| 0089 | verses[6].latin | …ndere viros in solarium domûs suæ, operuitque eos stipulâ lini, quæ ibi erat. | …ndere viros in solarium domûs suæ, operuítque eos stipulâ lini, quæ ibi erat. |
| 0089 | verses[7].latin | …r viam quæ ducit ad vadum Jordanis : illisque egressis, statim porta clausa est. | …r viam quæ ducit ad vadum Jordanis : illísque egressis, statim porta clausa est. |
| 0090 | commentary[2].french_commentary | L'hébreu peut se traduire par : ^{(a)} _Tous les habitan… | L'hébreu se peut traduire par : ^{(a)} _Tous les habitan… |
| 0090 | verses[10].latin | …strum introitum quando egressi estis ex Ægypto : et quæ feceritis duobus Amorrhæorum regibus, qui erant trans Jordanem, Séhon et Og, quos interfecistis. | …strum introitum quando egressi estis ex Egypto : et quæ feceritis duobus Amorrhæorum regibus, qui erant trans Jordanem, Sehon et Og, quos interfecistis. |
| 0091 | commentary[3].french_commentary | À la lettre _Nous ferons envers vous la miséricorde … | À la lettre ; _Nous ferons envers vous la miséricorde … |
| 0092 | verses[15].latin | …nem de fenestra : domus enim ejus hærebant muro. | …nem de fenestra : domus enim ejus hærebat muro. |
| 0092 | verses[17].latin | …rimus à juramento hoc, quo adjurasti nos. | …rimus à juramento hoc, quo adjurasti nos, |
| 0092 | verses[18].french | …ttez pour signal ce cordon d'écarlate ; et vous l'attachez à la fenêtre par laquel… | …ttez pour signal ce cordon d'écarlate ; si vous l'attachez à la fenêtre par laquel… |
| 0093 | commentary[2].french_commentary | Elle le pendit dehors et le laissa toujours pendu jusqu'au… | Elle le pendit dès lors et le laissa toujours pendu jusqu'au… |
| 0093 | commentary[3].french_commentary | …it suivante. Il y a beaucoup d'apparence. | …it suivante. Il y a beaucoup d'apparence qu'ils ne marchèrent que la nuit, de peur d'être découverts pendant le jour. |
| 0093 | verses[21].latin | …: Sicut locuti estis, ita fiat, dimittenśque eos ut pergerent, appendit funiculum… | …: Sicut locuti estis, ita fiat, dimittensque eos ut pergerent, appendit funiculum… |
| 0093 | verses[23].latin | …e venerunt ad Josue filium Nun, narraveruntque omnia quæ acciderant sibi. | …e venerunt ad Josue filium Nun, narraverúntque omnia quæ acciderant sibi. |
| 0093 | verses[24].latin | …us nostras, et timore prostrati sunt cunsti habitatores ejus. | …us nostras, et timore prostrati sunt cuncti habitatores ejus. |
| 0094 | commentary[1].french_commentary | … au Jourdain il y a 60 stades, selon Joseph,^{(c)} c'est-à-dire, huit milles, ou pr… | … au Jourdain il y a 60 stades, selon Josèphe,^{(c)} c'est-à-dire, huit milles, ou pr… |
| 0094 | commentary[2].french_commentary | L'Hébreu met simplement ;^{(e)} _qu'ils y gîtèrent avant que de p… | L'Hébreu met simplement,^{(e)} _qu'ils y gîtèrent avant que de p… |
| 0095 | commentary[2].french_translation | Les Prêtres de la race de Levi. | Les Prêtres de la race de Lévi. |
| 0095 | verses[3].french | …tre Dieu, et les Prêtres de la race de Levi qui la porteront, décampez et marchez… | …tre Dieu, et les Prêtres de la race de Lévi qui la porteront, décampez et marchez… |
| 0096 | commentary[2].french_commentary | _Marchez après elle_, suivez l'Arche, ou… | L'Hébreu : _Marchez après elle_, suivez l'Arche, ou… |
| 0096 | verses[4].latin | Sit que inter vos et arcam spatium cubitorum… | Sitque inter vos et arcam spatium cubitorum… |
| 0097 | commentary[1].french_commentary | … peine sans doute à observer cet ordre. An. 2553. Tostat croit que le principal motif qui … | … peine sans doute à observer cet ordre. Tostat croit que le principal motif qui … |
| 0098 | verses[5].latin | Dixitque Josuë ad populum : Sanctificamini ; cras enim… | Dixitque Josue ad populum : Sanctificamini ; cras enim… |
| 0098 | verses[6].french | …Ils firent ce qu'il leur avait commandé : et ayant pris l'arche, ils commencèrent… | …Ils firent ce qu'il leur avait commandé ; et ayant pris l'arche, ils commencèrent… |
| 0099 | verses[8].french | …rche de l'alliance, et leur dites : Lors que vous ferez dans une partie de l'eau du Jourdai… | …rche de l'alliance, et leur dites : Lorsque vous serez dans une partie de l'eau du Jourdai… |
| 0100 | verses[10].latin | … et disperdet in conspectu vestro Chananeum et Hetheum, Heveum et Pherezeum, Gergeseum quoque et Jebuseum, et Amorrhæum. | … et disperdet in conspectu vestro Chananæum et Hethæum, Hevæum et Pherezæum, Gergesæum quoque et Jebusæum, et Amorrhæum. |
| 0102 | commentary[1].french_commentary | La terre promise ; les Hévéens autour des… | la terre promise ; les Hévéens autour des… |
| 0102 | commentary[2].french_commentary | …qu'on les choisit, et cela ne peut guères s'entendre autrement, quoique l'Hébreu … | …qu'on les choisit, et cela ne peut guère s'entendre autrement, quoique l'Hébreu … |
| 0104 | commentary[1].french_commentary | An. 2553. Éditions des Septante lisent simplement, _le temps de la moisson_ ; et c'est une chose prouvée ailleurs, qu'à la fête de Pâques on offrait les prémices des moissons de l'orge. ^{(a)} Quant à cette inondation du Jourdain au temps de la moisson, elle est encore marquée dans quelques autres endroits de l'Écriture. Par exemple pour louer la valeur de ceux de la tribu de Gad, qui vinrent trouver David dans sa retraite, on dit qu'ils passèrent le Jourdain dans le temps qu'il se déborde au premier mois : ^{(b)} c'est-à-dire au mois de _Nisan_, qui est le premier de l'année sainte ; et l'Auteur de l'Ecclésiastique ^{(c)} met le Jourdain avec l'Euphrate, comme deux fleuves qui se répandent hors de leur bord dans le temps de la moisson, ou au printemps. _Quasi Jordanis in tempore messis_. Aristée qui nous a donné l'histoire des 70. Interprètes, dit aussi que ce fleuve se répand sur les campagnes comme le Nil, dans le temps de la moisson. On croit que Jérémie parle des inondations du Jourdain, sous le nom d'_orgueil_, ou d'_élévation du Jourdain_. ^{(d)} _Ecce quasi leo ascendet de superbia Jordanis ad pulchritudinem robustam_. Les voyageurs qui nous parlent de ce fleuve nous disent la même chose. Doubdan ^{(e)} qui se trouva aux environs de Jéricho sur le Jourdain, à la même saison dans laquelle les Hébreux le passèrent, dit que ce fleuve avait alors un jet de pierre de largeur, et que ses eaux étaient jaunes et troubles, comme celles de la Seine en hiver ; qu'il était fort profond et extrêmement rapide, et était prêt à se déborder par les neiges fondues qui coulent du Liban. Antoine Regnaut, qui écrivait en 1573, ^{(f)} dit qu'on ne peut mieux comparer le Jourdain qu'à la rivière du Tibre passant à Rome, que l'eau en est bourbeuse et trouble, et le fleuve fort rapide et profond. Le Prince Radzvil ^{(g)} assure qu'ordinairement il n'a pas plus de trente coudées, c'est-à-dire, quarante-cinq pieds de large, si ce n'est à son embouchure dans la mer morte, où il est plus large. Quelques-uns ^{(h)} ont cru que lorsque les Hébreux le passèrent, il avait deux mille coudées de largeur ; mais il n'y a rien dans l'Écriture qui oblige à recevoir ce sentiment ; il ne faut pas multiplier les miracles sans nécessité ; le Jourdain n'était pas encore débordé, mais il était à pleins bords, et quand on lui donnera un jet de pierre de large, c'en est assez pour faire comprendre la grandeur du miracle qui arriva alors. Un voyageur ^{(i)} qui écrivait en 1531. dit qu'au mois d'Août où les eaux de ce fleuve sont plus b… | Éditions des Septante lisent simplement, _le temps de la moisson_ ; et c'est une chose prouvée ailleurs, qu'à la fête de Pâques on offrait les prémices des moissons de l'orge. ^{(a)} Quant à cette inondation du Jourdain au temps de la moisson, elle est encore marquée dans quelques autres endroits de l'Écriture. Par exemple pour louer la valeur de ceux de la tribu de Gad, qui vinrent trouver David dans sa retraite, on dit qu'ils passèrent le Jourdain dans le temps qu'il se déborde au premier mois : ^{(b)} c'est-à-dire au mois de _Nisan_, qui est le premier de l'année sainte ; et l'Auteur de l'Ecclésiastique ^{(c)} met le Jourdain avec l'Euphrate, comme deux fleuves qui se répandent hors de leur bord dans le temps de la moisson, ou au printemps. _Quasi Jordanis in tempore messis_. Aristée qui nous a donné l'histoire des 70. Interprètes, dit aussi que ce fleuve se répand sur les campagnes comme le Nil, dans le temps de la moisson. On croit que Jérémie parle des inondations du Jourdain, sous le nom d'_orgueil_, ou d'_élévation du Jourdain_. ^{(d)} _Ecce quasi leo ascendet de superbia Jordanis ad pulchritudinem robustam_. Les voyageurs qui nous parlent de ce fleuve nous disent la même chose. Doubdan ^{(e)} qui se trouva aux environs de Jéricho sur le Jourdain, à la même saison dans laquelle les Hébreux le passèrent, dit que ce fleuve avait alors un jet de pierre de largeur, et que ses eaux étaient jaunes et troubles, comme celles de la Seine en hiver ; qu'il était fort profond et extrêmement rapide, et était prêt à se déborder par les neiges fondues qui coulent du Liban. Antoine Regnaut, qui écrivait en 1573, ^{(f)} dit qu'on ne peut mieux comparer le Jourdain qu'à la rivière du Tibre passant à Rome, que l'eau en est bourbeuse et trouble, et le fleuve fort rapide et profond. Le Prince Radzvil ^{(g)} assure qu'ordinairement il n'a pas plus de trente coudées, c'est-à-dire, quarante-cinq pieds de large, si ce n'est à son embouchure dans la mer morte, où il est plus large. Quelques-uns ^{(h)} ont cru que lorsque les Hébreux le passèrent, il avait deux mille coudées de largeur ; mais il n'y a rien dans l'Écriture qui oblige à recevoir ce sentiment ; il ne faut pas multiplier les miracles sans nécessité ; le Jourdain n'était pas encore débordé, mais il était à pleins bords, et quand on lui donnera un jet de pierre de large, c'en est assez pour faire comprendre la grandeur du miracle qui arriva alors. Un voyageur ^{(i)} qui écrivait en 1531. dit qu'au mois d'août où les eaux de ce fleuve sont plus b… |
| 0106 | commentary[1].french_commentary | …pouvait donc pas non plus être éloignée et si la ville d'Édom était vis-à-vis et… | …pouvait donc pas non plus être éloignée ; et si la ville d'Édom était vis-à-vis et… |
| 0106 | commentary[2].french_commentary | …as nécessaire de s'étendre ici sur cela.. Le Jourdain se perd dans ce lac, où il … | …as nécessaire de s'étendre ici sur cela. Le Jourdain se perd dans ce lac, où il … |
| 0106 | footnotes[(b)].text | 1 Rois 4:12. | 3 Rois 4:12. |
| 0107 | commentary[1].french_commentary | …ut invitus asphaltitem lacum, dirum natunâ, petit, à quo postremò ebibitur, aquasque laudatas perdit, pestilentibus mixtus._ Joseph ^{(b)} donne au lac de Sodome 580. stad… | …ut invitus asphaltitem lacum, dirum naturâ, petit, à quo postremò ebibitur, aquasque laudatas perdit, pestilentibus mixtus._ Josèphe ^{(b)} donne au lac de Sodome 580. stad… |
| 0107 | commentary[3].latin_quote | SACERDOTES… STABANT SUPER SICCUM HUMUM IN MEDIO JORDANIS ACCINCTI. | SACERDOTES… STABANT SUPER SICCAM HUMUM IN MEDIO JORDANIS ACCINCTI. |
| 0107 | footnotes[(f)].text | Jonathan ; les Septante ; Espen. | הכן. Les Septante : ἑτοίμως. |
| 0108 | commentary[4].french_commentary | …réparées, ou douze pierres fermes, dures._ | …réparées, ou douze pierres fermes, dures,_ |
| 0108 | footnotes[(d)].text | הכין עתים עשרה אבנים | הכין שתים עשרה אבנים |
| 0108 | verses[2].latin | …ecim viros, singulos per singulas tribus. | …ecim viros, singulos per singulas tribus, |
| 0108 | verses[3].latin | … quos ponetis in loco castrorum, ubi fixuriritis hac nocte tentoria. | … quos ponetis in loco castrorum, ubi fixeritis hac nocte tentoria. |
| 0109 | commentary[3].french_translation | A l'avenir quand vos enfants vous demande… | À l'avenir quand vos enfants vous demande… |
| 0112 | footnotes[(a)].text | אל ערבות יריחו | הצבא עברו לפני יהוה למלחמה |

## b9770c464 Check 20 more Joshua pages and reunite split footnotes

34 fields.

| page | field | before | after |
|---|---|---|---|
| 0110 | footnotes[(d)].text | Voyez saint Anselme ; Remi ; Abat. ; Nicolas de Lyre ; Tostat ; Auctor His… | Voyez saint Anselme ; Rémi, abbé ; Nicolas de Lyre ; Tostat ; Auctor His… |
| 0110 | verses[10].french | …e tout ce que le Seigneur avait commandé. | …e tout ce que le Seigneur avait commandé |
| 0111 | verses[10].french | …au peuple, et que Moïse lui avait dit, fut accompli. Et le peuple se hâta, et pas… | …au peuple, et que Moïse lui avait dit, fût accompli. Et le peuple se hâta, et pas… |
| 0113 | footnotes[(a)].text | La stade est de 125. pas. Les 50. stades s… | Le stade est de 125. pas. Les 50. stades s… |
| 0114 | footnotes[(e)].text | …, au même endroit. De même Monca, livre 1, chapitre 4, Des veaux d'or. | …, au même endroit. De même Monca, livre 2, chapitre 4, Des veaux d'or. |
| 0116 | commentary[1].french_commentary | … en deçà et au-delà du Jourdain ; ceux d'au-delà de ce fleuve avaient été détruits par Moïse ; restaient ceux de deçà, qui sont désignés par _ceux qui demeurent au-delà du Jourdain du côté de l'occident_. Ou selon l'hébreu, ^{(a)} _au passage du Jourdain, du côté de la mer_ ; ou plutôt, _du côté du Jourdain qui regarde la mer_. On s'est étendu dans le Deutéronome ^{(b)} à montrer que la préposition _heber_ ne signifie en toute rigueur ni en deçà, ni en delà, mais seulement _du côté_ ; et qu'on la met indifféremment pour en deçà et deçà et delà, suivant que la suite du discours le détermine. Ainsi on ne peut rien conclu… | … en deçà et au-delà du Jourdain ; ceux de delà ce fleuve avaient été détruits par Moïse ; restaient ceux de deçà, qui sont désignés par _ceux qui demeurent au-delà du Jourdain du côté de l'occident_. Ou selon l'hébreu, ^{(a)} _au passage du Jourdain, du côté de la mer_ ; ou plutôt, _du côté du Jourdain qui regarde la mer_. On s'est étendu dans le Deutéronome ^{(b)} à montrer que la préposition _heber_ ne signifie dans la rigueur ni en deçà, ni en delà, mais seulement _du côté_ ; et qu'on la met indifféremment pour deçà et delà, suivant que la suite du discours y détermine. Ainsi on ne peut rien conclu… |
| 0116 | commentary[2].french_commentary | …s des Phéniciens, comme les plus formidables | …s des Phéniciens, comme les plus formida- |
| 0116 | verses[1].latin | …stquam ergo audierunt omnes Reges Amorrhœorum, qui habitabant trans Jordanem ad occidentalem plagam, et cuncti Reges Chanaan, qui propinqua possidebant magni maris loca, quòd siccasset Dominus fluenta Jordanis coram filiis Israel donec transirent, dissolutum est cor eorum, et non remansit in eis spiritus, timentium introïtum filiorum Israel. | …stquam ergo audierunt omnes Reges Amorrhæorum, qui habitabant trans Jordanem ad occidentalem plagam, et cuncti Reges Chanaan, qui propinqua possidebant magni maris loca, quòd siccasset Dominus fluenta Jordanis coram filiis Israel donec transirent, dissolutum est cor eorum, et non remansit in eis spiritus, timentium introitum filiorum Israel. |
| 0117 | commentary[1].french_commentary | blés et les plus puissants du pays ; il dit qu'ils possédaient toutes les terres qui sont sur la grande mer, c'est-à-dire toute la Phénicie, qui s'étend depuis le mont Liban, jusqu'au mont Carmel, et au pays des Philistins, et qui dans les auteurs sacrés et profanes s'étend quelquefois jusqu'à l'Égypte ; ^{(a)} Josué semble ici les prendre en ce dernier sens ; il est certain que tous les peuples qui habitaient le pays de Canaan étaient livrés aux Israélites ; et les Philistins n'étant pas Cananéens d'origine, ni compris nommément dans les dix peuples, dont Dieu avait promis le pays à Abraham, ^{(b)} ils ne pouvaient être assujettis par les Hébreux, que parce qu'ils possédaient le pays des Phéniciens ou des Cananéens. On peut remarquer ici que les Septante mettent ordinairement le nom de Phéniciens au lieu de Cananéens ; et dans le Nouveau Testament la même femme qui est appelée Cananéenne dans saint Matthieu, ^{(c)} est nommée Syro-phénicienne dans saint Marc. ^{(d)} Les Phéniciens sont connus par leurs navigations, par leur trafic, par leurs ruses, par leurs tromperies : caractères que l'Écriture ^{(e)} donne aussi aux Cananéens. Dans toute cette histoire on remarque des rois dans toutes les villes. C'était la plus ancienne manière de gouverner dans tout l'Orient. ^{(f)} _Intra suam cuique patriam régna finiebantur._ Strabon remarque en pa… | bles et les plus puissants du pays ; il dit qu'ils possédaient toutes les terres qui sont sur la grande mer, c'est-à-dire toute la Phénicie, qui s'étend depuis le mont Liban, jusqu'au mont Carmel, et au pays des Philistins, et qui dans les auteurs sacrés et profanes s'étend quelquefois jusqu'à l'Égypte ; ^{(a)} Josué semble ici les prendre en ce dernier sens ; il est certain que tous les peuples qui habitaient le pays de Canaan étaient livrés aux Israélites ; et les Philistins n'étant pas Cananéens d'origine, ni compris nommément dans les dix peuples, dont Dieu avait promis le pays à Abraham, ^{(b)} ils ne pouvaient être assujettis par les Hébreux, que parce qu'ils possédaient le pays des Phéniciens ou des Cananéens. On peut remarquer ici que les Septante mettent ordinairement le nom de Phéniciens au lieu de Cananéens ; et dans le Nouveau Testament la même femme qui est appelée Cananéenne dans saint Matthieu, ^{(c)} est nommée Syro-phénicienne dans saint Marc. ^{(d)} Les Phéniciens sont connus par leurs navigations, par leur trafic, par leurs ruses, par leurs tromperies : caractères que l'Écriture ^{(e)} donne aussi aux Cananéens. Dans toute cette histoire on remarque des rois dans toutes les villes. C'était la plus ancienne manière de gouverner dans tout l'Orient. ^{(f)} _Intra suam cuique patriam regna finiebantur._ Strabon remarque en pa… |
| 0118 | commentary[1].french_commentary | …principalement sentir le troisième jour après l'opération, comme nous l'apprend … | …principalement sentir le troisième jour d'après l'opération, comme nous l'apprend … |
| 0118 | footnotes[(d)].text | Voyez Majus ; Drusius ; Bochart ; Cornelius a Lapide, etc. | Voyez Masius ; Drusius ; Bonfrère ; Cornelius a Lapide, etc. |
| 0119 | commentary[1].french_commentary | …rre tranchante le côté des corps morts, An. 2555. pour en tirer les entrailles. Ce n'était… | …rre tranchante le côté des corps morts, pour en tirer les entrailles. Ce n'était… |
| 0119 | footnotes[(g)].text | Diaz, Italicæ, chapitre 28. | Journal d'Italie, chapitre 28. |
| 0119 | footnotes[(i)].text | Voyez Leon de Modené, Cérémonies des Juifs, et Buxtorf, Syna… | Voyez Léon de Modène, Cérémonies des Juifs, et Buxtorf, Syna… |
| 0121 | commentary[1].french_commentary | …ieu et Israël eût été comme annulée, et les effets suspendus. Mais le sentiment q… | …ieu et Israël eût été comme annulée, et ses effets suspendus. Mais le sentiment q… |
| 0122 | commentary[1].french_commentary | …rent depuis le départ de Sinaï, pour ne pas les exposer à un danger presque inévitable… | …rent depuis le départ de Sinaï, pour ne les pas exposer à un danger presque inévitable… |
| 0122 | commentary[6].french_commentary | …mplis. _Tout le peuple qui était sorti d'Égypte était circoncis_ : Mais nous cro… | …mplis. _Tout le peuple qui était sorti de l'Égypte était circoncis_ : Mais nous cro… |
| 0123 | commentary[1].french_commentary | …eux, aussi bien que Saint Augustin et Theodoret. Ils ont cru que le commencement des quarante ans, dont parle si souvent l'Écriture, pendant lesquels les Hébreux devaient voyager dans le désert, en punition de leur révolte, se prenait depuis le campement de Cadesbarné, que l'on fixe à la deuxième année d'après la sortie de l'Égypte. Mais nos Chronologistes ne reconnaissent que quarante ans, depuis que le peuple sortit de l'Égypte, jusqu'à son entrée dans la Terre promise ; et lorsque l'Écriture met quarante ans de voyage dans le désert pour punir ces murmurateurs, elle y comprend les deux ans qu'ils y avaient déjà passés. Le Texte Hébreu, non plus que la Vulgate, le Caldéen, et quelques éditions des Septant… | …eux, aussi bien que Saint Augustin et Théodoret. Ils ont cru que le commencement des quarante ans, dont parle si souvent l'Écriture, pendant lesquels les Hébreux devaient voyager dans le désert, en punition de leur révolte, se prenait depuis le campement de Cadesbarné, que l'on fixe à la deuxième année d'après la sortie de l'Égypte. Mais nos Chronologistes ne reconnaissent que quarante ans, depuis que le peuple sortit de l'Égypte, jusqu'à son entrée dans la Terre promise ; et lorsque l'Écriture met quarante ans de voyage dans le désert pour punir ces murmurateurs, elle y comprend les deux ans qu'ils y avaient déjà passés. Le Texte Hébreu, non plus que la Vulgate, le Chaldéen, et quelques éditions des Septant… |
| 0123 | commentary[2].latin_quote | HORUM FILII IN LOCUM SUCCESSE RUNT PATRUM. | HORUM FILII IN LOCUM SUCCESSERUNT PATRUM. |
| 0125 | commentary[1].french_commentary | …nt aux autres peuples d'être incirconcis ; ^{(b)} comme une grande marque d'impureté. Theodoret ^{(c)} suivi d'un grand nombre d'Interprètes, veut que la circoncision des Hébreux à Galgal, ait été un symbole de leur affranchissement de la servitude de l'Égypte. Il dit qu'on apprend par l'histoire, que plusieurs Israélites n'avaient pas reçu la circoncision dans l'Égypte, les parents craignant peut-être de faire mourir leurs enfants, s'ils la leur eussent donnée en ce pays-là : Mais après la circoncision de Galgal, Dieu leur dit : qu'il venait d'ôter d'entre eux l'opprobre de l'Égypte ; c'est-à-dire, qu'il les délivrait parfaitement de la servitude de l'Égypte, et qu'il les mettait en possession de la Terre promise à leurs pères. Je ne sais dans quelle histoire Theodoret a pris que les Hébreux avaient négligé de donner la circoncision à leurs enfants dans l'Égypte ; mais il y a assez d'apparence que ce qu'il avance sur l'affranchissement des Hébreux, vient de la fausse interprétation du mot de _Galgal_, que Joseph traduit par _liberté_ ; ^{(d)} car d'ai… | …nt aux autres peuples d'être incirconcis, ^{(b)} comme une grande marque d'impureté. Théodoret ^{(c)} suivi d'un grand nombre d'Interprètes, veut que la circoncision des Hébreux à Galgal, ait été un symbole de leur affranchissement de la servitude de l'Égypte. Il dit qu'on apprend par l'histoire, que plusieurs Israélites n'avaient pas reçu la circoncision dans l'Égypte, les parents craignant peut-être de faire mourir leurs enfants, s'ils la leur eussent donnée en ce pays-là : Mais après la circoncision de Galgal, Dieu leur dit : qu'il venait d'ôter d'entre eux l'opprobre de l'Égypte ; c'est-à-dire, qu'il les délivrait parfaitement de la servitude de l'Égypte, et qu'il les mettait en possession de la Terre promise à leurs pères. Je ne sais dans quelle histoire Théodoret a pris que les Hébreux avaient négligé de donner la circoncision à leurs enfants dans l'Égypte ; mais il y a assez d'apparence que ce qu'il avance sur l'affranchissement des Hébreux, vient de la fausse interprétation du mot de _Galgal_, que Josèphe traduit par _liberté_ ; ^{(d)} car d'ai… |
| 0125 | verses[9].latin | …pti à vobis. Vocatúmque est nomen loci istius Galgala, usque in præsentem diem. | …pti à vobis. Vocatúmque est nomen loci illius Galgala, usque in præsentem diem. |
| 0126 | footnotes[(c)].text | Voyez Origène, Homélie 17 sur les Nombres ; et Masius ; et Serar… | Voyez Origène, Homélie 27 sur les Nombres ; et Masius ; et Serar… |
| 0127 | verses[12].french | de la terre, la manne cessa, et les enfa… | Et après qu'ils eurent mangé des fruits de la terre, la manne cessa, et les enfa… |
| 0127 | verses[12].latin | Defecitque manna postquam comederunt de frugib… | Defecítque manna postquam comederunt de frugib… |
| 0128 | commentary[3].latin_quote | IN AGRO JERICHO. | IN AGRO JÉRICHO. |
| 0128 | commentary[4].french_translation | Il vit un homme devant | Il vit un homme |
| 0128 | verses[12].latin | ultrà cibos illos filii Israel, sed comederunt de frugibu… | ultrà cibo illo filii Israel, sed comederunt de frugibu… |
| 0129 | commentary[2].latin_quote | QUI RESPONDIT : NEQU AQUAM, SED SUM PRINCEPS EXERCITUS DOMINI… | QUI RESPONDIT : NEQUAQUAM, SED SUM PRINCEPS EXERCITUS DOMINI… |
| 0129 | footnotes[(a)].text | _Quidam Hebræi_ dans Vasquez, partie 3. Saint Irénée, livre 5, chapitre 15. Tertullien, Contre Marcion, livre 2, chapitre 27 ; Contre Praxéas, chapitre 16, etc. Eusèbe, Histoire ecclésiastique, livre 1, chapitre 2 ; et d'autres, passim. Voyez Soter, question 40. | _Quidam Hebræi_ dans Vasquez. |
| 0129 | footnotes[(b)].text | Ὁ δὲ εἶπεν ἀυτῷ ὅτι ἐγὼ ἀρχιστράτηγος δυνάμεως κυρίου… | Ὁ δὲ εἶπεν αὐτῷ ὅτι ἐγὼ ἀρχιστράτηγος δυνάμεως κυρίου… |
| 0129 | footnotes[(c)].text | …, sur ce passage ; Philastre, Hérésie 84. | …, sur ce passage ; Philastre, Hérésie 84, partie 3. Saint Irénée, livre 5, chapitre 15. Tertullien, Contre Marcion, livre 2, chapitre 27 ; Contre Praxéas, chapitre 16, etc. Eusèbe, Histoire ecclésiastique, livre 1, chapitre 2 ; et d'autres, passim. Voyez Serarius, question 40. |
| 0130 | footnotes[(a)].text | Actes 7:30, 38, 53 ; et Galates 3:19. Saint Fulgence, À Monime, livre 2, chapitre 3 ; Saint Jérôme, sur le chapitre 3 de la Lettre aux Galates, etc. | Actes 7:30, 38, 53 ; et Galates 3:19. |
| 0130 | footnotes[(b)].text | … et De la Trinité, livre 2, chapitre 13. | … et De la Trinité, livre 2, chapitre 13. Saint Fulgence, À Monime, livre 2, chapitre 3 ; Saint Jérôme, sur le chapitre 3 de la Lettre aux Galates, etc. |
| 0130 | verses[15].latin | Cecidit Josue pronus in terram, Et adorans ait : Quid Dominus meus loqu… | Cecidit Josue pronus in terram. Et adorans ait : Quid Dominus meus loqu… |

## fce7c0097 Review ten Joshua pages and move the Epiphanius citation to note b

18 fields.

| page | field | before | after |
|---|---|---|---|
| 0131 | commentary[1].french_commentary | …sorte d'impureté et de corruptions. Arrian^{(d)} remarque qu'autrefois on n'osait… | …sorte d'impureté et de corruptions. Arrien^{(d)} remarque qu'autrefois on n'osait… |
| 0132 | commentary[3].french_commentary | … peuples de Canaan, des Amorrhéens, des Thérezéens, des Cananéens, des Héthéens, … | … peuples de Canaan, des Amorrhéens, des Phérezéens, des Cananéens, des Héthéens, … |
| 0132 | verses[1].french | … et bien munie, dans la crainte où l'on était des enfants d'Israël ; et nul n'os… | … et bien munie, dans la crainte où l'on y était des enfants d'Israël ; et nul n'os… |
| 0133 | footnotes[(a)].text | Josue XXIV. II. | Josué 24:11. |
| 0133 | verses[4].latin | …ileo, et præcedant arcam fœderis : septiesque circuibitis civitatem, et Sacerdote… | …ileo, et præcedant arcam fœderis : septiésque circuibitis civitatem, et Sacerdote… |
| 0134 | footnotes[(f)].text | וביום השביעי תסבו תא העיר שבע פעמים | וביום השביעי תסבו את העיר שבע פעמים |
| 0134 | verses[5].latin | …lus vociferatione maximâ, et muri funditus corruent civitatis, ingredienturque si… | …lus vociferatione maximâ, et muri funditùs corruent civitatis, ingredienturque si… |
| 0135 | footnotes[(b)].text | Καὶ ἔσται ὡς ἂν σαλπίσητε τῆ σάλπιγγι τοῦ Ἰωβὴλ. | Καὶ ἔσται ὡς ἂν σαλπίσητε τῇ σάλπιγγι τοῦ Ἰωβὴλ. |
| 0135 | footnotes[(c)].text | Vide Maf. | Voyez Masius. |
| 0136 | verses[8].latin | Cùmque Josue verba finisset, et septem Sac… | Cúmque Josue verba finisset, et septem Sac… |
| 0138 | footnotes[(a)].text | ויבאו המחנה וילינו במחנה Saint Épiphane, Contre les hérésies, livre 1, tome 2, numéro 82. | ויבאו המחנה וילינו במחנה |
| 0138 | footnotes[(b)].text | …llien, Contre Marcion, livre 4, chapitres 12 et 5. | …llien, Contre Marcion, livre 4, chapitre 12, et saint Épiphane, Contre les hérésies, livre 2, tome 2, numéro 82. |
| 0138 | verses[13].latin | …eptem ex eis septem buccinas, quarum in jubileo usus est : præcedebantque arcam D… | …eptem ex eis septem buccinas, quarum in Jubileo usus est : præcedebantque arcam D… |
| 0138 | verses[15].latin | … septimo, diluculo consurgentes circuierant urbem, sicut dispositum erat, septies… | … septimo, diluculo consurgentes circuierunt urbem, sicut dispositum erat, septies… |
| 0139 | verses[17].french | …et tout ce qui s'y trouvera, soit dévouée _comme_ un anathème au Seigneur. Que la… | …et tout ce qui s'y trouvera, soit dévoué _comme_ un anathème au Seigneur. Que la… |
| 0141 | commentary[2].french_commentary | …e contre les Madianites, ^{(b)} les Princes | …e contre les Madianites, ^{(b)} les Prin- |
| 0141 | verses[19].latin | …quid autem auri et argenti fuerit, et vaforum aneorum ac ferri, Domino confecretur, repofitum in thesauris ejus. | …quid autem auri et argenti fuerit, et vasorum æneorum ac ferri, Domino consecretur, repositum in thesauris ejus. |
| 0141 | verses[20].french | …à-vis de lui. Ils prirent ainsi la ville. | …à-vis de lui. Ils prirent ainsi la ville, |

## 1b25eb133 Check Joshua review pages through 175

58 fields.

| page | field | before | after |
|---|---|---|---|
| 0140 | commentary[2].latin_quote | SOLA RAHAB… VIVAT, CUM UNIVERSIS QUÆ CUM EA IN DOMO SUNT. | SOLA RAHAB… VIVAT, CUM UNIVERSIS QUI CUM EA IN DOMO SUNT. |
| 0140 | footnotes[(c)].text | רק רהב תחיה היא וכל אשר אתה בבית. 70. πλὴν Ῥαὰβ τὴν πόρνην περιποιήσασθε ἀυτὴν, καὶ πάντα ὅσα ἐστὶν ἀυτῆς. | רק רחב תחיה היא וכל אשר אתה בבית. 70. πλὴν Ῥαὰβ τὴν πόρνην περιποιήσασθε αὐτὴν, καὶ πάντα ὅσα ἐστὶν αὐτῆς. |
| 0140 | verses[18].french | Mais pour vous, donnez-vous bien de toucher à rien de cette ville contre l'o… | Mais pour vous, donnez-vous bien de garde de toucher à rien de cette ville contre l'o… |
| 0142 | commentary[4].french_translation | Ils les firent demeurer hors du camp. | Ils les firent demeurer hors du camp, |
| 0142 | verses[24].latin | …runt ; absque auro et argento, et vasis eneis, ac ferro, quæ in ærarium Domini co… | …runt ; absque auro et argento, et vasis æneis, ac ferro, quæ in ærarium Domini co… |
| 0143 | footnotes[(e)].text | יארר האיש לפני יהוה אשר יקום ובנה Saint Jér… | ארור האיש לפני יהוה אשר יקום ובנה Saint Jér… |
| 0143 | footnotes[(f)].text | …. Πᾶσα ἀνάστατος γέγονε, καὶ ἐπάρατον ἐψεφίσθη τὸ ἐπ ἀυτὴν κατοικῆσαι τίνα. | …. Πᾶσα ἀνάστατος γέγονε, καὶ ἐπάρατον ἐψηφίσθη τὸ ἐπ ἀυτὴν κατοικῆσαι τίνα. |
| 0143 | verses[26].latin | …suo fundamenta illius jaciat, et in novißimo liberorum ponat portas ejus. | …suo fundamenta illius jaciat, et in novissimo liberorum ponat portas ejus. |
| 0144 | commentary[2].french_commentary | … _de Béthel l'ayant fait, il perdit Abiram son fils aîné lorsqu'il en jeta les fondements, et son dernier fils qui lui restait, en y mettant les portes_ ; ce qui est une assez mauvaise traduction du passage du troisième Livre des Rois, où ce fait est rapporté. Au reste, il ne faut pas croire que jusqu'au temps de ce Hiel, la ville de Jéricho ait été entièrement abandonnée, nous voyons par plusieurs endroits de l'Écriture qu'il y avait des habitants dès auparavant. Ceux qui veulent que la ville des Palmiers soit la même que Jéricho, sont obligés de dire qu'elle subsistait peu après Josué, puisque les descendants de Jéthro parurent de la ville des Palmiers pour cherc… | … _de Béthel l'ayant fait, il perdit Abirom son fils aîné lorsqu'il en jeta les fondements, et son dernier fils qui lui restait, en y mettant les portes_ ; ce qui est une assez mauvaise traduction du passage du troisième Livre des Rois, où ce fait est rapporté. Au reste, il ne faut pas croire que jusqu'au temps de ce Hiel, la ville de Jéricho ait été entièrement abandonnée, nous voyons par plusieurs endroits de l'Écriture qu'il y avait des habitants dès auparavant. Ceux qui veulent que la ville des Palmiers soit la même que Jéricho, sont obligés de dire qu'elle subsistait peu après Josué, puisque les descendants de Jéthro partirent de la ville des Palmiers pour cherc… |
| 0144 | footnotes[(a)].text | …καθάπερ καὶ ὁ Κροῖσος ἐξελὼν τὴν Σιδήνην.... ἀρὰς ἔθετο κατὰ τῶν τειχοῦντων τὸν τόπο… | …καθάπερ καὶ ὁ Κροῖσος ἐξελὼν τὴν Σιδήνην… ἀρὰς ἔθετο κατὰ τῶν τειχοῦντων τὸν τόπο… |
| 0144 | footnotes[(e)].text | Καὶ ἐποίησε ὅυτως, ὠζὰν (Al. Ἀζάζαν) ὁ ἐκ Βαιθὴλ, ἐν τῷ Ἀβειρὼμ τῷ πρωτοτόκῳ ἀυτοῦ ἐθεμελίωσεν ἀυτὴν, καὶ ἐν τῷ διασωθέντι ἐλαχίστῳ ἐπέστησε τὰς πύλας ἀυτῆς. | Καὶ ἐποίησε οὕτως, ὠζὰν (Al. Ἀζάζαν) ὁ ἐκ Βαιθὴλ, ἐν τῷ Ἀβειρὼμ τῷ πρωτοτόκῳ αὐτοῦ ἐθεμελίωσεν αὐτὴν, καὶ ἐν τῷ διασωθέντι ἐλαχίστῳ ἐπέστησε τὰς πύλας αὐτῆς. |
| 0144 | footnotes[(i)].text | Doubdan, voyage de la Terre sainte. ch 97. | Doubdan, voyage de la Terre sainte. chapitre 37. |
| 0145 | commentary[1].french_commentary | confirmé par Joseph, ^{(a)} qui remarque qu'encore de son temps on voyait près de l'ancienne Jéricho, détruite autrefois par Josué, la source d'une fontaine très abondante, qui suffisait pour arroser toute la campagne. En désignant ainsi l'ancienne Jéricho, près de laquelle cette fontaine avait sa source, il la distingue visiblement de la nouvelle, qui était au milieu de la campagne. Ce ne fut que depuis Hiel de Bethel qu'on rétablit l'ancienne ville ; e… | confirmé par Josèphe, ^{(a)} qui remarque qu'encore de son temps on voyait près de l'ancienne Jéricho, détruite autrefois par Josué, la source d'une fontaine très abondante, qui suffisait pour arroser toute la campagne. En désignant ainsi l'ancienne Jéricho, près de laquelle cette fontaine avait sa source, il la distingue visiblement de la nouvelle, qui était au milieu de la campagne. Ce ne fut que depuis Hiel de Béthel qu'on rétablit l'ancienne ville ; e… |
| 0146 | footnotes[(a)].text | Jean 12:4. compa : é avec Matthieu 26:6 et Marc 14:3. | Jean 12:4. comparé avec Matthieu 26:6 et Marc 14:3. |
| 0146 | footnotes[(b)].text | …suit, nec unam, sed liberos. Sic Cicero ; en cui tuos liberos committas ; cum de uno ageret ; et. habemus enim liberos omnes, de puella. | …suit, nec unam, sed liberos. Sic Cicero : en cui tuos liberos committas ; cum de uno ageret ; et, habemus enim liberos omnes, de puella. |
| 0147 | commentary[2].latin_quote | PREVARICATI SUNT MANDATUM, ET USURPAVERUNT … | PRÆVARICATI SUNT MANDATUM, ET USURPAVERUNT … |
| 0148 | commentary[2].french_commentary | …appelée dans les Septante, Bethan, ou Berhon, est fort différente de Béthel, quoi… | …appelée dans les Septante, Bethan, ou Bethon, est fort différente de Béthel, quoi… |
| 0148 | verses[2].latin | Cùmque mitteret Josuë de Jericho viros contra Haï, quæ est ju… | Cùmque mitteret Josue de Jericho viros contra Haï, quæ est ju… |
| 0149 | footnotes[(c)].text | …x hébreux ; et Hebræi dans le même ; et Grotius, sur Josué 8:12. | …x hébreux ; et Hebræi dans le même ; et Nicolas de Lyre et Grotius, sur Josué 8:12. |
| 0150 | verses[5].latin | …t ex eis triginta sex homines : persecutique sunt eos adversarii de porta usque ad Sabarim, et ceciderunt pronos fugientes : pertimuitque cor populi, et… | …t ex eis triginta sex homines : persecutíque sunt eos adversarii de porta usque ad Sabarim, et ceciderunt per prona fugientes : pertimuitque cor populi, et… |
| 0150 | verses[6].latin | …tam ipse quàm omnes senes Israël : miseruntque pulverem super capita sua. | …tam ipse quàm omnes senes Israël : miserúntque pulverem super capita sua. |
| 0151 | commentary[1].french_commentary | … deuil.^{(e)} … _It scissâ veste Latinus et Canitiem immundo perfusam pulvere turpans,_ | … deuil.^{(e)} … _It scissâ veste Latinus, Canitiem immundo profusam pulvere turpans,_ |
| 0151 | commentary[3].latin_quote | UTINAM, UT CŒPIMUS, MANSISSEMUS TRANS JORDANEM. | UTINAM, UT CÆPIMUS, MANSISSEMUS TRANS JORDANEM. |
| 0152 | verses[9].french | Les Chananéens et tous les habitants du pays l… | Les Cananéens et tous les habitants du pays l… |
| 0154 | verses[14].latin | Accedetisque manè singuli per tribus ; et quamcumque tribum sors invenerit, a… | Accedetisque manè singuli per tribus vestras ; et quamcumque tribum sors invenerit, a… |
| 0155 | commentary[1].french_commentary | …niers en danger de faire naufrage, pour An. 2535. avoir reçu Jonas dans leur vaisseau, jetèrent au sort pour savoir celui qui était cause de la tempête ; ^{(a)} on se servit du même moyen, lorsque les Apôtres voulurent faire élection d'un homme en la place de Judas. ^{(b)} Enfin Salomon nous dit que Dieu conduit l'effet du sort : ^{(c)} _sortes mittuntur in sinum, sed à Domino t… | …niers en danger de faire naufrage, pour avoir reçu Jonas dans leur vaisseau, jetèrent au sort pour savoir celui qui était cause de la tempête ; ^{(a)} on se servit du même moyen, lorsque les Apôtres voulurent faire élection d'un homme en la place de Judas. ^{(b)} Enfin Salomon nous dit que Dieu conduit l'effet du sort : ^{(c)} _Sortes mittuntur in sinum, sed à Domino t… |
| 0156 | verses[15].latin | …gni cum omni substantia sua : quoniam prevaricatus est pactum Domini, et fecit ne… | …gni cum omni substantia sua : quoniam prævaricatus est pactum Domini, et fecit ne… |
| 0157 | commentary[1].french_commentary | …le plus probable, est qu'Achan et toute la famille furent d'abord lapidés, et ens… | …le plus probable, est qu'Achan et toute sa famille furent d'abord lapidés, et ens… |
| 0157 | commentary[2].french_commentary | …té, avouez devant Dieu, qui voit le fond des cœurs, que ses jugements sont vrais, et que rien ne peut se dérober à ses lumières. En un mot, glorifiez Dieu, par un aveu sincère de votre faute ; cet aveu d'un crime inconnu aux yeux des hommes, est une confession de louange et de gloire qu'on rend au Seigneur. Cette expression se trouve en plus d'un endroit de l'Écriture, et on peut partout lui donner à peu près le même sens : Par exemple, lorsque les Juifs interrogèrent l'aveugle-né, et lui dirent : ^{(f)} _Rendez gloire à Dieu, nous savons que cet homme est un pécheur_ ; c'est comme s'ils disaient : Ne nous déguisez point ici la vérité, songez que vous parlez devant Dieu, qui voit le fond de votre cœur ; ainsi dites-nous sérieusement qui vous a guéri ? | …té, avouez devant Dieu, qui voit le fonds des cœurs, que ses jugements sont vrais, et que rien ne peut se dérober à ses lumières. En un mot, glorifiez Dieu, par un aveu sincère de votre faute ; cet aveu d'un crime inconnu aux yeux des hommes, est une confession de louange et de gloire qu'on rend au Seigneur. Cette expression se trouve en plus d'un endroit de l'Écriture, et on peut partout lui donner à peu près le même sens : Par exemple, lorsque les Juifs interrogèrent l'aveugle-né, et lui dirent : ^{(f)} _Rendez gloire à Dieu, nous savons que cet homme est un pécheur_ ; c'est comme s'ils disaient : Ne nous déguisez point ici la vérité, songez que vous parlez devant Dieu, qui voit le fond de votre cœur ; ainsi dites-nous sérieusement qui vous a guéri : |
| 0159 | commentary[1].french_commentary | …bylonica picta superbè_ _Texta, semiramia quæ variantur acu._ Pline ^{(a)} et Apulée ^{(b)} semblent être pour la peinture. _Colores diversos picturæ intexere Babylon maximè celebravit, et nomen imposuit._ Les Septante traduisent, ^{(c)} _un habit fin, de diverses couleurs._ Aquila, ^{(d)} _un habit long Babylonien._ L'Auteur de la Vulgate qui a… | …bylonica picta superbè_ _Texta, semiramiâ quæ variantur acu._ Pline ^{(a)} et Apulée ^{(b)} semblent être pour la peinture. _Colores diversos picturæ intexere Babylon maximè celebravit, et nomen imposuit._ Les Septante traduisent, ^{(c)} _un habit fin, de diverses couleurs._ Aquila, ^{(d)} _un habit long babylonien._ L'Auteur de la Vulgate qui a… |
| 0160 | commentary[1].french_commentary | …t usuram vitæ tamquam pecuniæ, nullâ præfixâ die._ La sévérité de ce châtiment étai… | …t usuram vitæ tamquam pecuniæ, nullâ præstitâ die._ La sévérité de ce châtiment étai… |
| 0160 | commentary[2].french_commentary | …ans la tribu de Juda : il met _Maledommim_ sur les confins des tribus de Juda et … | …ans la tribu de Juda : il met _Maledommin_ sur les confins des tribus de Juda et … |
| 0160 | footnotes[(a)].text | …r Josué ; Masius ; Cornelius a Lapide ; Ménochius ; Bonfrère. | …r Josué ; Masius ; Cornelius a Lapide ; Junius ; Ménochius ; Bonfrère. |
| 0160 | footnotes[(b)].text | Cicéron, Tusculanes, question h. 1. | Cicéron, Tusculanes, questions, livre 1. |
| 0160 | verses[24].french | …t tout ce qui était à lui, les menèrent dans la vallée d'Achor, | …t tout ce qui était à lui, les menèrent en la vallée d'Achor, |
| 0160 | verses[24].latin | …el cum eo) duxerunt eos ad vallem Achor ; | …el cum eo) duxerunt eos ad vallem Achor : |
| 0161 | commentary[2].french_commentary | …nifie en Hébreu troubler. _Mah acheretann, yeakareteca Jehova._ Quelques-uns ont cru que la vallée d'Achor avait été appelée ainsi par allusion au nom d'Achan, qui est toujours nommé Achar par les Grecs : Mais il n'est pas besoin de recourir à cette étymologie. L'Hébreu se peut traduire ainsi à la lettre : ^{(b)} _ô combien vous nous avez causé de trouble ! Le Seigneur vous troublera en ce jour ;_ ou, Que le Seigneur vous jette vous-même aujourd'hui dans le trouble. Les Septante : ^{(c)} _Pourquoi avez-vous été pour nous un sujet de malheur ? Que le Seigneur vous extermine comme il fait aujourd'hui._ Quelques Interprètes ^{(d)} ont inféré de cette parole, _aujourd'hui_, que ce malheureux Achan n'avait point été puni en l'autre vie pour son vol ; la peine qu'il souffrit en celle-ci ayant assez expié son crime : Mais quoi qu'il y ait beaucoup d'apparence que son… | …nifie en Hébreu troubler. _Mah acheretanu, jeakareteca Jehova._ Quelques-uns ont cru que la vallée d'Achor avait été appelée ainsi par allusion au nom d'Achan, qui est toujours nommé Achar par les Grecs : Mais il n'est pas besoin de recourir à cette étymologie. L'Hébreu se peut traduire ainsi à la lettre : ^{(b)} _Ô combien vous nous avez causé de trouble ! Le Seigneur vous troublera en ce jour ;_ ou, Que le Seigneur vous jette vous-même aujourd'hui dans le trouble. Les Septante : ^{(c)} _Pourquoi avez-vous été pour nous un sujet de malheur ? Que le Seigneur vous extermine comme il fait aujourd'hui._ Quelques Interprètes ^{(d)} ont inféré de cette parole, _aujourd'hui_, que ce malheureux Achan n'avait point été puni en l'autre vie pour son vol ; la peine qu'il souffrit en celle-ci ayant assez expié son crime : Mais quoiqu'il y ait beaucoup d'apparence que son… |
| 0161 | footnotes[(d)].text | Voyez Mal. et Drusius. | Voyez Masius et Drusius. |
| 0162 | commentary[1].french_commentary | …e violement du Sabbat fut autrefois punie dans le désert, par la lapidation, ^{(a… | …e violement du Sabbat fut autrefois puni dans le désert, par la lapidation, ^{(a… |
| 0162 | commentary[2].latin_quote | CONREGAVERUNT SUPER EUM ACERVUM MAGNUM LAPI… | CONGREGAVERUNT SUPER EUM ACERVUM MAGNUM LAPI… |
| 0162 | footnotes[(g)].text | … Roger, Terre sainte, livre 2, chapitre 27, page 326. | … Roger, Terre sainte, livre 2, chapitre 17, page 326. |
| 0162 | verses[26].latin | Congregavéruntque super eum acervum magnum lapidum, qui permansit usque in præsentem diem. Et aversus est furor Domini ab eis. Vocatúmque est nomen loci illius, vallis Achor, usque hodiè. | Congregaverúntque super eum acervum magnum lapidum, qui permanet usque in præsentem diem. Et aversus est furor Domini ab eis. Vocatúmque est nomen loci illius, vallis Achor, usque hodie. |
| 0164 | commentary[1].french_commentary | …Haï ; ce qui ne fut pas permis à Jéricho… | …Haï ; ce qui ne fut pas permis à Jéricho. |
| 0164 | commentary[2].french_commentary | …s peuples et quelques Généraux ont rejetez, comme indignes de gens de cœur, et comme plus capables de ternir leur gloire, que d'en augmenter l'éclat. Alexandre le Grand disait qu'il ne voulait pas dérober la victoire ; ^{(c)} les anciens Grecs et les Tibareniens avertissaient leurs ennemis du tem… | …s peuples et quelques Généraux ont rejetés, comme indignes de gens de cœur, et comme plus capables de ternir leur gloire, que d'en augmenter l'éclat. Alexandre le Grand disait qu'il ne voulait pas dérober la victoire ; ^{(c)} les anciens Grecs et les Tibaréniens avertissaient leurs ennemis du tem… |
| 0164 | footnotes[(d)].text | Saint Augustin, Question 1 sur Josué. | Saint Augustin, Question 10 sur Josué. |
| 0165 | commentary[1].french_commentary | …par adresse : _Dolus an virtus quis in hôte requirat ?_ Si les stratagèmes et les… | …par adresse : _Dolus an virtus quis in hoste requirat ?_ Si les stratagèmes et les… |
| 0165 | commentary[2].french_commentary | …ons que cinq mille hommes postés entre Bethel et Haï. On a déjà remarqué que Masius ne reconnaît que ces cinq mille hommes mis en embuscade, et vingt-cinq mille pour prendre la ville, persuadé qu'une armée de six cent mille hommes n'aurait pu que causer de l'embarras dans cette occasion, sans aucune nécessité, ni aucun avantage. Mais la plupart des Interprètes reconnaissent deux corps placés en embuscade, tous deux entre Bethel et Haï, l'un de vingt-cinq, et l'au… | …ons que cinq mille hommes postés entre Béthel et Haï. On a déjà remarqué que Masius ne reconnaît que ces cinq mille hommes mis en embuscade, et vingt-cinq mille pour prendre la ville, persuadé qu'une armée de six cent mille hommes n'aurait pu que causer de l'embarras dans cette occasion, sans aucune nécessité, ni aucun avantage. Mais la plupart des Interprètes reconnaissent deux corps placés en embuscade, tous deux entre Béthel et Haï, l'un de vingt-cinq, et l'au… |
| 0165 | verses[3].latin | Surrexítque Josue, et omnis exercitus bellatoru… | Surrexitque Josue, et omnis exercitus bellatoru… |
| 0166 | verses[4].latin | Præcipitque eis, dicens : ponite insidias post … | Præcepítque eis, dicens : ponite insidias post … |
| 0166 | verses[5].latin | …st, accedemus ex adverso contra urbem. Cùmque exierint contra nos, sicut ante fec… | …st, accedemus ex adverso contra urbem. Cúmque exierint contra nos, sicut ante fec… |
| 0166 | verses[6].latin | …nec persequentes ab urbe longiùs protrahebantur : putabunt enim nos fugere sicut p… | …nec persequentes ab urbe longiùs protrahantur : putabunt enim nos fugere sicut p… |
| 0167 | verses[10].latin | …scendit cum senioribus in fronte exercitûs, vallatus auxilio pugnatorum. | …scendit cum senioribus in fronte exercitus, vallatus auxilio pugnatorum. |
| 0167 | verses[9].french | …dant la nuit dans le camp avec le peuple. | …dant la nuit dans le camp avec le peuple, |
| 0170 | commentary[1].french_commentary | …u les Israélites ; ou ils furent prêts dès que le Roi leur eut donné ses ordres, ou bien ils sortiren… | …u les Israélites ; ou ils furent prêts d'abord que le Roi leur eût donné ses ordres, ou bien ils sortiren… |
| 0171 | commentary[1].french_commentary | …les Hébreux ; mais l'Hébreu, ^{(a)} le Caldéen et les Septante n'ont lu qu'une p… | …les Hébreux ; mais l'Hébreu, ^{(a)} le Chaldéen et les Septante n'ont lu qu'une p… |
| 0171 | verses[17].latin | Et ne unus quidem in urbe Hai et Bethel remansisset, qui non perseque… | Et ne unus quidem in urbe Haï et Bethel remansisset, qui non perseque… |
| 0172 | commentary[1].french_commentary | attentifs à l'événement de cette entrepris… | tentifs à l'événement de cette entrepris… |
| 0172 | commentary[2].french_commentary | …'après la défaite de ceux de cette ville, comment ses gens qui étaient en embusca… | …'après la défaite de ceux de cette ville ; comment ses gens qui étaient en embusca… |

## 5f75a617e Finish the Joshua agent review on all 347 pages

426 fields.

| page | field | before | after |
|---|---|---|---|
| 0088 | reference_decisions[0].book | josue |  |
| 0088 | reference_decisions[0].chapter | 2 |  |
| 0088 | reference_decisions[0].field | commentary[0].french_commentary |  |
| 0088 | reference_decisions[0].text | ℣. 6 |  |
| 0088 | reference_decisions[0].verse | 6 |  |
| 0161 | language_decisions[0].text | Mah acheretann, yeakareteca Jehova | Mah acheretanu, jeakareteca Jehova |
| 0173 | commentary[1].french_commentary | …e dard tout de fer, que l'on appelait _gesus_. Voyez les notes du P. de Montfaucon sur les Hexaples d'Origène. On voit dans la description de l'armure de Goliath, qu'il portait son _cidon_ d'airain sur son épaule,^{(a)} qui est l'endroit où l'on rejetait quelquefois le bouclier. On distingue au même endroit^{(b)} le _cidon_, de la lance et de l'épée, aussi bien que dans Job :^{(c)} ce qui fait croire que ce terme hébreu signifie véritablement un bouclier, et non pas une arme offensive. Cependant les Septante^{(d)} en cet endroit l'entendent d'une espèce de javelot appelé _gesos_, et l'auteur de l'Ecclésiastique^{(… | …e dard tout de fer, que l'on appelait _gæsus_. Voyez les notes du P. de Montfaucon sur les Hexaples d'Origène. On voit dans la description de l'armure de Goliath, qu'il portait son _cidon_ d'airain sur son épaule,^{(a)} qui est l'endroit où l'on rejetait quelquefois le bouclier. On distingue au même endroit^{(b)} le _cidon_, de la lance et de l'épée, aussi bien que dans Job :^{(c)} ce qui fait croire que ce terme hébreu signifie véritablement un bouclier, et non pas une arme offensive. Cependant les Septante^{(d)} en cet endroit l'entendent d'une espèce de javelot appelé _gæsos_, et l'auteur de l'Ecclésiastique^{(… |
| 0173 | footnotes[(d)].text | …, Livio, Gellio, Virgile. _Gæsus est telli genus._ | …, Livio, Gellio, Virgile. _Gæsus est teli genus._ |
| 0174 | commentary[1].french_commentary | … est souvent mise pour marquer l'étendue, par exemple ; ^{(c)} _Cette mer spacieu… | … est souvent mise pour marquer l'étendue : par exemple ; ^{(c)} _Cette mer spacieu… |
| 0174 | footnotes[(d)].text | Nombres 2:17 ; Josué 1:14. | Nombres 2:17 ; Job 1:14. |
| 0174 | footnotes[(e)].text | יצאו מין העיר לקראתם | יצאו מן העיר לקראתם |
| 0174 | footnotes[(f)].text | עד אלתי השאיר להם שריד ופליט. 70. ἕως τοῦ μὴ… | עד בלתי השאיר להם שריד ופליט. 70. ἕως τοῦ μὴ… |
| 0174 | verses[20].latin | …um usque conscendere, non potuerunt ultra huc illucque diffugere : præsertim cum hi qui simulaverant fugam, et tendebant ad solitudinem, contra persequentes fortissime restitissent. | …um usque conscendere, non potuerunt ultrà huc illúcque diffugere : præsertim cùm hi qui simulaverant fugam, et tendebant ad solitudinem, contra persequentes fortissimè restitissent. |
| 0174 | verses[21].latin | … ascenderet, reversus percussit viros Hai. | … ascenderet, reversus percussit viros Haï. |
| 0176 | commentary[1].french_commentary | … la nuit, les corps des suppliciés : on peut en voir les raisons sur le Deutéronome. ^{… | … la nuit, les corps des suppliciés : on en peut voir les raisons sur le Deutéronome. ^{… |
| 0176 | commentary[2].french_commentary | …et avant que de commencer la guerre. Joseph ^{(g)} remet cette action à cinq ans ap… | …et avant que de commencer la guerre. Josèphe ^{(g)} remet cette action à cinq ans ap… |
| 0176 | footnotes[(c)].text | Dissertation sur les suplices usités parmi les Hébreux. | Dissertation sur les supplices usités parmi les Hébreux. |
| 0177 | commentary[3].french_commentary | …érémonie du renouvellement de l'alliance. | …érémonie du renouvellement de l'alliance |
| 0178 | commentary[1].french_commentary | An. 2553. entre Dieu et Israël. Les Bersamites immolèrent des hosties au Seigneur en présence de son Arche, renvoyée par les Philistins.^{(a)} Le peuple pour ratifier l'élection de Saül, offre des sacrifices à Galgal.^{(b)} Saül offrit lui-même des holocaustes et des hosties pacifiques dans le camp de Galgal, voyant que Samuel ne venait pas assez tôt, et que son armée se débandait.^{(c)} Samuel ne le reprit pas de cette action, mais seulement de ne l'avoir pas attendu : d'ailleurs ce Prophète n'étant que Lévite, n'avait pas plus de droit de sacrifier, que Saül ; on le voit pourtant quelque temps après qui va à Bethléem, où il offre des victimes pacifiques ;^{(d)} il en offre aussi à Ramatha sa patrie,^{(e)} et à Masphat.^{(f)} L'Écriture nous parle des victimes immolées par David, dans le temps qu'on transporta l'Arche de la maison d'Obed Edom dans la cité de David ;^{(g)} et de celles qu'il offrit dans l'Aire d'Ornan le Jébuséen, sur un autel qu'il avait bâti.^{(h)} Absalom,^{(i)} Adonias,^{(k)} Salomon,^{(l)} et les peuples sous le règne de ce dernier, immolaient sur les hauteurs et hors le Tabernacle. Il semble qu'il n'y avait que l'offrande de l'encens dans le Saint, qui fut entièrement interdite aux Rois. Dieu frappa de lèpre le Roi Ozias,^{(m)} qui voulait s'ingérer dans cette sacrée fonction. On lit dans Josèphe qu'Hérodes sacrifia étant sur le point de passer l… | An. 2553. entre Dieu et Israël. Les Betsamites immolèrent des hosties au Seigneur en présence de son Arche, renvoyée par les Philistins.^{(a)} Le peuple pour ratifier l'élection de Saül, offre des sacrifices à Galgal.^{(b)} Saül offrit lui-même des holocaustes et des hosties pacifiques dans le camp de Galgal, voyant que Samuel ne venait pas assez tôt, et que son armée se débandait.^{(c)} Samuel ne le reprit pas de cette action, mais seulement de ne l'avoir pas attendu : d'ailleurs ce Prophète n'étant que Lévite, n'avait pas plus de droit de sacrifier, que Saül ; on le voit pourtant quelque temps après qui va à Bethléem, où il offre des victimes pacifiques ;^{(d)} il en offre aussi à Ramatha sa patrie,^{(e)} et à Masphat.^{(f)} L'Écriture nous parle des victimes immolées par David, dans le temps qu'on transporta l'Arche de la maison d'Obed Edom dans la cité de David ;^{(g)} et de celles qu'il offrit dans l'Aire d'Ornan le Jébuséen, sur un autel qu'il avait bâti.^{(h)} Absalom,^{(i)} Adonias,^{(k)} Salomon,^{(l)} et les peuples sous le règne de ce dernier, immolaient sur les hauteurs et hors le Tabernacle. Il semble qu'il n'y avait que l'offrande de l'encens dans le Saint, qui fut entièrement interdite aux Rois. Dieu frappa de lèpre le Roi Ozias,^{(m)} qui voulait s'ingérer dans cette sacrée fonction. On lit dans Josèphe qu'Hérode sacrifia étant sur le point de passer l… |
| 0179 | commentary[2].french_commentary | …; d'autres d'un abrégé de la Loi, comme font les bénédictions, et les malédiction… | …; d'autres d'un abrégé de la Loi, comme sont les bénédictions, et les malédiction… |
| 0179 | footnotes[(b)].text | …livre 5, chapitre 2 ; Origène, Homélie 9. | …livre 5, chapitre 2 ; Origène, Homélie 9 ; Tostat, sur ce passage. |
| 0180 | footnotes[(a)].text | Voyez dans Masius ; et Serarius. | Voyez dans Masius et Serarius. |
| 0181 | commentary[3].french_commentary | …t pour en _deçà_ et en _delà_. Les Rois [qui habitaient | …t pour en _deçà_ et en _delà_. Les Rois qui habitaient |
| 0181 | verses[1].latin | …Chananæus, Pherezæus, et Hevæus, et Jebusæus. | …Chananæus, Pherezæus, et Hevæus, et Jebuzæus. |
| 0182 | commentary[4].french_commentary | …urs à la clémence de Josué. _Uno animo eademque sententiâ._ De concert, unanimeme… | …urs à la clémence de Josué. _Uno animo eâdemque sententiâ._ De concert, unanimeme… |
| 0183 | commentary[1].french_commentary | …es volontés. Les anciens miracles faits en Égypte, dans la mer Rouge, dans le déser… | …es volontés. Les anciens miracles faits dans l'Égypte, dans la mer Rouge, dans le déser… |
| 0183 | verses[4].french | Et usant d'adresse, ils prirent des vivres avec eux, et mirent de vieux sacs sur leurs ânes, des outres pour mettre le vin, qui avaient été rom… | Et usant d'adresse, prirent des vivres avec eux, et mirent de vieux sacs sur leurs ânes, des vaisseaux pour mettre le vin, qui avaient été rom… |
| 0183 | verses[4].latin | … cibaria, saccos veteres, asinis imponen-tes, et utres vinarios scissos atque con-sutos, | … cibaria, saccos veteres, asinis imponentes, et utres vinarios scissos atque consutos, |
| 0185 | commentary[1].french_commentary | …xprès. Les Rabbins^{(d)} appellent _chararim_ les gâteaux cuits sous la cendre, e… | …xprès. Les Rabbins^{(d)} appellent _charurim_ les gâteaux cuits sous la cendre, e… |
| 0185 | footnotes[(a)].text | …ez Interpretes sur le lieu cité, et Masi sur ce passage. | …ez Interpretes sur le lieu cité, et Masius sur ce passage. |
| 0185 | footnotes[(d)].text | Lévita ; Munster, au mot. חררא | Lévita ; Munster, au mot חררא |
| 0185 | footnotes[(e)].text | Josué 9:12. | Josué 9:14. |
| 0186 | verses[7].latin | Ne fortè in terrâ, quæ nobis sorte debetur, habitetis, et… | Ne fortè in terra, quæ nobis sorte debetur, habitetis, et… |
| 0187 | verses[10].latin | …morrhæorum qui fuerunt trans Jordanem, Séhon Regi Hesebon, et Og Regi Basan, qui … | …morrhæorum qui fuerunt trans Jordanem, Sehon Regi Hesebon, et Og Regi Basan, qui … |
| 0187 | verses[9].french | … les choses qu'il a faites dans l'Égypte. | … les choses qu'il a faites dans l'Égypte ; |
| 0187 | verses[9].latin | Responderunt : De terra longinqua valde venerunt servi tui in nomine Domini Dei… | Responderunt : De terra longinqua valdè venerunt servi tui in nomine Domini Dei… |
| 0189 | commentary[1].french_commentary | …se de recevoir les Cananéens sous aucune condition de paix n'était pas générale et absolue, mais limitée et conditionnelle ; et quoique les termes de la loi paraissent leur fermer toute sorte d'entrée dans l'alliance, que cependant il y avait une permission implicite de les recevoir sous certaines conditions : Par exemple ; s'ils quittaient leur Religion pour embrasser celle des Hébreux, s'ils se soumettaient avant qu'on les attaquât, et s'ils s'obligeaient à demeurer tributaires et assujettis au peuple du Seigneur. Dans tous ces cas, non seulement on pouvait, mais même on devait leur accorder la paix, lorsqu'ils la demandaient ; il y en a même qui croient qu'on devait la leur offrir avant que de les attaquer, conformément à ce qui est marqué au chapitre xx. 10 : du Deutéronome : _Lorsque vous vous approcherez d'une ville pour l'assiéger, vous lui offrirez premièrement la paix : si elle l'accepte, et qu'elle vous ouvre ses portes, tout le peuple qui s'y trouvera sera conservé, et il vous demeurera assujetti et tributaire._ Josué lui-même confirme cette opinion lorsqu'il dit, qu'il fit mourir tous les Rois de Canaan, dont il est parlé ci-après, ^{(c)} _parce qu'il n'y eut point de ville qui se rendît aux enfants d'Israël, hors les Hévéens, qui demeuraient à Gabaon, et qu'il les prît toutes de force : car ç'avait été la v… | …se de recevoir les Cananéens sous aucunes conditions de paix n'était pas générale et absolue, mais limitée et conditionnelle ; et quoique les termes de la loi paraissent leur fermer toute sorte d'entrée dans l'alliance, que cependant il y avait une permission implicite de les recevoir sous certaines conditions : Par exemple ; s'ils quittaient leur Religion pour embrasser celle des Hébreux, s'ils se soumettaient avant qu'on les attaquât, et s'ils s'obligeaient à demeurer tributaires et assujettis au peuple du Seigneur. Dans tous ces cas, non seulement on pouvait, mais même on devait leur accorder la paix, lorsqu'ils la demandaient ; il y en a même qui croient qu'on devait la leur offrir avant que de les attaquer, conformément à ce qui est marqué au chapitre xx. 10 du Deutéronome : _Lorsque vous vous approcherez d'une ville pour l'assiéger, vous lui offrirez premièrement la paix : si elle l'accepte, et qu'elle vous ouvre ses portes, tout le peuple qui s'y trouvera sera conservé, et il vous demeurera assujetti et tributaire._ Josué lui-même confirme cette opinion lorsqu'il dit, qu'il fit mourir tous les Rois de Canaan, dont il est parlé ci-après, ^{(c)} _parce qu'il n'y eut point de ville qui se rendît aux enfants d'Israël, hors les Hévéens, qui demeuraient à Gabaon, et qu'il les prit toutes de force : car ç'avait été la v… |
| 0189 | footnotes[(a)].text | Tostat ; Serarius ; Magallian., dans Bonfrère ; Vi-Cornelius a Lapide … | Tostat ; Serarius ; Magallian, dans Bonfrère ; Vi-Cornelius a Lapide … |
| 0190 | footnotes[(c)].text | …guerre et de la paix, livre 2, chapitre 22, article 3. | …guerre et de la paix, livre 2, chapitre 13, article 3. |
| 0191 | commentary[4].french_commentary | …il y avait environ huit lieues ; car Joseph ^{(d)} met Gabaon à quarante | …il y avait environ huit lieues ; car Josèphe ^{(d)} met Gabaon à quarante |
| 0191 | footnotes[(b)].text | 3 Rois 21:1-2 et suivants. | 2 Rois 21:1-2 et suivants. |
| 0192 | verses[17].french | … noms ; Gabaon, Caphira, Beroth, et Carithiarim. | … noms ; Gabaon, Caphira, Beroth, et Cariathiarim. |
| 0192 | verses[20].latin | … ira Domini concitetur, si pejeraverimus. | … ira Domini concitetur, si pejeraverimus : |
| 0193 | commentary[1].french_commentary | …as la liberté d'interpréter les lois et les promesses suivant ses intérêts et son… | …as la liberté d'interpréter les lois et ses promesses suivant ses intérêts et son… |
| 0193 | verses[21].latin | Sed sic vivant, ut in ufus univerfæ multitudinis ligna cædant, aquasque co… | Sed sic vivant, ut in usus universæ multitudinis ligna cædant, aquasque co… |
| 0194 | footnotes[(b)].text | Athénée, livre 16, chapitre 22. | Athénée, livre 10, chapitre 22. |
| 0197 | verses[1].latin | Quæ cùm audisset Adonisedec Rex Jerusalem, quòd scilicet cepisset Josue Hai, et subvertisset eam, (sicut enim fecerat Jericho et regi ejus, sic fecit Hai et regi illius,) et quòd transfugissent… | Quæ cùm audîsset Adonisedec Rex Jerusalem, quòd scilicet cepisset Josue Haï, et subvertisset eam, (sicut enim fecerat Jericho et regi ejus, sic fecit Haï et regi illius,) et quòd transfugissent… |
| 0198 | commentary[1].french_commentary | …, qui signifie _Roi de justice :_ on joint le nom de _Zedec_, à celui des Rois de Jérusalem ; et quelques-uns^{(a)} croient avec assez de fondement, que cette ville était anciennement appelée _Zedec_, aussi bien que _Salem_. On peut placer la guerre des cinq Rois ligués contre les Gabaonites, trois jours après^{(b)} l'alliance que ces peuples firent avec Josué. Les cinq Princes alliés étaient voisins, ils crurent qu'il fallait user de diligence pour opprimer Gabaon, avant qu'elle pût recevoir du secours des Israélites. La peur qu'ils avaient de ceux-ci ne leur permit pas de les attaquer directement ; ils attaquèrent les Gabaonites leurs alliés, afin de… | …, qui signifie _Roi de justice :_ on joignait le nom de _Zedec_, à celui des Rois de Jérusalem ; et quelques-uns^{(a)} croient avec assez de fondement, que cette ville était anciennement appelée _Zedec_, aussi bien que _Salem_. On peut placer la guerre des cinq Rois ligués contre les Gabaonites, trois jours après^{(b)} l'alliance que ces peuples firent avec Josué. Les cinq Princes alliés étaient voisins, ils crurent qu'il fallait user de diligence pour opprimer Gabaon, avant qu'elle pût recevoir du secours des Israélites. La peur qu'ils avaient de ceux-ci ne leur permit pas de les attaquer directement ; ils attaquent les Gabaonites leurs alliés, afin de… |
| 0198 | commentary[2].latin_quote | QUOD TRASFUGISSENT GABAONITÆ AD ISRAEL, ET ESSEN… | QUOD TRANSFUGISSENT GABAONITÆ AD ISRAEL, ET ESSEN… |
| 0199 | commentary[3].french_commentary | Les Septante : _À Elam, roi d'Hébron._ Hébron était dans les montagnes au midi du pays de Canaan. Elle échut à la tribu de Juda, et était éloignée d'environ huit ou dix lieues ^{(e)} de Jérusalem. Jérimoth ; il y avait deux villes de ce nom, l'une dans la tribu de Juda, et l'autre dans celle d'Issachar. ^{(f)} La première était à quatre milles d'Éleuthéropolis, ^{(g)} et à environ six lieues de Jérusalem. | Les Septante : _À Élam, roi d'Hébron._ Hébron était dans les montagnes au midi du pays de Canaan. Elle échut à la tribu de Juda, et était éloignée d'environ huit ou dix lieues ^{(e)} de Jérusalem. Jérimoth ; il y avait deux villes de ce nom, l'une dans la tribu de Juda, et l'autre dans celle d'Issachar. ^{(f)} La première était à quatre milles d'Éleuthéropolis, ^{(g)} et environ à six lieues de Jérusalem. |
| 0199 | commentary[4].french_commentary | …ort connue dans l'Écriture ; c'est là où'Amasias, roi de Juda, fut mis à mort par… | …ort connue dans l'Écriture ; c'est là où Amasias, roi de Juda, fut mis à mort par… |
| 0199 | commentary[5].french_commentary | … : _Dabir Roi d'Odollam._ Eusèbe dit qu'Eglon se nommait aussi _Odollam_, et que … | … : _Dabir Roi d'Odollam._ Eusèbe dit qu'Églon se nommait aussi _Odollam_, et que … |
| 0199 | footnotes[(a)].text | Josue IX. II. | Josué 9:11. |
| 0199 | footnotes[(e)].text | …Cellarius, livre 3, chapitre 17, page 346 et Bonfrère, Onomasticon. | …Cellarius, livre 3, chapitre 17, page 347 et Bonfrère, Onomasticon. |
| 0200 | verses[4].latin | Ad me ascendite, et forte præsidium, ut expugnemus Gabaon, qua… | Ad me ascendite, et ferte præsidium, ut expugnemus Gabaon, qua… |
| 0202 | commentary[3].french_commentary | …on quatre lieues de chemin. Le Prophète Abacuc ^{(b)} et Joseph ^{(c)} nous parlent des éclairs et des … | …on quatre lieues de chemin. Le Prophète Habacuc ^{(b)} et Josèphe ^{(c)} nous parlent des éclairs et des … |
| 0203 | commentary[1].french_commentary | … _Soleil arrêtez-vous, etc._ ^{(a)} Le Caldéen suivi de la plupart des Juifs pre… | … _Soleil arrêtez-vous, etc._ ^{(a)} Le Chaldéen suivi de la plupart des Juifs pre… |
| 0203 | commentary[2].latin_quote | SOL CONTRA GABAON NEMOVEARIS, ET LUNA CONTRA VALLEM AIALON. | SOL CONTRA GABAON NE MOVEARIS, ET LUNA CONTRA VALLEM AIALON. |
| 0203 | footnotes[(a)].text | Vide Maf. hic. | Voyez Masius sur cet endroit. |
| 0203 | footnotes[(c)].text | Hexaplorum. Voyez Masius sur cet endroit, et notre D… | Voyez Masius sur cet endroit, et notre D… |
| 0204 | footnotes[(e)].text | …quités judaïques, livre 5, chapitre 2. Διὰ τῆς ἀνακειμένων ἐν τῷ ἱερῷ γραμμάτων. | …quités judaïques, livre 5, chapitre 2. Δηλοῦται, διὰ τῶν ἀνακειμένων ἐν τῷ ἱερῷ γραμμάτων. |
| 0205 | commentary[1].french_commentary | Après la mort de Josué, et lorsqu'on publ… | après la mort de Josué, et lorsqu'on publ… |
| 0205 | commentary[2].french_commentary | …e à Dieu, tandis que le jour était dans la force ; mais cette opinion n'est nulle… | …e à Dieu, tandis que le jour était dans sa force ; mais cette opinion n'est nulle… |
| 0205 | footnotes[(a)].text | בחצו השמים | בחצי השמים |
| 0206 | commentary[1].french_commentary | on avait déjà parcouru dix lignes, ou dix … | on, avait déjà parcouru dix lignes, ou dix … |
| 0206 | footnotes[(b)].text | … et dans Vitas Patrum, livre 2 et livre 5. | … et dans Vitas Patrum, livre 2 et livre 6. |
| 0206 | verses[14].latin | …omino voci hominis, et pugnante pro Israël. | …omino voci hominis, et pugnante pro Israel. |
| 0207 | footnotes[(f)].text | Jonæ I. 16. | Jonas 1:16. |
| 0208 | verses[20].latin | …plagâ magnâ, et usque ad internecionem penè consumptis, hi qui Israel effugere po… | …plagâ magnâ, et usque ad internecionem pænè consumptis, hi qui Israel effugere po… |
| 0208 | verses[21].latin | Reversusque est omnis exercitus ad Josue in Maceda, ubi tunc erant castra, sani et integro numero : nullusque contra filios Israel mutire ausus e… | Reversúsque est omnis exercitus ad Josue in Maceda, ubi tunc erant castra, sani et integro numero : nullúsque contra filios Israel mutire ausus e… |
| 0208 | verses[22].latin | Præcepitque Josue, dicens : Aperite os speluncæ… | Præcepítque Josue, dicens : Aperite os speluncæ… |
| 0208 | verses[23].latin | …egem Jerimoth, Regem Lachis, Regem Eglon, | …egem Jerimoth, Regem Lachis, Regem Eglon. |
| 0209 | footnotes[(b)].text | οὐκ ἐγρυξεν τῶν υἱῶν Ἰσραὴλ οὐδὲ εἷς τῇ γλώσσ… | οὐκ ἔγρυξεν τῶν υἱῶν Ἰσραὴλ οὐδὲ εἷς τῇ γλώσσ… |
| 0209 | verses[24].french | Et après qu'ils eurent été amenés en la présence, il convoqua tout le peuple d… | Et après qu'ils eurent été amenés en sa présence, il convoqua tout le peuple d… |
| 0209 | verses[25].french | …toute crainte, ayez de la fermeté, armez vous de courage ; car c'est ainsi que le… | …toute crainte, ayez de la fermeté, armez-vous de courage ; car c'est ainsi que le… |
| 0210 | verses[29].latin | Transivit autem cùm omni Israël de Maceda in Lebna, et pug… | Transivit autem cum omni Israël de Maceda in Lebna, et pug… |
| 0211 | verses[32].latin | … altero, atque percussit in ore gladii, animamque omnem quæ fuerat in ea, sicut fecerat Lebna. | … altero, atque percussit in ore gladii, omnemque animam quæ fuerat in ea, sicut fecerat Lebna. |
| 0212 | commentary[1].french_commentary | …re toute apparence ; nous croyons qu'il faut plus la rapprocher d'Azot et des Philistins. | …re toute apparence ; nous croyons qu'il la faut plus rapprocher d'Azot et des Philistins. |
| 0212 | commentary[2].french_commentary | …ce premier feu, ceux qui étaient échappé du péril, retournant dans leurs villes,… | …ce premier feu, ceux qui étaient échappés du péril, retournant dans leurs villes,… |
| 0212 | verses[36].latin | Ascendit quoque cum omni Israël de Eglon in Hebron, et pugnavit contra… | Ascendit quoque cum omni Israel de Eglon in Hebron, et pugnavit contra… |
| 0212 | verses[37].french | …r. Il traita Hébron comme il avait fait à Églon, et fit main basse sur tout ce qui… | …r. Il traita Hébron comme il avait fait Églon, et fit main basse sur tout ce qui… |
| 0212 | verses[37].latin | …ecerat Eglon, sic fecit et Hebron : cuncla quæ in ea reperit, consumens gladio. | …ecerat Eglon, sic fecit et Hebron : cuncta quæ in ea reperit, consumens gladio. |
| 0213 | footnotes[(d)].text | Josué 15:16 ; et Juges 1-2. | Josué 15:16 ; et Juges 1:11. |
| 0215 | footnotes[(c)].text | Josué 15:4, 47-51. | Josué 15:4, 47, 51. |
| 0215 | verses[43].latin | Reversusque est cum omni Israel ad locum castro… | Reversúsque est cum omni Israel ad locum castro… |
| 0217 | commentary[4].french_commentary | …ns Pline, ^{(f)} dans Ptolémée, dans Joseph, ^{(g)} et dans Eusèbe. ^{(h)} Ce derni… | …ns Pline, ^{(f)} dans Ptolémée, dans Josèphe, ^{(g)} et dans Eusèbe. ^{(h)} Ce derni… |
| 0218 | commentary[2].french_commentary | …nvoya _dans l'Araba, vis-à-vis de Cénéris._ Ils ont conservé le nom hébreu d'_Ara… | …nvoya _dans l'Araba, vis-à-vis de Cénérit._ Ils ont conservé le nom hébreu d'_Ara… |
| 0219 | commentary[2].french_translation | Les Cananéens d'orient et à l'occident. | Les Cananéens à l'orient et à l'occident. |
| 0219 | footnotes[(b)].text | Indic. XI. 29. | Juges 11:29. |
| 0219 | verses[3].latin | …te et occidente, et Amorrhæum atque Hetheum ac Pherezæum, et Jebusæum in montanis… | …te et occidente, et Amorrhæum atque Hethæum ac Pherezæum, et Jebusæum in montanis… |
| 0220 | commentary[1].french_commentary | … discours, dit saint Augustin.^{(a)} Joseph^{(b)} a avancé que l'armée des Rois lig… | … discours, dit saint Augustin.^{(a)} Josèphe^{(b)} a avancé que l'armée des Rois lig… |
| 0220 | commentary[3].french_commentary | …sont celles du lac de Seméchon, dont Joseph nous a donné la description, et qui est… | …sont celles du lac de Seméchon, dont Josèphe nous a donné la description, et qui est… |
| 0220 | verses[4].latin | …cut arena quæ est in littore maris, equique et currus immensæ multitudinis. | …cut arena quæ est in littore maris, equi quoque et currus immensæ multitudinis. |
| 0222 | commentary[1].french_commentary | Joseph ^{(a)} dit que Josué se trouva en prése… | Josèphe ^{(a)} dit que Josué se trouva en prése… |
| 0223 | commentary[2].french_commentary | …ple réservât ces animaux, de peur qu'il y mît sa confiance, et qu'enflé d'orguei… | …ple réservât ces animaux, de peur qu'il n'y mît sa confiance, et qu'enflé d'orguei… |
| 0223 | footnotes[(c)].text | …ssée, livre O. ἐκ μὲν Σιδῶνος πολυχάλκου | …ssée, livre O. ἐκ μὲν Σιδῶνος πολυχάλκου εὔχομαι εἶναι. |
| 0223 | verses[10].french | Et étant retourné aussitôt, il prit Asor, et en tua le Roi… | Et étant retourné de là aussitôt, il prit Asor, et en tua le Roi… |
| 0224 | commentary[5].french_commentary | …pour la sûreté du pays. Le texte hébreu peut se prendre autrement : ^{(c)} _Mais il ne … | …pour la sûreté du pays. Le texte hébreu se peut prendre autrement : ^{(c)} _Mais il ne … |
| 0225 | footnotes[(c)].text | Louis de Dieu ; Bochart ; voyez Maj. Boëtr. ; Cornelius a Lapide. | Louis de Dieu ; Bochart ; voyez Masius ; Bonfrère ; Cornelius a Lapide. |
| 0226 | commentary[2].french_commentary | Voyez ci-devant le chapitre x. ℣. 14. | Voyez ci-devant le chapitre x. ℣. 41. |
| 0226 | footnotes[(c)].text | מין ההר החלק העולה שעיר ועד בעל גד Symmaqu… | מן ההר החלק העולה שעיר ועד בעל גד Symmaqu… |
| 0226 | verses[16].latin | …, et occidentalem plagam, montémque Israël, et campestria ejus : | …, et occidentalem plagam, montémque Israel, et campestria ejus : |
| 0226 | verses[17].latin | Et partem montis quæ ascendit Seir, usque Baalgad, per planitiem Libani s… | Et partem montis quæ ascendit Seïr, usque Baalgad, per planitiem Libani s… |
| 0227 | commentary[1].french_commentary | ve et rases ; on sait seulement que plusieurs monta… | ve et rase ; on sait seulement que plusieurs monta… |
| 0227 | commentary[3].french_commentary | …années qu'il prit toutes ces villes. Joseph ^{(c)} veut qu'il y ait mis cinq ans ; … | …années qu'il prit toutes ces villes. Josèphe ^{(c)} veut qu'il y ait mis cinq ans ; … |
| 0228 | commentary[2].french_commentary | …and de ses châtiments, qui est l'abandon du pécheur à lui-même, et à sa propre c… | …and de ses châtiments, qui est l'abandonnement du pécheur à lui-même, et à sa propre c… |
| 0228 | verses[21].latin | In illo tempore venit Josue, et disperdidit Enacim de montanis Hebron, et Dabir, … | In illo tempore venit Josue, et interfecit Enacim de montanis Hebron, et Dabir, … |
| 0229 | commentary[2].french_commentary | … était à quatre milles selon Eusèbe, ou huit milles de Diospolis, selon saint Jé… | … était à quatre milles selon Eusèbe, ou à huit milles de Diospolis, selon saint Jé… |
| 0229 | footnotes[(b)].text | עַם עָרֵיהֶם הֶחֱרִים | עִם עָרֵיהֶם הֶחֱרִימָם |
| 0230 | commentary[1].french_commentary | …érivé de _Béne-Anak_, dont on a fait _Phanak_, et ensuite _Phœnix_. Les Phéniciens fondateurs de Carthage, appelèrent cette ville _Chadré-anak_. La demeure d'_Anak_, comme on le voit dans le _Pænulus_ de Plaute. Quoiqu'ils ne fussent … | …érivé de _Béne-Anak_, dont on a fait _Phœnak_, et ensuite _Phœnix_. Les Phéniciens fondateurs de Carthage, appelèrent cette ville _Chadré-anak_. La demeure d'_Anak_, comme on le voit dans le _Pœnulus_ de Plaute. Quoiqu'ils ne fussent … |
| 0232 | verses[1].latin | …em Hermon, et omnem orientalem plagam que respicit solitudinem. | …em Hermon, et omnem orientalem plagam quæ respicit solitudinem. |
| 0233 | commentary[5].french_translation | Depuis le désert jusqu'à la mer de Cénerot, vers l'orient, et jusqu'à la mer | Depuis le désert jusqu'à la mer de Cénérot, vers l'orient, et jusqu'à la mer |
| 0233 | footnotes[(a)].text | Voyez Deutéronome 3:8. | Voyez Masius, et comparez ce passage avec Deutéronome 3:8. |
| 0233 | footnotes[(b)].text | …Antiquités judaïques, livre 4, chapitre 6, 5. | …Antiquités judaïques, livre 4, chapitre 5. |
| 0234 | verses[3].french | … midi, depuis ce qui est au-dessous d'Asdoth, jusqu'à Phasga. | … midi, depuis ce qui est au-dessous d'Asédoth, jusqu'à Phasga. |
| 0235 | commentary[1].french_commentary | en deçà du Jourdain. Quelques-uns d'entre … | au deçà du Jourdain. Quelques-uns d'entre … |
| 0235 | verses[4].latin | Terminus Og REGIS Basan, de reliquiis Raphaim, qui habitavit in Astaroth, et in Edra… | Terminus Og Regis Basan, de reliquiis Raphaïm, qui habitavit in Astaroth, et in Edra… |
| 0237 | footnotes[(i)].text | Josué 19:4. | Josué 19:2, 4. |
| 0237 | footnotes[(k)].text | Voyez Nombres 33:24. | Voyez ce qu'on a dit Nombres 33:24. |
| 0237 | footnotes[(l)].text | Josué 15:15, 35. | Josué 15:35, 15. |
| 0239 | commentary[4].latin_quote | CEDES, | CEDÉS, |
| 0239 | footnotes[(e)].text | Josue XVII. II. | Josué 17:11. |
| 0240 | commentary[3].french_commentary | … Royaume des Assyriens, par le Roi Téglarphalassar. Ces cantons s'étant trouvés r… | … Royaume des Assyriens, par le Roi Téglatphalassar. Ces cantons s'étant trouvés r… |
| 0240 | verses[23].latin | Rex Dôr, et Provinciæ Dor unus ; Rex gentium G… | Rex Dor, et Provinciæ Dor unus ; Rex gentium G… |
| 0241 | commentary[1].french_commentary | …marques sur la carte géographique, page I. | …marques sur la carte géographique, page L. |
| 0243 | footnotes[(f)].text | ימין השיחור אשר על פני מצרים ועל גבול עקרון | מן השיחור אשר על פני מצרים ועד גבול עקרון |
| 0243 | footnotes[(g)].text | …t ; Arias Montanus ; Pagnin ; Munster ; Bonfrère ; Nicolas de Lyre ; Le Clerc. | …t ; Arias Montanus ; Pagnin ; Munster ; Vatable ; Bonfrère ; Nicolas de Lyre ; Le Clerc. |
| 0243 | verses[3].latin | …uinque regulos Philistiim dividitur, Gazeos, et Azotios, Ascalonitas, Gethæos, et… | …uinque regulos Philistiim dividitur, Gazæos, et Azotios, Ascalonitas, Gethæos, et… |
| 0244 | commentary[1].french_commentary | …sleb p. 54. dit que les porteurs d'eau dès qu'ils ont rempli leurs cruches, les fr… | …sleb p. 54. dit que les porteurs d'eau d'abord qu'ils ont rempli leurs cruches, les fr… |
| 0244 | footnotes[(f)].text | …ue, livre 1, chapitre 2. De même, livre 1, chapitre 2. | …ue, livre 1, chapitre 2. De même, livre 2, chapitre 2. |
| 0244 | footnotes[(g)].text | …um finibus fons est quem Nili esse aliqua probabilitate est. Nuchul ab incolis di… | …um finibus fons est quem Nili esse aliquà probabilitate est. Nuchul ab incolis di… |
| 0245 | footnotes[(a)].text | Strabon, livre 16, page 519. | Strabon, livre 16, page 520. |
| 0246 | commentary[1].french_commentary | …phane laissa, dit l'Écriture, ^{(c)} Lysanias pour gouverner toutes les provinces … | …phane laissa, dit l'Écriture, ^{(c)} Lysias pour gouverner toutes les provinces … |
| 0248 | footnotes[(c)].text | 1 Rois 27:2. | 1 Rois 29:2. |
| 0249 | commentary[2].french_commentary | …mmée _Aram_ en hébreu, était limitrophe de la terre de Canaan, du côté du septentrion. Le texte original favorise cette manière de lire ; il porte : _Jusqu'à Aphec, et jusqu'aux frontières de l'Amorrhéen_, (℣. 5) _et la terre de Gibli, et tout le Liban_. En lisant l'Araméen au lieu de l'Amorrhéen, tout cadre fort bien. Josué s'avance de Sidon à Aphec, ville de Syrie, entre Héliopolis et Byblos, où était le temple de Vénus d'Aphec. ^{(b)} C'est de cette même ville d'Aphec dont il est parlé dans les Livres des Rois, ^{(c)} comme de la capitale des rois de Syrie ; de là il passe aux frontières des Syriens, vers Gebal, ou Gabala, qui était dans la Phénicie, selon Ptolémée. | …mmée _Aram_ en hébreu, était limitrophe à la terre de Canaan, du côté du septentrion. Le texte original favorise cette manière de lire ; il porte : _Jusqu'à Aphec, et jusqu'aux frontières de l'Amorrhéen_, (℣. 5) _et la terre de Gibli, et tout le Liban_. En lisant l'Araméen au lieu de l'Amorrhéen, tout cadre fort bien. Josué s'avance de Sidon à Aphec, ville de Syrie, entre Héliopolis et Byblos, où était le temple de Vénus d'Aphec. ^{(b)} C'est de cette même ville d'Aphec dont il est parlé dans les Livres des Rois, ^{(c)} comme de la capitale des rois de Syrie ; de là il passe aux frontières des Syriens, vers Gebal, ou Gabala, qui était dans la Phénicie, suivant Ptolémée. |
| 0250 | verses[6].latin | …onte, à Libano usque ad aquas Maserephotb, universique Sidonii. Ego sum qui deleb… | …onte, à Libano usque ad aquas Maserephoth, universique Sidonii. Ego sum qui deleb… |
| 0250 | verses[9].latin | …llis medio, universaque campestria Medabæ, usque Dibon. | …llis medio, universaque campestria Medaba, usque Dibon. |
| 0251 | verses[17].latin | Et Hesebon cunétisque vicules earum, qui sunt in campestribus : Dibo… | Et Hesebon cunctosque viculos earum, qui sunt in campestribus : Dibo… |
| 0252 | footnotes[(h)].text | Voyez Munster. | Vatable, Munster. |
| 0252 | verses[20].latin | Bethphogor et Afedot Phafga et Bethjesimoth, | Bethphogor et Asedot Phasga et Bethjesimoth, |
| 0253 | commentary[2].french_commentary | …nne et sur la mort de Balaam, Nombres 22 et 31:8. Les Septante ^{(e)} portent ic… | …nne et sur la mort de Balaam, Nombres 22:5 et 31:8. Les Septante ^{(e)} portent ic… |
| 0253 | footnotes[(c)].text | Voyez Michée 5:5 ; Psaumes 82:12. | Voyez Ézéchiel 32:30 ; Michée 5:5 ; Psaumes 82:12. |
| 0254 | commentary[2].french_commentary | …ie vers le midi, et à quinze milles d'Hélebon vers le nord. La tribu de Gad possé… | …ie vers le midi, et à quinze milles d'Hésebon vers le nord. La tribu de Gad possé… |
| 0254 | footnotes[(a)].text | וחצריהן. les Septante : αἱ πόλεις καὶ αἱ… | הערים וחצריהן. les Septante : αἱ πόλεις καὶ αἱ… |
| 0254 | verses[23].french | …et les villages qui lui échurent, selon les familles, et les maisons. | …et les villages qui lui échurent, selon ses familles, et ses maisons. |
| 0254 | verses[24].french | … la terre qu'elle devait posséder selon les familles, dont voici la division. | … la terre qu'elle devait posséder selon ses familles, dont voici la division. |
| 0255 | commentary[7].french_translation | Dans la ville de Bétharan. | Dans la vallée de Bétharan. |
| 0255 | verses[27].latin | …ocoth, et Saphon reliquam partem regni Séhon Regis Hesebon : hujus quoque finis, … | …ocoth, et Saphon reliquam partem regni Sehon Regis Hesebon : hujus quoque finis, … |
| 0258 | verses[1].latin | …am dederunt eis Eleazar Sacerdos et Josué filius Nun, et Principes familiarum per tribus Israël : | …am dederunt eis Eleazar Sacerdos et Josue filius Nun, et Principes familiarum per tribus Israel : |
| 0259 | commentary[1].french_commentary | …prédit autrefois par Jacob, et par Moïse ; justifia la vérité des promesses, et fournit une nouvelle preuve à la religion des Israélites, en leur faisant voir que celui qui avait fait prononcer les prophéties, avait aussi conduit et réglé les sorts. L'Écriture ne nous marque pas bien clairement de quelle manière on s'y prit pour partager la terre au sort, entre les tribus ; mais nous ne voyons que deux moyens de le faire : Le premier, que chacune des tribus, l'une après l'autre en son rang, tire un billet dans lequel était marqué un certain canton du pays, qui lui échouait pour son partage. Le second moyen es… | …prédit autrefois par Jacob, et par Moïse, justifia la vérité des promesses, et fournit une nouvelle preuve à la religion des Israélites, en leur faisant voir que celui qui avait fait prononcer les prophéties, avait aussi conduit et réglé les sorts. L'Écriture ne nous marque pas bien clairement de quelle manière on s'y prit pour partager la terre au sort, entre les tribus ; mais nous ne voyons que deux moyens de le faire : Le premier, que chacune des tribus, l'une après l'autre en son rang, tire un billet dans lequel était marqué un certain canton du pays, qui lui échéait pour son partage. Le second moyen es… |
| 0259 | commentary[2].latin_quote | SED IN EORUM LOCUM SUCCESSERANT… FILII JOSEPH. | SED IN EORUM LOCUM SUCCESSERUNT… FILII JOSEPH. |
| 0260 | commentary[2].french_commentary | …s Lévites, sur les Nombres Chapitre xxxv. | …s Lévites, sur les Nombres Chapitre xxxv, versets 4, 5, 6. |
| 0263 | footnotes[(a)].text | ℣. 7. supra 13:1. | Josué 13:1. |
| 0265 | verses[14].latin | …eo fuit Hebron Caleb filio Jephone Cenezeo usque in præsentem diem : quia secutus… | …eo fuit Hebron Caleb filio Jephone Cenezæo usque in præsentem diem : quia secutus… |
| 0268 | commentary[1].french_commentary | … pour les anciens Hébreux tant devant qu'après la captivité, puisqu'il conservai… | … pour les anciens Hébreux tant devant que d'après la captivité, puisqu'il conservai… |
| 0269 | commentary[2].french_translation | À la pointe de la mer salée, et à cette langue qui est vers le midi. | À la pointe de la mer salée, à cette langue qui est vers le midi. |
| 0269 | footnotes[(a)].text | מין הלשון הפנה נגבה | מן הלשון הפנה נגבה |
| 0270 | commentary[2].french_commentary | …ays de Samarie, dont Pline ^{(d)} et Joseph ^{(e)} ont parlé. En suivant l'ordre ma… | …ays de Samarie, dont Pline ^{(d)} et Josèphe ^{(e)} ont parlé. En suivant l'ordre ma… |
| 0270 | footnotes[(a)].text | … passage. César, Commentaires, livre 3, versets 12, 19. | … passage. César, Commentaires, livre 3, chapitre 12. |
| 0270 | footnotes[(c)].text | 1 Machabées 5:3, Voyez aussi saint Jérôme sur Abdias, chapitres 2 et 5. | 1 Machabées 5:3. Voyez aussi saint Jérôme sur Abdias, verset 19. |
| 0270 | footnotes[(e)].text | … livre 2, chapitres 25 et 28, et livre 31. | … livre 2, chapitres 25 et 28, et livre 3, chapitres 2 et 5. |
| 0270 | reference_decisions[1].aside | other_work |  |
| 0270 | reference_decisions[1].field | footnotes[2].text |  |
| 0270 | reference_decisions[1].text | Abdias, chapitres 2 |  |
| 0270 | reference_decisions[1].why | Saint Jerome on Abdias, his own books |  |
| 0271 | verses[4].french | Et passant de là jusqu'à Assemona, ils arrivent jusqu'au torrent d'Ég… | Et passant de là jusqu'à Asémona, ils arrivent jusqu'au torrent d'Ég… |
| 0271 | verses[4].latin | …, et perveniens ad torrentem Ægypti : eruntque termini ejus mare magnum. Hic erit… | …, et perveniens ad torrentem Ægypti : erúntque termini ejus mare magnum. Hic erit… |
| 0272 | commentary[4].french_commentary | …isent : ^{(b)} _Au midi de la vallée_, ou la Vulgate porte ; _Au midi du torrent_… | …isent : ^{(b)} _Au midi de la vallée_, où la Vulgate porte ; _Au midi du torrent_… |
| 0273 | commentary[1].french_commentary | …ites exprès, le linge qu'elles avaient apporté pour le laver dans le fleuve. Ce fut p… | …ites exprès, le linge qu'elles avaient amené pour le laver dans le fleuve. Ce fut p… |
| 0273 | commentary[2].french_commentary | …e à cause du bruit des tambours dont on jouait pour étouffer les cris des enfants q… | …e à cause du bruit des tambours dont on sonnait pour étouffer les cris des enfants q… |
| 0273 | commentary[3].french_commentary | …entrion, s'élevait de la vallée de Hennon, vers l'occident de Jérusalem, et allai… | …entrion, s'élevait de la vallée de Hennom, vers l'occident de Jérusalem, et allai… |
| 0273 | verses[8].latin | … ad meridiem, hæc est Jerusalem : et indè se erigens ad verticem montis qui est c… | … ad meridiem, hæc est Jerusalem : et inde se erigens ad verticem montis qui est c… |
| 0274 | commentary[3].french_commentary | …ées ;^{(e)} c'est apparemment le même que Éphraïm dont il est parlé dans l'Évangil… | …ées ;^{(e)} c'est apparemment le même qu'Éphraïm dont il est parlé dans l'Évangil… |
| 0274 | commentary[4].french_commentary | …usalem de dix milles, en tirant vers Diopolis. Le nom de _Cariathiarim_ signifie… | …usalem de dix milles, en tirant vers Diospolis. Le nom de _Cariathiarim_ signifie… |
| 0274 | commentary[5].french_commentary | …laquelle était située la ville de _Carias-iarim_. Josué | …laquelle était située la ville de _Cariat-iarim_. Josué |
| 0274 | verses[10].latin | …occidentem, usque ad montem Seir : transitque juxta latus montis Jarim ad aquilonem in Cheslon : et descendit in Bethsames, transitque in Thamna. | …occidentem, usque ad montem Seir : transítque juxta latus montis Jarim ad aquilonem in Cheslon : et descendit in Bethsames, transítque in Thamna. |
| 0274 | verses[9].latin | Pertransitque à vertice montis usque ad fontem aquæ Nephtoa, et pervenit usque ad vicos montis Ephron : inclinaturque in Baala, quæ est Cariathiarim, id … | Pertransítque à vertice montis usque ad fontem aquæ Nephtoa, et pervenit usque ad vicos montis Ephron : inclinatúrque in Baala, quæ est Cariathiarim, id … |
| 0275 | commentary[1].french_commentary | …e Jarim, qui est au septentrion de _Chesson_, ou _Chaslon_, comme l'appelle saint… | …e Jarim, qui est au septentrion de _Cheslon_, ou _Chaslon_, comme l'appelle saint… |
| 0275 | commentary[2].french_commentary | …;^{(d)} elle vint ensuite à celle de Dan ;^{(e)} Eusèbe et saint Jérôme la mettent… | …;^{(d)} elle vint ensuite à celle de Dan.^{(e)} Eusèbe et saint Jérôme la mettent… |
| 0275 | commentary[3].french_commentary | …a frontière, au côté d'Accaron, vers le Septetrion, et tourne vers Sécrons._ On sait qu'Accaron était aux Philistins, et située au couchant des villes, dont on a parlé ; mais on ne sait pas la situation de _Sécrons_, ou _Sécrons_, ou _Sacharona_, comme l'appellent les Septante. On voit par ceci, qu'Accaron était au nord de Betsamés, ou de Thamna, et que la ligne n'allait pas droit d'Accaron à Sécrons. | …a frontière, au côté d'Accaron, vers le septentrion, et tourne vers Sécron._ On sait qu'Accaron était aux Philistins, et située au couchant des villes, dont on a parlé ; mais on ne sait pas la situation de _Sécron_, ou _Sécrona_, ou _Sacharona_, comme l'appellent les Septante. On voit par ceci, qu'Accaron était au nord de Betsamés, ou de Thamna, et que la ligne n'allait pas droit d'Accaron à Sécron. |
| 0275 | commentary[3].french_translation | …rionale d'Accaron, et baisse vers Sécrons. | …rionale d'Accaron, et baisse vers Sécrona. |
| 0276 | commentary[4].french_commentary | …peut revenir au même sens ; il signifie la lettre, la ville où l'on aiguise, où … | …peut revenir au même sens ; il signifie à la lettre, la ville où l'on aiguise, où … |
| 0276 | verses[14].latin | …itque ex ea Caleb tres filios Enac, Sesaï et Ahiman et Tholmaï de stirpe Enac. | …itque ex ea Caleb tres filios Enac, Sesai et Ahiman et Tholmai de stirpe Enac. |
| 0278 | commentary[2].latin_quote | QUI CUM PERGERENT SIMUL, SUASA EST A VIRO S… | QUÆ CUM PERGERENT SIMUL, SUASA EST A VIRO S… |
| 0278 | footnotes[(a)].text | …, sur ce passage ; Vatable ; Drusius ; Catæt'. ; Bonfrère, sur Juges 1:13. | …, sur ce passage ; Vatable ; Drusius ; Cornelius a Lapide ; Bonfrère, sur Juges 1:13. |
| 0279 | commentary[2].french_commentary | …_Elle attendit étant montée sur son âne_. les Septante, ^{(g)} _Elle s'écria de d… | …_Elle attendit étant montée sur son âne_, les Septante, ^{(g)} _Elle s'écria de d… |
| 0279 | footnotes[(d)].text | …atable ; Drusius ; Pagnin ; Grotius ; Majus. | …atable ; Drusius ; Pagnin ; Grotius ; Masius. |
| 0280 | verses[20].french | …tribu des enfants de Juda, divisé selon les familles. | …tribu des enfants de Juda, divisé selon ses familles. |
| 0281 | commentary[5].french_commentary | …ut rendre dans le même sens : _Asor Chaduta, ou les villes d'Hesron, c'est-à-dire… | …ut rendre dans le même sens : _Asor Chadata, ou les villes d'Hesron, c'est-à-dire… |
| 0281 | commentary[5].latin_quote | CARIOTH HERSON, HÆC EST ASOR. | CARIOTH HESRON, HÆC EST ASOR. |
| 0282 | commentary[3].french_commentary | ou Berphalet, c'est-à-dire, _la maison de l'échappé_, ou de la délivrance, ou la maison du Philistin. Eusèbe dit que c'est la même que _Met… | ou Betphalet, c'est-à-dire, _la maison de l'échappé_, ou de la délivrance, ou la maison du Phélitéen. Eusèbe dit que c'est la même que _Met… |
| 0282 | commentary[3].latin_quote | BETHPHELET, | BETPHELET, |
| 0282 | commentary[5].french_commentary | …Juda, aussi bien qu'au chapitre 19:3 du premier des Rois ; ailleurs elle est mise dans la tribu de Siméon. ^{(f)} Mais l'Écriture nous apprend que Siméon habitait au milieu de Juda, et qu'il était répandu parmi son partage. Cette ville était sur le chemin de la Palestine en Égypte, et une des plus méridionales de la Judée. Je ne sais si on peut croire Eusèbe, qui n'éloigne Bersabée de Hébron, que de vingt milles. On trouve dans quelques anciens monuments ^{(g)} _Versabium castrum_, et _Berosaba_, au lieu de Bersabée. | …Juda, aussi bien qu'au chapitre 19:3 du troisième des Rois ; ailleurs elle est mise dans la tribu de Siméon. ^{(f)} Mais l'Écriture nous apprend que Siméon habitait au milieu de Juda, et qu'il était répandu parmi son partage. Cette ville était sur le chemin de la Palestine en Égypte, et une des plus méridionales de la Judée. Je ne sais si on peut croire Eusèbe, qui n'éloigne Bersabée de Hébron, que de vingt milles. On trouve dans quelques anciens monuments ^{(g)} _Versabinum castrum_, et _Berosabæ_, au lieu de Bersabée. |
| 0282 | footnotes[(a)].text | Josué 19:1 ; 1 Paralipomènes 4:28. | Josué 19:2 ; 1 Paralipomènes 4:28. |
| 0282 | verses[28].latin | Et Hasersual et Bersabée et Baziothia, | Et Hasersual et Bersabee et Baziothia, |
| 0284 | commentary[3].latin_quote | ÆNET REMON. | AEN ET REMON. |
| 0284 | footnotes[(d)].text | Hebræi dans Nicolas de Lyre ; et manuscrits ; Vatable ; Grotius ; Junius. | Hebræi dans Nicolas de Lyre ; et Masius ; Vatable ; Grotius ; Junius. |
| 0284 | footnotes[(e)].text | Manuscrits ; Ménochius ; Serarius ; Bonfrère ; Dr… | Masius ; Ménochius ; Serarius ; Bonfrère ; Dr… |
| 0284 | verses[33].french | Et dans la plaine, Estaot, Sarea, Asena, | Et dans la plaine, Estaol, Sarea, Asena, |
| 0284 | verses[33].latin | In campestribus verò : Esthaol et Sarea et Asena, | In campestribus verò : Estaol et Sarea et Asena, |
| 0285 | commentary[5].french_commentary | …on auprès du Térébinthe. On voit par Joseph,^{(f)} par Sozomène et par l'Itinéraire écrit du temps de Théodose, que l'on montrait un Térébinthe à quelques stades d'Hébron, où l'on croyait qu'Abraham avait donné à manger aux trois _Anges_. À l'égard d'Enaïm, ne serait-ce point lui qui serait marqué dans la Genèse, où il est dit que Juda s'approcha de Thamar, _à la porte d'Enaim_, sur le chemin de Thamna.^{(g)} Ce ℣. 34. est assez différent de la Vulgate et de l'Hébreu, dans les Septante : _Thano, Ilathot, et Meani_. Un autre Interprète, _Zano, Adiathaïm et Enaim_. | …on auprès du Térébinthe. On voit par Josèphe,^{(f)} par Sozomène et par l'Itinéraire écrit du temps de Théodose, que l'on montrait un Térébinthe à quelques stades d'Hébron, où l'on croyait qu'Abraham avait donné à manger aux trois _Anges_. À l'égard d'Enaïm, ne serait-ce point lui qui serait marqué dans la Genèse, où il est dit que Juda s'approcha de Thamar, _à la porte d'Enaïm_, sur le chemin de Thamna.^{(g)} Ce ℣. 34. est assez différent de la Vulgate et de l'Hébreu, dans les Septante : _Thano, Iluthot, et Mæani_. Un autre Interprète, _Zano, Adiathaïm et Enaïm_. |
| 0285 | commentary[8].latin_quote | SOCHO, & AZECA, | SOCHO, et AZECA, |
| 0285 | language_decisions[0].text | Thano, Ilathot, et Meani | Thano, Iluthot, et Mæani |
| 0285 | language_decisions[1].text | Zano, Adiathaïm et Enaim | Zano, Adiathaïm et Enaïm |
| 0286 | commentary[10].french_commentary | …e interprète grec : _Chabba, Chamas, Chaslos_. Voyez la nouvelle édition des Hexa… | …e interprète grec : _Chabba, Chamas, Chatlos_. Voyez la nouvelle édition des Hexa… |
| 0286 | commentary[7].french_commentary | …t différente de Jectaël, autrement _Pétré_ en Arabie ; ce fut Amasias roi de Juda qui donna le nom de Jactaël à cette dernière.^{(b)} Les Septan… | …t différente de Jectaël, autrement _Pétra_ en Arabie ; ce fut Amasias roi de Juda qui donna le nom de Jectaël à cette dernière.^{(b)} Les Septan… |
| 0286 | language_decisions[2].text | Chabba, Chamas, Chaslos | Chabba, Chamas, Chatlos |
| 0286 | verses[38].french | Delean, Masépha, Jecthrel, | Delean, Masépha, Jecthel, |
| 0287 | commentary[4].french_commentary | … de Juda, puis elle passa à celle de Simon.^{(b)} Eusèbe nous apprend qu'il y av… | … de Juda, puis elle passa à celle de Siméon.^{(b)} Eusèbe nous apprend qu'il y av… |
| 0287 | commentary[8].french_commentary | …te étant poursuivi par Saül, il faillit être livré à ce Prince par les habitants… | …te étant poursuivi par Saül, il faillit à être livré à ce Prince par les habitants… |
| 0287 | verses[41].latin | Et Gideroth et Bethdagon et Naama et Macéda ; civitates sedecim, et villæ earum. | Et Gideroth et Bethdagon et Naama et Maceda ; civitates sedecim, et villæ earum. |
| 0287 | verses[44].latin | Et Ceila et Achzib et Maresa : civitates novem… | Et Ceïla et Achzib et Maresa : civitates novem… |
| 0288 | commentary[2].french_commentary | …Arabie. Joseph l'appelle toujours _Maresa_. On connaît encore aujourd'hui une vi… | …Arabie. Joseph l'appelle toujours _Maressa_. On connaît encore aujourd'hui une vi… |
| 0288 | footnotes[(a)].text | …ntiquités judaïques, livre 13, chapitre 15, et Guerre des Juifs, livre 1, chapitre… | …ntiquités judaïques, livre 13, chapitre 23, et Guerre des Juifs, livre 1, chapitre… |
| 0288 | verses[49].latin | Et Danna et Cariathsenna, hoc est Dabir : | Et Danna et Cariathsenna, hæc est Dabir : |
| 0290 | commentary[6].french_commentary | ou _Thamnara_. Voyez ce qu'on a dit ci-devant ℣. 10. C… | ou _Thamnata_ : Voyez ce qu'on a dit ci-devant ℣. 10. C… |
| 0290 | verses[57].french | Accaïn, Gabaa, Thamna, qui toutes sont dix villes avec leurs villages. | Accaïn, Gabaa, Thamna, qui toutes font dix villes avec leurs villages. |
| 0291 | commentary[1].french_commentary | …, puisque les mêmes Livres,^{(c)} et Joseph,^{(d)} parlent toujours de Bessur, comme d'une ville très forte, sur les frontières de la Judée, et de l'Idumée ; que Joseph qui nous a décrit avec tant d'exactitude Jérusalem, et tous ses environs, n'aurait pas manqué de nous parler du château de Bessur, s'il n'en eût été éloigné que de cinq stades, ou 625 pas. Enfin, le Syriaque au lieu de cinq stades, en met douze, et cinq ; et dans l'exemplaire Alexandrin cité dans les Polyglottes d'Angleterre, on lit cinq schœnus, ou cinq cordes, au lieu de cinq stades. Le schœnus était différent, selon les cantons, mais le moindre était de trente stades ; et les cinq schœnus sur ce pied-là reviennent à peu près aux vingt milles qu'Eusèbe et saint Jérôme mettent de Jérusalem à Betsur.^{(e)} | …, puisque les mêmes Livres,^{(c)} et Josèphe,^{(d)} parlent toujours de Bessur, comme d'une ville très forte, sur les frontières de la Judée, et de l'Idumée ; que Josèphe qui nous a décrit avec tant d'exactitude Jérusalem, et tous ses environs, n'aurait pas manqué de nous parler du château de Bessur, s'il n'en eût été éloigné que de cinq stades, ou 625 pas. Enfin, le Syriaque au lieu de cinq stades, en met douze, et cinq ; et dans l'exemplaire Alexandrin cité dans les Polyglottes d'Angleterre, on lit cinq schœnus, ou cinq cordes, au lieu de cinq stades. Le schœnus était différent, selon les cantons, mais le moindre était de trente stades ; et les cinq schœnus sur ce pied-là reviennent à peu près aux vingt milles qu'Eusèbe et saint Jérôme mettent de Jérusalem à Bessur.^{(e)} |
| 0291 | commentary[2].french_commentary | … de Gadera ℣. 36. et de Gader chapitre 19:36 et de Gedor, 1 Paralipomènes 4:4. Ceux … | … de Gadera ℣. 36. et de Gader chapitre 12:13 et de Gedor, 1 Paralipomènes 4:4. Ceux … |
| 0291 | commentary[3].french_commentary | …co, Ephrata_, ou _Bethléem, Phagor, et Oëthan, Coulon, Thatam, Tobis, Carem, Gale… | …co, Ephrata_, ou _Bethléem, Phagor, et Oeithan, Coulon, Thatam, Tobis, Carem, Gale… |
| 0291 | language_decisions[1].text | Bethléem, Phagor, et Oëthan, Coulon, Thatam, Tobis, Carem, Gale… | Bethléem, Phagor, et Oeithan, Coulon, Thatam, Tobis, Carem, Gale… |
| 0291 | verses[60].french | Cariat-Baal, qui est la même que Cariath-Iarim… | Cariath-Baal, qui est la même que Cariath-Iarim… |
| 0292 | footnotes[(b)].text | Pline, Histoire naturelle, livre 15, chapitre 17 ; Solin, chapitre 35. | Pline, Histoire naturelle, livre 5, chapitre 17 ; Solin, chapitre 35. |
| 0293 | commentary[1].french_commentary | …s en plus d'un endroit. Par exemple, _Zamoé_ s'y trouve au ℣. 34. et encore au ℣. 56. Gédera, Géderothaim, Gedor et Giderot, ne paraissent qu'une même ville, de même que Jether et Ether, et Esaan, Asan, et Asena ; _Josa_ du ℣. 55. est apparemment la même que _Jeta_ du ℣. 23. _Ziph_ se trouve ici deux fois, au ℣. 24. et au ℣. 55. D'où viennent ces répétitions dans un lieu où il ne s'agit que de donner un catalogue des villes d'une tribu ? D'où viennent des omissions considérables, qu'on ne peut se dispenser de reconnaître ici, et que saint Jérôme lui-même a reconnues ? ^{(a)} Il nous dit qu'on lisait dans les exemplaires des Septante, ^{(b)} onze villes, qui ne paraissent pas dans le Texte Hébreu. Ces villes sont, _Thaco, Ephrata_, autrement, _Bethléem, Phag… | …s en plus d'un endroit. Par exemple, _Zanoé_ s'y trouve au ℣. 34. et encore au ℣. 56. Gédera, Géderothaim, Gedor et Giderot, ne paraissent qu'une même ville, de même que Jether et Ether, et Esaan, Asan, et Asena ; _Jota_ du ℣. 55. est apparemment la même que _Jeta_ du ℣. 23. _Ziph_ se trouve ici deux fois, au ℣. 24. et au ℣. 55. D'où viennent ces répétitions dans un lieu où il ne s'agit que de donner un catalogue des villes d'une tribu ? D'où viennent des omissions considérables, qu'on ne peut se dispenser de reconnaître ici, et que saint Jérôme lui-même a reconnues ? ^{(a)} Il nous dit qu'on lisait dans les exemplaires des Septante, ^{(b)} onze villes, qui ne paraissent pas dans le Texte Hébreu. Ces villes sont, _Thæco, Ephrata_, autrement, _Bethléem, Phag… |
| 0293 | footnotes[(c)].text | Josué 15:28. | Josué 15:12. |
| 0293 | language_decisions[0].text | Thaco, Ephrata | Thæco, Ephrata |
| 0294 | commentary[1].french_commentary | …e ville appartenait à la famille des _Hefronites :_ Par exemple, qui appartenait … | …e ville appartenait à la famille des _Hesronites :_ Par exemple, qui appartenait … |
| 0295 | commentary[1].french_commentary | … la tribu de Juda, et les Jébuséens avait apparemment repris cette ville, et s'y… | … la tribu de Juda, et les Jébuséens avaient apparemment repris cette ville, et s'y… |
| 0295 | footnotes[(d)].text | 2 Rois 5:7. Capit autem David arcem Sion, hæc est civi… | 2 Rois 5:7. Cepit autem David arcem Sion, hæc est civi… |
| 0296 | commentary[1].french_commentary | …s dans les derniers temps, la chose ne fut comme le prétendent les Juifs. Joseph ^{(b)} en parle en plus d'un endroit de… | …s dans les derniers temps, la chose ne fût comme le prétendent les Juifs. Josèphe ^{(b)} en parle en plus d'un endroit de… |
| 0299 | commentary[2].french_commentary | …emin de Jérusalem à Césarée, et dont Joseph a souvent parlé. | …emin de Jérusalem à Césarée, et dont Josèphe a souvent parlé. |
| 0299 | commentary[3].french_translation | Machmethath regarde vers le septentrion. | Machmethath regarde le septentrion. |
| 0299 | verses[3].latin | …os Bethoron inferioris, et Gazer : finiumtúrque regiones ejus mari magno. | …os Bethoron inferioris, et Gazer : finiuntúrque regiones ejus mari magno. |
| 0299 | verses[6].french | …tes vont se terminer à la mer. Machmethah regarde vers le septentrion, et tourne… | …tes vont se terminer à la mer. Machmethath regarde vers le septentrion, et tourne… |
| 0300 | commentary[2].french_commentary | …'Éphraïm et de Manassé tournent vers Thaanath-selo, qui est apparemment la même q… | …'Éphraïm et de Manassé tournent vers Thanath-selo, qui est apparemment la même q… |
| 0300 | commentary[3].french_commentary | …em, ou de Naplouse, vers l'orient. Teglarphalassar prit sur Israël une ville du n… | …em, ou de Naplouse, vers l'orient. Teglatphalassar prit sur Israël une ville du n… |
| 0302 | commentary[1].french_commentary | …'Égypte, ^{(b)} pour la donner en dot à la fille, épouse de Salomon. | …'Égypte, ^{(b)} pour la donner en dot à sa fille, épouse de Salomon. |
| 0304 | commentary[2].french_commentary | …dix cordes,_ ou dix mesures nommées _Schenus,_ qui faisaient chacune soixante sta… | …dix cordes,_ ou dix mesures nommées _Schœnus,_ qui faisaient chacune soixante sta… |
| 0305 | commentary[1].french_commentary | … ; on croit que _Jési_ des Paralipomènes c'est le même que _Jazer_ du Livre des Nombres, ^{(a)} et qu'_Abiezer_ du passage de Josué que nous expliquons. Si cela est, il faudra dire que l'Écriture est contraire à elle-même, et qu'ici elle donne au deçà du Jourdain le partage à des familles, qui l'avaient déjà reçu au-delà du fleuve. Mais il est aisé de répondre que ces familles étant fort nombreuses, on put en diviser quelques-unes, et donner à une partie de la famille d'Epher par exemple, un lot au-delà du Jourdain, et à une autre partie de la même famille, un autre lot au-deçà de ce fleuve. Les parts ne furent pas égales, parce qu'on eut soin de partager le terrain à chaque famille, selon le nombre des personnes qu'elle comprenait. C'est apparemment ce que l'auteur a voulu marquer en disant, qu'on partagea le pays de deçà du Jourdain en dix parts, sans compter ce … | … ; on croit que _Jési_ des Paralipomènes, est le même que _Jazer_ du Livre des Nombres, ^{(a)} et qu'_Abiezer_ du passage de Josué que nous expliquons. Si cela est, il faudra dire que l'Écriture est contraire à elle-même, et qu'ici elle donne au deçà du Jourdain le partage à des familles, qui l'avaient déjà reçu au-delà du fleuve. Mais il est aisé de répondre que ces familles étant fort nombreuses, on put en diviser quelques-unes, et donner à une partie de la famille d'Epher par exemple, un lot au-delà du Jourdain, et à une autre partie de la même famille, un autre lot au-deçà de ce fleuve. Les parts ne furent pas égales, parce qu'on eut soin de partager le terrain à chaque famille, selon le nombre des personnes qu'elle comprenait. C'est apparemment ce que l'auteur a voulu marquer en disant, qu'on partagea le pays de deçà le Jourdain en dix parts, sans compter ce … |
| 0305 | verses[7].latin | …æ respicit Sichem : et egreditur ad dexteram, juxta habitatores fontis Taphuæ. | …æ respicit Sichem : et egreditur ad dextram, juxta habitatores fontis Taphuæ. |
| 0306 | commentary[2].french_translation | …e Taphua, qui est aux confins de Manassé ; fut donnée aux enfants d'Éphraïm. | …e Taphua, qui est aux confins de Manassé, fut donnée aux enfants d'Éphraïm. |
| 0307 | footnotes[(b)].text | …tiquités judaïques, livre 5, chapitre 1.. | …tiquités judaïques, livre 5, chapitre 1. |
| 0307 | verses[10].french | …m, et ce qui est du côté du septentrion à Manassé ; et la mer est à la fin de l'… | …m, et ce qui est du côté du septentrion est à Manassé ; et la mer est à la fin de l'… |
| 0308 | commentary[2].french_commentary | …ées, ^{(b)} dit qu'elle était à six cent stades de Jérusalem, qui font environ 37. lieues ; on la place sur le Jourdain à l'occident de ce fleuve, au-dessous de sa sortie du lac de Tibériade ; on lui donna le nom de Scytopolis, ville des Scythes, et on la trouve sous ce nom dans les Livres des Machabées ; mais on ne sait pas bien à quelle occasion, ni en quel temps les Scythes ont pu s'en emparer. On croit que ce fut après que les dix tribus furent emmenées captives, par Salmanasar Roi d'Assyrie. Mais d'où venaient les Scythes dans la Palestine ? Hérodote nous l'apprend. ^{(c)} Ces peuples après avoir assujetti toute l'Asie, marchèrent droit en Égypte ; comme ils s'étaient déjà avancés jusque dans la Palestine de Syrie, Psalmitichus Roi d'Égypte vint au devant d'eux, et fit tant par ses prières, et par les présents qu'il leur donna, qu'il les détourna d'entrer dans son pays. Les Scythes retournèrent donc sur leurs pas, et étant arrivés à Ascalon, quelques-uns d'entr'eux se mirent à piller le Temple de Venus la Céleste, qui était dans cette vil… | …ées, ^{(b)} dit qu'elle était à six cents stades de Jérusalem, qui font environ 37. lieues ; on la place sur le Jourdain à l'occident de ce fleuve, au-dessous de sa sortie du lac de Tibériade ; on lui donna le nom de Scythopolis, ville des Scythes, et on la trouve sous ce nom dans les Livres des Machabées ; mais on ne sait pas bien à quelle occasion, ni en quel temps les Scythes ont pu s'en emparer. On croit que ce fut après que les dix tribus furent emmenées captives, par Salmanasar Roi d'Assyrie. Mais d'où venaient les Scythes dans la Palestine ? Hérodote nous l'apprend. ^{(c)} Ces peuples après avoir assujetti toute l'Asie, marchèrent droit en Égypte ; comme ils s'étaient déjà avancés jusque dans la Palestine de Syrie, Psalmitichus Roi d'Égypte vint au-devant d'eux, et fit tant par ses prières, et par les présents qu'il leur donna, qu'il les détourna d'entrer dans son pays. Les Scythes retournèrent donc sur leurs pas, et étant arrivés à Ascalon, quelques-uns d'entre eux se mirent à piller le Temple de Vénus la Céleste, qui était dans cette vil… |
| 0308 | verses[11].latin | …quoque En-dor cum viculis suis : similiterque habitatores Thenac cum viculis suis… | …quoque En-dor cum viculis suis : similitérque habitatores Thenac cum viculis suis… |
| 0309 | commentary[2].latin_quote | JELLAAM | JEBLAAM |
| 0309 | commentary[5].latin_quote | THANAO. | THANAC. |
| 0309 | commentary[6].french_commentary | vers le même torrent. Voyez ci-devant. Josué 12:21. | vers le même torrent. Voyez ci-devant Josué 12:21. |
| 0309 | commentary[7].latin_quote | TERTIA PARS UBBIS NOPHET. | TERTIA PARS URBIS NOPHET. |
| 0309 | footnotes[(e)].text | Josué 11:2. In regionibus Dor. et XII. 23. et Provinciæ Dor. | Josué 11:2. In regionibus Dor. et 12:23. et Provinciæ Dor. |
| 0310 | commentary[2].french_commentary | …age les villes qu'on a nommées : _Fuit hereditas Manasse in Issachar, et in Aser,… | …age les villes qu'on a nommées : _Fuit hæreditas Manasse in Issachar, et in Aser,… |
| 0310 | footnotes[(c)].text | … Jérôme, Des lieux hébreux, au mot Nephes-Dor. | … Jérôme, Des lieux hébreux, au mot Nephet-Dor. |
| 0310 | verses[12].latin | Nec potuerunt filii Manasse civitates subvertere, sed cepit Chananæus habitare in terra sua. | Nec potuerunt filii Manasse has civitates subvertere, sed cœpit Chananæus habitare in terra sua. |
| 0311 | commentary[2].french_commentary | … tant qu'il a plu à Dieu de me bénir ?_ il appelle son lot, une corde, selon une … | … tant qu'il a plu à Dieu de me bénir ?_ Il appelle son lot, une corde, selon une … |
| 0312 | commentary[1].french_commentary | ne pas leur faire l'injure de les accuser de menson… | ne leur pas faire l'injure de les accuser de menson… |
| 0312 | verses[16].latin | …ui habitant in terra campestri, in qua sunt Bethsan cum viculis suis, et Jezraël… | …ui habitant in terra campestri, in qua sitæ sunt Bethsan cum viculis suis, et Jezraël… |
| 0313 | commentary[1].french_commentary | …ibézec, à Bézec_ ; c'est-à-dire, qu'ils allèrent l'attaquer à Bézec : Et dans les Rois ^{(d… | …ibézec, à Bézec_ ; c'est-à-dire, qu'ils le furent attaquer à Bézec : Et dans les Rois ^{(d… |
| 0313 | footnotes[(e)].text | 3 Rois 3:8. | 2 Rois 3:8. |
| 0313 | footnotes[(g)].text | … οὐκ ἀρκέσει ἡμῖν τὸ ὄρος τῷ Ἐφραίμ. Aliis οὐκ ἀρέσκει. | … οὐκ ἀρκέσει ἡμῖν τὸ ὄρος τῷ Ἐφραίμ. Alias οὐκ ἀρέσκει. |
| 0316 | footnotes[(b)].text | …ce qu'on a dit sur la Genèse_ xiv. 18. _Et Usser. ad an. 2560._ | …ce qu'on a dit sur la Genèse_ xiv. 18. _Usser. ad an. 2560._ |
| 0317 | footnotes[(c)].text | 2 Paralipomènes 24:6 ; 29:6, 14, et passages semblables. | 2 Paralipomènes 24:6 ; 29:6, et passages semblables. |
| 0318 | commentary[4].french_commentary | …es autres tribus. On ne sait si on députe trois hommes de chacune des douze tribu… | …es autres tribus. On ne sait si on députa trois hommes de chacune des douze tribu… |
| 0319 | commentary[1].french_commentary | …d toutefois à la qualité du terrain. Joseph suppose avec assez de raison, qu'on joi… | …d toutefois à la qualité du terrain. Josèphe suppose avec assez de raison, qu'on joi… |
| 0319 | footnotes[(a)].text | יהודה יעמד על גבלו מנגד ובית יאסף יעמד על גבלו מצפון ואתם תכתבו את הארץ… | יהודה יעמד על גבלו מנגב ובית יוסף יעמד על גבלו מצפון ואתם תכתבו את הארץ… |
| 0319 | verses[6].latin | …t coram Domino Deo vestro mittam vobis hic sortem. | …t coram Domino Deo vestro mittam vobis hîc sortem. |
| 0320 | commentary[2].french_commentary | …e : les oblations, les sacrifices, les dîmes, les prémices, les premiers-nés, et … | …e : les oblations, les sacrifices, les décimes, les prémices, les premiers-nés, et … |
| 0320 | verses[8].latin | …cribite eam, ac revertimini ad me : ut hic coram Domino, in Silo, mittam vobis so… | …cribite eam, ac revertimini ad me : ut hîc coram Domino, in Silo, mittam vobis so… |
| 0321 | verses[12].french | …onal de Jéricho. De là elle monte vers l occident'sur les montagnes, et vient jusqu'au dés… | …onal de Jéricho. De là elle monte vers l'occident sur les montagnes, et vient jusqu'au dés… |
| 0321 | verses[12].latin | …latus Jericho septentrionalis plagæ, et de contra occidentem ad montana conscendens, et perveniens ad solitudinem Bethaven.] | …latus Jericho septentrionalis plagæ, et inde contra occidentem ad montana conscendens, et perveniens ad solitudinem Bethaven. |
| 0322 | footnotes[(a)].text | קצה הדר | קצה ההר |
| 0322 | verses[16].latin | …lem plagam in extrema parte vallis Raphaim. Descenditque in Geennom (id est, vall… | …lem plagam in extrema parte vallis Raphaïm. Descenditque in Geennom (id est, vall… |
| 0322 | verses[18].french | Elle passe jusqu'aux terres élevées qui sont vis-à-vis de la montée d'Adom… | Elle passe jusqu'aux tertres élevés qui sont vis-à-vis de la montée d'Adom… |
| 0323 | commentary[7].french_commentary | L'Hébreu, _Zemaraim_ ; nous n'en connaissons que le nom. | L'Hébreu, _Zemaraïm_ ; nous n'en connaissons que le nom. |
| 0323 | verses[19].french | Elle s'étend vers le septentrion, au-dessus de Beth-hagla, et elle se termine à la pointe de la mer salée, vers le septentrion au bout du Jourdain, qui regarde le midi. | Elle s'étend vers le septentrion, au-delà de Beth-hagla, et elle se termine à la pointe de la mer salée, vers le septentrion au bout du Jourdain, qui regarde le midi, |
| 0323 | verses[19].latin | …rgreditur contra aquilonem Beth-hagla : iúnque exitus ejus contra linguam maris sal… | …rgreditur contra aquilonem Beth-hagla : súntque exitus ejus contra linguam maris sal… |
| 0324 | commentary[4].french_commentary | …ette ville, et y faisait sa demeure. Joseph ^{(e)} met Gabaa à vingt milles de Jéru… | …ette ville, et y faisait sa demeure. Josèphe ^{(e)} met Gabaa à vingt milles de Jéru… |
| 0324 | verses[24].latin | Villa Emona et Ophni et Gabée : civitates duodecim, et villæ earum. | Villa Emona et Ophni et Gabee : civitates duodecim, et villæ earum. |
| 0325 | commentary[5].french_commentary | …)} que l'ancien nom de Jérusalem était Jebus ; on ne sait si elle avait donné son… | …)} que l'ancien nom de Jérusalem était Jébus ; on ne sait si elle avait donné son… |
| 0326 | commentary[2].french_commentary | …es filii ejus, quæ data est ei in monte Éphraïm_. Les Samaritains d'aujourd'hui s… | …es filii ejus, quæ data est ei in monte Ephraïm_. Les Samaritains d'aujourd'hui s… |
| 0328 | commentary[2].french_commentary | Voyez ci-devant chapitre xv. 27. C'est la même qui est nommée _Sabée_ i… | Voyez ci-devant chapitre xv. 28. C'est la même qui est nommée _Sabée_ i… |
| 0328 | commentary[3].french_commentary | Voyez Josué 15:25. | Voyez Josué 15:26. |
| 0328 | verses[2].latin | Eorum in medio possessionis filiorum Judæ : Bersabee et Sabee et Molada, | Eorum in medio possessionis filiorum Juda : Bersabee et Sabee et Molada, |
| 0330 | verses[10].latin | …rum Zabulon per cognationes suas : et fallus est terminus possessionis eorum usque… | …rum Zabulon per cognationes suas : et factus est terminus possessionis eorum usque… |
| 0330 | verses[8].french | … Siméon, distingués selon leurs familles. | … Siméon, distingués selon leurs familles, |
| 0330 | verses[8].latin | …s filiorum Simeon juxta cognationes suas. | …s filiorum Simeon juxta cognationes suas, |
| 0331 | commentary[1].french_commentary | …. 10. vers l'orient à _Ceseleth_, ou _Cafaloth_, comme elle est nommée ci-après a… | …. 10. vers l'orient à _Ceseleth_, ou _Casaloth_, comme elle est nommée ci-après a… |
| 0331 | footnotes[(f)].text | Josué 19:13. | Josué 12:17. |
| 0331 | verses[12].latin | Et reuertitur de Sared contra orientem in fine… | Et revertitur de Sared contra orientem in fine… |
| 0331 | verses[14].latin | …hon : suntque egressus ejus vallis Jephthaël. | …hon : suntque egressus ejus vallis Jephtahel. |
| 0332 | commentary[2].french_commentary | Ce n'est pas la ville de Samarie ; qui est aussi nommée Séméron dans l'Héb… | Ce n'est pas la ville de Samarie, qui est aussi nommée Séméron dans l'Héb… |
| 0332 | verses[15].french | À Catheth, Naalol, Séméron, Jedaia, Bethléhem, douze villes avec leurs vi… | À Catheth, Naalol, Séméron, Jedala, Bethléhem, douze villes avec leurs vi… |
| 0332 | verses[15].latin | Et Catheth et Naalol et Semeron, et Jerala et Bethlehem : civitates duodecim, e… | Et Catheth et Naalol et Semeron, et Jedala et Bethlehem : civitates duodecim, e… |
| 0332 | verses[16].latin | …ulon per cognationes suas : urbes et vicali earum. | …ulon per cognationes suas : urbes et viculi earum. |
| 0333 | verses[18].french | Et il comprenait Jézraël, Cafaloth Sunem, | Et il comprenait Jézraël, Casaloth, Sunem, |
| 0333 | verses[19].latin | Et Hapharaim et Seon, et Anaharath, | Et Hapharaïm et Seon, et Anaharath, |
| 0333 | verses[20].french | Rabboth, Cefion, Abés, | Rabboth, Cesion, Abés, |
| 0333 | verses[21].french | Rameth, En-gannim, En-hadda, Bethphefés, | Rameth, En-gannim, En-hadda, Bethphesés, |
| 0333 | verses[22].french | …sa frontière venait jusqu'à Thabor, Séhefima et Bethsamés, et se terminait au Jou… | …sa frontière venait jusqu'à Thabor, Séhesima et Bethsamés, et se terminait au Jou… |
| 0334 | commentary[1].french_commentary | …orrent de Cisson. Voyez ci-après Juges 4. | …orrent de Cisson. Voyez ci-après Juges 4:6. |
| 0334 | footnotes[(d)].text | ופנע כרמל הימה | ופגע כרמל הימה |
| 0334 | footnotes[(g)].text | Guerre des Juifs, livre 3, chapitre 17. | Guerre des Juifs, livre 2, chapitre 17. |
| 0334 | verses[25].latin | Fuitque terminos corum Halcath et Chali et Bethen et Axaph… | Fuitque terminus eorum Halcath et Chali et Bethen et Axaph… |
| 0335 | commentary[1].french_commentary | … ou Gabbata, la hauteur, en Hébreu ; Joseph^{(e)} parle d'une ville de Gabba près d… | … ou Gabbata, la hauteur, en Hébreu ; Josèphe^{(e)} parle d'une ville de Gabba près d… |
| 0335 | commentary[2].french_commentary | …rivière, et qu'il signifie _trouble_. _Labanath_ signifie blanc. | …rivière, et qu'il signifie _trouble_. _Lebanath_ signifie blanc. |
| 0335 | footnotes[(d)].text | Saint Jérôme, sur Isaïe, livre 48, et sur Jérémie 4. | Saint Jérôme, sur Isaïe 10:18, et sur Jérémie 4:26. Voyez Doubdan, chapitre 53. |
| 0335 | verses[27].latin | …ertransit usque Zabulon, et vallem Jephthaël contra aquilonem in Bethemec, et Nehiel. Egrediturque ad lævam Cabul, | …ertransit usque Zabulon, et vallem Jephtahel contra aquilonem in Bethemec, et Nehiel. Egreditúrque ad lævam Cabul, |
| 0336 | commentary[4].french_commentary | …u'il s'agit ici d'un lieu nommé Chabul, dont Josèphe a parlé dans le livre de sa… | …u'il s'agit ici d'un lieu nommé Chabul, et dont Josèphe a parlé dans le livre de sa… |
| 0336 | footnotes[(g)].text | Joseph de Vita sua. εἰς χαβωλὼ κώμην πτολεμαιδῷ μάλισα γείτων. | Joseph de Vita sua. εἰς χαβουλὼ κώμην πτολεμαιδος μεθόριον οὖσαν. |
| 0336 | footnotes[(h)].text | …λώνης, ἐν τοῖς παραλίοις, πτολεμαΐς γείτον, τὸ μῆκος ἐκτείνεται. | …λώνης, ἐν τοῖς παραλίοις, πτολεμαΐς γείτων, τὸ μῆκος ἐκτείνεται. |
| 0337 | verses[29].latin | Revertiturque in Horma usque ad civitatem munitissimam Tyrum, et usque ad Hosa : erúntque exitus ejus in mare de … | Revertitúrque in Horma usque ad civitatem munitissimam Tyrum, et usque Hosa : erúntque exitus ejus in mare de … |
| 0338 | commentary[1].french_commentary | …s et de roseaux ; les Prêtres Tyriens contaient depuis la fondation de leur ville par Hypsuranius, jusqu'au temps de Sanchoniaton, 2300 ans, c'est-à-dire en plaçant Sanchoniaton du temps de Gédéon, que Tyr était bâtie avant la tour de Babel ; ce qui suffit pour nous faire abandonner cette époque, quand on ne saurait pas que Sanchoniaton est un auteur supposé, comme l'ont montré quelques habiles gens, et comme il est aisé de s'en convaincre par la simple lecture du fragment de son ouvrage, conservé par Eusèbe. Joseph ^{(b)} est bien plus croyable, lorsqu'il dit que cette ville ne fut bâtie que 240 ans avant le Temple de Salomon, ^{(c)} ce qui revient à l'an du monde 2760. environ deux cents ans après Josué. Trogus avait marqué aussi l'année de la fondation de Tyr : Mais Justin son Abréviateur, ou les Copistes de Justin, l'ont oubliée ; cet Auteur nous dit seulement, ^{(d)} que _les Sidoniens ayant été vaincus par le Roi d'Ascalon, vinrent par mer dans un lieu où ils bâtirent la ville de Tyr, l'an … devant la prise de Troie._ Hérodote ^{(e)} qui avait interrogé les Prêtres du Temple d'Hercule de Tyr, dit qu'il avait été fondé avec la ville 2300. ans avant le temps auquel il écrivait. Hérodote vivait vers le temps du retour de la captivité de Babylone, ce qui est bien éloigné du calcul de Joseph. Mais cela montre au moins que les Prêt… | …s et de roseaux ; les Prêtres Tyriens comptaient depuis la fondation de leur ville par Hypsuranius, jusqu'au temps de Sanchoniaton, 2300 ans, c'est-à-dire en plaçant Sanchoniaton du temps de Gédéon, que Tyr était bâtie avant la tour de Babel ; ce qui suffit pour nous faire abandonner cette époque, quand on ne saurait pas que Sanchoniaton est un auteur supposé, comme l'ont montré quelques habiles gens, et comme il est aisé de s'en convaincre par la simple lecture du fragment de son ouvrage, conservé par Eusèbe. Josèphe ^{(b)} est bien plus croyable, lorsqu'il dit que cette ville ne fut bâtie que 240 ans avant le Temple de Salomon, ^{(c)} ce qui revient à l'an du monde 2760. environ deux cents ans après Josué. Trogus avait marqué aussi l'année de la fondation de Tyr : Mais Justin son Abréviateur, ou les Copistes de Justin, l'ont oubliée ; cet Auteur nous dit seulement, ^{(d)} que _les Sidoniens ayant été vaincus par le Roi d'Ascalon, vinrent par mer dans un lieu où ils bâtirent la ville de Tyr, l'an … devant la prise de Troie._ Hérodote ^{(e)} qui avait interrogé les Prêtres du Temple d'Hercule de Tyr, dit qu'il avait été fondé avec la ville 2300. ans avant le temps auquel il écrivait. Hérodote vivait vers le temps du retour de la captivité de Babylone, ce qui est bien éloigné du calcul de Josèphe. Mais cela montre au moins que les Prêt… |
| 0339 | commentary[1].french_commentary | … de Josué dans la terre de Canaan. Mais An. 1561. ce dernier fait étant incertain, il n'es… | … de Josué dans la terre de Canaan. Mais ce dernier fait étant incertain, il n'es… |
| 0340 | footnotes[(b)].text | De la Préparation évangélique, livre 10, chapitres 33 et 34. | De la Préparation évangélique, livre 9, chapitres 33 et 34. |
| 0340 | footnotes[(g)].text | …apitre 2 ; Diodore de Sicile, livre 17, folio 40. | …apitre 2 ; Diodore de Sicile, livre 17, chapitre 40. |
| 0341 | commentary[1].french_commentary | …a nouvelle Tyr. Marsham ^{(a)} veut que l'an 2561 ç'ait été après la prise de l'ancienne, … | …a nouvelle Tyr. Marsham ^{(a)} veut que ç'ait été après la prise de l'ancienne, … |
| 0342 | verses[30].latin | Et Amma et Aphec et Robob. Civitates viginti duæ, et villæ earu… | Et Amma et Aphec et Rohob. Civitates viginti duæ, et villæ earu… |
| 0343 | commentary[1].french_commentary | Venus _Architis_, dans l'Assyrie, ou plutô… | Vénus _Architis_, dans l'Assyrie, ou plutô… |
| 0343 | commentary[5].french_commentary | …_Adami de Neceb_, ou _Adami de la fosse_ ou, du fossé, ou Adami la percée. | …_Adami de Neceb_, ou _Adami de la fosse_, ou du fossé, ou Adami la percée. |
| 0343 | footnotes[(a)].text | מאֵלון בצעננים | מאלון בצעננים |
| 0344 | commentary[1].latin_quote | PER TRANSIT… IN JUDA AD JORDANEM CONTRA ORTU… | PERTRANSIT… IN JUDA AD JORDANEM CONTRA ORTU… |
| 0344 | verses[35].french | Ses villes les plus fortes étaient Assedim, Ser, Emath, Reccath, Cénéreth, | Ses villes les plus fortes étaient Assédim, Ser, Emath, Reccath, Cénéreth, |
| 0345 | footnotes[(e)].text | Josèphe, Guerre des Juifs, livre 4. | Josèphe, Guerre des Juifs, livre 4, au commencement. |
| 0345 | verses[37].latin | Et Cedes et Edrai, En hasor. | Et Cedes et Edrai, En-hasor. |
| 0345 | verses[38].french | Jéron, Magdalel, Horem, Bethanath, et Bersamés, qui sont en tout dix-neuf villes … | Jéron, Magdalel, Horem, Bethanath, et Betsamés, qui sont en tout dix-neuf villes … |
| 0345 | verses[39].latin | Hæc est possessio tribus filiorum Nephthali per cognationes suas, urbes et vicul… | Hæc est possessio tribus filiorum Nephtali per cognationes suas, urbes et vicul… |
| 0346 | footnotes[(a)].text | Voyez Josué xvI. 33. | Voyez Josué 15:33. |
| 0346 | footnotes[(d)].text | Iosue xxI. 23. | Josué 21:23. |
| 0346 | footnotes[(e)].text | I sue xv. 24. | Josué 15:24. |
| 0346 | footnotes[(f)].text | Iosue xIx. ℣. 3. | Josué 19:3. |
| 0346 | reference_decisions[1].book | josue |  |
| 0346 | reference_decisions[1].chapter | 19 |  |
| 0346 | reference_decisions[1].field | footnotes[5].text |  |
| 0346 | reference_decisions[1].text | ℣. 3 |  |
| 0346 | reference_decisions[1].verse | 3 |  |
| 0347 | commentary[2].french_commentary | …Eleutéropolis sur le chemin de Diospolis | …Eleutéropolis sur le chemin de Diospolis. |
| 0348 | commentary[2].french_translation | L'appellant Lésem-Dan. | L'appelant Lésem-Dan. |
| 0348 | commentary[2].latin_quote | VOCANTES NOMEN EIUS, LESEM-DAN. | VOCANTES NOMEN EJUS, LESEM-DAN. |
| 0348 | footnotes[(c)].text | …e. Voyez aussi saint Augustin, Question 10 sur Josué ; et Origène, Homélie 14 ; et Nobilium, sur ce passage. | …e. Voyez aussi saint Augustin, Question 20 sur Josué ; et Origène, Homélie 24 ; et Nobilium, sur ce passage. |
| 0348 | verses[48].latin | … Dan, per cognationes suas, urbes et vici ex iis earum. | … Dan, per cognationes suas, urbes et viculi earum. |
| 0349 | commentary[3].french_commentary | …nt qu'il s'y retirât ; mais il augmenta et il rétablit ce lieu, il s'en rendit com… | …nt qu'il s'y retirât ; mais il augmenta ; il rétablit ce lieu, il s'en rendit com… |
| 0349 | footnotes[(b)].text | Juges 2:9. | Juges 2:9. תמנת חרס par une transposition de lettre ; Cherés, Serech, ou Sareh. |
| 0349 | verses[51].latin | …aculi testimonii, partitique sunt terram au tort Eléaz ar. | …aculi testimonii, partitique sunt terram. |
| 0351 | commentary[1].french_commentary | …njures et du sang de son frère répandu, An. 2562. comme une espèce de devoir ; quoique la … | …njures et du sang de son frère répandu, comme une espèce de devoir ; quoique la … |
| 0352 | footnotes[(a)].text | …, decidam meritò ab inimicis meis inanis._ | …, decidam meritò ab inimicis meis inanis, etc._ |
| 0353 | commentary[1].french_commentary | …ste de prendre des précautions pour ne pas permettre que les coupables en profitent. | …ste de prendre des précautions pour ne permettre pas que les coupables en profitent. |
| 0353 | verses[7].latin | …li, et Sichem in monte Ephraïm et Cariatharbe, ipsa est Hebron, in monte Juda. | …li, et Sichem in monte Ephraïm et Cariat-harbe, ipsa est Hebron, in monte Juda. |
| 0354 | verses[8].latin | …danem contra orientalem plagam Jericho, ftatuerunt Bofor, quæ sita est in campestri solitudine… | …danem contra orientalem plagam Jericho, statuerunt Bosor, quæ sita est in campestri solitudine… |
| 0354 | verses[9].latin | Hæ civitates confirmatæ funt cunctis filiis Israël, et advenis qui habitabant inter vos : ut fugeret ad eas qui animam nefcius percuffiffet, et non moreretur in manu proximi, effufum fanguinem vindicare cupientis, donec staret ante populum expofiturus caufam fuam. | Hæ civitates constitutæ sunt cunctis filiis Israël, et advenis qui habitabant inter eos : ut fugeret ad eas qui animam nescius percussisset, et non moreretur in manu proximi, effusum sanguinem vindicare cupientis, donec staret ante populum expositurus causam suam. |
| 0355 | commentary[1].french_commentary | ni Joseph, ni Philon ne les ont point reconnues ;… | ni Josèphe, ni Philon ne les ont point reconnues ;… |
| 0356 | verses[1].latin | …rum Sacerdotem, et Josue filium Nun, et duces cognationum per singulas tribus fi… | …rum Sacerdotem, et Josue filium Nun, et ad duces cognationum per singulas tribus fi… |
| 0360 | footnotes[(a)].text | ולבני קהת הנותרם | ולבני קהת הנותרים |
| 0360 | verses[6].latin | …nt de tribubus Issachar et Aser et Nephthali, dimidiaque tribu Manasse in Basan, … | …nt de tribubus Issachar et Aser et Nephtali, dimidiaque tribu Manasse in Basan, … |
| 0360 | verses[8].french | …par Moïse, les partageant entre eux par le sort. | …par Moïse, les partageant entre eux par sort. |
| 0360 | verses[8].latin | …cepit Dominus per manum Moysi, singulis forte tribuentcs. | …cepit Dominus per manum Moysi, singulis sorte tribuentes. |
| 0362 | verses[21].french | …ubourgs sur la montagne d'Éphraïm, Gazer. | …ubourgs sur la montagne d'Éphraïm, Gazer, |
| 0363 | footnotes[(g)].text | 1 Paralipomènes 6:68. | 1 Paralipomènes 6:69. |
| 0363 | verses[23].french | …ussi quatre villes, avec leurs faubourgs. | …ussi quatre villes, avec leurs faubourgs, |
| 0364 | commentary[6].french_commentary | Autrement, _Ramos_, et _Anem_. ^{(e)} Voyez Josué 19:21. … | Autrement, _Ramot_, et _Anem_. ^{(e)} Voyez Josué 19:21. … |
| 0364 | verses[29].french | avec leurs faubourgs, Jaramoth et Engannim. | Jaramoth et Engannim. |
| 0365 | commentary[3].french_commentary | … et Thabor est peut-être la même que _Cafeleth Thabor_, dans la même tribu. Quant… | … et Thabor est peut-être la même que _Caseleth Thabor_, dans la même tribu. Quant… |
| 0365 | language_decisions[1].text | Cafeleth Thabor | Caseleth Thabor |
| 0365 | verses[34].french | …a tribu de Zabulon, avec leurs faubourgs. | …a tribu de Zabulon, avec leurs faubourgs, |
| 0366 | commentary[1].french_commentary | …er dans le désert, et ses faubourgs ; Jasa et ses_ | …er dans le désert, et ses faubourgs ; Jaza et ses_ |
| 0366 | verses[36].latin | …tra Jericho civitates refugii, Bosor in folitudine, Mifor et Jaser et Jethson, et Mephaath, civitates quatuor cum fuburbanis fuis. | …tra Jericho civitates refugii, Bosor in solitudine, Misor et Jaser et Jethson, et Mephaath, civitates quatuor cum suburbanis suis. |
| 0367 | commentary[1].french_commentary | …illes ; savoir, _Bosor, Misor, Jazer, Jesson, et Masphaat ;_ et qu'aussitôt après… | …illes ; savoir, _Bosor, Misor, Jazer, Jetson, et Masphaat ;_ et qu'aussitôt après… |
| 0367 | commentary[5].french_commentary | _en Galaad, Maanaim, Hésebon, et Jaser_. Toutes | _en Galaad, Maanaïm, Hésebon, et Jaser_. Toutes |
| 0367 | footnotes[(a)].text | …ις τοῦ ἰορδάνου τὴν ἱεριχὼ ἐκ τῆς φύλης Τουβὴν, τὴν πόλιν τὸ φυγαδευτήριον τοῦ φο… | …ις τοῦ ἰορδάνου τὴν ἱεριχὼ ἐκ τῆς φύλης Ῥουβὴν, τὴν πόλιν τὸ φυγαδευτήριον τοῦ φο… |
| 0368 | commentary[1].french_commentary | …uve de Jaser, qui tombe dans le Jourdain, | …uve de Jaser, qui tombe dans le Jourdain. |
| 0368 | commentary[2].french_commentary | …lle qu'il leur demanda, la ville de Thammasachar dans les montagnes d'Éphraïm, et Josué bâtit cette ville et y demeura ; et il prit les couteaux de pierre avec lesquels il avait circoncis les enfants d'Israël, qui étaient nés dans le voyage du désert, et il les mit en dépôt à Thammasachar._ On verra ci-après ^{(b)} dans … | …lle qu'il leur demanda, la ville de Thamnasachar dans les montagnes d'Éphraïm, et Josué bâtit cette ville et y demeura ; et il prit les couteaux de pierre avec lesquels il avait circoncis les enfants d'Israël, qui étaient nés dans le voyage du désert, et il les mit en dépôt à Thamnasachar._ On verra ci-après ^{(b)} dans … |
| 0368 | verses[39].french | …sraël, furent au nombre de quarante-huit. | …sraël, furent au nombre de quarante-huit, |
| 0369 | verses[41].latin | Deditque Dominus Deus Israëli omnem terram, … | Dedítque Dominus Deus Israëli omnem terram, … |
| 0369 | verses[42].latin | Dataque est ab eo pax in omnes per circuitum nationes : nullusque eis hostium resistere ausus est, se… | Datáque est ab eo pax in omnes per circuitum nationes : nullúsque eis hostium resistere ausus est, se… |
| 0369 | verses[43].latin | …omiserat, irritum fuit, sed rebus expletis sunt omnia. | …omiserat, irritum fuit, sed rebus expleta sunt omnia. |
| 0370 | footnotes[(b)].text | Juges 1:17-18 ; 1:29-31. | Juges 1:27-31. |
| 0372 | commentary[1].french_commentary | … : _Hæc requies mea in sæculum sæculi, hic habitabo, quoniam elegi eam._ _Voici l… | … : _Hæc requies mea in sæculum sæculi, hîc habitabo, quoniam elegi eam._ _Voici l… |
| 0372 | footnotes[(d)].text | Rut. I. 9. | Ruth 1:9. |
| 0373 | commentary[2].french_commentary | …etc._ C'est ainsi que les Septante, le Caldéen et les meilleurs Interprètes l'en… | …etc._ C'est ainsi que les Septante, le Chaldéen et les meilleurs Interprètes l'en… |
| 0373 | footnotes[(b)].text | …רב מאד בכסף ובזהב 70. ἐν χρήμασι πολλοῖς..... καὶ κτήνη πολλὰ σφόδρα, καὶ ἀργύριον κα… | …רב מאד בכסף ובזהב 70. ἐν χρήμασι πολλοῖς… καὶ κτήνη πολλὰ σφόδρα, καὶ ἀργύριον κα… |
| 0374 | commentary[2].french_commentary | …alaad pour tout le pays des Israélites d'de delà du Jourdain, comme on met ailleur… | …alaad pour tout le pays des Israélites de delà du Jourdain, comme on met ailleur… |
| 0375 | commentary[1].french_commentary | …ellement à cette opinion : cependant Joseph ^{(a)} a cru que cet autel avait été dr… | …ellement à cette opinion : cependant Josèphe ^{(a)} a cru que cet autel avait été dr… |
| 0376 | commentary[2].french_commentary | …s avec lui, un Prince par maison de pères dans toutes les tribus d'Israël ; et ch… | …s avec lui, un Prince par maison de père, dans toutes les tribus d'Israël ; et ch… |
| 0377 | verses[18].latin | …istis Dominum, et cras in universum Israël ira ejus desæviet. | …istis Dominum, et cras in universum Israel ira ejus desæviet. |
| 0378 | commentary[3].french_translation | …seul homme, et plût à Dieu que lui seul fût péri pour l'expiation de son crime. | …seul homme, et plût à Dieu que lui seul eût péri pour l'expiation de son crime. |
| 0378 | verses[20].latin | Nonne Achan filius Zare præterivit mandatum Domini, et super omnem populum Israël ira ejus incubuit ? Et ille erat unus homo, atque utinam solus periiffet in scelere suo. | Nonne Achan filius Zare præteriit mandatum Domini, et super omnem populum Israël ira ejus incubuit ? Et ille erat unus homo, atque utinam solus periisset in scelere suo. |
| 0379 | commentary[1].french_commentary | n'avait en part, ne laissa pas d'attirer la colère… | n'avait eu part, ne laissa pas d'attirer la colère… |
| 0379 | footnotes[(e)].text | להעלות עליו עולה ומנחה ועים לעשות עליו זבחי שלמים | להעלות עליו עולה ומנחה ואם לעשות עליו זבחי שלמים |
| 0379 | verses[24].french | …sant cet autel_, a été, que vos enfants ne pourraient bien dire un jour à nos enfan… | …sant cet autel_, a été, que vos enfants pourraient bien dire un jour à nos enfan… |
| 0380 | commentary[1].french_commentary | … la même chose que ce qu'il dit ci-après. ℣.27. _Non est vobis pars in Domino_. Vous avez point de part avec le Seigneur vous n'êtes point de son peuple ; vous ne lui appartenez point vous n'avez point de part à son alliance ni à sa Religion ; vous avez aucun droit à ses sacrifices, à son… | … la même chose que ce qu'il dit ci-après ℣.27. _Non est vobis pars in Domino_. Vous n'avez point de part avec le Seigneur ; vous n'êtes point de son peuple ; vous ne lui appartenez point ; vous n'avez point de part à son alliance ni à sa Religion ; vous n'avez aucun droit à ses sacrifices, à son… |
| 0381 | verses[32].latin | Reversusque est cum principibus à filiis Ruben … | Reversúsque est cum principibus à filiis Ruben … |
| 0381 | verses[33].latin | Placuitque sermo cunclis audientibus. Et laudaverunt Deum fili… | Placuítque sermo cunctis audientibus. Et laudaverunt Deum fili… |
| 0382 | footnotes[(b)].text | …ρτύριόν ἐστι ἀναμέσον ἀυτῶν, ὅτι κύριος ὁ Θεὸς ἀυτῶν ἐστι. Édition romaine : ἐπω… | …ρτύριόν ἐστι ἀναμέσον ἀυτῶν, ὅτι κύριος ἀυτὸς ὁ Θεὸς ἀυτῶν ἐστι. Édition romaine : ἐπω… |
| 0383 | verses[1].french | …é étant déjà vieux et fort avancé en âge. | …é étant déjà vieux et fort avancé en âge, |
| 0383 | verses[1].latin | …e, postquam pacem dederat Dominus Israeli, et subjectis in gyro nationibus univer… | …e, postquam pacem dederat Dominus Israel, et subjectis in gyro nationibus univer… |
| 0383 | verses[2].latin | …et Principes ac duces, et Magistros, dixitque ad eos : Ego senui, et progressiori… | …et Principes ac duces, et Magistros, dixítque ad eos : Ego senui, et progressiori… |
| 0384 | verses[6].latin | Tantùm confortamini, et estole solliciti, ut custodiatis cuncta quæ s… | Tantùm confortamini, et estote solliciti, ut custodiatis cuncta quæ s… |
| 0385 | commentary[2].french_commentary | …l, _mais qu'elle le nommera simplement Ichi_, mon époux ; c'est pour la même raison que David n'appelle pas Gédéon _Jerobaal_, mais _Jeroboschet_ ; ^{(d)} Saint Paul ne veut p… | …l, _mais qu'elle le nommera simplement Ischi_, mon époux ; c'est pour la même raison que David n'appelle pas Gédéon _Jérobaal_, mais _Jéroboschet_ ; ^{(d)} Saint Paul ne veut p… |
| 0386 | commentary[1].french_commentary | …mme on le voit par l'Évangile et par Joseph. | …mme on le voit par l'Évangile et par Josèphe. |
| 0386 | verses[10].latin | Unus è vobis perfequetur hoftium mille viros : quia Dominus Deus ves… | Unus è vobis persequetur hostium mille viros : quia Dominus Deus ves… |
| 0387 | verses[14].latin | …rsæ terræ, et toto animo cognoscetis, quòd de omnibus verbis, quæ se Dominus præs… | …rsæ terræ, et toto animo cognoscetis, quod de omnibus verbis, quæ se Dominus præs… |
| 0388 | commentary[1].french_commentary | … aller où plusieurs sont déjà. _Quin prius me ad plures penetravi_.^{(a)} | … aller où plusieurs sont déjà. _Quin priùs me ad plures penetravi_.^{(a)} |
| 0388 | verses[15].latin | Sicut ergo implevit operé quod promisit, et prospera cuncta vener… | Sicut ergo implevit opere quod promisit, et prospera cuncta vener… |
| 0389 | commentary[1].latin_quote | CONGREGAVITQUE JOSUE OMNES TRIBUS ISRAEL.... ET VOCAVIT MAJORES NATU AC PRINCIPES. | CONGREGAVITQUE JOSUE OMNES TRIBUS ISRAEL… ET VOCAVIT MAJORES NATU AC PRINCIPES. |
| 0389 | verses[1].latin | Congregavitque Josue omnes tribus Israël in Sichem… | Congregavítque Josue omnes tribus Israël in Sichem… |
| 0390 | commentary[1].french_commentary | …la, 1°. Que le Texte Hébreu, le Chaldéen ; toutes les autres versions Orientales, … | …la, 1°. Que le Texte Hébreu, le Chaldéen, toutes les autres versions Orientales, … |
| 0390 | commentary[2].french_commentary | …ire sur la Genèse 11:31. Isaïe 43:27. Sapient. x. 5. et Judith 5:7. | …ire sur la Genèse 11:31. Isaïe 43:27. Sagesse 10:5. et Judith 5:7. |
| 0390 | verses[2].latin | …æc dicit Dominus Deus Israël : Trans flumen habitaverunt patres vestri ab initio, T… | …æc dicit Dominus Deus Israël : Trans fluvium habitaverunt patres vestri ab initio, T… |
| 0392 | verses[11].latin | Transiistisque Jordanem, et venistis ad Jericho… | Transistisque Jordanem, et venistis ad Jericho… |
| 0394 | commentary[2].latin_quote | EJECTI EOS DE LOCIS SUIS, DUOS REGES AMORRHÆO… | EJECI EOS DE LOCIS SUIS, DUOS REGES AMORRHÆO… |
| 0395 | commentary[1].french_commentary | …t se persuader que les paroles de Josué doivent se prendre à la rigueur ; comment serait-i… | …t se persuader que les paroles de Josué se doivent prendre à la rigueur ; comment serait-i… |
| 0395 | verses[14].latin | …go timete Dominum, et servite ei perfectè corde atque verissimo : et auferte Deos… | …go timete Dominum, et servite ei perfecto corde atque verissimo : et auferte Deos… |
| 0396 | footnotes[(d)].text | _Voyez Maïmonide et Talmud, in Seder, sur ce passage, question_ 2. | _Voyez Maïmonide et Talmud, dans Serarius, sur ce passage, question_ 2. |
| 0397 | commentary[2].french_commentary | …circonspection et la maturité nécessaires ; il se défie de l'inconstance et de la… | …circonspection et la maturité nécessaire ; il se défie de l'inconstance et de la… |
| 0399 | commentary[2].french_commentary | … ou de remplir la dernière qui pouvait ne pas être pleine d'écriture. | … ou de remplir la dernière qui pouvait n'être pas pleine d'écriture. |
| 0401 | commentary[2].french_commentary | … celui qui lui devait succéder : ^{(d)} Que le Seigneur le Dieu des esprits de tous les hommes, lui dit-il, choisisse lui-même un homme qui veille sur tout ce,, peuple, qui puisse marcher devant eux et les conduire, qui les mène,, et les ramène, et qui leur serve comme de pasteur. Alors le Seigneur,, dit à Moïse : Prenez Josué fils de Nun, cet homme en qui l'esprit ré-,, side, et imposez-lui les mains ; donnez-lui des préceptes à la vue de,, tout le peuple, et une partie de votre gloire, afin que toute l'assem-,, blée des enfants d'Israël l'écoute et lui obéisse. Peut-on donner une,, plus haute idée de Josué, que de dire q… | … celui qui lui devait succéder : ^{(d)} « Que le Seigneur le Dieu des esprits de tous les hommes, lui dit-il, choisisse lui-même un homme qui veille sur tout ce peuple, qui puisse marcher devant eux et les conduire, qui les mène et les ramène, et qui leur serve comme de pasteur. Alors le Seigneur dit à Moïse : Prenez Josué fils de Nun, cet homme en qui l'esprit réside, et imposez-lui les mains ; donnez-lui des préceptes à la vue de tout le peuple, et une partie de votre gloire, afin que toute l'assemblée des enfants d'Israël l'écoute et lui obéisse. » Peut-on donner une plus haute idée de Josué, que de dire q… |
| 0401 | footnotes[(b)].text | …:45 ; Psaumes 65:3 ; 80:16 ; Isaïe 59:13. | …:45 ; Psaumes 65:3 ; 80:16 ; Isaïe 59:13, etc. |
| 0404 | commentary[1].french_commentary | …dans les lieux où le soleil ne donne pas : V. La source qui produit une rivière, a… | …dans les lieux où le soleil ne donne pas. V. La source qui produit une rivière, a… |
| 0405 | commentary[1].french_commentary | trouvé, et on ne peut lui refuser la sépulture au même endroit. Voilà les dix Ordonnances que les Juifs attribuent à Josué, et à ceux qui furent députés pour partager avec lui la Terre promise. Elles font partie du droit ancien des Hébreux, et on leur donne parmi eux une autorité proportionnée au mérite de celui qu'on en a fait l'Auteur. On lit aussi dans la Chronique des Samaritains, ^{(a)} et dans les Écrits des Juifs, quelques circonstances de la vie de Josué, qui paraissent tout à fait apocryphes. ^{(b)} Les Rois de Canaan ayant été vaincus et mis à mort par Josué, Sobach Roi de la petite Arménie, qui était fils d'un de ces Princes, se ligua avec quarante-cinq Rois des Perses et des Mèdes ; et ayant assemblé une armée aussi nombreuse que le sable de la mer, avec le Géant Japhet, dont la force était redoutable aux plus vaillants ; ils envoyèrent une lettre à Josué, conçue en ces termes : Vous êtes le loup du soir, nous savons que vous avez désolé et mis à mort nos parents, sans pardonner à personne : ainsi sachez que dans trente jours nous irons vous trouver au nombre de quarante-cinq Rois, ayant chacun soixante mille hommes bien armés : Préparez-vous donc, et ne dites pas que vous le ferez après ; car nous viendrons au plus tôt. Josué était assis sur un trône Royal, lorsqu'il reçut ces lettres ; il continua à juger le peuple sans les ouvrir ; il n'en parla pas même au peuple, jusqu'après la fête de Pentecôte, pour ne pas troubler leur joie. Enfin il les assembla, et leur lut les lettres des quarante-cinq Rois. Elles n'ébranlèrent point le courage des Israélites ; mais s'étant jeté la tête contre terre, ils prièrent Josué de répondre à ces lettres insolentes, d'une manière pleine de force et d'aigreur. Il leur lut donc ce qu'il leur avait préparé, qui contenait en substance ; Que la force d'Israël était toute dans la vertu de son Dieu ; qu'ils avaient éveillé le lion qui dormait ; qu'ils eussent à se préparer eux-mêmes au combat, et que dans sept jours il irait les attaquer : Nous avons avec nous les Anges du Très-Haut, et une armée de six cents mille hommes, en faveur desquels le Sei… | trouve, et on ne peut lui refuser la sépulture au même endroit. Voilà les dix Ordonnances que les Juifs attribuent à Josué, et à ceux qui furent députés pour partager avec lui la Terre promise. Elles font partie du droit ancien des Hébreux, et on leur donne parmi eux une autorité proportionnée au mérite de celui qu'on en a fait l'Auteur. On lit aussi dans la Chronique des Samaritains, ^{(a)} et dans les Écrits des Juifs, quelques circonstances de la vie de Josué, qui paraissent tout à fait apocryphes. ^{(b)} Les Rois de Canaan ayant été vaincus et mis à mort par Josué, Sobach Roi de la petite Arménie, qui était fils d'un de ces Princes, se ligua avec quarante-cinq Rois des Perses et des Mèdes ; et ayant assemblé une armée aussi nombreuse que le sable de la mer, avec le Géant Japhet, dont la force était redoutable aux plus vaillants ; ils envoyèrent une lettre à Josué, conçue en ces termes : Vous êtes le loup du soir, nous savons que vous avez désolé et mis à mort nos parents, sans pardonner à personne : ainsi sachez que dans trente jours nous irons vous trouver au nombre de quarante-cinq Rois, ayant chacun soixante mille hommes bien armés : Préparez-vous donc, et ne dites pas que vous le ferez après ; car nous viendrons au plus tôt. Josué était assis sur un trône Royal, lorsqu'il reçut ces lettres ; il continua à juger le peuple sans les ouvrir ; il n'en parla pas même au peuple, jusqu'après la fête de Pentecôte, pour ne pas troubler leur joie. Enfin il les assembla, et leur lut les lettres des quarante-cinq Rois. Elles n'ébranlèrent point le courage des Israélites ; mais s'étant jeté la tête contre terre, ils prièrent Josué de répondre à ces lettres insolentes, d'une manière pleine de force et d'aigreur. Il leur lut donc ce qu'il leur avait préparé, qui contenait en substance ; Que la force d'Israël était toute dans la vertu de son Dieu ; qu'ils avaient éveillé le lion qui dormait ; qu'ils eussent à se préparer eux-mêmes au combat, et que dans sept jours il irait les attaquer : Nous avons avec nous les Anges du Très-Haut, et une armée de six cent mille hommes, en faveur desquels le Sei… |
| 0406 | commentary[1].french_commentary | An. 1570. quarante-cinq Rois ; mais la mère de Sobach… | rante-cinq Rois ; mais la mère de Sobach… |
| 0407 | commentary[2].french_commentary | …ndé, et ils sont là jusqu'aujourd'hui._ saint Augustin avait cette addition dans son texte, comme il paraît par sa question trentième sur Josué. On assure ^{(a)} aussi qu'on fit graver sur son tombeau la figure du Soleil, comme un monument de ce qu'il avait fait dans la fameuse journée de Gabaon, où il arrêta le Soleil et la Lune. On veut même ^{(b)} que le nom de _Thamnath-Saré_, fût changé en celui de _Thannat-hares_, ^{(c)} qui signifie le reste… | …ndé, et ils sont là jusqu'aujourd'hui._ Saint Augustin avait cette addition dans son texte, comme il paraît par sa question trentième sur Josué. On assure ^{(a)} aussi qu'on fit graver sur son tombeau la figure du Soleil, comme un monument de ce qu'il avait fait dans la fameuse journée de Gabaon, où il arrêta le Soleil et la Lune. On veut même ^{(b)} que le nom de _Thamnath-Saré_, fût changé en celui de _Thamnat-hares_, ^{(c)} qui signifie le reste… |
| 0407 | footnotes[(a)].text | Les rabbins, dans Masius ; Sṛrat. ; et d'autres. | Les rabbins, dans Masius ; Serarius ; et d'autres. |
| 0407 | verses[30].french | Et ils l'enterrèrent dans son héritage en Thamnath-saré, qui est situé sur la mon… | Et ils l'enterrèrent dans son héritage à Thamnath-saré, qui est situé sur la mon… |
| 0408 | footnotes[(b)].text | תמנת סרח Thamnash-Saré. | תמנת סרח Thamnath-Saré. |
| 0408 | footnotes[(g)].text | Villalpand, livre 3, chapitre 3. | Villamont, livre 3, chapitre 3. |
| 0409 | commentary[2].french_commentary | …eph avant sa mort pria ses frères de ne pas le laisser dans l'Égypte, mais de porter s… | …eph avant sa mort pria ses frères de ne le pas laisser dans l'Égypte, mais de porter s… |
| 0409 | commentary[2].latin_quote | OSSA QUOQUE JOSEPH… SEPELERUNT IN SICHEM. | OSSA QUOQUE JOSEPH… SEPELIERUNT IN SICHEM. |
| 0410 | commentary[1].french_commentary | … brebis, ou selon l'hébreu, pour _cent kesita_ ; il est croyable qu'ayant acheté … | … brebis, ou selon l'hébreu, pour _cent késita_ ; il est croyable qu'ayant acheté … |

## 48139cb33 Record Joshua reference decisions after the review

14 fields.

| page | field | before | after |
|---|---|---|---|
| 0270 | reference_decisions[1].book |  | abdias |
| 0270 | reference_decisions[1].chapter |  | 1 |
| 0270 | reference_decisions[1].field |  | footnotes[2].text |
| 0270 | reference_decisions[1].text |  | verset 19 |
| 0270 | reference_decisions[1].verse |  | 19 |
| 0309 | reference_decisions[0].book |  | josue |
| 0309 | reference_decisions[0].chapter |  | 12 |
| 0309 | reference_decisions[0].field |  | footnotes[4].text |
| 0309 | reference_decisions[0].text |  | 12:23 |
| 0309 | reference_decisions[0].verse |  | 23 |
| 0335 | reference_decisions[0].aside |  | other_work |
| 0335 | reference_decisions[0].field |  | footnotes[3].text |
| 0335 | reference_decisions[0].text |  | chapitre 53 |
| 0335 | reference_decisions[0].why |  | Doubdan |

## 0952abf45 Settle the open Joshua review cards

77 fields.

| page | field | before | after |
|---|---|---|---|
| 0133 | commentary[2].french_commentary | …onforme à la première idée qu'on a donné de cette marche ; et on verra ci-après … | …onforme à la première idée qu'on a donnée de cette marche ; et on verra ci-après … |
| 0143 | footnotes[(f)].text | …ατος γέγονε, καὶ ἐπάρατον ἐψηφίσθη τὸ ἐπ ἀυτὴν κατοικῆσαι τίνα. | …ατος γέγονε, καὶ ἐπάρατον ἐψηφίσθη τὸ ἐπ’ αὐτῇ κατοικῆσαι τίνα. |
| 0144 | commentary[2].french_commentary | …ais il perdit son fils aîné nommé _Abiran_, lorsqu'il en jeta les fondements, et … | …ais il perdit son fils aîné nommé _Abiram_, lorsqu'il en jeta les fondements, et … |
| 0144 | footnotes[(b)].text | Vide Isucrat. in Panegyr. | Voyez Isocrate, dans le Panégyrique. |
| 0151 | footnotes[(h)].text | Apud Maf. hic. | Voyez Masius, sur ce passage. |
| 0157 | footnotes[(f)].text | Iohan. ix. 24. | Jean 9:24. |
| 0158 | footnotes[(f)].text | Jona III. 6. | Jonas 3:6. |
| 0160 | footnotes[(c)].text | Eusèbe, Des lieux hébreux, primo loco in Achor, etc. | Eusèbe, Des lieux hébreux, au premier article « Achor », sur le livre de Josué. |
| 0161 | footnotes[(b)].text | מה עכרתנו יעכרתך יהוה _Quid turbâsti nos ? turbet te Dominus, uti et sequitur._ | מה עכרתנו יעכרך יהוה |
| 0173 | footnotes[(b)].text | …. 45. _Tu venis ad me in gladio, et hasta et clypeo._ | …. 45. _Tu venis ad me in gladio, et hastâ et clypeo._ |
| 0176 | footnotes[(a)].text | …infelici suspendito._ Tite-Live, livre 14 ; Sénèque, Lettre 101. | …infelici suspendito._ Tite-Live, livre 1 ; Sénèque, Lettre 101. |
| 0176 | footnotes[(b)].text | ἐπὶ ξύλον διδύμον. | ἐπὶ ξύλου διδύμου. |
| 0178 | commentary[1].french_commentary | An. 2553. entre Dieu et Israël. Les Betsamites imm… | entre Dieu et Israël. Les Betsamites imm… |
| 0178 | footnotes[(h)].text | 2 Rois 24:15, 24 ; 1 Paralipomènes 21:26. | 2 Rois 24:24-25 ; 1 Paralipomènes 21:26. |
| 0178 | footnotes[(m)].text | 2 Rois 15:32. | 2 Rois 15:12. |
| 0179 | footnotes[(a)].text | … καὶ τὰς σεμνοτάτας καὶ ἀῤῥήτους ἡ γυνὴ ἀυτοῦ ἐποίει εἰκότως βασιλίσσα οὖσα. | … καὶ τὰς σεμνοτάτας καὶ ἀῤῥήτους ἡ γυνὴ αὐτοῦ ἐποίει εἰκότως βασίλισσα οὖσα. |
| 0181 | verses[1].latin | Quibus auditis, cuncti Reges qui trans Jordanem, qui versabantur in monta… | Quibus auditis, cuncti Reges trans Jordanem, qui versabantur in monta… |
| 0182 | verses[3].latin | At hi qui habitant in Gabaon, audientes cuncta quæ fecer… | At hi qui habitabant in Gabaon, audientes cuncta quæ fecer… |
| 0184 | footnotes[(d)].text | ξηρὸς καὶ εὐρωτιῶν καὶ βιβρωμένος. A. ξηρὸς καὶ ἐψαθυρωμένος. S. … | ξηρὸς καὶ εὐρωτιῶν καὶ βεβρωμένος. A. ξηρὸς καὶ ἐψαθυρωμένος. S. … |
| 0185 | footnotes[(a)].text | Voyez Interpretes sur le lieu cité, et Masius sur ce p… | Voyez les Interprètes sur le lieu cité, et Masius sur ce p… |
| 0189 | footnotes[(a)].text | …; Serarius ; Magallian, dans Bonfrère ; Vi-Cornelius a Lapide de ; et saint Augustin, Question 13 sur Josué. | …; Serarius ; Magallian, dans Bonfrère ; voyez aussi saint Augustin, Question 13 sur Josué. |
| 0189 | footnotes[(b)].text | …ébreux ; et Masius ; Bonfrère ; Serarius. | …ébreux ; et Masius ; Bonfrère ; Serarius ; Cornelius a Lapide. |
| 0194 | footnotes[(a)].text | Vide Serrar. qu 17. Niheman. in Mof. | Voyez Serarius, question 17. Nahmanide, dans Masius. |
| 0194 | footnotes[(d)].text | Bernier, Lettres de l'état d'Indoustan, 205. 207. | Bernier, Lettres de l'état d'Indoustan, page 205, 207. |
| 0200 | footnotes[(c)].text | _Genes._ xxiij. 2. 3. et xxv. 9. 10. | Genèse 23:2-3 et 25:9-10. |
| 0202 | footnotes[(b)].text | Abacuc III. 11. | Habacuc 3:11. |
| 0204 | footnotes[(a)].text | … גוי אויביו. ἕως ἠμύνατο ὁ θεὸς τοὺς ἐχθοὺς ἀυτῶν. Symmaque et l'Arabe. | … גוי אויביו. ἕως ἠμύνατο ὁ θεὸς τοὺς ἐχθροὺς ἀυτῶν. Symmaque et l'Arabe. |
| 0207 | footnotes[(g)].text | Vide Maf. hic. | Voyez Masius sur cet endroit. |
| 0209 | footnotes[(b)].text | …υξεν τῶν υἱῶν Ἰσραὴλ οὐδὲ εἷς τῇ γλώσσῃ ἀυτοῦ. | …υξεν τῶν υἱῶν Ἰσραὴλ οὐδὲ εἷς τῇ γλώσσῃ αὐτοῦ. |
| 0210 | verses[28].latin | …misit in ea saltem parvas reliquias. Fecitque Regi Macedæ, sicut fecerat Regi Jer… | …misit in ea saltem parvas reliquias. Fecítque Regi Macedæ, sicut fecerat Regi Jer… |
| 0214 | commentary[1].french_commentary | …on y met Betsamés, Aïalon, Gaderot, Soco Thamna etc. Simon Machabée bâtit la vil… | …on y met Betsamés, Aïalon, Gaderot, Soco, Thamna etc. Simon Machabée bâtit la vil… |
| 0220 | commentary[2].french_commentary | …s, comme on le voit dans le siège de Troyes, et les Rois d'Israël eux-mêmes étaient… | …s, comme on le voit dans le siège de Troie, et les Rois d'Israël eux-mêmes étaient… |
| 0221 | commentary[1].french_commentary | …ent de Cisson, et dans le canton de Méron, pour disputer l'entrée de leur pays au… | …ent de Cisson, et dans le canton de Mérom, pour disputer l'entrée de leur pays au… |
| 0223 | footnotes[(d)].text | … 19. Sidon artifex vitri, Thebarumque Bœtiarum parens. | … 19. Sidon artifex vitri, Thebarumque Bœotiarum parens. |
| 0223 | language_decisions[0].text | Sidon artifex vitri, Thebarumque Bœtiarum parens | Sidon artifex vitri, Thebarumque Bœotiarum parens |
| 0232 | footnotes[(d)].text | Voyez nouvelle édition ; les Hexaples, sur ce passage. | Voyez la nouvelle édition des Hexaples, sur ce passage. |
| 0236 | footnotes[(a)].text | מבעל גד בבקעה הלבנון ועד ההר החלק העולה שעירה | מבעל גד בבקעת הלבנון ועד ההר החלק העולה שעירה |
| 0240 | footnotes[(d)].text | 3 Rois 9:12-13. בארץ גלול | 3 Rois 9:12-13. בארץ גליל |
| 0243 | footnotes[(a)].text | Josué 11:10-11 ; et Bonfrère, sur ce passage. | Josué 11:10, 12 ; et Bonfrère, sur ce passage. |
| 0243 | footnotes[(g)].text | Les Hébreux ; Tite-Live ; Tostat ; Arias Montanus ; Pagnin ; Munst… | Les Hébreux ; Nicolas de Lyre ; Tostat ; Arias Montanus ; Pagnin ; Munst… |
| 0257 | verses[31].french | …tié de Galaad, Astaroth, et Édraï, ville du Royaume d'Og en Basan, _tout cela, d… | …tié de Galaad, Astaroth, et Édraï, villes du Royaume d'Og en Basan, _tout cela, d… |
| 0261 | commentary[2].latin_quote | NOSTI QUOD LOCUTUS SIT DOMINUS… DE ME. | NOSTI QUID LOCUTUS SIT DOMINUS… DE ME. |
| 0270 | commentary[2].french_commentary | …Selmona._ Ils ne parlent point de _Carcar ; et au lieu d'Adar, ils lisent Sarada … | …Selmona._ Ils ne parlent point de _Carcaa ; et au lieu d'Adar, ils lisent Sarada … |
| 0270 | footnotes[(a)].text | Voyez Clericum sur ce passage. César, Commentaires, li… | Voyez Le Clerc sur ce passage. César, Commentaires, li… |
| 0278 | footnotes[(c)].text | ויהי בביאה ותסיתהו לשאול מאת אביה שדה וגו | ויהי בבואה ותסיתהו לשאול מאת אביה שדה וגו |
| 0280 | commentary[2].french_commentary | …aque ^{(e)} sur le premier des Juges ℣. _Une possession, (un champ) en haut, et … | …aque ^{(e)} sur le premier des Juges ℣. 15. _Une possession, (un champ) en haut, et … |
| 0280 | footnotes[(e)].text | Symmaque : κτᾶσιν ἐν ὑψηλοτέροις, καὶ κτῆσιν ἐν κοιλοτ… | Symmaque : κτῆσιν ἐν ὑψηλοτέροις, καὶ κτῆσιν ἐν κοιλοτ… |
| 0280 | reference_decisions[0].book |  | judges |
| 0280 | reference_decisions[0].chapter |  | 1 |
| 0280 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0280 | reference_decisions[0].text |  | ℣. 15 |
| 0280 | reference_decisions[0].verse |  | 15 |
| 0281 | commentary[2].french_commentary | … est la même que _Jota_ du chapitre 21:15 et la même que Jethnam, qu'Eusèbe met à… | … est la même que _Jota_ du chapitre 21:16 et la même que Jethnam, qu'Eusèbe met à… |
| 0281 | footnotes[(b)].text | I. Reg. XXIII. XIVI. | 1 Rois 23:14. |
| 0281 | reference_decisions[0].text | chapitre 21:15 | chapitre 21:16 |
| 0286 | verses[39].french | Lachis, Baschat, Eglon, | Lachis, Bascath, Eglon, |
| 0287 | commentary[7].french_commentary | …m_. Un autre interprète grec ancien : _Cela, Amesai, Zen, _(à la marge _Aczib ;_)… | …m_. Un autre interprète grec ancien : _Céla, Amesai, Zen, _(à la marge _Aczib ;_)… |
| 0293 | commentary[1].french_commentary | … ℣. 55. est apparemment la même que _Jeta_ du ℣. 23. _Ziph_ se trouve ici deux f… | … ℣. 55. est apparemment la même que _Jetta_ du ℣. 23. _Ziph_ se trouve ici deux f… |
| 0299 | commentary[1].french_commentary | …a dit de cette ville, Josué chapitre x. 33. | …a dit de cette ville, Josué chapitre x. ℣. 33. |
| 0303 | commentary[1].french_commentary | … de leurs terres. Galaad est déjà appelée de ce nom dans le dernier dénombrement … | … de leurs terres. Galaad est déjà appelé de ce nom dans le dernier dénombrement … |
| 0308 | commentary[2].french_commentary | …s jusque dans la Palestine de Syrie, Psalmitichus Roi d'Égypte vint au-devant d'e… | …s jusque dans la Palestine de Syrie, Psammitichus Roi d'Égypte vint au-devant d'e… |
| 0311 | verses[15].french | …ïm est trop étroite et trop petite pour nous. | …ïm est trop étroite et trop petite pour vous. |
| 0312 | footnotes[(b)].text | Nombres 1:2. | Nombres 2:21. |
| 0313 | footnotes[(b)].text | Genèse 32:24. | Genèse 36:24. |
| 0321 | footnotes[(a)].text | ויכתבוה לערים לשבעה הלקים על ספר | ויכתבוה לערים לשבעה חלקים על ספר |
| 0323 | commentary[7].latin_quote | SAMARIM. | SAMARAÏM. |
| 0326 | commentary[1].french_commentary | An. 2560. que c'est cette ville dont il est parlé … | que c'est cette ville dont il est parlé … |
| 0342 | footnotes[(e)].text | …ἦν καὶ τέμενος ; τὸ δὲ ἦν ἔξω πάτου, τριοδώντε καὶ λεωφόρων ἐκτὸς, αἰσχρῳ δαίμονι ἀφ… | …ἦν καὶ τέμενος ; τὸ δὲ ἦν ἔξω πάτου, τριόδων τε καὶ λεωφόρων ἐκτὸς, αἰσχρῳ δαίμονι ἀφ… |
| 0343 | commentary[2].french_commentary | …on en ôterait Carmel, et la vallée de Jestaël, il en restera encore vingt-six. Enfin… | …on en ôterait Carmel, et la vallée de Jephtahel, il en restera encore vingt-six. Enfin… |
| 0351 | footnotes[(d)].text | Esther 8:11. | Esther 8 ; 9. |
| 0354 | footnotes[(c)].text | 70. et Abraven. | Les Septante : καὶ διέστειλαν. |
| 0357 | commentary[2].french_commentary | …rs.^{(c)} Les chefs de la nation firent le choix de quarante-deux villes prises dan… | …rs.^{(c)} Les chefs de la nation firent choix de quarante-deux villes prises dan… |
| 0364 | commentary[7].french_commentary | …cédé aux Lévites de la famille de Gerson Voyez 1 Paralipomènes 6:74. | …cédé aux Lévites de la famille de Gerson. Voyez 1 Paralipomènes 6:74. |
| 0372 | verses[6].latin | Benedixitque eis Josue, et dimisit eis : Qui reversi sunt in tabernacula sua. | Benedixitque eis Josue, et dimisit eos : Qui reversi sunt in tabernacula sua. |
| 0384 | footnotes[(a)].text | …שארים האלה בנחלה לשבטיכם מן הירדן וכל הגים אשר הכרתי והים הגדל מבוא השמש. Il y a… | …שארים האלה בנחלה לשבטיכם מן הירדן וכל הגוים אשר הכרתי והים הגדל מבוא השמש. Il y a… |
| 0397 | verses[17].french | …e très grands prodiges devant nos yeux, et qui nous a gardés dans tout le chemin pa… | …e très grands prodiges devant nos yeux, qui nous a gardés dans tout le chemin pa… |
| 0408 | footnotes[(e)].text | Traditions hébraïques, Des lieux hébreux, Paula. | Saint Jérôme, Épitaphe de Paule. |
