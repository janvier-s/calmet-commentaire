# Numbers closing report

Files 39 to 425, plus the introduction pages (preface, two dissertations, chronological table). The Vienna copy of the
first edition was read for all of Numbers and used as a second witness.

## What changed

- **Page files:** the 165 flagged pages brought to the current schema, then Bible references, names and italics checked.
- **Introduction:** the opening of the second dissertation and several lines were missing from the transcription; restored.
- **Footnotes:** every note read against the print.
- **Text:** words, punctuation, italics and names compared with the Vienna copy. Dropped words restored, a modern
  remark that was never Calmet's removed, a doubled phrase on 333 removed, verses copied onto 269 removed,
  and a garbled quotation on 299 put right.
- **Printer's errors:** 131 listed in `data/04_nombres/errata.json`. Three corrections from the volume's own errata list
  (139, 261, 291) had been lost in the Vienna comparison and were put back.

## Agent review

All 387 pages of the commentary were read against the scans. Sonnet and Opus read 359; Codex read 28 (117, 122 to
146, 149, 150) while Claude was at its usage limit. 476 changes were agreed by both readers and 405 settled by the
judge; 45 were left open and are printed readings unless listed below. About $46 of recorded Claude cost.

## Random pages

Ten pages read before the review found slips on several, so the word, note and Latin verse checks were run again on the
whole book. Ten other pages then showed two small Latin slips, both fixed.

## Left open

See the Numbers section of `scripts/TODO.md`.

## Later rules (January 2027)

The 40 open cards are closed: 39 applied, 1 kept (Gémarre). Print slips are in `errata.json`.

- 17:8 had verse 7's Latin. Restored from the print.
- Settled items that were listed as open: 68 reads 4:7-14, 70 `in ea`, 174 Psalm 90:1, 284 "dans ce que tout le monde voit".

## Field changes by commit

## ab87f0c7b Bring the Numbers page files to the page schema

428 fields.

| page | field | before | after |
|---|---|---|---|
| 0041 | commentary[1].verse_ref | 2 | 2 |
| 0042 | commentary[1].verse_ref | 2 | 2 |
| 0042 | commentary[2].verse_ref | 3 | 3 |
| 0042 | commentary[3].verse_ref | 4 | 4 |
| 0048 | commentary[1].verse_ref | 53 | 53 |
| 0048 | commentary[2].verse_ref | 2 | 2 |
| 0049 | commentary[1].verse_ref | 2 | 2 |
| 0053 | commentary[1].verse_ref | 23 | 23 |
| 0053 | commentary[2].verse_ref | 24 | 24 |
| 0054 | commentary[1].verse_ref | 1 | 1 |
| 0054 | commentary[2].verse_ref | 4 | 4 |
| 0058 | commentary[1].verse_ref | 12 | 12 |
| 0059 | commentary[1].verse_ref | 12 | 12 |
| 0059 | commentary[2].verse_ref | 15 | 15 |
| 0060 | commentary[1].verse_ref | 15 | 15 |
| 0060 | commentary[2].verse_ref | 25 | 25 |
| 0061 | commentary[1].verse_ref | 25 | 25 |
| 0061 | commentary[2].verse_ref | 26 | 26 |
| 0061 | commentary[3].verse_ref | 26 | 26 |
| 0061 | commentary[3].chapter | 3 |  |
| 0061 | commentary[3].commentary_id | 3 |  |
| 0061 | commentary[3].french_commentary | On ne doit pas croire qu'ils fussent chargés d'y veiller, et d'y faire garde ; on voit par les versets 32 et 38 que cela regardait les Prêtres. Les Caathites portaient dans |  |
| 0061 | commentary[3].french_translation | La famille de Caath aura la charge du Sanctuaire. |  |
| 0061 | commentary[3].latin_quote | COGNATIO CAATH… HABEBUNT EXCUBIAS SANCTUARII. |  |
| 0061 | commentary[3].verse_ref | 27 |  |
| 0061 | commentary[4].chapter |  | 3 |
| 0061 | commentary[4].commentary_id |  | 4 |
| 0061 | commentary[4].french_commentary |  | On ne doit pas croire qu'ils fussent chargés d'y veiller, et d'y faire garde ; on voit par les versets 32 et 38 que cela regardait les Prêtres. Les Caathites portaient dans |
| 0061 | commentary[4].french_translation |  | La famille de Caath aura la charge du Sanctuaire. |
| 0061 | commentary[4].latin_quote |  | COGNATIO CAATH… HABEBUNT EXCUBIAS SANCTUARII. |
| 0061 | commentary[4].verse_ref |  | 27 |
| 0062 | commentary[1].verse_ref | 27 | 27 |
| 0062 | commentary[2].verse_ref | 32 | 32 |
| 0062 | commentary[3].verse_ref | 32 | 32 |
| 0063 | commentary[1].verse_ref | 34 | 34 |
| 0063 | commentary[2].verse_ref | 38 | 38 |
| 0063 | commentary[3].verse_ref | 38 | 38 |
| 0063 | commentary[4].verse_ref | 39 | 39 |
| 0064 | commentary[1].verse_ref | 39 | 39 |
| 0065 | commentary[1].verse_ref | 39 | 39 |
| 0065 | commentary[2].verse_ref | 46 | 46 |
| 0066 | commentary[1].verse_ref | 46 | 46 |
| 0066 | commentary[2].verse_ref | 3 | 3 |
| 0067 | commentary[1].verse_ref | 3 | 3 |
| 0073 | commentary[1].verse_ref | 15 | 15 |
| 0073 | commentary[2].verse_ref | 16 | 16 |
| 0073 | commentary[3].verse_ref | 16 | 16 |
| 0076 | commentary[1].verse_ref | 31 | 31 |
| 0077 | commentary[1].verse_ref | 2 | 2 |
| 0078 | commentary[1].verse_ref | 2 | 2 |
| 0079 | commentary[1].verse_ref | 6 | 6 |
| 0079 | commentary[2].verse_ref | 8 | 8 |
| 0080 | commentary[1].verse_ref | 8 | 8 |
| 0080 | commentary[2].verse_ref | 9 | 9 |
| 0082 | commentary[1].verse_ref | 14 | 14 |
| 0083 | commentary[1].verse_ref | 14 | 14 |
| 0084 | commentary[1].verse_ref | 14 | 14 |
| 0084 | commentary[2].verse_ref | 14 | 14 |
| 0084 | commentary[3].verse_ref | 15 | 15 |
| 0087 | commentary[1].verse_ref | 23 | 23 |
| 0087 | commentary[2].verse_ref | 31 | 31 |
| 0089 | commentary[1].verse_ref | 31 | 31 |
| 0089 | commentary[2].verse_ref | 31 | 31 |
| 0092 | commentary[2].verse_ref | 3 | 3 |
| 0096 | commentary[1].verse_ref | 4 | 4 |
| 0096 | commentary[2].verse_ref | 5 | 5 |
| 0096 | commentary[3].verse_ref | 6 | 6 |
| 0096 | commentary[4].verse_ref | 7 | 7 |
| 0099 | commentary[1].verse_ref | 14 | 14 |
| 0099 | commentary[2].verse_ref | 18 | 18 |
| 0100 | commentary[1].verse_ref | 18 | 18 |
| 0100 | commentary[2].verse_ref | 20 | 20 |
| 0100 | commentary[3].verse_ref | 21 | 21 |
| 0100 | commentary[4].verse_ref | 23 | 23 |
| 0102 | commentary[1].verse_ref | 1 | 1 |
| 0102 | commentary[2].verse_ref | 3 | 3 |
| 0104 | commentary[1].verse_ref | 8 | 8 |
| 0104 | commentary[2].verse_ref | 9 | 9 |
| 0104 | commentary[3].verse_ref | 10 | 10 |
| 0104 | commentary[4].verse_ref | 13 | 13 |
| 0104 | commentary[5].verse_ref | 13 | 13 |
| 0109 | commentary[1].verse_ref | 85 | 85 |
| 0110 | commentary[1].verse_ref | 86 | 86 |
| 0112 | commentary[1].verse_ref | 7 | 7 |
| 0112 | commentary[2].verse_ref | 10 | 10 |
| 0112 | commentary[3].verse_ref | 11 | 11 |
| 0113 | commentary[1].verse_ref | 11 | 11 |
| 0113 | commentary[2].verse_ref | 12 | 12 |
| 0116 | commentary[1].verse_ref | 26 | 26 |
| 0116 | commentary[2].verse_ref | 1 | 1 |
| 0116 | commentary[3].verse_ref | 2 | 2 |
| 0118 | commentary[1].verse_ref | 7 | 7 |
| 0120 | commentary[2].verse_ref | 14 | 14 |
| 0121 | commentary[1].verse_ref | 14 | 14 |
| 0121 | commentary[2].verse_ref | 15 | 15 |
| 0121 | commentary[3].verse_ref | 16 | 16 |
| 0126 | commentary[1].verse_ref | 5 | 5 |
| 0126 | commentary[2].verse_ref | 5 | 5 |
| 0126 | commentary[3].verse_ref | 6 | 6 |
| 0126 | commentary[4].verse_ref | 8 | 8 |
| 0129 | commentary[1].verse_ref | 12 | 12 |
| 0129 | commentary[2].verse_ref | 21 | 21 |
| 0131 | commentary[1].verse_ref | 30 | 30 |
| 0131 | commentary[2].verse_ref | 31 | 31 |
| 0132 | commentary[1].verse_ref | 31 | 31 |
| 0132 | commentary[2].verse_ref | 33 | 33 |
| 0135 | commentary[1].verse_ref | 3 | 3 |
| 0135 | commentary[2].verse_ref | 4 | 4 |
| 0137 | commentary[1].verse_ref | 5 | 5 |
| 0137 | commentary[2].verse_ref | 5 | 5 |
| 0140 | commentary[1].verse_ref | 8 | 8 |
| 0140 | commentary[2].verse_ref | 10 | 10 |
| 0140 | commentary[3].verse_ref | 10 | 10 |
| 0140 | commentary[4].verse_ref | 12 | 12 |
| 0142 | commentary[1].verse_ref | 16 | 16 |
| 0142 | commentary[2].verse_ref | 17 | 17 |
| 0143 | commentary[1].verse_ref | 17 | 17 |
| 0143 | commentary[2].verse_ref | 18 | 18 |
| 0143 | commentary[3].verse_ref | 20 | 20 |
| 0145 | commentary[1].verse_ref | 23 | 23 |
| 0145 | commentary[2].verse_ref | 23 | 23 |
| 0145 | commentary[3].verse_ref | 25 | 25 |
| 0146 | commentary[1].verse_ref | 25 | 25 |
| 0146 | commentary[2].verse_ref | 26 | 26 |
| 0146 | commentary[3].verse_ref | 28 | 28 |
| 0150 | commentary[1].verse_ref | 32 | 32 |
| 0150 | commentary[2].verse_ref | 32 | 32 |
| 0150 | commentary[3].verse_ref | 33 | 33 |
| 0154 | commentary[1].verse_ref | 3 | 3 |
| 0154 | commentary[2].verse_ref | 4 | 4 |
| 0154 | commentary[3].verse_ref | 6 | 6 |
| 0154 | commentary[4].verse_ref | 7 | 7 |
| 0158 | commentary[1].verse_ref | 14 | 14 |
| 0158 | commentary[2].verse_ref | 1 | 1 |
| 0159 | commentary[1].verse_ref | 1 | 1 |
| 0159 | commentary[2].verse_ref | 3 | 3 |
| 0160 | commentary[1].verse_ref | 3 | 3 |
| 0160 | commentary[2].verse_ref | 6 | 6 |
| 0160 | commentary[3].verse_ref | 8 | 8 |
| 0160 | commentary[4].verse_ref | 12 | 12 |
| 0160 | commentary[5].verse_ref | 15 | 15 |
| 0160 | commentary[6].verse_ref | 16 | 16 |
| 0160 | commentary[7].verse_ref | 17 | 17 |
| 0162 | commentary[1].verse_ref | 20 | 20 |
| 0162 | commentary[2].verse_ref | 21 | 21 |
| 0163 | commentary[1].verse_ref | 21 | 21 |
| 0163 | commentary[2].verse_ref | 22 | 22 |
| 0164 | commentary[1].verse_ref | 22 | 22 |
| 0164 | commentary[2].verse_ref | 23 | 23 |
| 0164 | commentary[3].verse_ref | 23 | 23 |
| 0164 | commentary[4].verse_ref | 24 | 24 |
| 0166 | commentary[1].verse_ref | 24 | 24 |
| 0169 | commentary[1].verse_ref | 30 | 30 |
| 0169 | commentary[2].verse_ref | 30 | 30 |
| 0169 | commentary[3].verse_ref | 33 | 33 |
| 0170 | commentary[1].verse_ref | 33 | 33 |
| 0172 | commentary[1].verse_ref | 1 | 1 |
| 0172 | commentary[2].verse_ref | 3 | 3 |
| 0178 | commentary[1].verse_ref | 22 | 22 |
| 0178 | commentary[2].verse_ref | 23 | 23 |
| 0180 | commentary[1].verse_ref | 25 | 25 |
| 0180 | commentary[2].verse_ref | 25 | 25 |
| 0180 | commentary[3].verse_ref | 33 | 33 |
| 0180 | commentary[4].verse_ref | 33 | 33 |
| 0180 | commentary[5].verse_ref | 34 | 34 |
| 0181 | commentary[1].verse_ref | 34 | 34 |
| 0181 | commentary[2].verse_ref | 37 | 37 |
| 0183 | commentary[1].verse_ref | 45 | 45 |
| 0183 | commentary[2].verse_ref | 45 | 45 |
| 0183 | commentary[3].verse_ref | 1 | 1 |
| 0183 | commentary[4].verse_ref | 2 | 2 |
| 0183 | commentary[5].verse_ref | 3 | 3 |
| 0185 | commentary[2].verse_ref | 11 | 11 |
| 0187 | commentary[1].verse_ref | 20 | 20 |
| 0187 | commentary[2].verse_ref | 21 | 21 |
| 0188 | commentary[1].verse_ref | 21 | 21 |
| 0188 | commentary[2].verse_ref | 22 | 22 |
| 0189 | commentary[1].verse_ref | 22 | 22 |
| 0190 | commentary[1].verse_ref | 22 | 22 |
| 0190 | commentary[2].verse_ref | 23 | 23 |
| 0190 | commentary[3].verse_ref | 25 | 25 |
| 0193 | commentary[1].verse_ref | 32 | 32 |
| 0193 | commentary[2].verse_ref | 38 | 38 |
| 0195 | commentary[1].verse_ref | 38 | 38 |
| 0195 | commentary[2].verse_ref | 39 | 39 |
| 0195 | commentary[3].verse_ref | 1 | 1 |
| 0197 | commentary[1].verse_ref | 2 | 2 |
| 0197 | commentary[2].verse_ref | 2 | 2 |
| 0205 | commentary[1].verse_ref | 30 | 30 |
| 0205 | commentary[2].verse_ref | 32 | 32 |
| 0205 | commentary[3].verse_ref | 35 | 35 |
| 0207 | commentary[1].verse_ref | 37 | 37 |
| 0207 | commentary[2].verse_ref | 37 | 37 |
| 0207 | commentary[3].verse_ref | 38 | 38 |
| 0208 | commentary[1].verse_ref | 38 | 38 |
| 0208 | commentary[2].verse_ref | 38 | 38 |
| 0208 | commentary[3].verse_ref | 45 | 45 |
| 0208 | commentary[4].verse_ref | 46 | 46 |
| 0212 | commentary[1].verse_ref | 8 | 8 |
| 0215 | commentary[3].chapter | 18 |  |
| 0215 | commentary[3].commentary_id | 3 |  |
| 0215 | commentary[3].french_commentary | L'Hébreu : _Et ma colère n'éclatera plus contre les Israélites_, comme elle a fait à l'occasion de l'entreprise de Coré et de ses Partisans. |  |
| 0215 | commentary[3].french_translation | De peur que ma colère n'éclate. |  |
| 0215 | commentary[3].latin_quote | NE ORIATUR INDIGNATIO. |  |
| 0215 | commentary[3].verse_ref | 5 |  |
| 0215 | commentary[4].chapter |  | 18 |
| 0215 | commentary[4].commentary_id |  | 4 |
| 0215 | commentary[4].french_commentary |  | L'Hébreu : _Et ma colère n'éclatera plus contre les Israélites_, comme elle a fait à l'occasion de l'entreprise de Coré et de ses Partisans. |
| 0215 | commentary[4].french_translation |  | De peur que ma colère n'éclate. |
| 0215 | commentary[4].latin_quote |  | NE ORIATUR INDIGNATIO. |
| 0215 | commentary[4].verse_ref |  | 5 |
| 0215 | commentary[4].chapter | 18 |  |
| 0215 | commentary[4].commentary_id | 4 |  |
| 0215 | commentary[4].french_commentary | On vous les a donné pour vous aider, comme des serviteurs qu'on destinait au service du Seigneur. Voyez ci-devant chapitre 3:9. |  |
| 0215 | commentary[4].french_translation | Un présent fait au Seigneur. |  |
| 0215 | commentary[4].latin_quote | DONUM DOMINO. |  |
| 0215 | commentary[4].verse_ref | 6 |  |
| 0215 | commentary[5].chapter |  | 18 |
| 0215 | commentary[5].commentary_id |  | 5 |
| 0215 | commentary[5].french_commentary |  | On vous les a donné pour vous aider, comme des serviteurs qu'on destinait au service du Seigneur. Voyez ci-devant chapitre 3:9. |
| 0215 | commentary[5].french_translation |  | Un présent fait au Seigneur. |
| 0215 | commentary[5].latin_quote |  | DONUM DOMINO. |
| 0215 | commentary[5].verse_ref |  | 6 |
| 0217 | commentary[1].verse_ref | 9 | 9 |
| 0217 | commentary[2].verse_ref | 11 | 11 |
| 0218 | commentary[1].verse_ref | 13 | 13 |
| 0218 | commentary[2].verse_ref | 14 | 14 |
| 0218 | commentary[3].verse_ref | 15 | 15 |
| 0220 | commentary[1].verse_ref | 18 | 18 |
| 0220 | commentary[2].verse_ref | 19 | 19 |
| 0220 | commentary[3].verse_ref | 20 | 20 |
| 0221 | commentary[1].verse_ref | 20 | 20 |
| 0222 | commentary[1].verse_ref | 20 | 20 |
| 0222 | commentary[2].verse_ref | 21 | 21 |
| 0222 | commentary[3].verse_ref | 22 | 22 |
| 0222 | commentary[4].verse_ref | 23 | 23 |
| 0228 | commentary[1].verse_ref | 3 | 3 |
| 0228 | commentary[2].verse_ref | 4 | 4 |
| 0228 | commentary[3].verse_ref | 6 | 6 |
| 0229 | commentary[1].verse_ref | 6 | 6 |
| 0229 | commentary[2].verse_ref | 10 | 10 |
| 0231 | commentary[1].verse_ref | 13 | 13 |
| 0231 | commentary[2].verse_ref | 14 | 14 |
| 0231 | commentary[3].verse_ref | 15 | 15 |
| 0232 | commentary[1].verse_ref | 15 | 15 |
| 0232 | commentary[2].verse_ref | 16 | 16 |
| 0232 | commentary[3].verse_ref | 17 | 17 |
| 0234 | commentary[1].verse_ref | 19 | 19 |
| 0234 | commentary[2].verse_ref | 21 | 21 |
| 0234 | commentary[3].verse_ref | 22 | 22 |
| 0237 | commentary[1].verse_ref | 1 | 1 |
| 0239 | commentary[1].verse_ref | 6 | 6 |
| 0239 | commentary[2].verse_ref | 8 | 8 |
| 0239 | commentary[3].verse_ref | 8 | 8 |
| 0239 | commentary[4].verse_ref | 10 | 10 |
| 0243 | commentary[1].verse_ref | 14 | 14 |
| 0243 | commentary[2].verse_ref | 16 | 16 |
| 0243 | commentary[3].verse_ref | 18 | 18 |
| 0244 | commentary[1].verse_ref | 18 | 18 |
| 0248 | commentary[1].verse_ref | 26 | 26 |
| 0249 | commentary[1].verse_ref | 26 | 26 |
| 0249 | commentary[2].verse_ref | 1 | 1 |
| 0254 | commentary[1].verse_ref | 8 | 8 |
| 0255 | commentary[1].verse_ref | 8 | 8 |
| 0255 | commentary[2].verse_ref | 8 | 8 |
| 0259 | commentary[1].verse_ref | 14 | 14 |
| 0261 | commentary[1].french_translation |  | None |
| 0261 | commentary[1].latin_quote |  | None |
| 0266 | commentary[1].verse_ref | 21 | 21 |
| 0266 | commentary[2].verse_ref | 22 | 22 |
| 0266 | commentary[3].verse_ref | 23 | 23 |
| 0266 | commentary[4].french_commentary |  | None |
| 0266 | commentary[4].verse_ref | 24 | 24 |
| 0268 | commentary[1].verse_ref | 26 | 26 |
| 0268 | commentary[2].verse_ref | 27 | 27 |
| 0268 | commentary[3].verse_ref | 28 | 28 |
| 0272 | commentary[1].verse_ref | 32 | 32 |
| 0272 | commentary[2].verse_ref | 33 | 33 |
| 0277 | commentary[1].verse_ref | 5 | 5 |
| 0278 | commentary[1].verse_ref | 5 | 5 |
| 0278 | commentary[2].verse_ref | 6 | 6 |
| 0279 | commentary[1].verse_ref | 6 | 6 |
| 0279 | commentary[2].verse_ref | 7 | 7 |
| 0281 | commentary[1].verse_ref | 18 | 18 |
| 0281 | commentary[2].verse_ref | 20 | 20 |
| 0283 | commentary[1].verse_ref | 23 | 23 |
| 0283 | commentary[2].verse_ref | 28 | 28 |
| 0284 | commentary[1].verse_ref | 28 | 28 |
| 0288 | commentary[1].verse_ref | 41 | 41 |
| 0288 | commentary[2].verse_ref | 41 | 41 |
| 0288 | commentary[3].verse_ref | 1 | 1 |
| 0296 | commentary[1].verse_ref | 21 | 21 |
| 0296 | commentary[2].verse_ref | 22 | 22 |
| 0300 | commentary[1].verse_ref | 3 | 3 |
| 0300 | commentary[2].verse_ref | 4 | 4 |
| 0307 | commentary[1].verse_ref | 17 | 17 |
| 0307 | commentary[2].verse_ref | 17 | 17 |
| 0308 | commentary[1].verse_ref | 17 | 17 |
| 0308 | commentary[2].verse_ref | 18 | 18 |
| 0308 | commentary[3].verse_ref | 19 | 19 |
| 0313 | commentary[1].verse_ref | 24 | 24 |
| 0313 | commentary[2].verse_ref | 24 | 24 |
| 0313 | commentary[3].verse_ref | 24 | 24 |
| 0321 | commentary[1].verse_ref | 13 | 13 |
| 0321 | commentary[2].verse_ref | 13 | 13 |
| 0326 | commentary[1].verse_ref | 7 | 7 |
| 0326 | commentary[2].verse_ref | 9 | 9 |
| 0326 | commentary[3].verse_ref | 11 | 11 |
| 0331 | commentary[4].french_commentary |  | None |
| 0333 | commentary[1].verse_ref | 54 | 54 |
| 0334 | commentary[1].verse_ref | 54 | 54 |
| 0336 | commentary[1].verse_ref | 62 | 62 |
| 0336 | commentary[2].verse_ref | 64 | 64 |
| 0338 | commentary[1].verse_ref | 3 | 3 |
| 0338 | commentary[2].verse_ref | 9 | 9 |
| 0344 | commentary[1].verse_ref | 2 | 2 |
| 0344 | commentary[2].verse_ref | 3 | 3 |
| 0344 | commentary[3].verse_ref | 4 | 4 |
| 0344 | commentary[4].verse_ref | 6 | 6 |
| 0345 | commentary[1].verse_ref | 7 | 7 |
| 0345 | commentary[2].verse_ref | 7 | 7 |
| 0345 | commentary[3].verse_ref | 10 | 10 |
| 0346 | commentary[1].verse_ref | 10 | 10 |
| 0346 | commentary[2].verse_ref | 11 | 11 |
| 0348 | commentary[1].verse_ref | 11 | 11 |
| 0348 | commentary[2].verse_ref | 13 | 13 |
| 0348 | commentary[3].verse_ref | 15 | 15 |
| 0353 | commentary[1].verse_ref | 12 | 12 |
| 0354 | commentary[1].verse_ref | 35 | 35 |
| 0355 | commentary[1].verse_ref | 35 | 35 |
| 0355 | commentary[2].verse_ref | 39 | 39 |
| 0356 | commentary[1].verse_ref | 3 | 3 |
| 0358 | commentary[1].verse_ref | 4 | 4 |
| 0358 | commentary[2].verse_ref | 6 | 6 |
| 0360 | commentary[2].verse_ref | 11 | 11 |
| 0360 | commentary[3].verse_ref | 14 | 14 |
| 0363 | commentary[1].verse_ref | 2 | 2 |
| 0363 | commentary[2].verse_ref | 3 | 3 |
| 0363 | commentary[3].verse_ref | 6 | 6 |
| 0364 | commentary[1].verse_ref | 6 | 6 |
| 0364 | commentary[2].verse_ref | 6 | 6 |
| 0366 | commentary[1].verse_ref | 9 | 9 |
| 0366 | commentary[2].verse_ref | 10 | 10 |
| 0367 | commentary[2].verse_ref | 13 | 13 |
| 0367 | commentary[3].verse_ref | 15 | 15 |
| 0367 | commentary[4].verse_ref | 18 | 18 |
| 0369 | commentary[1].verse_ref | 23 | 23 |
| 0369 | commentary[2].verse_ref | 27 | 27 |
| 0371 | commentary[1].verse_ref | 27 | 27 |
| 0371 | commentary[2].verse_ref | 32 | 32 |
| 0375 | commentary[1].verse_ref | 50 | 50 |
| 0375 | commentary[2].verse_ref | 51 | 51 |
| 0375 | commentary[3].verse_ref | 52 | 52 |
| 0375 | commentary[4].verse_ref | 53 | 53 |
| 0377 | commentary[1].verse_ref | 3 | 3 |
| 0377 | commentary[2].verse_ref | 3 | 3 |
| 0377 | commentary[3].verse_ref | 3 | 3 |
| 0377 | commentary[4].verse_ref | 3 | 3 |
| 0377 | commentary[5].verse_ref | 7 | 7 |
| 0380 | commentary[1].verse_ref | 16 | 16 |
| 0380 | commentary[2].verse_ref | 16 | 16 |
| 0380 | commentary[3].verse_ref | 17 | 17 |
| 0382 | commentary[1].verse_ref | 26 | 26 |
| 0382 | commentary[2].verse_ref | 30 | 30 |
| 0383 | commentary[1].verse_ref | 30 | 30 |
| 0383 | commentary[2].verse_ref | 34 | 34 |
| 0383 | commentary[3].verse_ref | 34 | 34 |
| 0383 | commentary[4].verse_ref | 35 | 35 |
| 0383 | commentary[5].verse_ref | 35 | 35 |
| 0384 | commentary[2].french_translation |  | None |
| 0384 | commentary[3].french_translation |  | None |
| 0385 | commentary[1].verse_ref | 38 | 38 |
| 0385 | commentary[2].verse_ref | 39 | 39 |
| 0385 | commentary[3].verse_ref | 40 | 40 |
| 0388 | commentary[1].verse_ref | 2 | 2 |
| 0390 | commentary[1].verse_ref | 9 | 9 |
| 0390 | commentary[2].verse_ref | 10 | 10 |
| 0390 | commentary[3].verse_ref | 12 | 12 |
| 0390 | commentary[4].verse_ref | 13 | 13 |
| 0390 | commentary[5].verse_ref | 15 | 15 |
| 0390 | commentary[6].verse_ref | 16 | 16 |
| 0391 | commentary[1].verse_ref | 17 | 17 |
| 0391 | commentary[2].verse_ref | 18 | 18 |
| 0391 | commentary[3].verse_ref | 19 | 19 |
| 0391 | commentary[4].verse_ref | 20 | 20 |
| 0396 | commentary[2].verse_ref | 37 | 37 |
| 0396 | commentary[3].verse_ref | 41 | 41 |
| 0407 | commentary[1].chapter |  | 34 |
| 0407 | commentary[1].commentary_id |  | 1 |
| 0407 | commentary[1].french_commentary |  | Cette ville ne nous est connue que par ce seul endroit de l'Écriture, et nous n'en pouvons rien dire autre chose, sinon qu'elle était à l'Orient de la Terre sainte, et au midi d'Enan. Le Targum entend par Sepham, la ville d'Apamée sur l'Oronte, dans la Syrie. |
| 0407 | commentary[1].latin_quote |  | SEPHAMA. |
| 0407 | commentary[1].verse_ref |  | 10 |
| 0407 | commentary[2].chapter | 34 |  |
| 0407 | commentary[2].commentary_id | 2 |  |
| 0407 | commentary[2].french_commentary | Cette ville ne nous est connue que par ce seul endroit de l'Écriture, et nous n'en pouvons rien dire autre chose, sinon qu'elle était à l'Orient de la Terre sainte, et au midi d'Enan. Le Targum entend par Sepham, la ville d'Apamée sur l'Oronte, dans la Syrie. |  |
| 0407 | commentary[2].latin_quote | SEPHAMA. |  |
| 0407 | commentary[2].verse_ref | 10 |  |
| 0407 | commentary[2].chapter |  | 34 |
| 0407 | commentary[2].commentary_id |  | 2 |
| 0407 | commentary[2].french_commentary |  | était dans la terre, ou dans le pays d'Emath, tirant vers le midi. Nous n'en connaissons pas la vraie situation. Saint Jérôme^{(a)} l'a prise pour Antioche. |
| 0407 | commentary[2].latin_quote |  | REBLATA |
| 0407 | commentary[2].verse_ref |  | 10 |
| 0407 | commentary[3].chapter | 34 |  |
| 0407 | commentary[3].commentary_id | 3 |  |
| 0407 | commentary[3].french_commentary | était dans la terre, ou dans le pays d'Emath, tirant vers le midi. Nous n'en connaissons pas la vraie situation. Saint Jérôme^{(a)} l'a prise pour Antioche. |  |
| 0407 | commentary[3].latin_quote | REBLATA |  |
| 0407 | commentary[3].verse_ref | 10 |  |
| 0409 | commentary[1].verse_ref | 3 | 3 |
| 0412 | commentary[1].verse_ref | 6 | 6 |
| 0413 | commentary[1].verse_ref | 6 | 6 |
| 0414 | commentary[1].verse_ref | 6 | 6 |
| 0420 | commentary[1].verse_ref | 27 | 27 |
| 0420 | commentary[2].verse_ref | 30 | 30 |
| 0420 | commentary[3].verse_ref | 32 | 32 |
| 0423 | commentary[1].chapter |  | 36 |
| 0423 | commentary[1].commentary_id |  | 1 |
| 0423 | commentary[1].french_commentary |  | L'hébreu : _Pourvu que ce soit dans la famille de la Tribu de leur père._ Les filles héritières devaient non seulement épouser des hommes de leur Tribu, mais encore de la famille de leur père, pour éviter la confusion dans les partages, autant qu'il était possible. Si elles voulaient renoncer à leur succession, il leur était permis de se marier à qui elles voulaient des autres Tribus d'Israël. Mais comme les filles ne recherchent point les hommes en mariage, il semble qu'en vertu de cette Loi, on devait obliger les parents des filles héritières à un certain degré, de les épouser, comme il était ordonné parmi les Athéniens, où les filles orphelines et héritières ne pouvaient épouser que leurs proches ; mais ceux-ci ne pouvaient se dispenser de les prendre pour femmes. ^{(a)} _Lex est ut orbæ, qui sunt genere proximi, iis nubant, et eos ducere eadem hæc Lex jubet._ |
| 0423 | commentary[1].french_translation |  | Elles se marieront à qui elles voudront, pourvu que ce soit à des hommes de leur Tribu. |
| 0423 | commentary[1].latin_quote |  | NUBANT QUIBUS VOLUNT, TANTUM UT SUÆ TRIBUS HOMINIBUS. |
| 0423 | commentary[1].verse_ref |  | 6 |
| 0423 | commentary[2].chapter | 36 |  |
| 0423 | commentary[2].commentary_id | 2 |  |
| 0423 | commentary[2].french_commentary | L'hébreu : _Pourvu que ce soit dans la famille de la Tribu de leur père._ Les filles héritières devaient non seulement épouser des hommes de leur Tribu, mais encore de la famille de leur père, pour éviter la confusion dans les partages, autant qu'il était possible. Si elles voulaient renoncer à leur succession, il leur était permis de se marier à qui elles voulaient des autres Tribus d'Israël. Mais comme les filles ne recherchent point les hommes en mariage, il semble qu'en vertu de cette Loi, on devait obliger les parents des filles héritières à un certain degré, de les épouser, comme il était ordonné parmi les Athéniens, où les filles orphelines et héritières ne pouvaient épouser que leurs proches ; mais ceux-ci ne pouvaient se dispenser de les prendre pour femmes. ^{(a)} _Lex est ut orbæ, qui sunt genere proximi, iis nubant, et eos ducere eadem hæc Lex jubet._ |  |
| 0423 | commentary[2].french_translation | Elles se marieront à qui elles voudront, pourvu que ce soit à des hommes de leur Tribu. |  |
| 0423 | commentary[2].latin_quote | NUBANT QUIBUS VOLUNT, TANTUM UT SUÆ TRIBUS HOMINIBUS. |  |
| 0423 | commentary[2].verse_ref | 6 |  |
| 0425 | commentary[1].verse_ref | 7 | 7 |
| 0425 | commentary[2].verse_ref | 11 | 11 |

## a6eccdbf6 Correct the Numbers footnotes and errata against the print

512 fields.

| page | field | before | after |
|---|---|---|---|
| 0039 | footnotes[(a)].tags[2] |  | versions |
| 0039 | footnotes[(a)].text | וַיְדַבֵּר יְהוָֹה 70 : καὶ ἐλάλησε | וידבר יהוה 70. καὶ ἐλάλησε. |
| 0040 | footnotes[(a)].text | שאו את ראש כל עדת… למשפחתם לבית אבתם 70. λάβετε ἀρχὴν. | שאו את ראש כל עדת… למשפחותם לבית אבותם 70. λάβετε ἀρχήν. |
| 0042 | footnotes[(a)].text | הפקדו אתם לצבאתם | תפקדו אתם לצבאתם |
| 0042 | footnotes[(b)].text | Σὺν τη δυνάμει αὐτῶν. | Σὺν τῇ δυνάμει αὐτῶν. |
| 0044 | footnotes[(b)].tags[1] |  | greek |
| 0044 | footnotes[(b)].tags[2] |  | versions |
| 0044 | footnotes[(b)].text | קריאי העדה. נשיאי מטות אבותם | קרואי העדה 70. ἐπίκλητοι τῆς συναγωγῆς. |
| 0047 | footnotes[(a)].text | איש על-מחנהו ואיש על דגלו לצבאתם. | איש על-מחנהו ואיש על דגלו לצבאותם. |
| 0050 | footnotes[(c)].text | Josué 3:4. Sitque inter vos et arcem spatium cubitorum duum millium. | Josué 3:4. Sitque inter vos et arcam spatium cubitorum duum millium. |
| 0052 | footnotes[(a)].text | ועל פי יהוה יחנו ועל פי יהוה יסעו את משמרת יהוה שמרו על פי יהוה ביד משה | ונסע אהל מועד מחנה הלוים בתוך המחנות כאשר יחנו כן יסעו איש על ידו לדגליהם |
| 0056 | footnotes[(a)].text | נתונים תנונים Voyez et Chapitre 8:17 et 18:6. | נתונים המה לי Voyez aussi chapitre 8:16-17 et 18:6. |
| 0056 | footnotes[(e)].text | Ὁ ἀλλότριος προσαψάμενος. | Ὁ ἁπτόμενος ἀποθανεῖται. |
| 0060 | footnotes[(a)].tags[1] | versions | latin |
| 0060 | footnotes[(a)].tags[2] | latin |  |
| 0061 | footnotes[(b)].text | סביב קלעי… אשר על המשכן ועל המזבח | קלעי… אשר על המשכן ועל המזבח סביב |
| 0061 | footnotes[(c)].text | ואת מיתריו לכל עבדתו | ואת מיתריו לכל עבדתיו |
| 0062 | footnotes[(a)].text | Principes sacerdotum. Matthieu 2:4, 16. Matthieu 26:57, 62. Principes Sacerdotum. 21. 21:15 et passim. Princeps sacerdotum Caïphe. Annas et Caïphe. Luc 3:2. | Matthieu 2:4 ; 16:21 ; 21:15 et passim. Princeps sacerdotum Caïphe. Matthieu 26:57, 62. Principes Sacerdotum Annas et Caïphe. Luc 3:2. |
| 0064 | footnotes[(a)].tags[1] | explanation |  |
| 0064 | footnotes[(a)].text | Ils veulent qu'on lise שלש au lieu de שבע. | Ils veulent qu'on lise שלש au lieu de שש. |
| 0068 | footnotes[(a)].text | עבדו | עבדה |
| 0069 | footnotes[(a)].text | פרכת המסך 70. τεμματα ευοχια- | פרכת המסך 70. καταπέτασμα τὸ συσκιάζον. |
| 0071 | footnotes[(b)].tags[1] | verse | greek |
| 0071 | footnotes[(b)].tags[2] | explanation | versions |
| 0071 | footnotes[(b)].text | במוטות. Le mot מוט signifie un bâton, un levier, un joug. Lévitique 26:13, Nombres 13:24, 1 Paralipomènes 15:15. | נתנו על המוט 70. ἐπιθεῖναι αὐτὴν ἐπὶ ἀναφορέων. |
| 0071 | footnotes[(c)].tags[2] | explanation |  |
| 0071 | footnotes[(c)].text | בד signifie une perche, un bâton qu'on por… | מוט signifie une perche, un bâton qu'on por… |
| 0074 | footnotes[(b)].text | Μὴ εἰσπορεύωνται ἰδεῖν τὰ ἅγια, ἡνίκα συνιστᾶται. | Οὐ μὴ εἰσέλθωσιν ἰδεῖν ἐξάπινα τὰ ἅγια, καὶ ἀποθανοῦνται. |
| 0075 | footnotes[(a)].text | על סובב מביב | על מזבח סביב |
| 0075 | footnotes[(c)].text | פקודתם עליהם במשמרת אל כל משאם | פקדתם עליהם במשמרת אל כל משאם |
| 0075 | footnotes[(d)].tags[2] | verse | versions |
| 0075 | footnotes[(d)].tags[3] | versions |  |
| 0075 | footnotes[(d)].tags[4] | explanation |  |
| 0075 | footnotes[(d)].text | Ἐπισκοπὴν αὐτοῖς ἐξ ὀνόματος ἐν ὀνόματι πάντων αὐτῶν. Ils ont lu משם de même que l'Hébreu au verset 32. | Ἐπισκέψῃ αὐτοὺς ἐξ ὀνομάτων καὶ πάντα τὰ ἀρτὰ ὑπ' αὐτῶν. Ils ont lu שמות de même que l'Hébreu au verset 32. |
| 0085 | footnotes[(b)].tags[1] | versions | latin |
| 0085 | footnotes[(b)].tags[2] | latin |  |
| 0085 | footnotes[(b)].text | Lévitique 5:11. Offert pro peccato suo partem Ephi decimam ; … | Lévitique 5:11. Offeret pro peccato suo partem Ephi decimam ; … |
| 0085 | footnotes[(c)].text | ופרע את ראש | פרע את ראש |
| 0085 | footnotes[(f)].tags[1] |  | versions |
| 0085 | footnotes[(f)].text | τὸ. ὕδωρ τῆ ἐλεγμοῦ τῆ ἐπικαταράσεως. τοῦτ. | 70. τὸ ὕδωρ τοῦ ἐλεγμοῦ τὸ ἐπικαταρώμενον τοῦτο. |
| 0090 | footnotes[(a)].text | Solin, chapitre 2. | Solin, chapitre 11. |
| 0090 | footnotes[(e)].text | Αὐτὸς ὃς ἂν μεγάλως εὔξηται εὐχὴν σφαγιάσαι ἁγνείαν κυρίῳ. | Ἀνὴρ ἢ γυνὴ ὃς ἂν μεγάλως εὔξηται εὐχὴν ἀφαγνίσασθαι ἁγνείαν κυρίῳ. |
| 0093 | footnotes[(c)].tags[2] | old-ref |  |
| 0093 | footnotes[(c)].text | Cantique des Cantiques 8:2. דודים | Cantique des Cantiques 8:2. עסיס |
| 0094 | footnotes[(e)].text | Athen. l. 10 c. 11 ex Polyb. Ἀναφέρονται γυναῖξι πίνειν δῖνον, τὸν δὲ καλούμενον πάσσον πινον. | Athénée, livre 10, chapitre 11, d'après Polybe. Ἀπείρηται γυναιξὶ πίνειν οἶνον, τὸν δὲ καλούμενον πάσσον πίνουσι. |
| 0094 | footnotes[(f)].text | תירוש Latinè, mustum. | תרש Latinè, mustum. |
| 0094 | footnotes[(g)].tags[2] | latin |  |
| 0094 | footnotes[(g)].text | סמאו Deliare, Græcè, σινόν τρυγίαν. | חמר Doliare, Græcè, οἶνον τρυγίαν. |
| 0094 | footnotes[(h)].text | Δίφυιον ῖνον. Voyez Athénée, livre 1, chapitre 24… | Ἄτρυγον οἶνον. Voyez Athénée, livre 1, chapitre 24… |
| 0094 | footnotes[(i)].text | Gallian. l. 7 de simplic. Medic. facult. τ' ούτωχε δὲ καλούμενον δμε ισ Ἰνδίας ε ᾠδαὶ-μνος Ἀραβίας κομίζεται. Arrian. in periplo maris rubri. μέλι τὸ καλάμινον τὸ λεγόμενον σάκχαρι. Pline. l. 13 c. 8. Saccaron et Arabia sert, sed laudatius India. | Galien, livre 7, De la faculté des médicaments simples. Τὸ σάκχαρ δὲ καλούμενον ὅπερ ἐξ Ἰνδίας τε καὶ εὐδαίμονος Ἀραβίας κομίζεται. Arrien, Périple de la mer Rouge. Μέλι τὸ καλάμινον τὸ λεγόμενον σάκχαρι. Pline, livre 13, chapitre 8. Saccaron et Arabia fert, sed laudatius India. |
| 0095 | footnotes[(a)].text | חמץ יין חמץ שכר | חמץ יין וחמץ שכר |
| 0095 | footnotes[(e)].text | Ὅσα κατασκευάζεται ἐκ σταφυλῆς. | Ὅσα κατεργάζεται ἐκ σταφυλῆς. |
| 0096 | footnotes[(a)].text | מחצנים ועד זג | מחרצנים ועד זג |
| 0096 | footnotes[(b)].text | Ἀπὸ γιγάρτων ἕως στεμφύλων. | Ἀπὸ στεμφύλων ἕως γιγάρτου. |
| 0098 | footnotes[(a)].text | Nombres 5:3 ; 19:11 ; Lévitique 15:13 ; Ézéchiel 44:26. | Nombres 5:3 ; 19:11-12 ; Lévitique 15:13 ; Ézéchiel 44:26. |
| 0098 | footnotes[(b)].text | ויבא אתו | יביא אתו |
| 0099 | footnotes[(b)].tags[1] | latin | title |
| 0099 | footnotes[(b)].text | Philon, De victimis offerentibus. | Philon, De victimas offerentibus. |
| 0099 | footnotes[(b)].titles[0].fr |  | De victimas offerentibus |
| 0099 | footnotes[(b)].titles[0].original |  | De victimis offerentibus |
| 0101 | footnotes[(b)].text | …a super servum tuum. Item Psaume 26:1, 4:7, 89:8. | …a super servum tuum. Item Psaume 26:1, 43:4, 89:8. |
| 0101 | footnotes[(c)].text | ושמו את שמי על בני ישראל | שמו את שמי על בני ישראל |
| 0103 | footnotes[(a)].text | איש על עבודתו ועל משאו. | איש כפי עבדתו |
| 0104 | footnotes[(b)].text | מנורת | קערות |
| 0104 | footnotes[(c)].text | מזרקת | מזרקות |
| 0111 | footnotes[(b)].text | …τον, ἔπειτα δ᾽ ἅλεσσι μεμιγμένον (ὡς νενομίσθαι) Θαλλῷ ἐπιῤῥαίνειν ἁγνῷ ἐξ ἀβλαβὲς ὕδωρ. | …τον, ἔπειτα δ᾽ ἅλεσσι μεμιγμένον (ὡς νενόμισται) Θαλλῷ ἐπιῤῥαίνειν ἐστεμμένον ἀβλαβὲς ὕδωρ. |
| 0113 | footnotes[(a)].text | תניף אתם תנופה לפני יהוה | הניף את הלוים תנופה |
| 0113 | footnotes[(b)].text | Ita Chald. Onkelos. ארים יתהון ארמה…קדם ייי | Ita Chald. Onkelos. וירים… ארמה קדם ייי |
| 0114 | footnotes[(a)].text | לכפר על בני־ישראל | לכפר על בני ישראל |
| 0115 | footnotes[(a)].text | העבודה ועבד עבד | העבודה ולא יעבד עוד |
| 0115 | footnotes[(b)].text | Λειτουργῆσαι μετὰ ἀδελφῶν αὐτῶν. | Λειτουργήσει μετὰ ἀδελφῶν αὐτοῦ. |
| 0116 | footnotes[(b)].text | את אחיו לשמר משמרת ועבדה לא יעבד | ושרת את אחיו לשמר משמרת ועבדה לא יעבד |
| 0117 | footnotes[(a)].text | Sepher Siphri, folio 10. Pesikta zotorta, folio 43. Hiscuni, Bechaï, etc. | Sepher Siphri, folio 10. Pesikta zoterta, folio 43. Hiscuni, Bechaï, etc. |
| 0117 | footnotes[(b)].text | בין הערבים במעד ככל חקתיו וככל משפטיו | בין הערבים במעדו ככל חקתיו וככל משפטיו |
| 0117 | footnotes[(c)].text | Πρὸς ἑσπέραν κατὰ καιρὸν αὐτῆς, καὶ κατὰ τὸν νόμον αὐτῆς, καὶ κατὰ τὴν σύγκρισιν αὐτῆς. | Πρὸς ἑσπέραν κατὰ καιρὸν αὐτοῦ, κατὰ τὸν νόμον αὐτοῦ, καὶ κατὰ σύγκρισιν αὐτοῦ. |
| 0117 | footnotes[(d)].text | Verset 14. σύγκρισιν αὐτῆς. | Verset 14. σύνταξιν αὐτοῦ. |
| 0117 | footnotes[(g)].text | ויאמרו אליו | יאמרו אליו |
| 0119 | footnotes[(a)].tags[2] | latin |  |
| 0119 | footnotes[(a)].text | Philo, loco citato. Ἐνταφιασμῷ τίνι καὶ τῷ κατ' οἰκίαν ἀέρας ἢ δυσωδίαν ἐνεργασαμένη. | Philon, au lieu cité. Ἐπιδαψιλευόμενος καὶ περὶ τῶν κατὰ ἄλλας αἰτίας οὐ δυνηθέντων ἱερουργῆσαι. |
| 0119 | footnotes[(b)].text | Ἐν ὁδῷ μακρᾷ ὑμῖν, ἢ ἐν τοῖς γένεσιν. | Ἢ ἐν ὁδῷ μακρᾷ ὑμῖν, ἢ ἐν ταῖς γενεαῖς ὑμῶν. |
| 0119 | footnotes[(d)].text | Voyez Exode 12:19. | Voyez ce qu'on a dit, Exode 12:19. |
| 0122 | footnotes[(a)].text | ויסעו ועל פי יהוה יחנו כל ימי אשר ישכן הענן מספר | ויש אשר יהיה הענן ימים מספר |
| 0122 | footnotes[(e)].tags[3] | latin |  |
| 0122 | footnotes[(e)].text | Théocrite, Idylles 16. Ἀριθμὸς ἀπὸ βαιων, seu pauci. | Théocrite, Idylles 16. Ἀριθμητοὺς ἀπὸ πολλῶν. |
| 0125 | footnotes[(e)].text | ותקעתם מזרועה | תקעתם תרועה |
| 0126 | footnotes[(a)].text | תקעתן יבבתא | תתקעון יבבתא |
| 0126 | footnotes[(b)].text | Σαλπίσετε σημασίαν. | Σαλπιεῖτε σημασίαν. |
| 0127 | footnotes[(b)].text | ביום שמחתכם | וביום שמחתכם |
| 0128 | footnotes[(b)].text | הסעו למסעיהם | ויסעו למסעיהם |
| 0129 | footnotes[(b)].text | ונסעו הקהתים נשאי המקדש עד באם | ונסעו הקהתים נשאי המקדש והקימו את המשכן עד באם |
| 0134 | footnotes[(b)].text | בקצה המחנה | תאכל בקצה המחנה |
| 0134 | footnotes[(d)].text | Κατέφαγεν μέρος τι τῆς παρεμβολῆς. | Κατέφαγε μέρος τι τῆς παρεμβολῆς. |
| 0137 | footnotes[(d)].tags[1] |  | latin |
| 0137 | footnotes[(d)].text | Juvénal, Satire 15. | Juvénal, Satire 15. Quis nescit, Volusi Bithynice, qualia demens Ægyptus portenta colat… Porrum et cepe nefas violare, aut frangere morsu. O sanctas gentes ! quibus hæc nascuntur in hortis Numina. |
| 0139 | footnotes[(b)].tags[2] | latin |  |
| 0139 | footnotes[(b)].text | Voyez Dalecampii notas sur Pline. | Voyez les notes de Dalechamps sur Pline. |
| 0139 | footnotes[(d)].text | Dans Drusius : μαστὸς ἐλαίου, μαστὸς λίπους. | Dans Drusius : μαστοῦ ἔλαιον, μαστοῦ εἰς λίπος. |
| 0139 | footnotes[(f)].text | כטעם דיו בשמשא | כטעים דיש במשחא |
| 0140 | footnotes[(d)].text | כאשר ישא האמן את היונק 70. ἄνθρωπος. | כאשר ישא האמן את היונק 70. τιθηνός. |
| 0141 | footnotes[(b)].text | כבד ממני | כי כבד ממני |
| 0141 | footnotes[(c)].text | Ὅτι βαρύ μοί ἐστι ῥῆμα τοῦτο. | Ὅτι βαρύ μοί ἐστι τὸ ῥῆμα τοῦτο. |
| 0144 | footnotes[(a)].text | … τῶν μυκτήρων ὑμῶν, καὶ ἔσται ὑμῖν εἰς χόλον. | … τῶν μυκτήρων ὑμῶν, καὶ ἔσται ὑμῖν εἰς χολέραν. |
| 0144 | footnotes[(b)].tags[1] |  | versions |
| 0144 | footnotes[(b)].text | Sym… εἰς ἀηδίαν. | Symmaque… καὶ ἔσται εἰς ἀπεψίαν. |
| 0144 | footnotes[(c)].text | ויהי לכם לסורא | והיה לכם לזרא |
| 0145 | footnotes[(a)].text | התקצר יד יהוה | היד יהוה תקצר |
| 0145 | footnotes[(c)].text | הדברי יקרך אם לא | היקרך דברי אם לא |
| 0145 | footnotes[(d)].text | Εἰ καταλήμψεταί σε ὁ λόγος μου, ἢ οὔ. | Εἰ ἐπικαταλήψεταί σε ὁ λόγος μου, ἢ οὔ. |
| 0147 | footnotes[(c)].tags[0] | explanation |  |
| 0147 | footnotes[(c)].text | Vers le 23 du second mois ; ce qui revient à peu p… | Vers le 21 du second mois ; ce qui revient à peu p… |
| 0148 | footnotes[(b)].text | ויסע קדים בשמים וינהג בעזו תימן | יסע קדים בשמים וינהג בעזו תימן |
| 0149 | footnotes[(c)].text | חמרים חמר עשרת חמרים | הממעיט אסף עשרה חמרים |
| 0153 | footnotes[(f)].tags[1] | versions | greek |
| 0153 | footnotes[(f)].tags[2] | latin | versions |
| 0153 | footnotes[(f)].tags[3] |  | latin |
| 0153 | footnotes[(f)].text | וענו מאד מכל האדם אשר על פני האדמה Le Samaritain : afflictus pauper. 70 assuis mitis. | ואיש משה ענו מאד מכל האדם Le Samaritain : עני, afflictus, pauper. 70. πραΰς, mitis. |
| 0155 | footnotes[(c)].tags[3] | explanation |  |
| 0155 | footnotes[(c)].text | 1 Rois 3:20. Idon l'Hébreu, Cognovit universus Israël… … | 1 Rois 3:20. selon l'Hébreu, Cognovit universus Israël… … |
| 0157 | footnotes[(a)].text | …י כמת אשר בצאתו מרחם אמו ויאכל חצי בשרו. manuscrit. | …י כמת אשר בצאתו מרחם אמו ויאכל חצי בשרו. |
| 0157 | footnotes[(b)].text | Μὴ γένηται ὡσεὶ ἴσον θανάτῳ ἐκπορευόμενον ἐκ μήτρας μητρὸς αὐτῆς, ἢ κατεσθίει τὸ ἥμισυ τῶν σαρκῶν αὐτοῦ. | Ὡσεὶ ἔκτρωμα ἐκπορευόμενον ἐκ μήτρας μητρὸς αὐτοῦ, καὶ κατεσθίει τὸ ἥμισυ τῶν σαρκῶν αὐτῆς. |
| 0162 | footnotes[(a)].text | אשר הוא יושב בהנה במחנים אם במבצרים | הערים אשר הוא יושב בהנה הבמחנים אם במבצרים |
| 0162 | footnotes[(b)].text | Καὶ ἡμέραι, ἡμέραι ἔαρος, προδρόμοι σταφυλῆς… | Καὶ αἱ ἡμέραι, ἡμέραι ἔαρος, προδρόμοι σταφυλῆς… |
| 0163 | footnotes[(c)].text | יוֹם בִּכּוּרֵי עֲנָבִים | ימי בכורי ענבים |
| 0164 | footnotes[(e)].tags[1] | latin | greek |
| 0164 | footnotes[(e)].text | נחל אשכול Gnæscol sive botrus Cinyprus. | נחל אשכול Ἕως φάραγγος βότρυος. |
| 0166 | footnotes[(c)].tags[2] | latin |  |
| 0166 | footnotes[(c)].text | …in, ou plutôt saint Césaire, sermon 28, sermon 44 sur le Cantique ; Rupert, sur ce passage ; Appendice, nouvelle édition ; Saint Jérôme, Lettre à Fabiola, station 15 ; Saint Prosper, De prædictionibus, partie 2, chapitre 9 ; Saint Bernard. | …in, ou plutôt saint Césaire, sermon 28, dans l'Appendice, nouvelle édition ; Saint Jérôme, Lettre à Fabiola, station 15 ; Saint Prosper, De prædictionibus, partie 2, chapitre 9 ; Saint Bernard, sermon 44 sur le Cantique ; Rupert, sur ce passage. |
| 0167 | commentary[2].french_commentary | …e désert de Zin, où était la ville de Ziuna, et les Villes de Cadés-Barné, d'Adar… | …e désert de Zin, où était la ville de Zinna, et les Villes de Cadés-Barné, d'Adar… |
| 0172 | footnotes[(a)].text | נשא כל העדה ויתנו את קולם ויבכו העם | ותשא כל העם ויתנו את קולם |
| 0172 | footnotes[(c)].text | Καὶ ἀναλαβόντες πᾶσα ἡ συναγωγὴ ἔδωκε φωνὴν. | Καὶ ἀναλαβοῦσα πᾶσα ἡ συναγωγὴ ἔδωκε φωνὴν, etc. |
| 0172 | footnotes[(d)].tags[1] | commentators |  |
| 0172 | footnotes[(d)].text | Rivet, etc. לו מתנו בארץ מצרים או במדבר הזה לו מתנו | לו מתנו בארץ מצרים או במדבר הזה לו מתנו |
| 0173 | footnotes[(d)].text | נתן ראש | נתנו ראש |
| 0174 | footnotes[(a)].text | לחמנו הם 70. κατέφανα ὑμῖν ἰσίν. | לחמנו הם 70. κατάβρωμα ὑμῖν ἐστίν. |
| 0175 | footnotes[(a)].tags[2] |  | versions |
| 0175 | footnotes[(a)].text | עד אנה ינאצני העם הזה .70.ias.i.ne megeξυτεν ad. | עד אנה ינאצני העם הזה 70. ἕως τίνος παροξύνει με. |
| 0175 | footnotes[(b)].text | ואורישנו. | אורישנו. |
| 0175 | footnotes[(c)].text | …י העלית בכחך את העם הזה מקרבו ויאמרו אל יושב הארץ הזות שמעו כי אתה יהוה בקרב העם | …י העלית בכחך את העם הזה מקרבו ויאמרו אל היושב הארץ הזות שמעו כי אתה יהוה בקרב העם |
| 0177 | footnotes[(a)].text | תקף אל תקף | נקה לא ינקה |
| 0178 | footnotes[(b)].text | Exode 17:1. | Exode 17:2. |
| 0178 | footnotes[(f)].text | Origène, Homélie 17 sur les Nombres. | Origène, Homélie 27 sur les Nombres. |
| 0179 | footnotes[(b)].text | ומלא אחרי | ימלא אחרי |
| 0180 | footnotes[(a)].text | ירעו רעים | יהיו רעים |
| 0180 | footnotes[(b)].text | תנואתי את תדעו | וידעתם את תנואתי |
| 0181 | footnotes[(a)].text | Χαθήσεσθε τὴν ὀργὴν τῆς ὀργῆς με. | Γνώσεσθε τὸν θυμὸν τῆς ὀργῆς μου. |
| 0181 | footnotes[(c)].tags[2] | latin |  |
| 0181 | footnotes[(c)].text | …tinéraire d'Israël, livre 7, chapitre 10, somno. bis. | …tinéraire d'Israël, livre 7, chapitre 10; Jansénius, sur ce passage. |
| 0182 | footnotes[(b)].text | Παρεβιάσαντο ἀναβῆναι. | Διαβιασάμενοι ἀνέβησαν. |
| 0182 | footnotes[(c)].text | Ἐβιάσαντο, etc. | Διαβιασάμενοι, etc. |
| 0184 | footnotes[(a)].text | Voyez Lévitique 4 et 5. Et verset 28 du chapitre 4. | Voyez Lévitique 4 et 5 ; et ici, verset 28. |
| 0186 | footnotes[(b)].text | …όρισμα τῷ κυρίῳ ἀπαρχὴν φυράματος ὑμῶν ἄγειν. | …όρισμα τῷ κυρίῳ ἀπαρχὴν φυράματος ὑμῶν ἄρτον. |
| 0190 | footnotes[(a)].text | אשר צוה יהוה והלאה | מן היום אשר צוה יהוה והלאה לדרתיכם |
| 0190 | footnotes[(b)].text | והקריבו את קרבנם אשה ליהוה וחטאתם לפני יהוה על… | והם הביאו את קרבנם אשה ליהוה וחטאתם לפני יהוה על… |
| 0191 | footnotes[(c)].text | Abarbanel ; Maïmonide, dans Grotius. | Abarbanel ; Maïmonide, dans Grotius et Selden. |
| 0191 | footnotes[(d)].tags[1] | commentators |  |
| 0191 | footnotes[(d)].text | Selden. את יהוה הוא מגדף. | את יהוה הוא מגדף. |
| 0192 | footnotes[(c)].text | …naturel et des gens, livre 2, chapitre 13. | …naturel et des gens, livre 2, chapitre 11. |
| 0193 | footnotes[(a)].text | יעשו להם ציצת על כנפי בגדיהם לדרתם ונתנו על ציצת הכנ… | ועשו להם ציצית על כנפי בגדיהם לדרתם ונתנו על ציצת הכנ… |
| 0193 | footnotes[(b)].text | Deutéronome 22:12. גדלים תעשה לך | Deutéronome 22:12. גדילים |
| 0196 | footnotes[(b)].text | Καὶ ἐλάλησε κτλ. | Καὶ ἐλάλησε Κορέ. |
| 0196 | footnotes[(e)].text | Deutéronome 1:8. | Deutéronome 10:8. |
| 0198 | footnotes[(a)].text | נשיאי עדה קרואי מועד אנשי שם | נשאי עדה קראי מועד אנשי שם |
| 0198 | footnotes[(b)].text | Genèse 6:4. Viri famosos. Hébreu. Viri nominis. | Genèse 6:4. Viri famosi. Hébreu. Viri nominis. |
| 0198 | footnotes[(e)].text | Αρχοντοι συναγωγῆς, σύγκλητοι βουλῆς, et ἄνδρες ὀνομαστοί. | Ἀρχηγοὶ συναγωγῆς, σύγκλητοι βουλῆς, καὶ ἄνδρες ὀνομαστοί. |
| 0198 | footnotes[(g)].text | …ipes principum, et nominatos. Hébreu. שלטים וקרואים | …ipes principum, et nominatos. Hébreu. שלישים וקרואים |
| 0200 | footnotes[(b)].tags[2] | latin |  |
| 0200 | footnotes[(b)].text | Athen. ex Hellanico, in Dipnosoph. Φιάλαι, κύαθος, ἠτ'ανίον. | Athen. ex Hellanico, in Dipnosoph. Φιάλη, κύαθος, ἠθάνιον. |
| 0201 | footnotes[(a)].tags[1] | latin | greek |
| 0201 | footnotes[(a)].tags[2] |  | versions |
| 0201 | footnotes[(a)].text | להרתי לעם. servire populo. | לשרתם 70. λατρεύειν αὐτοῖς. |
| 0202 | footnotes[(a)].tags[1] | explanation |  |
| 0202 | footnotes[(a)].text | העיני האנשים ההם תנקר Ils ont lu, חמוד chamoud, au lieu de chamor, un âne. | העיני האנשים ההם תנקר |
| 0202 | footnotes[(b)].text | …. τοὺς ὀφθαλμοὺς τῶν ἀνθρώπων ἐκείνων ἐξώρυξαν. | …. τοὺς ὀφθαλμοὺς τῶν ἀνθρώπων ἐκείνων ἐξέκοψας. |
| 0202 | footnotes[(d)].tags[0] | greek | hebrew |
| 0202 | footnotes[(d)].tags[1] | versions | greek |
| 0202 | footnotes[(d)].tags[2] |  | versions |
| 0202 | footnotes[(d)].text | 70. οὐκ ἐπιθύμημα οὐδενὸς αὐτῶν εἴληφα. | 70. οὐκ ἐπιθύμημα οὐδενὸς αὐτῶν εἴληφα. Ils ont lu, חמוד chamoud, au lieu de chamor, un âne. |
| 0204 | footnotes[(a)].text | וכל הטף | וטפם |
| 0204 | footnotes[(d)].text | …ύριος, etc. D'autres lisent : ἀλλ’ ἢ ἐν ὁράματι, etc. | …ύριος, etc. D'autres lisent : ἀλλ’ ἢ ἐν χάσματι, etc. |
| 0206 | footnotes[(a)].text | שא את המחתות מבין השרפה ואת האש זרה הלאה כ… | ירם את המחתות מבין השרפה ואת האש זרה הלאה כ… |
| 0206 | footnotes[(b)].text | Καὶ πῦρ τὸ ἀλλότριον τοῦτο διασπείρων. | Τὸ πῦρ τὸ ἀλλότριον τοῦτο σπεῖρον ἐκεῖ. |
| 0206 | footnotes[(c)].text | זרע étranger, et זרה semez. | זרה étranger, et זרע semez. |
| 0207 | footnotes[(a)].text | את מחתות החטאים האלה בנפשתם | את מחתות החטאים האלה בנפשותם |
| 0210 | footnotes[(a)].tags[0] | fathers | latin |
| 0210 | footnotes[(a)].tags[1] | rabbis |  |
| 0210 | footnotes[(a)].tags[2] | commentators |  |
| 0210 | footnotes[(a)].tags[3] | title |  |
| 0210 | footnotes[(a)].tags[4] | latin |  |
| 0210 | footnotes[(a)].titles[0].fr | Vie de Moïse |  |
| 0210 | footnotes[(a)].titles[0].original | De vita Mosis |  |
| 0210 | footnotes[(b)].tags[2] | title | commentators |
| 0210 | footnotes[(b)].tags[3] | latin | title |
| 0210 | footnotes[(c)].tags[1] | latin |  |
| 0210 | footnotes[(c)].text | מטה אחד לראש בית אבותם. | מטה אחד לראש בית אבות. |
| 0211 | footnotes[(b)].text | שנים עשר מטות ומטה אהרן בתוכם | שנים עשר מטות ומטה אהרן בתוך מטותם |
| 0211 | footnotes[(c)].tags[0] | hebrew | rabbis |
| 0211 | footnotes[(c)].tags[1] | rabbis | commentators |
| 0211 | footnotes[(c)].tags[2] | commentators |  |
| 0211 | footnotes[(c)].text | פרושם Philon ; Cajetan ; Sixte de Sienne ; Eug… | Philon ; Cajetan ; Sixte de Sienne ; Eug… |
| 0212 | footnotes[(d)].tags[2] | latin |  |
| 0212 | footnotes[(d)].text | …les sur Job, chapitre 29 ; Saint Isidore. | …les sur Job, chapitre 29 ; Saint Isidore, sur les Nombres. |
| 0212 | footnotes[(e)].text | Jérémie 1:11. שקד שוקד sur les Nombres. | Jérémie 1:11. מקל שקד |
| 0216 | footnotes[(a)].text | עבדתם עבדת מתנתי אתן את כהנתכם | עבדתם עבדת מתנה אתן את כהנתכם |
| 0216 | footnotes[(b)].text | נתתי לך את משמרת תרומתי | נתתי לך את משמרת תרומותי |
| 0217 | footnotes[(a)].text | וזה יהיה לך מקדש הקדשים מן האש | זה יהיה לך מקדש הקדשים מן האש |
| 0217 | footnotes[(b)].text | Voyez Lévitique 6:17. | Voyez ci-après le verset 9 et Lévitique 6:17. |
| 0217 | footnotes[(c)].text | Voyez Lévitique 10:14. | Voyez ci-après le verset 17 et Lévitique 10:14. |
| 0217 | footnotes[(d)].text | תרומת מתנם לכל תנופת | תרומת מתנם לכל תנופות |
| 0222 | footnotes[(b)].text | לאתא חטא למות | לשאת חטא למות |
| 0222 | footnotes[(c)].text | ישאו עונם | הם ישאו עונם |
| 0225 | footnotes[(b)].text | תמימה אשר אין בה מום | פרה אדמה תמימה אשר אין בה מום |
| 0226 | footnotes[(a)].text | Plutarque. de Iside et Osiride. τῶν βοῶν τῶν πυρ’ῥοῦν καθιέρευον, ὑπὸ ἀκριβῆ πιύμενοι τῶν ἐπισήμων, ὥστε καὶ μίαν ἔχειν τρίχα λευκὴν, ἢ μέλαιναν, δυσθύμια ἐγένετο. | Plutarque, De Iside et Osiride. Τῶν βοῶν τοὺς πυῤῥοὺς καθιερεύουσιν, οὕτως ἀκριβῆ ποιούμενοι τὴν παρατήρησιν, ὥστε κἂν μίαν ἔχῃ τρίχα, μέλαιναν ἢ λευκὴν, ἄθυτον ἡγεῖσθαι. |
| 0226 | footnotes[(c)].tags[2] | abbrev | title |
| 0226 | footnotes[(c)].text | Diodore de Sicile. l. 1. Bibliot. τῶν ἀνθρώπων τῶν ὁμοχρόων τῶν πυρ’ῥοῦν τῶν παλαιῶν. Καὶ γὰρ Φάων Σνίδᾳ. | Diodore de Sicile, Bibliothèque historique, livre 1. Τῶν ἀνθρώπων τοὺς ὁμοχρωμάτους τῷ Τυφῶνι τὸ παλαιὸν ὑπὸ βασιλέων φασὶ θύεσθαι. |
| 0226 | footnotes[(c)].titles[0].fr |  | Bibliothèque historique |
| 0226 | footnotes[(c)].titles[0].original |  | Bibliotheca historica |
| 0226 | footnotes[(d)].text | Περὶ ἀποχῆς, ὡς τῆν γεωργίαν ὑπηρετησάντων, etc. livre 4, De l'abstinence. | Δεδαμασμένα, ὡς ἤδη καθωσιωμένα τοῖς πόνοις, etc. livre 4, De l'abstinence. |
| 0226 | footnotes[(f)].text | … Macrobe, Saturnales, livre 2, chapitre 4. | … Macrobe, Saturnales, livre 2, chapitre 5. |
| 0227 | footnotes[(e)].text | Ἐξάξων…, ἐ σφάξων… ἐ καυθή- | Ἐξάξουσι…, καὶ σφάξουσι… καὶ κατακαύσουσι. |
| 0227 | footnotes[(f)].text | וּשָׁחַט אֹתָהּ לְפָנָיו | ושחט אותה לפניו |
| 0231 | footnotes[(a)].text | Lévitique 5:2, 6. Si tetigerit quidquam de immunditia… | Lévitique 5:3, 6. Si tetigerit quidquam de immunditia… |
| 0232 | footnotes[(a)].text | Homère, Odyssée, verset Αὐτὰρ ἐγὼ ἐς δῶμα, θεᾶς δ᾽ ἐπὶ δεσμὸν ἰήλω. | Homère, Odyssée, θ. Αὐτὸς νῦν ἴδε πῶμα, θοῶς δ' ἐπὶ δεσμὸν ἴηλον. |
| 0233 | footnotes[(c)].text | Théocrite. Idyl. 24. Πρώτα δ' ἀιθάςαι καθαρῷ δόμον ἀμφιπόλευε, Θεώ, ἔπειτα δ' ἄλειψον ἁλὸς μεμιγμένον ὕδωρ. | Théocrite, Idylles 24. —Καθαρῷ δὲ πυρώσατε δῶμα θεείῳ. Πρῶτον, ἔπειτα δ' ἅλεσσι μεμιγμένον, ὡς νενόμισται, Θαλλῷ περιῤῥαίνειν ἐστεμμένον ἀβλαβὲς ὕδωρ. |
| 0233 | footnotes[(c)].titles[0].fr | Idyl | Idylles |
| 0236 | footnotes[(a)].tags[0] | verse | hebrew |
| 0236 | footnotes[(a)].tags[1] |  | verse |
| 0236 | footnotes[(a)].text | Exode 16:1. ℣⁰ Nombres 20:1. ℣² | Exode 16:1. סין Nombres 20:1. צין |
| 0237 | footnotes[(c)].text | Voyez saint Ambroise, Lettre 122, nouvelle édition. | Voyez saint Ambroise, Lettre 63, nouvelle édition. |
| 0239 | footnotes[(b)].tags[0] | rabbis | commentators |
| 0239 | footnotes[(b)].tags[1] | commentators |  |
| 0239 | footnotes[(b)].text | Aben Ezra ; Ménochius ; Bonfrère ; Jansénius ; Barradius ; Cœ. | Tostat ; Ménochius ; Bonfrère ; Jansénius ; Barradius ; etc. |
| 0241 | footnotes[(c)].text | Les rabbins, dans Génébrard ; et Auteur Fasciule myrrhæ, etc. | Les rabbins, dans Génébrard ; et l'Auteur du Fasciculus myrrhæ, etc. |
| 0244 | footnotes[(d)].text | …droit de la guerre et de la paix. Voyez ejusdem Mare liberum, h. 1 chapitre 1. | …droit de la guerre et de la paix. Voyez aussi du même, Mare liberum, livre 1, chapitre 1. |
| 0246 | footnotes[(a)].text | Ἀλλὰ τὸ πρᾶγμα οὐδέν 'Οὐ. μετὰ παλινῳδίας. | Ἀλλὰ τὸ πρᾶγμα οὐδέν ἐστι. παρὰ τὸ ὄρος παρελευσόμεθα. |
| 0247 | footnotes[(b)].text | Παρεπικράνατέ με ἐπὶ τῷ ὕδατι τῆς ἀντιλογίας. | Παρωξύνατέ με ἐπὶ τοῦ ὕδατος τῆς ἀντιλογίας. |
| 0250 | footnotes[(b)].tags[1] |  | greek |
| 0250 | footnotes[(b)].text | שפגז הוי כי בא ישראל דרך האתרים iregans ithir d'hageim | כי בא ישראל דרך האתרים Ὅτι ἦλθεν Ἰσραὴλ ὁδὸν Ἀθαρείμ. |
| 0250 | footnotes[(c)].text | וישב ממנו שבי | ישב ממנו שבי |
| 0250 | footnotes[(e)].text | והחרמתי את עריהם | החרמתי את עריהם |
| 0252 | footnotes[(a)].text | נפשנו קצרה בלחם הקלוקל | נפשנו קצרה בלחם הקלקל |
| 0252 | footnotes[(b)].text | Ἐν τῷ ἄρτῳ διακένῳ τωτω. | Ἐν τῷ ἄρτῳ διακένῳ τούτῳ. |
| 0252 | footnotes[(e)].text | …neus ora Succendit, tenditque cutem, percussa figura, Míscens cuncta tumor, toto jam corpore major. Humanúmque egressa modum, super omnia membra E… | …neus ora Succendit, tenditque cutem, pereunte figurâ, Miscens cuncta tumor, toto jam corpore major, Humanumque egressa modum, super omnia membra E… |
| 0253 | footnotes[(c)].tags[2] | old-ref |  |
| 0253 | footnotes[(d)].text | Hérodote. l. 2 c. 76. τὸ δὲ δ'ὄφιος ἀ μορΦὴ, ἔιρμε τῶι ὕδρωι· πλέρα δὲ ὐ πέρατα Φέρει, ἀλλὰ τῆι τῆς νυκτερίδος πτερύγεσσι, etc. | Hérodote, livre 2, chapitre 76. Τοῦ δὲ ὄφιος ἡ μορφὴ, οἵηπερ τῶν ὕδρων ; πτίλα δὲ οὐ πτερωτὰ φορέει, ἀλλὰ τοῖσι τῆς νυκτερίδος πτεροῖσι, etc. |
| 0253 | footnotes[(e)].tags[2] |  | commentators |
| 0253 | footnotes[(e)].tags[3] |  | title |
| 0253 | footnotes[(e)].text | …omponius Mela ; Ammien Marcellin ; Solin. | …omponius Mela ; Ammien Marcellin ; Solin, etc. dans Bochart, De animalibus sacris, tome 2, livre 3, chapitre 13. |
| 0253 | footnotes[(e)].titles[0].fr |  | De animalibus sacris |
| 0253 | footnotes[(e)].titles[0].original |  | De animalibus sacris |
| 0253 | footnotes[(f)].tags[1] | commentators |  |
| 0253 | footnotes[(f)].tags[2] | title |  |
| 0253 | footnotes[(f)].text | עשה לך שרף etc. dans Bochart, De animalibus sacris, tome 2, livre 3, chapitre 13. | עשה לך שרף ושים אתו על נס |
| 0253 | footnotes[(f)].titles[0].fr | De animalibus sacris |  |
| 0253 | footnotes[(f)].titles[0].original | De animalibus sacris |  |
| 0254 | footnotes[(c)].text | … livre 2, Contre les Gentils. Adversus istos noxios, et venenatos colubrorum morsus, remedia sæpe conquiritmus, et protegimur nos laminis, Phylliis, Marsisque vendentibus, etc. | … livre 2, Contre les Gentils. Adversus ictus noxios, et venenatos colubrorum morsus, remedia sæpe conquirimus, et protegimus nos laminis, Psyllis, Marsisque vendentibus, etc. |
| 0256 | footnotes[(b)].text | Stéphane. ὀβόδα χωρίον Ναβαταίων. | Étienne de Byzance. Ὄβοδα χωρίον Ναβαταίων. |
| 0256 | footnotes[(f)].tags[1] | old-ref |  |
| 0256 | footnotes[(f)].tags[2] | bad-ref |  |
| 0256 | footnotes[(f)].text | Nombres 33:45-46 ; 21:12*. | Nombres 33:45-46 ; et ici, verset 12. |
| 0256 | footnotes[(g)].tags[2] | latin | title |
| 0256 | footnotes[(g)].text | Eusèbe. et Jéron. in locis. ἰεὶ εἰς τὴν Γαία πόλιν, τῆ Πέτρα παρακειμένη. | Eusèbe et saint Jérôme, Des lieux hébreux. Ἔστι εἰς ἔτι νῦν Γαία πόλις, τῇ Πέτρᾳ παρακειμένη. |
| 0256 | footnotes[(g)].titles[0].fr |  | Des lieux hébreux |
| 0256 | footnotes[(g)].titles[0].original |  | De locis Hebraicis |
| 0257 | footnotes[(a)].text | עיי העברים 70. γαὶ ἐν τῷ μίσαν. | עיי העברים 70. γαὶ ἐν τῷ πέραν. |
| 0258 | footnotes[(b)].text | Deutéronome 24. | Deutéronome 2:24. |
| 0258 | footnotes[(c)].tags[1] | versions | greek |
| 0258 | footnotes[(c)].tags[2] |  | versions |
| 0258 | footnotes[(c)].text | ספד 70 lisd ספד דפד. | מעבר 70. εἰς τὸ πέραν Ἀρνῶν. |
| 0258 | footnotes[(e)].tags[1] | latin |  |
| 0258 | footnotes[(e)].text | Rabbini. | Les rabbins. |
| 0258 | footnotes[(f)].tags[0] | versions | commentators |
| 0258 | footnotes[(f)].tags[1] | classical |  |
| 0258 | footnotes[(f)].tags[2] | commentators |  |
| 0258 | footnotes[(f)].text | l'Hébreu, dans Tite-Live ; Oleaster ; Vatable ; Grotius. | Les Hébreux, dans Nicolas de Lyre ; Oleaster ; Vatable ; Grotius. |
| 0261 | commentary[1].french_commentary | …duis : _Ils campèrent au torrent de Zare_, (et de là) _ils vinrent à Supha, et_ … | …duis : _Ils campèrent au torrent de Zared_, (et de là) _ils vinrent à Supha, et_ … |
| 0261 | footnotes[(a)].text | את ורד בסופה | את זרד בסופה |
| 0263 | footnotes[(a)].text | Philon, Vie de Moïse, livre 1. Iva ὡς ἐπὶ σωτηρίαις βασιλικοῖς φαίνεται τὸ ἔργον. | Philon, Vie de Moïse, livre 1. Ἵνα ἐκ τῆς πολυτελείας βασιλικὸν φαίνηται τὸ ἔργον. |
| 0264 | footnotes[(a)].text | מנחליאל במות ומבמות הגיא אשר בשדה מואב ראש הפסגה ונשקפה… | מבמות הגיא אשר בשדה מואב ראש הפסגה ונשקפה… |
| 0265 | footnotes[(b)].tags[1] | latin |  |
| 0265 | footnotes[(b)].text | Ézéchiel 25:9. Inclytas terræ, Betjesimoth. | Ézéchiel 25:9. Inclytas terra, Betjesimot. |
| 0267 | footnotes[(a)].text | Ὅτι Ιαζὴρ ὅρια υἱῶν Αμμων. Hébreu. כי עז גבול בני עמון | Ὅτι Ἰαζὴρ ὅρια υἱῶν Ἀμμάν ἐστι. Hébreu. כי עז גבול בני עמון |
| 0271 | footnotes[(a)].text | À Calgua ἀντὶ λαμπάδων ἰσχύς ἰσχύος. | Καὶ τὸ σπέρμα αὐτῶν ἀπολεῖται Ἐσεβὼν ἕως Δηβών. |
| 0271 | footnotes[(e)].text | ויבאו עד מידבא נשים | ונשים עד נפח אשר עד מידבא |
| 0271 | footnotes[(f)].text | Αἱ γυναῖκες ἀυτῶν ἐν σπηλαίοις μὴ κρυβῶσιν. | Αἱ γυναῖκες αὐτῶν ἔτι προσεξέκαυσαν πῦρ ἐπὶ Μωάβ. |
| 0271 | footnotes[(g)].tags[1] | latin | title |
| 0271 | footnotes[(g)].text | Eusèbe. in locis. | Eusèbe, Des lieux hébreux. |
| 0271 | footnotes[(g)].titles[0].fr |  | Des lieux hébreux |
| 0271 | footnotes[(g)].titles[0].original |  | De locis Hebraicis |
| 0271 | footnotes[(h)].text | וירש את האמרי אשר שם | ויירש את האמרי אשר שם |
| 0272 | footnotes[(a)].tags[2] | explanation |  |
| 0272 | footnotes[(a)].text | Ἐξέβαλεν τὸν Αμορραῖον, etc. Ils ont lu, יגרש | Ἐξέβαλον τὸν Ἀμοῤῥαῖον, etc. Ils ont lu, יגרשו |
| 0274 | footnotes[(a)].tags[1] |  | greek |
| 0274 | footnotes[(a)].text | יחנו בערבת מואב בעבר לירדן ירחו | יחנו בערבות מואב בעבר לירדן ירחו παρενέβαλον ἐπὶ δυσμῶν Μωὰβ παρὰ τὸν Ἰορδάνην κατὰ Ἰεριχώ. |
| 0275 | footnotes[(a)].text | ויגר מואב 70. φοβήθη, aversus est. | ויקץ מואב 70. προσώχθισε, aversatus est. |
| 0275 | footnotes[(b)].tags[2] | versions | commentators |
| 0275 | footnotes[(b)].tags[3] | commentators |  |
| 0275 | footnotes[(b)].tags[4] | explanation |  |
| 0275 | footnotes[(b)].text | פתורה… ושלח מלאכים אל בלעם בן בעור פתורה אשר על הנהר בני עמו וכו׳ Saint Jérôme a lu Ammon, au lieu d'Ammo… | וישלח מלאכים אל בלעם… פתורה אשר על הנהר בני עמו Saint Jérôme a lu Ammon, au lieu d'Ammo… |
| 0275 | footnotes[(c)].text | Ψαθυρὰ τῆς μεσοποταμίας πόλις. | Φαθυρὰ ὑπὲρ τὴν μεσοποταμίαν πόλις. |
| 0275 | footnotes[(d)].text | Πρὸς Βαλαὰμ υἱὸν Βεὼρ Ψαθυρὰ, ὃς | Πρὸς Βαλαὰμ υἱὸν Βεὼρ Φαθυρὰ, etc. |
| 0276 | footnotes[(a)].text | …x Bosor. Grec. ἐξακολουθήσαντες τῇ ὁδῷ τυ Βαλαάμ τυ Βοσόρ. | …x Bosor. Grec. ἐξακολουθήσαντες τῇ ὁδῷ τοῦ Βαλαὰμ τοῦ Βοσόρ. |
| 0276 | footnotes[(d)].text | …at, et livre Quòd Deus sit immutabilis. ἐναντία ή Ἰουδαίοις μανθάνεις ἑπόμενος. Voyez etiam Philon, De la migration d'Abraham. | …at, et livre Quòd Deus sit immutabilis. οἰωνοῖς καὶ ψεύδεσι μανθάνεις ἑπόμενος. Voyez aussi Philon, De la migration d'Abraham. |
| 0277 | footnotes[(d)].text | Josué 13:22. Balaam, filius Beor, ariolum, occiderunt, etc. | Josué 13:22. Balaam, filium Beor, ariolum, occiderunt, etc. |
| 0279 | footnotes[(c)].text | קסמים בידם | וקסמים בידם |
| 0281 | footnotes[(b)].tags[2] | latin | title |
| 0281 | footnotes[(b)].tags[3] | abbrev |  |
| 0281 | footnotes[(b)].text | Philo. l. 1 de vita Mos. θεοφαμίζομενος \| * Sãu, vx iq' v'iã. | Philon, Vie de Moïse, livre 1. Προφασιζόμενος τὸ θεῖον, οὐκ ἐφ' ὑγιεῖ. |
| 0281 | footnotes[(b)].titles[0].fr |  | Vie de Moïse |
| 0281 | footnotes[(b)].titles[0].original |  | De vita Mosis |
| 0282 | footnotes[(a)].text | Ἐθυμώθη θεὸς, ὅτι ἐπορεύθη αὐτὸς, καὶ ἀνέστη ὁ ἄγγελος τοῦ θεοῦ εἰς διαβολὴν αὐτῶ. | Καὶ ὠργίσθη θυμῷ ὁ θεὸς, ὅτι ἐπορεύθη αὐτὸς, καὶ ἀνέστη ὁ ἄγγελος τοῦ θεοῦ ἐπὶ τῆς ὁδοῦ ἐνδιαβάλλων αὐτόν. |
| 0282 | footnotes[(b)].text | לשטן לו | שטן לו |
| 0285 | footnotes[(c)].text | Μὴ ὑπερηφανίᾳ ὑπερηφάνησα σοι ποτε. | Μὴ ὑπεροράσει ὑπεριδοῦσα ἐποίησά σοι τοῦτο ; |
| 0285 | footnotes[(d)].tags[1] | explanation |  |
| 0285 | footnotes[(d)].text | Οὐκ ἀστεία ἡ ὁδός ου ἐναντίον μου. Je crois qu'on peut lir… | Οὐκ ἀστεία ἡ ὁδός σου ἐναντίον μου. Je crois qu'on peut lir… |
| 0287 | footnotes[(a)].tags[1] | latin | title |
| 0287 | footnotes[(a)].text | Eusèbe. in locis : voce Moab. | Eusèbe, Des lieux hébreux, au mot Moab. |
| 0287 | footnotes[(a)].titles[0].fr |  | Des lieux hébreux |
| 0287 | footnotes[(a)].titles[0].original |  | De locis Hebraicis |
| 0287 | footnotes[(b)].text | קרית חצות | יבאו קרית חצות |
| 0288 | footnotes[(b)].text | וירא טעם קצה העם | וירא משם קצה העם |
| 0289 | footnotes[(c)].text | שפי | וילך שפי |
| 0289 | footnotes[(d)].text | Ἐπορεύθη ἰθεῖαν. | Καὶ ἐπορεύθη εὐθεῖαν. |
| 0290 | footnotes[(b)].text | … oculos tuos in directum. Hébreu. על שפיים | … oculos tuos in directum. Hébreu. על שפים |
| 0290 | footnotes[(c)].tags[0] | verse | hebrew |
| 0290 | footnotes[(c)].tags[1] | versions | verse |
| 0290 | footnotes[(c)].tags[2] | latin | versions |
| 0290 | footnotes[(c)].tags[3] | ibid | latin |
| 0290 | footnotes[(c)].tags[4] |  | ibid |
| 0290 | footnotes[(c)].text | Le même, chapitre 45:6. Steterunt in rupibus. | Le même, chapitre 14:6. Steterunt in rupibus. עמדו על שפים |
| 0290 | footnotes[(d)].tags[1] | explanation |  |
| 0290 | footnotes[(d)].text | Une plaine. שפיא Aplanir. שפה | Une plaine. שפיא Aplanir. שפי |
| 0291 | commentary[2].french_commentary | …t solus._ Et Jérémie ^{(d)} décrivant un peuple qui ne craint rien, dit qu'elle est tra… | …t solus._ Et Jérémie ^{(d)} décrivant une nation qui ne craint rien, dit qu'elle est tra… |
| 0292 | footnotes[(c)].text | Τὸ γένους τ' Caïgua μν, ὡς τ' Caïgua. | Καὶ γένοιτο τὸ σπέρμα μου, ὡς τὸ σπέρμα τούτων. |
| 0292 | footnotes[(d)].text | מה ישרים תמות נפשי ותהי אחריתי כמוהו | מות ישרים ותהי אחריתי כמהו |
| 0293 | footnotes[(b)].text | לד נא אתי אל מקום אחר אשר תראנו משם וקצותו תראה וכלו לא תראה וקבהו לי משם | לך נא אתי אל מקום אחר אשר תראנו משם אפס קצהו תראה וכלו לא תראה וקבנו לי משם |
| 0294 | footnotes[(a)].text | Isaïe 21:11 ; Jérémie 6:1 ; 10:1 etc. | Isaïe 21:11 ; Jérémie 6:1 ; 50:2, etc. |
| 0294 | footnotes[(b)].tags[0] | greek | hebrew |
| 0294 | footnotes[(b)].tags[1] | explanation | greek |
| 0294 | footnotes[(b)].text | Ἰδόντες υἱέες υἱὸς Σιπφὼρ. Ils ont lu bed, au lieu de, my adai. | Ἐνώτισαι μάρτυς υἱὸς Σεπφώρ. Ils ont lu עד, bed, au lieu de, עדי, adaï. |
| 0294 | footnotes[(c)].text | Διενθῦμειται. | Διαρτηθῆναι. |
| 0294 | footnotes[(e)].text | Οὐχ ὡς δι' ἀπειλῆς ὁ θεὸς ἀπειλεῖται, οὐδ' ὡς υἱὸς ἀνθρώπου διατάσσεται. Judith 8:15. | Οὐχ ὡς ἄνθρωπος ὁ θεὸς ἀπειληθῆναι, οὐδ' ὡς υἱὸς ἀνθρώπου διαιτηθῆναι. Judith 8:15. |
| 0295 | footnotes[(a)].tags[1] | verse |  |
| 0295 | footnotes[(a)].tags[2] | explanation |  |
| 0295 | footnotes[(a)].text | הנה ברך לקחתי וברך ולא אשיבנה Le nom de Aven, signifie quelquefois des Idoles, comme dans Isaïe 66:3 et 1 Rois 15:23. | הנה ברך לקחתי וברך ולא אשיבנה |
| 0295 | footnotes[(b)].text | Εὐλογεῖν παρελήφθην; εὐλογήσω δ' καὶ οὐ μὴ ἀντιστρέψω. | Εὐλογεῖν παρείλημμαι ; εὐλογήσω καὶ οὐ μὴ ἀποστρέψω. |
| 0295 | footnotes[(c)].tags[1] |  | verse |
| 0295 | footnotes[(c)].text | לא הביט און ביעקב ולא ראה עמל בישראל | לא הביט און ביעקב ולא ראה עמל בישראל Le nom און Aven, signifie quelquefois des Idoles, comme dans Isaïe 66:3 et 1 Rois 15:23. |
| 0296 | footnotes[(b)].tags[2] |  | versions |
| 0296 | footnotes[(b)].text | רם ראם כתועפות לו. Es αὐτῷ. | כתועפות ראם לו 70. ὡς δόξα μονοκέρωτος αὐτοῦ. |
| 0296 | footnotes[(d)].tags[1] | commentators | title |
| 0296 | footnotes[(d)].tags[2] | title |  |
| 0296 | footnotes[(d)].text | Jorno, tome 2, Nouvelle collection des Pères, pa… | Tome 2, Nouvelle collection des Pères, pa… |
| 0299 | footnotes[(a)].text | Καὶ ταῦτα μαθήσονται ἰ'δόντες τ'αυχός… κ' ἐπακούσονται ὁ θεός. | Κατὰ καιρὸν ῥηθήσεται Ἰακώβ… τί ἐπιτελέσει ὁ θεός. |
| 0299 | footnotes[(d)].text | Ὡς σκύμνος ἀναστήσεται, ἢ ὡς λέων γαυριωθήσεται. | Ὡς σκύμνος ἀναστήσεται, καὶ ὡς λέων γαυριωθήσεται. |
| 0300 | footnotes[(a)].text | הגבר שחם עין | הגבר שתם עין |
| 0300 | footnotes[(b)].tags[2] | explanation |  |
| 0300 | footnotes[(b)].text | Ὁ ἀληθινῶς ὁρῶν, ou ἀληθινῶς ὁρῶν. Il semble qu'ils ont pris, שחם comme s'il faisait deux mots, שם qui, et, תם pur, qui a l'œil pur. | Ὁ ἀληθινὸς ὁρῶν, ou ἀληθινῶς ὁρῶν. Il semble qu'ils ont pris, שתם comme s'il faisait deux mots, ש qui, et, tum, תם pur, qui a l'œil pur. |
| 0301 | footnotes[(c)].tags[1] | latin |  |
| 0301 | footnotes[(c)].text | Ὡσεὶ νάπαι. Quæsi valles. | Ὡσεὶ νάπαι σκιάζουσαι. |
| 0301 | footnotes[(f)].tags[1] | old-ref |  |
| 0301 | footnotes[(f)].text | Psaumes 44:9 ; Proverbes 7:17 ; Cantique… | Voyez Psaumes 44:9 ; Proverbes 7:17 ; Cantique… |
| 0302 | footnotes[(b)].text | Ἐξελεύσεται ἀνὴρ ἐκ τοῦ σπέρματὸς αὐτοῦ, et κυριεύσει ἐθνῶν πολλῶν. | Ἐξελεύσεται ἄνθρωπος ἐκ τοῦ σπέρματος αὐτοῦ, καὶ κυριεύσει ἐθνῶν πολλῶν. |
| 0303 | footnotes[(g)].text | Ὑψώσεται ὑπὲρ Γὼγ ἡ βασιλεία αὐτοῦ, καὶ αὐξ… | Ὑψωθήσεται ὑπὲρ Γὼγ ἡ βασιλεία αὐτοῦ, καὶ αὐξ… |
| 0304 | footnotes[(b)].tags[0] | hebrew | greek |
| 0304 | footnotes[(b)].tags[1] | greek | rabbis |
| 0304 | footnotes[(b)].tags[2] | rabbis | versions |
| 0304 | footnotes[(b)].tags[3] | versions | title |
| 0304 | footnotes[(b)].tags[5] | explanation |  |
| 0304 | footnotes[(b)].tags[6] | abbrev |  |
| 0304 | footnotes[(b)].text | Lib. I. de vita Mos. ẍ, ὑπερανθήσει καὶ ὑπερκύψει, καθ'ἑκαςὴν ἡμέραν πρὸς ὕψος ἀήθεις. Il faut lire dans l'Hébreu gag, un toit, au lieu de gog, pour justifier cette traduction : _Son Royaume s'élèvera sur le toit, il s'élèvera en haut_. יאכל גוים צריו ועצמתיהם יגרם וחציו ימחץ | Philon, Vie de Moïse, livre 1. Καὶ ἐπιβαίνουσα ἡ τοῦδε βασιλεία, καθ' ἑκάστην ἡμέραν πρὸς ὕψος ἀρθήσεται. Il faut lire dans l'Hébreu gag, un toit, au lieu de gog, pour justifier cette traduction : _Son Royaume s'élèvera sur le toit, il s'élèvera en haut_. |
| 0304 | footnotes[(b)].titles[0].fr |  | Vie de Moïse |
| 0304 | footnotes[(b)].titles[0].original |  | De vita Mosis |
| 0304 | footnotes[(c)].marker |  | (c) |
| 0304 | footnotes[(c)].tags[0] |  | hebrew |
| 0304 | footnotes[(c)].text |  | יאכל גוים צריו ועצמותיהם יגרם וחציו ימחץ |
| 0305 | footnotes[(a)].tags[1] | commentators |  |
| 0305 | footnotes[(a)].text | Voir Nombres 31:16 et Apocalypse 2:14 vin. Bonfrère ; etc. | Voyez Nombres 31:16 et Apocalypse 2:14. |
| 0305 | footnotes[(b)].tags[0] | rabbis | versions |
| 0305 | footnotes[(b)].tags[1] | versions | commentators |
| 0305 | footnotes[(b)].tags[2] | commentators |  |
| 0305 | footnotes[(b)].text | … le Targum de Jérusalem ; Ménochius ; Ti- | … le Targum de Jérusalem ; Ménochius ; Tirin ; Bonfrère ; etc. |
| 0307 | footnotes[(e)].tags[2] | explanation |  |
| 0307 | footnotes[(e)].text | מן פאתי מואב כל בני שאת Peut-être qu'il faudrait lire ici, kadkad, קדקד le sommet, comme dans Jérémie 48:45 au lieu de karkar, קרקר, dont on ne trouve pas la racine. Karka… | מחץ פאתי מואב וקרקר כל בני שאת Peut-être qu'il faudrait lire ici, kadkad, קדקד le sommet, comme dans Jérémie 48:45 au lieu de karkar, dont on ne trouve pas la racine. Karka… |
| 0308 | footnotes[(b)].tags[2] | explanation |  |
| 0308 | footnotes[(b)].text | האכל פאת מואב וקרקר בני שאון Je traduis, פאת, par, élévation, en le dérivant de נשׂא, Voyez Jérémie 46:17-18. שאון élévation, hauteur, orgueil, se trouve … | ותאכל פאת מואב וקדקד בני שאון Je traduis, saon, שאון par, élévation, en le dérivant de nasa, נשא Voyez Jérémie 46:17-18. שאת élévation, hauteur, orgueil, se trouve … |
| 0309 | footnotes[(b)].text | ויריד משעיר שריד והאביד | וירד מיעקב והאביד שריד מעיר |
| 0309 | footnotes[(f)].text | Je lis ויריד משעיר שריד והאביד au lieu de ויריד משעיר | Je lis האבדי שעיר מעיר au lieu de שריד מעיר |
| 0311 | footnotes[(c)].text | Ἐὰν γένηται τῷ Βεὼρ νεοσσιὰ πανουργίας. Ἀ… | Καὶ ἐὰν γένηται τῷ Βεὼρ νεοσσιὰ πανουργίας. Ἀ… |
| 0312 | footnotes[(b)].text | אוי מי יחיה משמו אל Je dérive de שום détruire, désoler. | אוי מי יחיה משמו אל Je dérive משמו de שמם détruire, désoler. |
| 0313 | footnotes[(d)].text | 70 iξeλεύσεται ἐκ χειρὸς Κιτιαίων. Voyez Théod… | 70. ἐξελεύσεται ἐκ χειρὸς Κιτιαίων. Voyez Théod… |
| 0314 | footnotes[(b)].tags[1] | latin |  |
| 0314 | footnotes[(b)].text | Ita Gretser ; Bonfrère ; Barradas ; etc. | Ita Grotius ; Bonfrère ; Barradas ; etc. |
| 0316 | footnotes[(a)].text | את כל ראשי העם והוקע אותם ליהוה נגד השמש… | קח את כל ראשי העם והוקע אותם ליהוה נגד השמש… |
| 0316 | footnotes[(d)].tags[0] | commentators |  |
| 0316 | footnotes[(d)].text | Jansenius ici. | Jansénius, sur ce passage. |
| 0316 | footnotes[(e)].tags[3] | latin |  |
| 0317 | footnotes[(a)].tags[2] | versions |  |
| 0317 | footnotes[(a)].tags[3] | explanation |  |
| 0317 | footnotes[(a)].text | Τοῖς Φυλάς. Ils ont lu apparemment, שבטי au lieu … | Ταῖς Φυλαῖς. Ils ont lu apparemment, שבטי au lieu … |
| 0317 | footnotes[(b)].text | ויקרב אל אחיו את המדינית לעיני משה | איש מבני ישראל בא ויקרב אל אחיו את המדינית לעיני משה |
| 0317 | footnotes[(c)].text | 70. ἐλθὼν προσήγαγε τὸν ἀδελφὸν αὐτὸ πρὸς τὴν Μαδιανίτιν. | 70. ἐλθὼν προσήγαγε τὸν ἀδελφὸν αὐτοῦ πρὸς τὴν Μαδιανίτιν. |
| 0318 | footnotes[(c)].tags[1] | verse | greek |
| 0318 | footnotes[(c)].tags[2] | fathers | verse |
| 0318 | footnotes[(c)].tags[3] | versions | fathers |
| 0318 | footnotes[(c)].tags[4] | commentators | versions |
| 0318 | footnotes[(c)].tags[5] | explanation | commentators |
| 0318 | footnotes[(c)].text | …se trouve qu'ici, et au Deutéronome 18:3 et Isaïe 47:1. Saint Épiphane cité où il semble qu'il marque le ventre ou l'estomac. Saint Jérôme, dans la vie de saint Paul, assure que caba, dans la langue des Syriens, signifie une citerne ; et Grotius insinue que ce nom marque que quelquefois, d'une manière honnête, ce que la pudeur ne permet pas de nommer. Voyez Isaïe 51:1. Ajoutez Nombres 24:7, Psaume 67:27 et Proverbes 5:15-16 et Isaïe 47:1. Saint Épiphane cité dans Drusius, dit aussi que Bar-caba, signifie, le fils d'une prostituée. Aquila traduit, caba, par, miris, un cabinet, une chambre. Symmaque, melanor, un foyer, ou peut-être, mésaor, un lieu de débauche. Drusius. | …se trouve qu'ici, et au Deutéronome 18:3, où il semble qu'il marque le ventre ou l'estomac. Saint Jérôme, dans la vie de saint Paul, assure que caba, dans la langue des Syriens, signifie une citerne ; et Grotius insinue que ce nom marque quelquefois, d'une manière honnête, ce que la pudeur ne permet pas de nommer. Voyez Isaïe 51:1. Ajoutez Nombres 24:7, Psaume 67:27 et Proverbes 5:15-16 et Isaïe 48:1. Saint Épiphane cité dans Drusius, dit aussi que Bar-caba, signifie, le fils d'une prostituée. Aquila traduit, caba, par, τέγος, un cabinet, une chambre. Symmaque, πυρεῖον, un foyer, ou peut-être, πορνεῖον, un lieu de débauche. Drusius. |
| 0319 | footnotes[(a)].text | 70. εἰς τὼν κάμινον, et ἀπεκέντησεν ἀμφοτέ-ῥᾶς τόντε αἰσχρόν.. … ἐ τῶς γυναικὸς διὰ τῆς μή-τρας ἀυτῆς. | 70. εἰς τὴν κάμινον, καὶ ἀπεκέντησεν ἀμφοτέρους τόν τε ἄνθρωπον… καὶ τὴν γυναῖκα διὰ τῆς μήτρας αὐτῆς. |
| 0322 | footnotes[(g)].text | Actes 23:12. | Actes 23:13. |
| 0324 | footnotes[(a)].text | אחרי המגפה 70. μετὰ τὴν πληγήν. | ויהי אחרי המגפה 70. μετὰ τὴν πληγήν. |
| 0326 | footnotes[(b)].tags[2] |  | versions |
| 0326 | footnotes[(b)].text | קרואי העדה. Βεκλητοὶ τῆς Συναγωγῆς. | קרואי העדה 70. Ἐπίκλητοι τῆς Συναγωγῆς. |
| 0330 | footnotes[(c)].text | Genèse 46:21. | Genèse 46:20. |
| 0335 | footnotes[(a)].text | וּשֵׁם אֵשֶׁת עַמְרָם יוֹכֶבֶד בַּת לֵוִי אֲשֶׁר יָלְדָה אֹתָהּ לְלֵוִי בְּמִצְרָיִם וַתֵּלֶד לְעַמְרָם אֶת־אַהֲרֹן וְאֶת־מֹשֶׁה וְאֵת מִרְיָם אֲחֹתָם. | ושם אשת עמרם יוכבד בת לוי אשר ילדה אתה ללוי במצרים ותלד לעמרם את אהרון ואת משה |
| 0335 | footnotes[(b)].text | Καὶ τὸ ὄνομα τῆς γυναικὸς αὐτοῦ Ἰωχαβὲδ θυγάτη… | Τὸ δὲ ὄνομα τῆς γυναικὸς αὐτοῦ Ἰωχαβὲδ θυγάτη… |
| 0340 | footnotes[(c)].tags[0] |  | verse |
| 0340 | footnotes[(c)].text | Jean. | Jean 10:1, 2, etc. |
| 0341 | footnotes[(d)].tags[0] | latin |  |
| 0341 | footnotes[(d)].text | Deutéronome loco citato. | Deutéronome, au lieu cité. |
| 0343 | footnotes[(a)].text | Josèphe, Contre Apion, livre 3. | Josèphe, Contre Apion, livre 2. |
| 0343 | footnotes[(e)].tags[1] |  | versions |
| 0343 | footnotes[(e)].text | Voyez Lévitique 3:11 ; Nombres 28:24. | Voyez l'Hébreu, Lévitique 3:11 ; Nombres 28:24. |
| 0344 | footnotes[(c)].text | …ez ce qu'on a dit sur l'Exode Chapitre 22:19. | …ez ce qu'on a dit sur l'Exode Chapitre 23:19. |
| 0345 | footnotes[(b)].text | על עלת תמיד | על עלות התמיד |
| 0346 | footnotes[(b)].text | Tostat ; Sanx. ; Tirin. | Tostat ; Sanctius ; Tirin. |
| 0347 | footnotes[(a)].tags[1] | classical |  |
| 0347 | footnotes[(a)].tags[2] | latin |  |
| 0347 | footnotes[(a)].text | Marin. in vita Procli. Σπαλυσάμενος αὐτὸς, κ τ. ἀυτῶ ἐπιβήσασα, τλῶ θεῶ ἐπεύχετο. | Marinus, Vie de Proclus. Ὑπολυσάμενος αὐτόθι ἃ ἦν αὐτῷ ὑποδήματα τὴν θεὸν ἠσπάζετο. |
| 0347 | footnotes[(b)].tags[0] | classical |  |
| 0347 | footnotes[(b)].text | Liban. Declamar. 8. | Libanius, Déclamations 8. |
| 0347 | footnotes[(e)].text | …m. Le même, livre 3, ode 23. Cœlo supina si tuleris manus, Nascente Luna. | …m. Le même, livre 3, ode 23. Cœlo supinas si tuleris manus, Nascente Lunâ. |
| 0347 | footnotes[(f)].tags[2] | latin |  |
| 0348 | footnotes[(b)].text | על עלת התמיד | על עלות התמיד |
| 0349 | footnotes[(b)].text | לחם אשה ריח ניחח ליהוה על עלת התמיד יעשה ואת נסכה | לחם אשה ריח ניחח ליהוה על עלות התמיד יעשה ונסכו |
| 0350 | footnotes[(c)].text | Voyez Lévitique 23:17. | Voyez ce qu'on a dit sur le Lévitique 23:17. |
| 0361 | footnotes[(c)].text | כל נדר וכל שבעת אסר לענת נפש אישה יקימנו ואישה יפרנו | כל נדר וכל שבעת אסר לענות נפש אישה יקימנו ואישה יפרנו |
| 0366 | footnotes[(a)].text | כל הלוים ביוני 70. τὴν δυνάμις αὐτῶν. | כל חילם בזזו 70. τὴν δύναμιν αὐτῶν ἐπρονόμευσαν. |
| 0367 | footnotes[(a)].text | וכל הטף בנשים אשר לא ידעו משכב זכר וגו | וכל הטף בנשים אשר לא ידעו משכב זכר |
| 0368 | footnotes[(a)].tags[1] | latin |  |
| 0368 | footnotes[(a)].text | ואתם ושביכם וגו' וכל כלי עור וכל מעשה עזים וכל כלי עץ תתחטאו | אתם ושביכם וכל בגד וכל כלי עור |
| 0370 | footnotes[(b)].tags[0] | classical | greek |
| 0370 | footnotes[(b)].tags[1] |  | classical |
| 0370 | footnotes[(b)].text | Homère. Iliade. A. | Homère, Iliade, Λ. |
| 0371 | footnotes[(f)].text | והיה המלקוח יתר מן הבז אשר בזזו | ויהי המלקוח יתר הבז אשר בזזו עם הצבא וגו׳ |
| 0371 | footnotes[(g)].text | Καὶ ἐγένετο τὰ σκῦλα τὰ πλεόνασμα τῆς προνομῆς… ἀπὸ τῶν ἀνδρῶν ἑξακόσια, etc. | Καὶ ἐγενήθη τὰ σκῦλα τὸ πλεόνασμα τῆς προνομῆς… ἀπὸ τῶν προβάτων ἑξακόσια, etc. |
| 0373 | footnotes[(a)].text | …ת יהוה לאלעזר 70. ἔδωκε τὸ τέλος κυρίῳ τ᾽ ἀφαίρεμα τῷ θεῷ. | …ת יהוה לאלעזר 70. ἔδωκε τὸ τέλος κυρίῳ τὸ ἀφαίρεμα τοῦ θεοῦ. |
| 0373 | footnotes[(c)].text | ἢ οὐ διεφώνησεν ἀπ᾽ αὐτῶν οὐδείς. | Καὶ οὐ διαπεφώνηκε ἀπ᾽ αὐτῶν οὐδείς. |
| 0374 | footnotes[(b)].tags[2] | explanation |  |
| 0374 | footnotes[(b)].text | …et circuli et brachiales rotundæ. Viriliæ est dérivé de vir, et armilla d'armus l… | …et circuli et brachiales rotundæ. Virilia est dérivé de vir, et armilla d'armus l… |
| 0374 | footnotes[(g)].text | Ézéchiel 16:12. ונתתי עגיל על אפך | Ézéchiel 16:12. עגילים על אזניך |
| 0374 | footnotes[(h)].text | … quod scilicet metallo in virgulas lentefcente quadam ordinis flexuosi catena con… | … quod scilicet metallo in virgulas lentescente quadam ordinis flexuosi catena con… |
| 0374 | footnotes[(i)].text | Ἐμπλόκια. | Ἐμπλόκιον. |
| 0375 | footnotes[(c)].text | הזהב… כל כלי מעשה 70. καὶ πᾶν σκεῦος ἐργασίας. | הזהב… כל כלי מעשה 70. πᾶν σκεῦος εἰργασμένον. |
| 0385 | footnotes[(c)].text | …s ejus Sares, et filii ejus Ulam et Recem. (17.) Filius autem Ulam, Badan. | …s ejus Sares, et filii ejus Ulam et Recen. (17.) Filius autem Ulam, Badan. |
| 0387 | footnotes[(a)].text | …Selden, De successione in bona, chapitres 18. | …Selden, De successione in bona, chapitre 18. |
| 0391 | footnotes[(e)].text | Deutéronome 25. | Josué 15:25. |
| 0392 | footnotes[(d)].text | Guerre des Juifs, livre 1, chapitre 9. | Guerre des Juifs, livre 1, chapitre 12. |
| 0393 | footnotes[(c)].tags[2] |  | latin |
| 0393 | footnotes[(e)].tags[0] | versions | commentators |
| 0393 | footnotes[(e)].tags[1] | commentators |  |
| 0393 | footnotes[(e)].text | Dans Cellarius, livre 3, chapitre 14 ; l'Arabe. | Dans Cellarius, livre 3, chapitre 14, Arabie. |
| 0394 | footnotes[(c)].text | גדגד הר Les Septante et la Vulgate, Har-Gadgad,… | חר גדגד Les Septante et la Vulgate, Har-Gadgad,… |
| 0396 | footnotes[(b)].text | Nombres 14. | Nombres 20:14. |
| 0399 | footnotes[(e)].tags[1] |  | greek |
| 0399 | footnotes[(e)].tags[2] |  | versions |
| 0399 | footnotes[(e)].text | את כל צלמי מסכתם תאבדו | את כל צלמי מסכותם תאבדו 70. πάντα τὰ εἴδωλα, τὰ χωνευτά. |
| 0399 | footnotes[(f)].text | Αὐτῶν τὰς στήλας ἐξαρεῖτε. | Πάσας τὰς στήλας ἐξαρεῖτε. |
| 0399 | footnotes[(h)].text | והורשתם את הארץ וישבתם בה | הורשתם את הארץ וישבתם בה |
| 0400 | footnotes[(a)].text | Σπολᾶιτε τὰς κατοικοῦντας τὴυ γῆυ, etc. | Ἀπολεῖτε τοὺς κατοικοῦντας τὴν γῆν, etc. |
| 0400 | footnotes[(d)].text | Σκόλοπες ἐν τοῖς ὀφθαλμοῖς, et βολίδες ἐν τοῖς πλευροῖς ὑμῶν. | Σκόλοπες ἐν τοῖς ὀφθαλμοῖς, καὶ βολίδες ἐν ταῖς πλευραῖς ὑμῶν. |
| 0402 | footnotes[(e)].text | …he, Guerre des Juifs, livre 2, chapitre 2. | …he, Guerre des Juifs, livre 2, chapitre 11. |
| 0402 | footnotes[(f)].text | .Eusèbe, Onomasticon | Eusèbe, Des lieux hébreux. |
| 0402 | footnotes[(f)].titles[0].fr | Onomasticon | Des lieux hébreux |
| 0402 | footnotes[(f)].titles[0].original | Onomasticon | De locis Hebraicis |
| 0402 | footnotes[(i)].text | Amos 6:14. | Amos 6:15. |
| 0402 | footnotes[(l)].tags[1] | rabbis | versions |
| 0402 | footnotes[(l)].tags[2] | versions |  |
| 0404 | footnotes[(f)].text | …re 2, article 3, et chapitre 3, article 8. | …re 2, article 3, et chapitre 3, article 9. |
| 0406 | footnotes[(e)].text | Ézéchiel 47:17 ; 47:17. | Ézéchiel 47:17 ; 48:1. |
| 0417 | footnotes[(a)].tags[2] | commentators | versions |
| 0417 | footnotes[(a)].tags[3] | old-ref | commentators |
| 0417 | footnotes[(a)].tags[4] | bad-ref |  |
| 0417 | footnotes[(a)].text | Deutéronome 19:12-13 et ici, verset 21 et 31. \| Voir saint Augustin, question 65 sur les Nombres, Bonfrerius, Estius, Hostellius, etc. | Deutéronome 19:12-13 ; et ici, versets 21 et 31. Voyez saint Augustin, Question 65 sur les Nombres ; Bonfrère ; Estius ; Onkelos ; etc. |
| 0418 | footnotes[(a)].tags[0] | commentators | greek |
| 0418 | footnotes[(a)].tags[1] |  | classical |
| 0418 | footnotes[(a)].text | Grotius, d'après les Hébreux. | Démosthène, Discours contre Macartatos. Κελεύει ὁ νόμος τοὺς προσήκοντας ἐπεξιέναι μέχρις ἀνεψιαδῶν, καὶ ἐν τῷ ὅρκῳ διορίζεται, ὅτι προσήκων ἐστὶ, κἂν οἰκέτης ᾖ. |
| 0418 | footnotes[(b)].tags[0] | rabbis | commentators |
| 0418 | footnotes[(b)].tags[1] | title |  |
| 0418 | footnotes[(b)].text | Maïmonide, Moreh Nebukim, livre 3, chapitre 40. | Grotius, d'après les Hébreux. |
| 0418 | footnotes[(b)].titles[0].fr | Moreh Nebukim |  |
| 0418 | footnotes[(b)].titles[0].original | Dux perplexorum |  |
| 0418 | footnotes[(c)].tags[0] | fathers | rabbis |
| 0418 | footnotes[(c)].tags[1] |  | title |
| 0418 | footnotes[(c)].text | Voir Théodoret, questions 50 et 51 sur les Nombres. | Maïmonide, Moreh Nebukim, livre 3, chapitre 40. |
| 0418 | footnotes[(c)].titles[0].fr |  | Moreh Nebukim |
| 0418 | footnotes[(c)].titles[0].original |  | Dux perplexorum |
| 0419 | footnotes[(a)].text | Voyez Théodoret de Cyr, Questions sur les Nombres, questions 50 et 51. | Voyez Théodoret, Questions 50 et 51 sur les Nombres. |
| 0420 | footnotes[(b)].text | תקחו כפר לנוס אל עיר מקלטו לשוב לשבת באר… | ולא תקחו כפר לנוס אל עיר מקלטו לשוב לשבת באר… |
| 0420 | footnotes[(c)].text | Οὐ λήψεσθε λύτρα τῷ φυγεῖν ἐκ πόλιν τῶν φυγαδευτηρίων τῷ πάλιν κατοικεῖν ἐπὶ τῆς γῆς, ἕως ἀποθάνῃ ὁ ἱερεὺς, etc. | Οὐ λήψεσθε λύτρα τοῦ φυγεῖν εἰς πόλιν τῶν φυγαδευτηρίων τοῦ πάλιν κατοικεῖν ἐπὶ γῆς, ἕως ἂν ἀποθάνῃ ὁ ἱερεὺς, etc. |
| 0424 | footnotes[(a)].tags[1] | fathers |  |
| 0424 | footnotes[(a)].tags[2] | commentators |  |
| 0424 | footnotes[(a)].tags[3] | title |  |
| 0424 | footnotes[(a)].text | כי איש בנחלת מטה־אבותיו ידבקו בני ישראל. Maluenda, etc. Voir aussi Eusèbe, Histoire ecclésiastique, livre 1, chapitre 4, et Jérôme sur Jérémie, livre 4, chapitre 32. | כי איש בנחלת מטה אבותיו ידבקו בני ישראל |
| 0424 | footnotes[(a)].titles[0].fr | Histoire ecclésiastique |  |
| 0424 | footnotes[(a)].titles[0].original | Historia ecclesiastica |  |
| 0424 | footnotes[(b)].tags[0] | commentators | fathers |
| 0424 | footnotes[(b)].tags[1] |  | commentators |
| 0424 | footnotes[(b)].tags[2] |  | title |
| 0424 | footnotes[(b)].text | Oleastrus, Tirinus, Bonfrerius, Estius, Menochius. | Oleaster ; Tirin ; Bonfrère ; Estius ; Ménochius ; Malvenda ; etc. Voyez aussi Eusèbe, Histoire ecclésiastique, livre 1, chapitre 4 ; et saint Jérôme, sur Jérémie, livre 4, chapitre 32. |
| 0424 | footnotes[(b)].titles[0].fr |  | Histoire ecclésiastique |
| 0424 | footnotes[(b)].titles[0].original |  | Historia ecclesiastica |
| 0425 | footnotes[(a)].text | דוד 70. ἀδελφός. | דוד 70. ἀνεψιός. |

## 73ea06d2d Unify the French name spellings in Numbers and check its references

144 fields.

| page | field | before | after |
|---|---|---|---|
| 0043 | commentary[1].french_commentary | …Moïse choisit ^{(a)} par le conseil de Jethro, des hommes de mérite, pour les éta… | …Moïse choisit ^{(a)} par le conseil de Jéthro, des hommes de mérite, pour les éta… |
| 0043 | verses[11].french | …ince_ de Benjamin était Abidan fils de Gedeon. | …ince_ de Benjamin était Abidan fils de Gédéon. |
| 0043 | verses[6].french | De la Tribu de Simeon, Salamiel fils de Suriaddaï. | De la Tribu de Siméon, Salamiel fils de Suriaddai. |
| 0044 | verses[22].french | De tous les mâles des Enfants de Simeon, depuis vingt ans, et au-dessus, qui … | De tous les mâles des Enfants de Siméon, depuis vingt ans, et au-dessus, qui … |
| 0049 | commentary[1].french_commentary | …n. La Tribu de Ruben avait celles de Simeon et de Gad ; la Tribu d'Éphraïm commandait à Manassé et à Benjamin ; enfin la Tribu de Dan renfermait sous ses étendards les Tribus d'Aser et de Nephtali. Le Paraphraste Jonathan dépeint ces drapeaux d'une manière à peu près semblable. Il veut que chaque Bataillon, composé de trois Tribus, ait eu un étendard commun, fait d'une étoffe de soie de trois couleurs, semblables à la couleur des trois pierres sur lesquelles leurs noms étaient gravés dans le Rational. Et sur le drapeau était dépeinte quelque figure qui était comme l'emblème de la Tribu principale, et outre cela quelques caractères, ou quelques Sentences tirées de l'Écriture. Ainsi la Tribu de Juda avec celles d'Issachar et de Zabulon, qui occupaient un terrain de quatre mille pas, portaient sur leur drapeau, un Lionceau, avec ces mots : _Que le Seigneur se lève, et que vos ennemis s'enfuient devant vous_. On y lisait de plus, les noms des trois Tribus, Judas, Issachar, Zabulon. Les Tribus de Ruben, de Simeon et de Gad, portaient dans leur étenda… | …n. La Tribu de Ruben avait celles de Siméon et de Gad ; la Tribu d'Éphraïm commandait à Manassé et à Benjamin ; enfin la Tribu de Dan renfermait sous ses étendards les Tribus d'Aser et de Nephtali. Le Paraphraste Jonathan dépeint ces drapeaux d'une manière à peu près semblable. Il veut que chaque Bataillon, composé de trois Tribus, ait eu un étendard commun, fait d'une étoffe de soie de trois couleurs, semblables à la couleur des trois pierres sur lesquelles leurs noms étaient gravés dans le Rational. Et sur le drapeau était dépeinte quelque figure qui était comme l'emblème de la Tribu principale, et outre cela quelques caractères, ou quelques Sentences tirées de l'Écriture. Ainsi la Tribu de Juda avec celles d'Issachar et de Zabulon, qui occupaient un terrain de quatre mille pas, portaient sur leur drapeau, un Lionceau, avec ces mots : _Que le Seigneur se lève, et que vos ennemis s'enfuient devant vous_. On y lisait de plus, les noms des trois Tribus, Judas, Issachar, Zabulon. Les Tribus de Ruben, de Siméon et de Gad, portaient dans leur étenda… |
| 0051 | verses[12].french | Ceux de la Tribu de Simeon camperont auprès de Ruben ; leur Prin… | Ceux de la Tribu de Siméon camperont auprès de Ruben ; leur Prin… |
| 0052 | commentary[1].french_commentary | …ient à la tête ; celles de Ruben, de Simeon et de Gad, étaient au second rang. Le… | …ient à la tête ; celles de Ruben, de Siméon et de Gad, étaient au second rang. Le… |
| 0052 | verses[22].french | Abidan fils de Gedeon, sera le Prince de la Tribu des enfan… | Abidan fils de Gédéon, sera le Prince de la Tribu des enfan… |
| 0053 | commentary[2].french_commentary | Onkélos : Cent quatre-vingt mille. | Onkelos : Cent quatre-vingt mille. |
| 0054 | verses[2].french | …on. Son aîné était Nadab, ensuite Abiu, Eleazar, et Ithamar. | …on. Son aîné était Nadab, ensuite Abiu, Éléazar, et Ithamar. |
| 0059 | verses[19].french | Les fils de Caath sont, Amram, Jefaar, Hebron, et Oziel. | Les fils de Caath sont, Amram, Jefaar, Hébron, et Oziel. |
| 0068 | commentary[2].french_commentary | …qui eût droit d'y demeurer assis, dit Maimonides. L'Hébreu : ^{(c)} _Tous ceux qui vienn… | …qui eût droit d'y demeurer assis, dit Maïmonide. L'Hébreu : ^{(c)} _Tous ceux qui vienn… |
| 0076 | verses[33].french | Voilà l'office des Mérarites, et le service qu'ils rendront a… | Voilà l'office des Merarites, et le service qu'ils rendront a… |
| 0077 | verses[45].french | C'est-là le nombre des enfants de Mérari, qui furent comptés par Moïse et Aa… | C'est-là le nombre des enfants de Merari, qui furent comptés par Moïse et Aa… |
| 0083 | commentary[1].french_commentary | …gnent touchant les eaux de jalousie. Joseph^{(b)} et Philon^{(c)} parlent de cette … | …gnent touchant les eaux de jalousie. Josèphe^{(b)} et Philon^{(c)} parlent de cette … |
| 0084 | commentary[1].french_commentary | … manière qui est marquée dans Moïse. Joseph raconte la chose à peu près de même : L… | … manière qui est marquée dans Moïse. Josèphe raconte la chose à peu près de même : L… |
| 0092 | commentary[1].french_commentary | … les Grecs appelaient, Sizoé. Enfin, Joseph ^{(c)} nous apprend, que c'était la cou… | … les Grecs appelaient, Sizoé. Enfin, Josèphe ^{(c)} nous apprend, que c'était la cou… |
| 0096 | commentary[3].french_commentary | …es mêmes Lois qu'au Grand-Prêtre, dit Maimonides ; ^{(d)} il ne lui est permis d'assiste… | …es mêmes Lois qu'au Grand-Prêtre, dit Maïmonide ; ^{(d)} il ne lui est permis d'assiste… |
| 0099 | commentary[2].french_commentary | …e pour le Nazaréen. Les Paraphrastes Onkélos et Jonathan, les Rabbins, et quelque… | …e pour le Nazaréen. Les Paraphrastes Onkelos et Jonathan, les Rabbins, et quelque… |
| 0100 | commentary[2].french_commentary | …urnissait le sacrifice. C'est ce que Joseph ^{(a)} a voulu marquer, lorsqu'il a dit… | …urnissait le sacrifice. C'est ce que Josèphe ^{(a)} a voulu marquer, lorsqu'il a dit… |
| 0106 | verses[36].french | … de Suriaddai, Prince des enfants de Simeon, | … de Suriaddai, Prince des enfants de Siméon, |
| 0108 | verses[60].french | Le neuvième jour, Abidan fils de Gedeon, Prince des enfants de Benjamin, | Le neuvième jour, Abidan fils de Gédéon, Prince des enfants de Benjamin, |
| 0108 | verses[65].french | … Ce fut là l'offrande d'Abidan fils de Gedeon. | … Ce fut là l'offrande d'Abidan fils de Gédéon. |
| 0124 | commentary[2].french_commentary | Ces trompettes, de la manière dont Joseph ^{(b)} les décrit, étaient assez sembla… | Ces trompettes, de la manière dont Josèphe ^{(b)} les décrit, étaient assez sembla… |
| 0125 | commentary[1].french_commentary | …s la suite, que ce que vient de dire Joseph, n'est pas tout à fait conforme au Text… | …s la suite, que ce que vient de dire Josèphe, n'est pas tout à fait conforme au Text… |
| 0128 | commentary[3].french_commentary | …cence, ^{(c)} d'où ils vinrent à Hazeroth, et enfin ils arrivèrent à Pharan. La n… | …cence, ^{(c)} d'où ils vinrent à Hazerot, et enfin ils arrivèrent à Pharan. La n… |
| 0129 | verses[19].french | …le Prince de la Tribu des enfants de Simeon. | …le Prince de la Tribu des enfants de Siméon. |
| 0130 | commentary[2].french_commentary | …tait beau-frère de Moïse, et frère de Séfora. Les Septante l'appellent gendre, ou… | …tait beau-frère de Moïse, et frère de Séphora. Les Septante l'appellent gendre, ou… |
| 0139 | commentary[2].french_commentary | …me. ^{(d)} Mais les Septante, ^{(e)} Onkélos, ^{(f)} et l'Auteur de la Vulgate, o… | …me. ^{(d)} Mais les Septante, ^{(e)} Onkelos, ^{(f)} et l'Auteur de la Vulgate, o… |
| 0141 | commentary[2].french_commentary | …es Officiers établis par le conseil de Jetro ? Mais toutes les affaires difficiles… | …es Officiers établis par le conseil de Jéthro ? Mais toutes les affaires difficiles… |
| 0145 | commentary[3].french_commentary | …par les Paraphrastes Chaldéens, par la Gemarre de Babylone, ^{(f)} et par plusieu… | …par les Paraphrastes Chaldéens, par la Gémarre de Babylone, ^{(f)} et par plusieu… |
| 0151 | verses[34].french | … de concupiscence, ils vinrent à Hazeroth, où ils demeurèrent. | … de concupiscence, ils vinrent à Hazerot, où ils demeurèrent. |
| 0152 | commentary[1].french_commentary | … de Moïse, était Madianite, fille de Jétro Prêtre de Madian. Le pays de Madian était compris dans ce que l'Écriture appelle le pays de _Cusch_, et que la Vulgate traduit ordinairement, après les Septante, par, l'Éthiopie. Mais quelle pouvait être la cause de ce murmure d'Aaron, et de Marie contre leur frère, à l'occasion de cette Madianite ? Le Texte Hébreu ^{(a)} nous insinue, que leur plainte venait de ce qu'il avait pris cette étrangère ; ou plutôt, de ce qu'il l'avait reprise, après que Jétro la lui avait ramenée. Ils jugeaient apparemment, qu'il aurait dû ne pas épouser une femme étrangère, ou du moins ne la plus recevoir, après l'avoir renvoyée, et après être revenu avec son peuple ; que son exemple pouvait avoir de fâcheuses suites ; que les autres Israélites le croiraient permis, ce qu'ils voyaient pratiquer par le Législateur lui-même, quoi qu'il eût défendu ces sortes de mariages. On peut se souvenir ici de ce qu'on a dit ailleurs, qu'il fallait placer l'arrivée de Jétro, au camp de Sinaï, peu avant le dépar… | … de Moïse, était Madianite, fille de Jéthro Prêtre de Madian. Le pays de Madian était compris dans ce que l'Écriture appelle le pays de _Cusch_, et que la Vulgate traduit ordinairement, après les Septante, par, l'Éthiopie. Mais quelle pouvait être la cause de ce murmure d'Aaron, et de Marie contre leur frère, à l'occasion de cette Madianite ? Le Texte Hébreu ^{(a)} nous insinue, que leur plainte venait de ce qu'il avait pris cette étrangère ; ou plutôt, de ce qu'il l'avait reprise, après que Jéthro la lui avait ramenée. Ils jugeaient apparemment, qu'il aurait dû ne pas épouser une femme étrangère, ou du moins ne la plus recevoir, après l'avoir renvoyée, et après être revenu avec son peuple ; que son exemple pouvait avoir de fâcheuses suites ; que les autres Israélites le croiraient permis, ce qu'ils voyaient pratiquer par le Législateur lui-même, quoi qu'il eût défendu ces sortes de mariages. On peut se souvenir ici de ce qu'on a dit ailleurs, qu'il fallait placer l'arrivée de Jéthro, au camp de Sinaï, peu avant le dépar… |
| 0153 | commentary[1].french_commentary | … la continence ; voici les paroles d'Onkélos. _Marie et Aaron murmurèrent contre Moïse, à cause de la femme qu'il avait prise, et qui était parfaitement belle ; parce qu'il s'était séparé de cette belle personne qu'il avait épousée_. En sorte que le murmure de Marie serait, non pas contre Séphora, mais en sa faveur, contre Moïse. Quelques-uns veulent que cette femme Éthiopienne, qui fait le sujet de la dispute entre Moïse, et Aaron et Marie, ait été Tarbis fille du Roi d'Éthiopie, que Moïse avait épousée, au rapport de Josèphe, ^{(a)} après avoir heureusement terminé la guerre, que les Rois d'Égypte avaient contre les Éthiopiens, et avant qu'il se fut retiré à Madian, et qu'il eût épousé Séphora. Enfin on peut traduire l'Hébreu ^{(b)} de cette sorte : ils _murmurèrent contre Moïse de ce qu'il avait pris une femme Cusite ; comme s'il avait pris une femme Cusite_. Quoique les Madianites soient quelquefois ^{(c)} mis au nombre des Cusites, il est pourtant vrai que Madian était de la race d'Abraham ; ^{(d)} et que Jétro ne devait pas être considéré comme ét… | … la continence ; voici les paroles d'Onkelos. _Marie et Aaron murmurèrent contre Moïse, à cause de la femme qu'il avait prise, et qui était parfaitement belle ; parce qu'il s'était séparé de cette belle personne qu'il avait épousée_. En sorte que le murmure de Marie serait, non pas contre Séphora, mais en sa faveur, contre Moïse. Quelques-uns veulent que cette femme Éthiopienne, qui fait le sujet de la dispute entre Moïse, et Aaron et Marie, ait été Tarbis fille du Roi d'Éthiopie, que Moïse avait épousée, au rapport de Josèphe, ^{(a)} après avoir heureusement terminé la guerre, que les Rois d'Égypte avaient contre les Éthiopiens, et avant qu'il se fut retiré à Madian, et qu'il eût épousé Séphora. Enfin on peut traduire l'Hébreu ^{(b)} de cette sorte : ils _murmurèrent contre Moïse de ce qu'il avait pris une femme Cusite ; comme s'il avait pris une femme Cusite_. Quoique les Madianites soient quelquefois ^{(c)} mis au nombre des Cusites, il est pourtant vrai que Madian était de la race d'Abraham ; ^{(d)} et que Jéthro ne devait pas être considéré comme ét… |
| 0159 | commentary[1].french_commentary | …s'arrêtèrent après être sorti de Hazeroth, mais dans le Chapitre 33:19 il le nomm… | …s'arrêtèrent après être sorti de Hazerot, mais dans le Chapitre 33:19 il le nomm… |
| 0170 | commentary[1].french_commentary | …un mauvais pays, dangereux, mal-sain. Oléaster croit qu'ils veulent dire, que cet… | …un mauvais pays, dangereux, mal-sain. Oleaster croit qu'ils veulent dire, que cet… |
| 0201 | verses[12].french | … envoyé appeler Dathan et Abiron fils d'Éliab, ils répondirent : Nous n'irons poi… | … envoyé appeler Dathan et Abiron fils d'Eliab, ils répondirent : Nous n'irons poi… |
| 0204 | commentary[3].french_commentary | …ra voir par l'ouverture de la terre._ Oléaster traduit l'Hébreu par ces mots : _S… | …ra voir par l'ouverture de la terre._ Oleaster traduit l'Hébreu par ces mots : _S… |
| 0220 | commentary[2].french_commentary | …r une promesse stable et irrévocable. Oléaster, et quelques autres, ^{(c)} ont cr… | …r une promesse stable et irrévocable. Oleaster, et quelques autres, ^{(c)} ont cr… |
| 0246 | commentary[2].french_commentary | …sez près de cette Ville. Le Chaldéen Onkélos et le Syriaque mettent positivement,… | …sez près de cette Ville. Le Chaldéen Onkelos et le Syriaque mettent positivement,… |
| 0253 | commentary[1].french_commentary | …é à Rome, un serpent nommé Sérapis, ou Serapis, qui était adoré par les Égyptiens… | …é à Rome, un serpent nommé Sérapis, ou Sérapis, qui était adoré par les Égyptiens… |
| 0261 | commentary[1].french_commentary | …rotius lit _moab_, au lieu de _Vaheb ; Sehon combattit contre Moab à supha_. d'au… | …rotius lit _moab_, au lieu de _Vaheb ; Séhon combattit contre Moab à supha_. d'au… |
| 0269 | commentary[1].french_commentary | …{(a)} veulent, qu'elle soit la même qu'Aaroër, lieu fameux sur le torrent d'Arnon… | …{(a)} veulent, qu'elle soit la même qu'Aroër, lieu fameux sur le torrent d'Arnon… |
| 0272 | commentary[2].french_commentary | … Ce canton fut appelé dans la suite, Bathanée : il avait à l'Orient et au Septent… | … Ce canton fut appelé dans la suite, Batanée : il avait à l'Orient et au Septent… |
| 0286 | commentary[1].french_commentary | …hemin est embarrassé en ma présence._ Oléaster : _L'ânesse s'est détournée du che… | …hemin est embarrassé en ma présence._ Oleaster : _L'ânesse s'est détournée du che… |
| 0289 | commentary[2].french_commentary | …(d)} _Il s'en alla le droit chemin_. Onkélos : _il s'en alla seul_. D'autres nouv… | …(d)} _Il s'en alla le droit chemin_. Onkelos : _il s'en alla seul_. D'autres nouv… |
| 0300 | commentary[1].french_commentary | …més. Cependant les Septante, ^{(b)} le Caldéen, le Syriaque et l'Arabe, et les n… | …més. Cependant les Septante, ^{(b)} le Chaldéen, le Syriaque et l'Arabe, et les n… |
| 0302 | commentary[3].french_commentary | …ui dominera sur plusieurs Nations._ Le Caldéen, le Syriaque, et plusieurs Interp… | …ui dominera sur plusieurs Nations._ Le Chaldéen, le Syriaque, et plusieurs Interp… |
| 0303 | commentary[2].french_commentary | …pitié qu'il avait eu d'Agag Roi des Amalecites. ^{(e)} Quelques-uns traduisent ainsi l'Hébreu : ^{(f)} _Le Roi d'Israël sera plus élevé qu'Agag,_ (c'était le nom des Rois Amalecites) _et son Royaume s'élèvera_ de plus en plus. Ou, en le rapportant à Saül : _Ce Prince sera élevé au dessus d'Agag ;_ il remportera la victoire sur le Roi des Amalecites_, mais Dieu le privera lui-même de… | …pitié qu'il avait eu d'Agag Roi des Amalécites. ^{(e)} Quelques-uns traduisent ainsi l'Hébreu : ^{(f)} _Le Roi d'Israël sera plus élevé qu'Agag,_ (c'était le nom des Rois Amalécites) _et son Royaume s'élèvera_ de plus en plus. Ou, en le rapportant à Saül : _Ce Prince sera élevé au dessus d'Agag ;_ il remportera la victoire sur le Roi des Amalécites_, mais Dieu le privera lui-même de… |
| 0304 | commentary[2].french_commentary | …rs os, et il rompra leurs flèches_. Le Caldéen : La maison d'Israël dévorera l'o… | …rs os, et il rompra leurs flèches_. Le Chaldéen : La maison d'Israël dévorera l'o… |
| 0304 | verses[8].french | …sa force est semblable à celle du Rhinoceros. Ils dévoreront les nations qui sero… | …sa force est semblable à celle du Rhinocéros. Ils dévoreront les nations qui sero… |
| 0305 | commentary[3].french_commentary | …es bénédictions sur les Israélites. Le Caldéen a assez bien exprimé ce sentiment : _Je vais vous conseiller ce que vous avez à faire, et je vous dirai ce que ce peuple fera contre le vôtre dans le dernier temps._ Il est constant que ce Devin donna au Roi des Moabites, un conseil pernicieux contre les Hébreux : ^{(a)} mais ce ne fut point dans cette occasion, quoi que plusieurs Interprètes l'aient cru ainsi. ^{(b)} L'Hébreu est fort différent de la Vulgate. _Je vous donnerai avis de ce que ce peuple fera contre le vôtre, dans les derniers temps._ Les Septante lisent de même, aussi bien que ceux qui les ont suivi. Il semble qu'Onkélos, dont nous avons rapporté la traduction plus haut, ait voulu joindre les deux sens. Origènes l'explique aussi en deux manières : dan… | …es bénédictions sur les Israélites. Le Chaldéen a assez bien exprimé ce sentiment : _Je vais vous conseiller ce que vous avez à faire, et je vous dirai ce que ce peuple fera contre le vôtre dans le dernier temps._ Il est constant que ce Devin donna au Roi des Moabites, un conseil pernicieux contre les Hébreux : ^{(a)} mais ce ne fut point dans cette occasion, quoi que plusieurs Interprètes l'aient cru ainsi. ^{(b)} L'Hébreu est fort différent de la Vulgate. _Je vous donnerai avis de ce que ce peuple fera contre le vôtre, dans les derniers temps._ Les Septante lisent de même, aussi bien que ceux qui les ont suivi. Il semble qu'Onkelos, dont nous avons rapporté la traduction plus haut, ait voulu joindre les deux sens. Origène l'explique aussi en deux manières : dan… |
| 0308 | commentary[1].french_commentary | … ce Livre : ^{(b)} _Le feu est sorti d'Hesebon, et a dévoré Ar des Moabites, et les maîtres_ (ou les habitants) _des hauteurs de l'Arnon_, il s'exprime de cette sorte : _Le feu est sorti d'Hesebon, et a consumé l'extrémité de Moab,… | … ce Livre : ^{(b)} _Le feu est sorti d'Hésebon, et a dévoré Ar des Moabites, et les maîtres_ (ou les habitants) _des hauteurs de l'Arnon_, il s'exprime de cette sorte : _Le feu est sorti d'Hésebon, et a consumé l'extrémité de Moab,… |
| 0308 | commentary[2].french_commentary | …oncision, et la Loi des Juifs. Quant à Sehir, on sait qu'il marque le pays d'Édom… | …oncision, et la Loi des Juifs. Quant à Séhir, on sait qu'il marque le pays d'Édom… |
| 0308 | commentary[2].french_translation | …mée sera sa possession ; l'héritage de Sehir passera à ses ennemis ; et Israël ag… | …mée sera sa possession ; l'héritage de Séhir passera à ses ennemis ; et Israël ag… |
| 0309 | commentary[1].french_commentary | …_Il sortira des Princes de Jacob, mais Sehir périra de ses villes._ C'est une con… | …_Il sortira des Princes de Jacob, mais Séhir périra de ses villes._ C'est une con… |
| 0310 | commentary[2].french_commentary | …dont Dieu promit les terres à Abraham. Jethro beau-père de Moïse, était Cinéen ; … | …dont Dieu promit les terres à Abraham. Jéthro beau-père de Moïse, était Cinéen ; … |
| 0315 | commentary[3].french_commentary | …se marièrent, ils se joignirent à Béelphegor. Le Psalmiste dit : ^{(c)} _Qu'ils m… | …se marièrent, ils se joignirent à Béelphégor. Le Psalmiste dit : ^{(c)} _Qu'ils m… |
| 0315 | commentary[3].french_translation | Le peuple se consacra au culte de Béelphegor. | Le peuple se consacra au culte de Béelphégor. |
| 0315 | verses[3].french | Et Israël se consacra au culte de Beelphegor : c'est pourquoi le Seigneur étant i… | Et Israël se consacra au culte de Béelphégor : c'est pourquoi le Seigneur étant i… |
| 0317 | verses[5].french | …ches qui se sont consacrés au culte de Beelphegor. | …ches qui se sont consacrés au culte de Béelphégor. |
| 0318 | verses[7].french | Ce que Phinée fils d'Eléazar, qui était fils du Grand-Prêtre A… | Ce que Phinée fils d'Éléazar, qui était fils du Grand-Prêtre A… |
| 0319 | verses[11].french | Phinée fils d'Eléazar fils du Grand-Prêtre Aaron, a dét… | Phinée fils d'Éléazar fils du Grand-Prêtre Aaron, a dét… |
| 0320 | commentary[3].french_commentary | …tait l'aîné des enfants du Grand-Prêtre Eleazar ? Quel avantage Dieu lui promet-il … | …tait l'aîné des enfants du Grand-Prêtre Éléazar ? Quel avantage Dieu lui promet-il … |
| 0322 | verses[14].french | …ef d'une des familles de la Tribu de Simeon. | …ef d'une des familles de la Tribu de Siméon. |
| 0323 | verses[1].french | …é répandu, le Seigneur dit à Moïse et à Eléazar Grand-Prêtre, fils d'Aaron : | …é répandu, le Seigneur dit à Moïse et à Éléazar Grand-Prêtre, fils d'Aaron : |
| 0324 | commentary[1].french_commentary | …ir un si grand nombre d'hommes, dit le Caldéen. Voyez le chapitre précédent, ver… | …ir un si grand nombre d'hommes, dit le Chaldéen. Voyez le chapitre précédent, ver… |
| 0324 | verses[3].french | …'est pourquoi Moïse, et le Grand-Prêtre Eléazar étant dans la plaine de Moab le l… | …'est pourquoi Moïse, et le Grand-Prêtre Éléazar étant dans la plaine de Moab le l… |
| 0326 | commentary[3].french_commentary | … ne moururent point_. Les Septante, le Caldéen, et plusieurs Interprètes suivent… | … ne moururent point_. Les Septante, le Chaldéen, et plusieurs Interprètes suivent… |
| 0327 | verses[14].french | …e sont-là les familles de la race de Simeon, qui faisaient en tout le nombre de v… | …e sont-là les familles de la race de Siméon, qui faisaient en tout le nombre de v… |
| 0331 | verses[48].french | Les fils de Nephthali distingués par leurs familles, furen… | Les fils de Nephtali distingués par leurs familles, furen… |
| 0332 | verses[50].french | …e sont-là les familles des fils de Nephthali distingués par leurs maisons, qui se… | …e sont-là les familles des fils de Nephtali distingués par leurs maisons, qui se… |
| 0334 | commentary[1].french_commentary | …connue et éprouvée ; ni au Grand-Prêtre Eleazar, quoique revêtu de la première dign… | …connue et éprouvée ; ni au Grand-Prêtre Éléazar, quoique revêtu de la première dign… |
| 0335 | verses[60].french | Aaron eut pour fils Nadab et Abiu, Eleazar et Ithamar. | Aaron eut pour fils Nadab et Abiu, Éléazar et Ithamar. |
| 0335 | verses[63].french | …ël, qui furent comptés par Moïse et par Eleazar Grand-Prêtre, dans la plaine de Moa… | …ël, qui furent comptés par Moïse et par Éléazar Grand-Prêtre, dans la plaine de Moa… |
| 0337 | verses[2].french | Se présentèrent à Moïse, à Eleazar Grand-Prêtre, et à tous les Princes… | Se présentèrent à Moïse, à Éléazar Grand-Prêtre, et à tous les Princes… |
| 0342 | commentary[3].french_commentary | …ue obscurité : _Il se présentera devant Eleazar, et il le consultera par l'Urim, et… | …ue obscurité : _Il se présentera devant Éléazar, et il le consultera par l'Urim, et… |
| 0342 | commentary[3].french_translation | Le Grand-Prêtre Eleazar consultera pour lui le Seigneur, lo… | Le Grand-Prêtre Éléazar consultera pour lui le Seigneur, lo… |
| 0342 | verses[19].french | En le présentant devant le Grand Prêtre Eleazar, et devant tout le peuple. | En le présentant devant le Grand Prêtre Éléazar, et devant tout le peuple. |
| 0342 | verses[21].french | Et le Grand Prêtre Eleazar consultera pour lui le Seigneur, lorsqu'il faudra entreprendre quelque chose. Et selon la réponse d'Eleazar, Josué sera toutes choses, et avec … | Et le Grand Prêtre Éléazar consultera pour lui le Seigneur, lorsqu'il faudra entreprendre quelque chose. Et selon la réponse d'Éléazar, Josué sera toutes choses, et avec … |
| 0342 | verses[22].french | …, il le présenta devant le Grand Prêtre Eleazar, et devant toute l'assemblée du peu… | …, il le présenta devant le Grand Prêtre Éléazar, et devant toute l'assemblée du peu… |
| 0343 | commentary[1].french_commentary | … gouvernement divin, dont nous parle Joseph, ^{(a)} que l'autorité que Dieu donne i… | … gouvernement divin, dont nous parle Josèphe, ^{(a)} que l'autorité que Dieu donne i… |
| 0346 | commentary[2].french_commentary | …ne, au commencement des mois. Démosthènes^{(f)} dit, que ces jours-là on monte à … | …ne, au commencement des mois. Démosthène^{(f)} dit, que ces jours-là on monte à … |
| 0346 | footnotes[(f)].text | Démosthènes, Discours 1 contre Aristogiton. | Démosthène, Discours 1 contre Aristogiton. |
| 0363 | commentary[1].french_commentary | …es étaient entrés dans l'alliance avec Sehon Roi des Amorrhéens contre les Israélites. On trouve les cinq Princes de Madian, nommés ci-après verset 8 au nombre des Princes ou des Chefs de l'Armée de Sehon. | …es étaient entrés dans l'alliance avec Séhon Roi des Amorrhéens contre les Israélites. On trouve les cinq Princes de Madian, nommés ci-après verset 8 au nombre des Princes ou des Chefs de l'Armée de Séhon. |
| 0363 | commentary[3].french_commentary | …qui s'étaient laissé aller au culte de Belphégor. ^{(c)} Quelques Interprètes^{(… | …qui s'étaient laissé aller au culte de Béelphégor. ^{(c)} Quelques Interprètes^{(… |
| 0363 | commentary[3].french_translation | Avec Phineés fils d'Eleazar. | Avec Phineés fils d'Éléazar. |
| 0363 | footnotes[(d)].text | Bonfrère ; Tirin ; Baradius. | Bonfrère ; Tirin ; Barradius. |
| 0363 | verses[6].french | …Moïse avec Phineés fils du Grand Prêtre Eléazar, auquel il donna encore les vases… | …Moïse avec Phineés fils du Grand Prêtre Éléazar, auquel il donna encore les vases… |
| 0364 | commentary[1].french_commentary | … lui convenait beaucoup mieux qu'à Phinéès. La guerre n'est point une affaire dont les Prêtres doivent prendre la conduite : il est vrai que Josué ne paraît point dans cette guerre ; mais il ne paraît point non plus au retour de l'expédition, lorsque Moïse et le Grand-Prêtre Eleazar viennent au devant des victorieux. ^{(a)} Si Josué eût alors été dans le camp, aurait-il manqué de se trouver avec eux, pour féliciter les troupes de leurs victoires ? Mais toutes ces raisons de convenance doivent-elles l'emporter contre un Texte, qui conduit naturellement à dire, que Phinéès fut Général de cette guerre ? Et Moïse… | … lui convenait beaucoup mieux qu'à Phinées. La guerre n'est point une affaire dont les Prêtres doivent prendre la conduite : il est vrai que Josué ne paraît point dans cette guerre ; mais il ne paraît point non plus au retour de l'expédition, lorsque Moïse et le Grand-Prêtre Éléazar viennent au devant des victorieux. ^{(a)} Si Josué eût alors été dans le camp, aurait-il manqué de se trouver avec eux, pour féliciter les troupes de leurs victoires ? Mais toutes ces raisons de convenance doivent-elles l'emporter contre un Texte, qui conduit naturellement à dire, que Phinées fut Général de cette guerre ? Et Moïse… |
| 0364 | commentary[2].french_commentary | … Commentateurs, ^{(b)} croient que Phinéès ne fut chargé dans cette guerre, que du soin de conserver l'Arche, qui fut, dit-on, portée dans cette expédition, comme dans quelques autres. ^{(c)} Phinéès fut accompagné des Prêtres et des Lévites, pour porter l'Arche avec le respect et la décence qui lui était due. D'autres^{(d)} veulent, que les _Vases sacrés_ en ce passage, ne signifient autre chose que les trompettes, dont Phinéès fut chargé, et dont il sonnait à l'Armée, suivant la Loi, qui donne cette commission aux Prêtres. ^{(e)} Ils traduisent : _Moïse lui donna les Vases_, (ou les Instruments sacrés) c'est-à-dire, _les trompettes pour en sonner_. L'Hébreu favorise cette explication : _Moïse envoya Phinéès à l'Armée, et les Instruments de saint… | … Commentateurs, ^{(b)} croient que Phinées ne fut chargé dans cette guerre, que du soin de conserver l'Arche, qui fut, dit-on, portée dans cette expédition, comme dans quelques autres. ^{(c)} Phinées fut accompagné des Prêtres et des Lévites, pour porter l'Arche avec le respect et la décence qui lui était due. D'autres^{(d)} veulent, que les _Vases sacrés_ en ce passage, ne signifient autre chose que les trompettes, dont Phinées fut chargé, et dont il sonnait à l'Armée, suivant la Loi, qui donne cette commission aux Prêtres. ^{(e)} Ils traduisent : _Moïse lui donna les Vases_, (ou les Instruments sacrés) c'est-à-dire, _les trompettes pour en sonner_. L'Hébreu favorise cette explication : _Moïse envoya Phinées à l'Armée, et les Instruments de saint… |
| 0365 | commentary[2].french_commentary | …on_ ; ^{(c)} comme si avant la mort de Sehon, ils lui eussent été assujettis, ou … | …on_ ; ^{(c)} comme si avant la mort de Séhon, ils lui eussent été assujettis, ou … |
| 0366 | commentary[3].french_commentary | …s amenèrent à Moïse, et au Grand-Prêtre Eleazar, et à l'assemblée des enfants d'Isr… | …s amenèrent à Moïse, et au Grand-Prêtre Éléazar, et à l'assemblée des enfants d'Isr… |
| 0366 | verses[12].french | Ils les présentèrent à Moïse, à Eléazar Grand-Prêtre, et à toute la multi… | Ils les présentèrent à Moïse, à Éléazar Grand-Prêtre, et à toute la multi… |
| 0367 | commentary[1].french_commentary | …trèrent pas dans le camp ; car Moïse et Eleazar sortirent au devant d'eux, avant qu… | …trèrent pas dans le camp ; car Moïse et Éléazar sortirent au devant d'eux, avant qu… |
| 0367 | commentary[2].french_translation | Moïse et Eleazar sortirent au devant d'eux ; | Moïse et Éléazar sortirent au devant d'eux ; |
| 0367 | verses[13].french | Moïse, Eleazar Grand-Prêtre, et tous les Princes d… | Moïse, Éléazar Grand-Prêtre, et tous les Princes d… |
| 0368 | verses[21].french | Le Grand-Prêtre Eleazar parla aussi de cette sorte aux gens… | Le Grand-Prêtre Éléazar parla aussi de cette sorte aux gens… |
| 0369 | commentary[2].french_commentary | … partie, qui fut donnée au Grand-Prêtre Eleazar, et aux Prêtres inférieurs ; et du lot qui avait été donné au peuple, on sépara aussi une cinquantième partie, qui fut donnée aux Lévites en forme de prémices. De cette sorte, la part d'Eleazar et des Prêtres, qui étaient en fort… | … partie, qui fut donnée au Grand-Prêtre Éléazar, et aux Prêtres inférieurs ; et du lot qui avait été donné au peuple, on sépara aussi une cinquantième partie, qui fut donnée aux Lévites en forme de prémices. De cette sorte, la part d'Éléazar et des Prêtres, qui étaient en fort… |
| 0369 | verses[26].french | … jusqu'aux bêtes, vous, le Grand-Prêtre Eleazar, et les Princes du peuple : | … jusqu'aux bêtes, vous, le Grand-Prêtre Éléazar, et les Princes du peuple : |
| 0371 | commentary[1].french_commentary | …(c)} _Hæc est præda David_. On donne à Gedeon tous les pendants d'oreilles des Isma… | …(c)} _Hæc est præda David_. On donne à Gédéon tous les pendants d'oreilles des Isma… |
| 0371 | verses[29].french | Que vous donnerez au Grand-Prêtre Eleazar, parce que ce sont les prémices du … | Que vous donnerez au Grand-Prêtre Éléazar, parce que ce sont les prémices du … |
| 0371 | verses[31].french | Moïse et Eleazar firent donc ce que le Seigneur avai… | Moïse et Éléazar firent donc ce que le Seigneur avai… |
| 0372 | commentary[1].french_commentary | …ents soixante-quinze mille brebis_. Le Caldéen et le Syriaque : le butin et les … | …ents soixante-quinze mille brebis_. Le Chaldéen et le Syriaque : le butin et les … |
| 0372 | commentary[2].french_commentary | …n peut voir le verset 27. Moïse donna à Eleazar, et aux autres Prêtres de la race d… | …n peut voir le verset 27. Moïse donna à Éléazar, et aux autres Prêtres de la race d… |
| 0372 | commentary[2].french_translation | …onna le nombre des prémices commandé, à Eleazar… (42.) qu'il tira de la moitié du b… | …onna le nombre des prémices commandé, à Éléazar… (42.) qu'il tira de la moitié du b… |
| 0372 | verses[41].french | Moïse donna au Grand-Prêtre Eleazar, selon qu'il lui avait été commandé… | Moïse donna au Grand-Prêtre Éléazar, selon qu'il lui avait été commandé… |
| 0374 | commentary[5].french_commentary | …des ornements de la main droite, et le Caldéen, par, une ceinture, ou une culott… | …des ornements de la main droite, et le Chaldéen, par, une ceinture, ou une culott… |
| 0375 | commentary[2].french_commentary | …ous les vases ouvragés^{(c)}_. Moïse et Eleazar reçurent tout l'or qui était mis en… | …ous les vases ouvragés^{(c)}_. Moïse et Éléazar reçurent tout l'or qui était mis en… |
| 0375 | commentary[4].french_commentary | …nnèrent aucune partie, ni à Moïse, ni à Eleazar. Il n'y eut que les Officiers de ce… | …nnèrent aucune partie, ni à Moïse, ni à Éléazar. Il n'y eut que les Officiers de ce… |
| 0375 | verses[51].french | Moïse et Eleazar Grand-Prêtre reçurent donc des Trib… | Moïse et Éléazar Grand-Prêtre reçurent donc des Trib… |
| 0376 | verses[2].french | Ils vinrent trouver Moïse et Eleazar le Grand-Prêtre, et les Princes du … | Ils vinrent trouver Moïse et Éléazar le Grand-Prêtre, et les Princes du … |
| 0376 | verses[3].french | Ataroth, Dibon, Jaser, Nemra, Hesebon, et Eleale, et Saban, et Nebo, et Beon, | Ataroth, Dibon, Jaser, Nemra, Hésebon, et Elealé, et Saban, et Nebo, et Beon, |
| 0377 | commentary[1].french_commentary | … c'était un grand village à un mille d'Hesebon ; mais il ne dit pas de quel côté il était situé. Les Prophètes Isaïe, ^{(a)} et Jérémie ^{(b)} ont parlé d'Eleale, dans leurs prophéties contre Moab. | … c'était un grand village à un mille d'Hésebon ; mais il ne dit pas de quel côté il était situé. Les Prophètes Isaïe, ^{(a)} et Jérémie ^{(b)} ont parlé d'Elealé, dans leurs prophéties contre Moab. |
| 0377 | commentary[3].french_commentary | … la Tribu de Ruben, n'était distante d'Hesebon, selon Eusèbe, que de huit mille, … | … la Tribu de Ruben, n'était distante d'Hésebon, selon Eusèbe, que de huit mille, … |
| 0378 | commentary[3].french_translation | Excepté Caleb, fils de Jephoné, Cénézeen. | Excepté Caleb, fils de Jephoné, Cénézéen. |
| 0378 | verses[12].french | Excepté Caleb fils de Jephoné Cenezéen, et Josué fils de Nun, qui ont acco… | Excepté Caleb fils de Jephoné Cénézéen, et Josué fils de Nun, qui ont acco… |
| 0382 | verses[28].french | Moïse donna donc cet ordre à Eleazar Grand-Prêtre, à Josué fils de Nun, … | Moïse donna donc cet ordre à Éléazar Grand-Prêtre, à Josué fils de Nun, … |
| 0382 | verses[33].french | … Manassé fils de Joseph, le royaume de Sehon Roi des Amorrhéens, et le royaume d'… | … Manassé fils de Joseph, le royaume de Séhon Roi des Amorrhéens, et le royaume d'… |
| 0384 | commentary[3].french_commentary | …ues, et qu'il faut la placer au Midi d'Hesebon, et à l'Orient de la Mer morte. Le… | …ues, et qu'il faut la placer au Midi d'Hésebon, et à l'Orient de la Mer morte. Le… |
| 0384 | commentary[4].french_commentary | Nous avons déjà parlé d'Hesebon et d'Elealé. Pour _Cariathaïm_, Eu… | Nous avons déjà parlé d'Hésebon et d'Elealé. Pour _Cariathaïm_, Eu… |
| 0384 | verses[37].french | Les enfants de Ruben rebâtirent Hesebon, Elealé, Cariathaim, | Les enfants de Ruben rebâtirent Hésebon, Elealé, Cariathaim, |
| 0386 | commentary[1].french_commentary | … nous lisons au chapitre 7 des Paralipoménes. Et au chapitre 1 du même Livre, ^{(… | … nous lisons au chapitre 7 des Paralipomènes. Et au chapitre 1 du même Livre, ^{(… |
| 0389 | verses[5].french | Ils allèrent camper à Soccoth. | Ils allèrent camper à Socoth. |
| 0389 | verses[6].french | De Soccoth, ils vinrent à Etham, qui est dans l… | De Socoth, ils vinrent à Etham, qui est dans l… |
| 0390 | commentary[2].french_commentary | … On a montré ailleurs, que Cadés, ou Cadésbarné, était situé dans le Désert de Zi… | … On a montré ailleurs, que Cadés, ou Cadesbarné, était situé dans le Désert de Zi… |
| 0391 | commentary[4].french_commentary | …ne place de conséquence, puisque Sennacherib en forma le Siège. ^{(i)} Nous ne vo… | …ne place de conséquence, puisque Sennachérib en forma le Siège. ^{(i)} Nous ne vo… |
| 0392 | commentary[1].french_commentary | …ongtemps à tourner autour des Monts de Sehir : ^{(a)} et en considérant la situat… | …ongtemps à tourner autour des Monts de Séhir : ^{(a)} et en considérant la situat… |
| 0392 | commentary[2].french_commentary | …azerim_, ou hazerot, _jusqu'à Gaza_. Joseph ^{(d)} dit qu'Antigone ayant fait lever… | …azerim_, ou hazerot, _jusqu'à Gaza_. Josèphe ^{(d)} dit qu'Antigone ayant fait lever… |
| 0392 | commentary[3].french_commentary | … l'Orient d'Eleuteropolis, en allant à Hebron. | … l'Orient d'Eleuteropolis, en allant à Hébron. |
| 0394 | commentary[1].french_commentary | …c le commun des Interprètes, que Moserot et Mosera étaient ou voisins, ou les mê… | …c le commun des Interprètes, que Moseroth et Mosera étaient ou voisins, ou les mê… |
| 0395 | commentary[1].french_commentary | …nément Elanitique parmi les Anciens. Joseph ^{(b)} assure que Asion-Gaber s'appelait de son temps, _Bérénice_, assez près de la ville d'_Elana_ ; mais comme nous connaissons plusieurs villes du nom de Bérénice, et qu'il n'a point distinctement fixé la situation de celle dont il parle, nous n'en sommes guère plus éclaircis. Isaac Vossius sur Mela, et après lui Berkelius ont cru qu'Asion-Gaber, ou Bérénice, était sur la côte orientale du golfe de Suez, nommé _Heroopolite_, par les Anciens. Cellarius soutient au contraire que la ville de Bérénice dont parle Mela, est différente de celle que Joseph nous donne pour Asion-Gaber ; et que ce… | …nément Elanitique parmi les Anciens. Josèphe ^{(b)} assure que Asion-Gaber s'appelait de son temps, _Bérénice_, assez près de la ville d'_Elana_ ; mais comme nous connaissons plusieurs villes du nom de Bérénice, et qu'il n'a point distinctement fixé la situation de celle dont il parle, nous n'en sommes guère plus éclaircis. Isaac Vossius sur Mela, et après lui Berkelius ont cru qu'Asion-Gaber, ou Bérénice, était sur la côte orientale du golfe de Suez, nommé _Heroopolite_, par les Anciens. Cellarius soutient au contraire que la ville de Bérénice dont parle Mela, est différente de celle que Josèphe nous donne pour Asion-Gaber ; et que ce… |
| 0396 | commentary[2].french_commentary | …ie, entre l'Idumée à l'Orient, le mont Sehir au couchant, et les Amalécites plus … | …ie, entre l'Idumée à l'Orient, le mont Séhir au couchant, et les Amalécites plus … |
| 0398 | commentary[3].french_commentary | …arim, qui s'étendaient dans le pays de Sehon, vint sur le Jourdain, dans la résol… | …arim, qui s'étendaient dans le pays de Séhon, vint sur le Jourdain, dans la résol… |
| 0398 | verses[48].french | …, sur le bord du Jourdain vis-à-vis de Jericho, | …, sur le bord du Jourdain vis-à-vis de Jéricho, |
| 0399 | commentary[1].french_commentary | …mp des Israélites, et par conséquent Setim devait être à sa droite. _Bet jefimot… | …mp des Israélites, et par conséquent Settim devait être à sa droite. _Bet jefimot… |
| 0406 | verses[11].french | …le long de l'Orient, jusqu'à la mer de Cenereth, | …le long de l'Orient, jusqu'à la mer de Cénéreth, |
| 0407 | commentary[1].french_commentary | …t au midi d'Enan. Le Targum entend par Sepham, la ville d'Apamée sur l'Oronte, da… | …t au midi d'Enan. Le Targum entend par Sépham, la ville d'Apamée sur l'Oronte, da… |
| 0407 | verses[15].french | …tage au-deçà du Jourdain, vis-à-vis de Jericho du côté de l'Orient. | …tage au-deçà du Jourdain, vis-à-vis de Jéricho du côté de l'Orient. |
| 0407 | verses[19].french | …s : De la tribu de Juda, Caleb fils de Jéphoné. | …s : De la tribu de Juda, Caleb fils de Jephoné. |
| 0408 | commentary[2].french_commentary | … _Cénéreth_, est la même que le lac de Tybériade, ou de Génésareth, fort célèbre … | … _Cénéreth_, est la même que le lac de Tibériade, ou de Génésareth, fort célèbre … |
| 0408 | verses[28].french | De la tribu de Nephthali, Pédaël fils d'Ammiud. | De la tribu de Nephtali, Pédaël fils d'Ammiud. |
| 0421 | footnotes[(a)].text | Ainsi Hugo Grotius, Jérôme Oléaster, Jacques Bonfrère. | Ainsi Hugo Grotius, Jérôme Oleaster, Jacques Bonfrère. |
| 0425 | verses[11].french | Ainsi Maala, Thersa, Hégla, Melcha, et Noa, épousèrent les fils… | Ainsi Maala, Thersa, Hegla, Melcha, et Noa, épousèrent les fils… |

## 3bb7d1729 Settle the open references and Latin italics of Numbers

430 fields.

| page | field | before | after |
|---|---|---|---|
| 0039 | footnotes[(a)].text | וידבר יהוה 70. καὶ ἐλάλησε. | וידבר יהוה. Les Septante : καὶ ἐλάλησε. |
| 0040 | footnotes[(a)].text | שאו את ראש כל עדת… למשפחותם לבית אבותם 70. λάβετε ἀρχήν. | שאו את ראש כל עדת… למשפחותם לבית אבותם. Les Septante : λάβετε ἀρχήν. |
| 0044 | footnotes[(b)].text | קרואי העדה 70. ἐπίκλητοι τῆς συναγωγῆς. | קרואי העדה. Les Septante : ἐπίκλητοι τῆς συναγωγῆς. |
| 0049 | language_decisions[0].field |  | footnotes[0].text |
| 0049 | language_decisions[0].lang |  | la |
| 0049 | language_decisions[0].text |  | Catulus leonis Juda, etc |
| 0051 | language_decisions[0].field |  | verses[1].french |
| 0051 | language_decisions[0].text |  | de Juda |
| 0052 | reference_decisions[0].book |  | numbers |
| 0052 | reference_decisions[0].chapter |  | 2 |
| 0052 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0052 | reference_decisions[0].text |  | versets 9 |
| 0052 | reference_decisions[0].verse |  | 9 |
| 0058 | reference_decisions[0].book |  | exodus |
| 0058 | reference_decisions[0].chapter |  | 19 |
| 0058 | reference_decisions[0].field |  | footnotes[1].text |
| 0058 | reference_decisions[0].text |  | verset 24 |
| 0058 | reference_decisions[0].verse |  | 24 |
| 0062 | language_decisions[0].field |  | footnotes[0].text |
| 0062 | language_decisions[0].lang |  | la |
| 0062 | language_decisions[0].text |  | Principes Sacerdotum Annas et Caïphe |
| 0062 | reference_decisions[0].book |  | numbers |
| 0062 | reference_decisions[0].chapter |  | 3 |
| 0062 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0062 | reference_decisions[0].text |  | verset 25 |
| 0062 | reference_decisions[0].verse |  | 25 |
| 0063 | reference_decisions[0].book |  | numbers |
| 0063 | reference_decisions[0].chapter |  | 3 |
| 0063 | reference_decisions[0].field |  | commentary[3].french_commentary |
| 0063 | reference_decisions[0].text |  | verset 28 |
| 0063 | reference_decisions[0].verse |  | 28 |
| 0067 | footnotes[(d)].text | …ions hébraïques sur 1 Paralipomènes 23, inter opera Hieronymi ; et les rabbins, dans le Talmud, trait… | …ions hébraïques sur 1 Paralipomènes 23, parmi les œuvres de saint Jérôme ; et les rabbins, dans le Talmud, trait… |
| 0067 | reference_decisions[0].book |  | numbers |
| 0067 | reference_decisions[0].chapter |  | 8 |
| 0067 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0067 | reference_decisions[0].text |  | chapitre 8 |
| 0069 | footnotes[(a)].text | פרכת המסך 70. καταπέτασμα τὸ συσκιάζον. | פרכת המסך. Les Septante : καταπέτασμα τὸ συσκιάζον. |
| 0071 | footnotes[(a)].text | Chapitre 7. | Nombres 7. |
| 0071 | footnotes[(b)].text | נתנו על המוט 70. ἐπιθεῖναι αὐτὴν ἐπὶ ἀναφορέων. | נתנו על המוט. Les Septante : ἐπιθεῖναι αὐτὴν ἐπὶ ἀναφορέων. |
| 0078 | reference_decisions[0].book |  | numbers |
| 0078 | reference_decisions[0].chapter |  | 5 |
| 0078 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0078 | reference_decisions[0].text |  | verset 3 |
| 0078 | reference_decisions[0].verse |  | 3 |
| 0085 | footnotes[(f)].text | 70. τὸ ὕδωρ τοῦ ἐλεγμοῦ τὸ ἐπικαταρώμενον τ… | Les Septante : τὸ ὕδωρ τοῦ ἐλεγμοῦ τὸ ἐπικαταρώμενον τ… |
| 0093 | language_decisions[0].field |  | footnotes[4].text |
| 0093 | language_decisions[0].lang |  | la |
| 0093 | language_decisions[0].text |  | Libando libabitis secar Domino |
| 0113 | reference_decisions[0].book |  | numbers |
| 0113 | reference_decisions[0].chapter |  | 8 |
| 0113 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0113 | reference_decisions[0].text |  | versets 13 |
| 0113 | reference_decisions[0].verse |  | 13 |
| 0115 | reference_decisions[0].book |  | numbers |
| 0115 | reference_decisions[0].chapter |  | 4 |
| 0115 | reference_decisions[0].field |  | commentary[2].french_commentary |
| 0115 | reference_decisions[0].nth |  | 2 |
| 0115 | reference_decisions[0].text |  | chapitre 4 |
| 0126 | reference_decisions[0].book |  | numbers |
| 0126 | reference_decisions[0].chapter |  | 2 |
| 0126 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0126 | reference_decisions[0].text |  | chapitre 2 |
| 0134 | language_decisions[0].field |  | commentary[3].french_commentary |
| 0134 | language_decisions[0].text |  | Kaberoth abah |
| 0137 | footnotes[(a)].text | Aristophane, La Paix, page 697. Voyez et Athénée, passim. | Aristophane, La Paix, page 697. Voyez aussi Athénée, passim. |
| 0137 | language_decisions[0].field |  | footnotes[3].text |
| 0137 | language_decisions[0].lang |  | la |
| 0137 | language_decisions[0].text |  | Porrum et cepe nefas violare, aut frangere morsu |
| 0138 | footnotes[(a)].text | Psaume 101:5. Voyez et verset 12. Et Lamentations 4:8. | Psaume 101:5. Voyez aussi le verset 12, et Lamentations 4:8. |
| 0138 | reference_decisions[0].book |  | psalms |
| 0138 | reference_decisions[0].chapter |  | 101 |
| 0138 | reference_decisions[0].field |  | footnotes[0].text |
| 0138 | reference_decisions[0].text |  | verset 12 |
| 0138 | reference_decisions[0].verse |  | 12 |
| 0139 | language_decisions[0].field |  | footnotes[0].text |
| 0139 | language_decisions[0].lang |  | la |
| 0139 | language_decisions[0].text |  | Bactriano nidor siccus, multique candidi ungues, ou velutique candidi unguis |
| 0140 | footnotes[(d)].text | כאשר ישא האמן את היונק 70. τιθηνός. | כאשר ישא האמן את היונק. Les Septante : τιθηνός. |
| 0146 | reference_decisions[0].book |  | numbers |
| 0146 | reference_decisions[0].chapter |  | 11 |
| 0146 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0146 | reference_decisions[0].text |  | verset 27 |
| 0146 | reference_decisions[0].verse |  | 27 |
| 0153 | footnotes[(f)].text | …Le Samaritain : עני, afflictus, pauper. 70. πραΰς, mitis. | …Le Samaritain : עני, afflictus, pauper. Les Septante : πραΰς, mitis. |
| 0174 | footnotes[(a)].text | לחמנו הם 70. κατάβρωμα ὑμῖν ἐστίν. | לחמנו הם. Les Septante : κατάβρωμα ὑμῖν ἐστίν. |
| 0175 | footnotes[(a)].text | עד אנה ינאצני העם הזה 70. ἕως τίνος παροξύνει με. | עד אנה ינאצני העם הזה. Les Septante : ἕως τίνος παροξύνει με. |
| 0178 | reference_decisions[0].book |  | numbers |
| 0178 | reference_decisions[0].chapter |  | 14 |
| 0178 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0178 | reference_decisions[0].text |  | verset 1 |
| 0178 | reference_decisions[0].verse |  | 1 |
| 0184 | reference_decisions[0].book |  | numbers |
| 0184 | reference_decisions[0].chapter |  | 15 |
| 0184 | reference_decisions[0].field |  | footnotes[0].text |
| 0184 | reference_decisions[0].text |  | verset 28 |
| 0184 | reference_decisions[0].verse |  | 28 |
| 0194 | footnotes[(c)].text | Énéide. 4. | Énéide, livre 4. |
| 0198 | footnotes[(c)].text | Virgile. Énéide. 9. | Virgile, Énéide, livre 9. |
| 0200 | footnotes[(d)].text | רב לכם בני לוי 70. ἱκανούσθω ὑμῖν υἱοὶ Λευὶ. Sufficiat vob… | רב לכם בני לוי. Les Septante : ἱκανούσθω ὑμῖν υἱοὶ Λευὶ. Sufficiat vob… |
| 0201 | footnotes[(a)].text | לשרתם 70. λατρεύειν αὐτοῖς. | לשרתם. Les Septante : λατρεύειν αὐτοῖς. |
| 0202 | footnotes[(b)].text | 70. τοὺς ὀφθαλμοὺς τῶν ἀνθρώπων ἐκείνων ἐξέ… | Les Septante : τοὺς ὀφθαλμοὺς τῶν ἀνθρώπων ἐκείνων ἐξέ… |
| 0202 | footnotes[(d)].text | 70. οὐκ ἐπιθύμημα οὐδενὸς αὐτῶν εἴληφα. Ils… | Les Septante : οὐκ ἐπιθύμημα οὐδενὸς αὐτῶν εἴληφα. Ils… |
| 0203 | footnotes[(c)].text | 70. ὁ θεὸς, ὁ θεὸς τῶν πνευμάτων, καὶ πάσης… | Les Septante : ὁ θεὸς, ὁ θεὸς τῶν πνευμάτων, καὶ πάσης… |
| 0204 | language_decisions[0].field |  | commentary[2].french_commentary |
| 0204 | language_decisions[0].lang |  | la |
| 0204 | language_decisions[0].text |  | Si separando separaverit |
| 0211 | reference_decisions[0].book |  | numbers |
| 0211 | reference_decisions[0].chapter |  | 17 |
| 0211 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0211 | reference_decisions[0].text |  | verset 8 |
| 0211 | reference_decisions[0].verse |  | 8 |
| 0212 | language_decisions[0].field |  | commentary[0].french_commentary |
| 0212 | language_decisions[0].lang |  | la |
| 0212 | language_decisions[0].text |  | virgam vigilantem |
| 0212 | language_decisions[1].field |  | commentary[0].french_commentary |
| 0212 | language_decisions[1].text |  | cette verge veillante |
| 0213 | reference_decisions[0].book |  | numbers |
| 0213 | reference_decisions[0].chapter |  | 18 |
| 0213 | reference_decisions[0].field |  | commentary[2].french_commentary |
| 0213 | reference_decisions[0].text |  | chapitre 18 |
| 0214 | footnotes[(b)].text | Iliade. A. Voyez Servium, in Énéide. 12. | Iliade, livre 1. Voyez Servius, sur l'Énéide, livre 12. |
| 0225 | footnotes[(g)].text | Rabbini, apud Spencer, loco cit. | Les rabbins, dans Spencer, à l'endroit cité. |
| 0228 | reference_decisions[0].book |  | numbers |
| 0228 | reference_decisions[0].chapter |  | 19 |
| 0228 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0228 | reference_decisions[0].text |  | versets 7 |
| 0228 | reference_decisions[0].verse |  | 7 |
| 0231 | footnotes[(d)].text | Virgile. Énéide. 6 verset 149. | Virgile, Énéide, livre 6, vers 149. |
| 0232 | language_decisions[0].field |  | commentary[0].french_commentary |
| 0232 | language_decisions[0].lang |  | la |
| 0232 | language_decisions[0].text |  | Consulis, et Chio solvere vincla cado |
| 0233 | footnotes[(a)].text | Virgile. Énéide. 4. | Virgile, Énéide, livre 4. |
| 0233 | footnotes[(b)].text | Le même, Énéide. 6 verset 228. | Le même, Énéide, livre 6, vers 228. |
| 0234 | language_decisions[0].field |  | footnotes[0].text |
| 0234 | language_decisions[0].lang |  | la |
| 0234 | language_decisions[0].text |  | contra vero Cornelius a Lapide |
| 0240 | reference_decisions[0].book |  | numbers |
| 0240 | reference_decisions[0].chapter |  | 27 |
| 0240 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0240 | reference_decisions[0].text |  | Chapitre 37:14 |
| 0240 | reference_decisions[0].verse |  | 14 |
| 0240 | reference_decisions[0].why |  | Imprimé 37:14 ; les paroles sont en Nombres 27:14. |
| 0242 | reference_decisions[0].book |  | deuteronomy |
| 0242 | reference_decisions[0].chapter |  | 3 |
| 0242 | reference_decisions[0].field |  | commentary[2].french_commentary |
| 0242 | reference_decisions[0].text |  | Chapitre 3, verset 24 |
| 0242 | reference_decisions[0].verse |  | 24 |
| 0251 | reference_decisions[0].book |  | numbers |
| 0251 | reference_decisions[0].chapter |  | 14 |
| 0251 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0251 | reference_decisions[0].text |  | Chapitre 14:45 |
| 0251 | reference_decisions[0].verse |  | 45 |
| 0251 | reference_decisions[1].book |  | numbers |
| 0251 | reference_decisions[1].chapter |  | 21 |
| 0251 | reference_decisions[1].field |  | commentary[0].french_commentary |
| 0251 | reference_decisions[1].text |  | verset 21 |
| 0251 | reference_decisions[1].verse |  | 21 |
| 0251 | reference_decisions[2].book |  | numbers |
| 0251 | reference_decisions[2].chapter |  | 21 |
| 0251 | reference_decisions[2].field |  | commentary[1].french_commentary |
| 0251 | reference_decisions[2].text |  | Chapitre 5 |
| 0251 | reference_decisions[2].verse |  | 5 |
| 0251 | reference_decisions[2].why |  | Le chapitre 5 imprimé : le murmure est au verset 5 de ce chapitre 21. |
| 0254 | language_decisions[0].field |  | footnotes[2].text |
| 0254 | language_decisions[0].lang |  | la |
| 0254 | language_decisions[0].text |  | Adversus ictus noxios, et venenatos colubrorum morsus, remedia sæpe conquirimus, et protegimus nos laminis, Psyllis, Marsisque vendentibus, etc |
| 0255 | language_decisions[0].field |  | commentary[1].french_commentary |
| 0255 | language_decisions[0].lang |  | la |
| 0255 | language_decisions[0].text |  | pendentis effigie |
| 0255 | language_decisions[1].field |  | footnotes[0].text |
| 0255 | language_decisions[1].lang |  | la |
| 0255 | language_decisions[1].text |  | Historia serpentis ænei |
| 0257 | footnotes[(a)].text | עיי העברים 70. γαὶ ἐν τῷ πέραν. | עיי העברים. Les Septante : γαὶ ἐν τῷ πέραν. |
| 0257 | footnotes[(d)].text | Ibidem, verset 13, 14. | Au même endroit, versets 13, 14. |
| 0257 | reference_decisions[0].book |  | deuteronomy |
| 0257 | reference_decisions[0].chapter |  | 2 |
| 0257 | reference_decisions[0].field |  | footnotes[3].text |
| 0257 | reference_decisions[0].text |  | versets 13 |
| 0257 | reference_decisions[0].verse |  | 13 |
| 0258 | footnotes[(c)].text | מעבר 70. εἰς τὸ πέραν Ἀρνῶν. | מעבר. Les Septante : εἰς τὸ πέραν Ἀρνῶν. |
| 0260 | reference_decisions[0].book |  | numbers |
| 0260 | reference_decisions[0].chapter |  | 21 |
| 0260 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0260 | reference_decisions[0].text |  | versets 14 |
| 0260 | reference_decisions[0].verse |  | 14 |
| 0261 | reference_decisions[0].book |  | numbers |
| 0261 | reference_decisions[0].chapter |  | 21 |
| 0261 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0261 | reference_decisions[0].text |  | verset 12 |
| 0261 | reference_decisions[0].verse |  | 12 |
| 0261 | reference_decisions[1].book |  | numbers |
| 0261 | reference_decisions[1].chapter |  | 21 |
| 0261 | reference_decisions[1].field |  | commentary[0].french_commentary |
| 0261 | reference_decisions[1].nth |  | 2 |
| 0261 | reference_decisions[1].text |  | verset 13 |
| 0261 | reference_decisions[1].verse |  | 13 |
| 0262 | verses[16].french | …ant parti de ce lieu-là, on vit le puits^{(g)} dont le Seigneur parla à Moïse, en lui … | …ant parti de ce lieu-là, on vit le puits dont le Seigneur parla à Moïse, en lui … |
| 0264 | reference_decisions[0].book |  | numbers |
| 0264 | reference_decisions[0].chapter |  | 21 |
| 0264 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0264 | reference_decisions[0].text |  | verset 13 |
| 0264 | reference_decisions[0].verse |  | 13 |
| 0265 | reference_decisions[0].book |  | numbers |
| 0265 | reference_decisions[0].chapter |  | 33 |
| 0265 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0265 | reference_decisions[0].text |  | chapitre 33 |
| 0265 | reference_decisions[1].book |  | numbers |
| 0265 | reference_decisions[1].chapter |  | 33 |
| 0265 | reference_decisions[1].field |  | commentary[0].french_commentary |
| 0265 | reference_decisions[1].text |  | versets 45 |
| 0265 | reference_decisions[1].verse |  | 45 |
| 0267 | reference_decisions[0].book |  | numbers |
| 0267 | reference_decisions[0].chapter |  | 21 |
| 0267 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0267 | reference_decisions[0].text |  | verset 21 |
| 0267 | reference_decisions[0].verse |  | 21 |
| 0273 | language_decisions[0].field |  | commentary[0].french_commentary |
| 0273 | language_decisions[0].lang |  | la |
| 0273 | language_decisions[0].text |  | Campestria Moab |
| 0275 | commentary[2].french_commentary | … de Mésopotamie, en Hébreu, _Aram Naharaim_. Et au Chapitre 23, verset 17 de ce L… | … de Mésopotamie, en Hébreu, _Aram Naharaïm_. Et au Chapitre 23, verset 17 de ce L… |
| 0275 | footnotes[(a)].text | ויקץ מואב 70. προσώχθισε, aversatus est. | ויקץ מואב. Les Septante : προσώχθισε, aversatus est. |
| 0275 | language_decisions[0].field |  | commentary[1].french_commentary |
| 0275 | language_decisions[0].text |  | Aram Naharaïm |
| 0277 | footnotes[(g)].text | Jude ep ℣ 11. Væ illis, quia in via Caïn abierunt,… | Jude 1:11. Væ illis, quia in via Caïn abierunt,… |
| 0278 | reference_decisions[0].book |  | numbers |
| 0278 | reference_decisions[0].chapter |  | 22 |
| 0278 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0278 | reference_decisions[0].text |  | verset 18 |
| 0278 | reference_decisions[0].verse |  | 18 |
| 0278 | reference_decisions[1].book |  | numbers |
| 0278 | reference_decisions[1].chapter |  | 23 |
| 0278 | reference_decisions[1].field |  | commentary[0].french_commentary |
| 0278 | reference_decisions[1].text |  | verset 1 du Chapitre 23 |
| 0278 | reference_decisions[1].verse |  | 1 |
| 0286 | footnotes[(b)].text | Hic, et Job 16:11. | Ici, et Job 16:11. |
| 0288 | reference_decisions[0].book |  | numbers |
| 0288 | reference_decisions[0].chapter |  | 23 |
| 0288 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0288 | reference_decisions[0].text |  | verset 10 du chapitre suivant |
| 0288 | reference_decisions[0].verse |  | 10 |
| 0288 | reference_decisions[1].book |  | numbers |
| 0288 | reference_decisions[1].chapter |  | 23 |
| 0288 | reference_decisions[1].field |  | commentary[1].french_commentary |
| 0288 | reference_decisions[1].text |  | verset 13 du chapitre suivant |
| 0288 | reference_decisions[1].verse |  | 13 |
| 0290 | language_decisions[0].field |  | commentary[2].french_commentary |
| 0290 | language_decisions[0].text |  | Aram Naharaïm |
| 0290 | reference_decisions[0].book |  | jeremie |
| 0290 | reference_decisions[0].chapter |  | 14 |
| 0290 | reference_decisions[0].field |  | footnotes[2].text |
| 0290 | reference_decisions[0].text |  | chapitre 14:6 |
| 0290 | reference_decisions[0].verse |  | 6 |
| 0293 | reference_decisions[0].book |  | numbers |
| 0293 | reference_decisions[0].chapter |  | 22 |
| 0293 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0293 | reference_decisions[0].text |  | chapitre 22 |
| 0296 | footnotes[(b)].text | כתועפות ראם לו 70. ὡς δόξα μονοκέρωτος αὐτοῦ. | כתועפות ראם לו. Les Septante : ὡς δόξα μονοκέρωτος αὐτοῦ. |
| 0308 | reference_decisions[0].book |  | numbers |
| 0308 | reference_decisions[0].chapter |  | 21 |
| 0308 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0308 | reference_decisions[0].text |  | verset 28 du chapitre 21 |
| 0308 | reference_decisions[0].verse |  | 28 |
| 0313 | footnotes[(d)].text | 70. ἐξελεύσεται ἐκ χειρὸς Κιτιαίων. Voyez T… | Les Septante : ἐξελεύσεται ἐκ χειρὸς Κιτιαίων. Voyez T… |
| 0315 | commentary[3].french_commentary | …trer dans notre Dissertation sur _Béelphegor_, que ce Dieu était Adonis, ou le So… | …trer dans notre Dissertation sur _Béelphégor_, que ce Dieu était Adonis, ou le So… |
| 0315 | reference_decisions[0].book |  | numbers |
| 0315 | reference_decisions[0].chapter |  | 25 |
| 0315 | reference_decisions[0].field |  | footnotes[0].text |
| 0315 | reference_decisions[0].text |  | versets 6 |
| 0315 | reference_decisions[0].verse |  | 6 |
| 0315 | reference_decisions[1].book |  | numbers |
| 0315 | reference_decisions[1].chapter |  | 31 |
| 0315 | reference_decisions[1].field |  | footnotes[0].text |
| 0315 | reference_decisions[1].text |  | chapitre 31, verset 16 |
| 0315 | reference_decisions[1].verse |  | 16 |
| 0316 | footnotes[(c)].text | Gemara Babylonica, ad titulum Sanhédrin, Chapitre 4. | Gémara de Babylone, traité Sanhédrin, chapitre 4. |
| 0317 | footnotes[(c)].text | 70. ἐλθὼν προσήγαγε τὸν ἀδελφὸν αὐτοῦ πρὸς … | Les Septante : ἐλθὼν προσήγαγε τὸν ἀδελφὸν αὐτοῦ πρὸς … |
| 0318 | footnotes[(b)].text | L'Hébreu רמח 70. σιρομάστης. | L'Hébreu רמח. Les Septante : σιρομάστης. |
| 0319 | footnotes[(a)].text | 70. εἰς τὴν κάμινον, καὶ ἀπεκέντησεν ἀμφοτέ… | Les Septante : εἰς τὴν κάμινον, καὶ ἀπεκέντησεν ἀμφοτέ… |
| 0319 | reference_decisions[0].book |  | numbers |
| 0319 | reference_decisions[0].chapter |  | 25 |
| 0319 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0319 | reference_decisions[0].text |  | verset 10 |
| 0319 | reference_decisions[0].verse |  | 10 |
| 0319 | reference_decisions[1].book |  | numbers |
| 0319 | reference_decisions[1].chapter |  | 26 |
| 0319 | reference_decisions[1].field |  | commentary[1].french_commentary |
| 0319 | reference_decisions[1].text |  | verset 1 du chapitre 26 |
| 0319 | reference_decisions[1].verse |  | 1 |
| 0321 | language_decisions[0].field |  | commentary[0].french_commentary |
| 0321 | language_decisions[0].text |  | Abiezer, Bocci et Usi |
| 0324 | footnotes[(a)].text | ויהי אחרי המגפה 70. μετὰ τὴν πληγήν. | ויהי אחרי המגפה. Les Septante : μετὰ τὴν πληγήν. |
| 0326 | footnotes[(b)].text | קרואי העדה 70. Ἐπίκλητοι τῆς Συναγωγῆς. | קרואי העדה. Les Septante : Ἐπίκλητοι τῆς Συναγωγῆς. |
| 0327 | reference_decisions[0].book |  | numbers |
| 0327 | reference_decisions[0].chapter |  | 1 |
| 0327 | reference_decisions[0].field |  | commentary[5].french_commentary |
| 0327 | reference_decisions[0].text |  | verset 24 |
| 0327 | reference_decisions[0].verse |  | 24 |
| 0329 | language_decisions[0].field |  | footnotes[1].text |
| 0329 | language_decisions[0].lang |  | la |
| 0329 | language_decisions[0].text |  | Porrò filius Manasse, Ezriel |
| 0333 | footnotes[(a)].text | Diogenes Laërtius, in Platone. | Diogène Laërce, dans Platon. |
| 0352 | footnotes[(c)].text | Là-même, verset 3. | Au même endroit, verset 3. |
| 0352 | reference_decisions[0].book |  | leviticus |
| 0352 | reference_decisions[0].chapter |  | 16 |
| 0352 | reference_decisions[0].field |  | footnotes[2].text |
| 0352 | reference_decisions[0].text |  | verset 3 |
| 0352 | reference_decisions[0].verse |  | 3 |
| 0360 | language_decisions[0].field |  | commentary[1].french_commentary |
| 0360 | language_decisions[0].lang |  | la |
| 0360 | language_decisions[0].text |  | in domo viri |
| 0360 | language_decisions[1].field |  | commentary[1].french_commentary |
| 0360 | language_decisions[1].lang |  | la |
| 0360 | language_decisions[1].text |  | vivente viro |
| 0363 | reference_decisions[0].book |  | numbers |
| 0363 | reference_decisions[0].chapter |  | 31 |
| 0363 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0363 | reference_decisions[0].text |  | verset 8 |
| 0363 | reference_decisions[0].verse |  | 8 |
| 0365 | commentary[2].french_commentary | …urs, Princes de Madian, et _Princes de Sehon_ ; ^{(c)} comme si avant la mort de … | …urs, Princes de Madian, et _Princes de Séhon_ ; ^{(c)} comme si avant la mort de … |
| 0366 | footnotes[(a)].text | כל חילם בזזו 70. τὴν δύναμιν αὐτῶν ἐπρονόμευσαν. | כל חילם בזזו. Les Septante : τὴν δύναμιν αὐτῶν ἐπρονόμευσαν. |
| 0373 | footnotes[(a)].text | ויתן את מכס תרומת יהוה לאלעזר 70. ἔδωκε τὸ τέλος κυρίῳ τὸ ἀφαίρεμα τοῦ θε… | ויתן את מכס תרומת יהוה לאלעזר. Les Septante : ἔδωκε τὸ τέλος κυρίῳ τὸ ἀφαίρεμα τοῦ θε… |
| 0375 | footnotes[(c)].text | הזהב… כל כלי מעשה 70. πᾶν σκεῦος εἰργασμένον. | הזהב… כל כלי מעשה. Les Septante : πᾶν σκεῦος εἰργασμένον. |
| 0384 | footnotes[(d)].text | Jérémie 48:1 juxta l'Hébreu. | Jérémie 48:1, selon l'Hébreu. |
| 0384 | reference_decisions[0].book |  | numbers |
| 0384 | reference_decisions[0].chapter |  | 32 |
| 0384 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0384 | reference_decisions[0].nth |  | 1 |
| 0384 | reference_decisions[0].text |  | verset 3 |
| 0384 | reference_decisions[0].verse |  | 3 |
| 0384 | reference_decisions[1].book |  | numbers |
| 0384 | reference_decisions[1].chapter |  | 32 |
| 0384 | reference_decisions[1].field |  | commentary[0].french_commentary |
| 0384 | reference_decisions[1].nth |  | 2 |
| 0384 | reference_decisions[1].text |  | verset 3 |
| 0384 | reference_decisions[1].verse |  | 3 |
| 0385 | reference_decisions[0].book |  | numbers |
| 0385 | reference_decisions[0].chapter |  | 32 |
| 0385 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0385 | reference_decisions[0].text |  | verset 42 |
| 0385 | reference_decisions[0].verse |  | 42 |
| 0385 | reference_decisions[1].book |  | 1-paralipomenon |
| 0385 | reference_decisions[1].chapter |  | 7 |
| 0385 | reference_decisions[1].field |  | footnotes[2].text |
| 0385 | reference_decisions[1].text |  | verset 16 |
| 0385 | reference_decisions[1].verse |  | 16 |
| 0386 | reference_decisions[0].book |  | 1-paralipomenon |
| 0386 | reference_decisions[0].chapter |  | 7 |
| 0386 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0386 | reference_decisions[0].text |  | chapitre 7 des Paralipomènes |
| 0386 | reference_decisions[1].book |  | 1-paralipomenon |
| 0386 | reference_decisions[1].chapter |  | 2 |
| 0386 | reference_decisions[1].field |  | commentary[0].french_commentary |
| 0386 | reference_decisions[1].text |  | chapitre 1 |
| 0386 | reference_decisions[1].why |  | Imprimé chapitre 1 ; Hesron et la fille de Machir sont en 1 Paralipomènes 2:21, comme le dit la note. |
| 0389 | language_decisions[0].field |  | commentary[2].french_commentary |
| 0389 | language_decisions[0].text |  | Socoth, et Buthan |
| 0392 | commentary[5].french_commentary | … ; ^{(i)} depuis l'entrée d'Acrabim, ou As- | … ; ^{(i)} depuis l'entrée d'Acrabim, ou _As-_ |
| 0396 | reference_decisions[0].book |  | numbers |
| 0396 | reference_decisions[0].chapter |  | 14 |
| 0396 | reference_decisions[0].field |  | commentary[1].french_commentary |
| 0396 | reference_decisions[0].text |  | chapitre 14, verset 45 |
| 0396 | reference_decisions[0].verse |  | 45 |
| 0396 | reference_decisions[1].book |  | numbers |
| 0396 | reference_decisions[1].chapter |  | 21 |
| 0396 | reference_decisions[1].field |  | commentary[1].french_commentary |
| 0396 | reference_decisions[1].text |  | chapitre 21, verset 3 |
| 0396 | reference_decisions[1].verse |  | 3 |
| 0399 | footnotes[(e)].text | את כל צלמי מסכותם תאבדו 70. πάντα τὰ εἴδωλα, τὰ χωνευτά. | את כל צלמי מסכותם תאבדו. Les Septante : πάντα τὰ εἴδωλα, τὰ χωνευτά. |
| 0401 | language_decisions[0].field |  | commentary[0].french_commentary |
| 0401 | language_decisions[0].lang |  | la |
| 0401 | language_decisions[0].text |  | ascensus Scorpionis |
| 0402 | reference_decisions[0].book |  | abdias |
| 0402 | reference_decisions[0].chapter |  | 1 |
| 0402 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0402 | reference_decisions[0].text |  | verset 9 |
| 0402 | reference_decisions[0].verse |  | 9 |
| 0410 | reference_decisions[0].book |  | numbers |
| 0410 | reference_decisions[0].chapter |  | 35 |
| 0410 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0410 | reference_decisions[0].text |  | Verset 4 |
| 0410 | reference_decisions[0].verse |  | 4 |
| 0410 | reference_decisions[1].book |  | numbers |
| 0410 | reference_decisions[1].chapter |  | 35 |
| 0410 | reference_decisions[1].field |  | commentary[0].french_commentary |
| 0410 | reference_decisions[1].nth |  | 1 |
| 0410 | reference_decisions[1].text |  | verset 5 |
| 0410 | reference_decisions[1].verse |  | 5 |
| 0410 | reference_decisions[2].book |  | numbers |
| 0410 | reference_decisions[2].chapter |  | 35 |
| 0410 | reference_decisions[2].field |  | commentary[0].french_commentary |
| 0410 | reference_decisions[2].text |  | verset 4 |
| 0410 | reference_decisions[2].verse |  | 4 |
| 0410 | reference_decisions[3].book |  | numbers |
| 0410 | reference_decisions[3].chapter |  | 35 |
| 0410 | reference_decisions[3].field |  | commentary[0].french_commentary |
| 0410 | reference_decisions[3].nth |  | 2 |
| 0410 | reference_decisions[3].text |  | verset 5 |
| 0410 | reference_decisions[3].verse |  | 5 |
| 0411 | language_decisions[0].field |  | footnotes[0].text |
| 0411 | language_decisions[0].lang |  | la |
| 0411 | language_decisions[0].text |  | Ad annum Diluvii |
| 0411 | language_decisions[1].field |  | footnotes[5].text |
| 0411 | language_decisions[1].lang |  | la |
| 0411 | language_decisions[1].text |  | Qui non est insidiatus |
| 0411 | reference_decisions[0].book |  | numbers |
| 0411 | reference_decisions[0].chapter |  | 35 |
| 0411 | reference_decisions[0].field |  | commentary[0].french_commentary |
| 0411 | reference_decisions[0].text |  | verset 5 |
| 0411 | reference_decisions[0].verse |  | 5 |
| 0411 | reference_decisions[1].book |  | numbers |
| 0411 | reference_decisions[1].chapter |  | 35 |
| 0411 | reference_decisions[1].field |  | commentary[0].french_commentary |
| 0411 | reference_decisions[1].nth |  | 1 |
| 0411 | reference_decisions[1].text |  | verset 4 |
| 0411 | reference_decisions[1].verse |  | 4 |
| 0411 | reference_decisions[2].book |  | numbers |
| 0411 | reference_decisions[2].chapter |  | 35 |
| 0411 | reference_decisions[2].field |  | commentary[0].french_commentary |
| 0411 | reference_decisions[2].nth |  | 2 |
| 0411 | reference_decisions[2].text |  | verset 4 |
| 0411 | reference_decisions[2].verse |  | 4 |
| 0414 | language_decisions[0].field |  | footnotes[2].text |
| 0414 | language_decisions[0].lang |  | la |
| 0414 | language_decisions[0].text |  | Hinc lucum ingentem, quem Romulus acer azylum Rettulit |
| 0417 | reference_decisions[0].book |  | numbers |
| 0417 | reference_decisions[0].chapter |  | 35 |
| 0417 | reference_decisions[0].field |  | footnotes[0].text |
| 0417 | reference_decisions[0].text |  | versets 21 |
| 0417 | reference_decisions[0].verse |  | 21 |
| 0425 | footnotes[(a)].text | דוד 70. ἀνεψιός. | דוד. Les Septante : ἀνεψιός. |

## d507d4bd1 Restore dropped words and italics in Numbers from the scan

69 fields.

| page | field | before | after |
|---|---|---|---|
| 0040 | commentary[3].french_commentary | …à la guerre ; les Princes pouvaient comprendre autant de Soldats, qu'ils | …à la guerre ; les Princes pouvaient compter autant de Soldats, qu'ils |
| 0054 | verses[4].french | Mortui sunt enim Nadab et Abiu, cum offerrent ignem alienum in conspectu Domini, in deserto Sinaï, moururent sans enfants. Éléazar … | Mais Nadab et Abiu ayant offert un feu étranger devant le Seigneur au désert de Sinaï, moururent sans enfants. Éléazar … |
| 0055 | commentary[2].french_commentary | …u Sacerdoce'employés à des emplois plus élevés et plus saints. Les simples Lévite… | …u Sacerdoce'employés à des emplois plus relevés et plus saints. Les simples Lévite… |
| 0057 | commentary[2].french_commentary | …qu'on les rachèterait. Ce droit persévérera toujours dans Israël pour tous les mâl… | …qu'on les rachèterait. Ce droit persévéra toujours dans Israël pour tous les mâl… |
| 0060 | commentary[1].french_commentary | nés de tout âge ; on prend aussi de l'âge de vingt ans jusqu'à soixante, le… | nés de tout âge ; on prend aussi des Lévites de tout âge : si l'on se fût restreint à ne prendre des Lévites, que depuis l'âge de vingt ans jusqu'à soixante, le… |
| 0068 | commentary[1].french_commentary | …uoique leurs fonctions soient bien plus élevées et plus importantes que celles de… | …uoique leurs fonctions soient bien plus relevées et plus importantes que celles de… |
| 0069 | commentary[3].french_commentary | …effet le texte Hébreu ^{(d)} ne dit pas simplement, _qu'on les mit_ : ce qui s'e… | …effet le texte Hébreu ^{(d)} ne dit pas qu'on les fit passer dans les anneaux, mais simplement, _qu'on les mit_ : ce qui s'e… |
| 0070 | commentary[1].french_commentary | …r les fardeaux dans les marches : c'étaient des espèces de brancards, sur lesquels… | …r les fardeaux dans les marches : c'était des espèces de brancards, sur lesquels… |
| 0074 | commentary[2].french_commentary | …ont point encore couvertes, ils n'encourussent la peine de leur témérité. | …ont point encore couvertes, ils n'encourent la peine de leur témérité. |
| 0078 | commentary[1].french_commentary | …ivée pendant le sommeil, et les incommodés qui sont ordinaires aux femmes, et en… | …ivée pendant le sommeil, et les incommodités qui sont ordinaires aux femmes, et en… |
| 0081 | commentary[1].french_commentary | …eaux de jalousie, avant qu'on y eût ratifié l'écriture dont on parlera ci-après, e… | …eaux de jalousie, avant qu'on y eût ratissé l'écriture dont on parlera ci-après, e… |
| 0093 | commentary[1].french_commentary | … de vin. Elle nous dit, qu'on mêlait le Sécar ^{(g)} avec de l'eau pour le boire, com… | … de vin. Elle nous dit, qu'on mêlait le _Sécar_ ^{(g)} avec de l'eau pour le boire, com… |
| 0098 | commentary[2].french_commentary | …était le Nazaréen lui-même, qui y apporta ses offrandes ; ou enfin, s'il ne faut … | …était le Nazaréen lui-même, qui y apportât ses offrandes ; ou enfin, s'il ne faut … |
| 0099 | commentary[1].french_commentary | traitées pendant son Nazaréat, ou afin de sa… | tractées pendant son Nazaréat, ou afin de sa… |
| 0101 | commentary[3].french_commentary | …breu : _Qu'il élève son visage sur vous. Qu'il daigne vous regarder favorablement : Qu'il vous accorde l'effet de vos demandes._ | …breu : _Qu'il élève son visage sur vous._ Qu'il daigne vous regarder favorablement : Qu'il vous accorde l'effet de vos demandes. |
| 0105 | commentary[1].french_commentary | … vaisseaux qui servent à faire les asperges, ou les libations. _Erunt lebetes in d… | … vaisseaux qui servent à faire les aspersions, ou les libations. _Erunt lebetes in d… |
| 0105 | footnotes[(d)].text | Exode 25:29. קְעָרָה. | Exode 25:29. קשות |
| 0109 | commentary[1].french_commentary | …eur de plus de douze cents quarante écus (NDLR : Environ 20 000€ en 2026) ; en prenant le sicle sur le pied de tre… | …eur de plus de douze cents quarante écus; en prenant le sicle sur le pied de tre… |
| 0115 | commentary[2].french_commentary | …oir traduit par, _il expia_, ou, il rachètera. | …oir traduit par, _il expia_, ou, il racheta. |
| 0115 | verses[26].french | …ns accoutumées. C'est ainsi que vous régulerez les Lévites touchant les fonctions… | …ns accoutumées. C'est ainsi que vous réglerez les Lévites touchant les fonctions… |
| 0133 | commentary[3].french_commentary | …au Seigneur_. Des mécontents qui cherchet | …au Seigneur_. Des mécontents qui cherchent |
| 0139 | commentary[1].french_commentary | …orant, lorsqu'on le brûlait : ainsi il vaudrait peut-être mieux dire, qu'il y ava… | …orant, lorsqu'on le brûlait : ainsi il voudrait peut-être mieux dire, qu'il y ava… |
| 0144 | verses[22].french | …ns, pour fournir à leur nourriture ? ou amassera-t-on tous les poissons de la me… | …ns, pour fournir à leur nourriture ? ou ramassera-t-on tous les poissons de la me… |
| 0148 | commentary[1].french_commentary | …ent ils ont pu contribuer à faire venir les Cailles dans le camp des Israélites. … | …ent ils ont pu contribuer à faire venir des Cailles dans le camp des Israélites. … |
| 0150 | commentary[2].french_commentary | …de quantité, que ne pouvant pas les consommer assez vite, ils étaient obligés de l… | …de quantité, que ne pouvant pas les consumer assez vite, ils étaient obligés de l… |
| 0181 | verses[35].french | Et je traiterai de la manière que j'ai dit toute cette méc… | Et je traiterai en la manière que j'ai dit toute cette méc… |
| 0188 | commentary[2].french_commentary | …orance il avait mangé de la viande suffocuée, ou sanglante, ce serait une faute d… | …orance il avait mangé de la viande suffoquée, ou sanglante, ce serait une faute d… |
| 0190 | commentary[3].french_commentary | On peut l'entendre, ou des offrandes de farine et de liqueurs, q… | On peut l'entendre, ou du veau offert en holocauste, ou des offrandes de farine et de liqueurs, q… |
| 0196 | commentary[1].french_commentary | …ur eux. Le Chaldéen : _Et Coré se divisa, se sépara._ Le Syriaque : _il se retira, il quitta, il se détacha de l'Assemblée, et vint trouver Moïse_ ; ou bien, il se sépara du reste du peu… | …ur eux. Le Chaldéen : _Et Coré se divisa_, se sépara. Le Syriaque : _il se retira_, il quitta, il se détacha de l'Assemblée, et vint trouver Moïse ; ou bien, il se sépara du reste du peu… |
| 0196 | commentary[2].french_commentary | …eurs ^{(e)} notre conjecture, que ce pourrait être à _Jetébata._ Cette révolte fut conduite par les principaux des Tribus de Ruben et de Lévi, qui ne pouvaient voir sans jalousie, qu'Aaron et Moïse possèdent seuls les premières dignités de la R… | …eurs ^{(e)} notre conjecture, que ce pouvait être à _Jetébata._ Cette révolte fut conduite par les principaux des Tribus de Ruben et de Lévi, qui ne pouvaient voir sans jalousie, qu'Aaron et Moïse possédassent seuls les premières dignités de la R… |
| 0199 | verses[6].french | …vais dire : Que chacun prenne son Encensier, vous Coré, et tous vos adhérents. | …vais dire : Que chacun prenne son Encensoir, vous Coré, et tous vos adhérents. |
| 0203 | verses[26].french | … peur que vous ne soyez enveloppés dans la peine de leurs péchés. | … peur que vous ne soyez enveloppés dans _la peine de_ leurs péchés. |
| 0213 | commentary[3].french_commentary | … que nul autre ne s'y présente : les Laïcs auront soin | … que nul autre ne s'y présente : les Laïques auront soin |
| 0214 | commentary[2].french_commentary | … fonctions, et d'empêcher que ni les laïcs, ni les profanes, ni les personnes sou… | … fonctions, et d'empêcher que ni les laïques, ni les profanes, ni les personnes sou… |
| 0215 | commentary[1].french_commentary | …es anciens temps, les Princes et les Magostrats portaient tous les sceptre. | …es anciens temps, les Princes et les Magistrats portaient tous les sceptre. |
| 0219 | verses[17].french | …hèvre ; parce qu'ils sont sanctifiés et sacrés au Seigneur. Vous en répandrez se… | …hèvre ; parce qu'ils sont sanctifiés et consacrés au Seigneur. Vous en répandrez se… |
| 0221 | commentary[1].french_commentary | …rs premiers maîtres dans l'année Sabbatical. Les champs et les maisons que les particuliers avaient voués au Seigneur par l'anathème, demeuraient aux Prêtres en propriété. Ils pouvaient les vendre comme des choses qui étaient à eux, en observant ce qui est marqué dans le Lévitique, ^{(a)} pour les années Sabbatical et du Jubilé. Jérémie, et Saint Barnabé… | …rs premiers maîtres dans l'année Sabbatique. Les champs et les maisons que les particuliers avaient voués au Seigneur par l'anathème, demeuraient aux Prêtres en propriété. Ils pouvaient les vendre comme des choses qui étaient à eux, en observant ce qui est marqué dans le Lévitique, ^{(a)} pour les années Sabbatiques et du Jubilé. Jérémie, et Saint Barnabé… |
| 0231 | commentary[3].french_translation | Le vase qui n'aura point de couvercle, ou qui n… | Le vaisseau qui n'aura point de couvercle, ou qui n… |
| 0231 | verses[15].french | Le vase qui n'aura point de couvercle, ou qui n… | Le vaisseau qui n'aura point de couvercle, ou qui n… |
| 0232 | verses[17].french | … vive par-dessus ces cendres, dans un vase ; | … vive par-dessus ces cendres, dans un vaisseau ; |
| 0235 | commentary[1].french_commentary | …i s'était trouvé dans la maison, qui durait sept jours. Les autres souillures qui … | …i s'était trouvé dans la maison, qui durât sept jours. Les autres souillures qui … |
| 0247 | commentary[1].french_commentary | …^{(a)} et le Chaldéen : _Parce que vous vous irrité ma bouche ;_ ou, Parce que vous … | …^{(a)} et le Chaldéen : _Parce que vous avez irrité ma bouche ;_ ou, Parce que vous … |
| 0252 | commentary[2].french_commentary | …ouleurs ardentes, meurtrissures, plaies sanguineuses, résolution des membres, vomisseme… | …ouleurs ardentes, meurtrissures, plaies fangeuses, résolution des membres, vomisseme… |
| 0264 | verses[19].french | De Matthana Nahaliel ; de NahalieI à Bamoth. | De Matthana à Nahaliel ; de Nahaliel à Bamoth. |
| 0269 | commentary[1].french_commentary | …ortie de la ville de Sihon ; elle a consommé jusqu'au pays de Moab, et les Seigneu… | …ortie de la ville de Sihon ; elle a consumé jusqu'au pays de Moab, et les Seigneu… |
| 0299 | commentary[1].french_commentary | leur découvriraient dans le temps, ce qu'ils auront à fai… | leur découvriront dans le temps, ce qu'ils auront à fai… |
| 0299 | commentary[2].french_commentary | …te : ^{(c)} _il se lèvera comme un Lion, (d'un âge parfait et dans sa force) et il se dressera comme un Lionceau, et … | …te : ^{(c)} _il se lèvera comme un Lion,_ (d'un âge parfait et dans sa force) _et il se dressera comme un Lionceau, et … |
| 0302 | commentary[3].french_commentary | …té est comparée à l'eau qui coule d'un seau. Israël sera un peuple fécond, dont … | …té est comparée à l'eau qui coule d'un sceau. Israël sera un peuple fécond, dont … |
| 0302 | commentary[3].french_translation | L'eau coulera toujours de son seau, et s'augmentera comme de grandes ea… | L'eau coulera toujours de son sceau, et s'augmentera comme de grandes ea… |
| 0303 | commentary[2].french_commentary | …g, qu'on explique assez souvent de l'Antichrist. Saint Ambroise li- | …g, qu'on explique assez souvent de l'Antéchrist. Saint Ambroise li- |
| 0306 | commentary[2].french_commentary | …Je le verrai ce grand Roi, mais non pas bientôt._ Je le verrai, non pas par mes propres yeux, mais par les yeux de mes descendants. Ce qui fut exécuté à la lettre, quand les Mages vinrent adorer Jésus-Christ attirés par la vue de l'Étoile, que Balaam prédit ci-après. Quelques nouveaux Rabbins le rapportent à David, qui était une figure du Messie. On peut aussi traduire l'Hébreu de cette sorte : Je verrai ces choses que je vous ai prédites, ou, je les vois déjà ; mais dans un grand éloignement. Je vois votre ruine, et la perte de votre pays ; mais elle n'arrivera pas bientôt. Les Septante : _Je lui ferai voir, mais non pas à présent ; je le rendrai heureux, mais non pas bientôt._ J'exécuterai toutes ces promesses que je fais en faveur d'Israël, mais non pas à présent ; je le comblerai de biens, mais non pas bientôt. Ce ne fut qu'au temps du Messie, qu… | …Je le verrai ce grand Roi, mais non pas sitôt._ Je le verrai, non pas par mes propres yeux, mais par les yeux de mes descendants. Ce qui fut exécuté à la lettre, quand les Mages vinrent adorer Jésus-Christ attirés par la vue de l'Étoile, que Balaam prédit ci-après. Quelques nouveaux Rabbins le rapportent à David, qui était une figure du Messie. On peut aussi traduire l'Hébreu de cette sorte : Je verrai ces choses que je vous ai prédites, ou, je les vois déjà ; mais dans un grand éloignement. Je vois votre ruine, et la perte de votre pays ; mais elle n'arrivera pas sitôt. Les Septante : _Je lui ferai voir, mais non pas à présent ; je le rendrai heureux, mais non pas sitôt._ J'exécuterai toutes ces promesses que je fais en faveur d'Israël, mais non pas à présent ; je le comblerai de biens, mais non pas sitôt. Ce ne fut qu'au temps du Messie, qu… |
| 0306 | commentary[2].french_translation | Je le verrai, mais non pas bientôt. | Je le verrai, mais non pas sitôt. |
| 0313 | commentary[3].french_commentary | …re destruction n'arrivera que sous l'Antichrist, et à la fin du monde. Grotius so… | …re destruction n'arrivera que sous l'Antéchrist, et à la fin du monde. Grotius so… |
| 0325 | commentary[1].french_commentary | …, ^{(a)} quoiqu'il paraisse qu'il y en ait un plus grand nombre dans cette Tribu… | …, ^{(a)} quoiqu'il paraisse qu'il y en avait un plus grand nombre dans cette Tribu… |
| 0326 | commentary[3].french_commentary | …Voici l'Hébreu à la lettre : Le feu consomma les deux cents cinquante hommes ; ^{(… | …Voici l'Hébreu à la lettre : Le feu consuma les deux cents cinquante hommes ; ^{(… |
| 0344 | verses[6].french | …ntagne de Sinaï, comme un sacrifice consommé par le feu, et d'une odeur très agréa… | …ntagne de Sinaï, comme un sacrifice consumé par le feu, et d'une odeur très agréa… |
| 0355 | footnotes[(a)].text | Ἐξόδιον ἴσου ὑμῖν. Samarit. πλάσμας θαχλίσμας. Professio retentionis. | Ἐξόδιον ἔσται ὑμῖν. Le Samaritain : πελάσας ἐπισχέσεως. Profectio retentionis. |
| 0365 | commentary[2].french_commentary | C'étaient des Princes des Villes principales des Madianites, qui étaient absolus chacun dans sa cité, comme les petits Rois qu'on voit dans la Terre de Canaan sous Josué. Quelques-uns ^{(b)} soutiennent que c'étaient des Princes soumis au Roi de Madian, c… | C'était des Princes des Villes principales des Madianites, qui étaient absolus chacun dans sa cité, comme les petits Rois qu'on voit dans la Terre de Canaan sous Josué. Quelques-uns ^{(b)} soutiennent que c'était des Princes soumis au Roi de Madian, c… |
| 0372 | commentary[1].french_commentary | …avait prises_, après ce qu'on avait consommé dans la guerre, et ce que les douze m… | …avait prises_, après ce qu'on avait consumé dans la guerre, et ce que les douze m… |
| 0374 | commentary[4].french_commentary | …a main droite, dans l'Ecclésiastique 21:24. Plusieurs entendent l'Hébreu _hagil_,… | …a main droite, dans l'Ecclésiastique 21:14. Plusieurs entendent l'Hébreu _hagil_,… |
| 0387 | commentary[1].french_commentary | … la Tribu de Juda, il en eut Segub, qui suivit la Tribu de Manassé, d'où il tira… | … la Tribu de Juda, il en eut Segub, qui fut père de Jaïr : celui-ci suivit la Tribu de Manassé, d'où il tira… |
| 0389 | commentary[5].french_commentary | est nommé désert de Sur, dans l'Exode 15:22. | est nommé désert de _Sur_, dans l'Exode 15:22. |
| 0400 | footnotes[(b)].text | שכים | שיכים |
| 0402 | commentary[1].french_commentary | …crabatène prenait son nom de la ville d'Acrabim. Il y a encore une autre Acrabatène dan… | …crabatène prenait son nom de la ville d'_Acrabim_. Il y a encore une autre Acrabatène dan… |
| 0405 | commentary[2].french_commentary | …mèse, aussi bien que le nom ; car entre _Emath_ et _Emas_, la différence n'est nullement considér… | …mèse, aussi bien que le nom ; car entre Emath et Emas, la différence n'est nullement considér… |
| 0406 | commentary[5].french_commentary | La Terre promesse était bornée de ce côté-là par une li… | La Terre promise était bornée de ce côté-là par une li… |
| 0409 | verses[1].french | Le Seigneur dit encore ce à Moïse dans les plaines de Moab, le lon… | Le Seigneur dit encore à Moïse dans les plaines de Moab, le lon… |
| 0410 | commentary[1].french_translation | Leurs faubourgs s'étendront au dehors des mu… | Ces faubourgs s'étendront au dehors des mu… |
| 0425 | commentary[2].french_commentary | …ermettre, que dans cette rencontre on agisse contre la Loi. On sait que le nom de fi… | …ermettre, que dans cette rencontre on agît contre la Loi. On sait que le nom de fi… |

## 24e810cef Correct Numbers' text against the Vienna copy, first pass

116 fields.

| page | field | before | after |
|---|---|---|---|
| 0042 | commentary[1].french_commentary | lites avant l'érection du Tabernacle, s'est fait avec autant d'ordre et d'exactitu… | lites avant l'érection du Tabernacle, se soit fait avec autant d'ordre et d'exactitu… |
| 0043 | verses[6].french | …a Tribu de Siméon, Salamiel fils de Suriaddai. | …a Tribu de Siméon, Salamiel fils de Surisaddaï. |
| 0051 | verses[12].french | … leur Prince est Salathiel, fils de Suriaddai. | … leur Prince est Salathiel, fils de Surisaddaï. |
| 0055 | commentary[2].french_commentary | …rent revêtus de l'honneur du Sacerdoce'employés à des emplois plus relevés et pl… | …rent revêtus de l'honneur du Sacerdoce'et employés à des emplois plus relevés et pl… |
| 0059 | verses[13].latin | … in Israel, ab homine usque ad pecus, mea sunt : ego Dominus. | … in Israel, ab homine usque ad pecus, mei sunt : ego Dominus. |
| 0059 | verses[19].french | Les fils de Caath sont, Amram, Jefaar, Hébron, et Oziel. | Les fils de Caath sont, Amram, Jesaar, Hébron, et Oziel. |
| 0060 | commentary[2].french_commentary | …r on voit par la suite, que les fils de Kaath enveloppaient les Tables, et le Cha… | …r on voit par la suite, que les fils de Caath enveloppaient les Tables, et le Cha… |
| 0061 | commentary[2].french_commentary | …tels étaient sous la charge des fils de Kaath ; aussi l'Hébreu, ^{(b)} le Chaldée… | …tels étaient sous la charge des fils de Caath ; aussi l'Hébreu, ^{(b)} le Chaldée… |
| 0061 | commentary[2].french_translation | Tout ce qui sert de ministère de l'Autel. | Tout ce qui sert au ministère de l'Autel. |
| 0061 | verses[27].french | … Jesaarites, des Hebronites, des Ozielitas : voilà les familles des Caathites, ch… | … Jesaarites, des Hebronites, des Ozielites : voilà les familles des Caathites, ch… |
| 0063 | verses[36].latin | …abernaculi, et vectes, et columnæ ac basis earum, et omnia quæ ad cultum hujuscem… | …abernaculi, et vectes, et columnæ ac bases earum, et omnia quæ ad cultum hujuscem… |
| 0072 | commentary[1].french_commentary | …ile était de couleur de pourpre, _Involvunt illud purpureo vestimento_. Mais si c… | …ile était de couleur de pourpre, _Involvent illud purpureo vestimento_. Mais si c… |
| 0073 | verses[16].latin | …Aaron sacerdotis, ad cujus curam pertinebit oleum ad concinnandas lucernas, et com… | …Aaron sacerdotis, ad cujus curam pertinet oleum ad concinnandas lucernas, et com… |
| 0075 | commentary[2].french_commentary | … qu'on devait leur compter, leur donner un Inventaire, ce que chacun devait porter… | … qu'on devait leur compter, leur donner par Inventaire, ce que chacun devait porter… |
| 0080 | commentary[1].french_commentary | …ritiers, la restitution se fait à Dieu. Et si celui qui est offensé, ou qui a souffert le dommage, est mort avant la réconciliation avec celui qui lui a fa… | …ritiers, la restitution se fait à Dieu. Que si celui qui est offensé, ou qui a souffert le dommage, est mort avant sa réconciliation avec celui qui lui a fa… |
| 0081 | commentary[1].french_commentary | …écouvrir l'innocence, ou le crime de celui qui était soupçonnée. Voici plusieurs d… | …écouvrir l'innocence, ou le crime de celle qui était soupçonnée. Voici plusieurs d… |
| 0084 | commentary[1].french_commentary | …e Dieu sur un parchemin, l'obligeait à de jurer avec serment, si elle n'avait point violé la foi conjugale ; et ajoutait cette imprécation : Que si elle l'avait violée, et que son serment fût faux, sa cuisse droite se démît à l'heure même ; que son ventre se crevât, et qu'elle mourût ainsi misérablement. Que si au contraire elle était injustement soupçonnée, il plût à Dieu de lui donner un fils au bout de dix mois. Après cela le Prêtre trempait dans l'eau le parchemin, sur lequel il avait écrit le nom de Dieu, jusqu'à ce que ce nom y fût entièrement dissous et dilayé : il mêlait dans l'eau de la poussière du pavé du Tabernacle ; et faisait avaler ce breuvage à cette femme. L'effet suivait bientôt après : et ou elle devenait mère d'un fils, ou elle mourut avec infamie, de la manière que nous l… | …e Dieu sur un parchemin, l'obligeait à déclarer avec serment, si elle n'avait point violé la foi conjugale ; et ajoutait cette imprécation : Que si elle l'avait violée, et que son serment fût faux, sa cuisse droite se démît à l'heure même ; que son ventre se crevât, et qu'elle mourût ainsi misérablement. Que si au contraire elle était injustement soupçonnée, il plût à Dieu de lui donner un fils au bout de dix mois. Après cela le Prêtre trempait dans l'eau le parchemin, sur lequel il avait écrit le nom de Dieu, jusqu'à ce que ce nom y fût entièrement dissous et dilayé : il mêlait dans l'eau de la poussière du pavé du Tabernacle ; et faisait avaler ce breuvage à cette femme. L'effet suivait bientôt après : et ou elle devenait mère d'un fils, ou elle mourait avec infamie, de la manière que nous l… |
| 0086 | commentary[4].french_commentary | …ssait ensuite l'écriture ; ou qu'on la diluait dans l'eau. Mais il n'est nullement … | …ssait ensuite l'écriture ; ou qu'on la délayait dans l'eau. Mais il n'est nullement … |
| 0089 | commentary[1].french_commentary | …re de ce prétexte, en disant qu'elle ne sait point d'injure à son mari, qu'elle l… | …re de ce prétexte, en disant qu'elle ne fait point d'injure à son mari, qu'elle l… |
| 0091 | commentary[1].french_commentary | …l faudrait, disent leurs maîtres, qu'il le transportât à Jérusalem, et qu'il y de… | …l faudrait, disent leurs maîtres, qu'il se transportât à Jérusalem, et qu'il y de… |
| 0092 | commentary[1].french_commentary | …nes en usaient souvent de même ; ils vouænt leurs cheveux à quelques-uns de leurs… | …nes en usaient souvent de même ; ils vouaient leurs cheveux à quelques-uns de leurs… |
| 0093 | commentary[1].french_commentary | …: _Proprium autem inter liquores vino accssere, aut in acetum verti_, dit Pline. ^{(h)} On sait aussi que de tous les vins artificiels, il n'y avait que le vin ordinaire, qu'on mêlait avec de l'eau, pour le boire. Parmi le… | …: _Proprium autem inter liquores vino acescere, aut in acetum verti_, dit Pline. ^{(h)} On sait aussi que de tous les vins artificiels, il n'y avait que le vin ordinaire, qu'on mêlât avec de l'eau, pour le boire. Parmi le… |
| 0095 | commentary[2].french_commentary | … moût cuit : c'est ce qu'ils appellent _Rachmas_, nom qui a assez de rapport à l'… | … moût cuit : c'est ce qu'ils appellent _Pachmas_, nom qui a assez de rapport à l'… |
| 0095 | commentary[3].french_commentary | …orum folliculis in dolia conjiciuntur ; coque aqua additur, ea vocatur lora, quod… | …orum folliculis in dolia conjiciuntur ; eoque aqua additur, ea vocatur lora, quod… |
| 0097 | commentary[2].french_commentary | …; il devait recommencer la cérémonie de la Consécration, se faire raser sur le champ, et encore au bout de sept jours ; afin, dit Théodoret, ^{(a)} que le poil qui a échappé au ciseau la première fois, soit coupé à la seconde. Mais quelques habiles Interprètes ^{(b)} donnent un autre sens à l'Hébreu : ^{(c)} _Si tant d'un coup quelqu'un vient à mourir sub… | …; il devait recommencer la cérémonie de sa Consécration, se faire raser sur le champ, et encore au bout de sept jours ; afin, dit Théodoret, ^{(a)} que le poil qui a échappé au ciseau la première fois, soit coupé à la seconde. Mais quelques habiles Interprètes ^{(b)} donnent un autre sens à l'Hébreu : ^{(c)} _Si tout d'un coup quelqu'un vient à mourir sub… |
| 0098 | commentary[1].french_commentary | …u : mais si, par un cas imprévu, il mourût quelqu'un en sa présence, il en demeur… | …u : mais si, par un cas imprévu, il mourait quelqu'un en sa présence, il en demeur… |
| 0103 | verses[5].latin | …viant in ministerio tabernaculi, et tradas ea Levitis juxta ordinem ministerii su… | …viant in ministerio tabernaculi, et trades ea Levitis juxta ordinem ministerii su… |
| 0106 | verses[36].french | Le cinquième jour, Salamiel fils de Suriaddai, Prince des enfants de Siméon, | Le cinquième jour, Salamiel fils de Surisaddaï, Prince des enfants de Siméon, |
| 0107 | verses[41].french | … fut l'offrande de Salamiel fils de Suriaddai. | … fut l'offrande de Salamiel fils de Surisaddaï. |
| 0111 | verses[7].french | …n : et ils raseront tout le poil de leurs corps. Et après qu'ils auront lavé leur… | …n : et ils raseront tout le poil de leur corps. Et après qu'ils auront lavé leur… |
| 0116 | commentary[1].french_translation | Ils feront les serviteurs de leurs frères. | Ils seront les serviteurs de leurs frères. |
| 0120 | commentary[1].french_commentary | …urs avancent qu'Ézéchias fit intercaler spécialement un second mois de Nisan après le premier, pour ne pas contrevenir à la Loi, qui voulait qu'on célébrât la Pâque au mois de Nisan, et pour faire que cette seconde Pâque passât pour la première. C'est de cette intercalation extraordinaire, qu'ils croient qu'il fut puni de Dieu, qui permit qu'il montrât les trésors aux Ambassadeurs du Roi de Babylone ; ^{(b)} ce qui le mit à deux doigts de la perte. Mais il vaut mieux abandonner t… | …urs avancent qu'Ézéchias fit intercaler extraordinairement un second mois de Nisan après le premier, pour ne pas contrevenir à la Loi, qui voulait qu'on célébrât la Pâque au mois de Nisan, et pour faire que cette seconde Pâque passât pour la première. C'est de cette intercalation extraordinaire, qu'ils croient qu'il fut puni de Dieu, qui permit qu'il montrât ses trésors aux Ambassadeurs du Roi de Babylone ; ^{(b)} ce qui le mit à deux doigts de sa perte. Mais il vaut mieux abandonner t… |
| 0121 | commentary[2].french_commentary | …ouveau chapitre, qui finirait au verset 19 du chapitre suivant. La colonne de nuée couvrait ordinairement le Tabernacle de l'Alliance, ^{(a)} en sorte que la base était sur le Tabernacle, dont la … | …ouveau chapitre, qui finirait au verset 29 du chapitre suivant. La colonne de nuée couvrait ordinairement le Tabernacle de l'Alliance, ^{(a)} en sorte que sa base était sur le Tabernacle, dont la … |
| 0122 | commentary[2].french_commentary | … nombre … ils campaient, et ils décampait suivant les ordres (selon la bouche) d… | … nombre … ils campaient, et ils décampaient suivant les ordres (selon la bouche) d… |
| 0122 | verses[21].latin | …ulo tabernaculum reliquisset, proficiscentur : et, si post diem et noctem recess… | …ulo tabernaculum reliquisset, proficiscebantur : et, si post diem et noctem recess… |
| 0123 | commentary[1].french_commentary | …u Seigneur._ Il faut suppléer au verset 10 le verbe, _ils décampaient_, que la suite du discours demande nécessairement. Le Paraphraste Jonathan fixe le nombre de ces jours à une semaine ; d'autres mettent simplement un nombre de jours ; et d'autres enfin soutiennent que cette expression, ^{(a)} _des jours de nombre_, est équivalente à celle-ci, _des jours nombreux_, plusieurs jours. Louis de Dieu appuie ce dernier sentiment : il soutient qu'il faut entendre ici, un an entier, et qu'il faut traduire, _annus in numero_, un an complet, un an avec toutes ses parties. Il remarque qu'au verset 22 de ce chapitre, l'Hébreu,^{(b)} _jamim_, qu'on veut traduire ici par, des jours, signifie sûrement, un an. Il ajoute que dans les passages de la Genèse, et des Prophètes qu'on a cités, l'antécédent a la force de régime : ce qu'il prétend ne se pas rencontrer ici. Mais je ne sais si l'on trouvera les raisons meilleures, que celles que no… | …u Seigneur._ Il faut suppléer au verset 20 le verbe, _ils décampaient_, que la suite du discours demande nécessairement. Le Paraphraste Jonathan fixe le nombre de ces jours à une semaine ; d'autres mettent simplement un nombre de jours ; et d'autres enfin soutiennent que cette expression, ^{(a)} _des jours de nombre_, est équivalente à celle-ci, _des jours nombreux_, plusieurs jours. Louis de Dieu appuie ce dernier sentiment : il soutient qu'il faut entendre ici, un an entier, et qu'il faut traduire, _annus in numero_, un an complet, un an avec toutes ses parties. Il remarque qu'au verset 22 de ce chapitre, l'Hébreu,^{(b)} _jamim_, qu'on veut traduire ici par, des jours, signifie sûrement, un an. Il ajoute que dans les passages de la Genèse, et des Prophètes qu'on a cités, l'antécédent a la force de régime : ce qu'il prétend ne se pas rencontrer ici. Mais je ne sais si l'on trouvera ses raisons meilleures, que celles que no… |
| 0123 | verses[22].latin | … Israel in eodem loco, et non proficiscentur : statim autem ut recessisset, move… | … Israel in eodem loco, et non proficiscebantur : statim autem ut recessisset, move… |
| 0125 | commentary[2].french_commentary | …: verset 4. _Si semel clangueris, veniens ad te Principes._ L'Hébreu : ^{(d)} Si … | …: verset 4. _Si semel clangueris, venient ad te Principes._ L'Hébreu : ^{(d)} Si … |
| 0127 | commentary[1].french_commentary | …nts de l'Armée du Seigneur, se font par les ordres, et sont annoncés par ses Offi… | …nts de l'Armée du Seigneur, se font par ses ordres, et sont annoncés par ses Offi… |
| 0129 | verses[19].french | Samaliel, fils de Suriaddai, était le Prince de la Tribu des enfant… | Samaliel, fils de Surisaddaï, était le Prince de la Tribu des enfant… |
| 0132 | verses[33].latin | …o de Monte Domini viam trium dierum, arcæque foederis Domini præcedebat eos, per … | …o de Monte Domini viam trium dierum, arcaque foederis Domini præcedebat eos, per … |
| 0135 | verses[4].latin | …unctis sibi pariter filiis Israel, et ais : Quis dabit nobis ad vescendum carnes … | …unctis sibi pariter filiis Israel, et ait : Quis dabit nobis ad vescendum carnes … |
| 0140 | verses[12].french | …z-les dans le pays que j'ai promis avec ferment à leurs pères ? | …z-les dans le pays que j'ai promis avec serment à leurs pères ? |
| 0142 | commentary[2].french_commentary | …e diminution après ce partage : _Ut et ipsi haberent quantum Deus vellet, non ut i… | …e diminution après ce partage : _Ut et isti haberent quantum Deus vellet, non ut i… |
| 0143 | commentary[1].french_commentary | …prit que vous avez_, marque assez bien, félon la remarque du même Père, que ce Lég… | …prit que vous avez_, marque assez bien, selon la remarque du même Père, que ce Lég… |
| 0146 | commentary[2].french_commentary | …eut Eldad et Medad. Tout cela est aussi assuré, que ce qu'ils disent encore sur … | …eut Eldad et Medad. Tout cela est aussi peu assuré, que ce qu'ils disent encore sur … |
| 0147 | verses[29].latin | At ille : Quid, inquis, æmularis pro me ? quis tribuat ut omni… | At ille : Quid, inquit, æmularis pro me ? quis tribuat ut omni… |
| 0148 | commentary[1].french_commentary | … on sait que les noms des vents, qui ne font pas directement opposés, se confonde… | … on sait que les noms des vents, qui ne sont pas directement opposés, se confonde… |
| 0149 | commentary[2].french_commentary | … sens ; il est certain que l'Hébreu, _chomor_, qui est composé des mêmes lettres … | … sens ; il est certain que l'Hébreu, _chamor_, qui est composé des mêmes lettres … |
| 0151 | commentary[1].french_commentary | …ébore, les cailles qui s'en nourrissent font une dangereuse nourriture : ^{(d)} o… | …ébore, les cailles qui s'en nourrissent sont une dangereuse nourriture : ^{(d)} o… |
| 0152 | commentary[1].french_commentary | …uses suites ; que les autres Israélites le croiraient permis, ce qu'ils voyaient … | …uses suites ; que les autres Israélites se croiraient permis, ce qu'ils voyaient … |
| 0153 | commentary[1].french_commentary | …s, qu'ils trouvassent que Moïse s'arrogeât trop d'autorité sur le peuple. | …s, qu'ils trouvassent que Moïse s'arrogeait trop d'autorité sur le peuple. |
| 0156 | commentary[1].french_commentary | …œur, contre Moïse, n'est-il pas puni de la faute, tandis que Marie est frappée d'… | …œur, contre Moïse, n'est-il pas puni de sa faute, tandis que Marie est frappée d'… |
| 0161 | commentary[1].french_commentary | …de Dieu, sous la conduite de Josué. Ils disent ici : _Moïse avait appelé Osée, Jo… | …de Dieu, sous la conduite de Josué. Ils lisent ici : _Moïse avait appelé Osée, Jo… |
| 0163 | commentary[1].french_commentary | …. Après que le cep de la vigne a poussé les premiers raisins, au commencement du … | …. Après que le cep de la vigne a poussé ses premiers raisins, au commencement du … |
| 0167 | commentary[2].french_commentary | … l'Hébreu. On a vu ci-devant au verset 21 que les envoyés des Israélites parcouru… | … l'Hébreu. On a vu ci-devant au verset 22 que les envoyés des Israélites parcouru… |
| 0175 | commentary[3].french_commentary | …uirai à un petit nombre. Ces menaces ne font point un effet de la colère de Dieu … | …uirai à un petit nombre. Ces menaces ne sont point un effet de la colère de Dieu … |
| 0177 | commentary[3].french_commentary | …ces de la ville. ^{(e)} Quelques-uns s'arrachent assez inutilement à montrer dix o… | …ces de la ville. ^{(e)} Quelques-uns s'attachent assez inutilement à montrer dix o… |
| 0187 | commentary[1].french_commentary | …gé à l'observation de ce précepte, dans la rigueur, que dans la terre promise ; m… | …gé à l'observation de ce précepte, dans sa rigueur, que dans la terre promise ; m… |
| 0191 | verses[28].french | …et il obtiendra le pardon pour elle, et la faute lui sera remise. | …et il obtiendra le pardon pour elle, et sa faute lui sera remise. |
| 0193 | commentary[2].french_commentary | …t : ^{(a)} _Qu'ils fassent des franges (Tzizit) sur les ailes de leurs habits, da… | …t : ^{(a)} _Qu'ils fassent des franges (zizit) sur les ailes de leurs habits, da… |
| 0196 | commentary[2].french_commentary | …Moïse._ Ils vinrent se présenter tumultueusement devant lui. On ne sait ni le temps… | …Moïse._ Ils vinrent se présenter tumultuairement devant lui. On ne sait ni le temps… |
| 0198 | commentary[1].french_commentary | …putation, sans distinction : ^{(c)} _Sino nomine plebem_. ^{(d)} Les Septante : ^… | …putation, sans distinction : ^{(c)} _Sine nomine plebem_. ^{(d)} Les Septante : ^… |
| 0206 | commentary[2].french_commentary | …te : _Dispersez ce feu._ Le terme, _Sérab_, peut marquer, _dispersez, et étranger._ Les Septante ^{(b)} semblent avoir lu deux fois, _sera_ ; ^{(c)} ils traduisent : _Ôtez les encensoirs d'airain du milieu de ces corps brûlés, et semez là ce feu étranger, etc._ Moïse appelle le feu qui avait brûlé ces deux cent cinquante hommes, un feu étranger, parce qu'il était différent de celui qui brûlait sur l'autel des holocaustes. Il dit de plus, que leurs _encensoirs sont sanctifiés_, c'est-à-dire, qu'on ne doit plus les employer à des usages communs et ordinaires, parce qu'ils ont été remplis d'un feu sacré, et d'un encens pour le Seigneur ; et quoi que cet encens n'ait pas été agréé de Dieu, le premier dessein qu'on avait eu de le lui offrir, suffisait pour séparer les encensoirs de tout usage profane ; et de plus, ils avaient été sanctifiés par la vengeance que Dieu avait tirée de l'attentat des séditieux, et ils acquirent une nouvelle sainteté par l'ordre qu… | …te : _Dispersez ce feu._ Le terme, _Sérah_, peut marquer, _dispersez, et étranger._ Les Septante ^{(b)} semblent avoir lu deux fois, _sera_ ; ^{(c)} ils traduisent : _Ôtez les encensoirs d'airain du milieu de ces corps brûlés, et semez là ce feu étranger, etc._ Moïse appelle le feu qui avait brûlé ces deux cent cinquante hommes, un feu étranger, parce qu'il était différent de celui qui brûlait sur l'autel des holocaustes. Il dit de plus, que leurs _encensoirs sont sanctifiés_, c'est-à-dire, qu'on ne doit plus les employer à des usages communs et ordinaires, parce qu'ils ont été remplis d'un feu sacré, et d'un encens pour le Seigneur ; et quoi que cet encens n'ait pas été agréé de Dieu, le premier dessein qu'on avait eu de le lui offrir, suffisait pour séparer les encensoirs de tout usage profane ; et de plus, ils avaient été sanctifiés par la vengeance que Dieu avait tirée de l'attentat des séditieux, et ils acquéraient une nouvelle sainteté par l'ordre qu… |
| 0212 | commentary[1].french_commentary | …tat croit que la verge d'Aaron conserva la verdeur, ses feuilles et ses fruits tout le temps qu'elle fut gardée dans l'Arche. Et Saint Ambroise ^{(b)} semble avoir eu la même pensée, lorsqu'il dit, que cette verge signifie que la grâce du Sacerdoce ne se flétrit jamais, et que dans une profonde humilité, il conserve la fleur de l'autorité arrachée à son ministère. Il dit ailleurs, … | …tat croit que la verge d'Aaron conserva sa verdeur, ses feuilles et ses fruits tout le temps qu'elle fut gardée dans l'Arche. Et Saint Ambroise ^{(b)} semble avoir eu la même pensée, lorsqu'il dit, que cette verge signifie que la grâce du Sacerdoce ne se flétrit jamais, et que dans une profonde humilité, il conserve la fleur de l'autorité attachée à son ministère. Il dit ailleurs, … |
| 0220 | commentary[2].french_commentary | …liance de sel. L'Écriture dit, dans les Chroniques, ^{(b)} que Dieu a donné le Royaume à… | …liance de sel. L'Écriture dit, dans les Paralipomènes, ^{(b)} que Dieu a donné le Royaume à… |
| 0221 | commentary[1].french_commentary | …bsistance et à leur entretien, par les dîmes, les prémices, et les autres offrand… | …bsistance et à leur entretien, par les décimes, les prémices, et les autres offrand… |
| 0222 | verses[21].latin | …iis autem Levi dedi omnes decimas Israël in possessionem, pro ministerio quo ser… | …iis autem Levi dedi omnes decimas Israëlis in possessionem, pro ministerio quo ser… |
| 0227 | commentary[1].french_commentary | …s une fois l'année. Les Rabbins ^{(b)} nous soutiennent, qu'on n'en brûla qu'une… | …s une fois l'année. Les Rabbins ^{(b)} néanmoins nous soutiennent, qu'on n'en brûla qu'une… |
| 0231 | verses[14].french | …ici la loi pour un homme qui meurt dans la tente ; Tous ceux qui entrent dans sa … | …ici la loi pour un homme qui meurt dans sa tente ; Tous ceux qui entrent dans sa … |
| 0232 | commentary[1].french_commentary | …s : _Nunc mihi fumosos veteris proferre salernos_ _Consulis, et Chio solvere vincla cado._ D'autres prétendent que l'Hébreu signifie, Que tout vase qui n'aura point un couvercle adhérent, sera impur. En effet, le terme du Texte se met souvent, pour marquer les choses qui vont par paires, et qui sont liées l'une avec l'autre. On peut aussi l'expliquer d'un coffre qui se trouvera ouvert, et dont le couvercle ne lui sera pas attaché par un lien, comme c'était autrefois la coutume : car on ne fermait point les coffres, comme aujourd'hui, avec des ferrures et des clefs, on les liait d'une… | …s : _Nunc mihi fumosos veteris proferre falernos_ _Consulis, et Chio solvere vincla cado._ D'autres prétendent que l'Hébreu signifie, Que tout vase qui n'aura point un couvercle adhérent, sera impur. En effet, le terme du Texte se met souvent, pour marquer les choses qui vont par paires, et qui sont liées l'une avec l'autre. On peut aussi l'expliquer d'un coffre qui se trouvera ouvert, et dont le couvercle ne lui sera pas attaché par un lien, comme c'était autrefois la coutume : car on ne fermait point les coffres, comme aujourd'hui, avec des serrures et des clefs, on les liait d'une… |
| 0235 | commentary[1].french_commentary | …médiatement, ou qui s'était trouvé dans la maison, qui durât sept jours. Les autres souillures qui venaient de celles-là par communication, ne duraient que jusqu'au soir. On a déjà vu en passant, que le sacrifice de la Vache Rousse était une figure de la Passion de Jésus-Christ ; mais il faut ramener sous un seul point de vue ce que Saint Augustin^{(a)} et Théodoret^{(b)} nous y font distinguer. Cette _Vache rousse_ marque la chair du Sauveur, qui est tirée d'une substance terrestre ; cette hostie _est exempte de taches et d'imperfections_, pour marquer la sainteté et l'innocence infinie de Jésus-Christ. Son sexe marque l'infirmité de la chair dont il s'est revêtu ; la couleur rousse, figure la Passion. Cette victime _ne doit point … | …médiatement, ou qui s'était trouvé dans sa maison, qui durât sept jours. Les autres souillures qui venaient de celles-là par communication, ne duraient que jusqu'au soir. On a déjà vu en passant, que le sacrifice de la Vache Rousse était une figure de la Passion de Jésus-Christ ; mais il faut ramener sous un seul point de vue ce que Saint Augustin^{(a)} et Théodoret^{(b)} nous y font distinguer. Cette _Vache rousse_ marque la chair du Sauveur, qui est tirée d'une substance terrestre ; cette hostie _est exempte de taches et d'imperfections_, pour marquer la sainteté et l'innocence infinie de Jésus-Christ. Son sexe marque l'infirmité de la chair dont il s'est revêtu ; la couleur rousse, figure sa Passion. Cette victime _ne doit point … |
| 0237 | commentary[1].french_commentary | …onde, et en le mettant à couvert par la suite, des persécutions d'Hérode, dont Ph… | …onde, et en le mettant à couvert par la fuite, des persécutions d'Hérode, dont Ph… |
| 0238 | verses[6].french | …vive, afin qu'étant désaltérés, ils cessassent de murmurer. Alors la gloire du Seig… | …vive, afin qu'étant désaltérés, ils cessent de murmurer. Alors la gloire du Seig… |
| 0241 | commentary[1].french_commentary | …disant : _Pourrons-nous vous faire sortit de l eau de cette pierre ?_ Quelques-un… | …disant : _Pourrons-nous vous faire sortir de l eau de cette pierre ?_ Quelques-un… |
| 0244 | commentary[1].french_commentary | …utéronome. ^{(c)} _Circuivimus montem Sebir longo tempore_. Enfin on peut dire que les Iduméens refusèrent le passage aux Hébreux, mais qu'ils n'empêchèrent pas qu'ils n'achetaient des aliments dans leur pays. On dema… | …utéronome. ^{(c)} _Circuivimus montem Sehir longo tempore_. Enfin on peut dire que les Iduméens refusèrent le passage aux Hébreux, mais qu'ils n'empêchèrent pas qu'ils n'achetassent des aliments dans leur pays. On dema… |
| 0251 | commentary[1].french_commentary | …cessé de les poursuivre. Je pense que _Herma_ est le nom d'une Ville nommée Herma… | …cessé de les poursuivre. Je pense que _Horma_ est le nom d'une Ville nommée Herma… |
| 0253 | commentary[2].french_commentary | …aduire le Texte par :^{(f)} _Faites un Séraph, et mettez-le sur un étendard._ Met… | …aduire le Texte par :^{(f)} _Faites un Saraph, et mettez-le sur un étendard._ Met… |
| 0257 | commentary[1].french_commentary | …ays de Moab ; _In solitudine quæ respicis Moab contra Orientalem plagam_. Je pens… | …ays de Moab ; _In solitudine quæ respicit Moab contra Orientalem plagam_. Je pens… |
| 0261 | commentary[1].french_commentary | …duis : _Ils campèrent au torrent de Zared_, (et de là) _ils vinrent à Supha, et_ … | …duis : _Ils campèrent au torrent de Zare_, (et de là) _ils vinrent à Supha, et_ … |
| 0264 | commentary[3].french_commentary | …) _du Phasga, qui regarde du côté de Jeshimon_. La montagne de Phasga était entr… | …) _du Phasga, qui regarde du côté de Jeschimon_. La montagne de Phasga était entr… |
| 0265 | commentary[2].french_commentary | …t un désert différent de la ville de Cadémor, qui est autrement appelée _Jesson_ : et en effet, il faut de nécessité… | …t un désert différent de la ville de Cademot, qui est autrement appelée _Jetson_ : et en effet, il faut de nécessité… |
| 0271 | verses[32].latin | …explorarent Jazer : cujus ceperunt viculas, et possederunt habitatores ; | …explorarent Jazer : cujus ceperunt viculos, et possederunt habitatores ; |
| 0274 | commentary[3].french_commentary | …lerait par là que les Hébreux se disposaient à attaquer les Moabites, ^{(c)} ou d… | …lerait par là que les Hébreux se disposassent à attaquer les Moabites, ^{(c)} ou d… |
| 0277 | commentary[1].french_commentary | …lites, que malgré lui, et contre son ordre ordinaire. Saint Ambroise^{(b)} le compare … | …lites, que malgré lui, et contre son ordinaire. Saint Ambroise^{(b)} le compare … |
| 0289 | commentary[1].french_commentary | …ai mis dessus un veau et un bélier_. Ira-t-il dire au vrai Dieu, qu'il vient de d… | …ai mis dessus un veau et un bélier_. Irait-il dire au vrai Dieu, qu'il vient de d… |
| 0291 | commentary[2].french_commentary | …t solus._ Et Jérémie ^{(d)} décrivant une nation qui ne craint rien, dit qu'elle est tra… | …t solus._ Et Jérémie ^{(d)} décrivant un peuple qui ne craint rien, dit qu'elle est tra… |
| 0307 | commentary[2].french_commentary | …e ses filles. Le Texte Samaritain^{(e)} le peut traduire ainsi : _il percera les … | …e ses filles. Le Texte Samaritain^{(e)} se peut traduire ainsi : _il percera les … |
| 0320 | verses[13].latin | Et erit tam ipsi quam semini ejus post Etun Sacerdotii sempiternum, quia zelatus es… | Et erit tam ipsi quam semini ejus pactum Sacerdotii sempiternum, quia zelatus es… |
| 0321 | commentary[1].french_commentary | …ps d'Hérode, étaient de la race de Phinécès ; mais on n'a aucune preuve du contraire. On peut donc assurer que la promesse que Dieu fit à Phinécès, de lui donner le Sacerdoce, à lui et … | …ps d'Hérode, étaient de la race de Phinées ; mais on n'a aucune preuve du contraire. On peut donc assurer que la promesse que Dieu fit à Phinées, de lui donner le Sacerdoce, à lui et … |
| 0322 | commentary[1].french_commentary | … zèle_. ^{(c)} Par exemple, lorsque Mathias, père des Machabées, tua un Juif, qu… | … zèle_. ^{(c)} Par exemple, lorsque Mathatias, père des Machabées, tua un Juif, qu… |
| 0324 | commentary[2].french_commentary | … les faire reposer, selon les règles de la prudence. On ne donna point de terres … | … les faire reposer, selon les règles de sa prudence. On ne donna point de terres … |
| 0326 | commentary[3].french_commentary | …ent avec leur père ; non pour favoriser la révolte ; mais pour le porter par leurs prières, à quitter ce mauvais parti : tout d'un coup, la terre s'étant ouverte, et ayant englouti Coré, Dieu préserva ses enfants, les soutint en l'air, leur donna même l'esprit de prophétie, et leur inspira le Psaume 45. _Deus noster, refugium et virtus_, ou selon d'autres, le Psaume 41 qui a pour titre : _Intellectus filiis Core_. Mais toutes ces traditions, quelques anciennes qu'elles soient, doivent être… | …ent avec leur père ; non pour favoriser sa révolte ; mais pour le porter par leurs prières, à quitter ce mauvais parti : tout d'un coup, la terre s'étant ouverte, et ayant englouti Coré, Dieu préserva ses enfants, les soutint en l'air, leur donna même l'esprit de prophétie, et leur inspira le Psaume 45. _Deus noster, refugium et virtus_, ou selon d'autres, le Psaume 41 qui a pour titre : _Intellectus filiis Core_. Mais toutes ces traditions, quelque anciennes qu'elles soient, doivent être… |
| 0327 | commentary[4].latin_quote | JACHIN. | JACHIM. |
| 0328 | verses[21].french | … furent Hesron chef de la famille des Hefronites ; et Hamul chef de la famille de… | … furent Hesron chef de la famille des Hesronites ; et Hamul chef de la famille de… |
| 0333 | commentary[1].french_commentary | …gnait un terrain plus ou moins grand. Maïmas ^{(e)} croit qu'il n'y avait qu'une cr… | …gnait un terrain plus ou moins grand. Masius ^{(e)} croit qu'il n'y avait qu'une cr… |
| 0337 | verses[1].latin | …lii Manasse, qui fuit filius Joseph : quorum sunt nomina, Maala, et Noa, et Hegla… | …lii Manasse, qui fuit filius Joseph : quarum sunt nomina, Maala, et Noa, et Hegla… |
| 0339 | commentary[1].french_commentary | …ous donne la succession de notre père ; et nous ne sommes pas ses filles, qu'on do… | …ous donne la succession de notre père ; si nous ne sommes pas ses filles, qu'on do… |
| 0339 | verses[11].latin | Sin autem nec patruos habuerit, dabitis hereditatem his qui ei proximi sunt, eritque hoc fi… | Sin autem nec patruos habuerit, dabitur hæreditas his qui ei proximi sunt, eritque hoc fi… |
| 0353 | verses[14].french | …t à dire pour chacun des treize veaux ; et deux dixièmes pour un bélier, c'est à dire, chacun des deux béliers ; | …t à dire pour chacun des treize veaux ; deux dixièmes pour un bélier, c'est à dire, pour chacun des deux béliers ; |
| 0358 | verses[6].french | …son vœu aussitôt qu'il lui a été connu, les vœux et ses serments seront nuls, et … | …son vœu aussitôt qu'il lui a été connu, ses vœux et ses serments seront nuls, et … |
| 0360 | commentary[3].french_translation | …ûne, ou par d'autres sortes d'abstinence. | …ûne, ou par d'autres sortes d'abstinences. |
| 0360 | verses[14].french | …ûne, ou par d'autres sortes d'abstinence, il dépendra de la volonté de son mari,… | …ûne, ou par d'autres sortes d'abstinences, il dépendra de la volonté de son mari,… |
| 0361 | verses[15].latin | …ens vir, tacuerit, et in alteram diem differt sententiam : quidquid voverat atque pr… | …ens vir, tacuerit, et in alteram diem distulerit sententiam : quidquid voverat atque pr… |
| 0366 | commentary[1].french_commentary | …'il s'en échappa un grand nombre par la suite ; puisque sous les Juges, on voit l… | …'il s'en échappa un grand nombre par la fuite ; puisque sous les Juges, on voit l… |
| 0369 | commentary[2].french_commentary | …i était demeuré dans le camp. Après ce partage, ceux qui avaient été à cette gue… | …i était demeuré dans le camp. Après ce premier partage, ceux qui avaient été à cette gue… |
| 0370 | commentary[1].french_commentary | … ce qui avait appartenu au Roi vaincu ; la tente, ses esclaves, ses animaux, ses dépouilles : après quoi tout le reste du butin se partageait en deux parties égales, dont le Roi avait encore la moitié, et l'autre moitié était aux soldats. Cette dernière partie se distribuait également entre les soldats qui avaient combattu, et ceux qui étaient demeurés dans le camp, et à la garde du bagage. Voilà le sens qu'ils donnent à ces paroles de David : ^{(a)} _Celui qui aura combattu, et celui qui sera demeuré au bagage, auront la même part au butin, et ils partageront également_. _C'est ce qui s'est pratiqué depuis ce temps-là, et il s'en est fait ensuite une règle établie dans Israël, et comme une loi qui dure encore aujourd'hui_. Ils prétendent que dès le temps d'Abraham, on observait ces règles ; mais j'ai beaucoup de peine à me persuader, que le sens qu'ils donnent à cette ancienne Loi de David, soit son explication naturelle. On voit dans Homère ^{(b)} quelle était l'ancienne manière de partager les dépouilles chez les Grecs : Les soldats mettaient tout le butin en commun ; puis le Roi, ou le Général le partageaient également entre eux : en sorte que le chef avait toujours un lot plus gros que les autres, et une partie plus honorable du butin. _Lorsque nous aurons pris la ville de Troie_, dit Achille à Agamemnon, _vous n'aurez point une partie du butin pareille à la mienne : la vôtre sera beaucoup plus grosse, et je me retirerai dans mes vaisseaux, avec ma petite part_ : Et un peu plus haut : _Comment les Grecs vous donneront-ils quelque chose, pour vous dédommager de Chryséis, puisqu'à présent ils n'ont point de dépouilles prêtes à diviser, et qu'ayant partagé également celles des villes qu'ils ont prises, il n'est plus possible de les ramasser, pour en faire un nouveau partage_. Il est aisé de remarquer la même chose en cent endroits différents des Anciens : on assure même qu'on envoyait aux absents leur part du butin gagné sur l'ennemi. Ainsi on envoya à Philoctète, à Lemnos, sa part du butin qu'avaient fait Achille et Ajax. ^{(c)} On donnait aussi aux Dieux leur part des dépouilles. Numa avait fait une loi, que l'on offrirait à Jupiter Férétrien les premières dépouilles, à l'imitation de Romulus ; les secondes, à Mars ; et les troisièmes, à Quirinus. ^{(d)} Nous remarquons ici parmi les Hébreux la même discipline. L'Écriture s'exprime partout d'une manière qui fait juger que les princes divisaient également le butin entre leurs soldats. Pharaon ^{(e)} se flatte de partager le butin qu'on prendra sur les Hébreux, entre les soldats : _Dividam spolia, implebitur anima mea._ L'épouse de Sisera se console du | … ce qui avait appartenu au Roi vaincu ; sa tente, ses esclaves, ses animaux, ses dépouilles : après quoi tout le reste du butin se partageait en deux parties égales, dont le Roi avait encore la moitié, et l'autre moitié était aux soldats. Cette dernière partie se distribuait également entre les soldats qui avaient combattu, et ceux qui étaient demeurés dans le camp, et à la garde du bagage. Voilà le sens qu'ils donnent à ces paroles de David : ^{(a)} _Celui qui aura combattu, et celui qui sera demeuré au bagage, auront la même part au butin, et ils partageront également_. _C'est ce qui s'est pratiqué depuis ce temps-là, et il s'en est fait ensuite une règle établie dans Israël, et comme une loi qui dure encore aujourd'hui_. Ils prétendent que dès le temps d'Abraham, on observait ces règles ; mais j'ai beaucoup de peine à me persuader, que le sens qu'ils donnent à cette ancienne Loi de David, soit son explication naturelle. On voit dans Homère ^{(b)} quelle était l'ancienne manière de partager les dépouilles chez les Grecs : Les soldats mettaient tout le butin en commun ; puis le Roi, ou le Général le partageaient également entre eux : en sorte que le chef avait toujours un lot plus gros que les autres, et une partie plus honorable du butin. _Lorsque nous aurons pris la ville de Troie_, dit Achille à Agamemnon, _vous n'aurez point une partie du butin pareille à la mienne : la vôtre sera beaucoup plus grosse, et je me retirerai dans mes vaisseaux, avec ma petite part_ : Et un peu plus haut : _Comment les Grecs vous donneront-ils quelque chose, pour vous dédommager de Chryséis, puisqu'à présent ils n'ont point de dépouilles prêtes à diviser, et qu'ayant partagé également celles des villes qu'ils ont prises, il n'est plus possible de les ramasser, pour en faire un nouveau partage_. Il est aisé de remarquer la même chose en cent endroits différents des Anciens : on assure même qu'on envoyait aux absents leur part du butin gagné sur l'ennemi. Ainsi on envoya à Philoctète, à Lemnos, sa part du butin qu'avaient fait Achille et Ajax. ^{(c)} On donnait aussi aux Dieux leur part des dépouilles. Numa avait fait une loi, que l'on offrirait à Jupiter Phérétrius les premières dépouilles, à l'imitation de Romulus ; les secondes, à Mars ; et les troisièmes, à Quirinus. ^{(d)} Nous remarquons ici parmi les Hébreux la même discipline. L'Écriture s'exprime partout d'une manière qui fait juger que les princes divisaient également le butin entre leurs soldats. Pharaon ^{(e)} se flatte de partager le butin qu'on prendra sur les Hébreux, entre les soldats : _Dividam spolia, implebitur anima mea._ L'épouse de Sisara se console du |
| 0374 | commentary[5].french_commentary | Le Latin, _murenula_, signifie, des colliers d'or, ou d'arg… | Le Latin, _murenulæ_, signifie, des colliers d'or, ou d'arg… |
| 0375 | commentary[4].french_commentary | …d'apporter en commun que les choses qui font fort apparentes, comme font le bétail et les esclaves ; l'or et … | …d'apporter en commun que les choses qui sont fort apparentes, comme sont le bétail et les esclaves ; l'or et … |
| 0379 | commentary[2].french_commentary | …ne voulez pas suivre le Seigneur, et il sera de nouveau arrêter le peuple dans le… | …ne voulez pas suivre le Seigneur, et il fera de nouveau arrêter le peuple dans le… |
| 0384 | commentary[4].french_commentary | …t _Cariada_ ; ou, selon Saint Jérôme, _Cerejatha_. Elle était toute peuplée de Chré… | …t _Cariada_ ; ou, selon Saint Jérôme, _Corojatha_. Elle était toute peuplée de Chré… |
| 0385 | commentary[2].french_commentary | …, et de celui de la Tribu de Gad, Maspha de Galaad était au milieu de la longueu… | …, et de celui de la Tribu de Gad, Masphad de Galaad était au milieu de la longueu… |
| 0386 | commentary[1].french_commentary | …re-petit-fils de Machir. Enfin, dans le 17e chapitre du Livre de Josué, on compte … | …re-petit-fils de Machir. Enfin, dans le dix-septième chapitre du Livre de Josué, on compte … |
| 0389 | commentary[4].french_commentary | Nous croyons que c'est la ville de Clysm, ou Colzan, près de laquelle les Hébreu… | Nous croyons que c'est la ville de Clysma, ou Colzan, près de laquelle les Hébreu… |
| 0392 | commentary[2].french_commentary | …ou Maressa, dans le canton nommé Schepaar, ou Schephata, assez près de Horma. ^{(… | …ou Maressa, dans le canton nommé Schepaat, ou Schephata, assez près de Horma. ^{(… |
| 0393 | commentary[2].french_commentary | …sez souvent ^{(c)} de _Malatis_, ou Malara, qui était à quatre milles d'Arad, et … | …sez souvent ^{(c)} de _Malatis_, ou Malata, qui était à quatre milles d'Arad, et … |

## 9e845375a Finish the comparison of Numbers with the Vienna copy: words, italics, names

48 fields.

| page | field | before | after |
|---|---|---|---|
| 0113 | verses[12].french | …tront aussi leurs mains sur la tête des deux bœufs, dont vous sacrifierez l'un pour … | …tront aussi leurs mains sur la tête des _deux_ bœufs, dont vous sacrifierez l'un pour … |
| 0129 | verses[18].french | … bandes, et son rang : Élisur, fils de Sédeur, en était le Prince. | … bandes, et son rang : Élisur, fils de Sedeur, en était le Prince. |
| 0140 | footnotes[(a)].text | Psaume 31:4. Vulgat. Conversus sum in ærumna mea, dum config… | Psaume 31:4. Vulgate : Conversus sum in ærumna mea, dum config… |
| 0145 | footnotes[(f)].text | Gemara de Babylone, titre Sanhédrin, chapi… | Gémara de Babylone, titre Sanhédrin, chapi… |
| 0164 | commentary[2].french_commentary | …, si fameux dans la Grèce, viennent des Enacims, qui passèrent de la Palestine da… | …, si fameux dans la Grèce, viennent des Énacims, qui passèrent de la Palestine da… |
| 0166 | footnotes[(a)].text | Radzvill, lettre 3. | Radzvil, lettre 3. |
| 0192 | commentary[1].french_commentary | …ue Phinées tua Zambri, ^{(a)} et que Mattathias père des Machabées, tua un Juif, … | …ue Phinées tua Zambri, ^{(a)} et que Mathathias père des Machabées, tua un Juif, … |
| 0196 | language_decisions[0].field |  | commentary[0].french_commentary |
| 0196 | language_decisions[0].text |  | Et Coré se divisa |
| 0200 | footnotes[(b)].text | Athen. ex Hellanico, in Dipnosoph. Φιάλη, κύαθος, ἠθάνιον. | Athénée, d'après Hellanicus, Dipnosophistes. Φιάλη, κύαθος, ἠθάνιον. |
| 0205 | commentary[1].french_commentary | …ort, _Ante sepulti quàm mortui_, dit Optât. ^{(d)} Les enfants de ces séditieux, … | …ort, _Ante sepulti quàm mortui_, dit Optat. ^{(d)} Les enfants de ces séditieux, … |
| 0243 | verses[16].french | Et comment enfin, ayant crié au Seigneur, il nous a exauc… | Et comment _enfin,_ ayant crié au Seigneur, il nous a exauc… |
| 0253 | commentary[1].french_commentary | …près près du _Butum_, (c'est la même qu'Étham marquée dans Moïse,) où il vit une … | …près près du _Butum_, (c'est la même qu'Etham marquée dans Moïse,) où il vit une … |
| 0256 | commentary[3].french_commentary | …s campements du torrent de Zared, de Mathana, de Nahaliel, de Bamot-Arnon, de Di… | …s campements du torrent de Zared, de Matthana, de Nahaliel, de Bamot-Arnon, de Di… |
| 0262 | verses[18].french | …qui a donné la Loi, et avec leurs bâtons, De cet endroit, _le peuple vint_ à Matthana. | …qui a donné la Loi, et avec leurs bâtons. De cet endroit, _le peuple vint à_ Matthana. |
| 0265 | commentary[2].french_commentary | … désert différent de la ville de Cademot, qui est autrement appelée _Jetson_ : e… | … désert différent de la ville de Cademoth, qui est autrement appelée _Jetson_ : e… |
| 0289 | verses[4].french | …, et j'ai mis un veau, et un bélier sur chacun. | …, et j'ai mis un veau, et un bélier sur _chacun_. |
| 0296 | commentary[2].french_commentary | … qui n'ont qu'une seule corne. Dalechamp en a remarqué jusqu'à sept espèces. ^{(… | … qui n'ont qu'une seule corne. Dalechamps en a remarqué jusqu'à sept espèces. ^{(… |
| 0298 | commentary[2].french_translation | Il n'y a point d'augures dans Jacob, ni de devin dans Israël. On… | Il n'y a point d'augure dans Jacob, ni de devin dans Israël. On… |
| 0300 | verses[6].french | …les font comme des vallées couvertes de grands arbres, comme des jardins le long des f… | …les font comme des vallées couvertes de _grands_ arbres, comme des jardins le long des f… |
| 0302 | verses[7].french | L'eau coulera toujours de son seau, et sa race s'augmentera co… | L'eau coulera _toujours_ de son seau, et sa race s'augmentera co… |
| 0322 | commentary[1].french_commentary | …èle_. ^{(c)} Par exemple, lorsque Mathatias, père des Machabées, tua un Juif, qu… | …èle_. ^{(c)} Par exemple, lorsque Mathathias, père des Machabées, tua un Juif, qu… |
| 0327 | verses[13].french | Zared, chef de la famille des Zareites ; Saül, chef de la famille des Saüli… | Zared, chef de la famille des Zareïtes ; Saül, chef de la famille des Saüli… |
| 0328 | verses[20].french | Et les autres fils de Juda distingués par leurs famil… | Et les _autres_ fils de Juda distingués par leurs famil… |
| 0330 | verses[40].french | …ëman. Hered fut chef de la famille des Heredites ; Noëman fut chef de la famille de… | …ëman. Hered fut chef de la famille des Hérédites ; Noëman fut chef de la famille de… |
| 0334 | verses[58].french | …vi : la famille de Lobni, la famille d'Hebroni, la famille de Moholi, la famille … | …vi : la famille de Lobni, la famille d'Hébroni, la famille de Moholi, la famille … |
| 0334 | verses[59].french | …n Égypte. Jochabed eut d'Amram son mari deux fils, Aaron et Moïse, et Marie leur sœu… | …n Égypte. Jochabed eut d'Amram son mari _deux_ fils, Aaron et Moïse, et Marie leur sœu… |
| 0350 | verses[30].french | …e bouc, qui est immolé pour l'expiation du péché ; outre l'holocauste perpétuel accompag… | …e bouc, qui est immolé pour l'expiation _du péché_ ; outre l'holocauste perpétuel accompag… |
| 0372 | verses[35].french | …e-deux mille personnes du sexe féminin, c'est-à-dire, de filles qui étaient demeurées vierges… | …e-deux mille personnes du sexe féminin, _c'est-à-dire,_ de filles qui étaient demeurées vierges… |
| 0378 | commentary[3].french_commentary | …omme Othoniel _frère de Caleb, fils de Cenez_, dans un autre endroit du même Livr… | …omme Othoniel _frère de Caleb, fils de Cénez_, dans un autre endroit du même Livr… |
| 0379 | verses[15].french | … vous serez la cause de la mort de tout ce peuple. | … vous serez la cause de la mort de tout _ce peuple._ |
| 0383 | verses[34].french | …te les villes de Dibon, d'Ataroth, d'Aroer, | …te les villes de Dibon, d'Ataroth, d'Aroër, |
| 0384 | verses[37].french | …ben rebâtirent Hésebon, Elealé, Cariathaim, | …ben rebâtirent Hésebon, Elealé, Cariathaïm, |
| 0397 | commentary[2].french_commentary | …on_, ou _Phinon_, ou _Fana_, ou _Metallosenon_. C'est un endroit fameux dans l'Id… | …on_, ou _Phinon_, ou _Fana_, ou _Metallofenon_. C'est un endroit fameux dans l'Id… |
| 0397 | commentary[5].french_commentary | …les stations du Torrent de Zared, de Matana, et de Nahaliel. Voyez le chapitre 21, versets 19, 20 et 30, où l'on trouve ces divers campements, ou au moins ces divers lieux que Moïse a mis en cet endroit. Dibon appartint d'abord aux Moabites ; Schon la conquit sur eux : les Israélites la reprirent sur Schon, et^{(c)} elle échut à la tribu de R… | …les stations du Torrent de Zared, de Matthana, et de Nahaliel. Voyez le chapitre 21, versets 19, 20 et 30, où l'on trouve ces divers campements, ou au moins ces divers lieux que Moïse a mis en cet endroit. Dibon appartint d'abord aux Moabites ; Séhon la conquit sur eux : les Israélites la reprirent sur Séhon, et^{(c)} elle échut à la tribu de R… |
| 0398 | commentary[2].french_commentary | … ne fut qu'après avoir combattu contre Schon, qu'ils s'avancèrent au pied du mont… | … ne fut qu'après avoir combattu contre Séhon, qu'ils s'avancèrent au pied du mont… |
| 0398 | verses[47].french | Ils partirent de Helmondeblathaim, et vinrent aux montagnes d'Abarim, vi… | Ils partirent de Helmondeblathaïm, et vinrent aux montagnes d'Abarim, vi… |
| 0399 | commentary[1].french_commentary | … ; ou, comme lisent les Septante, _Bat-afimuth_, Eusèbe dit, qu'il y avait encore de son temps un bourg nommé _Isimut_ au midi, et à l'opposite de Jéricho, dont il était éloigné de dix milles, sur la mer Morte. Ainsi _Isimut_, ou _Bethsimoth_, ou Betjesimot, comme elle est appelée par Josué, ^{(a)} et par Ézéchiel, ^{(b)} était à la gauche ; c'est-à-dire, au midi du camp des Israélites, et par conséquent Settim devait être à sa droite. _Bet jefimot_ fut donnée à la tribu de Ruben. | … ; ou, comme lisent les Septante, _Bat-asimuth_, Eusèbe dit, qu'il y avait encore de son temps un bourg nommé _Isimut_ au midi, et à l'opposite de Jéricho, dont il était éloigné de dix milles, sur la mer Morte. Ainsi _Isimut_, ou _Bethsimoth_, ou Betjesimot, comme elle est appelée par Josué, ^{(a)} et par Ézéchiel, ^{(b)} était à la gauche ; c'est-à-dire, au midi du camp des Israélites, et par conséquent Settim devait être à sa droite. _Bet jesimot_ fut donnée à la tribu de Ruben. |
| 0401 | commentary[2].french_commentary | …mencera par le désert de Zin. Il porte seulement, que cette partie méridionale s'é… | …mencera par le désert de Zin. Il porte simplement, que cette partie méridionale s'é… |
| 0408 | commentary[1].french_commentary | …os limites du côté de l'Orient, depuis Atzer-Enan, jusqu'à Sépham, et de Sépham à… | …os limites du côté de l'Orient, depuis Azer-Enan, jusqu'à Sépham, et de Sépham à… |
| 0410 | commentary[1].french_commentary | …mille coudées dont il est parlé ici, ne font que la même mesure. Les Hébreux, et les commentateurs anciens et nouveaux mettent ordinairement ces deux mesures comme équivalentes, en parlant du chemin qu'on peut faire le jour du Sabbat ; deux mille pieds, ou deux mille coudées, ou mille pas. ^{(a)} Mais le Texte hébreu est fort embarrassé, et il semble même enfermer de la contradiction. Verset 4. _Depuis les murs de la Ville, les faubourgs auront mille coudées tout autour et au dehors._ verset 5. _Et la mesure de la Ville sera de deux mille coudées, tant du côté de l'Orient, que des trois autres côtés._ Comment accorder cela ? S'il y avait au dehors de la Ville, tour autour, un espace de mille coudées ; co… | …mille coudées dont il est parlé ici, ne sont que la même mesure. Les Hébreux, et les commentateurs anciens et nouveaux mettent ordinairement ces deux mesures comme équivalentes, en parlant du chemin qu'on peut faire le jour du Sabbat ; deux mille pieds, ou deux mille coudées, ou mille pas. ^{(a)} Mais le Texte hébreu est fort embarrassé, et il semble même enfermer de la contradiction. Verset 4. _Depuis les murs de la Ville, les faubourgs auront mille coudées tout autour et au dehors._ verset 5. _Et la mesure de la Ville sera de deux mille coudées, tant du côté de l'Orient, que des trois autres côtés._ Comment accorder cela ? S'il y avait au dehors de la Ville, tout autour, un espace de mille coudées ; co… |
| 0411 | verses[6].french | …afin que celui qui aura répandu le sang d'un homme, s'y puisse retirer. Et outre ces six vi… | …afin que celui qui aura répandu le sang _d'un homme,_ s'y puisse retirer. Et outre ces six vi… |
| 0415 | verses[11].french | …ont répandu contre leur volonté le sang d'un homme. | …ont répandu contre leur volonté le sang _d'un homme._ |
| 0418 | verses[21].french | …on ennemi, il lui donne quelque coup de la main, et qu'il en meure ; celui qui au… | …on ennemi, il lui donne quelque coup de sa main, et qu'il en meure ; celui qui au… |
| 0418 | verses[25].french | Il sera délivré, comme étant innocent, des mains de celui qui … | Il sera délivré, _comme_ étant innocent, des mains de celui qui … |
| 0422 | commentary[2].french_commentary | …e : _Et lorsque le jubilé sera arrivé, sa leur possession est jointe à celle de l… | …e : _Et lorsque le jubilé sera arrivé, si leur possession est jointe à celle de l… |
| 0422 | verses[2].french | …es notre seigneur, de partager la terre de Canaan par sort entre les enfants d'Israël, et… | …es notre seigneur, de partager la terre _de Canaan_ par sort entre les enfants d'Israël, et… |
| 0425 | commentary[2].french_commentary | … fils se prend dans l'Écriture dans une très grande étendue ; et le terme^{(a)} qui … | … fils se prend dans l'Écriture dans une fort grande étendue ; et le terme^{(a)} qui … |

## f26393d50 Correct Numbers' notes, small words and Latin verses against the Vienna copy

177 fields.

| page | field | before | after |
|---|---|---|---|
| 0041 | footnotes[(d)].text | 2 Rois 24:1-2 ; 1 Paralipomènes 21:1. Consurrexit Sat… | 2 Rois 24:2-3 ; 1 Paralipomènes 21:1. Consurrexit Sat… |
| 0044 | verses[24].latin | …nis et supra, omnes qui ad bella procedebant, | …nis et supra, omnes qui ad bella procederent, |
| 0052 | commentary[1].french_commentary | …l'Assemblée partira, le camp des Lévites (sera) au milieu du camp ; ils partiront dans l… | …l'Assemblée partira, le camp des Lévites_ (sera) _au milieu du camp ; ils partiront dans l… |
| 0053 | verses[24].latin | …to millia centum per turmas suas : tertio proficiscentur. | …to millia centum per turmas suas : tertii proficiscentur. |
| 0061 | verses[26].latin | …s, tentorium quod trahitur ante fores testi foederis et cortinas atrii, tentorium… | …s, tentorium quod trahitur ante fores tecti foederis et cortinas atrii, tentorium… |
| 0064 | verses[41].french | Et vous en prendrez en mon nom les Lévites, pour me… | Et vous prendrez en mon nom les Lévites, pour me… |
| 0065 | verses[45].latin | …ecora Levitarum pro pecoribus eorum : eritque Levitæ mei : ego sum Dominus. | …ecora Levitarum pro pecoribus eorum : eruntque Levitæ mei : ego sum Dominus. |
| 0065 | verses[47].latin | …gula capita, ad mensuram Sanctuarii. Siculus habet viginti obolos. | …gula capita, ad mensuram Sanctuarii. Siclus habet viginti obolos. |
| 0071 | footnotes[(b)].text | נתנו על המוט. Les Septante : ἐπιθεῖναι αὐτὴν ἐπὶ ἀναφορέων. | נתנו על המוט. Les Septante : ἐπιθήσουσι αὐτὴν ἐπὶ ἀναφορέων. |
| 0073 | verses[16].latin | …uid ad cultum tabernaculi pertinet, omniaque vasorum quæ in sanctuario sunt. | …uid ad cultum tabernaculi pertinet, omniumque vasorum quæ in sanctuario sunt. |
| 0073 | verses[17].latin | Locutusque est Dominus ad Moysin et Aaron, dicens : | Locutusque est Dominus ad Moysen et Aaron, dicens : |
| 0076 | verses[32].latin | …olumnas quoque atrii per circuitum, cum paxillis et funibus suis. Omnia vasa et … | …olumnas quoque atrii per circuitum, cum basibus et paxillis et funibus suis. Omnia vasa et … |
| 0076 | verses[37].latin | Hic est numerus populi Caath qui intrat tabernaculum foederis : hos numeravit … | Hic est numerus populi Caath qui intrant tabernaculum foederis : hos numeravit … |
| 0077 | verses[46].latin | Omnes qui recensiti sunt de Levis, et quos recenseri fecit ad nomen Moys… | Omnes qui recensiti sunt de Levitis, et quos recenseri fecit ad nomen Moys… |
| 0078 | verses[5].french | Et le Seigneur parla à Moïse, et lui dit : | Et le Seigneur parla encore, et lui dit : |
| 0080 | verses[12].latin | Loquere ad filios Israel : Vir, sive mulier, cujus uxor erraverit ; maritumque conte… | Loquere ad filios Israel, et dices ad eos : Vir cujus uxor erraverit ; maritumque conte… |
| 0082 | commentary[1].french_commentary | … après lui avoir ôté ses habits jusqu'à la coiffure, et l'avoir revêtue de noir, … | … après lui avoir ôté ses habits jusqu'à sa coiffure, et l'avoir revêtue de noir, … |
| 0083 | footnotes[(b)].text | …ntiquités judaïques, livre 3, chapitre 11. | …ntiquités judaïques, livre 3, chapitre 10. |
| 0084 | verses[15].latin | Adduces eam ad Sacerdotem, et offeret oblatione… | Adducet eam ad Sacerdotem, et offeret oblatione… |
| 0086 | verses[21].latin | …iat femur tuum, et tumens uterus tuus dirumpatur. | …iat femur tuum, et tumens uterus tuus disrumpatur. |
| 0086 | verses[22].latin | …rem tuum, et utero tumescente putrescat : et mur Et respondebit mulier, Amen, amen. | …rem tuum, et utero tumescente putrescat femur. Et respondebit mulier, Amen, amen. |
| 0087 | verses[25].latin | …, imponetque illud super altare : ita duntaxat ut prius | …, imponetque illud super altare : ita dumtaxat ut prius |
| 0091 | commentary[1].french_commentary | …ement du Temple ; c'est-à-dire, jusqu'à la mort ; et pendant tout ce temps, qu'il… | …ement du Temple ; c'est-à-dire, jusqu'à sa mort ; et pendant tout ce temps, qu'il… |
| 0097 | footnotes[(a)].text | Théodoret, Question 18 sur les Nombres. | Théodoret, Question 11 sur les Nombres. |
| 0097 | verses[12].french | …en sorte néanmoins que tout le temps de la séparation d'auparavant deviendra inut… | …en sorte néanmoins que tout le temps de sa séparation d'auparavant deviendra inut… |
| 0100 | commentary[2].latin_quote | SUSCEPTAQUE RURSUS AB EO, ELEVABIT IN CONSPECTU DOMINI. | SUSCEPTAQUE RURSUM AB EO, ELEVABIT IN CONSPECTU DOMINI. |
| 0105 | verses[14].latin | Mortariolum ex decem siclis auri, plenum incenso : | Mortariolum ex decem siclis aureis, plenum incenso : |
| 0106 | verses[35].french | …s, cinq boucs, et cinq agneaux d'un an. Telle fut l'offrande d'Élisur fils de Sedeur. | …s, cinq boucs, et cinq agneaux d'un an. Ce fut là l'offrande d'Élisur fils de Sedeur. |
| 0107 | verses[37].latin | …aginta siclos, ad pondus Sanctuarii, utramque plenum simila conspersa oleo in sac… | …aginta siclos, ad pondus Sanctuarii, utrumque plenum simila conspersa oleo in sac… |
| 0107 | verses[43].latin | …aginta siclos, ad pondus Sanctuarii, utramque plenum simila conspersa oleo in sac… | …aginta siclos, ad pondus Sanctuarii, utrumque plenum simila conspersa oleo in sac… |
| 0107 | verses[49].latin | …aginta siclos, ad pondus Sanctuarii, utramque plenum simila conspersa oleo in sac… | …aginta siclos, ad pondus Sanctuarii, utrumque plenum simila conspersa oleo in sac… |
| 0110 | verses[88].latin | In hostiis pacificorum, boves viginti quatuor, ar… | In hostias pacificorum, boves viginti quatuor, ar… |
| 0111 | verses[3].latin | Facitque Aaron, et imposuit lucernas super… | Fecitque Aaron, et imposuit lucernas super… |
| 0115 | commentary[4].french_commentary | … ne porteront plus les fardeaux, ils ne feront plus occupeés à des œuvres serviles et laborieuses … | … ne porteront plus les fardeaux, ils ne seront plus occupés à des œuvres serviles et laborieuses … |
| 0115 | verses[21].latin | Purificati sunt, et laverunt vestimenta sua. Eleva… | Purificatique sunt, et laverunt vestimenta sua. Eleva… |
| 0119 | verses[12].latin | Non relinques ex eo quidpiam usque mane, et os ejus n… | Non relinquent ex eo quidpiam usque mane, et os ejus n… |
| 0121 | verses[17].latin | …tabernaculum protegebat, tunc proficiscentur filii Israel : et in loco ubi steti… | …tabernaculum protegebat, tunc proficiscebantur filii Israel : et in loco ubi steti… |
| 0121 | verses[18].latin | Ad imperium Domini proficiscentur, et ad imperium illius figebant tab… | Ad imperium Domini proficiscebantur, et ad imperium illius figebant tab… |
| 0121 | verses[19].latin | …el in excubiis Domini, et non proficiscentur. | …el in excubiis Domini, et non proficiscebantur. |
| 0122 | footnotes[(e)].text | Théocrite, Idylles 16. Ἀριθμητοὺς ἀπὸ πολλῶν. | Théocrite, Idylles 16. Ἀριθματοὺς ἀπὸ πολλῶν. |
| 0126 | footnotes[(c)].text | Monsieur Malvenda. | Montanus ; Malvenda. |
| 0126 | verses[6].latin | In secunda autem sonitu et pari ululatu tubæ, leva… | In secundo autem sonitu et pari ululatu tubæ, leva… |
| 0132 | verses[34].french | Et la nuée du Seigneur se mettait à couvert de son ombre pendant … | Et la nuée du Seigneur les mettait à couvert de son ombre pendant … |
| 0134 | commentary[4].french_commentary | … Concupiscence, est appelé en Hébreu, _Kaberoth abah._ | … Concupiscence, est appelé en Hébreu, _Kiberoth abah._ |
| 0134 | footnotes[(c)].text | Voyez Genèse 47:2. | Voyez sur Genèse 47:2. |
| 0134 | footnotes[(g)].text | Voyez saint Jérôme, À Fabiola, sur les 41 stations dans le désert, station 13. | Voyez saint Jérôme, À Fabiola, sur les 42 stations dans le désert, station 13. |
| 0134 | language_decisions[0].text | Kaberoth abah | Kiberoth abah |
| 0136 | footnotes[(d)].text | Hérodote, livre 2, chapitre 37. ἰχθύων δ' οὐ σφι ἔξεστι πάσασθαι. | Hérodote, livre 2, chapitre 37. ἰχθύων δὲ οὐ σφι ἔξεστι πάσασθαι. |
| 0136 | footnotes[(g)].text | Ovide, Fastes, livre 6. Piscis adbuc illi populo sine fraude natabat, Ostr… | Ovide, Fastes, livre 6. Piscis adhuc illi populo sine fraude natabat, Ostr… |
| 0141 | footnotes[(c)].text | Ὅτι βαρύ μοί ἐστι τὸ ῥῆμα τοῦτο. | Ὅτι βαρύ μοί ἐστιν τὸ ῥῆμα τοῦτο. |
| 0141 | verses[16].latin | …m tabernaculi fœderis, faciesque ibi state tecum. | …m tabernaculi fœderis, faciesque ibi stare tecum. |
| 0142 | verses[17].latin | …de spiritu tuo, tradámque eis, ut sustenent tecum onus populi, et non tu solus g… | …de spiritu tuo, tradámque eis, ut sustentent tecum onus populi, et non tu solus g… |
| 0143 | commentary[1].french_commentary | …ement, souffre la moindre diminution de sa grâce ; et que plusieurs Prêtres reçoivent l'Ordination, sans que la grâce de celui qui les ordonne, soit en aucune sorte diminuée ou affaiblie : ainsi Moïse communiqua de son esprit aux soixante et dix Anciens, sans que lui-même souffrît le moindre déchet. Et ce que Dieu lui dit : _j'ôterai de dessus vous de l'Esprit que vous avez_, marque assez bien, selon la remarque du même Père, que ce Législateur avait des grâces suffisantes pour l'emploi qui lui avait été confié, et qu'il n'avait pas besoin d'aucun secours étranger pour s'en acquitter. Selden ^{(a)} fait voir que les Juifs, par l'Esprit dont il est parlé ici, n'entendent pas le Saint Esprit, la troisième Personne de la Trinité, mais seulement un écoulement de la lumière divine, ou une inspiration qui fait parler les Prophètes. Il ne paraît pas bien convaincu que les Juifs aient une créance distincte d… | …ement, souffre la moindre diminution de la grâce ; et que plusieurs Prêtres reçoivent l'Ordination, sans que la grâce de celui qui les ordonne, soit en aucune sorte diminuée ou affaiblie : ainsi Moïse communiqua de son esprit aux soixante et dix Anciens, sans que lui-même souffrît le moindre déchet. Et ce que Dieu lui dit : _j'ôterai de dessus vous de l'Esprit que vous avez_, marque assez bien, selon la remarque du même Père, que ce Législateur avait des grâces suffisantes pour l'emploi qui lui avait été confié, et qu'il n'avait pas besoin d'aucun secours étranger pour s'en acquitter. Selden ^{(a)} fait voir que les Juifs, par l'Esprit dont il est parlé ici, n'entendent pas le Saint Esprit, la troisième Personne de la Trinité, mais seulement un écoulement de la lumière divine, ou une inspiration qui fait parler les Prophètes. Il ne paraît pas convaincu que tous les Juifs aient une créance distincte d… |
| 0143 | verses[20].latin | …et vertatur in nauseam, eò quòd repuleristis Dominum, qui in medio vestri est, et… | …et vertatur in nauseam, eò quòd repuleritis Dominum, qui in medio vestri est, et… |
| 0145 | commentary[1].french_commentary | …n du Seigneur est-elle affaiblie ?_ Ou, félon l'Hébreu, ^{(a)} _est-elle accourcie… | …n du Seigneur est-elle affaiblie ?_ Ou, selon l'Hébreu, ^{(a)} _est-elle accourcie… |
| 0146 | commentary[2].french_translation | Étant demeurés dans le camp. | Deux de ces hommes étant demeurés dans le camp. |
| 0151 | footnotes[(a)].text | Abmezra. | Abenezra. |
| 0151 | footnotes[(b)].text | Quid. in Ainso. Voyez Psaume 105:15. | Quelques-uns, dans Ainsworth. Voyez Psaume 105:15. |
| 0154 | verses[5].latin | Descendit Dominus in columua nubis, et stetit in introitu Tabernacu… | Descendit Dominus in columna nubis, et stetit in introitu Tabernacu… |
| 0155 | footnotes[(c)].text | … Cognovit universus Israël… quia Samuel NÉEMAN, id est Propheta Domini. | … Cognovit universus Israël… quia Samuel _neeman_, in Prophetam Domini. |
| 0160 | verses[9].french | De la Tribu de Lévi, Osée fils de Nun. | De la Tribu d'Éphraïm, Osée fils de Nun. |
| 0162 | commentary[1].french_translation | ont des murs, ou si elles s'en ont point. | ont des murs, ou si elles n'en ont point. |
| 0162 | footnotes[(b)].text | Καὶ αἱ ἡμέραι, ἡμέραι ἔαρος, προδρόμοι σταφυλῆς. | Καὶ αἱ ἡμέραι, ἡμέραι ἔαρος, πρόδρομοι σταφυλῆς. |
| 0165 | commentary[2].french_commentary | … à deux, non pas apparemment à cause de la grosseur, quoiqu'il dût être plus gros… | … à deux, non pas apparemment à cause de sa grosseur, quoiqu'il dût être plus gros… |
| 0165 | footnotes[(b)].text | Sermon 72 de santo Cypriano, dans la nouvelle édition 58… | Sermon 72 de sancto Cypriano, dans la nouvelle édition 58… |
| 0165 | footnotes[(e)].text | Strabon, livres 11 et 15. | Strabon, livres 11 et 12. |
| 0168 | verses[30].latin | Amalec habitat in meridiæ ; Hethæus, Jebusæus et Amorrhæus in mon… | Amalec habitat in meridie ; Hethæus, Jebusæus et Amorrhæus in mon… |
| 0174 | footnotes[(f)].text | Ἀφέστηκε ὁ καιρὸς ἀπ' ἀυτῶν. | Ἀφέστηκε ὁ καιρὸς ἀπ' αὐτῶν. |
| 0176 | verses[14].french | Et que les habitants de ce pays, qui l'ont ouï dire, Seigneur, que vous êtes au… | Et que les habitants de ce pays, qui ont ouï dire, Seigneur, que vous êtes au… |
| 0176 | verses[16].latin | …opulum in terram, pro qua juraverat : ideò occidit eos in solitudine. | …opulum in terram, pro qua juraverat : idcirco occidit eos in solitudine. |
| 0182 | footnotes[(b)].text | Διαβιασάμενοι ἀνέβησαν. | Διαβησάμενοι ἀνέβησαν. |
| 0184 | verses[7].latin | Et vinum tertiæ partis hin ad libamentum dabitur pro arietibus. | Et vinum ad libamentum tertiæ partis ejusdem mensuræ offeret in odorem suavitatis Domino. |
| 0186 | footnotes[(c)].text | Voyez Lévitique 23:10. | Voyez sur Lévitique 23:10. |
| 0187 | footnotes[(a)].text | …ne, Des cérémonies des Juifs, partie 2, page 9. | …ne, Des cérémonies des Juifs, partie 2, chapitre 9. |
| 0191 | verses[29].latin | …indigenis quàm advenis una lex erit omnibus, qui peccaverunt ignorantes. | …indigenis quàm advenis una lex erit omnium, qui peccaverunt ignorantes. |
| 0191 | verses[31].latin | …, et præceptum illius fecit irritum : ideò delebitur, et portabit iniquitatem suam… | …, et præceptum illius fecit irritum : idcirco delebitur, et portabit iniquitatem suam… |
| 0193 | verses[34].latin | Qui reclusere eum in carcerem, nescientes quid super … | Qui recluserunt eum in carcerem, nescientes quid super … |
| 0194 | commentary[1].french_commentary | _Vous ferez_, dit-il, _des houppes_ (tzizit) _aux quatre extrémités de vos habits_.… | _Vous ferez_, dit-il, _des houppes_ (gédilim) _aux quatre extrémités de vos habits_.… |
| 0196 | verses[2].latin | Surrexerunt contra Moysen, aliisque seliorum ducenti quinquaginta viri proceres Syna… | Surrexerunt contra Moysen, aliique filiorum Israël ducenti quinquaginta viri proceres Syna… |
| 0198 | verses[3].latin | Cùmque surrexissent adversùm Moysen, et Aaron, dixeru… | Cùmque stetissent adversùm Moysen, et Aaron, dixeru… |
| 0199 | footnotes[(b)].text | …em (Verrem) nulla, paulò locupletior, quæ in domo hac non essent ; etiam si præte… | …em (Verrem) nulla, paulò locupletior, qua in domo hac non essent ; etiam si præte… |
| 0201 | verses[10].latin | Ideò ad se fecit accedere te, et omnes fratr… | Idcirco ad se fecit accedere te, et omnes fratr… |
| 0201 | verses[13].latin | …, ut occideres in deserto, nisi et domineris nostri ? | …, ut occideres in deserto, nisi et dominatus fueris nostri ? |
| 0207 | verses[38].latin | …ta sint ; ut cernant ea pro signo et monumento filii Israël. | …ta sint ; ut cernant ea pro signo et monimento filii Israël. |
| 0207 | verses[39].latin | Tuli ergo Eleazar Sacerdos thuribula ænea, i… | Tulit ergo Eleazar Sacerdos thuribula ænea, i… |
| 0209 | verses[50].latin | …ostium tabernaculi fœderis, postquàm quivit interitus. | …ostium tabernaculi fœderis, postquàm quievit interitus. |
| 0210 | footnotes[(b)].text | Philon, Vie de Moïse, sur ce passage ; Saint Grégoire de Nysse, Vie de Moïse… | Philon, Vie de Moïse ; Saint Grégoire de Nysse, Vie de Moïse… |
| 0211 | verses[6].latin | …Israël : et dederunt ei omnes principes per singulas Tribus : fueruntque virgæ d… | …Israël : et dederunt ei omnes principes virgas per singulas Tribus : fueruntque virgæ d… |
| 0215 | commentary[1].french_commentary | …nces et les Magistrats portaient tous les sceptre. | …nces et les Magistrats portaient tous le sceptre. |
| 0223 | verses[24].french | Que les dîmes qui sont offertes, et que j'ai desti… | Que les décimes qui sont offertes, et que j'ai desti… |
| 0224 | verses[31].latin | Et comederis eas in omnibus locis vestris, tam vos, quàm familia vestra : quia pretium est pro ministerio, quo … | Et comedetis eas in omnibus locis vestris, tam vos, quàm familiæ vestræ : quia pretium est pro ministerio, quo … |
| 0227 | verses[3].latin | Tradésque eam Eleazaro sacerdoti, qui eductam… | Tradetisque eam Eleazaro sacerdoti, qui eductam… |
| 0229 | verses[7].latin | Et tunc domum, lotis vestibus et corpore suo, ingred… | Et tunc demùm, lotis vestibus et corpore suo, ingred… |
| 0231 | commentary[2].french_commentary | …rpus amici,_ _Heu nescis ! totamque incertat funere classem._ | …rpus amici,_ _Heu nescis ! totamque incestat funere classem._ |
| 0233 | verses[18].latin | … cunctam supellectilem, et homines hujusmodi contagione pollutos : | … cunctam supellectilem, et homines hujuscemodi contagione pollutos : |
| 0233 | verses[19].latin | … immundum, tertio et septimo die, expiatisque die septimo, lavabit, et se, et ves… | … immundum, tertio et septimo die, expiatusque die septimo, lavabit, et se, et ves… |
| 0236 | footnotes[(c)].text | Génébrard, Chronicon, livre 2, ad annum mundi 2670. | Génébrard, Chronicon, livre 1, ad annum mundi 2670. |
| 0238 | verses[3].latin | Et versi in seditionem, dixerant : Utinam periissemus inter fratres no… | Et versi in seditionem, dixerunt : Utinam periissemus inter fratres no… |
| 0238 | verses[6].latin | …quæ vivæ, ut satiati, cesset murmuratio corum. Es apparuit gloria Domini super eos ; | …quæ vivæ, ut satiati, cesset murmuratio eorum. Et apparuit gloria Domini super eos ; |
| 0241 | commentary[1].french_commentary | …cette occasion. Les uns soutiennent que la faute consiste principalement, en ce qu'il traite de rebelle et d'incrédule le peuple de Dieu, qui en cette qualité méritait plus de ménagement et de respect. D'autres enseignent, que Dieu ayant ordonné de tirer de l'eau d'un certain rocher, Moïse, pour obéir au peuple, en avait tiré d'une autre pierre : et de plus avait donné occasion à la multitude, de douter, si Dieu pourrait également tirer de l'eau d'un lieu, ou d'un autre, en disant : _Pourrons-nous vous faire sortir de l eau de cette pierre ?_ Quelques-uns expl… | …cette occasion. Les uns soutiennent que sa faute consiste principalement, en ce qu'il traite de rebelle et d'incrédule le peuple de Dieu, qui en cette qualité méritait plus de ménagement et de respect. D'autres enseignent, que Dieu ayant ordonné de tirer de l'eau d'un certain rocher, Moïse, pour obéir au peuple, en avait tiré d'une autre pierre : et de plus avait donné occasion à la multitude, de douter, si Dieu pourrait également tirer de l'eau d'un lieu, ou d'un autre, en disant : _Pourrons-nous vous faire sortir de l'eau de cette pierre ?_ Quelques-uns expl… |
| 0241 | verses[11].latin | Cùmque elevaset Moyses manum, percutiens virga bis si… | Cùmque elevasset Moyses manum, percutiens virga bis si… |
| 0242 | verses[14].latin | …t : Hæc mandat frater tuus Israël : Nostri omnem laborem, qui apprehendit nos : | …t : Hæc mandat frater tuus Israël : Nosti omnem laborem, qui apprehendit nos : |
| 0243 | footnotes[(g)].text | Malachie 2:7. Legem requirunt ex ore ejus (sacerdotis) ; quia Angel… | Malachie 2:7. Legem requirent ex ore ejus (sacerdotis) ; quia Angel… |
| 0246 | verses[21].latin | Nec voluit acquiescere deprecanti, nec concedere transitum per fines suos. Quamobrem div… | Nec voluit acquiescere deprecanti, ut concederet transitum per fines suos. Quamobrem div… |
| 0251 | commentary[1].french_commentary | …ec ce qu'on lit dans Josué^{(a)} du Roi d'Hered, ou d'Arad, qui est dénommé parmi … | …ec ce qu'on lit dans Josué^{(a)} du Roi Hered, ou d'Arad, qui est dénommé parmi … |
| 0258 | verses[14].latin | …de dicitur in libro bellorum Domini. Sic et fecit in Mari rubro, sic faciet in tor… | …de dicitur in libro bellorum Domini. Sicut fecit in Mari rubro, sic faciet in tor… |
| 0260 | footnotes[(a)].text | Nombres 32:29, 31. | Nombres 32:29, 32. |
| 0267 | commentary[2].latin_quote | …IT SEHON… QUI PUGNAVIT CONTRA REGEM MOAB, ETC. | …IT SEHON… QUI PUGNAVIT CONTRA REGEM MOAB. |
| 0269 | footnotes[(c)].text | Deutéronome 2:9, 18-19. | Deutéronome 2:9, 18, 29. |
| 0269 | footnotes[(d)].text | כי אש יצאה מחשבון להבה מקרית סיחן | כי אש יצאה מחשבון להבה מקרית סיחן אכלה ער (עד le Samaritain) מואב בעלי במות ארנן |
| 0269 | footnotes[(e)].text | אכלה ער מואב בעלי במות ארנן (עד le Samaritain) ὅτι πῦρ ἐξῆλθεν ἐξ Ἑσέβων. φλὸξ ἐκ πόλεως Σηὼν, ἢ κατέφαγεν ἕως Μωὰβ, ἢ κατέπιε τὰς Ἀγρῶν. | ὅτι πῦρ ἐξῆλθεν ἐξ Ἑσέβων. φλὸξ ἐκ πόλεως Σηὼν, καὶ κατέφαγεν ἕως Μωὰβ, καὶ κατέπιε στήλας Ἀρνών. |
| 0271 | footnotes[(a)].text | … τὸ σπέρμα αὐτῶν ἀπολεῖται Ἐσεβὼν ἕως Δηβών. | … τὸ σπέρμα αὐτῶν ἀπολεῖται Ἐσεβὼν ἕως Δηιβών. |
| 0274 | commentary[3].latin_quote | ET QUOD PERTIMUISSENT EUM MOABITE, ET IMPETUM EJUS FERRE NON POSSENT. | ET QUOD PERTIMUISSENT EUM MOABITÆ, ET IMPETUM EJUS FERRE NON POSSENT. |
| 0274 | verses[3].latin | Et quòd pertimuissent eum Moabites, et impetum ejus ferre non possent, | Et quòd pertimuissent eum Moabitæ, et impetum ejus ferre non possent, |
| 0275 | footnotes[(c)].text | Φαθυρὰ ὑπὲρ τὴν μεσοποταμίαν πόλις. | Φαθουρὰ ὑπὲρ τὴν μεσοποταμίαν πόλις. |
| 0275 | footnotes[(d)].text | Πρὸς Βαλαὰμ υἱὸν Βεὼρ Φαθυρὰ, etc. | Πρὸς Βαλαὰμ υἱὸν Βεὼρ Φαθουρὰ, etc. |
| 0276 | footnotes[(d)].text | …uòd Deus sit immutabilis. οἰωνοῖς καὶ ψεύδεσι μανθάνεις ἑπόμενος. Voyez aussi Philon, De la m… | …uòd Deus sit immutabilis. οἰωνοῖς καὶ ψευδέσι μαντείαις ἑπόμενος. Voyez aussi Philon, De la m… |
| 0281 | verses[18].latin | Respondet Balaam : Si dederis mihi Balac plenam domum suam argenti et… | Respondit Balaam : Si dederit mihi Balac plenam domum suam argenti et… |
| 0282 | footnotes[(a)].text | … ἄγγελος τοῦ θεοῦ ἐπὶ τῆς ὁδοῦ ἐνδιαβάλλων αὐτόν. | … ἄγγελος τοῦ θεοῦ ἐπὶ τῆς ὁδοῦ ἐνδιαβάλλειν αὐτόν. |
| 0283 | verses[26].latin | Et nihilominiùs Angelus ad locum angustum transiens, u… | Et nihilominus Angelus ad locum angustum transiens, u… |
| 0283 | verses[28].latin | … locuta est : Quid feci tibi ? Cur percussis me ecce jam tertiò ? | … locuta est : Quid feci tibi ? Cur percutis me ? ecce jam tertiò ? |
| 0285 | verses[29].latin | Respondet Balaam : Quis commeruisti, et illusisti mihi : utinam… | Respondit Balaam : Quia commeruisti, et illusisti mihi : utinam… |
| 0286 | verses[37].latin | …venisti ad me ? an quia mercedem adventus tui reddere nequeo ? | …venisti ad me ? an quia mercedem adventui tuo reddere nequeo ? |
| 0291 | verses[9].latin | … silicibus videbo eum, et de collibus co siderabo illum. Populus solus habitabit,… | … silicibus videbo eum, et de collibus considerabo illum. Populus solus habitabit,… |
| 0292 | footnotes[(e)].text | Voyez saint Bernard, Sermon 22 sur le Cantique des cantiques. | Voyez saint Bernard, Sermon 21 sur le Cantique des cantiques. |
| 0293 | verses[16].latin | Cui cùm Dominus occurrisset, posuisseque verbum in ore ejus, ait : Revertere … | Cui cùm Dominus occurrisset, posuissetque verbum in ore ejus, ait : Revertere … |
| 0294 | footnotes[(b)].text | …ισαι μάρτυς υἱὸς Σεπφώρ. Ils ont lu עד, bed, au lieu de, עדי, adaï. | …ισαι μάρτυς υἱὸς Σεπφώρ. Ils ont lu עד, hed, au lieu de, עדי, adaï. |
| 0296 | footnotes[(c)].text | … 8, chapitre 21, et livre 11, chapitre 48. | … 8, chapitre 21, et livre 11, chapitre 46. |
| 0297 | footnotes[(c)].text | Agatharcides, chapitre 16. | Agatharcides, chapitre 26. |
| 0299 | verses[1].latin | …òd placeret Domino ut benediceret Israël, nequaquam abiit ut ante perrexerat, ut auguriorum quæreret, sed dirigens contra desertu… | …òd placeret Domino ut benediceret Israëli, nequaquam abiit ut ante perrexerat, ut augurium quæreret, sed dirigens contra desertu… |
| 0300 | verses[6].french | Elles font comme des vallées couvertes de _gran… | Elles sont comme des vallées couvertes de _gran… |
| 0308 | verses[19].latin | De Jacob erit qui dominetur, et perdat reliquias civitatis. | De Jacob erit qui dominetur, et perdet reliquias civitatis. |
| 0311 | footnotes[(c)].text | Καὶ ἐὰν γένηται τῷ Βεὼρ νεοσσιὰ πανουργίας. Ἀσσύριοι σε αἰχμαλωτεύσουσι. | Καὶ ἐὰν γένηται τῷ Βεὼρ νοσσιὰ πανουργίας. Ἀσσύριοί σε αἰχμαλωτεύσουσι. |
| 0313 | footnotes[(d)].text | Les Septante : ἐξελεύσεται ἐκ χειρὸς Κιτιαίων. Voyez Théodoret, Question 44 ; et… | Les Septante : ἐξελεύσεται ἐκ χειρὸς Κιττιαίων. Voyez Théodoret, Question 44 ; et… |
| 0315 | verses[2].latin | …At illi comederunt et adoraverunt Deos eorum. | …At illi comederunt et adoraverunt Deos earum. |
| 0327 | verses[13].french | Zared, chef de la famille des Zareïtes ; Saül… | Zaré, chef de la famille des Zareïtes ; Saül… |
| 0332 | verses[53].latin | Istis dividatur terra juxta numerum vocabulorum in p… | Istis dividetur terra juxta numerum vocabulorum in p… |
| 0334 | verses[59].latin | …iliam Levi, quæ nata est ei in Ægypto. Hac genuit Amram viro suo filios, Aaron et… | …iliam Levi, quæ nata est ei in Ægypto. Hæc genuit Amram viro suo filios, Aaron et… |
| 0335 | footnotes[(b)].text | …ῆς γυναικὸς αὐτοῦ Ἰωχαβὲδ θυγάτηρ Λευὶ, ἢ ἔτεκε τούτους τῷ Λευὶ ἐν Αἰγύπτῳ, καὶ ἔ… | …ῆς γυναικὸς αὐτοῦ Ἰωχαβὲδ θυγάτηρ Λευὶ, ἣ ἔτεκε τούτους τῷ Λευὶ ἐν Αἰγύπτῳ, καὶ ἔ… |
| 0338 | commentary[2].latin_quote | SI FILIAM NON HABUERIT, HABEDIT SUCCESSORES FRATRES SUOS. | SI FILIAM NON HABUERIT, HABEBIT SUCCESSORES FRATRES SUOS. |
| 0342 | verses[23].latin | Et imposuit capiti ejus manibus, cuncta explicavit … | Et impositis capiti ejus manibus, cuncta explicavit … |
| 0345 | commentary[3].latin_quote | IN HOLOCAUSTUM SEMPITERNUUM. | IN HOLOCAUSTUM SEMPITERNUM. |
| 0349 | verses[19].latin | Offertisque incensum holocaustum Domino, vitu… | Offeretisque incensum holocaustum Domino, vitu… |
| 0349 | verses[23].latin | …holocaustum matutinum, quod semper offertis. | …holocaustum matutinum, quod semper offeretis. |
| 0351 | verses[2].latin | Offertisque holocaustum in odorem suavissimum… | Offeretisque holocaustum in odorem suavissimum… |
| 0352 | verses[8].latin | Offertisque holocaustum Domino in odorem suav… | Offeretisque holocaustum Domino in odorem suav… |
| 0353 | verses[13].latin | Offertisque holocaustum in odorem suavissimum… | Offeretisque holocaustum in odorem suavissimum… |
| 0355 | verses[39].latin | Has offeretis Domino in solemnitatibus vest… | Hæc offeretis Domino in solemnitatibus vest… |
| 0366 | verses[10].latin | Tam urbes quàm viculas et castella, flamma consumpsit. | Tam urbes quàm viculos et castella, flamma consumpsit. |
| 0368 | commentary[3].french_commentary | …vos captifs, les habits, et les peaux … feront purifier._ Non seulement les Israélites, mais mê… | …vos captifs, les habits, et les peaux … seront purifiés._ Non seulement les Israélites, mais mê… |
| 0368 | verses[19].latin | …extra castra septem diebus. Qui occideris hominem, vel occisum tetigerit, lustrab… | …extra castra septem diebus. Qui occiderit hominem, vel occisum tetigerit, lustrab… |
| 0368 | verses[21].latin | …acerdos, ad viros exercitûs qui pugnaverant, sic locutus est : Hoc est præceptum … | …acerdos, ad viros exercitûs qui pugnaverunt, sic locutus est : Hoc est præceptum … |
| 0371 | footnotes[(g)].text | … τῆς προνομῆς… ἀπὸ τῶν προβάτων ἑξακόσια, etc. | … τῆς προνομῆς… ἀπὸ τῶν προβάτων ἑξακόσιαι, etc. |
| 0374 | commentary[2].french_commentary | Le nom Latin, _armilla_, signifie, des bracelets que les homme… | Le nom Latin, _armillæ_, signifie, des bracelets que les homme… |
| 0375 | verses[54].latin | …erunt in tabernaculum testimonii, in monumentum filiorum Israel coram Domino. | …erunt in tabernaculum testimonii, in monimentum filiorum Israel coram Domino. |
| 0376 | verses[3].latin | Ataroth, et Dibon, et Jaser, et Nemra, Hesebon, et Eleale, et Sab… | Ataroth, et Dibon, et Jazer, et Nemra, Hesebon, et Eleale, et Sab… |
| 0383 | commentary[2].french_commentary | …dans la Genèse, ^{(b)} et Astaroth dont est parlé ici. L'une et l'autre était da… | …dans la Genèse, ^{(b)} et Astaroth dont il est parlé ici. L'une et l'autre était da… |
| 0385 | verses[38].latin | …mponentes vocabula urbibus quas extruxerant. | …mponentes vocabula urbibus quas extruxerunt. |
| 0393 | commentary[1].french_commentary | …les d'Hébron, et à quatre milles de Malaris, ou Malara, qui est apparemment la même que Macel… | …les d'Hébron, et à quatre milles de Malatis, ou Malata, qui est apparemment la même que Macel… |
| 0393 | commentary[4].french_commentary | lieu inconnu. Ptolémée parle de _Cletarre_ dans ce pays. | lieu inconnu. Ptolémée parle de _Cletarro_ dans ce pays. |
| 0393 | verses[25].latin | Inde proficiscens, castrametati sunt in Maceloth. | Inde proficiscentes, castrametati sunt in Maceloth. |
| 0393 | verses[27].latin | De Thabath, castrametati sunt in Thare. | De Thahath, castrametati sunt in Thare. |
| 0397 | verses[43].latin | Profectisque de Phunon, castrametati sunt in Obot… | Profectique de Phunon, castrametati sunt in Obot… |
| 0397 | verses[45].latin | Profectisque de Jie-abarim, fixere tentoria in Di… | Profectique de Jie-abarim, fixere tentoria in Di… |
| 0398 | verses[47].latin | Egressisque de Helmondeblathaim, venerunt ad mon… | Egressique de Helmondeblathaim, venerunt ad mon… |
| 0398 | verses[48].latin | Profectisque de montibus Abarim, transierunt ad c… | Profectique de montibus Abarim, transierunt ad c… |
| 0398 | verses[50].latin | Ubi locutus est Dominus ad Moïse : | Ubi locutus est Dominus ad Moysen : |
| 0402 | verses[5].latin | Ibique per gyrum terminus ab Asemona usque … | Ibitque per gyrum terminus ab Asemona usque … |
| 0405 | footnotes[(f)].text | Avienus, verset 1085 et suivants. Voir Cellarius, livre… | Avienus, vers 1085 et suivants. Voir Cellarius, livre… |
| 0406 | verses[11].latin | Et de Sephama descendunt termini in Rebla contra fontem Daphni… | Et de Sephama descendent termini in Rebla contra fontem Daphni… |
| 0406 | verses[9].latin | …sque ad Zephrona, et villam Enan : hi erant termini in parte Aquilonis. | …sque ad Zephrona, et villam Enan : hi erunt termini in parte Aquilonis. |
| 0408 | commentary[1].french_commentary | …me chose, _et de là à côté de la mer de Généreth, vers l'Orient, etc._ | …me chose, _et de là à côté de la mer de Cénéreth, vers l'Orient, etc._ |
| 0417 | commentary[1].french_commentary | …sûreté de la Ville de refuge, et pour s'en retourner de même, s'il était déclaré… | …sûreté de la Ville de refuge, et pour s'y en retourner de même, s'il était déclaré… |
| 0418 | verses[20].latin | … quis hominem impulerit, vel jecerit quicquam in eum per insidias ; | … quis hominem impulerit, vel jecerit quippiam in eum per insidias ; |
| 0418 | verses[23].latin | Et inimicitiis, quicquam horum fecerit, | Et inimicitiis, quidquam horum fecerit, |
| 0419 | verses[27].latin | Fuerit inventus, et percussus ab eo qui adtor est sanguinis : absque noxa erit qui… | Fuerit inventus, et percussus ab eo qui ultor est sanguinis : absque noxa erit qui… |
| 0421 | footnotes[(a)].text | Ainsi Hugo Grotius, Jérôme Oleaster, Jacques Bonfrère. | Ainsi Grotius, Oleaster, Bonfrère. |

## da795684f Agent review of Numbers, first 50 pages

172 fields.

| page | field | before | after |
|---|---|---|---|
| 0039 | verses[1].latin | Locutusque est Dominus ad Moysen in deserto Sinaï in Tabernaculo foederis, prima die mensis secundi, anno altero egressi… | Locutúsque est Dominus ad Moysen in deserto Sinaï in Tabernaculo fœderis, primâ die mensis secundi, anno altero egressi… |
| 0040 | footnotes[(g)].text | Verset 45. A vigesimo anno, et supra, qui poterant ad bella procedere. | Verset 45. A vigesimo anno, et suprà, qui poterant ad bella procedere. |
| 0040 | verses[2].latin | …am universæ congregationis filiorum Israel per cognationes et domos suas, et nomina singulorum, quidquid sexus est masculini. | …am universæ congregationis filiorum Israël per cognationes et domos suas, et nomina singulorum, quidquid sexûs est masculini. |
| 0041 | footnotes[(b)].text | …ullus fuit eorum qui ante numerati sunt a Moïse et Aaron in deserto Sinai. | …ullus fuit eorum qui ante numerati sunt à Moyse et Aaron in deserto Sinaï. |
| 0041 | footnotes[(d)].text | …ènes 21:1. Consurrexit Satan contra Israel, et concitavit David ut numeraret Israel. | …ènes 21:1. Consurrexit Satan contra Israël, et concitavit David ut numeraret Israël. |
| 0042 | verses[3].latin | …et supra, omnium virorum fortium ex Israel, et numerabitis eos per turmas suas, t… | …et supra, omnium virorum fortium ex Israël, et numerabitis eos per turmas suas, t… |
| 0043 | commentary[2].latin_quote | ELISAPH FILIUS DUEL. | ELIASAPH FILIUS DUEL. |
| 0043 | verses[12].french | De Dan, Ahiezer fils d'Ammiaddai. | De Dan, Ahiezer fils d'Ammisaddaï. |
| 0043 | verses[16].latin | …s et cognationes suas, et capita exercitus Israel : | …s et cognationes suas, et capita exercitûs Israel : |
| 0043 | verses[5].latin | …nt nomina : De Ruben, Elisur filius Sedeur. | …nt nomina : De Ruben, Elisur filius Sedeür. |
| 0043 | verses[6].latin | De Simeon, Salamiel filius Surisaddai. | De Simeon, Salamiel filius Surisaddaï. |
| 0043 | verses[8].latin | De Issachar, Nathanäel filius Suar. | De Issachar, Nathanaël filius Suar. |
| 0044 | verses[18].latin | …amilias, et capita, et nomina singulorum a vigesimo anno et supra, | …amilias, et capita, et nomina singulorum, à vigesimo anno et supra, |
| 0044 | verses[20].latin | De Ruben primogenito Israelis, per generationes et familias ac domos suas, et nomina capitum singulorum, omne quod sexus est masculini, a vigesimo anno et supra, procedentium ad… | De Ruben primogenito Israëlis, per generationes et familias ac domos suas, et nomina capitum singulorum, omne quod sexûs est masculini, à vigesimo anno et supra, procedentium ad… |
| 0044 | verses[22].latin | …tionum suarum recensiti sunt per nomina singulorum, omne quod sexus est masculini, a vigesimo anno et supra, omnes qui ad bella procedebant, | …tionum suarum recensiti sunt per nomina et capita singulorum, omne quod sexûs est masculini, à vigesimo anno et supra, procedentium ad bellum, |
| 0044 | verses[23].latin | quinquaginta novem millia trecenti. | Quinquaginta novem millia trecenti. |
| 0044 | verses[24].latin | …m recensiti sunt per nomina singulorum, a viginti annis et supra, omnes qui ad be… | …m recensiti sunt per nomina singulorum, à viginti annis et supra, omnes qui ad be… |
| 0044 | verses[25].french | …s'en trouva quarante-cinq mille six cents cinquante. | …s'en trouva quarante-cinq mille six cent cinquante. |
| 0045 | verses[26].latin | …nationum suarum, per nomina singulorum, a vigesimo anno et supra, omnes qui poter… | …nationum suarum, per nomina singulorum, à vigesimo anno et supra, omnes qui poter… |
| 0045 | verses[28].latin | …nationum suarum, per nomina singulorum, a vigesimo anno et supra, omnes qui ad be… | …nationum suarum, per nomina singulorum, à vigesimo anno et supra, omnes qui ad be… |
| 0045 | verses[30].latin | …, recensiti sunt per nomina singulorum, a vigesimo anno et supra, omnes qui poter… | …, recensiti sunt per nomina singulorum, à vigesimo anno et supra, omnes qui poter… |
| 0045 | verses[32].latin | …m recensiti sunt per nomina singulorum, a vigesimo anno et supra, omnes qui poter… | …m recensiti sunt per nomina singulorum, à vigesimo anno et supra, omnes qui poter… |
| 0045 | verses[34].latin | Porro filiorum Manasse per generationes et familias ac domos cognationum suarum, recensiti sunt per nomina singulorum a viginti annis et supra, omnes qui poter… | Porrò filiorum Manasse per generationes et familias ac domos cognationum suarum, recensiti sunt per nomina singulorum à viginti annis et supra, omnes qui poter… |
| 0045 | verses[36].latin | …um, recensiti sunt nominibus singulorum a vigesimo anno et supra, omnes qui poter… | …um, recensiti sunt nominibus singulorum à vigesimo anno et supra, omnes qui poter… |
| 0045 | verses[38].latin | …um recensiti sunt nominibus singulorum, a vigesimo anno et supra, omnes qui poter… | …um recensiti sunt nominibus singulorum, à vigesimo anno et supra, omnes qui poter… |
| 0046 | verses[42].latin | De filiis Nephtali, per generationes et familias ac dom… | De filiis Nephthali, per generationes et familias ac dom… |
| 0046 | verses[46].french | _Fut de_ six cent trois mille cinq cents cinquante. | _Fut de_ six cent trois mille cinq cent cinquante. |
| 0047 | verses[51].french | Lors qu'il faudra partir, les Lévites détendront le Tabernacle ; et lors qu'il faudra camper, ils le dresseront. … | Lorsqu'il faudra partir, les Lévites détendront le Tabernacle ; et lorsqu'il faudra camper, ils le dresseront. … |
| 0047 | verses[51].latin | Cum proficiscendum fuerit, deponent Levitæ tabernaculum : cum castrametandum, erigent. Quisquis exte… | Cùm proficiscendum fuerit, deponent Levitæ tabernaculum : cùm castrametandum, erigent. Quisquis exte… |
| 0047 | verses[52].latin | Metabuntur autem castra filii Israel unusquisque per turmas et cuneos atque… | Metabuntur autem castra filii Israël unusquisque per turmas et cuneos atque… |
| 0047 | verses[53].latin | Porro Levitæ per gyrum tabernaculi figent tentoria, ne fiat indignatio super multitudinem filiorum Israel, et excubabunt in custodiis tabernacul… | Porrò Levitæ per gyrum tabernaculi figent tentoria, ne fiat indignatio super multitudinem filiorum Israël, et excubabunt in custodiis tabernacul… |
| 0047 | verses[54].latin | Fecerunt ergo filii Israel juxta omnia quæ præceperat Dominus Moy… | Fecerunt ergo filii Israël juxta omnia quæ præceperat Dominus Moy… |
| 0050 | commentary[1].french_commentary | …es sur des Traditions anciennes, et quoi qu'elles paraissent contraires à l'espri… | …es sur des Traditions anciennes, et quoiqu'elles paraissent contraires à l'espri… |
| 0050 | footnotes[(c)].text | … inter vos et arcam spatium cubitorum duum millium. | … inter vos et arcam spatium cubitorum duûm millium. |
| 0051 | verses[10].latin | …plagam, erit princeps Elisur filius Sedeur : | …plagam, erit princeps Elisur filius Sedeür : |
| 0051 | verses[12].french | …t auprès de Ruben ; leur Prince est Salathiel, fils de Surisaddaï. | …t auprès de Ruben ; leur Prince est Salamiel, fils de Surisaddaï. |
| 0051 | verses[12].latin | … princeps fuit Salamiel filius Surisaddai. | … princeps fuit Salamiel filius Surisaddaï. |
| 0051 | verses[15].french | …ent, est de quarante-cinq mille six cents cinquante. | …ent, est de quarante-cinq mille six cent cinquante. |
| 0051 | verses[16].french | …e cent cinquante et un mille quatre cents cinquante, distingués par leurs bandes … | …e cent cinquante et un mille quatre cent cinquante, distingués par leurs bandes … |
| 0051 | verses[3].latin | … Judas figet tentoria per turmas exercitus sui : eritque princeps filiorum ejus N… | … Judas figet tentoria per turmas exercitûs sui : eritque princeps filiorum ejus N… |
| 0052 | commentary[1].french_translation | Lors qu'on détendra le Tabernacle, etc. | Lorsqu'on détendra le Tabernacle, etc. |
| 0052 | verses[20].latin | Et cum eis tribus filiorum Manassé, quorum princeps fuit Gamaliel filius P… | Et cum eis tribus filiorum Manasse, quorum princeps fuit Gamaliel filius P… |
| 0052 | verses[21].latin | Cunctusque exercitus pugnatorum ejus, qui nume… | Cunctúsque exercitus pugnatorum ejus, qui nume… |
| 0053 | verses[25].french | …u côté du Septentrion. Ahiezer fils d'Amisaddai en sera le Prince. | …u côté du Septentrion. Ahiezer fils d'Ammisaddaï en sera le Prince. |
| 0053 | verses[25].latin | …um princeps fuit Ahiezer filius Amisaddai, | …um princeps fuit Ahiezer filius Amisaddaï. |
| 0053 | verses[27].latin | Juxta eum fixere tentoria de tribu Aser : quorum princ… | Juxta eum fixêre tentoria de tribu Aser : quorum princ… |
| 0053 | verses[29].latin | De Tribu filiorum Nephtali princeps fuit Ahira filius Enan. | De Tribu filiorum Nephthali princeps fuit Ahira filius Enan. |
| 0053 | verses[32].latin | Hic numerus filiorum Israel, per domos cognationum suarum et turmas divisi exercitus, sexcenta tria millia quingenti quinqu… | Hic numerus filiorum Israël, per domos cognationum suarum et turmas divisi exercitûs, sexcenta tria millia quingenti quinqu… |
| 0053 | verses[33].latin | …utem non sunt numerati inter filios Israel : sic enim præceperat Dominus Moysi. | …utem non sunt numerati inter filios Israël : sic enim præceperat Dominus Moysi. |
| 0053 | verses[34].latin | Feceruntque filii Israel juxta omnia quæ mandaverat Dominus : C… | Fecerúntque filii Israël juxta omnia quæ mandaverat Dominus : C… |
| 0054 | commentary[2].latin_quote | FUNCTI SUNT SACERDOTIO. ELEAZAR ET ITHAMAR CORAM AARON PATRE SU… | FUNCTI SUNT SACERDOTIO ELEAZAR ET ITHAMAR CORAM AARON PATRE SU… |
| 0054 | verses[1].latin | …t generationes Aaron et Moysi, in die qua locutus est Dominus ad Moysen in monte Sinai. | …t generationes Aaron et Moysi, in die quâ locutus est Dominus ad Moysen in monte Sinaï. |
| 0054 | verses[4].latin | Mortui sunt enim Nadab et Abiu, cum offerrent ignem alienum in conspectu D… | Mortui sunt enim Nadab et Abiu, cùm offerrent ignem alienum in conspectu D… |
| 0055 | commentary[2].french_commentary | …furent revêtus de l'honneur du Sacerdoce'et employés à des emplois plus relevés e… | …furent revêtus de l'honneur du Sacerdoce, et employés à des emplois plus relevés e… |
| 0055 | verses[5].latin | Locutusque est Dominus ad Moysen, dicens : | Locutúsque est Dominus ad Moysen, dicens : |
| 0057 | verses[11].latin | Locutusque est Dominus ad Moysen, dicens : | Locutúsque est Dominus ad Moysen, dicens : |
| 0057 | verses[12].latin | Ego tuli Levitas a filiis Israel pro omni primogenito, qui aperit vulvam in filiis Israel, eruntque Levitæ mei. | Ego tuli Levitas à filiis Israël pro omni primogenito, qui aperit vulvam in filiis Israël, erúntque Levitæ mei. |
| 0058 | commentary[1].french_commentary | …èrement gratuit de la part de Dieu, quoi qu'on doive reconnaître que cette famill… | …èrement gratuit de la part de Dieu, quoiqu'on doive reconnaître que cette famill… |
| 0058 | footnotes[(b)].text | …anctificentur, etc. et verset 24. Ascendesque tu et Aaron tecum : sacerdotes aute… | …anctificentur, etc. et verset 24. Ascendésque tu et Aaron tecum : sacerdotes aute… |
| 0059 | commentary[1].french_commentary | …exercer les fonctions du Sacerdoce, quoi qu'elle n'en ait fait aucune fonction pu… | …exercer les fonctions du Sacerdoce, quoiqu'elle n'en ait fait aucune fonction pu… |
| 0059 | verses[13].french | …'est consacré, et est à moi, depuis les bêtes jusqu'aux animaux. Je suis le Seigneu… | …'est consacré, et est à moi, depuis les hommes jusqu'aux animaux. Je suis le Seigneu… |
| 0059 | verses[14].latin | Locutusque est Dominus ad Moysen in deserto Si… | Locutúsque est Dominus ad Moysen in deserto Si… |
| 0059 | verses[18].french | Les fils de Gerson sont, Lebni et Semei. | Les fils de Gerson sont, Lebni et Semeï. |
| 0059 | verses[18].latin | Filii Gerson : Lebni et Semei. | Filii Gerson : Lebni et Semeï. |
| 0059 | verses[21].french | …milles, celle de Lebni, et celle de Semei. | …milles, celle de Lebni, et celle de Semeï. |
| 0059 | verses[21].latin | De Gerson fuere familiæ duæ ; Lebnitica, et Semeitica ; | De Gerson fuêre familiæ duæ ; Lebnitica, et Semeïtica ; |
| 0060 | footnotes[(a)].text | …culo, observantes custodias Domini, ne meriamini, etc. | …culo, observantes custodias Domini, ne moriamini, etc. |
| 0060 | verses[22].latin | Quarum numeratus est populus sexus masculini ab uno mense et supra, septe… | Quarum numeratus est populus sexûs masculini ab uno mense et supra, septe… |
| 0062 | footnotes[(a)].text | Matthieu 2:4 ; 16:21 ; 21:15 et passim. Princeps sacerdotum Caïphe. Matthieu 26:57, 62. Principes Sacerdotum Annas et Caïphe. Luc 3:2. | Principes sacerdotum. Matthieu 2:4 ; 16:21 ; 21:15 et passim. Princeps sacerdotum Caïphas. Matthieu 26:57, 62. Principes Sacerdotum Annas et Caïphas. Luc 3:2. |
| 0062 | verses[30].latin | Princepsque eorum erit Elisaphan filius Oziel … | Princépsque eorum erit Elisaphan filius Oziel … |
| 0062 | verses[31].latin | Et custodient arcam, mensamque et candelabrum, altaria et vasa Sanctuarii, in quibus ministratur, et velum, cunctamque hujuscemodi suppellectilem. | Et custodient arcam, mensámque et candelabrum, altaria et vasa Sanctuarii, in quibus ministratur, et velum, cunctámque hujuscemodi suppellectilem. |
| 0062 | verses[33].latin | At vero de Merari erunt populi Moholitæ et Musi… | At verò de Merari erunt populi Moholitæ et Musi… |
| 0063 | commentary[1].french_commentary | …lques exemplaires : _Six mille deux cents cinquante._ | …lques exemplaires : _Six mille deux cent cinquante._ |
| 0063 | commentary[4].french_commentary | …aient le nombre des Lévites de deux cents soixante et treize. Pour concilier cett… | …aient le nombre des Lévites de deux cent soixante et treize. Pour concilier cett… |
| 0063 | verses[35].french | Leur Prince sera Suriel fils d'Abihaiël. Ils camperont du côté du Septentrion. | Leur Prince sera Suriel fils d'Abihaïel. Ils camperont du côté du Septentrion. |
| 0063 | verses[35].latin | Princeps eorum, Suriel, filius Abihaiël : in plaga Septentrionali castrametabu… | Princeps eorum, Suriel, filius Abihaïel : in plaga Septentrionali castrametabu… |
| 0063 | verses[38].latin | Castrametabuntur ante tabernaculum foederis, id est, ad orientalem plagam, Moyses et Aaron cum filiis suis, habentes custodiam Sanctuarii, in medio filiorum Israel. Quisquis alienus accesserit, morietur… | Castrametabuntur ante tabernaculum fœderis, id est, ad orientalem plagam, Moyses et Aaron cum filiis suis, habentes custodiam Sanctuarii, in medio filiorum Israël. Quisquis alienus accesserit, morietur… |
| 0063 | verses[39].latin | … per familias suas in genere masculino, a mense uno, et supra, fuerunt viginti duo millia. | … per familias suas in genere masculino, à mense uno, et suprà, fuerunt viginti duo millia. |
| 0064 | commentary[1].french_commentary | …e prenant que vingt-deux mille deux cents soixante et treize premiers-nés, pour un million deux cents et huit mille hommes, ce ne sera qu'un … | …e prenant que vingt-deux mille deux cent soixante et treize premiers-nés, pour un million deux cent et huit mille hommes, ce ne sera qu'un … |
| 0064 | verses[40].latin | …inus ad Moysen : Numera primogenitos sexus masculini de filiis Israel, ab uno mense, et supra ; et habebis summam eorum. | …inus ad Moysen : Numera primogenitos sexûs masculini de filiis Israel, ab uno mense, et suprà ; et habebis summam eorum. |
| 0064 | verses[41].latin | Tollesque Levitas mihi pro omni primogenito f… | Tollésque Levitas mihi pro omni primogenito f… |
| 0065 | commentary[1].french_commentary | … le nombre de vingt-deux mille deux cents soixante et treize premiers-nés, ne paraisse trop grand, pour l'espace d'un an, dans une multitude où les uns étaient trop jeunes, et les autres trop vieux pour avoir des enfants, et où plusieurs en avaient déjà, et par conséquent n'eurent plus de premiers-nés, au moins des femmes qu'ils avaient épousées en Égypte. On peut donc s'en tenir à la seconde solution, ou avouer qu'il s'est glissé quelque faute dans les nombres : quoi que ce dernier soit assez difficile à cr… | … le nombre de vingt-deux mille deux cent soixante et treize premiers-nés, ne paraisse trop grand, pour l'espace d'un an, dans une multitude où les uns étaient trop jeunes, et les autres trop vieux pour avoir des enfants, et où plusieurs en avaient déjà, et par conséquent n'eurent plus de premiers-nés, au moins des femmes qu'ils avaient épousées en Égypte. On peut donc s'en tenir à la seconde solution, ou avouer qu'il s'est glissé quelque faute dans les nombres : quoique ce dernier soit assez difficile à cr… |
| 0065 | commentary[2].french_translation | Et pour le rachat de deux cents soixante et treize premiers-nés des Enf… | Et pour le rachat de deux cent soixante et treize premiers-nés des Enf… |
| 0065 | verses[43].latin | Et fuerunt masculi per nomina sua, a mense uno, et supra, viginti duo millia ducenti septuaginta… | Et fuerunt masculi per nomina sua, à mense uno, et suprà, viginti duo millia ducenti septuaginta… |
| 0065 | verses[44].latin | Locutusque est Dominus ad Moysen, dicens : | Locutúsque est Dominus ad Moysen, dicens : |
| 0065 | verses[45].latin | …e Levitas pro primogenitis filiorum Israel, et pecora Levitarum pro pecoribus eorum : eruntque Levitæ mei : ego sum Dominus. | …e Levitas pro primogenitis filiorum Israël, et pecora Levitarum pro pecoribus eorum : erúntque Levitæ mei : ego sum Dominus. |
| 0065 | verses[46].latin | …Levitarum, de primogenitis filiorum Israel, | …Levitarum, de primogenitis filiorum Israël, |
| 0065 | verses[48].latin | Dabisque pecuniam Aaron, et filiis ejus, pre… | Dabísque pecuniam Aaron, et filiis ejus, pre… |
| 0065 | verses[49].latin | … Moyses pecuniam eorum qui fuerant amplius, et quos redemerant a Levitis, | … Moyses pecuniam eorum qui fuerant ampliùs, et quos redemerant à Levitis, |
| 0065 | verses[50].latin | Pro primogenitis filiorum Israel, mille trecentorum sexaginta quinque s… | Pro primogenitis filiorum Israël, mille trecentorum sexaginta quinque s… |
| 0066 | commentary[1].french_commentary | …à vu, le nombre des Lévites de deux cents soixante et treize personnes ; on fut donc obligé de racheter ce nombre de premiers-nés, qui n'avaient pu être échangés contre pareil nombre de Lévites. Mais sur qui tomba la dépense de ce rachat ? Les uns croient qu'on tira au sort, et que ceux à qui le sort tomba, payèrent la somme de cinq sicles. D'autres veulent qu'on ait fait une répartition de toute la somme sur la multitude du peuple, qui la paya en commun. Enfin, il y en a qui disent, qu'on obligea les deux cents soixante et treize derniers premiers-né… | …à vu, le nombre des Lévites de deux cent soixante et treize personnes ; on fut donc obligé de racheter ce nombre de premiers-nés, qui n'avaient pu être échangés contre pareil nombre de Lévites. Mais sur qui tomba la dépense de ce rachat ? Les uns croient qu'on tira au sort, et que ceux à qui le sort tomba, payèrent la somme de cinq sicles. D'autres veulent qu'on ait fait une répartition de toute la somme sur la multitude du peuple, qui la paya en commun. Enfin, il y en a qui disent, qu'on obligea les deux cent soixante et treize derniers premiers-né… |
| 0066 | verses[1].latin | Locutusque est Dominus ad Moysen et Aaron, dic… | Locutúsque est Dominus ad Moysen et Aaron, dic… |
| 0066 | verses[3].latin | A trigesimo anno et supra usque ad quinquagesimum annum, omnium q… | A trigesimo anno et suprà usque ad quinquagesimum annum, omnium q… |
| 0067 | footnotes[(a)].text | …3:24. Qui faciebant opera ministerii domus Domini a viginti annis et supra. | …3:24. Qui faciebant opera ministerii domûs Domini à viginti annis et suprà. |
| 0068 | commentary[1].french_commentary | …a des Interprètes qui voudraient qu'on reformât l'Hébreu de cet endroit sur le Gr… | …a des Interprètes qui voudraient qu'on réformât l'Hébreu de cet endroit sur le Gr… |
| 0069 | verses[6].latin | Et operient rursum velamine janthinarum pellium, extendentque desuper pallium totum hyacinthinum… | Et operient rursùm velamine ianthinarum pellium, extendéntque desuper pallium totum hyacinthinum… |
| 0071 | commentary[2].french_commentary | …pour une perche, ou un bâton ; il faudra-dire qu'on faisait passer ce bâton par d… | …pour une perche, ou un bâton ; il faudra dire qu'on faisait passer ce bâton par d… |
| 0071 | verses[10].latin | Et super omnia ponent operimentum janthinarum pellium : et inducent vectes. | Et super omnia ponent operimentum ianthinarum pellium : et inducent vectes. |
| 0071 | verses[11].french | …endront un voile de peaux violettes, et mettront les bâtons. | …endront un voile de peaux violettes, et ils mettront les bâtons. |
| 0071 | verses[11].latin | …ento ; et extendent desuper operimentum janthinarum pellium, inducentque vectes. | …ento ; et extendent desuper operimentum ianthinarum pellium, inducéntque vectes. |
| 0071 | verses[12].latin | …llio ; et extendent desuper operimentum janthinarum pellium ; inducentque vectes. | …llio ; et extendent desuper operimentum ianthinarum pellium ; inducéntque vectes. |
| 0071 | verses[14].latin | Ponentque cum eo omnia vasa, quibus in ministerio ejus utuntur ; id est, ignium receptacula, fuscinulas ac tridentes, uncinos et batilla. Cuncta vasa altaris operient simul velamine janthinarum pellium, et inducent vectes. | Ponéntque cum eo omnia vasa, quibus in ministerio ejus utuntur ; id est, ignium receptacula, fuscinulas ac tridentes, uncinos et batilla. Cuncta vasa altaris operient simul velamine ianthinarum pellium, et inducent vectes. |
| 0072 | verses[15].latin | Cumque involverint Aaron, et filii ejus Sa… | Cùmque involverint Aaron, et filii ejus Sa… |
| 0073 | verses[16].latin | …uid ad cultum tabernaculi pertinet, omniumque vasorum quæ in sanctuario sunt. | …uid ad cultum tabernaculi pertinet, omniúmque vasorum quæ in sanctuario sunt. |
| 0073 | verses[17].latin | Locutusque est Dominus ad Moysen et Aaron, dic… | Locutúsque est Dominus ad Moysen et Aaron, dic… |
| 0074 | commentary[2].french_commentary | … : ^{(a)} _Qu'ils ne viennent point lors qu'on engloutit le Saint, de peur qu'ils… | … : ^{(a)} _Qu'ils ne viennent point lorsqu'on engloutit le Saint, de peur qu'ils… |
| 0074 | footnotes[(b)].text | Οὐ μὴ εἰσέλθωσιν ἰδεῖν ἐξάπινα τὰ ἅγια, καὶ ἀποθανοῦνται. | Οὐ μὴ εἰσέλθωσιν ἰδεῖν ἐξάπινα τὸ ἅγιον, καὶ ἀποθανοῦνται. |
| 0074 | verses[20].latin | Alii nulla curiositate videant quæ sunt in Sanctua… | Alii nullâ curiositate videant quæ sunt in Sanctua… |
| 0074 | verses[21].latin | Locutusque est Dominus ad Moysen, dicens : | Locutúsque est Dominus ad Moysen, dicens : |
| 0075 | commentary[1].french_translation | Tout ce qui sert a l'Autel. | Tout ce qui sert à l'Autel. |
| 0075 | verses[25].latin | …erimentum aliud, et super omnia velamen janthinum, tentoriumque quod pendet in introitu tabernaculi foederis. | …erimentum aliud, et super omnia velamen ianthinum, tentoriúmque quod pendet in introïtu tabernaculi foederis. |
| 0075 | verses[26].latin | Cortinas atrii, et velum in introitu quod est ante tabernaculum. Omnia quæ… | Cortinas atrii, et velum in introïtu quod est ante tabernaculum. Omnia quæ… |
| 0075 | verses[28].latin | …Gersonitarum in tabernaculo foederis, eruntque sub manu Ithamar filii Aaron sacer… | …Gersonitarum in tabernaculo foederis, erúntque sub manu Ithamar filii Aaron sacer… |
| 0076 | verses[33].french | Voilà l'office des Merarites, et le service qu'ils rendront a… | Voilà l'office des Mérarites, et le service qu'ils rendront a… |
| 0076 | verses[36].french | Et il s'en trouva deux mille sept cents cinquante. | Et il s'en trouva deux mille sept cent cinquante. |
| 0076 | verses[38].french | … familles, et les maisons de leurs pères. | … familles, et les maisons de leurs pères, |
| 0076 | verses[40].french | Et il s'en trouva deux mille six cents trente. | Et il s'en trouva deux mille six cent trente. |
| 0077 | verses[45].french | C'est-là le nombre des enfants de Merari, qui … | C'est là le nombre des enfants de Merari, qui … |
| 0077 | verses[48].french | … tout, au nombre de huit mille cinq cents quatre-vingt. | … tout, au nombre de huit mille cinq cent quatre-vingts. |
| 0078 | commentary[1].french_commentary | …Rabbins distinguent trois sortes de camps ; le camp du Seigneur, qui comprend le … | …Rabbins distinguent trois sortes de camp ; le camp du Seigneur, qui comprend le … |
| 0078 | verses[3].latin | Tam masculum quam feminam ejicite de castris, ne contaminent ea cum habitaverim vobiscum. | Tam masculum quàm feminam ejicite de castris, ne contaminent ea cùm habitaverim vobiscum. |
| 0078 | verses[4].latin | Feceruntque ita filii Israel, et ejecerunt eos extra castra, sicut … | Fecerúntque ita filii Israël, et ejecerunt eos extra castra, sicut … |
| 0078 | verses[5].french | Et le Seigneur parla encore, et lui dit : | Et le Seigneur lui parla encore, et lui dit : |
| 0078 | verses[5].latin | Locutusque est Dominus ad Moysen, dicens : | Locutúsque est Dominus ad Moysen, dicens : |
| 0078 | verses[6].latin | Loquere ad filios Israel : Vir, sive mulier, cum fecerint ex omnibus peccatis, quæ sole… | Loquere ad filios Israël : Vir, sive mulier, cùm fecerint ex omnibus peccatis, quæ sole… |
| 0079 | commentary[1].french_translation | Lors qu'ils auront fait quelques-uns des péch… | Lorsqu'ils auront fait quelques-uns des péch… |
| 0079 | verses[7].latin | …atum suum, et reddent ipsum caput, quintamque partem desuper, ei in quem peccaver… | …atum suum, et reddent ipsum caput, quintámque partem desuper, ei in quem peccaver… |
| 0080 | verses[10].latin | Et quidquid in Sanctuarium offertur a singulis, et traditur manibus Sacerdoti… | Et quidquid in Sanctuarium offertur à singulis, et traditur manibus Sacerdoti… |
| 0080 | verses[11].latin | Locutusque est Dominus ad Moysen : dicens : | Locutúsque est Dominus ad Moysen : dicens : |
| 0080 | verses[12].latin | Loquere ad filios Israel, et dices ad eos : Vir cujus uxor erraverit ; maritumque contemnens, | Loquere ad filios Israël, et dices ad eos : Vir cujus uxor erraverit ; maritúmque contemnens, |
| 0080 | verses[9].latin | …uoque primitiæ, quas offerunt filii Israel, ad sacerdotem pertinent : | …uoque primitiæ, quas offerunt filii Israël, ad sacerdotem pertinent : |
| 0081 | commentary[1].french_commentary | …et qui ne doutait pas de son crime, quoi qu'il n'eût pas en main de quoi la conva… | …et qui ne doutait pas de son crime, quoiqu'il n'eût pas en main de quoi la conva… |
| 0081 | verses[14].latin | …orem suam, quæ vel polluta est, vel falsa suspicione appetitur, | …orem suam, quæ vel polluta est, vel falsâ suspicione appetitur, |
| 0083 | commentary[1].french_commentary | …faisait incontinent sortir, et elle mourrait sur le champ, avec les honteuses cir… | …faisait incontinent sortir, et elle mourait sur le champ, avec les honteuses cir… |
| 0084 | commentary[1].french_commentary | …ue ce nom y fût entièrement dissous et dilayé : il mêlait dans l'eau de la poussi… | …ue ce nom y fût entièrement dissous et délayé : il mêlait dans l'eau de la poussi… |
| 0085 | verses[17].latin | Assumetque aquam sanctam in vase fictili, et p… | Assumétque aquam sanctam in vase fictili, et p… |
| 0085 | verses[18].latin | Cumque steterit mulier in conspectu Domini… | Cúmque steterit mulier in conspectu Domini… |
| 0085 | verses[19].latin | Adjurabitque eam, et dicet : Si non dormivit vir alienus tecum, et si non polluta es deserto mariti thoro, non te nocebunt aquæ istæ amarissimæ, in quas maledicta congessit. | Adjurabítque eam, et dicet : Si non dormivit vir alienus tecum, et si non polluta es deserto mariti thoro, non te nocebunt aquæ istæ amarissimæ, in quas maledicta congessi. |
| 0086 | commentary[2].latin_quote | DET TE DEUS IN MALDICTIONEM, EXEMPLUMQUE CUNCTORUM. | DET TE DEUS IN MALEDICTIONEM, EXEMPLUMQUE CUNCTORUM. |
| 0086 | commentary[4].french_commentary | … dans l'eau. Mais il n'est nullement cert- | … dans l'eau. Mais il n'est nullement cer- |
| 0086 | commentary[4].french_translation | Écrira ces malédictions dans un livre. | Il écrira ces malédictions dans un livre. |
| 0086 | verses[20].latin | Sin autem declinasti a viro tuo, atque polluta es, et concubui… | Sin autem declinasti à viro tuo, atque polluta es, et concubui… |
| 0086 | verses[21].latin | … Det te Dominus in maledictionem, exemplumque cunctorum in populo suo : putrescer… | … Det te Dominus in maledictionem, exemplúmque cunctorum in populo suo : putrescer… |
| 0086 | verses[23].latin | Scribetque Sacerdos in libello ista maledicta,… | Scribétque Sacerdos in libello ista maledicta,… |
| 0087 | verses[24].latin | Et dabit ei bibere. Quas cum exhauserit, | Et dabit ei bibere. Quas cùm exhauserit, |
| 0087 | verses[25].latin | …æ, et elevabit illud coram Domino, imponetque illud super altare : ita dumtaxat ut prius | …æ, et elevabit illud coram Domino, imponétque illud super altare : ita dumtaxat ut priùs |
| 0087 | verses[27].latin | Quas cum biberit, si polluta est et contempto viro adulterii rea, pertransibunt eam aquæ maledictionis, et inflato ventre computrescet femur : eritque mulier in maledictionem, et in exem… | Quas cùm biberit, si polluta est, et contempto viro adulterii rea, pertransibunt eam aquæ maledictionis, et inflato ventre computrescet femur : erítque mulier in maledictionem, et in exem… |
| 0087 | verses[28].latin | Quod si polluta non fuerit, erit innoxia, e… | Quòd si polluta non fuerit, erit innoxia, e… |
| 0087 | verses[29].latin | …t lex Zelotypiæ. Si declinaverit mulier a viro suo, et si polluta fuerit, | …t lex Zelotypiæ. Si declinaverit mulier à viro suo, et si polluta fuerit, |
| 0087 | verses[30].latin | Maritusque zelotypiæ spiritu concitatus, addux… | Maritúsque zelotypiæ spiritu concitatus, addux… |
| 0088 | footnotes[(b)].text | …io si deprehendisses, sine judicio impune necares ; illa te, si adulterares, digi… | …io si deprehendisses, sine judicio impunè necares ; illa te, si adulterares, digi… |
| 0199 | commentary[3].french_commentary | …soir. Moïse dit à Coré, et aux deux cents cinquante Lévites de sa faction, de pré… | …soir. Moïse dit à Coré, et aux deux cent cinquante Lévites de sa faction, de pré… |
| 0321 | commentary[1].french_commentary | …e qui fait un espace d'environ neuf cents cinquante ans. On ne sait pas distincte… | …e qui fait un espace d'environ neuf cent cinquante ans. On ne sait pas distincte… |
| 0325 | commentary[1].french_commentary | dix-huit cents et vingt personnes de moins que celui q… | dix-huit cent et vingt personnes de moins que celui q… |
| 0325 | verses[7].french | …nombre de quarante-trois mille sept cents trente hommes. | …nombre de quarante-trois mille sept cent trente hommes. |
| 0326 | commentary[1].french_translation | Quarante-trois mille sept cents trente. | Quarante-trois mille sept cent trente. |
| 0326 | commentary[3].french_commentary | …la lettre : Le feu consuma les deux cents cinquante hommes ; ^{(c)} _Et ils furen… | …la lettre : Le feu consuma les deux cent cinquante hommes ; ^{(c)} _Et ils furen… |
| 0326 | verses[10].french | …me temps, lorsque le feu brûla deux cents cinquante hommes. Il arriva alors un gr… | …me temps, lorsque le feu brûla deux cent cinquante hommes. Il arriva alors un gr… |
| 0328 | commentary[1].french_commentary | … y en avait quarante-cinq mille six cents cinquante, dans le dénombrement précéde… | … y en avait quarante-cinq mille six cent cinquante, dans le dénombrement précéde… |
| 0332 | commentary[3].french_commentary | …nombre de soixante-trois mille cinq cents cinquante. ^{(c)} Ainsi la différence entre les deux dénombrements, n'est que de dix-huit cents vingt hommes. | …nombre de soixante-trois mille cinq cent cinquante. ^{(c)} Ainsi la différence entre les deux dénombrements, n'est que de dix-huit cent vingt hommes. |
| 0332 | commentary[3].french_translation | Six cents et un mille sept cents trente hommes. | Six cent et un mille sept cent trente hommes. |
| 0332 | verses[51].french | … ayant été achevé, il se trouva six cents et un mille sept cents trente hommes. | … ayant été achevé, il se trouva six cent et un mille sept cent trente hommes. |
| 0371 | commentary[2].french_commentary | …lles qu'on avait prises, fut de six cents soixante-quinze brebis_, c'est-à-dire, … | …lles qu'on avait prises, fut de six cent soixante-quinze brebis_, c'est-à-dire, … |
| 0371 | verses[32].french | …ue l'armée avait pris, était de six cents soixante et quinze mille brebis, | …ue l'armée avait pris, était de six cent soixante et quinze mille brebis, |
| 0372 | commentary[1].french_commentary | …furent hors du camp, _montait à six cents soixante-quinze mille brebis_. Le Chaldéen et le Syriaque : le butin et les autres dépouilles que le peuple avait amassées, se trouvent monter à six cents soixante-quinze mille brebis. | …furent hors du camp, _montait à six cent soixante-quinze mille brebis_. Le Chaldéen et le Syriaque : le butin et les autres dépouilles que le peuple avait amassées, se trouvent monter à six cent soixante-quinze mille brebis. |
| 0372 | verses[36].french | … qui avaient combattu, savoir trois cents trente-sept mille cinq cents brebis, | … qui avaient combattu, savoir trois cent trente-sept mille cinq cents brebis, |
| 0372 | verses[37].french | …éserva pour la part du Seigneur six cents soixante et quinze brebis ; | …éserva pour la part du Seigneur six cent soixante et quinze brebis ; |
| 0372 | verses[43].french | …u peuple, et qui se montait à trois cents trente-sept mille cinq cents brebis, | …u peuple, et qui se montait à trois cent trente-sept mille cinq cents brebis, |
| 0375 | commentary[3].french_translation | Seize mille sept cents cinquante sicles, | Seize mille sept cent cinquante sicles, |
| 0375 | verses[52].french | Qui pesait seize mille sept cents cinquante sicles. | Qui pesait seize mille sept cent cinquante sicles. |
| 0380 | commentary[3].french_commentary | …conquis, soixante et dix mille cinq cents quatre-vingts hommes, outre les femmes, et les enfants au-dessous de vingt ans, puisque ces Tribus se trouvèrent dans le dernier dénombrement contenir le nombre de cent dix mille cinq cents quatre-vingts hommes. ^{(b)} | …conquis, soixante et dix mille cinq cent quatre-vingts hommes, outre les femmes, et les enfants au-dessous de vingt ans, puisque ces Tribus se trouvèrent dans le dernier dénombrement contenir le nombre de cent dix mille cinq cent quatre-vingts hommes. ^{(b)} |
| 0385 | commentary[3].french_commentary | …du, il aurait dû avoir plus de deux cents cinquante ans, ce qui ne paraît pas for… | …du, il aurait dû avoir plus de deux cent cinquante ans, ce qui ne paraît pas for… |

## cb4e4dcb0 Follow the corrected note in a language decision of Numbers

1 fields.

| page | field | before | after |
|---|---|---|---|
| 0062 | language_decisions[0].text | Principes Sacerdotum Annas et Caïphe | Principes Sacerdotum Annas et Caïphas |

## c61ecc972 Finish the agent review of Numbers; place its errata

612 fields.

| page | field | before | after |
|---|---|---|---|
| 0089 | commentary[2].french_commentary | …assure, que le fleuve Olachas, dans la Bythinie, fait sur les par- | …assure, que le fleuve Olachas, dans la Bithynie, fait sur les par- |
| 0090 | verses[1].latin | Locutusque est Dominus ad Moysen, dicens : | Locutúsque est Dominus ad Moysen, dicens : |
| 0090 | verses[2].latin | Loquere ad filios Israel, et dices ad eos : Vir, sive mulier, cum fecerint votum ut sanctificentur, et s… | Loquere ad filios Israël, et dices ad eos : Vir, sive mulier, cùm fecerint votum ut sanctificentur, et s… |
| 0092 | footnotes[(f)].text | Juvénal, Satire 2. | Juvénal, Satire 12. |
| 0094 | commentary[1].french_commentary | …rlant des Indiens : _Quique bibunt tenera dulces ab arundine succos._ Strabon^{(l)} en parle aussi, et il remarque qu'elle enivre comme le vin : _Magastène assure,_ dit-il, _que la canne de su… | …rlant des Indiens : _Quique bibunt tenerâ dulces ab arundine succos._ Strabon^{(l)} en parle aussi, et il remarque qu'elle enivre comme le vin : _Mégasthène assure,_ dit-il, _que la canne de su… |
| 0095 | commentary[1].french_commentary | différent du miel des abeilles ; et quoi que cette canne ne soit pas un arbre fru… | différent du miel des abeilles ; et quoique cette canne ne soit pas un arbre fru… |
| 0095 | commentary[3].french_commentary | … eoque aqua additur, ea vocatur lora, quod lota Acina, ac pro vino operariis datur hieme._ | … eoque aqua additur, ea vocatur lora, quòd lota Acina, ac pro vino operariis datur hyeme._ |
| 0096 | commentary[1].french_translation | Depuis le raisin sec, jusqu'a un pépin. | Depuis le raisin sec, jusqu'à un pépin. |
| 0096 | commentary[1].latin_quote | AB UVA PASSA USQUE AD ACINUM ; | AB UVA PASSA USQUE AD ACINUM. |
| 0097 | verses[10].latin | … duos pullos columbæ Sacerdoti, in introitu foederis testimonii. | … duos pullos columbæ Sacerdoti, in introïtu fœderis testimonii. |
| 0097 | verses[11].latin | Facietque Sacerdos unum pro peccato, et alterum in holocaustum, et deprecabitur pro eo, quia peccavit super mortuo : sanctificabitque caput ejus in die illo : | Faciétque Sacerdos unum pro peccato, et alterum in holocaustum, et deprecabitur pro eo, quia peccavit super mortuo : sanctificabítque caput ejus in die illo : |
| 0097 | verses[9].latin | Sin autem mortuus fuerit subito quispiam coram eo, polluetur caput consecrationis ejus : quod radet illico in eadem die purgationis suæ, et rursum septima. | Sin autem mortuus fuerit subitò quispiam coram eo, polluetur caput consecrationis ejus : quod radet illicò in eadem die purgationis suæ, et rursùm septimâ. |
| 0098 | commentary[2].french_commentary | … ^{(b)} si c'était le Prêtre qui conduisit le Nazaréen à la porte du Tabernacle, … | … ^{(b)} si c'était le Prêtre qui conduisît le Nazaréen à la porte du Tabernacle, … |
| 0098 | footnotes[(a)].text | Nombres 5:3 ; 19:11-12 ; Lévitique 15:13… | Voyez Nombres 5:3 ; 19:11-12 ; Lévitique 15:13… |
| 0098 | verses[13].latin | Ista est lex consecrationis. Cum dies, quos ex voto decreverat, compleb… | Ista est lex consecrationis. Cùm dies, quos ex voto decreverat, compleb… |
| 0098 | verses[16].latin | …am Domino, et faciet tam pro peccato, quam in holocaustum. | …am Domino, et faciet tam pro peccato, quàm in holocaustum. |
| 0098 | verses[17].latin | Arietem vero immolabit hostiam pacificam Domino, off… | Arietem verò immolabit hostiam pacificam Domino, off… |
| 0099 | commentary[2].french_commentary | … de souiller l'Autel par le sang humain ne pouvant lui présenter aucune des part… | … de souiller l'Autel par le sang humain ; ne pouvant lui présenter aucune des part… |
| 0099 | verses[18].latin | …ederis cæsarie consecrationis suæ : tolletque capillos ejus, et ponet super ignem… | …ederis cæsarie consecrationis suæ : tollétque capillos ejus, et ponet super ignem… |
| 0099 | verses[19].latin | Et armum coctum arietis, tortamque absque fermento unam de canistro, et laganum azymum unum, et tradet in manus Nazaræi, postquam rasum fuerit caput ejus. | Et armum coctum arietis, tortámque absque fermento unam de canistro, et laganum azymum unum, et tradet in manus Nazaræi, postquàm rasum fuerit caput ejus. |
| 0099 | verses[20].latin | Susceptaque rursum ab eo, elevabit in conspectu Domini : … | Susceptáque rursùm ab eo, elevabit in conspectu Domini : … |
| 0100 | verses[21].latin | Ista est lex Nazaræi, cum voverit oblationem suam Domino tempore… | Ista est lex Nazaræi, cùm voverit oblationem suam Domino tempore… |
| 0100 | verses[22].latin | Locutusque est Dominus ad Moysen, dicens : | Locutúsque est Dominus ad Moysen, dicens : |
| 0100 | verses[23].latin | …iliis ejus : Sic benedicetis filiis Israel, et dicetis eis : | …iliis ejus : Sic benedicetis filiis Israël, et dicetis eis : |
| 0101 | verses[27].latin | Invocabuntque nomen meum super filios Israel, et ego benedicam eis. | Invocabúntque nomen meum super filios Israël, et ego benedicam eis. |
| 0102 | verses[1].latin | Factum est autem in die qua complevit Moyses tabernaculum, et erexit illud, unxitque et sanctificavit cum omnibus vasis … | Factum est autem in die quâ complevit Moyses tabernaculum, et erexit illud, unxítque et sanctificavit cum omnibus vasis … |
| 0102 | verses[2].latin | Obtulerunt principes Israel, et capita familiarum, qui erant per s… | Obtulerunt principes Israël, et capita familiarum, qui erant per s… |
| 0102 | verses[3].latin | …cum duodecim bobus. Unum plaustrum obtulere duo duces, et unum bovem singuli, obtuleruntque ea in conspectu tabernaculi. | …cum duodecim bobus. Unum plaustrum obtulêre duo duces, et unum bovem singuli, obtulerúntque ea in conspectu tabernaculi. |
| 0103 | commentary[3].french_commentary | …uit bœufs n'étaient pas, à beaucoup près ; capables de porter tout cela. D'ailleur… | …uit bœufs n'étaient pas, à beaucoup près, capables de porter tout cela. D'ailleur… |
| 0103 | verses[6].latin | Itaque cum suscepisset Moyses plaustra et boves, … | Itaque cùm suscepisset Moyses plaustra et boves, … |
| 0103 | verses[8].latin | …t octo boves dedit filiis Merari, secundum officia et cultum suum, sub manu Itham… | …t octo boves dedit filiis Merari, secundùm officia et cultum suum, sub manu Itham… |
| 0104 | commentary[5].french_commentary | … terme de l'original ^{(c)} sur l'Exode : ^{(d)} on a tâché de montrer qu'il signifie un… | … terme de l'original ^{(c)} sur l'Exode ^{(d)} : on a tâché de montrer qu'il signifie un… |
| 0104 | verses[10].latin | …nt duces in dedicationem altaris, die qua unctum est, oblationem suam ante altare… | …nt duces in dedicationem altaris, die quâ unctum est, oblationem suam ante altare… |
| 0104 | verses[12].latin | Primo die obtulit oblationem suam Nahasson filius Aminadab de tribu Juda : | Primo die obtulit oblationem suam Naasson filius Aminadab de tribu Juda : |
| 0104 | verses[13].latin | …pondus Sanctuarii, utrumque plenum simila conspersa oleo in sacrificium : | …pondus Sanctuarii, utrumque plenum similâ conspersâ oleo in sacrificium : |
| 0105 | commentary[1].french_commentary | …proposition, était d'or, et se nommait _Qearah_. ^{(d)} | …proposition, était d'or, et se nommait _Kesoth_ ^{(d)}. |
| 0105 | verses[16].latin | Hircumque pro peccato : | Hircúmque pro peccato : |
| 0105 | verses[18].latin | Secundo die obtulit Nathanäel filius Suar, dux de tribu Issachar, | Secundo die obtulit Nathanaël filius Suar, dux de tribu Issachar, |
| 0106 | verses[19].latin | …pondus Sanctuarii, utrumque plenum simila conspersa oleo in sacrificium : | …pondus Sanctuarii, utrumque plenum similâ conspersâ oleo in sacrificium : |
| 0106 | verses[22].latin | Hircumque pro peccato : | Hircúmque pro peccato : |
| 0106 | verses[23].latin | …niculos quinque. Hæc fuit oblatio Nathanäel filii Suar. | …niculos quinque. Hæc fuit oblatio Nathanaël filii Suar. |
| 0106 | verses[25].latin | …pondus Sanctuarii, utrumque plenum simila conspersa oleo in sacrificium : | …pondus Sanctuarii, utrumque plenum similâ conspersâ oleo in sacrificium : |
| 0106 | verses[28].latin | Hircumque pro peccato : | Hircúmque pro peccato : |
| 0106 | verses[30].latin | …nceps filiorum Ruben, Elisur filius Sedeur, | …nceps filiorum Ruben, Elisur filius Sedeür, |
| 0106 | verses[31].latin | …pondus Sanctuarii, utrumque plenum simila conspersa oleo in sacrificium : | …pondus Sanctuarii, utrumque plenum similâ conspersâ oleo in sacrificium : |
| 0106 | verses[34].latin | Hircumque pro peccato : | Hircúmque pro peccato : |
| 0106 | verses[35].latin | …nque. Hæc fuit oblatio Elisur filii Sedeur. | …nque. Hæc fuit oblatio Elisur filii Sedeür. |
| 0106 | verses[36].latin | …liorum Simeon, Salamiel filius Surisaddai, | …liorum Simeon, Salamiel filius Surisaddaï, |
| 0107 | verses[37].latin | …pondus Sanctuarii, utrumque plenum simila conspersa oleo in sacrificium : | …pondus Sanctuarii, utrumque plenum similâ conspersâ oleo in sacrificium : |
| 0107 | verses[40].latin | Hircumque pro peccato : | Hircúmque pro peccato : |
| 0107 | verses[41].latin | …æc fuit oblatio Salamiel filii Surisaddai. | …æc fuit oblatio Salamiel filii Surisaddaï. |
| 0107 | verses[43].latin | …pondus Sanctuarii, utrumque plenum simila conspersa oleo in sacrificium : | …pondus Sanctuarii, utrumque plenum similâ conspersâ oleo in sacrificium : |
| 0107 | verses[46].latin | Hircumque pro peccato : | Hircúmque pro peccato : |
| 0107 | verses[48].latin | Die septimo princeps filiorum Ephraïm, Elisama filius Ammiud, | Die septimo princeps filiorum Ephraim, Elisama filius Ammiud, |
| 0107 | verses[49].latin | …pondus Sanctuarii, utrumque plenum simila conspersa oleo in sacrificium : | …pondus Sanctuarii, utrumque plenum similâ conspersâ oleo in sacrificium : |
| 0107 | verses[52].latin | Hircumque pro peccato : | Hircúmque pro peccato : |
| 0107 | verses[54].latin | …iorum Manasse, Gamaliel filius Phadassur. | …iorum Manasse, Gamaliel filius Phadassur, |
| 0108 | verses[55].latin | …pondus Sanctuarii, utrumque plenum simila conspersa oleo in sacrificium : | …pondus Sanctuarii, utrumque plenum similâ conspersâ oleo in sacrificium : |
| 0108 | verses[58].latin | Hircumque pro peccato : | Hircúmque pro peccato : |
| 0108 | verses[61].latin | …pondus Sanctuarii, utrumque plenum simila conspersa oleo in sacrificium : | …pondus Sanctuarii, utrumque plenum similâ conspersâ oleo in sacrificium : |
| 0108 | verses[64].latin | Hircumque pro peccato : | Hircúmque pro peccato : |
| 0108 | verses[66].french | Le dixième jour, Ahiezer fils d'Amisaddai, Prince des enfants de Dan, | Le dixième jour, Ahiezer fils d'Ammisaddaï, Prince des enfants de Dan, |
| 0108 | verses[66].latin | Die decimo princeps filiorum Dan, Ahiezer filius Amisaddai, | Die decimo princeps filiorum Dan, Ahieser filius Ammisaddaï, |
| 0108 | verses[67].latin | …pondus Sanctuarii, utrumque plenum simila conspersa oleo in sacrificium : | …pondus Sanctuarii, utrumque plenum similâ conspersâ oleo in sacrificium : |
| 0108 | verses[70].latin | Hircumque pro peccato : | Hircúmque pro peccato : |
| 0108 | verses[71].french | …Ce fut là l'offrande d'Ahiezer fils d'Amisaddai. | …Ce fut là l'offrande d'Ahiezer fils d'Ammisaddaï. |
| 0108 | verses[71].latin | …anniculos quinque. Hæc fuit oblatio Ahiezer filii Amisaddai. | …anniculos quinque. Hæc fuit oblatio Ahieser filii Ammisaddaï. |
| 0109 | commentary[1].french_commentary | …eur de plus de douze cents quarante écus; en prenant le sicle sur le pied de tre… | …eur de plus de douze cents quarante écus ; en prenant le sicle sur le pied de tre… |
| 0109 | commentary[1].french_translation | Deux mille quatre cents sicles,. | Deux mille quatre cents sicles, |
| 0109 | verses[73].latin | …aginta siclos, ad pondus Sanctuarii, utrumque plenum simila conspersa oleo in sacrificium : | …aginta siclos, ad pondus Sanctuarii, utrúmque plenum similâ conspersâ oleo in sacrificium : |
| 0109 | verses[76].latin | Hircumque pro peccato : | Hircúmque pro peccato : |
| 0109 | verses[78].latin | Die duodecimo princeps filiorum Nephtali, Ahira filius Enan, | Die duodecimo princeps filiorum Nephthali, Ahira filius Enan, |
| 0109 | verses[79].latin | …pondus Sanctuarii, utrumque plenum simila oleo conspersa in sacrificium : | …pondus Sanctuarii, utrumque plenum similâ oleo conspersâ in sacrificium : |
| 0109 | verses[82].latin | Hircumque pro peccato : | Hircúmque pro peccato : |
| 0109 | verses[84].latin | Hæc in dedicatione altaris oblata sunt a principibus Israel, in die qua consecratum est : acetabul… | Hæc in dedicatione altaris oblata sunt à principibus Israël, in die qua consecratum est : acetabul… |
| 0110 | verses[2].latin | Loquere Aaron et dices ad eum : Cum posueris septem lucernas, candelabrum in australi parte erigatur. Hoc igitur præcipe ut lucernæ contra boream e regione respiciant ad mensam panum prop… | Loquere Aaron et dices ad eum : Cùm posueris septem lucernas, candelabrum in australi parte erigatur. Hoc igitur præcipe ut lucernæ contra boream è regione respiciant ad mensam panum prop… |
| 0110 | verses[89].latin | Cumque ingrederetur Moyses tabernaculum foederis, ut consuleret oraculum, audiebat … | Cùmque ingrederetur Moyses tabernaculum fœderis, ut consuleret oraculum, audiebat … |
| 0111 | verses[4].latin | …, ex auro ductili, tam medius stipes, quam cuncta quæ ex utroque calamorum latere… | …, ex auro ductili, tam medius stipes, quàm cuncta quæ ex utroque calamorum latere… |
| 0111 | verses[6].latin | Tolle Levitas de medio filiorum Israel, et purificabis eos. | Tolle Levitas de medio filiorum Israël, et purificabis eos. |
| 0111 | verses[7].latin | Juxta hunc ritum : Aspergantur aqua lustrationis, et radant omnes pilos carnis suæ. Cumque laverint vestimenta sua, et mundati… | Juxta hunc ritum : Aspergantur aquâ lustrationis, et radant omnes pilos carnis suæ. Cùmque laverint vestimenta sua, et mundati… |
| 0112 | verses[10].latin | Cumque Levitæ fuerint coram Domino, ponent filii Israel manus suas super eos. | Cùmque Levitæ fuerint coram Domino, ponent filii Israel manùs suas super eos. |
| 0112 | verses[11].latin | …aron Levitas, munus in conspectu Domini a filiis Israel, ut serviant in ministeri… | …aron Levitas, munus in conspectu Domini à filiis Israel, ut serviant in ministeri… |
| 0112 | verses[9].latin | …tas coram tabernaculo foederis, convocata omni multitudine filiorum Israel. | …tas coram tabernaculo foederis, convocatâ omni multitudine filiorum Israel. |
| 0113 | footnotes[(c)].text | …quippe faciliori ritu sanctificantur, quam sacerdotes. | …quippe faciliori ritu sanctificantur, quàm sacerdotes. |
| 0113 | verses[12].latin | …ue ponent manus suas super capita boum, e quibus unum facies pro peccato, et alte… | …ue ponent manus suas super capita boum, è quibus unum facies pro peccato, et alte… |
| 0113 | verses[13].latin | Statuesque Levitas in conspectu Aaron et filiorum ejus, et consecrabis oblatos Domino. | Statuésque Levitas in conspectu Aaron et filiorum ejus, et consecrabis oblatos Domino, |
| 0113 | verses[14].latin | Ac separabis de medio filiorum Israel, ut sint mei. | Ac separabis de medio filiorum Israël, ut sint mei. |
| 0114 | commentary[2].french_commentary | …t dont le Peuple ne pourrait s'acquitter ; sans s'attirer des châtiments de la par… | …t dont le Peuple ne pourrait s'acquitter, sans s'attirer des châtiments de la par… |
| 0114 | verses[15].latin | … tabernaculum foederis, ut serviant mihi Sicque purificabis et consecrabis eos i… | … tabernaculum foederis, ut serviant mihi. Sicque purificabis et consecrabis eos i… |
| 0114 | verses[20].latin | …is multitudo filiorum Israel super Levitas, quæ præceperat Dominus Moysi : | …is multitudo filiorum Israel super Levitis, quæ præceperat Dominus Moysi : |
| 0115 | commentary[1].french_commentary | … premiers-nés ; en la place des premiers nez d'Israël. | … premiers-nés ; en la place des premiers-nés d'Israël. |
| 0116 | verses[1].latin | Locutusque est Dominus ad Moysen in deserto Si… | Locutúsque est Dominus ad Moysen in deserto Si… |
| 0116 | verses[2].latin | Faciant filii Israel phase in tempore suo, | Faciant filii Israël phase in tempore suo, |
| 0117 | commentary[2].french_commentary | … selon sa comparaison, (_ou son jugement. Et au verset 14. ^{(d)} au lieu de com… | … selon sa comparaison, (_ou son jugement). Et au verset 14. ^{(d)} au lieu de com… |
| 0117 | verses[3].latin | … mensis hujus ad vesperam, juxta omnes ceremonias et justificationes ejus. | … mensis hujus ad vesperam, juxta omnes cæremonias et justificationes ejus. |
| 0117 | verses[4].latin | Præcepitque Moyses filiis Israel ut facerent Phase. | Præcepítque Moyses filiis Israël ut facerent Phase. |
| 0117 | verses[5].latin | …verat Dominus Moysi, fecerunt filii Israel. | …verat Dominus Moysi, fecerunt filii Israël. |
| 0117 | verses[7].latin | … Domino in tempore suo inter filios Israel ? | … Domino in tempore suo inter filios Israël ? |
| 0118 | verses[10].latin | Loquere filiis Israel : Homo qui fuerit immundus super anima… | Loquere filiis Israël : Homo qui fuerit immundus super anima… |
| 0118 | verses[8].latin | …ibus respondit Moyses : State, ut consulám quid præcipiat Dominus de vobis. | …ibus respondit Moyses : State, ut consulam quid præcipiat Dominus de vobis. |
| 0118 | verses[9].latin | Locutusque est Dominus ad Moysen, dicens : | Locutúsque est Dominus ad Moysen, dicens : |
| 0119 | commentary[2].french_commentary | …sté à des funérailles, et touché un mort. De plus ceux qui seront en voyage, et loin de leur pays, ne feront la Pâque qu'au quatorzième jour du second mois, lorsqu'ils seront arrivés au lieu que le Seigneur aura choisi. Les Septante marquent que non seulement ceux qui sont éloignés de leur pays, ^{(b)} mais ceux mêmes qui sont dans la terre d'Israël, mais trop éloignés du lieu où se célèbre la Pâque, pourront la faire au second mois. Les Rabbins fixent à quinze milles, ou quinze lieues de Jérusalem, la distance qui exemptait de faire la première Pâque. Mais suivant cette opinion, il y aurait eu un grand nombre d'Israélites qui ne l'eussent pas fait ; puisque la terre promise avait plus de 60 lieues de long, et plus de 30 de large. Ces Docteurs^{(c)} ajoutent que si tout le peuple, ou la plus grande partie _du peuple_, avait contracté quelque impureté, qui dût les empêcher de faire la première Pâque, il ne laissaient pas pour cela de la faire… | …sté à des funérailles, et touché un mort : de plus ceux qui seront en voyage, et loin de leur pays, ne feront la Pâque qu'au quatorzième jour du second mois, lorsqu'ils seront arrivés au lieu que le Seigneur aura choisi. Les Septante marquent que non seulement ceux qui sont éloignés de leur pays, ^{(b)} mais ceux mêmes qui sont dans la terre d'Israël, mais trop éloignés du lieu où se célèbre la Pâque, pourront la faire au second mois. Les Rabbins fixent à quinze milles, ou quinze lieues de Jérusalem, la distance qui exemptait de faire la première Pâque. Mais suivant cette opinion, il y aurait eu un grand nombre d'Israélites qui ne l'eussent pas fait ; puisque la terre promise avait plus de 60 lieues de long, et plus de 30 de large. Ces Docteurs^{(c)} ajoutent que si tout le peuple, ou la plus grande partie _du peuple_, avait contracté quelque impureté, qui dût les empêcher de faire la première Pâque, ils ne laissaient pas pour cela de la faire… |
| 0119 | footnotes[(b)].text | Ἢ ἐν ὁδῷ μακρᾷ ὑμῖν, ἢ ἐν ταῖς γενεαῖς ὑμῶν. | Ἢ ἐν ὁδῷ μακρὰν ὑμῖν, ἢ ἐν ταῖς γενεαῖς ὑμῶν. |
| 0119 | verses[12].latin | Non relinquent ex eo quidpiam usque mane, et os ejus non confringent, omnem ritu… | Non relinquent ex eo quidpiam usque manè, et os ejus non confringent, omnem ritu… |
| 0120 | verses[14].latin | …t apud vos, facient phase Domino juxta ceremonias et justificationes ejus. Præceptum idem erit apud vos tam advenæ quam indigene. | …t apud vos, facient phase Domino juxta cæremonias et justificationes ejus. Præceptum idem erit apud vos tam advenæ quàm indigenæ. |
| 0121 | verses[15].latin | Igitur die qua erectum est tabernaculum, operuit illud nubes. A vespere autem super tentorium erat quasi species ignis usque mane. | Igitur die quâ erectum est tabernaculum, operuit illud nubes. A vespere autem super tentorium erat quasi species ignis usque manè. |
| 0121 | verses[17].latin | Cumque ablata fuisset nubes, quæ tabernaculum protegebat, tunc proficiscebantur filii Israel : et in loco ubi stetisset nubes, ibi … | Cùmque ablata fuisset nubes, quæ tabernaculum protegebat, tunc proficiscebantur filii Israël : et in loco ubi stetisset nubes, ibi … |
| 0121 | verses[19].latin | …re maneret super illud, erant filii Israel in excubiis Domini, et non proficisceb… | …re maneret super illud, erant filii Israël in excubiis Domini, et non proficisceb… |
| 0122 | verses[20].french | …emps qu'elle demeurait sur le Tabernacle, Ils dressaient leurs tentes au commande… | …emps qu'elle demeurait sur le Tabernacle. Ils dressaient leurs tentes au commande… |
| 0122 | verses[21].latin | Si fuisset nubes a vespere usque mane, et statim diluculo tabernaculum reliqu… | Si fuisset nubes à vespere usque manè, et statim diluculo tabernaculum reliqu… |
| 0123 | commentary[1].french_commentary | …lites demeuraient aussi campés, (verset 10.) Et lorsqu'elle y était des jours de … | …lites demeuraient aussi campés, (verset 20.) Et lorsqu'elle y était des jours de … |
| 0123 | verses[22].latin | Si vero biduo, aut uno mense, vel longiori tempore fuisset super tabernaculum, manebant filii Israel in eodem loco, et non proficiscebantur… | Si verò biduo, aut uno mense, vel longiori tempore fuisset super tabernaculum, manebant filii Israël in eodem loco, et non proficiscebantur… |
| 0124 | verses[1].latin | Locutusque est Dominus ad Moysen, dicens : | Locutúsque est Dominus ad Moysen, dicens : |
| 0124 | verses[23].latin | … per verbum illius proficiscebantur : erantque in excubiis Domini, juxta imperium… | … per verbum illius proficiscebantur : erántque in excubiis Domini, juxta imperium… |
| 0125 | commentary[2].french_commentary | Lors qu'on sonnait des deux trompettes, et d'… | Lorsqu'on sonnait des deux trompettes, et d'… |
| 0125 | verses[3].latin | Cumque increpueris tubis, congregabitur ad te omnis turba ad ostium tabernaculi foederis. | Cùmque increpueris tubis, congregabitur ad te omnis turba ad ostium tabernaculi fœderis. |
| 0125 | verses[4].latin | …e principes, et capita multitudinis Israel. | …e principes, et capita multitudinis Israël. |
| 0126 | verses[9].latin | …estra contra hostes, qui dimicant adversum vos, clangetis ululantibus tubis, et e… | …estra contra hostes, qui dimicant adversùm vos, clangetis ululantibus tubis, et e… |
| 0127 | commentary[2].french_commentary | …ns toutes les guerres que vous ferez, au dedans ou au dehors de votre pays. | …ns toutes les guerres que vous ferez, au-dedans ou au-dehors de votre pays. |
| 0127 | commentary[4].french_commentary | …mon, ^{(d)} il y avait jusqu'à six-vingt Prêtres qui sonnaient de la trompette, … | …mon, ^{(d)} il y avait jusqu'à six-vingts Prêtres qui sonnaient de la trompette, … |
| 0127 | footnotes[(b)].text | וביום שמחתכם | ביום שמחתכם |
| 0128 | footnotes[(a)].text | Deutéronome 1:7-8. | Deutéronome 1:6-8. |
| 0128 | verses[11].latin | Anno secundo, mense secundo, vigesima die mensis, elevata est nubes de tabernaculo foederis : | Anno secundo, mense secundo, vigesimâ die mensis, elevata est nubes de tabernaculo fœderis : |
| 0128 | verses[12].latin | Profectique sunt filii Israel per turmas suas de deserto Sinaï, et r… | Profectique sunt filii Israël per turmas suas de deserto Sinaï, et r… |
| 0128 | verses[13].latin | Moveruntque castra primi, juxta imperium Domin… | Moverúntque castra primi, juxta imperium Domin… |
| 0129 | verses[18].latin | … quorum princeps erat Elisur filius Sedeur. | … quorum princeps erat Elisur filius Sedeür. |
| 0129 | verses[19].latin | … princeps fuit Salamiel filius Surisaddai. | … princeps fuit Salamiel filius Surisaddaï. |
| 0129 | verses[20].latin | Porro in tribu Gad erat princeps Eliasaph fil… | Porrò in tribu Gad erat princeps Eliasaph fil… |
| 0130 | verses[25].french | …chacun dans sa bande, Ahiezer, fils d'Amisaddai, était le Prince de leur armée. | …chacun dans sa bande, Ahiezer, fils d'Ammisaddai, était le Prince de leur armée. |
| 0130 | verses[25].latin | …xercitu princeps fuit Ahiezer, filius Amisaddai. | …xercitu princeps fuit Ahiezer, filius Ammisaddaï. |
| 0130 | verses[27].latin | Et in tribu filiorum Nephtali, princeps fuit Ahira filius Enan. | Et in tribu filiorum Nephthali, princeps fuit Ahira filius Enan. |
| 0130 | verses[28].latin | …nt castra, et profectiones filiorum Israel per turmas suas, quando egrediebantur. | …nt castra, et profectiones filiorum Israël per turmas suas, quando egrediebantur. |
| 0130 | verses[29].latin | …s tibi ; quia Dominus bona promisit Israeli. | …s tibi ; quia Dominus bona promisit Israëli. |
| 0131 | verses[32].latin | Cumque nobiscum veneris, quidquid optimum … | Cúmque nobiscum veneris, quidquid optimum … |
| 0132 | verses[33].latin | …o de Monte Domini viam trium dierum, arcaque foederis Domini præcedebat eos, per dies tr… | …o de Monte Domini viam trium dierum, arcáque fœderis Domini præcedebat eos, per dies tr… |
| 0132 | verses[34].latin | … quoque Domini super eos erat per diem cum incederent. | … quoque Domini super eos erat per diem cùm incederent. |
| 0132 | verses[35].latin | Cumque elevaretur arca, dicebat Moyses : Surge Domine, et dissipentur inimici tui, et fugiant qui oderunt te, a facie tua. | Cúmque elevaretur arca, dicebat Moyses : Surge Domine, et dissipentur inimici tui, et fugiant qui oderunt te, à facie tua. |
| 0133 | commentary[1].french_commentary | Ordres, de contenir leurs troupes dans le… | ordres, de contenir leurs troupes dans le… |
| 0134 | verses[2].latin | Cumque clamasset populus ad Moysen, oravit… | Cúmque clamasset populus ad Moysen, oravit… |
| 0134 | verses[3].latin | Vocavitque nomen loci illius, Incensio : eo quod incensus fuisset contra eos ignis Domi… | Vocavítque nomen loci illius, Incensio : eò quòd incensus fuisset contra eos ignis Domi… |
| 0135 | commentary[2].french_commentary | …^{(a)} _Et une multitude de gens ramassée qui était parmi le peuple, se laissa al… | …^{(a)} _Et une multitude de gens ramassés qui était parmi le peuple, se laissa al… |
| 0136 | commentary[2].french_commentary | …s Égyptiens se soient absolument abstenu de poissons. Moïse a déterminé dans le … | …s Égyptiens se soient absolument abstenus de poissons. Moïse a déterminé dans le … |
| 0136 | verses[5].latin | …obis veniunt cucumeres, et pepones, porrique et cepe, et allia. | …obis veniunt cucumeres, et pepones, porríque et cepe, et allia. |
| 0137 | commentary[1].french_commentary | …septentrionales. Manger du concombre crud avec du lait aigre, est un des mets les… | …septentrionales. Manger du concombre cru avec du lait aigre, est un des mets les… |
| 0138 | commentary[2].french_commentary | …ue sa honte lui est toujours présente, _tota die verecundia mea contra me est._ O… | …ue sa honte lui est toujours présente, _Tota die verecundia mea contra me est._ O… |
| 0139 | commentary[1].french_commentary | …orant, lorsqu'on le brûlait : ainsi il voudrait peut-être mieux dire, qu'il y ava… | …orant, lorsqu'on le brûlait : ainsi il vaudrait peut-être mieux dire, qu'il y ava… |
| 0139 | commentary[2].french_commentary | …ur de la Vulgate, ont pris l'Hébreu _Leshad_, comme un nom d'une espèce de pain … | …ur de la Vulgate, ont pris l'Hébreu _Leschad_, comme un nom d'une espèce de pain … |
| 0139 | verses[8].latin | Circuibatque populus, et colligens illud, frangebat mola, sive terebat in mortario, coquens in o… | Circuibátque populus, et colligens illud, frangebat molâ, sive terebat in mortario, coquens in o… |
| 0139 | verses[9].french | …e camp, pendant la nuit, la manne y tomboit aussi en même temps. | …e camp, pendant la nuit, la manne y tombait aussi en même temps. |
| 0139 | verses[9].latin | Cumque descenderet nocte super castra ros,… | Cúmque descenderet nocte super castra ros,… |
| 0140 | verses[10].latin | …rii sui. Iratusque est furor Domini valde : sed et Moysi intoleranda res visa est… | …rii sui. Iratusque est furor Domini valdè : sed et Moysi intoleranda res visa est… |
| 0140 | verses[11].latin | Et ait ad Dominum : Cur afflixisti servum tuum ? quare non inv… | Et ait ad Dominum : Cùr afflixisti servum tuum ? quare non inv… |
| 0141 | verses[16].latin | … eos ad ostium tabernaculi fœderis, faciesque ibi stare tecum. | … eos ad ostium tabernaculi fœderis, faciésque ibi stare tecum. |
| 0142 | verses[17].latin | … tecum onus populi, et non tu solus graveris. | … tecum onus populi, et non tu solus gravêris. |
| 0143 | commentary[1].french_commentary | …uffre la moindre diminution de la grâce ; et que plusieurs Prêtres reçoivent l'Ordination, sans que la grâce de celui qui les ordonne, soit en aucune sorte diminuée ou affaiblie : ainsi Moïse communiqua de son esprit aux soixante et dix Anciens, sans que lui-même souffrît le moindre déchet. Et ce que Dieu lui dit : _j'ôterai de dessus vous de l'Esprit que vous avez_, marque assez bien, selon la remarque du même Père, que ce Législateur avait des grâces suffisantes pour l'emploi qui lui avait été confié, et qu'il n'avait pas besoin d'aucun secours étranger pour s'en acquitter. Selden ^{(a)} fait voir que les Juifs, par l'Esprit dont il est parlé ici, n'entendent pas le Saint Esprit, la troisième Personne de la Trin… | …uffre la moindre diminution de la grâce de Jésus-Christ ; et que plusieurs Prêtres reçoivent l'Ordination, sans que la grâce de Jésus-Christ soit en aucune sorte diminuée ou affaiblie : ainsi Moïse communiqua de son esprit aux soixante et dix Anciens, sans que lui-même souffrît le moindre déchet. Et ce que Dieu lui dit : _j'ôterai de dessus vous de l'Esprit que vous avez_, marque assez bien, selon la remarque du même Père, que ce Législateur avait des grâces suffisantes pour l'emploi qui lui avait été confié, et qu'il n'avait pas besoin d'aucun secours étranger pour s'en acquitter. Selden ^{(a)} fait voir que les Juifs, par l'Esprit dont il est parlé ici, n'entendent pas le Saint-Esprit, la troisième Personne de la Trin… |
| 0143 | verses[20].french | …sa présence, en disant : Pourquoi sommes nous sortis de l'Égypte ? | …sa présence, en disant : Pourquoi sommes-nous sortis de l'Égypte ? |
| 0144 | commentary[3].french_translation | Six cents mille hommes de pied. | Six cent mille hommes de pied. |
| 0144 | verses[21].french | …_au Seigneur :_ Ce peuple est de six cens mille hommes de pied, et vous dites : J… | …_au Seigneur :_ Ce peuple est de six cent mille hommes de pied, et vous dites : J… |
| 0146 | commentary[2].french_commentary | …ue quelques affaires les avaient empêché de se trouver au Tabernacle, ou enfin, … | …ue quelques affaires les avaient empêchés de se trouver au Tabernacle, ou enfin, … |
| 0147 | verses[30].latin | Reversusque est Moyses, et majores natu Israël … | Reversúsque est Moyses, et majores natu Israël … |
| 0148 | commentary[1].french_commentary | …p des Israélites : mais la manière dont y elle est racontée, donne lieu à des difficul… | …p des Israélites : mais la manière dont elle y est racontée, donne lieu à des difficul… |
| 0149 | commentary[2].french_commentary | …, de la nourriture pour cent jours. 2°. il remarque qu'on peut traduire l'Hébreu … | …, de la nourriture pour cent jours. 2°. Il remarque qu'on peut traduire l'Hébreu … |
| 0149 | footnotes[(c)].text | הממעיט אסף עשרה חמרים | הממעיט אסף עשרת חמרים |
| 0151 | footnotes[(c)].text | Nombres 11:21. Voyez Cornelius a Lapide et Bochart… | Psaume 77:21. Voyez Cornelius a Lapide et Bochart… |
| 0151 | verses[34].latin | Vocatusque est ille locus, Sepulchra concupisc… | Vocatúsque est ille locus, Sepulchra concupisc… |
| 0152 | commentary[1].french_commentary | …tiquer par le Législateur lui-même, quoi qu'il eût défendu ces sortes de mariages… | …tiquer par le Législateur lui-même, quoiqu'il eût défendu ces sortes de mariages… |
| 0152 | verses[1].latin | Locútaque est Maria et Aaron contra Moysen pro… | Locutáque est Maria et Aaron contra Moysen pro… |
| 0153 | commentary[1].french_commentary | …ntre les Éthiopiens, et avant qu'il se fut retiré à Madian, et qu'il eût épousé S… | …ntre les Éthiopiens, et avant qu'il se fût retiré à Madian, et qu'il eût épousé S… |
| 0154 | commentary[1].french_commentary | …, qui veut se vanter de sa modestie même : Mais on doit considérer ici Moïse, comm… | …, qui veut se vanter de sa modestie même. Mais on doit considérer ici Moïse, comm… |
| 0154 | commentary[4].french_commentary | L'Hébreu : ^{(b)} _Il est Néeman'dans toute ma maison._ On croit | L'Hébreu : ^{(b)} _Il est Néeman dans toute ma maison._ On croit |
| 0154 | verses[5].latin | …aculi, vocans Aaron et Mariam. Qui cùm issent, | …aculi, vocans Aaron et Mariam. Qui cùm iissent, |
| 0155 | verses[10].latin | …andens leprâ quasi nix. Cùmque respexissset eam Aaron, et vidisset perfusam leprâ… | …andens leprâ quasi nix. Cùmque respexisset eam Aaron, et vidisset perfusam leprâ… |
| 0155 | verses[9].latin | Iratusque contra eos, abiit : | Iratúsque contra eos, abiit : |
| 0157 | commentary[1].french_commentary | …éjà exténuée d'une manière fort sensible : L'Hébreu^{(a)} fait un sens assez différent de la Vulgate : _Qu'elle ne soit pas, je vous prie, comme un avorton ; dont la moitié de la chair est consumée… | …éjà exténuée d'une manière fort sensible. L'Hébreu^{(a)} fait un sens assez différent de la Vulgate : _Qu'elle ne soit pas, je vous prie, comme un avorton, dont la moitié de la chair est consumée… |
| 0157 | verses[14].french | …ns sept jours couverte de confusion ? Quelle demeure donc pendant sept jours hor… | …ns sept jours couverte de confusion ? Qu'elle demeure donc pendant sept jours hor… |
| 0158 | verses[1].latin | Profectusque est populus de Haseroth, fixis tent… | Profectúsque est populus de Haseroth, fixis tent… |
| 0159 | commentary[1].french_commentary | …s'arrêtèrent après être sorti de Hazerot, mais dans le Chapitre 33:19 il le nomme, _Rethma_. Ce lieu était dans le désert de Pharan, aussi bien que Cadés-Barné, où l'on se rendit les jours suivants. Barradius veut même, que Rethma ait été le nom de cette partie du désert de Pharan, où était Cadés-Barné. Mais nous ne voyons aucun inconvénient à distinguer ces deux mansions. Le Texte Samaritain met ici un assez long passage, tiré apparemment du Chapitre 1:20-22 du Deutéronome, où Moïse raconte qu'étant arrivé à Cadés-Barné, sur les frontières du pays de C… | …s'arrêtèrent après être sorti de Hazeroth, mais dans le Chapitre 33:19 il le nomme, _Rethma_. Ce lieu était dans le désert de Pharan, aussi bien que Cadès-Barné, où l'on se rendit les jours suivants. Barradius veut même, que Rethma ait été le nom de cette partie du désert de Pharan, où était Cadès-Barné. Mais nous ne voyons aucun inconvénient à distinguer ces deux mansions. Le Texte Samaritain met ici un assez long passage, tiré apparemment du Chapitre 1:20-22 du Deutéronome, où Moïse raconte qu'étant arrivé à Cadès-Barné, sur les frontières du pays de C… |
| 0160 | commentary[6].french_commentary | Les Septante : _Gondiel_. | Les Septante : _Goudiel_. |
| 0160 | verses[14].latin | De Tribu Aser, Sthur filium Michael. | De Tribu Aser, Sthur filium Michaël. |
| 0161 | commentary[2].french_commentary | …s serez parvenus aux montagnes, considérés quelle est cette Terre_. J'aimerais mie… | …s serez parvenus aux montagnes, considérez quelle est cette Terre_. J'aimerais mie… |
| 0161 | verses[18].latin | …eos : Ascendite per meridianam plagam. Cumque veneritis ad montes, | …eos : Ascendite per meridianam plagam. Cùmque veneritis ad montes, |
| 0162 | commentary[1].french_commentary | …oïse donne des ordres fort étendus, quoi qu'il parlât à des hommes intelligents, … | …oïse donne des ordres fort étendus, quoiqu'il parlât à des hommes intelligents, … |
| 0162 | verses[21].french | …ns arbres. Ayez bon courage, et apportez nous des fruits de la terre. Or c'était … | …ns arbres. Ayez bon courage, et apportez-nous des fruits de la terre. Or c'était … |
| 0164 | commentary[3].french_commentary | …en passant la vanité des Égyptiens, qui se vantaient partout l'antiquité de leurs v… | …en passant la vanité des Égyptiens, qui vantaient partout l'antiquité de leurs v… |
| 0164 | footnotes[(a)].text | …. Cariath-Arbée, Patris Enac, ipsa est Hébron. | …. Cariath-Arbée, Patris Enac, ipsa est Hebron. |
| 0164 | verses[23].latin | Ascenderuntque ad meridiem : et venerunt in Hebron, ubi erant Achiman et Sisai et Tholomai filii Enac. Nam Hebron septem annis ant… | Ascenderúntque ad meridiem : et venerunt in Hebron, ubi erant Achiman et Sisaï et Tholomaï filii Enac. Nam Hebron septem annis ant… |
| 0164 | verses[24].latin | Pergentesque usque ad Torrentem botri, abscideru… | Pergentésque usque ad Torrentem botri, abscideru… |
| 0166 | footnotes[(b)].text | Forster. in Lexico ad vocem אשכול | Forster. in Lexico ad vocem אשכל |
| 0169 | verses[33].latin | Detraxeruntque Terræ, quam inspexerant, apud fili… | Detraxerúntque Terræ, quam inspexerant, apud fili… |
| 0170 | commentary[1].french_commentary | … marquer un mauvais pays, dangereux, mal-sain. Oleaster croit qu'ils veulent dire, que cette terre ne fournissait pas abondamment de quoi nourrir ses habitants ; mais les fruits qu'ils en avaient rapportés, réfutent assez ce sentiment. D'autres veulent que cette façon de parler se dise d'un pays exposé à des guerres continuelles, soit civiles, soit étrangères. La terre de Canaan était pleine de peuples belliqueux, et violents ; elle était environnée de nations qui faisaient, pour ainsi dire, métier de brigandage, et de violence : tels étaient les Arabes, les Amalécites, les Iduméens. Enfin la plupart^{(a)} semblent prendre ces paroles, _La terre dévore ses habitants_, d'un mauvais air, d'un pays mal-sain. Quelques Hébreux veulent même nous… | … marquer un mauvais pays, dangereux, malsain. Oleaster croit qu'ils veulent dire, que cette terre ne fournissait pas abondamment de quoi nourrir ses habitants ; mais les fruits qu'ils en avaient rapportés, réfutent assez ce sentiment. D'autres veulent que cette façon de parler se dise d'un pays exposé à des guerres continuelles, soit civiles, soit étrangères. La terre de Canaan était pleine de peuples belliqueux, et violents ; elle était environnée de nations qui faisaient, pour ainsi dire, métier de brigandage, et de violence : tels étaient les Arabes, les Amalécites, les Iduméens. Enfin la plupart^{(a)} semblent prendre ces paroles, _La terre dévore ses habitants_, d'un mauvais air, d'un pays malsain. Quelques Hébreux veulent même nous… |
| 0174 | commentary[1].french_commentary | … Terra quam lustravimus, terra bona valde valde._ | … Terra quam lustravimus, terra bona valdè valdè._ |
| 0174 | commentary[2].french_commentary | …es Grecs disent :^{(c)} _Manger tout cruds._ | …es Grecs disent :^{(c)} _Manger tout crus._ |
| 0175 | footnotes[(c)].text | …את העם הזה מקרבו ויאמרו אל היושב הארץ הזות שמעו כי אתה יהוה בקרב העם | …את העם הזה מקרבו ויאמרו אל היושב הארץ הזאת שמעו כי אתה יהוה בקרב העם |
| 0176 | verses[14].latin | …abitatores Terræ hujus, qui audierunt quod tu, Domine, in populo isto sis, et fac… | …abitatores Terræ hujus, qui audierunt quòd tu, Domine, in populo isto sis, et fac… |
| 0176 | verses[16].latin | …um in terram, pro qua juraverat : idcirco occidit eos in solitudine. | …um in terram, pro qua juraverat : idcircò occidit eos in solitudine. |
| 0177 | commentary[1].french_commentary | … lui-même. Nullus apud te per se innocents est._ | … lui-même. Nullus apud te per se innocens est._ |
| 0177 | commentary[3].french_commentary | … première, ^{(f)} sur la Mer Rouge, lors qu'ils virent paraître l'Armée de Pharaon. La seconde ^{(g)} à Mara, lors qu'ils manquèrent d'eau douce. La troisième dans le désert de Sin, ^{(h)} lors que Dieu leur donna la manne. La quatrième, ^{(i)} lors que quel- | … première, ^{(f)} sur la Mer Rouge, lorsqu'ils virent paraître l'Armée de Pharaon. La seconde ^{(g)} à Mara, lorsqu'ils manquèrent d'eau douce. La troisième dans le désert de Sin, ^{(h)} lorsque Dieu leur donna la manne. La quatrième, ^{(i)} lorsque quel- |
| 0178 | commentary[1].french_commentary | … jour suivant. La cinquième, ^{(a)} lors que d'autres particuliers allèrent pour … | … jour suivant. La cinquième, ^{(a)} lorsque d'autres particuliers allèrent pour … |
| 0178 | commentary[2].french_commentary | …xception à cette sentence générale, lors qu'elle dit, ^{(h)} qu'aucun de _ceux qui ont été comptés depuis l'âge de vingt ans, et au-dessus, et qui ont murmuré contre le Seigneur_, ne possédera la Terre promise. Or combien y eut-il de femmes, et d'enfants au-dessous de vingt ans, et de Prêtres et de Lévites, qui ne furent pas compris dans ce dénombrement ? Est-il croyable que dans toute cette multitude de plus de six cent mille hommes, il n'y en ait eu que deux, qui n'aient pas murmuré ? Ne savons-nous pas que Salmon, qui épousa Rahab, avait été témoin des prodiges du Seigneur, et qu'il fut néanmoins un de ceux qui entrèrent dans le pays de Canaan ? Ainsi lors que Moïse dit au verset 1 et 2 de ce cha… | …xception à cette sentence générale, lorsqu'elle dit, ^{(h)} qu'aucun de _ceux qui ont été comptés depuis l'âge de vingt ans, et au-dessus, et qui ont murmuré contre le Seigneur_, ne possédera la Terre promise. Or combien y eut-il de femmes, et d'enfants au-dessous de vingt ans, et de Prêtres et de Lévites, qui ne furent pas compris dans ce dénombrement ? Est-il croyable que dans toute cette multitude de plus de six cent mille hommes, il n'y en ait eu que deux, qui n'aient pas murmuré ? Ne savons-nous pas que Salmon, qui épousa Rahab, avait été témoin des prodiges du Seigneur, et qu'il fut néanmoins un de ceux qui entrèrent dans le pays de Canaan ? Ainsi lorsque Moïse dit au verset 1 et 2 de ce cha… |
| 0179 | commentary[1].french_commentary | …e _tous_, pour un grand nombre : _Secundum eum Canonem quem sæpe exposuimus scrip… | …e _tous_, pour un grand nombre : _Secundùm eum Canonem quem sæpe exposuimus scrip… |
| 0179 | verses[26].latin | Locutusque est Dominus ad Moysen et Aaron, dic… | Locutúsque est Dominus ad Moysen et Aaron, dic… |
| 0179 | verses[27].french | …ude impie murmurera-t-elle contre moi ? j'ai entendu les plaintes des enfants d'I… | …ude impie murmurera-t-elle contre moi ? J'ai entendu les plaintes des enfants d'I… |
| 0179 | verses[29].latin | …i numerati estis à viginti annis et suprà, et murmurastis contra me, | …i numerati estis à viginti annis et supra, et murmurastis contra me, |
| 0180 | verses[31].french | Et j'y ferai entrer vos petits enfants ; dont vous avez dit, qu'ils seraient en … | Et j'y ferai entrer vos petits enfants, dont vous avez dit, qu'ils seraient en … |
| 0182 | footnotes[(a)].text | ויעפלו לעלות | ויעפילו לעלות |
| 0183 | commentary[2].french_commentary | … des Israélites, marqué au Chapitre 21:3 | … des Israélites, marqué au Chapitre 21:3. |
| 0183 | verses[1].french | Lors le Seigneur parla à Moïse, et lui di… | Alors le Seigneur parla à Moïse, et lui di… |
| 0183 | verses[1].latin | Locutus est Dominus ad Moysen, dicens : | Locutúsque est Dominus ad Moysen, dicens : |
| 0183 | verses[2].latin | Loquere ad filios Israel, et dices ad eos : Cum ingressi fueritis Terram habitationis … | Loquere ad filios Israël, et dices ad eos : Cùm ingressi fueritis Terram habitationis … |
| 0184 | verses[4].french | …ixième partie d'un éphi, pétrie avec la troisième partie d'un hin d'huile. | …ixième partie d'un éphi, pétrie avec la quatrième partie d'un hin d'huile. |
| 0185 | verses[16].latin | Locutusque est Dominus ad Moysen, dicens : | Locutúsque est Dominus ad Moysen, dicens : |
| 0186 | commentary[1].french_commentary | …nt profession de la Religion Juive, quoi qu'ils ne fussent pas de la race d'Abrah… | …nt profession de la Religion Juive, quoiqu'ils ne fussent pas de la race d'Abrah… |
| 0189 | commentary[1].french_commentary | … en holocauste douze veaux, quatre-vingt seize béliers, et soixante-sept agneaux ; et de plus, douze boucs … | … en holocauste douze veaux, quatre-vingt-seize béliers, et soixante-dix-sept agneaux ; et de plus, douze boucs … |
| 0190 | verses[24].latin | …omino, et sacrificium ejus ac liba, ut ceremoniæ postulant, hircúmque pro peccato… | …omino, et sacrificium ejus ac liba, ut cæremoniæ postulant, hircúmque pro peccato… |
| 0191 | commentary[2].french_commentary | …après avoir été averti de ne plus pécher, en un mot, se révolter contre Dieu : mais pourquoi toutes ces exceptions ? On peut traduire le texte : ^{(d)} _Il a blasphémé, ou, il a outragé le Seigneur_ ; ou, selon les Septante : _Il l'a irrité._ Ces sortes de crimes enferment un mépris du Seigneur ; et de ses Lois, qui ne peut être expié … | …après avoir été averti de ne plus pécher ; en un mot, se révolter contre Dieu : mais pourquoi toutes ces exceptions ? On peut traduire le texte : ^{(d)} _Il a blasphémé, ou, il a outragé le Seigneur_ ; ou, selon les Septante : _Il l'a irrité._ Ces sortes de crimes enferment un mépris du Seigneur, et de ses Lois, qui ne peut être expié … |
| 0191 | verses[30].latin | …t ille, sive peregrinus, (quoniam adversus Dominum rebellis fuit,) peribit de pop… | …t ille, sive peregrinus, (quoniam adversùs Dominum rebellis fuit,) peribit de pop… |
| 0191 | verses[31].latin | … præceptum illius fecit irritum : idcirco delebitur, et portabit iniquitatem suam… | … præceptum illius fecit irritum : idcircò delebitur, et portabit iniquitatem suam… |
| 0193 | commentary[2].french_commentary | …assage, dans ce qu'il dit au Deutéronome. ^{(b)} | …assage, dans ce qu'il dit au Deutéronome ^{(b)} : |
| 0194 | commentary[1].french_commentary | …e qui n'est pas noué, est effilé, et achevé de faire une espèce de houppe. Ils ont … | …e qui n'est pas noué, est effilé, et achève de faire une espèce de houppe. Ils ont … |
| 0195 | verses[39].latin | Quas cum viderint, recordentur omnium mandatoru… | Quas cùm viderint, recordentur omnium mandatoru… |
| 0196 | commentary[1].french_commentary | …nt contre Moïse_, ou, selon d'autres : _Et Coré reprit, répliqua._ C'est ainsi que les Septante ^{(b)} l'o… | …nt contre Moïse_, ou, selon d'autres : _Coré reprit_, répliqua. C'est ainsi que les Septante ^{(b)} l'o… |
| 0197 | commentary[1].french_commentary | … serviteurs d'Aaron et de ses fils. Voila les prétextes de la sédition de Coré. D… | … serviteurs d'Aaron et de ses fils. Voilà les prétextes de la sédition de Coré. D… |
| 0198 | commentary[1].french_commentary | …it que Hon quitta le parti de Coré, puis qu'il ne paraît plus dans tout le reste … | …it que Hon quitta le parti de Coré, puisqu'il ne paraît plus dans tout le reste … |
| 0198 | commentary[2].latin_quote | SUFFICIAT VOBIS QUOD OMNIS MULTITUDO SANCTORUM EST. | SUFFICIAT VOBIS QUÒD OMNIS MULTITUDO SANCTORUM EST. |
| 0199 | commentary[2].french_commentary | …e par des marques sensibles, ceux qu'il choisis, et ceux qu'il a destine à son Sacerdoce, et à son servi… | …e par des marques sensibles, ceux qu'il a choisis, et ceux qu'il destine à son Sacerdoce, et à son servi… |
| 0199 | footnotes[(b)].text | … nulla, paulò locupletior, qua in domo hac non essent ; etiam si præterà nihil esset argenti ; patella, patera,… | … nulla, paulò locupletior, qua in domo hæc non essent ; etiam si prætereà nihil esset argenti ; patella, patera,… |
| 0201 | commentary[3].french_commentary | …oulez-vous encore nous arracher les yeux. Ou, selon quelques-uns : Voulez-vous no… | …oulez-vous encore nous arracher les yeux ? Ou, selon quelques-uns : Voulez-vous no… |
| 0201 | verses[10].latin | Idcirco ad se fecit accedere te, et omnes fratr… | Idcircò ad se fecit accedere te, et omnes fratr… |
| 0201 | verses[13].latin | Numquid parùm est tibi quòd eduxisti nos de terra qu… | Numquid parum est tibi quòd eduxisti nos de terra qu… |
| 0201 | verses[14].latin | Revera induxisti nos in terram, quæ fluit rivi… | Reverà induxisti nos in terram, quæ fluit rivi… |
| 0201 | verses[9].latin | Num parùm vobis est, quòd separaverit vos Deus I… | Num parum vobis est, quòd separaverit vos Deus I… |
| 0202 | commentary[1].french_commentary | …rsuader que c'est Dieu qui vous a envoyés. Le Chaldéen, _Dussiez-vous nous arrach… | …rsuader que c'est Dieu qui vous a envoyé. Le Chaldéen, _Dussiez-vous nous arrach… |
| 0202 | footnotes[(d)].text | …ενὸς αὐτῶν εἴληφα. Ils ont lu, חמוד chamoud, au lieu de chamor, un âne. | …ενὸς αὐτῶν εἴληφα. Ils ont lu, חמוד chamud, au lieu de chamor, un âne. |
| 0203 | verses[19].latin | Et coacervassent adversum eos omnem multitudinem ad ostium taber… | Et coacervassent adversùm eos omnem multitudinem ad ostium taber… |
| 0203 | verses[20].latin | Locutusque Dominus ad Moysen et Aaron, ait : | Locutúsque Dominus ad Moysen et Aaron, ait : |
| 0203 | verses[25].latin | Surrexitque Moyses, et abiit ad Dathan, et Abir… | Surrexítque Moyses, et abiit ad Dathan, et Abir… |
| 0203 | verses[27].latin | …athan et Abiron egressi stabant in introitu papilionum suorum, cum uxoribus et liberis, omnique frequentia. | …athan et Abiron egressi stabant in introïtu papilionum suorum, cum uxoribus et liberis, omníque frequentia. |
| 0204 | commentary[1].french_commentary | … et de toute chair._ Voyez au chapitre 28:16 une semblable expression. | … et de toute chair._ Voyez au chapitre 27:16 une semblable expression. |
| 0204 | verses[31].french | Aussitôt qu'il eût cessé de parler, la terre se rompit so… | Aussitôt qu'il eut cessé de parler, la terre se rompit so… |
| 0205 | commentary[1].french_commentary | … corps, mais non pas quant à l'âme, puis qu'ils étaient innocents de la rébellion… | … corps, mais non pas quant à l'âme, puisqu'ils étaient innocents de la rébellion… |
| 0206 | commentary[2].french_commentary | …encensoirs du milieu des cadavres brûlés, et ce feu étranger, parce que les encensoirs sont sanctifiés._ D'autres traduisent, comme la Vulgate : _Dispersez ce feu._ Le terme, _Sérah_, peut marquer, _dispersez, et étranger._ Les Septante ^{(b)} semblent avoir lu deux fois, _sera_ ; ^{(c)} ils traduisent : _Ôtez les encensoirs d'airain du milieu de ces corps brûlés, et semez là ce feu étranger, etc._ Moïse appelle le feu qui avait brûlé ces deux cent cinquante hommes, un feu étranger, parce qu'il était différent de celui qui brûlait sur l'autel des holocaustes. Il dit de plus, que leurs _encensoirs sont sanctifiés_, c'est-à-dire, qu'on ne doit plus les employer à des usages communs et ordinaires, parce qu'ils ont été remplis d'un feu sacré, et d'un encens pour le Seigneur ; et quoi que cet encens n'ait pas été agréé de Di… | …encensoirs du milieu des cadavres brûlés ; et ce feu étranger, parce que les encensoirs sont sanctifiés._ D'autres traduisent, comme la Vulgate : _Dispersez ce feu._ Le terme, _Sérah_, peut marquer, _dispersez, et étranger._ Les Septante ^{(b)} semblent avoir lu deux fois, _sera_ ; ^{(c)} ils traduisent : _Ôtez les encensoirs d'airain du milieu de ces corps brûlés, et semez là ce feu étranger, etc._ Moïse appelle le feu qui avait brûlé ces deux cent cinquante hommes, un feu étranger, parce qu'il était différent de celui qui brûlait sur l'autel des holocaustes. Il dit de plus, que leurs _encensoirs sont sanctifiés_, c'est-à-dire, qu'on ne doit plus les employer à des usages communs et ordinaires, parce qu'ils ont été remplis d'un feu sacré, et d'un encens pour le Seigneur ; et quoique cet encens n'ait pas été agréé de Di… |
| 0206 | verses[36].latin | Locutusque est Dominus ad Moysen, dicens : | Locutúsque est Dominus ad Moysen, dicens : |
| 0206 | verses[37].latin | …quæ jacent in incendio, et ignem huc illucque dispergat : quoniam sanctificata su… | …quæ jacent in incendio, et ignem huc illúcque dispergat : quoniam sanctificata su… |
| 0207 | commentary[1].french_commentary | …on insultât au malheur de ces misérables ; | …on insultât au malheur de ces misérables. |
| 0207 | verses[40].latin | Ut haberent postea filii Israël, quibus commonerentur, ne … | Ut haberent posteà filii Israël, quibus commonerentur, ne … |
| 0208 | verses[46].latin | …gressa est ira à Domino, et plaga desævit. | …gressa est ira à Domino, et plaga desæviit. |
| 0210 | verses[3].french | …res familles, sera écrit séparément sur la verge. | …res familles, sera écrit séparément sur sa verge. |
| 0210 | verses[4].latin | Ponesque eas in tabernaculo fœderis coram te… | Ponésque eas in tabernaculo fœderis coram te… |
| 0211 | commentary[2].latin_quote | FUERNUNT VIRGÆ DUODECIM, ABSQUE VIRGA AARON. | FUERUNT VIRGÆ DUODECIM, ABSQUE VIRGA AARON. |
| 0211 | footnotes[(d)].text | ויגמל שקדים Ablastavit amygdalas. | ויגמל שקדים Ablactavit amygdalas. |
| 0211 | verses[6].latin | Locutusque est Moyses ad filios Israël : et dederunt ei omnes principes virgas per singulas Tribus : fueruntque virgæ duodecim absque virga Aaron. | Locutúsque est Moyses ad filios Israël : et dederunt ei omnes principes virgas per singulas Tribus : fuerúntque virgæ duodecim absque virga Aaron. |
| 0213 | commentary[3].french_commentary | …r du Tabernacle, sans s'exposer à mourir, comme s'il leur répondait : Que les Prê… | …r du Tabernacle, sans s'exposer à mourir ; comme s'il leur répondait : Que les Prê… |
| 0214 | commentary[1].french_commentary | …tance aux Lévites, et ceux-ci s'acquittent de leurs fonctions, de la manière que… | …tance aux Lévites, et ceux-ci s'acquitteront de leurs fonctions, de la manière que… |
| 0214 | commentary[2].french_commentary | …lées, ne s'approchassent du Tabernacle. ils étaient outre cela responsables de to… | …lées, ne s'approchassent du Tabernacle. Ils étaient outre cela responsables de to… |
| 0214 | verses[2].latin | …et sceptrum patris tui sume tecum, præstoque sint, et ministrent tibi : tu autem … | …et sceptrum patris tui sume tecum, præstóque sint, et ministrent tibi : tu autem … |
| 0216 | commentary[1].latin_quote | PER SACERDOTES 'ADMINISTRABUNTUR. | PER SACERDOTES ADMINISTRABUNTUR. |
| 0217 | commentary[1].french_commentary | … farine, d'huile et de vin, dont on consommait seulement une partie par le feu, et… | … farine, d'huile et de vin, dont on consumait seulement une partie par le feu, et… |
| 0218 | verses[13].french | …fruits que la terre produit, et qui sont-apportées au Seigneur, seront employées … | …fruits que la terre produit, et qui sont apportées au Seigneur, seront employées … |
| 0219 | footnotes[(a)].text | … secundùm legem Moysi, tulerunt eum in Jérusalem. | … secundùm legem Moysi, tulerunt eum in Jerusalem. |
| 0219 | verses[16].french | On les rachètera cinq mois après, cinq sicles d'argent, au po… | On les rachètera un mois après, cinq sicles d'argent, au po… |
| 0221 | commentary[1].french_commentary | …n propre. Jérémie achète un champ d'Hananeël fils de son oncle, ^{(b)} et l'Écriture remarque qu'il avait droit de rachat sur ce champ. Nous lisons dans les Actes des Apôtres, ^{(c)} que Saint Barnabé vendit son champ, et qu'il en apporta le prix aux pieds des Apôtres. Mais quoi que Dieu n'eût point donné de partage à … | …n propre. Jérémie achète un champ d'Hanaméel fils de son oncle, ^{(b)} et l'Écriture remarque qu'il avait droit de rachat sur ce champ. Nous lisons dans les Actes des Apôtres, ^{(c)} que Saint Barnabé vendit son champ, et qu'il en apporta le prix aux pieds des Apôtres. Mais quoique Dieu n'eût point donné de partage à … |
| 0222 | commentary[4].french_commentary | …portent aussi l'iniquité du peuple, lors qu'ils lui donnent occasion de violer le… | …portent aussi l'iniquité du peuple, lorsqu'ils lui donnent occasion de violer le… |
| 0223 | verses[25].latin | Locutusque est Dominus ad Moysen, dicens : | Locutúsque est Dominus ad Moysen, dicens : |
| 0223 | verses[26].latin | Præcipe Levitis, atque denuntia : Cum acceperitis à filiis Israël decimas, q… | Præcipe Levitis, atque denuntia : Cùm acceperitis à filiis Israël decimas, q… |
| 0223 | verses[30].latin | Dicesque ad eos : Si præclara et meliora quæ… | Dicésque ad eos : Si præclara et meliora quæ… |
| 0224 | verses[1].latin | Locutusque est Dominus ad Moysen et Aaron, dic… | Locutúsque est Dominus ad Moysen et Aaron, dic… |
| 0226 | commentary[1].french_commentary | …rreur tous les animaux de poil de Typhon, les ânes de cette couleur leur sont en … | …rreur tous les animaux de poil de Typhon ; les ânes de cette couleur leur sont en … |
| 0227 | commentary[2].french_commentary | …tait un autre aussi qui l'immolait, puis qu'il est dit, ^{(f)} qu'_il l'égorgeait… | …tait un autre aussi qui l'immolait, puisqu'il est dit, ^{(f)} qu'_il l'égorgeait… |
| 0227 | commentary[2].latin_quote | TRADESQUE EAM ELEAZARO SACERDOTI. | TRADETISQUE EAM ELEAZARO SACERDOTI. |
| 0228 | verses[5].latin | Comburetque eam cunctis videntibus, tam pelle e… | Comburétque eam cunctis videntibus, tam pelle e… |
| 0229 | verses[10].latin | Cumque laverit, qui vaccæ portaverat ciner… | Cúmque laverit, qui vaccæ portaverat ciner… |
| 0229 | verses[7].latin | …e suo, ingredietur in castra, commaculatusque erit usque ad vesperum. | …e suo, ingredietur in castra, commaculatúsque erit usque ad vesperum. |
| 0229 | verses[8].french | Celui qui aura brûlé la vache, lavera ses vêtements, et son corps ; et il sera… | Celui qui aura brûlé la vache, lavera aussi ses vêtements, et son corps ; et il sera… |
| 0230 | verses[13].latin | … tabernaculum Domini, et peribit ex Israel : quia aqua expiationis non est aspersus, immundus … | … tabernaculum Domini, et peribit ex Israël : quia aquâ expiationis non est aspersus, immundus … |
| 0231 | commentary[1].french_commentary | …aincu de l'avoir fait au mépris des Lois, ou de la part de Dieu même, si son irré… | …aincu de l'avoir fait au mépris des Lois ; ou de la part de Dieu même, si son irré… |
| 0231 | commentary[2].french_commentary | Tous les meubles, les habits, _vasa_, signifie toutes sortes de chose… | Tous les meubles, les habits ; _vasa_, signifie toutes sortes de chose… |
| 0231 | footnotes[(a)].text | …it quidquam de immunditia hominis… oblitaque cognoverit postea… agat pœnitentiam pro peccato, et offer… | …it quidquam de immunditia hominis… oblitáque cognoverit posteà… agat pœnitentiam pro peccato, et offer… |
| 0234 | commentary[3].french_commentary | …commerce, ni les choses qu'on touchait. elles éloignaient simplement de la partic… | …commerce, ni les choses qu'on touchait. Elles éloignaient simplement de la partic… |
| 0236 | commentary[2].french_commentary | …s Hébreux croient que le peuple y passa vingt-neuf ans, après lesquels ils donnèrent … | …s Hébreux croient que le peuple y passa dix-neuf ans, après lesquels ils donnèrent … |
| 0236 | verses[1].latin | Veneruntque filii Israël, et omnis multitudo in desertum Sin, mense primo : et mansit populus in Cades. Mortuaque est ibi Maria, et sepulta in eodem l… | Venerúntque filii Israël, et omnis multitudo in desertum Sin, mense primo : et mansit populus in Cades. Mortuáque est ibi Maria, et sepulta in eodem l… |
| 0239 | verses[7].latin | Locutusque est Dominus ad Moysen, dicens : | Locutúsque est Dominus ad Moysen, dicens : |
| 0240 | commentary[1].french_commentary | …ns le désert_, dit-il ci-après Chapitre 37:14 et _vous_ | …ns le désert_, dit-il ci-après Chapitre 27:14 et _vous_ |
| 0240 | reference_decisions[0].book | numbers |  |
| 0240 | reference_decisions[0].chapter | 27 |  |
| 0240 | reference_decisions[0].field | commentary[0].french_commentary |  |
| 0240 | reference_decisions[0].text | Chapitre 37:14 |  |
| 0240 | reference_decisions[0].verse | 14 |  |
| 0240 | reference_decisions[0].why | Imprimé 37:14 ; les paroles sont en Nombres 27:14. |  |
| 0241 | commentary[2].latin_quote | UT SANTIFICARETIS ME. | UT SANCTIFICARETIS ME. |
| 0241 | verses[11].latin | … elevasset Moyses manum, percutiens virga bis silicem, egressæ sunt aquæ largissi… | … elevasset Moyses manum, percutiens virgâ bis silicem, egressæ sunt aquæ largissi… |
| 0242 | commentary[2].latin_quote | AQUA CONTRADICTIONIS ; | AQUÆ CONTRADICTIONIS ; |
| 0244 | commentary[1].french_commentary | …permettre de passer dans leur pays, quoi qu'ils s'engageassent à n'y commettre au… | …permettre de passer dans leur pays, quoiqu'ils s'engageassent à n'y commettre au… |
| 0245 | verses[19].latin | …: nulla erit in pretio difficultas, tantum velociter transeamus. | …: nulla erit in pretio difficultas, tantùm velociter transeamus. |
| 0247 | commentary[2].french_commentary | …nt qu'il commençât l'exercice public de la Charge. ^{(d)} Aaron ayant vu son fils revêtu des habits sacrés, mourut tranquillement entre les bras de Moïse, comme il y a tout sujet de le croire. Éléazar, qui selon les Lois ordinaires, n'aurait pu assister aux funérailles de son propre père, ^{(e)} sans contracter une impureté légale, fut apparemment dispensé dans cette occasion, de cette formalité, et il lui rendit les derniers devoirs avec Moïse. Nous ne rapporterons point ici, ce qui est avancé sans aucune preuve, par les Rabbins, et par quelques Interprètes, ^{(f)} dont les uns croient que Dieu avait préparé une caverne dans la montagne, où ils trouvèrent une couche, une lampe allumée, et un tombeau ; et qu'Aaron s'étant couché sur la couche, s'y endormit au Seigneur. D'autres veulent, qu'ayant dit adieu à Moïse, et à Aaron, il se soit retiré à l'écart, et soit m… | …nt qu'il commençât l'exercice public de sa Charge. ^{(d)} Aaron ayant vu son fils revêtu des habits sacrés, mourut tranquillement entre les bras de Moïse, comme il y a tout sujet de le croire. Éléazar, qui selon les Lois ordinaires, n'aurait pu assister aux funérailles de son propre père, ^{(e)} sans contracter une impureté légale, fut apparemment dispensé dans cette occasion, de cette formalité, et il lui rendit les derniers devoirs avec Moïse. Nous ne rapporterons point ici, ce qui est avancé sans aucune preuve, par les Rabbins, et par quelques Interprètes, ^{(f)} dont les uns croient que Dieu avait préparé une caverne dans la montagne, où ils trouvèrent une couche, une lampe allumée, et un tombeau ; et qu'Aaron s'étant couché sur la couche, s'y endormit au Seigneur. D'autres veulent, qu'ayant dit adieu à Moïse, et à Éléazar, il se soit retiré à l'écart, et soit m… |
| 0247 | verses[26].latin | Cumque nudaveris patrem veste sua, indues … | Cùmque nudaveris patrem veste sua, indues … |
| 0248 | commentary[1].french_commentary | …la figure de la Synagogue et de l'Église, du Sacerdoce légal, et du Sacerdoce de Jésus-Christ, mais sous divers regards. Il représente l'Église du Sauveur, en qualité d'Interprète, de Prophète, et de bouche de Moïse. Ce Législateur demande à Dieu, qu'il envoie celui qu'il doit envoyer, et il s'excuse sur la pesanteur de sa langue, et sur sa difficulté à s'énoncer ; Dieu lui donne Aaron pour lui servir d'Orateur : dans tout cela, Moïse représente la Loi, et Aaron l'Évangile. La Loi ne s'exprime qu'avec peine ; Moïse ne parle qu'obscurément, ses Lois sont couvertes de voiles et de ténèbres ; l'Évangile dissipe ces ténèbres ; Jésus-Christ explique ce que Moïse a d'embarrassé et de confus. C'est encore pour nous marquer le même Mystère, qu'Aaron seul entre dans le Sanctuaire, où Moïse n'avait pas droit d'entrer ; et il entre avec le sang des victimes pour l'expiation de tout Israël, comme Jésus-Christ est entré dans le Ciel par la vertu de son propre sang, pour nous procurer la rémission de nos fautes. Mais toutes ces prérogatives d'Aaron, qui le font regarder comme l'image du Sauveur du monde ; n'empêchent pas que sous une autre vue,… | …la figure de la Synagogue et de l'Église ; du Sacerdoce légal, et du Sacerdoce de Jésus-Christ, mais sous divers regards. Il représente l'Église du Sauveur, en qualité d'Interprète, de Prophète, et de bouche de Moïse. Ce Législateur demande à Dieu, qu'il envoie celui qu'il doit envoyer, et il s'excuse sur la pesanteur de sa langue, et sur sa difficulté à s'énoncer ; Dieu lui donne Aaron pour lui servir d'Orateur : dans tout cela, Moïse représente la Loi, et Aaron l'Évangile. La Loi ne s'exprime qu'avec peine ; Moïse ne parle qu'obscurément, ses Lois sont couvertes de voiles et de ténèbres ; l'Évangile dissipe ces ténèbres ; Jésus-Christ explique ce que Moïse a d'embarrassé et de confus. C'est encore pour nous marquer le même Mystère, qu'Aaron seul entre dans le Sanctuaire, où Moïse n'avait pas droit d'entrer ; et il y entre avec le sang des victimes pour l'expiation de tout Israël, comme Jésus-Christ est entré dans le Ciel par la vertu de son propre sang, pour nous procurer la rémission de nos fautes. Mais toutes ces prérogatives d'Aaron, qui le font regarder comme l'image du Sauveur du monde, n'empêchent pas que sous une autre vue,… |
| 0248 | verses[28].latin | Cumque Aaron spoliasset vestibus suis, ind… | Cùmque Aaron spoliasset vestibus suis, ind… |
| 0249 | commentary[2].french_commentary | …om de ce Roi Cananéen de la ville d'Arad : Cette ville était une des plus Méridion… | …om de ce Roi Cananéen de la ville d'Arad. Cette ville était une des plus Méridion… |
| 0251 | commentary[2].french_commentary | …yons qu'arriva le murmure marqué ici au Chapitre 5 et les morsures de serpents, dont on … | …yons qu'arriva le murmure marqué ici au verset 5 et les morsures de serpents, dont on … |
| 0251 | reference_decisions[2].book | numbers |  |
| 0251 | reference_decisions[2].chapter | 21 |  |
| 0251 | reference_decisions[2].field | commentary[1].french_commentary |  |
| 0251 | reference_decisions[2].text | Chapitre 5 |  |
| 0251 | reference_decisions[2].verse | 5 |  |
| 0251 | reference_decisions[2].why | Le chapitre 5 imprimé : le murmure est au verset 5 de ce chapitre 21. |  |
| 0251 | verses[4].french | …e, afin de tourner autour du pays d'Édom Et le peuple commença à s'ennuyer du ch… | …e, afin de tourner autour du pays d'Édom. Et le peuple commença à s'ennuyer du ch… |
| 0252 | commentary[2].french_commentary | …la lettre : ^{(c)} _Des Serpents séraphins_, ou, _des Serpents brûlants_. Car le … | …la lettre : ^{(c)} _Des Serpents séraphims_, ou, _des Serpents brûlants_. Car le … |
| 0252 | footnotes[(e)].text | … : illi rubor igneus ora Succendit, tenditque cutem, pereunte figurâ, Miscens cuncta tumor, toto jam corpore major, Humanumque egressa modum, super omnia membra Efflatur sanies, latè tollente venena. | … : illi rubor igneus ora Succendit, tendítque cutem, pereunte figurâ, Miscens cuncta tumor, toto jam corpore major, Humanúmque egressa modum, super omnia membra Efflatur sanies, latè tollente veneno. |
| 0252 | language_decisions[0].field |  | footnotes[4].text |
| 0252 | language_decisions[0].lang |  | la |
| 0252 | language_decisions[0].text |  | Efflatur sanies, latè tollente veneno |
| 0252 | verses[5].latin | Locutusque contra Deum et Moysen, ait : Cur ed… | Locutúsque contra Deum et Moysen, ait : Cur ed… |
| 0252 | verses[6].latin | …s, ad quorum plagas et mortes plurimorum. | …s, ad quorum plagas et mortes plurimorum, |
| 0253 | commentary[1].french_commentary | …du Marché à Rome, un serpent nommé Sérapis, ou Sérapis, qui était adoré par les É… | …du Marché à Rome, un serpent nommé Sérapus, ou Sérapis, qui était adoré par les É… |
| 0254 | footnotes[(c)].text | …obe, livre 2, Contre les Gentils. Adversus ictus noxios, et venenatos colubrorum … | …obe, livre 2, Contre les Gentils. Adversùs ictus noxios, et venenatos colubrorum … |
| 0254 | language_decisions[0].text | Adversus ictus noxios, et venenatos colubrorum … | Adversùs ictus noxios, et venenatos colubrorum … |
| 0256 | commentary[3].french_commentary | …rim_. La première traduction est fondée ; sur ce que Jé-Abarim était près du torre… | …rim_. La première traduction est fondée sur ce que Jé-Abarim était près du torre… |
| 0260 | footnotes[(b)].text | …Existimo etiam ipsos quibus ea quæ in auctoritate esse deberent, sanctus utique Spiritus revelabat ; alia, sicut homines, historica diligentia, alia, sicut Prophetas, inspiratione divina scribere potuisse. | …Existimo etiam ipsos quibus ea quæ in autoritate esse deberent, sanctus utique Spiritus revelabat ; alia, sicut homines, historicâ diligentiâ, alia, sicut Prophetas, inspiratione divinâ scribere potuisse. |
| 0261 | commentary[1].french_commentary | _à vaheb, à supha, etc._ grotius lit _moab_, au lieu de _Vaheb ; Séhon combattit contre Moab à supha_. d'autres enfin prennent _Supha_ dans un sens appellatif, et ils traduisent _Vaheb_, par, _il fit_, ou, _il donna_, de cette sorte : _Dedit turbinem in torrentibus Arnon_. Il a excité un tourbillon dans les torrents d'arnon. Voici comme je traduis : _Ils campèrent au torrent de Zare_, (et de là) _ils vinrent à Supha, et_ … | _à Vaheb, à Supha, etc._ Grotius lit _Moab_, au lieu de _Vaheb ; Séhon combattit contre Moab à Supha_. D'autres enfin prennent _Supha_ dans un sens appellatif, et ils traduisent _Vaheb_, par, _il fit_, ou, _il donna_, de cette sorte : _Dedit turbinem in torrentibus Arnon_. Il a excité un tourbillon dans les torrents d'Arnon. Voici comme je traduis : _Ils campèrent au torrent de Zared_, (et de là) _ils vinrent à Supha, et_ … |
| 0262 | commentary[3].latin_quote | …IT ISRAEL CARMEN ISTUD : ASCENDAT PUTEUS, CONCINEBNAT. | …IT ISRAEL CARMEN ISTUD : ASCENDAT PUTEUS. CONCINEBANT. |
| 0265 | footnotes[(c)].text | Deutéronome 2:24-25. | Deutéronome 2:26. |
| 0266 | commentary[1].french_commentary | … Dieu avait faite à Abraham, ^{(a)} lors qu'il lui dit, qu'il lui donnerait tout … | … Dieu avait faite à Abraham, ^{(a)} lorsqu'il lui dit, qu'il lui donnerait tout … |
| 0266 | commentary[2].french_commentary | Nous n'en boirons point de vos puits, nous n'en boirons point qu'en payant : ou même, nous nous contenterons de celle des ru… | Nous n'en boirons point qu'en payant : ou même, nous n'en boirons point de vos puits, nous nous contenterons de celle des ru… |
| 0266 | commentary[3].french_commentary | …de l'Arnon, puisque Sihon s'avança jusqu'à là, pour empêcher que les Israélites ne … | …de l'Arnon, puisque Sihon s'avança jusque-là, pour empêcher que les Israélites ne … |
| 0267 | commentary[1].french_translation | …e torrent d'Arnon jusqu'à celui de Jeboch, et jusqu'au pays des Ammonites ; parce… | …e torrent d'Arnon jusqu'à celui de Jeboc, et jusqu'au pays des Ammonites ; parce… |
| 0268 | commentary[2].latin_quote | IDCIRCO DICITUR IN PROVERBIO : VENITE IN HESEBO… | IDCIRCÒ DICITUR IN PROVERBIO : VENITE IN HESEBO… |
| 0268 | verses[27].latin | Idcirco dicitur in Proverbio : Venite in Hesebo… | Idcircò dicitur in Proverbio : Venite in Hesebo… |
| 0269 | commentary[1].french_commentary | …ire, quoiqu'il eût porté la guerre jusqu'à là. Mais la ville d'Aroër fut prise par … | …ire, quoiqu'il eût porté la guerre jusque-là. Mais la ville d'Aroër fut prise par … |
| 0269 | verses[27].chapter | 21 |  |
| 0269 | verses[27].french | D'où vient qu'on dit en Proverbe : Venez à Hésebon ; qu'on bâtisse, et qu'on élève la ville de Sihon. |  |
| 0269 | verses[27].latin | Idcirco dicitur in Proverbio : Venite in Hesebon, ædificetur, et construatur civitas Sehon : |  |
| 0269 | verses[27].verse_number | 27 |  |
| 0269 | verses[28].chapter | 21 |  |
| 0269 | verses[28].french | Le feu est sorti de Hésebon, et la flamme de la ville de Sihon : Elle a dévoré Ar des Moabites, et les habitants des hauteurs de l'Arnon. |  |
| 0269 | verses[28].latin | Ignis egressus est de Hesebon, flamma de oppido Sehon, et devoravit Ar Moabitarum, et habitatores excelsorum Arnon. |  |
| 0269 | verses[28].verse_number | 28 |  |
| 0271 | commentary[2].french_commentary | …dans ce passage. Medaba est plus connue elle ; était près d'Hésebon : les Moabites pou… | …dans ce passage. Medaba est plus connue ; elle était près d'Hésebon : les Moabites pou… |
| 0272 | verses[35].latin | … igitur et hunc cum filiis suis, universumque populum ejus, usque ad internecione… | … igitur et hunc cum filiis suis, universúmque populum ejus, usque ad internecione… |
| 0273 | commentary[1].french_commentary | …ples jugeant bien que leurs forces, quoi que réunies, ne seraient point capables … | …ples jugeant bien que leurs forces, quoique réunies, ne seraient point capables … |
| 0273 | verses[1].french | Étant partis de ce lieu, ils campèrent da… | Et étant partis de ce lieu, ils campèrent da… |
| 0274 | commentary[2].french_commentary | …chant des Moabites, dans l'Arabie Pétrée, leur Capitale était sur l'Arnon, assez … | …chant des Moabites, dans l'Arabie Pétrée ; leur Capitale était sur l'Arnon, assez … |
| 0274 | commentary[3].latin_quote | ET QUOD PERTIMUISSENT EUM MOABITÆ, ET IMPETUM … | ET QUÒD PERTIMUISSENT EUM MOABITÆ, ET IMPETUM … |
| 0275 | commentary[2].french_commentary | …am Naharaïm_. Et au Chapitre 23, verset 17 de ce Livre, Balaam est nom- | …am Naharaïm_. Et au Chapitre 23, verset 7 de ce Livre, Balaam est nom- |
| 0275 | footnotes[(b)].text | …'Ammo ; et il a pris Phator, פתור selon la signification littérale, de Devin. | …'Ammo ; et il a pris Phator, פתור selon sa signification littérale, de Devin. |
| 0278 | commentary[1].french_commentary | …ui parle, l'arrête, lui donne ses ordres : Saint Augustin, ^{(b)} quoiqu'il montre… | …ui parle, l'arrête, lui donne ses ordres. Saint Augustin, ^{(b)} quoiqu'il montre… |
| 0278 | commentary[2].french_commentary | …rsuasion très ancienne parmi les peuples ; que les malédictions et les bénédiction… | …rsuasion très ancienne parmi les peuples, que les malédictions et les bénédiction… |
| 0280 | verses[12].latin | Dixitque Deus ad Balaam : Noli ire cum eis, … | Dixítque Deus ad Balaam : Noli ire cum eis, … |
| 0280 | verses[15].latin | Rursum ille multò plures et nobiliores quam ante miserat, misit. | Rursùm ille multò plures et nobiliores quàm ante miserat, misit. |
| 0280 | verses[8].latin | Ille respondit : Manete hic nocte, et respondebo quidquid dixerit … | Ille respondit : Manete hîc nocte, et respondebo quidquid dixerit … |
| 0281 | verses[19].latin | Obsecro ut hic maneatis etiam hac nocte, et scire queam quid mihi rursùm… | Obsecro ut hîc maneatis etiam hâc nocte, et scire queam quid mihi rursùm… |
| 0283 | verses[26].french | …te ni à gauche, s'arrêta devant l'ânesse. | …te ni à gauche, s'arrêta devant l'ânesse, |
| 0283 | verses[26].latin | Et nihilominus Angelus ad locum angustum transiens, u… | Et nihilominùs Angelus ad locum angustum transiens, u… |
| 0283 | verses[28].latin | … est : Quid feci tibi ? Cur percutis me ? ecce jam tertiò ? | … est : Quid feci tibi ? Cur percutis me ecce jam tertiò ? |
| 0286 | verses[35].latin | …us : Vade cum istis, et cave ne aliud quam præcepero tibi, loquaris. Ivit igitur … | …us : Vade cum istis, et cave ne aliud quàm præcepero tibi, loquaris. Ivit igitur … |
| 0287 | commentary[4].french_commentary | …e érigée en l'honneur du Démon. L'Arabe ; Il le mena à quelques Temples de son Di… | …e érigée en l'honneur du Démon. L'Arabe : Il le mena à quelques Temples de son Di… |
| 0289 | verses[4].latin | …set velociter, occurrit illi Deus. Locutusque ad eum Balaam : Septem aras erexi, … | …set velociter, occurrit illi Deus. Locutúsque ad eum Balaam : Septem aras erexi, … |
| 0290 | verses[8].latin | Quomodo maledicam, cui non maledixit Deus ? Quâ… | Quomodò maledicam, cui non maledixit Deus ? Quâ… |
| 0291 | commentary[2].french_commentary | …t solus._ Et Jérémie ^{(d)} décrivant un peuple qui ne craint rien, dit qu'elle est tra… | …t solus._ Et Jérémie ^{(d)} décrivant une nation qui ne craint rien, dit qu'elle est tra… |
| 0292 | commentary[2].french_commentary | …ort des Israélites_, ^{(d)} (Hébreu _Jesharim_) _et que ma récompense soit comme la leur._ On voit ici, dans la personne de Balaam, une figure des méchants, qui désirent le bonheur du Ciel, par des désirs impuissants et par des vœux intéressés ; mais qui font tout le contraire de ce qu'il faut pour y parvenir. Tout le monde veut jouir de la félicité que Jésus-Christ nous a promise, mais qu'il y en a peu qui veulent imiter celui qui nous y invite : ^{(e)} | …ort des Israélites_, ^{(d)} (Hébreu _Jescharim_) _et que ma récompense soit comme la leur._ On voit ici, dans la personne de Balaam, une figure des méchants, qui désirent le bonheur du Ciel, par des désirs impuissants et par des vœux intéressés ; mais qui font tout le contraire de ce qu'il faut pour y parvenir. Tout le monde veut jouir de la félicité que Jésus-Christ nous a promise, mais qu'il y en a peu qui veulent imiter celui qui nous y invite ^{(e)} ! |
| 0293 | verses[14].latin | …; et impositis supra vitulo atque ariete. | …; et impositis supra vitulo atque ariete, |
| 0293 | verses[15].latin | Dixit ad Balac : Sta hic juxta holocaustum tuum, donec ego obvi… | Dixit ad Balac : Sta hîc juxta holocaustum tuum, donec ego obvi… |
| 0293 | verses[16].latin | Cui cùm Dominus occurrisset, posuissetque verbum in ore ejus, ait : Revertere… | Cui cùm Dominus occurrisset, posuissétque verbum in ore ejus, ait : Revertere… |
| 0296 | commentary[2].french_commentary | …ceros est un poisson du genre des cétacées, qui a une longue corne dans la mâchoi… | …ceros est un poisson du genre des cétacés, qui a une longue corne dans la mâchoi… |
| 0297 | commentary[1].french_commentary | …ront, de cinq palmes de longueur : celles du poisson nommé Monocéros, est plus lo… | …ront, de cinq palmes de longueur : celle du poisson nommé Monocéros, est plus lo… |
| 0299 | commentary[2].french_commentary | … force) _et il se dressera comme un Lionceau, et se glorifiera comme un Lion._ Les Septante : ^{(d)} _il se lèvera comme un Lion._ Mais il est plus nat… | … force) _et il se dressera comme un Lion._ Les Septante : ^{(d)} _il se lèvera comme un Lionceau, et se glorifiera comme un Lion._ Mais il est plus nat… |
| 0300 | commentary[2].french_commentary | …u^{(c)} par : _Celui qui est tombé, quoi qu'il eût les yeux ouverts_. Ou : _Celui… | …u^{(c)} par : _Celui qui est tombé, quoiqu'il eût les yeux ouverts_. Ou : _Celui… |
| 0300 | verses[5].french | Que vos pavillons font beaux, ô Jacob : que vos tentes font belles, ô Israël ! | Que vos pavillons sont beaux, ô Jacob : que vos tentes sont belles, ô Israël ! |
| 0300 | verses[5].latin | Quam pulchra tabernacula tua Jacob, et tent… | Quàm pulchra tabernacula tua Jacob, et tent… |
| 0302 | commentary[3].french_commentary | …n regorgeront : on la puisera à pleins sceaux, et leur postérité sera comme ces grands fleuves qui ne tarissent point, qui font la richesse et l'abondance des Provinces par où ils passent. On peut aussi l'expliquer en ce sens : Leurs champs seront bien arrosés, et ils jetteront leurs semences dans des lieux fertiles, et pleins d'humidité. Mais il vaut mieux l'entendre, dans un sens figuré et prophétique, de la naissance du Messie. Les Septante^{(b)} l'ont expliqué de cette sorte : _Il sortira de la postérité d'Israël, un homme qui dominera sur plusieurs Nations._ Le Chaldéen, le Syriaque, et plusieurs Interprètes l'entendent de même. D'autres l'expliquent simplement des Israélites, dont la postérité est comparée à l'eau qui coule d'un sceau. Israël sera un peuple fécond, dont … | …n regorgeront : on la puisera à pleins seaux, et leur postérité sera comme ces grands fleuves qui ne tarissent point, qui font la richesse et l'abondance des Provinces par où ils passent. On peut aussi l'expliquer en ce sens : Leurs champs seront bien arrosés, et ils jetteront leurs semences dans des lieux fertiles, et pleins d'humidité. Mais il vaut mieux l'entendre, dans un sens figuré et prophétique, de la naissance du Messie. Les Septante^{(b)} l'ont expliqué de cette sorte : _Il sortira de la postérité d'Israël, un homme qui dominera sur plusieurs Nations._ Le Chaldéen, le Syriaque, et plusieurs Interprètes l'entendent de même. D'autres l'expliquent simplement des Israélites, dont la postérité est comparée à l'eau qui coule d'un seau. Israël sera un peuple fécond, dont … |
| 0302 | commentary[3].french_translation | L'eau coulera toujours de son sceau, et s'augmentera comme de grandes ea… | L'eau coulera toujours de son seau, et s'augmentera comme de grandes ea… |
| 0303 | commentary[1].french_commentary | … les eaux,_ ou sur les eaux. Les arbres feront si chargés de rosée, que l'eau cou… | … les eaux,_ ou sur les eaux. Les arbres seront si chargés de rosée, que l'eau cou… |
| 0303 | commentary[2].french_commentary | …amaritain et les Septante, lisent^{(g)} _Son Royaume sera élevé au dessus de Gog… | …amaritain et les Septante, lisent^{(g)} : _Son Royaume sera élevé au dessus de Gog… |
| 0304 | verses[10].latin | Iratusque Balac contra Balaam, complosis mani… | Iratúsque Balac contra Balaam, complosis mani… |
| 0304 | verses[12].french | …éclaré aux Députés que vous m'avez envoyez : | …éclaré aux Députés que vous m'avez envoyés : |
| 0304 | verses[8].latin | …is. Devorabunt gentes hostes illius, ossaque eorum confringent, et perforabunt sa… | …is. Devorabunt gentes hostes illius, ossáque eorum confringent, et perforabunt sa… |
| 0305 | commentary[3].french_commentary | …e ne fut point dans cette occasion, quoi que plusieurs Interprètes l'aient cru ai… | …e ne fut point dans cette occasion, quoique plusieurs Interprètes l'aient cru ai… |
| 0305 | verses[14].french | … contre celui-ci dans les derniers temps ? | … contre celui-ci dans les derniers temps. |
| 0305 | verses[15].latin | Sumpta igitur parabolâ, rursum ait : Dixit Balaam filius Beor : dixit… | Sumptâ igitur parabolâ, rursùm ait : Dixit Balaam filius Beor : dixit… |
| 0305 | verses[16].french | … Très-Haut, qui voit les visions du Tout Puissant, et qui en tombant a les yeux o… | … Très-Haut, qui voit les visions du Tout-Puissant, et qui en tombant a les yeux o… |
| 0306 | commentary[2].french_commentary | …eût parlé immédiatement auparavant, quoi qu'il ne l'ait pas nommé dans le verset … | …eût parlé immédiatement auparavant, quoiqu'il ne l'ait pas nommé dans le verset … |
| 0308 | verses[18].latin | Et erit Idumæa possessio ejus : hæreditas Seir cedet inimicis suis : Israël verò fort… | Et erit Idumæa possessio ejus : hereditas Seïr cedet inimicis suis : Israël verò fort… |
| 0310 | commentary[1].french_commentary | …ites ait pu être formé. On ne peut guères mettre plus de deux cent cinquante ans,… | …ites ait pu être formé. On ne peut guère mettre plus de deux cent cinquante ans,… |
| 0311 | verses[22].latin | Et fueris electus de stirpe Cin, quam-diu poteris permanere ? Assur enim capie… | Et fueris electus de stirpe Cin, quamdiu poteris permanere ? Assur enim capie… |
| 0312 | commentary[2].french_commentary | …ce sur ces peuples. Ces termes, _Assumpta parabola_, qui se lisent au commencement du verset, me portent à croire qu'il faut commencer ici un sens nouveau,, et le faire rapporter à ce qui se lit … | …ce sur ces peuples. Ces termes, _Assumptâ parabolâ_, qui se lisent au commencement du verset, me portent à croire qu'il faut commencer ici un sens nouveau, et le faire rapporter à ce qui se lit … |
| 0312 | commentary[3].french_commentary | …ute son érudition pour prouver que _Cittihim_, qui est ici dans l'Hébreu, signifi… | …ute son érudition pour prouver que _Citthim_, qui est ici dans l'Hébreu, signifi… |
| 0312 | verses[23].latin | Assumptaque Parabola iterum locutus est : Heu ! quis victurus est,… | Assumptáque Parabolâ iterùm locutus est : Heu ! quis victurus est,… |
| 0312 | verses[24].latin | …s de Italia, superabunt Assyrios, vastabuntque Hæbreos, et ad extremum etiam ipsi… | …s de Italia, superabunt Assyrios, vastabúntque Hæbreos, et ad extremum etiam ipsi… |
| 0315 | verses[3].latin | …st Israël Beelphegor : et iratus Dominus. | …st Israël Beelphegor : et iratus Dominus, |
| 0317 | commentary[4].french_commentary | …arla en général, et sans nommer personne, il les reprit de la liberté | …arla en général, et sans nommer personne ; il les reprit de la liberté |
| 0317 | verses[6].latin | …adianitidem, vidente Moyse, et omni turba filiorum Israël, qui flebant ante fores… | …adianitidem, vidente Moyse, et omni turbâ filiorum Israël, qui flebant ante fores… |
| 0318 | verses[7].latin | Quod cum vidisset Phinées filius Eleazari filii… | Quod cùm vidisset Phinées filius Eleazari filii… |
| 0319 | commentary[2].french_commentary | …ement marquer, qu'aussitôt que Phinées eût tué Zambri, la colère de Dieu s'arrêta… | …ement marquer, qu'aussitôt que Phinées eut tué Zambri, la colère de Dieu s'arrêta… |
| 0319 | verses[11].french | …arce qu'il a été animé de mon zèle contr'eux, pour m'empêcher de détruire moi-mêm… | …arce qu'il a été animé de mon zèle contre eux, pour m'empêcher de détruire moi-mêm… |
| 0319 | verses[11].latin | …vertit iram meam à filiis Israël : quia Zelo meo commotus est contra eos, ut non ipse delerem filios Israël in Zelo meo. | …vertit iram meam à filiis Israël : quia zelo meo commotus est contra eos, ut non ipse delerem filios Israël in zelo meo. |
| 0320 | footnotes[(a)].text | Exode 34:28. | Exode 32:28. |
| 0320 | verses[12].latin | Idcirco loquere ad eum : Ecce do ei pacem foede… | Idcircò loquere ad eum : Ecce do ei pacem foede… |
| 0320 | verses[13].latin | Et erit tam ipsi quam semini ejus pactum Sacerdotii sempiter… | Et erit tam ipsi quàm semini ejus pactum Sacerdotii sempiter… |
| 0321 | commentary[1].french_commentary | …ts naturels qui en excluaient. Mais, dit on encore : comment vérifier cette prome… | …ts naturels qui en excluaient. Mais, dit-on encore : comment vérifier cette prome… |
| 0322 | verses[14].latin | Erat autem nomen viri Israelitæ, qui occisus est cum Madianitide, Z… | Erat autem nomen viri Israëlitæ, qui occisus est cum Madianitide, Z… |
| 0323 | verses[1].latin | Postquam noxiorum sanguis effusus est, dixit Do… | Postquàm noxiorum sanguis effusus est, dixit Do… |
| 0323 | verses[15].latin | Porro mulier Madianitis, quæ pariter interfec… | Porrò mulier Madianitis, quæ pariter interfec… |
| 0323 | verses[16].latin | Locutusque est Dominus ad Moysen, dicens : | Locutúsque est Dominus ad Moysen, dicens : |
| 0323 | verses[18].latin | … hostiliter egerunt contra vos, et decepere insidiis per idolum Phogor, et Cozbi … | … hostiliter egerunt contra vos, et decepêre insidiis per idolum Phogor, et Cozbi … |
| 0324 | commentary[2].french_commentary | …le troisième dénombrement des Israélites ; depuis leur sortie de l'Égypte. Le prem… | …le troisième dénombrement des Israélites, depuis leur sortie de l'Égypte. Le prem… |
| 0324 | verses[2].latin | Numerate omnem summam filiorum Israel à viginti annis et supra, per domos et cognationes suas, cunctos… | Numerate omnem summam filiorum Israël à viginti annis et suprà, per domos et cognationes suas, cunctos… |
| 0325 | verses[5].latin | Ruben primogenitus Israel : hujus filius Henoch, à quo familia H… | Ruben primogenitus Israël : hujus filius Henoch, à quo familia H… |
| 0325 | verses[6].french | …harmi, de qui sortit la famille des Charinités. | …harmi, de qui sortit la famille des Charmites. |
| 0326 | verses[11].latin | Ut, Core pereunte, filii illius non perirent. | Ut, Core pereunte, filii ejus non perirent. |
| 0326 | verses[9].latin | …t Aaron in seditione Core, quando adversus Dominum rebellaverunt : | …t Aaron in seditione Core, quando adversùs Dominum rebellaverunt : |
| 0327 | commentary[10].latin_quote | ARAD. | AROD. |
| 0327 | commentary[4].latin_quote | JACHIM. | JACHIN. |
| 0327 | verses[13].latin | Zare, ab hoc familia Zareitarum : Saul, ab hoc familia Saulitarum. | Zare, ab hoc familia Zareïtarum : Saül, ab hoc familia Saülitarum. |
| 0328 | verses[20].french | … furent Séla chef de la famille des Sélaites ; Pharés, chef de la famille des Pha… | … furent Séla chef de la famille des Sélaïtes ; Pharés, chef de la famille des Pha… |
| 0328 | verses[20].latin | Fueruntque filii Juda per cognationes suas : Sela, à quo familia Selaitarum : Phares, à quo familia Pharesitarum : Zare, à quo familia Zareitarum : | Fuerúntque filii Juda per cognationes suas : Sela, à quo familia Selaitarum : Phares, à quo familia Pharesitarum : Zare, à quo familia Zareïtarum : |
| 0328 | verses[21].latin | Porro filii Phares : Hesron, à quo familia He… | Porrò filii Phares : Hesron, à quo familia He… |
| 0328 | verses[23].french | …rent Thola, chef de la famille des Tholaites ; Phua, chef de la famille des Phuaites ; | …rent Thola, chef de la famille des Tholaïtes ; Phua, chef de la famille des Phuaïtes ; |
| 0328 | verses[23].latin | …tiones suas : Thola, à quo familia Tholaitarum : Phua, à quo familia Phuaitarum : | …tiones suas : Thola, à quo familia Tholaïtarum : Phua, à quo familia Phuaïtarum : |
| 0329 | commentary[4].latin_quote | JAZER, | JEZER, |
| 0329 | verses[28].latin | …h per cognationes suas, Manasse et Ephraim. | …h per cognationes suas, Manasse et Ephraïm. |
| 0329 | verses[32].latin | Et Semida, à quo familia Semidaitarum : et Hepher, à quo familia Hepheri… | Et Semida, à quo familia Semidaïtarum : et Hepher, à quo familia Hepheri… |
| 0330 | footnotes[(c)].text | Genèse 46:20. | Genèse 46:21. |
| 0330 | verses[36].latin | Porro filius Suthala fuit Heran, à quo famili… | Porrò filius Suthala fuit Heran, à quo famili… |
| 0330 | verses[38].latin | …ii Benjamin in cognationibus suis : Bela à quo familia Belaitarum : Asbel, à quo… | …ii Benjamin in cognationibus suis : Bela, à quo familia Belaitarum : Asbel, à quo… |
| 0331 | commentary[1].french_translation | "Quarante cinq mille six cents. | Quarante-cinq mille six cents. |
| 0331 | verses[41].french | Ce sont là les enfants de Benjamin divisez par familles, qui se trouvèrent au nomb… | Ce sont là les enfants de Benjamin divisés par familles, qui se trouvèrent au nomb… |
| 0331 | verses[42].french | Les enfants de Dan divisez par familles, furent Suham chef de la famille des Suhamites. Voilà les enfants de Dan divisez par familles. | Les enfants de Dan divisés par familles, furent Suham chef de la famille des Suhamites. Voilà les enfants de Dan divisés par familles. |
| 0331 | verses[44].french | …aïtes ; Jessui, chef de la famille des Jésuites ; Brie, chef de la famille des Briéites. | …aïtes ; Jessui, chef de la famille des Jessuites ; Brié, chef de la famille des Briéites. |
| 0331 | verses[44].latin | …tiones suas : Jemna, à quo familia Jemnaitarum : Jessui, à quo familia Jessuitaru… | …tiones suas : Jemna, à quo familia Jemnaïtarum : Jessui, à quo familia Jessuitaru… |
| 0331 | verses[45].french | Les fils de Brie furent Heber chef de la famille des Heb… | Les fils de Brié furent Heber chef de la famille des Heb… |
| 0331 | verses[47].french | Ce sont-là les familles des fils d'Aser, qui se … | Ce sont là les familles des fils d'Aser, qui se … |
| 0332 | commentary[3].french_commentary | … Livre, ils se trouvèrent au nombre de soixante-trois mille cinq cent cinquante. ^{(c)} … | … Livre, ils se trouvèrent au nombre de six cent trois mille cinq cent cinquante. ^{(c)} … |
| 0332 | verses[50].french | … qui se trouvèrent au nombre de quarante cinq mille quatre cents hommes. | … qui se trouvèrent au nombre de quarante-cinq mille quatre cents hommes. |
| 0332 | verses[51].latin | Ista est summa filiorum Israel, qui recensiti sunt, sexcenta millia, … | Ista est summa filiorum Israël, qui recensiti sunt, sexcenta millia, … |
| 0332 | verses[52].latin | Locutusque est Dominus ad Moysen, dicens : | Locutúsque est Dominus ad Moysen, dicens : |
| 0333 | commentary[1].french_commentary | …(d)} qu'avant que de tirer au sort, on eut déjà partagé la terre, suivant le nombre et la force des Tribus, et qu'ensuite ce partage fut confirmé par le sort, que Dieu permit qui tombât conformément à ce qui avait été réglé auparavant. Mais il est bien plus croyable que l'on tira premièrement le nom d'une Tribu d'une cruche où étaient les noms des Tribus qui n'avaient point encore reçu leur partage, et qu'ensuite on tirait un autre billet, où était désigné un certain canton du pays, par exemple, les environs de Jéricho, les montagnes du Midi du pays ; par exemple, les environs de … | …(d)} qu'avant que de tirer au sort, on eût déjà partagé la terre, suivant le nombre et la force des Tribus, et qu'ensuite ce partage fut confirmé par le sort, que Dieu permit qui tombât conformément à ce qui avait été réglé auparavant. Mais il est bien plus croyable que l'on tira premièrement le nom d'une Tribu, d'une cruche où étaient les noms des Tribus qui n'avaient point encore reçu leur partage, et qu'ensuite on tirait un autre billet, où était désigné un certain canton du pays ; par exemple, les environs de … |
| 0334 | commentary[1].french_commentary | …re dignité de la République pour le sacre, et ayant en main l'oracle de l'Urim et… | …re dignité de la République pour le sacré, et ayant en main l'oracle de l'Urim et… |
| 0334 | verses[58].french | Voici les familles de Levi : la famille de Lobni, la famille d'H… | Voici les familles de Lévi : la famille de Lobni, la famille d'H… |
| 0334 | verses[58].latin | He sunt familiæ Levi. Familia Lobni, familia Hebroni, familia Moholi, familia Musi, familia Core. At vero Caath genuit Amram : | Hæ sunt familiæ Levi. Familia Lobni, familia Hebroni, familia Moholi, familia Musi, familia Core. At verò Caath genuit Amram : |
| 0334 | verses[59].french | Qui eut pour femme Jochabed fille de Levi, qui lui naquit en Égypte. Jochabed e… | Qui eut pour femme Jochabed fille de Lévi, qui lui naquit en Égypte. Jochabed e… |
| 0335 | footnotes[(a)].text | …ר ילדה אתה ללוי במצרים ותלד לעמרם את אהרון ואת משה | …ר ילדה אתה ללוי במצרים ותלד לעמרם את אהרן ואת משה |
| 0335 | footnotes[(b)].text | …ύπτῳ, καὶ ἔτεκε τῷ Ἀμβρὰμ τὸν Ἀαρὼν καὶ τὸν Μωυσῆν. | …ύπτῳ, καὶ ἔτεκε τῷ Ἀμβρὰμ τὸν Ἀαρὼν καὶ Μωϋσῆν. |
| 0335 | verses[61].latin | Quorum Nadab et Abiu mortui sunt, cum obtulissent ignem alienum coram Domino… | Quorum Nadab et Abiu mortui sunt, cùm obtulissent ignem alienum coram Domino… |
| 0335 | verses[62].french | …eux qui furent comptés _de la Tribu de Levi_, se trouvèrent au nombre de vingt-tr… | …eux qui furent comptés _de la Tribu de Lévi_, se trouvèrent au nombre de vingt-tr… |
| 0335 | verses[62].latin | Fueruntque omnes qui numerati sunt, viginti tria millia generis masculini, ab uno mense et supra : quia non sunt recensiti inter filios Israel, nec eis cum ceteris data possessio est. | Fuerúntque omnes qui numerati sunt, viginti tria millia generis masculini, ab uno mense et suprà : quia non sunt recensiti inter filios Israël, nec eis cum cæteris data possessio est. |
| 0335 | verses[63].french | C'est-là le nombre des enfants d'Israël, qui f… | C'est là le nombre des enfants d'Israël, qui f… |
| 0335 | verses[63].latin | Hic est numerus filiorum Israel, qui descripti sunt à Moyse et Eleazaro sacerdote, in campestribus Moab supra Jordanem contra Jericho. | Hic est numerus filiorum Israël, qui descripti sunt à Moyse et Eleazaro sacerdote, in campestribus Moab suprà Jordanem contra Jericho. |
| 0336 | verses[64].latin | …ti sunt à Moyse et Aaron in deserto Sinai. | …ti sunt à Moyse et Aaron in deserto Sinaï. |
| 0336 | verses[65].latin | …uòd omnes morerentur in solitudine. Nullusque remansit ex eis, nisi Caleb filius … | …uòd omnes morerentur in solitudine. Nullúsque remansit ex eis, nisi Caleb filius … |
| 0338 | verses[6].latin | …em inter cognatos patris sui, et ei in hereditatem succedant. | …em inter cognatos patris sui, et ei in hæreditatem succedant. |
| 0338 | verses[7].latin | Ad filios autem Israel loqueris hæc : | Ad filios autem Israël loquêris hæc : |
| 0338 | verses[8].latin | Homo cum mortuus fuerit absque filio, ad filiam ejus transibit hereditas. | Homo cùm mortuus fuerit absque filio, ad filiam ejus transibit hæreditas. |
| 0339 | commentary[2].latin_quote | SI AUTEM NEC PATRUOS HABUERIT, DABITUR HEREDITAS HIS QUI EI PROXIMI SUNT. | SI AUTEM NEC PATRUOS HABUERIT, DABITUR HÆREDITAS HIS QUI EI PROXIMI SUNT. |
| 0339 | verses[10].latin | Quod si et fratres non fuerint, dabitis hereditatem fratribus patris ejus. | Quòd si et fratres non fuerint, dabitis hæreditatem fratribus patris ejus. |
| 0340 | verses[14].latin | …re me voluistis coram ea super aquas ; he sunt aquæ contradictionis in Cades dese… | …re me voluistis coram ea super aquas ; hæ sunt aquæ contradictionis in Cades dese… |
| 0341 | verses[18].latin | Dixitque Dominus ad eum : Tolle Josue filium… | Dixítque Dominus ad eum : Tolle Josue filium… |
| 0342 | commentary[1].french_commentary | …t ce qu'il doit observer dans son emploi, ou, vous lui ordonnerez de ma part, en … | …t ce qu'il doit observer dans son emploi ; ou, vous lui ordonnerez de ma part, en … |
| 0342 | verses[21].french | …e. Et selon la réponse d'Éléazar, Josué sera toutes choses, et avec lui tous les … | …e. Et selon la réponse d'Éléazar, Josué fera toutes choses, et avec lui tous les … |
| 0343 | verses[2].latin | Præcipe filiis Israel, et dices ad eos : Oblationem meam, et… | Præcipe filiis Israël, et dices ad eos : Oblationem meam, et… |
| 0344 | verses[6].latin | …m juge est quod obtulistis in monte Sinai, in odorem suavissimum incensi Domini. | …m juge est quod obtulistis in monte Sinaï, in odorem suavissimum incensi Domini. |
| 0345 | verses[8].latin | Alterumque agnum similiter offeretis ad vesper… | Alterúmque agnum similiter offeretis ad vesper… |
| 0346 | commentary[2].french_commentary | …ient des mois égaux entre eux. Quant au second point qui regarde l'antiquité des Néomé… | …ient des mois égaux entre eux. Quant au premier point qui regarde l'antiquité des Néomé… |
| 0346 | verses[11].french | …ier, sept agneaux de l'année sans défaut, amis ; | …ier, sept agneaux de l'année sans défaut ; |
| 0347 | commentary[1].french_commentary | …Néoménie. Lucien dit, en raillant, à Empedocles : ^{(c)} Aussitôt que je serai de retour en Grèce, je me souviendrai de sacrifier dans mon foyer, et de faire pour vous des vœux à la Lune, en bâillant vers elle par trois fois. Les Latins avaient les mêmes superstitions envers la Lune, que les Grecs. Anciennement, dit Macrobe, ^{(d)} les Prêtres inférieurs étaient chargés d'observer l'apparition de la nouvelle Lune, et d'en donner avis au Roi des Sacrifices. L'on se réjouissait alors, ^{(e)} et l'on buvait, comme pour saluer cet Astre naissant ; on élevait les mains vers le Ciel, et les Prêtres étaient obligés de sacrifier à Junon. ^{(f)} Les Égyptiens avaient, dit-on, ^{(g)} la même coutume ; et les Turcs encore aujourd'hui honorent les premiers jours du mois, d'une façon particulière. Mais que peut-on conclure de tout cela, pour l'origine des Néoménies parmi les Hébreux ? N'est-il pas bien plus probable que c'est à l'imitation des Israélites, que les Gentils ont voulu honorer les premiers jours du mois ; et ne sait-on pas que les Païens eux-mêmes raillaient ceux d'entre eux qui observaient cette fête, comme des imitateurs ridicules des Juifs ? ^{(h)} _Hodie tricesima Sabbatha. Vin tu Curtis Judæis oppedere ? Nulla mihi, inquam, Relligio est. At mi : sum paulò infirmior unus Multorum._ N… | …Néoménie. Lucien dit, en raillant, à Empédocle : ^{(c)} Aussitôt que je serai de retour en Grèce, je me souviendrai de sacrifier dans mon foyer, et de faire pour vous des vœux à la Lune, en bâillant vers elle par trois fois. Les Latins avaient les mêmes superstitions envers la Lune, que les Grecs. Anciennement, dit Macrobe, ^{(d)} les Prêtres inférieurs étaient chargés d'observer l'apparition de la nouvelle Lune, et d'en donner avis au Roi des Sacrifices. L'on se réjouissait alors, ^{(e)} et l'on buvait, comme pour saluer cet Astre naissant ; on élevait les mains vers le Ciel, et les Prêtres étaient obligés de sacrifier à Junon. ^{(f)} Les Égyptiens avaient, dit-on, ^{(g)} la même coutume ; et les Turcs encore aujourd'hui honorent les premiers jours du mois, d'une façon particulière. Mais que peut-on conclure de tout cela, pour l'origine des Néoménies parmi les Hébreux ? N'est-il pas bien plus probable que c'est à l'imitation des Israélites, que les Gentils ont voulu honorer les premiers jours du mois ; et ne sait-on pas que les Païens eux-mêmes raillaient ceux d'entre eux qui observaient cette fête, comme des imitateurs ridicules des Juifs ? ^{(h)} _Hodie tricesima Sabbatha. Vin tu Curtis Judæis oppedere ? Nulla mihi, inquam, Relligio est. At mî : sum paulò infirmior unus Multorum._ N… |
| 0348 | verses[12].latin | Et tres decimas similæ oleo consperse in sacrificio per singulos vitulos : et duas decimas similæ oleo consperse per singulos arietes : | Et tres decimas similæ oleo conspersæ in sacrificio per singulos vitulos : et duas decimas similæ oleo conspersæ per singulos arietes : |
| 0348 | verses[14].french | … et une quatrième pour l'agneau. Ce sera-là l'holocauste qui s'offrira tous les m… | … et une quatrième pour l'agneau. Ce sera là l'holocauste qui s'offrira tous les m… |
| 0349 | verses[20].latin | Et sacrificia singulorum ex simila quæ conspersa sit oleo : tres decimas p… | Et sacrificia singulorum ex similâ quæ conspersa sit oleo : tres decimas p… |
| 0350 | verses[28].latin | Atque in sacrificiis eorum, simile oleo conspersæ tres decimas per singulo… | Atque in sacrificiis eorum, similæ oleo conspersæ tres decimas per singulo… |
| 0351 | chapter_summary | Sacrifices pour le fête des Trompettes, pour celle de l'Ex… | Sacrifices pour la fête des Trompettes, pour celle de l'Ex… |
| 0351 | verses[3].latin | …n sacrificiis eorum similæ oleo consperse tres decimas per singulos vitulos, duas… | …n sacrificiis eorum similæ oleo conspersæ tres decimas per singulos vitulos, duas… |
| 0352 | commentary[3].french_commentary | …es ordinaires de tous les jours, et leur libations. | …es ordinaires de tous les jours, et leurs libations. |
| 0352 | verses[12].latin | Quintadecimà vero die mensis septimi, quæ vobis sancta er… | Quintadecimâ verò die mensis septimi, quæ vobis sancta er… |
| 0352 | verses[9].latin | Et in sacrificiis eorum, simile oleo conspersæ tres decimas per singulo… | Et in sacrificiis eorum, similæ oleo conspersæ tres decimas per singulo… |
| 0353 | commentary[1].french_commentary | …du voyage des Israélites dans le désert.,On a parlé plus au long de cette solenni… | …du voyage des Israélites dans le désert. On a parlé plus au long de cette solenni… |
| 0353 | verses[13].latin | Offeretisque holocaustum in odorem suavissimum D… | Offeretísque holocaustum in odorem suavissimum D… |
| 0353 | verses[18].latin | Sacrificiaque et libamina singulorum per vitulos, … | Sacrificiáque et libamina singulorum per vitulos, … |
| 0353 | verses[19].latin | … absque holocausto sempiterno, sacrificioque et libamine ejus. | … absque holocausto sempiterno, sacrificióque et libamine ejus. |
| 0353 | verses[21].latin | Sacrificiaque et libamina singulorum, per vitulos,… | Sacrificiáque et libamina singulorum, per vitulos,… |
| 0353 | verses[22].latin | … absque holocausto sempiterno, sacrificioque et libamine ejus. | … absque holocausto sempiterno, sacrificióque et libamine ejus. |
| 0354 | verses[24].latin | …um, per vitulos, et arietes et agnos rite celebrabitis. | …um, per vitulos, et arietes et agnos ritè celebrabitis. |
| 0354 | verses[27].latin | …um per vitulos, et arietes, et agnos rite celebrabitis ; | …um per vitulos, et arietes, et agnos ritè celebrabitis ; |
| 0354 | verses[30].latin | …m, per vitulos, et arietes, et agnos rite celebrabitis : | …m, per vitulos, et arietes, et agnos ritè celebrabitis : |
| 0354 | verses[33].latin | …rum per vitulos, et arietes et agnos rite celebrabitis. | …rum per vitulos, et arietes et agnos ritè celebrabitis. |
| 0354 | verses[35].french | Le huitième jour qui sera le plus célébré, vous ne ferez aucune œuvre servile, | Le huitième jour qui sera le plus célèbre, vous ne ferez aucune œuvre servile, |
| 0355 | verses[37].latin | Sacrificiaque et libamina singulorum per vitulos e… | Sacrificiáque et libamina singulorum per vitulos e… |
| 0355 | verses[38].latin | … absque holocausto sempiterno, sacrificioque ejus et libamine. | … absque holocausto sempiterno, sacrificióque ejus et libamine. |
| 0356 | chapter_summary | Lois pour les Vœux. Un père avait pouvoir de dégager sa… | Lois touchant les vœux. Un père avait pouvoir de dégager sa… |
| 0356 | commentary[1].french_commentary | … les hommes à tenir leur parole. Et quoi que dans la rigueur nous ne puissions rien promettre à Dieu qui ne soit à lui, il est vrai néanmoins que nous pouvons nous obliger pour sa gloire, à quelque chose de mieux, de plus élevé, de plus parfait, que ce qu'il exige de nous, suivant la rigueur de ses Lois ; et lors que nous avons fait de telles promesses, il est sans contredit que nous ne pouvons y manquer, sans nous rendre coupables de prévarication, et d'infidélité envers Dieu. Les Hébreux n'approuvent point les vœux : ils disent sans raison, qu'il suffit de bien observer la Loi ; et que quiconque fait un vœu, c'est comme s'il bâtissait un Autel sur les hauts lieux ; et que celui qui le confirme, fait comme s'il immolait des hosties sur cet Autel. ^{(a)} Ces Docteurs enseignent aussi mal à propos, que les vœux n'obligent point, à moins qu'ils ne soient exprimés par des paroles ; suivant ce qui est dit ici, selon l'Hébreu : _Il exécutera tout ce qui est sorti de sa bouche._ Et dans le Lévitique : ^{(b)} | … les hommes à tenir leur parole. Et quoique dans la rigueur nous ne puissions rien promettre à Dieu qui ne soit à lui, il est vrai néanmoins que nous pouvons nous obliger pour sa gloire, à quelque chose de mieux, de plus élevé, de plus parfait, que ce qu'il exige de nous, suivant la rigueur de ses Lois ; et lorsque nous avons fait de telles promesses, il est sans contredit que nous ne pouvons y manquer, sans nous rendre coupables de prévarication, et d'infidélité envers Dieu. Les Hébreux n'approuvent point les vœux : ils disent sans raison, qu'il suffit de bien observer la Loi ; et que quiconque fait un vœu, c'est comme s'il bâtissait un Autel sur les hauts lieux ; et que celui qui le confirme, fait comme s'il immolait des hosties sur cet Autel. ^{(a)} Ces Docteurs enseignent aussi mal à propos, que les vœux n'obligent point, à moins qu'ils ne soient exprimés par des paroles ; suivant ce qui est dit ici, selon l'Hébreu : _Il exécutera tout ce qui est sorti de sa bouche._ Et dans le Deutéronome : ^{(b)} |
| 0356 | verses[1].latin | Narravitque Moyses filiis Israel omnia quæ ei Dominus imperarat : | Narravitque Moyses filiis Israël omnia quæ ei Dominus imperarat : |
| 0356 | verses[2].latin | …s est ad Principes Tribuum filiorum Israel : Iste est sermo quem præcepit Dominus… | …s est ad Principes Tribuum filiorum Israël : Iste est sermo quem præcepit Dominus… |
| 0357 | commentary[2].french_commentary | Quoi que la Loi n'exprime ici que les filles en bas âge, et qui sont encore dans la maison de leurs pères, les Docteurs Juifs enseignent néanmoins, qu'on doit comprendre sous la même Loi les garçons en bas âge, et même les filles, quoi qu'âgées, qui demeurent dans la maison d… | Quoique la Loi n'exprime ici que les filles en bas âge, et qui sont encore dans la maison de leurs pères, les Docteurs Juifs enseignent néanmoins, qu'on doit comprendre sous la même Loi les garçons en bas âge, et même les filles, quoiqu'âgées, qui demeurent dans la maison d… |
| 0358 | commentary[1].french_commentary | …u'ils fussent mis en liberté. Les Perses, avaient les mêmes pratiques, que quelqu… | …u'ils fussent mis en liberté. Les Perses avaient les mêmes pratiques, que quelqu… |
| 0359 | verses[11].latin | Uxor in domo viri cum se voto constrinxerit et juramento, | Uxor in domo viri cùm se voto constrinxerit et juramento, |
| 0359 | verses[8].latin | …t non contradixerit, voti rea erit, reddetque quodcumque promiserit. | …t non contradixerit, voti rea erit, reddétque quodcumque promiserit. |
| 0359 | verses[9].latin | …ritas fecerit pollicitationes ejus, verbaque quibus obstrinxerat animam suam : pr… | …ritas fecerit pollicitationes ejus, verbáque quibus obstrinxerat animam suam : pr… |
| 0360 | commentary[3].latin_quote | SI VOVERIT … UT PER JEJUNIUM, VEL CETERARUM RERUM ABSTINENTIAM AFFLIGAT ANIM… | SI VOVERIT … UT PER JEJUNIUM, VEL CÆTERARUM RERUM ABSTINENTIAM AFFLIGAT ANIM… |
| 0361 | verses[16].latin | Sin autem contradixerit, postquam rescivit, portabit ipse iniquitatem ej… | Sin autem contradixerit, postquàm rescivit, portabit ipse iniquitatem ej… |
| 0362 | verses[1].latin | Locutusque est Dominus ad Moysen, dicens : | Locutúsque est Dominus ad Moysen, dicens : |
| 0362 | verses[17].french | Ce sont la les lois que le Seigneur a données a Moise. pour être gardées entre le mari et la femme, entre le père et la fille qui est encore toute jeune. ou qui demeure en la maison de son père… | Ce sont là les lois que le Seigneur a données à Moïse, pour être gardées entre le mari et la femme, entre le père et la fille qui est encore toute jeune, ou qui demeure en la maison de son père… |
| 0362 | verses[2].latin | Ulciscere prius filios Israel de Madianitis, et sic colligeris ad populum tuum. | Ulciscere priùs filios Israël de Madianitis, et sic colligêris ad populum tuum. |
| 0364 | verses[7].latin | Cumque pugnassent contra Madianitas, atque… | Cùmque pugnassent contra Madianitas, atque… |
| 0365 | verses[9].latin | Ceperuntque mulieres eorum, et parvulos, omniaque pecora et cunctam supellectilem : qu… | Ceperúntque mulieres eorum, et parvulos, omniáque pecora et cunctam supellectilem : qu… |
| 0366 | commentary[1].french_commentary | L'Hébreu, ^{(a)} et les Septante _Ils dépouillèrent, ils pillèrent toute … | L'Hébreu, ^{(a)} et les Septante : _Ils dépouillèrent, ils pillèrent toute … |
| 0367 | verses[15].latin | Ait : Cur fœminas reservastis ? | Ait : Cur feminas reservastis ? |
| 0367 | verses[18].latin | Puellas autem et omnes fœminas virgines reservate vobis : | Puellas autem et omnes feminas virgines reservate vobis : |
| 0368 | commentary[2].french_commentary | …satisfaire à la loi, qui déclare souillé tous ceux qui ont touché un mort, et qu… | …satisfaire à la loi, qui déclare souillés tous ceux qui ont touché un mort, et qu… |
| 0368 | verses[22].french | …, l'airain, le fer, le plomb, et l'étain. | …, l'airain, le fer, le plomb, et l'étain, |
| 0368 | verses[22].latin | …et æs, et ferrum, et plumbum, et stannum. | …et æs, et ferrum, et plumbum, et stannum, |
| 0370 | footnotes[(b)].text | Homère, Iliade, Λ. | Homère, Iliade, Α. |
| 0371 | commentary[1].french_commentary | delay de ce Capitaine, dans l'espérance qu'il… | délai de ce Capitaine, dans l'espérance qu'il… |
| 0371 | commentary[2].french_commentary | …prises, fut de six cent soixante-quinze brebis_, c'est-à-dire, ou- | …prises, fut de six cent soixante-quinze mille brebis_, c'est-à-dire, ou- |
| 0371 | verses[31].latin | Feceruntque Moyses et Eleazar, sicut præcepera… | Fecerúntque Moyses et Eleazar, sicut præcepera… |
| 0372 | commentary[1].french_commentary | …re de brebis ; ou, selon d'autres^{(a)} _le restant des dépouilles qu'on avait p… | …re de brebis ; ou, selon d'autres^{(a)} : _le restant des dépouilles qu'on avait p… |
| 0372 | verses[42].latin | Ex media parte filiorum Israel, quam separaverat his qui in prælio fu… | Ex media parte filiorum Israël, quam separaverat his qui in prælio fu… |
| 0372 | verses[43].latin | De media vero parte quæ contigerat reliquæ multitudin… | De media verò parte quæ contigerat reliquæ multitudin… |
| 0373 | verses[48].latin | …ercitûs ad Moysen, et tribuni, centurionesque, dixerunt : | …ercitûs ad Moysen, et tribuni, centurionésque, dixerunt : |
| 0374 | commentary[4].french_commentary | …a main droite, dans l'Ecclésiastique 21:14. Plusieurs entendent l'Hébreu _hagil_, ^{(f)} d'un collier. le Syriaque, des pendants d'oreilles. Ézé… | …a main droite, dans l'Ecclésiastique 21:24. Plusieurs entendent l'Hébreu _hagil_, ^{(f)} d'un collier. Le Syriaque, des pendants d'oreilles. Ézé… |
| 0374 | commentary[5].french_commentary | …les Madianites allaient à la guerre, parez de tout ce qu'ils avaient de plus riche… | …les Madianites allaient à la guerre, parés de tout ce qu'ils avaient de plus riche… |
| 0374 | footnotes[(b)].text | Papias. Armilla propria virorum sunt, ab armorum virtute, quæ quondam virilia dicebantur, eadem et circuli et brachiales rotundæ. Virilia est dérivé de vir, et armilla d'armus l… | Papias. Armillæ propriæ virorum sunt, ab armorum virtute, quæ quondam viriliæ dicebantur, eædem et circuli et brachiales rotundæ. Viriliæ est dérivé de vir, et armilla d'armus l… |
| 0376 | commentary[2].french_commentary | …et 36 de ce chapitre, et dans Josué 13:24, 27. Elle était de la Tribu de Gad, ^{(a)}… | …et 36 de ce chapitre, et dans Josué 13:27. Elle était de la Tribu de Gad, ^{(a)}… |
| 0376 | commentary[3].french_commentary | …b)} aussi bien que de _Dibon_, et de _Jaser_. | …b)} aussi bien que de _Dibon_, et de _Jazer_. |
| 0376 | verses[1].latin | …illis in jumentis infinita substantia. Cumque vidissent Jazer et Galaad aptas ani… | …illis in jumentis infinita substantia. Cùmque vidissent Jazer et Galaad aptas ani… |
| 0376 | verses[3].french | Ataroth, Dibon, Jaser, Nemra, Hésebon, et Elealé, et Saban, et Nebo, et Beon, | Ataroth, Dibon, Jazer, Nemra, Hésebon, Elealé, Saban, Nebo, et Beon, |
| 0376 | verses[4].latin | …ussit Dominus in conspectu filiorum Israel, regio uberrima est ad pastum animaliu… | …ussit Dominus in conspectu filiorum Israël, regio uberrima est ad pastum animaliu… |
| 0377 | commentary[4].french_commentary | …met Béel-Mehon près d'une montagne de de là le Jourdain, où il y a des eaux chaud… | …met Béel-Mehon près d'une montagne de delà le Jourdain, où il y a des eaux chaud… |
| 0377 | verses[5].latin | Precamurque si invenimus gratiam coram te, ut d… | Precamúrque si invenimus gratiam coram te, ut d… |
| 0377 | verses[6].latin | …fratres vestri ibunt ad pugnam, et vos hic sedebitis ? | …fratres vestri ibunt ad pugnam, et vos hîc sedebitis ? |
| 0377 | verses[7].latin | Cur subvertitis mentes filiorum Israel, ne transire audeant in locum, quem ei… | Cur subvertitis mentes filiorum Israël, ne transire audeant in locum, quem ei… |
| 0377 | verses[8].latin | Nonne ita egerunt patres vestri quando mis… | Nónne ita egerunt patres vestri quando mis… |
| 0378 | verses[9].latin | Cumque venissent usque ad Vallem botri, lu… | Cùmque venissent usque ad Vallem botri, lu… |
| 0379 | verses[13].latin | Iratusque Dominus adversùm Israel, circumduxit eum per desertum, quadrag… | Iratúsque Dominus adversùm Israël, circumduxit eum per desertum, quadrag… |
| 0379 | verses[14].latin | … ut augeretis furorem Domini contra Israel. | … ut augeretis furorem Domini contra Israël. |
| 0379 | verses[16].latin | …m, parvulis quoque nostris urbes munitas. | …m, parvulis quoque nostris urbes munitas, |
| 0381 | commentary[1].french_commentary | … Jourdain, et plus outre_, ni en ce pays là, ni ailleurs, au cas qu'on y fasse de… | … Jourdain, et plus outre_, ni en ce pays-là, ni ailleurs, au cas qu'on y fasse de… |
| 0381 | commentary[4].french_commentary | …vec les deux autres, soit que cette demie Tribu ne se soit jointe à Ruben et à Gad… | …vec les deux autres, soit que cette demi-Tribu ne se soit jointe à Ruben et à Gad… |
| 0382 | verses[28].latin | …t principibus familiarum per tribus Israel, et dixit ad eos : | …t principibus familiarum per tribus Israël, et dixit ad eos : |
| 0382 | verses[31].latin | Responderuntque filii Gad, et filii Ruben : Sicut … | Responderúntque filii Gad, et filii Ruben : Sicut … |
| 0383 | commentary[2].french_commentary | …mille pas. Saint Jérôme dit, qu'_Astarot_ est éloignée d'Adra de six mille pas. … | …mille pas. Saint Jérôme dit, qu'_Astaroth_ est éloignée d'Adra de six mille pas. … |
| 0383 | commentary[4].french_commentary | On peut voir ce qu'on a dit plus-haut sur _Atharot_, verset 3. L'Hébreu ne fait qu'une ville d'Atharot : ou _Ethrot_, et de _Sophan_. On ignore … | On peut voir ce qu'on a dit plus haut sur _Atharot_, verset 3. L'Hébreu ne fait qu'une ville d'Atharot ou _Ethrot_, et de _Sophan_. On ignore … |
| 0383 | commentary[5].latin_quote | JEGBAA. | JECBAA. |
| 0384 | commentary[3].latin_quote | BET-ARAN. | BETH-ARAN. |
| 0384 | commentary[5].french_commentary | …} peut marquer, que chacun de ceux qui rétablis- | …} peut marquer, que chacun de ceux qui rebâtis- |
| 0384 | verses[37].latin | Filii vero Ruben ædificaverunt Hesebon, et Eleale,… | Filii verò Ruben ædificaverunt Hesebon, et Eleale,… |
| 0385 | commentary[3].french_commentary | …ns les Paralipomènes, ^{(c)} que Manassés | …ns les Paralipomènes, ^{(c)} que Manassé |
| 0385 | verses[39].latin | Porro filii Machir, filii Manasse, perrexerun… | Porrò filii Machir, filii Manasse, perrexerun… |
| 0386 | commentary[1].french_commentary | …tre 7 des Paralipomènes. Et au chapitre 1 du même Livre, ^{(a)} on voit qu'Esron, de la Tribu de Juda, épousa une fille de Machir, dont il eut Segub, qui fut père de Jaïr. Enfin, dans un autre endroit des Paralipomènes, il semble qu'on donne à Machir pour fils, Happhim, et Saphan, et Salphaad. ^{(b)} _Machir autem accepit uxores filiis suis Happhim, et Saphan, et habuit sororem nomine Maacha ; nomen autem secundi Salphaad._ Quoi que dans les autres dénombrements généalogiques, ^{(c)} Salphaad soit toujours nommé fils de Hepher, petit-fils de Galaad, et arrière-petit-fils de Machir. Enfin, dans le dix-septième chapitre du Livre de Josué, on compte jusqu'à sept ou huit fils de Manassé. Pour concilier toutes ces différences apparentes, on doit remarquer que dans l'Écriture le nom de fils se prend souvent pour les descendants, mêmes éloignés, pour les successeurs, les fils adoptifs, et les fils qui n'appartiennent pas au père, selon l'ordre de la naissance, mais selon l'ordre de la Loi, comme lors qu'un homme étant mort sans enfants, son… | …tre 7 des Paralipomènes. Et au chapitre 2 du même Livre, ^{(a)} on voit qu'Esron, de la Tribu de Juda, épousa une fille de Machir, dont il eut Segub, qui fut père de Jaïr. Enfin, dans un autre endroit des Paralipomènes, il semble qu'on donne à Machir pour fils, Happhim, et Saphan, et Salphaad. ^{(b)} _Machir autem accepit uxores filiis suis Happhim, et Saphan, et habuit sororem nomine Maacha ; nomen autem secundi Salphaad._ Quoique dans les autres dénombrements généalogiques, ^{(c)} Salphaad soit toujours nommé fils de Hepher, petit-fils de Galaad, et arrière-petit-fils de Machir. Enfin, dans le dix-septième chapitre du Livre de Josué, on compte jusqu'à sept ou huit fils de Manassé. Pour concilier toutes ces différences apparentes, on doit remarquer que dans l'Écriture le nom de fils se prend souvent pour les descendants, même éloignés, pour les successeurs, les fils adoptifs, et les fils qui n'appartiennent pas au père, selon l'ordre de la naissance, mais selon l'ordre de la Loi, comme lorsqu'un homme étant mort sans enfants, son… |
| 0386 | reference_decisions[0].text | chapitre 7 des Paralipomènes | chapitre 7 |
| 0386 | reference_decisions[1].text | chapitre 1 | chapitre 2 |
| 0386 | reference_decisions[1].why | Imprimé chapitre 1 ; Hesron et la fille de Machir sont en 1 P… | Hesron et la fille de Machir sont en 1 P… |
| 0387 | verses[42].latin | Nobé quoque perrexit, et apprehendit Canath … | Nobe quoque perrexit, et apprehendit Canath … |
| 0389 | verses[7].french | …ant sortis de là, ils vinrent vis-à-vis de Phihahiroth, qui regarde Béel-sephon, et… | …ant sortis de là, ils vinrent vis-à-vis Phihahiroth, qui regarde Béel-sephon, et… |
| 0390 | commentary[2].french_translation | Sur La Mer rouge. | Sur la Mer rouge. |
| 0391 | commentary[2].french_commentary | …criture. Ce nom de Rethma signifie, un Génièvre ; les Septante lisent Rathanim. Aquila traduit un Génièvre ; et Symmaque, un Couvert, ^{(h)}… | …criture. Ce nom de Rethma signifie, un Genièvre ; les Septante lisent Rathanim. Aquila traduit un Genièvre ; et Symmaque, un Couvert, ^{(h)}… |
| 0391 | commentary[3].latin_quote | REMNOM-PHARES. | REMMOM-PHARES. |
| 0391 | footnotes[(c)].text | …1:10. Asor enim antiquitùs inter omnia régna hæc principatum tenebat. | …1:10. Asor enim antiquitùs inter omnia regna hæc principatum tenebat. |
| 0392 | footnotes[(i)].text | Josué 12:14. | Nombres 34:4. |
| 0393 | commentary[1].french_commentary | _censure Scorpionis,_ elle passe par Cades-Barné, Adar, Asemona. Josué appelle ailleurs _Hérad_, la ville qui est nommée ici Arada ; et il la met près de Lebna. Je pense que c'est la même qui est appellée dans la Genèse ^{(a)} du nom de _Bar… | _census Scorpionis,_ elle passe par Cades-Barné, Adar, Asemona. Josué appelle ailleurs _Hérad_, la ville qui est nommée ici Arada ; et il la met près de Lebna. Je pense que c'est la même qui est appelée dans la Genèse ^{(a)} du nom de _Bar… |
| 0393 | commentary[2].french_commentary | …u'on a dit sur Josué, en parlant de Bet-selet. | …u'on a dit sur Josué, en parlant de Bet-felet. |
| 0394 | commentary[5].french_commentary | …urs qui mettent Hasion-Gaber sur la mer méditerranéenne, | …urs qui mettent Hasion-Gaber sur la mer Méditerranée, |
| 0396 | verses[39].french | Étant âgé de cent vingt-trois ans. | Étant âgé de six-vingt-trois ans. |
| 0396 | verses[39].latin | Cum esset annorum centum viginti trium. | Cùm esset annorum centum viginti trium. |
| 0397 | commentary[5].french_commentary | …(c)} elle échut à la tribu de Ruben. ^{(d)} Elle est quelquefois attribuée à la t… | …(c)} elle échut à la tribu de Ruben. ^{(c)} Elle est quelquefois attribuée à la t… |
| 0397 | commentary[6].latin_quote | HELMONDEBLATAIM. | HELMONDEBLATAÏM. |
| 0397 | verses[45].french | …ils vinrent dresser leurs tentes à Dibon gad. | …ils vinrent dresser leurs tentes à Dibon-gad. |
| 0397 | verses[46].french | D'où ils allèrent camper à Helmon-deblathaim. | D'où ils allèrent camper à Helmondeblathaïm. |
| 0397 | verses[46].latin | …ssi, castrametati sunt in Helmondeblathaim. | …ssi, castrametati sunt in Helmondeblathaïm. |
| 0398 | commentary[1].french_commentary | …abites du temps de ce Prophète. Quelques uns distinguent _Helmon_ de _Deblathaïm,… | …abites du temps de ce Prophète. Quelques-uns distinguent _Helmon_ de _Deblathaïm,… |
| 0398 | commentary[3].french_commentary | …, dans la résolution de le passer au plutôt : mais comme on était campé dans les… | …, dans la résolution de le passer au plus tôt : mais comme on était campé dans les… |
| 0398 | footnotes[(b)].text | …. L'Hébreu : Arabot Moab. Les Septante. A l'Occident de Moab. | …. L'Hébreu : Arabot Moab. Les Septante. À l'Occident de Moab. |
| 0398 | verses[51].latin | …ndo transieritis Jordanem, intrantes Teram Chanaan, | …ndo transieritis Jordanem, intrantes Terram Chanaan, |
| 0399 | commentary[4].french_commentary | … Vous ruinerez tous les autels, les bois-sacrés, et les autres monuments supersti… | … Vous ruinerez tous les autels, les bois sacrés, et les autres monuments supersti… |
| 0399 | verses[54].latin | …gulis ut sors ceciderit, ita tribuetur hæreditas. Per tribus et familias possessi… | …gulis ut sors ceciderit, ita tribuetur hereditas. Per tribus et familias possessi… |
| 0401 | verses[1].latin | Locutusque est Dominus ad Moysen, dicens : | Locutúsque est Dominus ad Moysen, dicens : |
| 0401 | verses[2].latin | …æcipe filiis Israël, et dices ad eos : Cum ingressi fueritis Terram Chanaan, et i… | …æcipe filiis Israël, et dices ad eos : Cùm ingressi fueritis Terram Chanaan, et i… |
| 0401 | verses[3].latin | Pars meridiana incipiet a solitudine Sin, quæ est juxta Edom : et… | Pars meridiana incipiet à solitudine Sin, quæ est juxta Edom : et… |
| 0401 | verses[4].latin | …ita ut transeat in Senna, et perveniant a Meridie usque ad Cadesbarne, unde egred… | …ita ut transeat in Senna, et perveniant à Meridie usque ad Cadesbarne, unde egred… |
| 0402 | commentary[5].french_commentary | …e les rabbins et le Targum l'expliquent ; ^{(l)} Dieu donne aux Hébreux tout le terrain … | …e les rabbins et le Targum l'expliquent ^{(l)} : Dieu donne aux Hébreux tout le terrain … |
| 0403 | commentary[1].french_commentary | …l, ni aucun fleuve entre les Philistins de l'Égypte, à qui l'on puisse donner le nom de fleuve d'Égypte. Le torrent de Rinocorure naturellement ne peut porter ce nom ; il n'est point dans l'Égypte, et il n'est pas plus à l'Égypte qu'à la Palestine. Enfin, Strabon^{(a)} donne pour limites à la Phénicie du côté de l'Égypte, la ville de Péluse, située sur le bras du Nil, que nous prenons ici pour le fleuve d'Égypte ; et Ptolémée dit que la Palestine a pour bornes au Couchant cette partie de l'Égypte, qui s'étend jusqu'à la mer. Les Voyageurs ne reconnaissent point de fleuve entre Gaza et l'Égypte ; ^{(f)} Strabon n'y marque qu'une petite rivièr… | …l, ni aucun fleuve entre les Philistins et l'Égypte, à qui l'on puisse donner le nom de fleuve d'Égypte. Le torrent de Rinocorure naturellement ne peut porter ce nom ; il n'est point dans l'Égypte, et il n'est pas plus à l'Égypte qu'à la Palestine. Enfin, Strabon^{(a)} donne pour limites à la Phénicie du côté de l'Égypte, la ville de Péluse, située sur le bras du Nil, que nous prenons ici pour le fleuve d'Égypte ; et Ptolémée dit que la Palestine a pour bornes au Couchant cette partie de l'Égypte, qui s'étend jusqu'à la mer. Les Voyageurs ne reconnaissent point de fleuve entre Gaza et l'Égypte^{(f)} ; Strabon n'y marque qu'une petite rivièr… |
| 0404 | commentary[1].french_commentary | …tagne de la montagne_ (au Liban)_, et delà à l'entrée d'Emath._ Quelques Docteur… | …tagne de la montagne_ (au Liban)_, et de là à l'entrée d'Emath._ Quelques Docteur… |
| 0405 | commentary[2].french_translation | Delà à Emath. | De là à Emath. |
| 0406 | commentary[4].french_translation | La Ville de Henan.. | La Ville de Henan. |
| 0407 | verses[13].french | …aux enfants d'Israël, et leur dit : Voila quelle sera la terre que vous possédere… | …aux enfants d'Israël, et leur dit : Voilà quelle sera la terre que vous possédere… |
| 0407 | verses[17].french | …éazar grand-prêtre, et Josué fils de Nun. | …éazar grand-prêtre, et Josué fils de Nun, |
| 0407 | verses[17].latin | …t, Eleazar Sacerdos, et Josue filius Nun. | …t, Eleazar Sacerdos, et Josue filius Nun, |
| 0407 | verses[18].french | Avec un prince de chaque tribu. | Avec un prince de chaque tribu, |
| 0407 | verses[18].latin | …t singuli Principes de Tribubus singulis. | …t singuli Principes de Tribubus singulis, |
| 0408 | commentary[1].french_commentary | L'hébreu porte simplement : _Hain_, qui signifie une fontaine. Les Targu… | L'hébreu porte simplement : _Haïn_, qui signifie une fontaine. Les Targu… |
| 0408 | verses[23].latin | Filiorum Joseph, de Tribu Manassé, Hanniel filius Ephod. | Filiorum Joseph, de Tribu Manasse, Hanniel filius Ephod. |
| 0409 | verses[1].french | Le Seigneur dit encore à Moïse dans les plaines de Moab, le lon… | Le Seigneur dit encore ceci à Moïse dans les plaines de Moab, le lon… |
| 0410 | verses[4].latin | Quæ a muris civitatum forinsecus per circuitum, mille passuum spatio te… | Quæ à muris civitatum forinsecùs per circuitum, mille passuum spatio te… |
| 0411 | commentary[1].french_commentary | … destiné au labourage, au-delà des milles coudées qui étaient autour de la ville,… | … destiné au labourage, au-delà des mille coudées qui étaient autour de la ville,… |
| 0413 | commentary[1].french_commentary | …'asile. ^{(b)} Les petits-fils d'Hercules dressèrent à Athènes l'Autel de la Misé… | …'asile. ^{(b)} Les petits-fils d'Hercule dressèrent à Athènes l'Autel de la Misé… |
| 0414 | commentary[1].french_commentary | …'établir de nouveaux asiles, s'augmentaient tous les jours, dit Tacite, ^{(b)} » Les Temples se remplissaient d'esclaves scélérats ; les débiteurs se servaient du même privilège, pour se mettre à couvert des poursuites de leurs créanciers : on y recevait même des personnes soupçonnées, et accusées des plus grands crimes ; et l'autorité des Magistrats n'avait point assez de force pour réprimer ces abus, qui étaient soutenus par les peuples, comme une partie de la Religion de leurs Dieux. Sous l'Empereur Antonin on renouvela les anciennes plaintes contre les Villes Grecques, au sujet des asiles ; mais l'ancien usage prévalut ; et l'on voit, par les titres fastueux de Ville d'asile, de Ville libre, de Ville consacrée au service d'un Temple, que les Capitales des Provinces de l'Asie continuèrent de prendre sur leurs Médailles, qu'elles demeurèrent dans leur possession. Les Romains ne furent pas moins religieux que les Grecs, sur le sujet des asiles. Romulus Fondateur de la ville de Rome, avait accordé ce privilège à un bois, qui était joignant le Temple de Vejovis. ^{(c)} Toute la Ville de Rome était elle-même un asile ouvert à tous les Étrangers, selon la remarque de Saint Augustin. ^{(d)} Il y en avait divers autres en plusieurs endroits de l'Italie. Ovide^{(e)} parle d'un bois sacré près d'Ostie, qui jouissait de cette prérogative ; et Polybe^{(f)} assure, que ceux des Romains qui étaient condamnés à la mort, pouvaient se retirer à Naples, à Préneste, ou à Tivoli, pour y demeurer en sûreté. Ce droit passa du Temple de Jérusalem ; et des Temples des Gentils, aux Églises… | …'établir de nouveaux asiles, s'augmentait tous les jours, dit Tacite, ^{(b)} « Les Temples se remplissaient d'esclaves scélérats ; les débiteurs se servaient du même privilège, pour se mettre à couvert des poursuites de leurs créanciers : on y recevait même des personnes soupçonnées, et accusées des plus grands crimes ; et l'autorité des Magistrats n'avait point assez de force pour réprimer ces abus, qui étaient soutenus par les peuples, comme une partie de la Religion de leurs Dieux. » Sous l'Empereur Antonin on renouvela les anciennes plaintes contre les Villes Grecques, au sujet des asiles ; mais l'ancien usage prévalut ; et l'on voit, par les titres fastueux de Ville d'asile, de Ville libre, de Ville consacrée au service d'un Temple, que les Capitales des Provinces de l'Asie continuèrent de prendre sur leurs Médailles, qu'elles demeurèrent dans leur possession. Les Romains ne furent pas moins religieux que les Grecs, sur le sujet des asiles. Romulus Fondateur de la ville de Rome, avait accordé ce privilège à un bois, qui était joignant le Temple de Vejovis. ^{(c)} Toute la Ville de Rome était elle-même un asile ouvert à tous les Étrangers, selon la remarque de Saint Augustin. ^{(d)} Il y en avait divers autres en plusieurs endroits de l'Italie. Ovide^{(e)} parle d'un bois sacré près d'Ostie, qui jouissait de cette prérogative ; et Polybe^{(f)} assure, que ceux des Romains qui étaient condamnés à la mort, pouvaient se retirer à Naples, à Préneste, ou à Tivoli, pour y demeurer en sûreté. Ce droit passa du Temple de Jérusalem, et des Temples des Gentils, aux Églises… |
| 0415 | verses[10].french | …vous serez entrés dans le pays de Canaan. | …vous serez entrés dans le pays de Canaan, |
| 0415 | verses[11].french | … contre leur volonté le sang _d'un homme._ | … contre leur volonté le sang _d'un homme,_ |
| 0415 | verses[11].latin | …tivorum, qui nolentes sanguinem fuderint. | …tivorum, qui nolentes sanguinem fuderint : |
| 0415 | verses[12].latin | In quibus cum fuerit profugus, cognatus occisi non p… | In quibus cùm fuerit profugus, cognatus occisi non p… |
| 0417 | commentary[3].french_commentary | …ût retiré dans une ville de refuge, par the parent du mort, ce parent pouvait impu… | …ût retiré dans une ville de refuge, par le parent du mort, ce parent pouvait impu… |
| 0417 | verses[14].french | …ourdain, et trois dans le pays de Canaan. | …ourdain, et trois dans le pays de Canaan, |
| 0417 | verses[15].latin | Tam filiis Israël quam advenis atque peregrinis, ut confugiat… | Tam filiis Israël quàm advenis atque peregrinis, ut confugiat… |
| 0418 | verses[21].latin | Aut cum esset inimicus, manu percusserit, et i… | Aut cùm esset inimicus, manu percusserit, et i… |
| 0418 | verses[22].latin | Quod si fortuito, et absque odio, | Quòd si fortuitò, et absque odio, |
| 0420 | commentary[3].french_commentary | …pour se retirer dans une ville de refuge ; pour retourner dans son pays, jusqu'à l… | …pour se retirer dans une ville de refuge, pour retourner dans son pays, jusqu'à l… |
| 0421 | verses[1].latin | …iarum Galaad, filii Machir, filii Manassé, de stirpe filiorum Joseph : locutique … | …iarum Galaad, filii Machir, filii Manasse, de stirpe filiorum Joseph : locutique … |
| 0422 | commentary[1].french_commentary | … Tribu de Manassé, qui avait déjà son passage au-delà du Jourdain dans les montagn… | … Tribu de Manassé, qui avait déjà son partage au-delà du Jourdain dans les montagn… |
| 0422 | verses[2].latin | Tibi domino nostro, precepit Dominus ut Terram sorte divideres … | Tibi domino nostro, præcepit Dominus ut Terram sorte divideres … |
| 0422 | verses[3].latin | Quas si alterius Tribus homines uxores acceperint, sequetur po… | Quas si alterius Tribûs homines uxores acceperint, sequetur po… |
| 0422 | verses[4].latin | Atque ita fiet, ut cum jubilæus, id est, quinquagesimus annus… | Atque ita fiet, ut cùm jubilæus, id est, quinquagesimus annus… |
| 0423 | verses[5].latin | …sraël, et Domino præcipiente, ait : Recte tribus filiorum Joseph locuta est. | …sraël, et Domino præcipiente, ait : Rectè tribus filiorum Joseph locuta est. |
| 0423 | verses[6].latin | Et hæc lex super filiabus Salphaad a Domino promulgata est : Nubant quibus volunt, tantum ut suæ Tribus hominibus. | Et hæc lex super filiabus Salphaad à Domino promulgata est : Nubant quibus volunt, tantum ut suæ Tribûs hominibus. |
| 0424 | verses[8].french | …ges demeurent toujours dans les familles. | …ges demeurent toujours dans les familles, |
| 0424 | verses[8].latin | …ent : ut hæreditas permaneat in familiis. | …ent : ut hæreditas permaneat in familiis, |
| 0425 | verses[12].latin | De familia Manassé, qui fuit filius Joseph : et possessio,… | De familia Manasse, qui fuit filius Joseph : et possessio,… |
