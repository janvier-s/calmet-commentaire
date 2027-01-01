# Leviticus closing report

Files 33 to 358, plus the 31 introduction pages (preface, dissertations on leprosy and on Moloch). Vienna's scan is the
1717 second edition; some leaves are photographed twice in place of others and the volume stops at file 330.
**233 of the 326 pages have a Vienna image.** The other 93 were checked on our own scans only: 41-45, 66, 75-81, 83,
106-109, 111, 113-116, 127-129, 133, 137, 140, 143-145, 164-165, 167-171, 183-185, 187, 192, 206-207, 211, 213, 217,
223, 230, 232, 234-237, 241, 262, 274-275, 278-279, 298-299, 301, 331-358.

## What changed

- **Footnotes:** every note read against the print; Greek and Hebrew on enlarged crops, doubtful ones a second time.
- **Dropped phrases:** eight restored, and quotations cut at a page turn put back in the comment (58, 135, 233).
- **Words and punctuation:** about 80 misread words, over 20 of them a long s read as f (`font` for `sont`), and about
  55 marks on which both scans agree. Names made uniform with Exodus.
- **Bible references:** checked against the print and the Vulgate.
- **Italics in the verses:** the slant of the words in the French column measured (five pages by eye); seven missing italics
  added (74, 180, 209, 233, 277, 307, 338).
- **Printer's errors:** 60 corrected and listed in `data/03_levitique/errata.json`.

## Agent review

Sonnet and Opus read all 326 pages against the scans ($41.30 in recorded usage): 185 changes agreed by both readers and
133 settled by Opus over the last 276 pages, 47 and 19 over the first 50. 54 cards stayed open and were settled on the
print or by the sense; four accent questions were left as they were.

## Random pages

Ten whole pages read before the review (128, 139, 142, 283, 324, 325, 332, 334, 338, 348): four small slips, on 142
(`feront` for `seront`), 324 (a comma), 334 (a Hebrew letter), 338 (italics). The f and s pairs were then checked in the
whole book. Four more pages after the review (133, 184, 231, 234): a comma and a book number in a note, both on 184. The
numbers in the notes of the 100 pages where the scans' readings differed from ours were then read again: four wrong
(174, 273, 275, 357).

## Left open

- 284 (b): Nombres 15:5 kept as printed; 15:30 would fit the sentence better.
- 230 (b): first Greek words unreadable. 139 (c) and (d): Hebrew names of the birds not certain.
- Latin accents (`quòd`, `cùm`) follow the print only where a reader restored them, as in Exodus.

## Later rules (January 2027)

The 12 open cards are closed: 5 were already applied, 7 kept (old Latin accents, 284 (b), 355).

## Field changes by commit

## a66c45a27 Restore Greek, Hebrew and Latin notes against the print on Leviticus 33 to 74

59 fields.

| page | field | before | after |
|---|---|---|---|
| 0034 | footnotes[(b)].text | עז | צאן |
| 0034 | footnotes[(e)].text | Ὅλον, totum ; καίω, igne consumptum. | Ὅλον, totum ; καυστόν, igne consumptum. |
| 0035 | footnotes[(a)].text | לרצנו לו לכפר עליו | לרצונו לו לכפר עליו |
| 0035 | footnotes[(b)].text | Δεκτὸν αὐτῷ, ἐξιλάσασθαι περὶ αὐτỡ. | Δεκτὸν αὐτῷ, ἐξιλάσασθαι περὶ αὐτοῦ. |
| 0035 | footnotes[(g)].text | Τῶν βοῶν τὰς θηλείας μαρτύρεται. Dans Porphyre, De abstinentia. | Τῶν βοῶν τὰς θηλείας παρῃτοῦντο. Dans Porphyre, De abstinentia. |
| 0036 | commentary[1].french_commentary | …extrémités, qu'il n'ait rien de tortu. Selon Feur que les hosties soient entières, et non… | …extrémités, qu'il n'ait rien de tortu. Solon veut que les hosties soient entières, et non… |
| 0036 | footnotes[(a)].text | Pollux Onom l. 1. c. 1. Τὰ δὲ προσοράδια θύματα, ἱερὰ, ἀρτια, ἀ-ὅμα ὁλοκλήρῳ, ὑγιῆ, εὐ, παμελῆ, ἀρτίμελη, μὴ κόλοβα, μηδὲ ἐμπι μηδὲ ἀκροτεριάσθαι, μηδὲ διά. ῤῥοφα, οὔλων δὲ καὶ ἐμπέπω, καὶ ἀφελῆ θνήμασι. | Pollux, Onomasticon, livre 1, chapitre 1. Τὰ δὲ προσάκτεια θύματα, ἱερεῖα, ἄρτια, ἄτομα ὁλόκληρα, ὑγιῆ, ἀπήρα, πάμμελη, ἀρτίμελη, μὴ κόλοβα, μηδὲ ἔμπηρα, μηδὲ ἀκρωτηριάσματα, μηδὲ διάρροφα, Σόλων δὲ τὰ μὴ ἔμπηρα, καὶ ἀφελῆ ὀνόμασε. |
| 0036 | footnotes[(b)].text | Porphyre, De l'abstinence, livre 2. Γεγῶτας ζώοισι. | Porphyre, De l'abstinence, livre 2. Γραπτοῖς ζώοισι. |
| 0036 | footnotes[(d)].text | Jacob Bensidi Ali de Ceremon. et Oriental. morib. apud Gab. Sionit. | Jacob Bensidi Ali, De ceremoniis et Orientalium moribus, dans Gabriel Sionite. |
| 0036 | footnotes[(e)].text | Ita Jonathan. | Ainsi Jonathan. |
| 0037 | footnotes[(g)].text | ולקחו בני אהרן הכהנים את הדם וזרקו על המזבח … | והקריבו בני אהרן הכהנים את הדם וזרקו על המזבח … |
| 0038 | footnotes[(a)].text | Lévitique 9 Quidquid autem reliquum fuerit, facies distillare ad fundamentum ejus. | Lévitique 5:9 Quidquid autem reliquum fuerit, faciet distillare ad fundamentum ejus. |
| 0038 | footnotes[(c)].text | Lévitique 7:8 Sacerdos qui offers holocausti victimam, habebit pellem eju… | Lévitique 7:8 Sacerdos qui offert holocausti victimam, habebit pellem eju… |
| 0039 | footnotes[(c)].text | Veteres Hebræi in Fagius ; Vatable ; Grotius ; Malvenda ; Mercier, in Both. | Les anciens Hébreux, dans Fagius ; Vatable ; Grotius ; Malvenda ; Mercier, dans Bochart. |
| 0039 | footnotes[(d)].text | Homère, Iliade, B. Μηρός δ' ἐξέταμον, κατά τε κνίσση ἐκάλυψαν δίπτυχα ποιήσαντες, ἐπ' αὐτῶν δ' ὠμοθέτησαν. | Homère, Iliade, livre 2. Μηροὺς δ’ ἐξέταμον, κατά τε κνίσῃ ἐκάλυψαν δίπτυχα ποιήσαντες ἐπ’ αὐτῶν δ’ ὠμοθέτησαν. |
| 0039 | footnotes[(e)].text | Tostas. | Tostat. |
| 0040 | footnotes[(a)].text | בני היונה | בני היונים |
| 0040 | footnotes[(b)].text | Ἀπὸ τῶν τρυγόνων ἢ τῶν περιστερῶν. | Ἀπὸ τῶν περιστερῶν τὸ δῶρον αὐτοῦ. |
| 0041 | footnotes[(b)].text | Ἀποκνίσει τὴν κεφαλὴν. | Ἀποκνίσει τὴν κεφαλήν. |
| 0042 | footnotes[(f)].text | Δῶρον θυσίαν ἤ Καρπὸν. | Δῶρον θυσίαν τῷ Κυρίῳ. |
| 0043 | footnotes[(m)].text | …'abstinence, livre 2, pages 134, 174 et 9, et livre 4, pages 395, 398, édition d… | …'abstinence, livre 2, pages 134, 174 et 179, et livre 4, pages 395, 398, édition d… |
| 0044 | footnotes[(a)].text | Voyez Suidam in πίττα. | Voyez Suidas, au mot μᾶζα. |
| 0044 | footnotes[(c)].text | Voyez apud Stobæum. Titulo de Suetia τῶν θεῶν εἶναι δωρήματα. | Voyez dans Stobée. Τῶν δὲ θυσιῶν τῶν ἐλαττόνων εἶναι θυλήματα. |
| 0044 | footnotes[(e)].text | Ludov. de Dieu. | Louis de Dieu. |
| 0046 | footnotes[(a)].text | Porphyr. Ἔφασαν ἡ αυτia τoν iερoμένα κη-ριδας διδόναι τῷ ψαφαδαι ἐκ τῷ κηριδιω τοῖς θεοῖς δακτύλοις. | Porphyre. Ἔφησεν ἡ Πυθία τὸν Ἑρμιόνεα κεχαρῆσθαι θύσαντα τῶν ψαιστῶν ἐκ τοῦ πηριδίου τοῖς τρισὶ δακτύλοις. |
| 0046 | footnotes[(e)].text | Voyez le ℣. 2. חרחרת | Voyez le verset 2. הזכרתה |
| 0047 | footnotes[(c)].text | L'Hébreu, in Malvenda ; et Jansénius. | L'Hébreu, dans Malvenda et Jansénius. |
| 0048 | footnotes[(b)].text | …ombres 15:20 Separabitis primitias Domine de cibis vestris. | …ombres 15:20 Separabitis primitias Domino de cibis vestris. |
| 0048 | footnotes[(d)].text | Les rabbins ; Rabbi Salomon sur Lévitique 2:11 ; Maïmo… | Rabbi Salomon sur Lévitique 2:11 ; Maïmo… |
| 0048 | footnotes[(h)].text | Philost. Apoll. II. | Philostrate, Vie d'Apollonius, 11. |
| 0049 | footnotes[(c)].text | Philon, Vie de Moïse, livre 3. Η δὲ τράπεζα τιθεὶς παρὰ βωμοῖς, ἐφ' ἧς ἄρτοι καὶ ἅλες. | Philon, Vie de Moïse, livre 3. Ἡ δὲ τράπεζα τίθεται πρὸς βορείοις, ἐφ’ ἧς ἄρτοι καὶ ἅλες. |
| 0050 | footnotes[(d)].text | אביב קלוי באש גרש כרמל. 70. Xlõea ieritãla. Spicas virides comminutas. Sym. Aq. Κόνδρον. λὰ λάχανα ἑσπερίδα. Tenera olera legumini similia. Theodot. Πίσον ἀκρίδα. Pingues farinas. | אביב קלוי באש גרש כרמל. Les Septante. Χίδρα ἐρικτά. Spicas virides comminutas. Symmaque, Aquila. Ἁπαλὰ λάχανα ὀσπριώδη. Tenera olera legumini similia. Théodotion. Πίονα ἄλφιτα. Pingues farinas. |
| 0050 | footnotes[(f)].text | Νέα πεφρυγμένα χίδρα ἐρικτὰ. | Νέα πεφρυγμένα χίδρα ἐρικτά. |
| 0052 | footnotes[(d)].text | Θυσία εἰρηνικῷn. | Θυσία εἰρηνικῶν. |
| 0053 | footnotes[(b)].text | ויסמך ידו על ראש קרבנו ושחטו פתח אהל מועד וזרקו בני אהרן הכהנים את הדם על המזבח סביב | וסמך ידו על ראש קרבנו ושחטו פתח אהל מועד וזרקו בני אהרון את הדם |
| 0053 | footnotes[(d)].text | את החלב המכסה את הקרב ואת כל החלב אשר על הק… | החלב המכסה את הקרב ואת כל החלב אשר על הק… |
| 0054 | footnotes[(e)].text | והכליות… אשר על הכסלים 70. Τὸ στέαρ τὸ ἐπὶ τῶν μήρων. | שתי הכליות … והחלב אשר על הכסלים. Les Septante. Τὸ στέαρ τὸ ἐπὶ τῶν μήρων. |
| 0054 | footnotes[(g)].text | יתרת על הכבד 70. Τὸν λοβὸν τὸν ἐπὶ τοῦ. Alius : Τὸ περιττὸν ἀπὸ τοῦ ἥπατος. Superfluum a jecore. | יותרת על הכבד. Les Septante. Τὸν λοβὸν τοῦ ἥπατος. Alius : Τὸ περισσὸν ἀπὸ τοῦ ἥπατος. Superfluum a jecore. |
| 0055 | footnotes[(c)].text | מן הצאן | אם מן הצאן |
| 0055 | footnotes[(d)].text | ושחט אתו 70. Σφάξει αὐτὸ. | שחט אתו. Les Septante. Σφάξει αὐτό. |
| 0056 | footnotes[(b)].text | חלבו האליה תמימה לעמת העצה יסירנה וגו | חלבו האליה תמימה לעמת העצה יסירנה |
| 0056 | footnotes[(d)].text | …. Diodore de Sicile, livre 3, chapitre 11. Élien, livre 10, chapitre 4. Voyez aus… | …. Diodore de Sicile, livre 3, chapitre 12. Élien, livre 10, chapitre 4. Voyez aus… |
| 0056 | footnotes[(g)].text | את שתי הכלית ואת החלב אשר עליהן ואת יתרת על הכבד על הכלית יסירנה | ואת שתי הכלית ואת החלב אשר עליהן אשר על הכסלים ואת היותרת על הכבד על הכלית |
| 0057 | footnotes[(a)].text | Ita Judæi recentiores, Nicolas de Lyre, Villot. | Ainsi les Juifs modernes, Nicolas de Lyre, Villot. |
| 0058 | footnotes[(a)].text | Genèse 9:4 ; Lévitique 7:26-27 et 17:10-12 ; Deutéronome 12:16 et 15:23 ; Aben Ezra, etc. | Genèse 9:4 ; Lévitique 7:26-27 et 17:10-12 ; Deutéronome 12:16 et 15:23. |
| 0058 | footnotes[(b)].text | Thrin. ; Ménochius ; Cornelius a Lapide ; Bonfrère ; Maïmonide. | Tirinus ; Ménochius ; Cornelius a Lapide ; Bonfrère ; Maïmonide ; Aben Ezra, etc. |
| 0059 | footnotes[(a)].text | שגגה les Septante. Aurelius. Non sponte. Aquila ; Symmaque et ἀγνοία. In ignorantia. | בשגגה. Les Septante. Ἀκουσίως. Non sponte. Aquila, Symmaque. Ἐν ἀγνοίᾳ. In ignorantia. |
| 0060 | footnotes[(c)].text | … le Lévitique ; Grotius sur Lévitique 5:7, etc. | … le Lévitique ; Grotius sur Lévitique 5:1, etc. |
| 0061 | footnotes[(b)].text | 1 Épître Chapitre 3:4 et 5:17. | 1 Jean 3:4 et 5:17. |
| 0061 | footnotes[(e)].text | Ad Nicomachum, livre 3, chapitre 7. | Éthique à Nicomaque, livre 3, chapitre 7. |
| 0062 | footnotes[(a)].text | הכהן המשיח יחטא לאשמת העם Ita 70. Καὶ ἁμάρτη, τὸ τὸν λαὸν ἁμαρτεῖν. | אם הכהן המשיח יחטא לאשמת העם. Ainsi les Septante. Ἐὰν ἁμάρτῃ, τοῦ τὸν λαὸν ἁμαρτεῖν. |
| 0064 | footnotes[(d)].text | Hébreux 13:12-13 Propter quod et Jesus ; ut sanctificaret per suum sanguinem pop… | Hébreux 13:12-13 Propter quod et Jesus, ut sanctificaret per suum sanguinem pop… |
| 0065 | footnotes[(a)].text | 70. Καὶ λάθῃ ῥῆμα. Alias : Καὶ παραδράμῃ. | Les Septante. Καὶ λάθῃ ῥῆμα. Alias : Καὶ παροραθῇ λόγος. |
| 0069 | footnotes[(a)].text | נפש כי תחטא ושמעה קול אלה והוא עד או ראה או ידע אם-לא יגיד ונשא עונו | נפש כי תחטא ושמעה קול אלה והוא עד וראה וידע אם לא יגיד ונשא עונו |
| 0071 | footnotes[(a)].text | ערש Aqu. Sym. Ἐρπιλῆ. 70. Κρεῶν, | שרץ. Aquila, Symmaque. Ἑρπετοῦ. Les Septante. Κτηνῶν. |
| 0072 | footnotes[(d)].text | כי תשבע לבטא בשפתים להרע | נפש כי תשבע לבטא בשפתים להרע ולהטיב לכל אשר יבטא האדם בשבע ונעלם ממנו והוא ידע ואשם |
| 0072 | footnotes[(e)].text | להטיב לכל אשר יבטא האדם בשבע ונעלם ממנו והוא ידע ואשם | Genèse 3:5. |
| 0072 | footnotes[(f)].text | Ita fere Origène, Homélie 3 sur le Lévitique. | C'est à peu près le sentiment d'Origène, Homélie 3 sur le Lévitique. |
| 0073 | footnotes[(b)].text | Philo de spécial. legibus. | Philon, Des lois spéciales. |

## 957ac2a79 Restore the notes and citations on Leviticus 75 to 110

50 fields.

| page | field | before | after |
|---|---|---|---|
| 0075 | footnotes[(a)].text | מנחה | כמנחה |
| 0075 | footnotes[(b)].text | Ὡς ἡ θυσία τῆς αἰνέσεως. Alius : Ὡς θυσία αἰνέσεως. | Ὡς ἡ θυσία τῆς σεμιδάλεως. Alius : Ὡς θυσία αἰνέσεως. |
| 0075 | footnotes[(c)].text | כי תמעל מעל וחטאה בשגגה מקדשי יהוה | כי תמעל מעל יחטאה בשגגה מקדשי יהוה |
| 0076 | footnotes[(a)].text | Ἐὰν λάθῃ λυτῶν… ὴ ἀμέλει ἀμελούσῃ ἀπὸ τῶν ἁγίων Κυρίυ. | Ἐὰν λάθῃ αὐτόν… καὶ ἁμάρτῃ ἀκουσίως ἀπὸ τῶν ἁγίων Κυρίου. |
| 0076 | footnotes[(c)].text | Τιμῆς ἀργυρίου σίκλων. Alius : Σταθμῶν ὡς σταθμῶ ἁγίων. Pondus in pondere sanctorum. | Τιμῆς ἀργυρίου σίκλων. Alius : Σταθμὸν ἐν σταθμῷ ἁγίων. Pondus in pondere sanctorum. |
| 0077 | footnotes[(b)].text | Τὸ ἐπίπεμπτον προσθήσει ἐπ’ αὐτῷ. | Τὸ ἐπίπεμπτον προσθήσει ἐπ’ αὐτό. |
| 0078 | footnotes[(b)].text | Eis πλημμέλειαν. In peccatum. Eis κύριον. In redemptionem. | Εἰς πλημμέλειαν. In peccatum. Εἰς λύτρωσιν. In redemptionem. |
| 0078 | footnotes[(c)].text | אשם הוא אשם אשם ליהוה | אשם הוא אשם אשם יהוה |
| 0078 | footnotes[(d)].text | Ἐπλημμέλησεν γὰρ πλημμέλειαν πλημμελήσας ἔναντι Κυρίῳ. | Ἐπλημμέλησε γὰρ πλημμέλειαν πλημμελήσας ἔναντι Κυρίου. |
| 0079 | footnotes[(a)].text | Demosth orat. contra Timocrat. Τὰς ἀφανεῖς βιὸν ἀδικῶν τὰς ἰδίας ἐπικεῖν κρίσεις ὴ φιλανθρώποις ὑπῆρχεν, ἑκὼν, ὡς χρὴ νομίζειν. Τὰς δὲ τὰς μετὰ τῶν ἀφανῶν ἀδικῶν. | Démosthène, Discours contre Timocrate. Τοὺς νόμους περὶ τῶν ἰδίων ἠπίους κεῖσθαι καὶ φιλανθρώπους ὑπὲρ τῶν πολλῶν ἐστι. Τοὺς δὲ τοὺς περὶ τῶν πρὸς τὸ δημόσιον πραττόντων, τοὐναντίον ἰσχυροὺς καὶ χαλεποὺς ἔχειν, ὑπὲρ ὑμῶν ἐστιν. |
| 0080 | footnotes[(c)].text | L'Hébreu כחש בַעֲמִיתוֹ. Mentitus fuerit. Alius : Ἀρνήσηται. Ne… | L'Hébreu כחש. Les Septante. Ψεύσηται. Mentitus fuerit. Alius : Ἀρνήσηται. Ne… |
| 0080 | footnotes[(d)].text | Περὶ κοινωνίας Alius : Εἰ δώῃτις χεῖρα In positione manus. Alius : Ἐν πίστει χεῖρος. In probatione manus. | Περὶ κοινωνίας. Alius : Ἐν θέσει χειρός. In positione manus. Alius : Ἐν πιστώσει χειρός. In probatione manus. |
| 0081 | footnotes[(a)].text | בגזל In rapina. 70. Περὶ ἁρπαγῆς. Alius : Τὸ ἀναγκασθῶ, In coactione. | בגזל In rapina. Les Septante. Περὶ ἁρπαγῆς. Alius : Ἐν ἀναγκασμῷ, In coactione. |
| 0081 | footnotes[(b)].text | Ἡ ἀδικία εἰ τὸν πλήσιον. | Ἠδίκησε τὸν πλησίον. |
| 0081 | footnotes[(e)].text | Apud Steph. in voce Δυρβαῖοι. | Dans Étienne, au mot Διρβαῖος. |
| 0082 | footnotes[(a)].text | Τιμῆς οἷς ὁ ἡμαρτηκὼς | Τιμῆς εἰς ὃ ἐπλημμέλησε. |
| 0083 | footnotes[(d)].text | Τὸ πῦρ τõ θυσιαστηρίου καυθήσεται ἐπ᾽ αὐτõ, et οὐ σβεσθήσεται. | Τὸ πῦρ τοῦ θυσιαστηρίου καυθήσεται ἐπ’ αὐτῷ, καὶ οὐ σβεσθήσεται. |
| 0084 | footnotes[(a)].text | …vre 23. Ignem coelitus lapsum, apud se sampiternis ferculis custodiri, cujus portionem exiguam, ut saustam præisse quondam Asinticis Regibus dicunt. | …vre 23. Ignem coelitus lapsum, apud se sempiternis ferculis custodiri, cujus portionem exiguam, ut faustam præisse quondam Asiaticis Regibus dicunt. |
| 0084 | footnotes[(d)].text | …s 4:13-14. Sed et altare mundabunt cineris, et involvent illud purpureo vestimento… | …s 4:13-14. Sed et altare mundabunt cinere, et involvent illud purpureo vestimento… |
| 0084 | footnotes[(e)].text | על בשרו ישים 70. Est τὸ ῥῆμα. Alius : Περὶ τὰς σάρκας, circa carne… | על בשרו. Les Septante. Ἐπὶ τὸ σῶμα. Alius : Περὶ τὰς σάρκας, circa carne… |
| 0085 | footnotes[(a)].text | L'Hébreu את הדשן ; les Septante : Κατακαύσουσιν. Aliis ; ἐκκαύσουσι. La graisse. | L'Hébreu את הדשן ; les Septante : Κατακάρπωσιν. Alius : Πιότητα. La graisse. |
| 0086 | footnotes[(d)].text | קדש קדשים הוא מאשי יהוה חלקם נתתי אתה 70. Ἐκ τῶν καρπωμάτων Κυρίῳ. Des hosties brûlées en l'honneur de Dieu. Un autre : Ἐκ τῆ πυρᾶς με. De mon feu. | חלקם נתתי אתה מאשי קדש. Les Septante. Ἐκ τῶν καρπωμάτων Κυρίῳ. Des hosties brûlées en l'honneur de Dieu. Un autre : Ἐκ τοῦ πυρός μου. De mon feu. |
| 0087 | footnotes[(a)].text | יקדש 70. Αγιάσθήσεται. Alius : Metusin-gerem Polluetur. | יקדש. Les Septante. Ἁγιασθήσεται. Alius : Μολυνθήσεται. Polluetur. |
| 0087 | footnotes[(d)].text | ביום המשח אתו | ביום ימשח אתו |
| 0087 | footnotes[(e)].text | Ἐν η ἡμέρᾳ ἔχρισε τὸ χεῖμα αὐτὸν. | Ἐν τῇ ἡμέρᾳ ᾗ ἂν χρίσῃ αὐτόν. |
| 0088 | footnotes[(b)].text | Πεφυραμένην δίχα ἐλαίου διπλᾶν κλάσματων. Aqu. Zuròn. Fervidam. Sym. Πεπυρωμένην. Dilatatam. | Πεφυραμένην οἴσει αὐτὴν ἑλικτὰ θυσίαν ἐκ κλασμάτων. Aquila. Ζεστήν. Fervidam. Symmaque. Πεπλατυσμένην. Dilatatam. |
| 0088 | footnotes[(d)].text | כל מנחת les Septante : Πᾶσα θυσία. Alius : Πᾶν μά… | כל מנחת. Les Septante : Πᾶσα θυσία. Alius : Πᾶν μά… |
| 0094 | footnotes[(a)].text | על תודה יקריבנו | אם על תודה יקריבנו |
| 0094 | footnotes[(b)].text | Περὶ αἰνέσεως. Ita Oleaster. | Περὶ αἰνέσεως. Ainsi Oléaster. |
| 0094 | footnotes[(h)].text | סלת מרבכת חלת בללת בשמן | סלת מרבכת חלת בלולת בשמן |
| 0096 | footnotes[(a)].text | Philo de victimis. | Philon, Des victimes. |
| 0096 | footnotes[(b)].text | Infra Lévitique 22:23. | Ci-après, Lévitique 22:23. |
| 0096 | footnotes[(c)].text | Philo de victimis, p. 842. Τὰς θυσίας ἀναμιμνήσκειν εἶναι παρορίσκει, καὶ πᾶσιν εἰς μέσον προτεθῆναι τοῖς δεηθεῖσιν. Εἰσὶ γὰρ ἱκέται τῆ συνουσίας, ἀλλ᾽ ἐκ τιθέναι τὸ ἱερεῖον, etc. | Philon, Des victimes, page 842. Τὰς θυσίας ἀταμιεύτους εἶναι προσήκει, καὶ πᾶσιν εἰς μέσον προκεῖσθαι τοῖς δεομένοις. Εἰσὶ γὰρ οὐκέτι τοῦ τεθυκότος, ἀλλ’ ᾧ τέθυται τὸ ἱερεῖον, etc. |
| 0097 | footnotes[(d)].text | 70. Μίασμα ἐστι Theodot. Θυσγμὸς ἐστι; Aq. | Les Septante. Μίασμα ἐστί. Théodotion. Φιγγοὺλ ἔσται. |
| 0101 | footnotes[(a)].text | החזה תנופה | חזה התנופה |
| 0101 | footnotes[(b)].text | Στηθύνιον τὸ ἐπίθημα. | Στηθύνιον τοῦ ἐπιθέματος. |
| 0101 | footnotes[(d)].text | Βραχίονα τὸ ἀφαίρεμα. | Βραχίονα τοῦ ἀφαιρέματος. |
| 0103 | footnotes[(b)].text | Voyez Exode 28:7-8. | בחשב האפוד. Voyez Exode 28:7-8. |
| 0104 | footnotes[(b)].text | Χιτῶνα. | Ὑποδύτην. |
| 0105 | footnotes[(a)].text | Joseph. Antiq. lib. XX. cap. 8. p. 699. Τῶν μαρτυρίων. Ὁ γὰρ βασιλεὺς μετὰ γνώμης τῶν εἰς τὸ συνέδριον ἐπεικεχομένων συνεχώρησε τοῖς ὑμνῳδοῖς ὑποδεδεμένοις τὴν στολὴν ἐνδύεσθαι Φαρσῶν ὁμοίως τοῖς ἱερεῦσι, μῆμας ἐπιτρέψας λακῶν τέλητο. τῆς τῆς ἀξιώσεως ὡς δεδέαται. | Josèphe, Antiquités judaïques, livre 20, chapitre 8, page 699. Τῶν δὲ Λευιτῶν ὅσοι ἦσαν ὑμνῳδοὶ πείθουσι τὸν βασιλέα καθίσαντα συνέδριον φορεῖν αὐτοῖς ἐπίσης τοῖς ἱερεῦσι ἐπιτρέψαι λινῆν στολήν… καὶ τῆς ἀξιώσεως οὐκ διήμαρτον. Ὁ γὰρ βασιλεὺς μετὰ γνώμης τῶν εἰς τὸ συνέδριον ἐποιχομένων συνεχώρησε τοῖς ὑμνῳδοῖς ὑποθεμένους τὴν προτέραν ἐσθῆτα, φορεῖν λινῆν οἵαν ἠθέλησαν. |
| 0106 | footnotes[(a)].text | Voyez Exode 29:35. | Voyez ci-après, versets 33 et 35, et Exode 29:35. |
| 0106 | footnotes[(b)].text | איל המלואים | איל המלאים |
| 0106 | footnotes[(d)].text | על תנוך אזנו | על רום אדנא |
| 0106 | footnotes[(e)].text | Καὶ ἐπέθηκεν ἐπὶ τὸν λοβὸν τῆς χειρὸς τῆς δεξιᾶς, ἐπὶ τὸν ἄκρον τῆς χειρὸς, καὶ ἐπὶ τὸν ἄκρον τοῦ ποδός. | Ἐπὶ τὸ ἄκρον τῆς χειρός, καὶ ἐπὶ τὸ ἄκρον τοῦ ποδός. |
| 0107 | footnotes[(a)].text | Prudent. hymn. Saint Romani. Summus sacerdos nempe sub terram scrobe Acta in profundum consecrandus mergitur, Mire infulatus… Et plus bas : Tum per frequentes mille rimarum vias, Illapsus imber tabidum rorem pluit, Desussus intus quem sacerdos excipit, Guttas… | Prudence, Hymne de saint Romain. Summus sacerdos nempe sub terram scrobe Acta in profundum consecrandus mergitur, Mire infulatus… Et plus bas : Tum per frequentes mille rimarum vias, Illapsus imber tabidum rorem pluit, Defossus intus quem sacerdos excipit, Guttas… |
| 0108 | footnotes[(a)].text | ויקטר המזבחה על העלה | יקטר המזבחה על העלה מאלים |
| 0108 | footnotes[(b)].text | Keleibammikdes chapitre 10. | Keleibammikdes, chapitre 10. |
| 0108 | footnotes[(c)].text | כאשר צוה אתי 70. Οἱ τρόπον συνέταξέ μοι. | כאשר צויתי. Les Septante. Ὃν τρόπον συνέταξέ μοι. |
| 0109 | footnotes[(b)].text | בפתח אהל מועד תשבו יומם ולילה omnis ut pænoesis. | פתח אהל מועד. Τὸ ἐπὶ τὴν θύραν τῆς σκηνῆς τοῦ μαρτυρίου. |
| 0110 | footnotes[(a)].text | De adorat, livre 2. | De adoratione, livre 2. |

## 349850502 Restore the notes on Leviticus 111 to 164 and record the erroneous Esdras citation

74 fields.

| page | field | before | after |
|---|---|---|---|
| 0113 | footnotes[(b)].text | Voyez Lévitique 3:5. 4:35. 5:12. 6:9. 6:28. | Voyez Lévitique 3:5 ; 4:35 ; 5:12 ; 6:9 ; 8:28. |
| 0117 | footnotes[(a)].text | Ménochius ; Tirin. | Ménochius ; Tirinus. |
| 0117 | footnotes[(b)].text | Rabbini apud Munster. | Les rabbins, dans Munster. |
| 0118 | footnotes[(g)].text | Libre de profugis. | Livre Des fugitifs. |
| 0119 | footnotes[(a)].text | Voyez Léonard. Marium hic. | Voyez Léonard Marius sur ce passage. |
| 0119 | footnotes[(b)].text | Phædrus fab. x. | Phèdre, fable 10. |
| 0120 | footnotes[(d)].text | Κατένυξη. Alius : Εςέναξεν. Tacuit. | Κατενύχθη. Alius : Ἐσιώπησεν. Tacuit. |
| 0121 | footnotes[(c)].text | ראשיכם אל תפרש 70. Τὴν κεφαλὴν ὑμῶν ἐν ἀποκιδα(?)ᾖτε Theod. quæst. 10. in Levit. | ראשיכם אל תפרעו. Les Septante. Τὰς κεφαλὰς ὑμῶν οὐκ ἀποκιδαρώσετε. |
| 0121 | footnotes[(d)].text | Voir Genèse 24:65. 1. Tom. | Voyez sur Genèse 50:3. |
| 0122 | footnotes[(a)].text | רישיכון לא תרבון פרוע | רישכון לא תרבון פירוע |
| 0122 | footnotes[(e)].text | Lévitique 19:27-28. Deutéronome 14:1. Ésaïe 16:6. Job 1:20. Michée 1:16. | Lévitique 19:27-28. Deutéronome 14:1. Jérémie 16:6. Job 1:20. Michée 1:16. |
| 0123 | footnotes[(b)].text | … des prêtres hébreux, livre 2, chapitre 1. | … des prêtres hébreux, livre 2, chapitre 25, article 2. |
| 0123 | footnotes[(c)].text | Ἠ προσπορευομένων πρὸς τὸ θυσιαστήριον. | Ἢ προσπορευομένων ὑμῶν πρὸς τὸ θυσιαστήριον. |
| 0124 | footnotes[(a)].text | שכרה | שכר |
| 0124 | footnotes[(c)].text | … Vinum factitium primum fit e palmis, quæ Parthi, et Indi utuntur, et Oriens totus. Maturarum quas vocant, chydæas, modio in aquæ congiis tribus macerato, exprimit sugus. Voyez et livre 13, chapitre 4. | … Vinum factitium primum fit e palmis, quo Parthi, et Indi utuntur, et Oriens totus. Maturarum quos vocant chydæas modio in aquæ congiis tribus macerato, expressoque. Voyez aussi livre 13, chapitre 4. |
| 0124 | footnotes[(d)].text | Saint Jérôme, sur Isaïe 28, page 233, nouvelle édition. | Saint Jérôme, sur Isaïe 28, page 235, nouvelle édition. |
| 0124 | footnotes[(e)].text | Τὸ παρέδαν ἶνος ὁ πλεσηε ὡ τῆ ἱεραῦ. | Τὸ παράπαν οἶνον οὐ πίνοντες ἐν τῷ ἱερῷ. |
| 0124 | footnotes[(f)].text | Porph. de abstinentia, l 2. §. 6. | Porphyre, De l'abstinence, livre 2, paragraphe 6. |
| 0125 | footnotes[(a)].text | Plu. de Iside. | Plutarque, Sur Isis. |
| 0128 | footnotes[(b)].text | הקריבו את חטאתם ואת עלתם היום לפני יהוה | היום הקריבו את חטאתם ואת עלתם לפני יהוה |
| 0128 | footnotes[(c)].text | Εἰ οἱ παῖδες προσενηνόχασι τὰ περὶ τῆς ἁμαρτίας αὐτῶ… | Εἰ σήμερον προσενηνόχασι τὰ περὶ τῆς ἁμαρτίας αὐτῶ… |
| 0129 | footnotes[(c)].text | Hérodote, livre 2. Voyez et Chæremon, dans Porphyre, De abstinentia… | Hérodote, livre 2. Voyez aussi Chæremon, dans Porphyre, De abstinentia… |
| 0130 | footnotes[(a)].text | …re 7 ; Saint Irénée, Contre les hérésies ; Origène, Homélie 7 sur le Lévitique ; Saint Cyrille, sur le Lévitique ; et surtout l'auteur … | …re 7 ; Saint Irénée, Contre les hérésies, livre 5 ; Origène, Homélie 7 sur le Lévitique ; Saint Cyrille, livre 7 sur le Lévitique ; et surtout l'auteur … |
| 0130 | footnotes[(f)].text | Origène, Philosalia chapitre 1. | Origène, Philocalie, chapitre 1. |
| 0132 | footnotes[(d)].text | le Syriaque ; l'Arabe ; version du Samaritain ; Hebræi. | Le Syriaque ; l'Arabe ; la version du Samaritain ; les Hébreux. |
| 0132 | footnotes[(e)].text | Proverbes 30:26. Lapusculus plebs invalida, qui collocat in… | Proverbes 30:26. Lepusculus plebs invalida, qui collocat in… |
| 0133 | footnotes[(a)].text | …overbes 30:26 et Psaume 103:18. Petræ re-fugium herinaciis Hebr Saphan. | …overbes 30:26 et Psaume 103:18. Petræ refugium herinaciis. L'Hébreu Saphan. |
| 0133 | footnotes[(c)].text | …enus si invectum illo fuerit, moritur il-lico. | …enus si invectum illo fuerit, moritur illico. |
| 0134 | footnotes[(a)].text | Porphyre, De l'abstinence, livre. Philonius, et Iudæos ἀπέχεσθαι, ὅτι δι' ἀχλὺν τὰς νόσους ἐφέλκεται, ὡς διὰ τὸν ἐν Κιλικία. | Porphyre, De l'abstinence. Φοίνικες, καὶ Ἰουδαῖοι ὑὸς ἀπέχοντο, ὅτι οὐδ’ ὅλως ἐν τοῖς τόποις ἐφύετο, ἐπεὶ οὐδὲ νῦν ἐν Αἰθιοπίᾳ. |
| 0134 | footnotes[(c)].text | …, Symposiaques ; et Pétrone, Satyricon. Iudæos licet et porcinum numen adoret. | …, Symposiaques ; et Pétrone, Satyricon. Judæus licet et porcinum numen adoret. |
| 0134 | footnotes[(e)].text | Haesich. | Hésychius. |
| 0134 | footnotes[(f)].text | Varro de re rustica. Ab suillo enim genere peco… | Varron, De re rustica. Ab suillo enim genere peco… |
| 0135 | footnotes[(c)].text | …d ex piscibus squama carentibus. Voyez Bosen., Observations, livre 1, chapitre 75. | …d ex piscibus squama carentibus. Voyez Belon, Observations, livre 1, chapitre 75. |
| 0136 | footnotes[(b)].text | Ἐν τοῖς υδασι, ἐν ταῖς θαλάσσαις, ἐν τοῖς χειμάρρ… | Ἐν τοῖς ὕδασι, ἐν ταῖς θαλάσσαις, ἐν τοῖς χειμάρρ… |
| 0136 | footnotes[(g)].text | Syriac. | Le Syriaque. |
| 0137 | footnotes[(b)].text | Γῦπα. Fire. | Les Septante. Γῦπα. |
| 0137 | footnotes[(d)].text | בת יענה bat hajanah. | בת היענה bat hajanah. |
| 0137 | footnotes[(g)].text | שחף hafchah. | השחף haschaf. |
| 0138 | footnotes[(a)].text | כוס cos. Symmaque : Ictis. Upupa. | כוס cos. Symmaque. Ἔποψ. Upupa. |
| 0138 | footnotes[(b)].text | Noctua, galea. 6. édition. Γλαυξί. | Νυκτικόρακα. Sixième édition. Γλαῦξ. |
| 0138 | footnotes[(d)].text | שלך 70. Καταρράκτης. | שלך. Les Septante. Καταρράκτης. |
| 0138 | footnotes[(e)].text | ינשוף janesophus. | ינשוף janesoph. |
| 0138 | footnotes[(h)].text | Πορφυρίων. | Πορφυρίωνα. |
| 0139 | footnotes[(b)].text | חסידה chasidah. Aquila ; Théodotion ; les Septante : Érodion. | חסידה chasidah. Aquila, Théodotion, les Septante. Ἐρωδιόν. |
| 0139 | footnotes[(e)].text | עטלף hatalaph. 70. Nuxteris. | עטלף hatalaph. Les Septante. Νυκτερίς. |
| 0140 | footnotes[(a)].text | לא קרעים ממעל לרגליו לנתר | אשר לא קרעים ממעל לרגליו לנתר בהן |
| 0140 | footnotes[(b)].text | לו ci, et non pas לא non. | לו ei, et non pas לא non. |
| 0140 | footnotes[(c)].text | ארבה arbé. Les Septante : Βροῦχος. Symmaque ; Théodotion : Πολύγονον. multum. | ארבה arbé. Les Septante. Βροῦχον. Symmaque, Théodotion. Πολύν. multum. |
| 0140 | footnotes[(f)].text | סלעם salab. | סלעם salah. |
| 0141 | footnotes[(d)].text | חגב hachagab. | החגב hachagab. |
| 0144 | footnotes[(a)].text | חֹ֥לֶד choled. | חלד choled. |
| 0144 | footnotes[(b)].text | עַכְבָּ֖ר hacabar. | עכבר hacabar. |
| 0144 | footnotes[(d)].text | הַצָּ֥ב hatzáb. | הצב hazab. |
| 0144 | footnotes[(g)].text | אֲנָקָ֥ה anacah. | אנכה anacah. |
| 0145 | footnotes[(b)].text | ולטאה והחמט 70. Ἀσκαλαβώτης, ἡ σαύρα, i. | הלטאה והחמט. Les Septante. Ἀσκαλαβώτης, καὶ σαύρα. |
| 0146 | footnotes[(b)].text | Voir Chapitre 5 ℣. 2. | Voyez chapitre 5, verset 2. |
| 0148 | footnotes[(c)].text | וכי יפל מנבלתם על כל זרע זרוע אשר יזרע וגו' ℣. 39. | וכי יפל מנבלתם על כל זרע אשר יזרע |
| 0151 | footnotes[(a)].text | Origène, Homélie 8 sur le Lévitique ; Saint Basile, sur le verset 141 sac. ; Euthyme ; Radulph. ; Bède, sur Luc 2 ; Saint Bernard, chapitre 7 d'Isaïe ; Saint Jean Chrysostome, homélie sur la Rencontre du Seigneur ; Saint Cyrille, livre 2, De fide ad Reginas, etc. ; Procope de Gaza ; Théophylacte. | Origène, Homélie 8 sur le Lévitique ; saint Basile, sur le verset 14 du chapitre 7 d'Isaïe ; saint Jean Chrysostome, Homélie sur la Rencontre du Seigneur ; saint Cyrille, livre 2, De fide ad Reginas, etc. ; Procope ; Théophylacte ; Euthyme ; Radulphe ; Bède sur Luc 2 ; saint Bernard, Sermon sur la Purification ; Raban ; Rupert ; saint Thomas. |
| 0151 | footnotes[(b)].text | Nicolas de Lyre ; Ménochius ; Tirin ; Estius ; etc. | Nicolas de Lyre ; Ménochius ; Tirinus ; Estius ; etc. |
| 0152 | footnotes[(a)].text | מנדת דותה תהיה שבעת ימים Aquila : Κατὰ τὰς ἡμέρας τοῦ χωρισμοῦ τῆς ταλαιπωρίας. Symmaque : Κατὰ τὰς ἡμέρας χωρισμοῦ τῆς ἀηδίας. Théodotion : Τὸ χωρίζειν τῆς ὀδύνης αὐτῆς. Ces trois Interprètes semblent l'avoir… | כמי נדת דותה תטמא. Aquila : Κατὰ τὰς ἡμέρας τοῦ χωρισμοῦ τῆς ταλαιπωρίας. Symmaque : Κατὰ τὰς ἡμέρας χωρισμοῦ τῆς θλίψεως. Théodotion : Τοῦ χωρισμοῦ τῆς ὀδύνης αὐτοῦ. Ces trois Interprètes semblent l'avoir… |
| 0152 | footnotes[(c)].text | Euripide, Iphigenia in Tauris, verset 380. Τά τῆς Θεοῦ δὲ μέμφομαι σοφίσματα Ἥ τίς βροτῶν μὲν ἤν τίς ἅψηται φόνου, Ἢ καὶ λοχείας, ἢ νεκροῦ θίγῃ χεροῖν, Βωμῶν ἀπείργει μυσαρὸν ὡς ὄντ' ἀνδρῶν. | Euripide, Iphigénie en Tauride, verset 380. Τὰ τῆς Θεοῦ δὲ μέμφομαι σοφίσματα ἥ τις βροτῶν μὲν ἤν τις ἅψηται φόνου ἢ καὶ λοχείας, ἢ νεκροῦ θίγῃ χεροῖν, βωμῶν ἀπείργει μυσαρὸν ὡς ἡγουμένη. |
| 0153 | footnotes[(a)].text | Aquila ; Symmaque ; Théodotion : Καθήσεται ἐν αἵματι καθαρισμοῦ | Aquila, Symmaque, Théodotion. Καθίσεται ἕως καθαρισμοῦ. Elle demeurera assise jusqu'à sa purification. |
| 0153 | footnotes[(c)].text | …le Lévitique, Quia in sanguine immundo ficit septem dies, in sanguine autem Elle demeurera assise jusqu'à sa purification. mundo triginta et tres dies. | …le Lévitique, Quia in sanguine immundo facit septem dies, in sanguine autem mundo triginta et tres dies. |
| 0153 | footnotes[(d)].text | Buxtorf, Synagogue judaïque, chapitre 51, d'après les rabbins. | Buxtorf, Synagogue judaïque, chapitre 31, d'après les rabbins. |
| 0154 | footnotes[(a)].text | Ἔκιε μὲν τῇ κύρη ἀμφότεροι τετάγμεθα, τῇ δὲ τετάρτῃ. Hippocr. Περὶ Φύσιος παιδία… | Ἐπὶ μὲν τῇ κόρῃ ἡμέρῃσι τεσσαράκοντα, καὶ δύο… Ἐπὶ δὲ τῷ κόρῳ ἡ κάθαρσις γίνεται ἡμέρῃσι τριήκοντα. Hippocrate, Περὶ φύσιος παιδίου. |
| 0154 | footnotes[(b)].text | …istoire des animaux, livre 6, chapitre 21 ; et 7, chapitre 3. | …istoire des animaux, livre 6, chapitre 22 ; et 7, chapitre 3. |
| 0156 | footnotes[(a)].text | אדם כי יהיה בעור בשרו שאת או ספחת. | אדם כי יהיה בעור בשרו שאת או ספחת או בהרת והיה בעור בשרו לנגע צרעת |
| 0157 | footnotes[(a)].text | לבנת | לבנה |
| 0157 | footnotes[(b)].text | Ἐὰν τῆς γένηται ἐν δέρματι τῷ χρωτὸς αὐτῷ οὐλὴ σημεῖον ἢ τηλαύγημα, καὶ γένηται ἐν δέρματι χρωτὸς αὐτῷ ἁφὴ λέπρας, etc. | Ἐὰν τινὶ γένηται ἐν δέρματι τοῦ χρωτὸς αὐτοῦ οὐλὴ σημασίας ἢ τηλαυγής, καὶ γένηται ἐν δέρματι χρωτὸς αὐτοῦ ἁφὴ λέπρας, etc. |
| 0159 | footnotes[(a)].text | Théodotion : Exspectatio. Voyez saint Jérôme, sur Nahum 2. | Théodotion. Ἔκβρασμα. Voyez saint Jérôme, sur Nahum 2. |
| 0159 | footnotes[(b)].text | Aquila : Étavadiois 70. Expusio. Signifcatio. | Aquila. Ἐξαναδόσις. Les Septante. Σημασία. Significatio. |
| 0159 | footnotes[(c)].text | ספחת | מספחת |
| 0162 | footnotes[(b)].text | בהרת או בהרת לבנה אדמדמת | שאת לבנה או בהרת לבנה אדמדמת |
| 0163 | footnotes[(b)].text | Αὐγάζον τηλαυγὴς ή ἀπλῶς πορφυρίζον. | Αὐγάζον τηλαυγὲς ἢ ὑπόλευκον πυῤῥίζον. |

## ab81e7c1f Restore the notes and citations on Leviticus 165 to 206

49 fields.

| page | field | before | after |
|---|---|---|---|
| 0165 | footnotes[(b)].text | שער שחור אין בו | ושער שחר אין בו |
| 0165 | footnotes[(c)].text | שער צהב דק | שער צהב. ξανθίζουσα. |
| 0165 | footnotes[(d)].text | Vers. 31. Si viderit Sacerdos maculam porriginis. (שער צהב דק) et ecce non videtur depressior pelle reliqua, et pilus niger in ea : Recludet eum Sacerdos… (32.) et… | Verset 31. Si viderit Sacerdos maculam porriginis. (נגע הנתק) et ecce non videtur depressior pelle reliqua, et pilus niger non est in ea : Recludet eum Sacerdos… (32.) et… |
| 0167 | footnotes[(a)].text | בהרת. | בהק הוא |
| 0167 | footnotes[(b)].text | Ἀλφὸς. isi. | Ἀλφός ἐστι. |
| 0168 | footnotes[(i)].text | Voyez 4 Rois 7:3. et. | Voyez 4 Rois 7:3 et suivants. |
| 0169 | footnotes[(a)].text | נגע ירקרק או אדמדם | הנגע ירקרק או אדמדם |
| 0170 | footnotes[(c)].text | Φιλονεικῶν. Ita Samarit. Alius : Σκωληκόβρωτος. Rorescens. | Φιλονεικῶν. Ainsi le Samaritain. Alius : Σπανίζων. Rarescens. |
| 0170 | footnotes[(f)].text | Ἐστήρικται ἡ ἁφὴ, ἢ τὸ τῆγμα, ἢ τὸ τῆ κρόκη. | Ἐστήρικται ἐν τῷ ἱματίῳ, ἢ ἐν τῷ στήμονι, ἢ ἐν τῇ κρόκῃ. |
| 0171 | footnotes[(b)].text | Rabbi Salomon, dans Munster ; Both. ; Malvenda. | Rabbi Salomon, dans Munster ; Bochart ; Malvenda. |
| 0171 | footnotes[(c)].text | כהה הנגע | הנה כהה הנגע |
| 0171 | footnotes[(d)].text | Aires ἐπιξανθοῦσα. | Λέπρα ἐπιζέουσα. |
| 0171 | footnotes[(e)].text | ברחת הוא | פרחת הוא |
| 0173 | footnotes[(e)].text | שני תולעת Κυκλαμίνου κλωνίον, Du cramoisi filé. Theodot. Κυκλαμίνου ἀκάνθινον. Du cramoisi teint. Sym. Δίβαφον κόκκινον. Du cramoisi teint deux fois. Aqu. Δίφορον σκάλαγχ. | שני תולעת. Κεκλωσμένον κόκκινον. Du cramoisi filé. Théodotion. Κόκκινον ἀλλοιόχροον. Du cramoisi teint. Symmaque. Δίβαφον κόκκινον. Du cramoisi teint deux fois. Aquila. Διάφορον σκώληκος. |
| 0173 | footnotes[(f)].text | Ménochius ; Nicolas de Lyre ; Tirin. | Ménochius ; Nicolas de Lyre ; Tirinus. |
| 0174 | footnotes[(a)].text | Demost. orat. contra Conon. Τὰς ἱερὰς τῶν καθαρμῶν, οἷς καθαίρει, ὅταν ἀκείθai μέλλῃ. Σπεύδοντα εἰς καθαρμῶν γένεσιν κατεσθίειν, ἢ μετὰ τὴν ἄνοδον ἀυτῶν ληφθέντα ἐπιθεῖναι ἱερεῖς. | Démosthène, Discours contre Conon. Τὰς ὄρνεις τὰς ἐκ τῶν χώρων, αἷς καθαίρουσι, ὅταν εἰσιέναι μέλλωσι. |
| 0174 | footnotes[(c)].text | …livre 2, chapitre 40, en grec, page 799. | …livre 2, chapitre 40, en grec, page 799. Στασιαστής τις Καισαρεὺς γάστραν καταστρέψας, καὶ παρὰ τὴν εἴσοδον αὐτῶν θέμενος ἐπέθυεν ὄρνεις. |
| 0174 | footnotes[(d)].text | Abarbanel, sur ce passage. Voyez et Grotius. | Abarbanel, sur ce passage. Voyez aussi Grotius. |
| 0175 | footnotes[(b)].text | … et Ovide, Métamorphoses, livre 13, verset 954. | … et Ovide, Métamorphoses, livre 13, vers 954. |
| 0176 | footnotes[(a)].text | Lévitique 1, 2. Ad latus altaris quod respicit aquilon… | Lévitique 1:11. Ad latus altaris quod respicit aquilon… |
| 0178 | footnotes[(a)].text | הניף אותם תנופה לפני יהוה 70. Ebr. Imponet. Alius : Agitabit. Separabit. | הניף אותם תנופה לפני יהוה. Les Septante. Ἐπιθήσει. Imponet. Alius : Ἀφορίσει. Separabit. |
| 0183 | footnotes[(a)].text | …ejus in fluxu ejus. Dum fluit caro ejus a fluxu suum ; aut cum obsignata est caro ejus a fluxu suo, impuritas est. וזאת תהיה טמאתו בזובו רר בשרו את זובו או החתים בשרו מזובו טמאתו הוא À la lettre : Cum obsignata est caro ejus a fluxu suo. Aquila : Εσφραγισμ. De même Théodotion, sed Symmaque : Πεπήρωμ. | …ejus in fluxu ejus. Dum fluit caro ejus fluxum suum ; aut cum obsignata est caro ejus a fluxu suo, impurus est. וזאת תהיה טמאתו בזובו רר בשרו את זובו או החתים בשרו מזובו טמאתו הוא À la lettre : Cum obsignata est caro ejus a fluxu suo. Aquila : Ἐσφραγίσθη. De même Théodotion. Mais Symmaque : Περιπέπηκται. |
| 0184 | footnotes[(a)].text | Porphyr. de abstin. l. 4. §. 7. Εἰ δὲ μὲν ἀφροδισίων τυχαῖν ἢ ὀνειρωτίη παγχρίμα ἀκαθάρτου λουτρῶ τῆ σώμα. | Porphyre, De l'abstinence, livre 4, paragraphe 7. Εἰ δέ ποτε συμβαίη καὶ ὀνειρώττειν παραχρῆμα ἀπεκάθαιρον λουτρῷ τὸ σῶμα. |
| 0184 | footnotes[(c)].text | Hérodote, livre 2. Μηδὲ ἀλούτῳ ἀπὸ γυναικὸς εἰς ἱρὸν εἰσίεται. | Hérodote, livre 2. Μηδὲ ἀλούτους ἀπὸ γυναικῶν ἐς ἱρὰ ἐσιέναι. |
| 0187 | footnotes[(c)].text | Cœtus δ᾽ ἂν μιχθῇ γυναικὶ τῇ ἑωϋτοῦ ἀνὴρ ἀπὸ λιβανωτοῦ Βαβυλώνιος, περὶ θυμίημα καταγίζει, ἕτερος δὲ ἑτέρωθεν τῆς γυναικὸς ἀπελθὼν λούεται· πρὶν δ᾽ ἂν λούσωνται, ἀλλήλων οὐχ ἅπτονται. Ταῦτα δὲ ταῦτα καὶ Ἀράβιοι ποιοῦσι. | Ὁσάκις δ’ ἂν μιχθῇ γυναικὶ τῇ ἑωυτοῦ ἀνὴρ Βαβυλώνιος περὶ θυμίημα καταγιζόμενον ἵζει, ἑτέρωθι δὲ ἡ γυνὴ τωὐτὸ τοῦτο ποιέει. Ὄρθρου δὲ γενομένου, λοῦνται ἀμφότεροι· ἄγγεος γὰρ οὐδενὸς ἅψονται, πρὶν ἂν λούσωνται. Ταὐτὰ δὲ ταῦτα καὶ Ἀράβιοι ποιεῦσι. |
| 0188 | footnotes[(a)].text | …periatur mulierum profluvio magis monstruosum : acescunt superventu musta, sterilescunt tactæ fruges ; moriuntur insitæ ; exuruntur hortorum germina, et fructus arborum quibus insedere, decidunt : speculorum fulgor aspectu ipso hebetatur : acies ferri perstringitur, eborisque nitor : aluci apium moriuntur ; ac etiam æs ferrum rubigo protinus corripit, odorque dirus : et in rabiem aguntur, gustato to, canes, atque insanabili veneno morsus inficitur : quin et bituminum sequax alioquin et lenta natura, in lacu Judæa, qui vocatur Asphaltites, certo anni tempore supernatans, non quispiam avellit, ad omnem contactum hærens, præterquam filo quod tale virus infecerit, etiam formicis animale minimo inesse sensum ejus serunt, abjicisque gustatas fruges, nec postea repeti. | …periatur mulierum profluvio magis monstrificum : acescunt superventu musta, sterilescunt tactæ fruges ; moriuntur insitæ ; exuruntur hortorum germina, et fructus arborum quibus insedere, decidunt : speculorum fulgor aspectu ipso hebetatur : acies ferri perstringitur, eborisque nitor : alvei apium moriuntur ; æs etiam ac ferrum rubigo protinus corripit, odorque dirus : et in rabiem aguntur, gustato, canes, atque insanabili veneno morsus inficitur : quin et bituminum sequax alioquin et lenta natura, in lacu Judææ, qui vocatur Asphaltites, certo anni tempore supernatans, non quit sibi avelli, ad omnem contactum hærens, præterquam filo quod tale virus infecerit, etiam formicis animali minimo inesse sensum ejus ferunt, abjicique gustatas fruges, nec postea repeti. |
| 0194 | footnotes[(c)].text | …Guerre des Juifs, livre 5, chapitre 15, dans le Grec. | …Guerre des Juifs, livre 5, chapitre 15, en grec, page 519, c. |
| 0194 | footnotes[(d)].text | Voyez ce qu'on a dit sur le ℣. 1. | Voyez ce qu'on a dit sur le verset 1. |
| 0194 | footnotes[(e)].text | Philo, de Monarchia. | Philon, De Monarchia. |
| 0195 | footnotes[(a)].text | Voyez ℣. 24. | Voyez le verset 24. |
| 0195 | footnotes[(b)].text | שבת שבתון הוא | שבת שבתון היא |
| 0195 | footnotes[(c)].text | Talmud, code Jomah, dernier chapitre, verset 8. | Talmud, traité Yoma, dernier chapitre, paragraphe 8. |
| 0196 | footnotes[(a)].text | 70. Πομπαῖος. | Les Septante. Ἀποπομπαῖον. |
| 0196 | footnotes[(b)].text | Suidas ; Pollux ; Hésychius. Ἀποπομπαῖς, ἀλεξίκακος, ἀποτρόπαιος. | Suidas ; Pollux ; Hésychius. Ἀποπομπαῖος, ἀλεξίκακος, ἀποτρόπαιος. |
| 0196 | footnotes[(c)].text | Ἀπερχόμενος, quia emittebatur. Saint Jérôme : Emissarius. Théodoret, Question 22 sur le Lévitique. Ἀποπεμπόμενος καθὼς δὴ ἀποπεμπόμεθα εἰς τὰς ἐρήμους. Voyez saint Cyrille, Contre Julien. | Ἀποπομπαῖος, quia emittebatur. Saint Jérôme : Emissarius. Théodoret, Question 22 sur le Lévitique. Ἀποπομπαῖος ἐκλήθη ὡς ἀποπεμπόμενος εἰς τὴν ἔρημον. Voyez saint Cyrille, Contre Julien. |
| 0196 | footnotes[(d)].text | Ἀπερχόμενος. | Ἀπερχόμενον. |
| 0196 | footnotes[(e)].text | Ἀπολελυμένος. | Ἀπολελυμένον. |
| 0196 | footnotes[(f)].text | Voyez Marsham. can. Ægyptiacul. x. | Voyez Marsham, Canon égyptien, siècle 10. |
| 0196 | footnotes[(g)].text | Τῶ προσήκοντι Θεῶ. Voyez Bochart, De animalibus sacris, l… | Τῷ προσήκοντι Θεῷ. Voyez Bochart, De animalibus sacris, l… |
| 0197 | footnotes[(e)].text | חזא | אזל |
| 0198 | footnotes[(a)].text | Satyric. in fine. Hic ornatus verbenis et vestibus sacris, circumducebatur per totam civitatem, cum execrationibus, ut in ipsum reciderent mala civitatis ; et sic de rupe præcipitabatur. | Satyricon, à la fin. Hic ornatus verbenis et vestibus sacris, circumducebatur per totam civitatem, cum execrationibus, ut in ipsum reciderent mala civitatis ; et sic de rupe projiciebatur. |
| 0198 | footnotes[(b)].text | Suidas in μίασμα. | Suidas, au mot περίψημα. |
| 0199 | footnotes[(b)].text | …tiæ, chapitre 22 ; livre 4, chapitre 6, § 25, 26. | …tiæ, chapitre 22 ; livre 4, chapitre 6, paragraphes 25, 26. |
| 0199 | footnotes[(d)].text | Πυρεῖον ἀνθράκων πλήρους, καὶ θυμιάματος. | Πυρεῖον ἀνθράκων πλῆρες, καὶ θυμιάματος. |
| 0201 | footnotes[(d)].text | על הכפרת ולפני הכפרת Les Septante semblent avoir lu dans ces deux versets d'une même manière : Ils traduisent dans l'un et dans l'autre, ἱλαστήριον κατὰ ἀνατολὰς κατὰ πρόσωπον τοῦ ἱλαστηρίου : ce qui fait croire que קדמה s'est glissé dans le ℣. 14. | על הכפרת ולפני הכפרת. Les Septante semblent avoir lu dans ces deux versets d'une même manière : Ils traduisent dans l'un et dans l'autre, ἐπὶ τὸ ἱλαστήριον κατὰ πρόσωπον τοῦ ἱλαστηρίου : ce qui fait croire que פני s'est glissé dans le verset 14. |
| 0203 | footnotes[(a)].text | Minut. Felix. Quædam fana semel anno adire permit… | Minucius Félix. Quædam fana semel anno adire permit… |
| 0203 | footnotes[(e)].text | Idem, in Arcadicis. | Le même, Arcadiques. |
| 0204 | footnotes[(a)].text | Philo de légat. ad Caium. Εὐετηρίαν φέρεσθαι, εὐημερίαν τε ἀγαθῶν ἔντευξιν ἀνθρώποις. | Philon, Ambassade à Caïus. Εὐξάμενος φόραν ἀγαθῶν, εὐητηρίαν τε καὶ εἰρήνην ἅπασιν ἀνθρώποις. |
| 0204 | footnotes[(b)].text | וכפר על המזבח מן הדם וגו׳ | ויצא אל המזבח וכפר עליו |

## e380de765 Restore the notes and citations on Leviticus 207 to 242

40 fields.

| page | field | before | after |
|---|---|---|---|
| 0207 | footnotes[(a)].text | Πάντες οἱ τάυτη ἁμαρτάνοντες δῑ δωρίχες ὡς ταμοῖς ἐπὶ ἀκτῶν εἰ τὰς ἀπορρωγάδας δυσίας τῶν θυομένων, καθαροί τε τὸ χείριστον: μὴ γὰρ ἔτι εἰς ἄστυ, μετ' ὡς ἴασιν τοῖον, μὴ πρότερον ἀπὸ ὕδατος τὸ σῶμα ἀποκλύσαντες. Porphyr. de abstin. lib. 2. §. 44. | Πάντες ἐν τούτῳ ὁμολογοῦσιν οἱ θεολόγοι ὡς οὔτε ἁπτέον ἐν ταῖς ἀποτροπαίοις θυσίαις τῶν θυομένων, καθαρτοῖς τε χρηστέον : μὴ γὰρ ἴοι τις εἰς ἄστυ, μηδ’ εἰς οἶκον ἴδιον, μὴ πρότερον ἐσθῆτα καὶ σῶμα ποταμοῖς ἢ πηγῇ ἀποκαθήρας. Porphyre, De l'abstinence, livre 2, paragraphe 44. |
| 0207 | footnotes[(c)].text | Buxtorf, Synagogue judaïque, chapitre 15. | Buxtorf, Synagogue judaïque, chapitre 21. |
| 0211 | footnotes[(c)].text | …tram, Des sacrifices, livre 1, chapitre 2. | …tram, Des sacrifices, livre 1, chapitre 11. |
| 0213 | footnotes[(a)].text | Lyranus. | Nicolas de Lyre. |
| 0214 | footnotes[(k)].text | …reux, livre 3, dissertation 8, chapitre 5. | …reux, livre 3, dissertation 8, chapitre 3. |
| 0217 | footnotes[(b)].text | Homère, Odyssée, χ. | Homère, Odyssée, χ. Ἀλλ’ ἀποχάζεο βόθρου ἄπισχε δὲ φάσγανον ὀξύ, αἵματος ὄφρα πίω, καί τοι νημερτέα εἴπω. |
| 0217 | footnotes[(c)].text | Apollodor. lib. 2. c. 6. Bibliot. Βελιάλωρ δὲ λύτο ἀσπαξαμένω ξίφος ὀξὺ, δῑ φάσγανον ἄξω Κύματ' ὄφρα πίω, κ' τοι νημερτέα εἴπω. | Apollodore, Bibliothèque, livre 2, chapitre 6. Βουλόμενος δὲ αἷμα ταῖς ψυχαῖς παρασχέσθαι, μίαν τῶν Ἅιδου βοῶν ἀπέσφαξε. |
| 0217 | footnotes[(d)].text | Θάνατον ὁ καθαρμὸς τῆς δῑ ἀγχόνης ζωοφθορίας. αἷμα πνικτὸν ἀποφαίνει, 1801. | Θάνατον οὐ καθαρὸν τὸν δι’ ἀγχόνης ὑπομένοντα. |
| 0218 | footnotes[(b)].text | Phocilid. ap. d Euseb. Scaliger verset 131. et 136. Μηδὲ τί θνησιμαῖον δαίευ, κρέας ἀργιχέτευτον· Δαίμονος λάχος τοῦτο, θηρσὶν δαῖτ᾽ ἀπὸ δῶται. | Phocylide, dans Eusèbe, édition de Scaliger, vers 131 et 136. Μὴ κτήνεος θνητοῖο βορήν κατὰ μέτραν ἕλκας… Μηδὲ τὶ θηρόβορον δαίση κρέας ἀργίποσι δὲ λείψανα λεῖπε κυσί, θηρῶν ἀπὸ θῆρες ἔδονται. |
| 0219 | footnotes[(b)].text | Estius ; Ménochius ; Tirin ; Oleaster ; Grotius ; et d'autres. | Estius ; Ménochius ; Tirinus ; Oleaster ; Grotius ; et d'autres. |
| 0221 | footnotes[(a)].text | Clemens. Alex. Strom. l. 3. ex Xantho in Magis. Μιγνῦνται δὲ μάγοι μητράσι καὶ θυγατράσι ; καὶ ἀδελφαῖς μίγνυσθαι δίκαιον εἶναι. | Clément d'Alexandrie, Stromates, livre 3, d'après Xanthus, Des mages. Μιγνύνται οἱ μάγοι μητράσι καὶ θυγατράσι ; καὶ ἀδελφαῖς μίγνυσθαι θέμιτον εἶναι. |
| 0221 | footnotes[(e)].text | Philo de spécial. leg. ad 6. præcept. | Philon, Des lois spéciales, sur le sixième précepte. |
| 0223 | footnotes[(b)].text | les rabbins ; Rabbi Salomon, sur Genèse 20:12 ; et d'a… | Rabbi Salomon, sur Genèse 20:12 ; et d'a… |
| 0223 | footnotes[(d)].text | Hæresi 39. | Hérésie 39. |
| 0223 | footnotes[(e)].text | Plat. l. 8. de leg. Μηδαμῶς, etc. Στομωρί. | Platon, Les Lois, livre 8. Μηδαμῶς ὅσια, καὶ θεομισῆ. |
| 0224 | footnotes[(a)].text | Τοιοῦτον μὲν τὸ βάρβαρον γένος. Πατήρ τε θυγατρὶ παῖς τε μητρὶ, μίγνυται. Κόρη τ᾽ ἀδελφῷ… | Τοιοῦτον πᾶν τὸ βάρβαρον γένος. Πατήρ τε θυγατρὶ παῖς τε μητρί, μίγνυται. Κόρη τ’ ἀδελφῷ… Καὶ τῶνδ’ οὐδὲν ἐξείργει νόμος. |
| 0224 | footnotes[(b)].text | Καί τὴν δ᾽ ἴδια ἐξέλιγεν τιμῷ. Ὁμοπατρίαν ἀδελφὴν. מולדת אבוך | Ὁμοπατρίαν ἀδελφήν. מולדת אביך |
| 0226 | footnotes[(c)].text | דודתך היא 70 Συγγενὴς γάρ συ ἐστιν. | דודתך היא. Les Septante. Συγγενής γάρ σου ἐστίν. |
| 0227 | footnotes[(a)].text | אשה ובתה Aqu. Μίσγ. 70. Κακόημον. | זמה הוא. Aquila. Μύσος. Les Septante. Ἀσέβημα. |
| 0227 | footnotes[(c)].text | Voyez Drusius sur cet endroit, Hammond, Et Villet. cité dans la Synopse. | Voyez Drusius sur cet endroit, Hammond et Villet, cité dans la Synopse. |
| 0229 | footnotes[(a)].text | … la paix, livre 2, chapitre 5, article 13. | … la paix, livre 2, chapitre 5, article 12. |
| 0229 | footnotes[(g)].text | מזרעך לא תתן להעביר למלך Aquila ; Symmaque ; Théodotion : Παραδώσων τῷ Μόλεχ. Les Septante : Λατρείαν τῷ ἄρχοντι. | מזרעך לא תתן להעביר למלך. Aquila, Symmaque, Théodotion. Παραβιβάσαι τῷ Μόλοχ. Les Septante. Λατρεῦσαι τῷ ἄρχοντι. |
| 0230 | footnotes[(b)].text | Scoliast. in nov. edit. Hex. hic. Κατατρεχεῖν τινὰς τὰς παῖδας ἱεροδούλους. τῶ εἰδώλωι wegαφέναι, εἰς ὃ τιμῆς φασιν, τὸ τοῖς ἀλλοῖς ἄρχουσι ρι διδόναι τὸν παῖδας. ἀντὶ διδόναι ἀντὶ διδόναι, etc. | Le scoliaste, dans la nouvelle édition des Hexaples, sur ce passage. Ἀπαγορεύει εἶναι τὸ τοὺς παῖδας ἱεροδούλους τῶν εἰδώλων προσφέρειν, ὡς δέ τινες φασὶν, τὸ τοῖς ἄλλοις ἄρχουσι μὴ διδόναι τοὺς παῖδας, ἀντὶ οἴκου αὐτῶν ἀναῖρες, etc. |
| 0230 | footnotes[(f)].text | הֶעֱבִיד au lieu de הֶעֱבִיר | העביד au lieu de העביר |
| 0231 | footnotes[(d)].text | Philo de decem præceptis. | Philon, Des dix commandements. |
| 0233 | footnotes[(a)].text | Παροξύνεται ἡ γῆ τοῖς ἐγκαθημένοις ἐπ' αὐτῆς. | Προσοχθιεῖ ἡ γῆ τοῖς ἐγκαθημένοις ἐπ’ αὐτῆς. |
| 0235 | footnotes[(a)].text | אל האלילים. | אל תפנו אל האלילים |
| 0235 | footnotes[(c)].text | גאל הוא לא ירצה. | פגול הוא לא ירצה |
| 0235 | footnotes[(d)].text | Ἀπόβλητον, ἱερὸν ὦ διηχθρισμενον. | Ἄθυτον, ἔσται ᾧ διχθήσεται. |
| 0235 | footnotes[(e)].text | Aquila. Κατάβρωμα. | Aquila. Ἀπόβλητον. |
| 0237 | footnotes[(b)].text | Par. Grotius ; Munster ; Fagius ; etc. לא תכ… | Vatable ; Grotius ; Munster ; Fagius ; etc. לא תכ… |
| 0237 | footnotes[(d)].text | Philo, de decem præceptis Δαίμονος δὲ ζητῶμεν, τὸ ἰσορκεῖν. | Philon, Des dix commandements. Δεύτερος δὲ φασὶ πλοῦς, τὸ εὐορκεῖν. |
| 0237 | footnotes[(h)].text | Οὐκ ἐπιορκήσεις τῷ ὀνόματι μου ἐπ᾽ ἀδίκῳ. | Οὐκ ὀμεῖσθε τῷ ὀνόματί μου ἐπ’ ἀδίκῳ. |
| 0238 | footnotes[(a)].text | Maimonides, Tra. Schebuôth. c.[6]. | Maïmonide, traité Schebuôth, chapitre 6. |
| 0238 | footnotes[(c)].text | Οὐκ ἀδικήσεις τὸν πλησίον σου, οὐκ ἐξ ἁρπάσεις. | Οὐκ ἀδικήσεις τὸν πλησίον σου, καὶ οὐχ ἁρπάξεις. |
| 0239 | footnotes[(a)].text | Μὴ λέγειν κακῶς τὸ, τεθνεῶτα. | Μὴ λέγειν κακῶς τὸν τεθνεῶτα. |
| 0240 | footnotes[(a)].text | … πτωχοῦ, οὐδὲ μὴ θαυμάσῃς πρόσωπον δυνάσει. | … πτωχοῦ, οὐδὲ μὴ θαυμάσῃς πρόσωπον δυνάστου. |
| 0240 | footnotes[(d)].text | 70. Οὐ πορεύση δόλῳ. | Les Septante. Οὐ πορεύσῃ δόλῳ. |
| 0241 | footnotes[(b)].text | Diodor. Sicul. l. 1. Ει δὲ τίς ἐν ὁδῷ κατὰ τὴν χώραν ἰδὼν φονευόμενον ἄνθρωπον, ἢ τὸ καθόλου βίαιόν τί πάσχοντα, μὴ ῥύσαιτο δυνατὸς ὢν, θανάτῳ περιπεπτὼς ἔφαλεν. | Diodore de Sicile, livre 1. Εἰ δέ τις ἐν ὁδῷ κατὰ τὴν χώραν ἰδὼν φονευόμενον ἄνθρωπον, ἢ τὸ καθόλου βίαιόν τι πάσχοντα, μὴ ῥύσαιτο δυνατὸς ὤν, θανάτῳ περιπεσεῖν ὤφειλεν. |
| 0242 | footnotes[(f)].text | Οὐκ ἐκδικᾶταί σε ἡ χεὶρ, καὶ οὐ μνησικακήσεις τοῖς υἱοῖς τοῦ λαοῦ σε. | Οὐκ ἐκδικᾶταί σου ἡ χείρ, καὶ οὐ μηνιεῖς τοῖς υἱοῖς τοῦ λαοῦ σου. |

## d2f54117d Read Leviticus notes 243 to 278 against the scans

68 fields.

| page | field | before | after |
|---|---|---|---|
| 0243 | footnotes[(a)].text | לא תקם ולא תטר את בני עמך 70. Quo minus. Non succensebis. Alius : Οὐ τηρήσεις. … | לא תקם ולא תטר את בני עמך 70. Οὐ μηνιεῖς. Non succensebis. Alius : Οὐ τηρήσεις. … |
| 0243 | footnotes[(c)].text | Ὁ τιμωρῶν τῶ προϋπάρξαντ᾽ ἀδικώτερος. | Ὁ τιμωρῶν τοῦ προϋπάρξαντος ἀδικώτερος. |
| 0243 | footnotes[(d)].text | …um, ultio ; et a contumelia non differt ordine. Qui dolorem recepit, tantum excusatius peccat. Sénèque, D… | …um, ultio ; et a contumelia non differt nisi ordine. Qui dolorem regerit, tantum excusatius peccat. Sénèque, D… |
| 0243 | footnotes[(e)].text | Voyez Genèse 11:3 ; Exode 2:13 ; 20:17 ; 7:13. | Voyez Genèse 11:3 ; Exode 2:13 ; 20:17 et Juges 7:13. |
| 0243 | footnotes[(f)].text | ℣. 34. Diligetis eum quasi vestmeipsos. | Verset 34. Diligetis eum quasi vosmetipsos. |
| 0244 | footnotes[(d)].text | …Théodoret, Question 27 sur le Lévitique (Lévitique 19:19) ; Guillaume de Paris, livre Des lois, ch… | …Théodoret, Question 27 sur le Lévitique ; Guillaume de Paris, livre Des lois, ch… |
| 0245 | footnotes[(a)].text | Τὸν ἀμπελῶνα οὐ κ κατασπερεῖς διάφορον. | Τὸν ἀμπελῶνά σου οὐ κατασπερεῖς διάφορον. |
| 0245 | footnotes[(d)].text | בנר כלאים שעטנז לא יעלה עליך | בגד כלאים שעטנז לא יעלה עליך |
| 0245 | footnotes[(g)].text | …prêtres hébreux, livre 1, chapitre 5, § 8. | …prêtres hébreux, livre 1, chapitre 5, § 3. |
| 0246 | footnotes[(a)].text | Voyez Proverbes 30:15-16, 19-20 ; 31:1, 8 ; Ecclésiaste 12:1, 5-6 etc. | Voyez Proverbes 30:15-16, 19-20 ; 31:3, 8 ; Ecclésiaste 12:1, 5-6 etc. |
| 0247 | footnotes[(b)].text | Πεφυλαγμένη ἀνδρὶ. | Πεφυλαγμένη ἀνθρώπῳ. |
| 0247 | footnotes[(c)].text | בקורת תהיה | בקרת תהיה לו au lieu de לא. D’autres lisent לה. |
| 0247 | footnotes[(d)].text | בקורת תהיה לא יומתו כי לא חפשה au lieu de לא D'autres lisent לה | בקרת תהיה לא ימתו כי לא חפשה |
| 0247 | footnotes[(e)].text | …ισκοπὴ ἔσται αὐτοῖς, οὐκ ἀποθανοῦνται. Alii : Επισκόπισις. Investigatio. | …ισκοπὴ ἔσται αὐτοῖς, οὐκ ἀποθανοῦνται. Autre traduction : Ἐπίσκεψις. Investigatio. |
| 0249 | footnotes[(e)].text | Ἐπὶ τῶ δώματ@. | Ἐπὶ τῷ δώματι. |
| 0250 | footnotes[(c)].text | Hérodote, livre 3, chapitre 8. Καὶ τὴν τριχῶν τὴν περικείρεσθαι φασι, καθάπερ αὐτὸν τὸν Διόνυσον κεκάρθαι. Κείρονται δὲ περιτρόχαλα περισύραντες τὰς κεφαλάς. Et le même, livre 4, chapitre 175. | Hérodote, livre 3, chapitre 8. Καὶ τῶν τριχῶν τὴν κουρὴν κείρεσθαι φασι, καθάπερ αὐτὸν τὸν Διόνυσον κεκάρθαι. Κείρονται δὲ ὑποτρόχαλα περιξύροντες τοὺς κροτάφους. Et le même, livre 4, chapitre 175. |
| 0250 | footnotes[(f)].text | Αυχμάλεοι κορύφας τετριχῶνται. Apud Joseph. contra Apion. | Αὐχμάλεοι κορυφὰς τροχοκούραδι. Cité par Josèphe, Contre Apion. |
| 0250 | footnotes[(g)].text | Οὐδὲ ποιήσετε σισόην ἐκ τῆς κεφαλῆς ὑμῶν. | Οὐδὲ ποιήσετε σισόην ἐκ τῆς κόμης τῆς κεφαλῆς ὑμῶν. |
| 0251 | footnotes[(c)].text | Κρόνῳ ἀνάθεμα. | Κρόνιον ἀνάθημα. |
| 0251 | footnotes[(d)].text | Lucian de Dea Syra. | Lucien, De la déesse syrienne. |
| 0251 | footnotes[(e)].text | לא תקיפו פאת ראשכם Aqu. Οὐ πουρὶ-κυκλώ-σε τὸ κλῆμα τῆς κεφαλῆς σὺ. Sym. Οὐ πε-ρικύκλω τὴν ὄψιν τῆς κεφαλῆς ὑμῶν τὸ φα-λ(melius τὸ Φαὰθ) τοῦ πώγωνός σὺ. | לא תקפו פאת ראשכם Aquila. Οὐ περικυκλώσεις τὸ κλῆμα τῆς κεφαλῆς σου. Symmaque. Οὐ περιξυρήσετε κύκλῳ τὴν ὄψιν τῆς κεφαλῆς ὑμῶν τὸ φαλί (melius τὸ φαὰθ) τοῦ πώγωνός σου. |
| 0251 | footnotes[(f)].text | ופאת זקנח לא תגלחו | ולא תשחית את פאת זקנך |
| 0252 | footnotes[(b)].text | Iliad ψ. | Iliade, chant Ψ. |
| 0253 | footnotes[(b)].text | Voyez Genèse 50. | Voyez le commentaire sur Genèse 50. |
| 0254 | footnotes[(d)].text | 3. Maccab. Κενογραφηθῆναι χαράγμασι διὰ πυρὸς εἰς τὸ σῶμα παρασήμῳ Διονύσῳ κισσοφύλλῳ. | 3 Macchabées. Ἀπογραφομένους χαράσσεσθαι καὶ διὰ πυρὸς εἰς τὸ σῶμα παρασήμῳ Διονύσου κισσοφύλλῳ. |
| 0254 | footnotes[(e)].text | Prudent. hymno X. Quid tàm sacrandus accidit sphragitidas ? Acus minutas ingerunt fornacibus : His membra pergunt urere ; utque igniverint, Quemcumque partem corporis fervents nota Stigmavit, hanc sit consecratam pradicant. | Prudence, hymne 10. Quid tam sacrandus accidit sphragitidas ? Acus minutas ingerunt fornacibus : His membra pergunt urere ; utque igniverint, Quamcumque partem corporis fervens nota Stigmavit, hanc sic consecratam prædicant. |
| 0255 | footnotes[(b)].text | …æ funibus, in viis sedent, comburentes olivarum. | …æ funibus, in viis sedent, comburentes ossa olivarum. |
| 0256 | footnotes[(f)].text | … ad hanc discendam navigavere, exiliis voluntariis, peregrinationibus susceptis : hanc reve… | … ad hanc discendam navigavere, exiliis verius quam peregrinationibus susceptis : hanc reve… |
| 0256 | footnotes[(g)].text | Περὶ τῆς θελητὰς, ἢ περὶ τῆς γνώσις. Isaïe et Lévitique 20:6. | Πρὸς τοὺς θελητὰς, καὶ πρὸς τοὺς γνώτας. De même en Lévitique 20:6. |
| 0259 | footnotes[(a)].text | Voyez y. 4. et 5. | Voyez les versets 4 et 5. |
| 0259 | footnotes[(b)].text | Vatable ; le Grec. | Vatable ; Grotius. |
| 0260 | footnotes[(a)].text | Ἐὰν δὲ ὑπερίδῃ λαὸς δέης ἐν ἀνθρώποις τοῖς γῆς τοῖς ἐκδιδαχθεῖσι αὐτὸν ἐπὶ τὸ ἐκδιδόναι σπέρμα. | Ἐὰν δὲ ὑπερόψει ὑπερίδωσι οἱ αὐτόχθονες τῆς γῆς τοῖς ὀφθαλμοῖς αὐτῶν ἀπὸ τοῦ ἀνθρώπου ἐκείνου. |
| 0260 | footnotes[(b)].text | Ἔνοχός ἐστιν. | Ἔνοχός ἐστι. |
| 0261 | footnotes[(b)].text | Ἠ κέ νῦν χῶν λάγνον ἕσσο χιτῶνα. Iliade, Γ. | Ἦ τέ κεν ἤδη λάϊνον ἕσσο χιτῶνα. Iliade, chant Γ. |
| 0261 | footnotes[(c)].text | Philon, livre Sur Joseph. Voyez Selden, Uxor hebraica, livre 3, chapitre 12. | Philon, livre Sur Joseph. Voyez Selden, De l’épouse hébraïque, livre 3, chapitre 12. |
| 0261 | footnotes[(d)].text | Εἴη τὶς μοιχὸν λαβὼν ὅπως ἂν βούληται χρῆσθαι. | Ἐάν τις μοιχὸν λάβῃ ὅτι ἂν βούληται χρῆσθαι. |
| 0261 | footnotes[(e)].text | Ἄνευ ἐγχειριδίου. Discours in Nearam. | Ἄνευ ἐγχειριδίου. Discours contre Nééra. |
| 0262 | footnotes[(e)].text | אשת אביו את אשת le Samaritain : Μετὰ γυναικὸς ἀδελφοῦ τõ πατρὸς αὐτõ. Les Septante : Μετὰ γυναικὸς τõ πατρὸς αὐτõ. Alius : Μετὰ τῆς πατρὸς αὐτõ. | את אשת אביו Le Samaritain : Μετὰ γυναικὸς ἀδελφοῦ τοῦ πατρὸς αὐτοῦ. Les Septante : Μετὰ γυναικὸς τοῦ πατρὸς αὐτοῦ. Autre traduction : Μετὰ τῆς μητρὸς αὐτοῦ. |
| 0263 | footnotes[(b)].text | 70. Hœsischan. | Les Septante. Ἠσέβησαν. |
| 0264 | footnotes[(a)].text | Herodot. l. 2. c. 46. Ἐγύπτῳ δὲ ἐν τῷ νομῷ τῷ ἐπ' ἐμοῦ τοῦτο τὸ τέρα… | Hérodote, livre 2, chapitre 46. Ἐγένετο δὲ ἐν τῷ νομῷ τῷ ἐπ' ἐμοῦ τοῦτο τὸ τέρα… |
| 0264 | footnotes[(c)].text | חסד | חסד הוא |
| 0264 | footnotes[(e)].text | … naturel et des gens, livre 5, chapitre 2. | … naturel et des gens, livre 5, chapitre 8. |
| 0265 | footnotes[(a)].text | דרך Infirm. 70. Κακοπαθῶν. Sedente, jacente ob infirmitatem. Alius : Ἐν αἱμορροίᾳ. In fluxu sanguinis. | דות Infirmo. Les Septante. Ἀποκαθημένης. Sedente, jacente ob infirmitatem. Autre traduction : Ἐν αἱμορροίᾳ. In fluxu sanguinis. |
| 0267 | footnotes[(a)].text | אוב Ob. 70. Ἐγγαστρίμυθος, Ventriloquus. | אוב Ob. Les Septante. Ἐγγαστρίμυθος. Ventriloquus. Autre traduction : Θελητής. Voluntarius. |
| 0267 | footnotes[(b)].text | ידעוני לנפש לא יטמא בעמיו. alius : Q. Milic. Voluntarius. | לנפש לא יטמא בעמיו |
| 0268 | footnotes[(a)].text | Εἰ δὲ διὰ τῶν τῆδε ἱερῆς, ἢ ἱερωσύνης, δόξαν ἐπιψεύδεται κινδύνων ἑαυτοῖς τε καὶ τοῖς ἄλλοις, καὶ ἀνδρῶν ἀνοσίων καὶ ἀμυήτων, καὶ γυναικῶν, καὶ δὴ παίδων ἀψύχους καὶ μολυνθεὶς καὶ ἀναχρόνως πάλιν ἁγνισθῆναι πολεμῶν Φαίνεται καὶ διὰ τῆς πατρίδος ἀναδέχεσθαι, ὁ πατρίδι τῶν ἱερωμένων. Porph de abstin. l. 2. p. 225. Édit. Lugd. 1620. | Εἰ δὲ οἱ τῶν τῇδε ἱερεῖς, καὶ ἱεροτῦποι, καὶ ἁφῶν ἀπέχεσθαι κελεύουσιν ἑαυτοῖς τε καὶ τοῖς ἄλλοις, καὶ ἀνδρῶν ἀνοσίων καὶ ἐμμήνων, καὶ συνουσιῶν, καὶ θέας ἤδη αἰσχρᾶς καὶ πενθικῆς καὶ ἀκροάσεως πάθος ἐγειρούσης, ἐπεὶ πολλάκις φαίνεται καὶ διὰ τοὺς παρόντας ἀκαθάρτους, ὁ παραπτὰ τὸν ἱεροσκόπον. Porphyre, De l’abstinence, livre 2, page 215, édition de Lyon, 1620. |
| 0268 | footnotes[(b)].text | Ea'dem. | Ἐπόπτης. |
| 0268 | footnotes[(c)].text | Festus in verbo aqua. | Festus, au mot aqua. |
| 0268 | footnotes[(e)].text | …ervius, sur le livre 3 de l'Énéide. Mori Romanis fuerat ramum cupressi ante domu… | …ervius, sur le livre 3 de l'Énéide. Moris Romanis fuerat ramum cupressi ante domu… |
| 0269 | footnotes[(b)].text | Canzus, De la république des Juifs, livre 1,… | Cunæus, De la république des Juifs, livre 1,… |
| 0269 | footnotes[(e)].text | Οὐ μιανθήσεται ἐξάπινα ἐν τῷ λαῷ αὐτῷ. | Οὐ μιανθήσεται ἐξάπινα ἐν λαῷ αὐτοῦ. |
| 0271 | footnotes[(c)].text | 70. Γυναῖκα πόρνην, καὶ βεβηλωμένην… γυναῖ… | Les Septante. Γυναῖκα πόρνην, καὶ βεβηλωμένην… γυναῖ… |
| 0271 | footnotes[(d)].text | אשה זנה וחללה לא יקחו ואשה גרושה | אשה זנה וחללה לא יקח ואשה גרושה |
| 0272 | footnotes[(a)].text | Ita Jarchius ; Aben Ezra ; et les rabbins, passim. | Ainsi Jarchi, Aben Ezra et les rabbins en plusieurs endroits. |
| 0272 | footnotes[(c)].text | לא יפרע 70. Οὐκ ἀποκιδαρώσει. Alius : Οὐκ ἀτιμάσει. | לא פרע Les Septante. Οὐκ ἀποκιδαρώσει. Autre traduction : Οὐκ ἀπομιτρώσει. |
| 0273 | footnotes[(a)].text | Ita Talmudici in fine tractatûs Massechta horajoth. | Ainsi les talmudistes à la fin du traité Massechta Horajoth. |
| 0274 | footnotes[(b)].text | … נזר שמן משחת אלהיו עליו Aquila : Ὅτι ἀφιέρωμα ἔλαιον ἀλείμματος Θεοῦ ἐπ' αὐτῷ. Symmaque : Ὅτι διάδημα ἔλαιον τοῦ χρίσματος Θεοῦ ἐπ’ αὐτῷ. Théodotion : Ὅτι τὸ Ναζὶρ ἔλαιον τὸ χριστὸν Θεοῦ ἐπ’ αὐτῷ. Les Septante : Ὅτι τὸ ἅγιον ἔλαιον τὸ χριστὸν τοῦ Θεοῦ ἐπ’ αὐτῷ. | … נזר שמן משחת אלהיו עליו Aquila : Ὅτι ἀφόρισμα ἔλαιον ἀλείμματος Θεοῦ αὐτοῦ, ἐπ’ αὐτῷ. Les Septante : Ὅτι τὸ ἅγιον ἔλαιον τὸ χριστὸν τοῦ Θεοῦ ἐπ’ αὐτῷ. Symmaque : Ὅτι ἄδικτον ἔλαιον τοῦ χρίσματος τοῦ Θεοῦ αὐτοῦ ἐπ’ αὐτῷ. Théodotion : Ὅτι τὸ Ναζὶρ ἔλαιον τὸ χριστὸν παρὰ Θεοῦ αὐτοῦ ἐπ’ αὐτῷ. |
| 0275 | footnotes[(a)].text | Joseph. Antiq. l. 3. c. 10. Μήτε δὲ ἀποδεδιδακτ γαμεῖν μαξήτιον, καὶ ταύτω φυλάττειν. | Josèphe, Antiquités judaïques, livre 3, chapitre 10. Μόνην δὲ αὐτῷ δέδωκε γαμεῖν παρθένον, καὶ ταύτην φυλάττειν. |
| 0275 | footnotes[(b)].text | …re De l'exhortation à la chasteté, page 568 ; et De la monogamie, page 649 ; et l… | …re De l'exhortation à la chasteté, page 668 ; et De la monogamie, page 649 ; et l… |
| 0275 | footnotes[(d)].text | Philon, livre 2, De Monarchia. ἱέρειαν ἐξ ἱερέων. Voyez et Origène, Homélie 12 sur le Lévitique. | Philon, livre 2, De la monarchie. Ἱέρειαν ἐξ ἱερέων. Voyez aussi Origène, Homélie 12 sur le Lévitique. |
| 0275 | footnotes[(e)].text | Ex τῆ γένος αὐλῶ. | Ἐκ τοῦ γένους αὐτοῦ. |
| 0275 | footnotes[(f)].text | Ex τῶ λαοῦ αὐλῶ. | Ἐκ τοῦ λαοῦ αὐτοῦ. |
| 0275 | footnotes[(g)].text | …ession au pontificat, livre 2, chapitre 4 ; et De l'épouse hébraïque, livre 1, ch… | …ession au pontificat, livre 2, chapitre 2 ; et De l'épouse hébraïque, livre 1, ch… |
| 0275 | footnotes[(h)].text | Καὶω ὦ ἄνδρες γέμειν. | Ἀστὴν καὶ παρθένον γαμεῖν. |
| 0276 | footnotes[(a)].text | Diod. lib. 1. Ταμίαι δὲ παρ᾽ Αἰγυπτίοις, ἃς ἱερᾶς πλὴν τῶν ἀδελφῶν ἔχον ἂν ἱερεῖς θεραπηνίδας. | Diodore de Sicile, livre 1. Γαμοῦσι δὲ παρ’ Αἰγυπτίοις, οἱ μὲν ἱερεῖς μίαν τῶν ἄλλων ὅσαι ἂν ἑκάστῳ προαιρῆται. |
| 0276 | footnotes[(e)].text | Verset 7 Scortum, et vile prostibulum. nec eam quæ repudiata est. | Verset 7. Scortum, et vile prostibulum… nec eam quæ repudiata est. |
| 0276 | footnotes[(g)].text | …cession au pontificat, livre 2, chapitre 2. | …cession au pontificat, livre 2, chapitres 2 et 3. |
| 0277 | footnotes[(d)].text | 70. Κολοβόρριν ἢ ὠτότμητος, ou κολοβόχειρ ἢ ὠτότμητος | Les Septante. Κολοβόρριν ἢ ὠτότμητος, ou κολοβόχειρ ἢ ὠτότμητος. |

## c7cf8d9a3 Restore the notes and Greek quotations on Leviticus 279 to 314

31 fields.

| page | field | before | after |
|---|---|---|---|
| 0279 | footnotes[(a)].text | הבלל בעיניו ס. Πτίλος τὰς ὀφθάλμους. | תבלל בעיניו Les Septante. Πτίλος τοὺς ὀφθαλμούς. |
| 0279 | footnotes[(b)].text | Aquila : Ὑπόχυσις, suffusio. Alius : Λευκόια, albugo. Alius, τίλος. Strabo. Alius : Νάνος. Nanus. | Aquila : Ὑπόχυσις, suffusio. Autre traduction : Λεύκωμα, albugo. Autre traduction : Στρεβλός. Strabo. Autre traduction : Νάνος. Nanus. |
| 0279 | footnotes[(c)].text | Κριλίας ἢ ἐλευθέρους. Etymol. mag. voce ἱερόμνης. | Ἀφελεῖς καὶ ὁλοκλήρους. Grand Étymologique, au mot ἀφελεῖς. |
| 0282 | footnotes[(a)].text | ושמרו את משמרתי ולא ישאו עליו חטא ומתו בו כי יחללהו | שמרו את משמרתי ולא שאו עליו חטא ומתו בו כי יחללהו |
| 0283 | footnotes[(c)].text | 70. Τῶν ἀπαρχῶν τῶν ἁγίων οὐ φάγεται. | Les Septante. Τῶν ἀπαρχῶν τῶν ἁγίων οὐ φάγεται. |
| 0283 | footnotes[(d)].text | Philon, livre 2. De la monarchie, à la fin. Τὰς δὲ θυγατέρας τῆς γηγενοῦς οἰκίας ὑπὲρ ταύτας εὐσεβέστατον τῷ πατρὶ συνδιαιτῆσαι. | Philon, livre 2, De la monarchie, à la fin. Υἱοὶ δὲ καὶ θυγατέρες τῆς τοῦ γεννήσαντος οἰκίας ὄντες, εἰς ταύτην συνεφέλκονται καὶ τὴν μητέρα. |
| 0285 | footnotes[(b)].text | Chaldæus uterque, les Septante, le Syriaque, l'Arabe. | Les deux paraphrastes chaldéens, les Septante, le Syriaque, l’Arabe. |
| 0285 | footnotes[(d)].text | De Victim. initio. | Des victimes, au début. |
| 0286 | footnotes[(a)].text | Σφραγίσας. | Σφραγίσαι. |
| 0286 | footnotes[(b)].text | N Iliade, A, verset 66. Τέλειας. | Iliade, chant Α, vers 66. Τελείας. |
| 0286 | footnotes[(c)].text | Énéide 6. | Énéide, livre 6. |
| 0287 | footnotes[(b)].text | פגים | פסיק |
| 0287 | footnotes[(c)].text | 70. γλωσσοτμημένον. | Les Septante. Γλωσσοτμητόν. |
| 0287 | footnotes[(e)].text | 70. Μυρμηκιῶντα. | Les Septante. Μυρμηκιῶντα. |
| 0288 | footnotes[(a)].text | De animalibus sacris, page 1, livre 2, chapitre 46. | Des animaux sacrés, partie 1, livre 2, chapitre 46. |
| 0288 | footnotes[(b)].text | וכתות ונתוק וכרות וכו׳ 70. Ἔκθλιψιν, θλασίαν, ἐκτομίαν. Aqu. Συγκεκολαμμένον, τεθρασμένον. | ומעוך וכתות ונתוק וכרות Les Septante. Ἐκτεθλιμμένον, ἐκτομίαν. Aquila. Συγκεκολαμμένον, κεκομμένον. |
| 0288 | footnotes[(d)].text | Gomar, édition de Bâle, sur le titre Chagiga, chapitre 1 ; Moïse Mikolzi, Précepte négatif 110 ; Maïmonide, Halachot isurifbie, chapitre 16. | Gémare, édition de Bâle, sur le titre Chagiga, chapitre 1 ; Moïse Mikolzi, Précepte négatif 120 ; Maïmonide, Halachot issuré bia, chapitre 16. |
| 0290 | footnotes[(c)].text | De légat. ad Caium. | De la légation à Caïus. |
| 0290 | footnotes[(e)].text | …e naturelle, livre 8, chapitre 51. Suis satus sacrificio die quinto purus est, pecoris, die ostavo ; bovis, trigesimo. Coruncanus, rum… | …e naturelle, livre 8, chapitre 51. Suis fœtus sacrificio die quinto purus est, pecoris, die octavo ; bovis, trigesimo. Coruncanus, rum… |
| 0294 | footnotes[(b)].text | Philo, περὶ Φιλανθρωπίας. | Philon, Περὶ φιλανθρωπίας. |
| 0295 | footnotes[(c)].text | Aristote, Éthique à Nicomaque, livre 8. Καὶ ἀρχαίας ἱδρῦσθαι σύνοδοι φαίνονται γινόμεναι μετὰ τὰς τῶν καρπῶν συγκομίσας οἷον ἀπαρχαί ; μάλιστα γὰρ ἐν τούτοις … | Aristote, Éthique à Nicomaque, livre 8. Αἱ ἀρχαῖαι ἑορταὶ καὶ σύνοδοι φαίνονται γίνεσθαι μετὰ τὰς τῶν καρπῶν συγκομιδὰς οἷον ἀπαρχαί ; μάλιστα γὰρ ἐν τούτοις … |
| 0296 | footnotes[(c)].text | Καὶ ἀρτὸν καὶ πεφρυγμένα χίδρα νέα. | Καὶ ἄρτον καὶ πεφρυγμένα χίδρα νέα. |
| 0297 | footnotes[(c)].text | Lettre des Samaritains à M. Huntingdon. | Lettre des Samaritains à M. Huntington. |
| 0302 | footnotes[(e)].text | 70. Ἐξόδιον. | Les Septante. Ἐξόδιον. |
| 0303 | footnotes[(a)].text | Hischuni apud Drusium. | Hischuni, cité par Drusius. |
| 0304 | footnotes[(b)].text | Καὶ ἰτέας καὶ ἄγνου κλάδος ἐκ χειμάρρου. Hébreux עַרְבֵי נַחַל Alis : iteas ek cheimarrou. | Καὶ ἰτέας καὶ ἄγνου κλάδους ἐκ χειμάρρου. Hébreu : ערבי נחל. Autres : Ἰτέας ἐκ χειμάρρου. |
| 0304 | footnotes[(c)].text | לוּלָב | לולב |
| 0305 | footnotes[(b)].text | Plutar. Symp. problem. 5. | Plutarque, Propos de table, problème 5. |
| 0305 | footnotes[(d)].text | Voyez Suidam in εἰρεσιώνη. | Voyez Suidas, au mot εἰρεσιώνη. |
| 0307 | footnotes[(a)].text | De Templo, livre 4, chapitre 57. | Du Temple, livre 4, chapitre 57. |
| 0311 | footnotes[(b)].text | Χυδαίως ἴοι καθάψηται Θεοῦ αὐτοῦ, etc. | Ἄνθρωπος ἐὰν καταράσηται Θεὸν αὐτοῦ, etc. |

## b2b1af49a Read the final notes of Leviticus, including files 331 to 358 from the local scans

65 fields.

| page | field | before | after |
|---|---|---|---|
| 0315 | footnotes[(b)].text | את עבדי כוייך לא תבצר 70. Tà ἀγάσματα. matris ex Samarit. Tõn χωρίων ex Separatorum instans. | את ענבי נזירך לא תבצר Les Septante. Τοῦ ἁγιάσματός σου. Le Samaritain. Τῶν χερσῶν σου. Separatorum tuorum. |
| 0316 | footnotes[(a)].text | לא לך והיתה שבת הארץ לכם לאכלה | והיתה שבת הארץ לכם לאכלה |
| 0316 | footnotes[(b)].text | Καὶ ἔσται τὰ Σάββατα τῆς γῆς βρώματα ὑμῖν. | Καὶ ἔσται τὰ Σάββατα τῆς γῆς βρώματά σοι. |
| 0316 | footnotes[(c)].text | ולבהמתך ולחיה | לבהמתך ולחיה |
| 0316 | footnotes[(d)].text | Τοῖς κτήνεσι σου, καὶ τοῖς θηρίοις, etc. | Τοῖς κτήνεσί σου, καὶ τοῖς θηρίοις, etc. |
| 0316 | footnotes[(f)].text | Deutéronome 15:1. | Deutéronome 15:2. |
| 0317 | footnotes[(c)].text | Saint Jérôme, Lettre 127 à Fabiola, question quatrième, nouvelle édition. | Saint Jérôme, Lettre 127 à Fabiola, la quatrième de la nouvelle édition. |
| 0317 | footnotes[(f)].text | Saint Isidore, livre 4 ; Origène. | Saint Isidore, Origines, livre 4. |
| 0317 | footnotes[(h)].text | Ἐνιαυτὸς ἀφέσεως σημασία ἔσται ὑμῖν. | Ἐνιαυτὸς ἀφέσεως σημασία αὕτη ἔσται ὑμῖν. |
| 0317 | footnotes[(k)].text | Bochart, De animalibus sacris, partie 1, livre 2, chapitre 42. | Bochart, Des animaux sacrés, partie 1, livre 2, chapitre 42. |
| 0317 | footnotes[(l)].text | Philo, de Decalog. Ἀποπομπός. | Philon, Du Décalogue. Ἀποκατάστασις. |
| 0318 | footnotes[(a)].text | Fuller, Miscellanea. | Fuller, Mélanges. |
| 0318 | footnotes[(b)].text | Exode 19:19. | Exode 19:13. |
| 0318 | footnotes[(e)].text | Philo, de septenariis festis. | Philon, Du nombre sept et des fêtes. |
| 0319 | footnotes[(d)].text | Diod. l. 4. Tit idus νάξους. | Diodore de Sicile, livre 4. Τοὺς ἰδίους κλήρους. |
| 0319 | footnotes[(e)].text | Selden, De successionibus in bona, livre 3, chapitre 24. | Selden, Des successions aux biens, livre 3, chapitre 24. |
| 0323 | footnotes[(a)].text | כל ארץ אחזתכם גאלה תתנו לארץ. δόσετε τῆς γῆς | כל ארץ אחזתכם גאלה תתנו לארץ |
| 0323 | footnotes[(b)].text | Κατὰ πᾶσαν γῆν κατασχέσεως ὑμῶν λύτρα δώσετε τῆς γῆς. | Κατὰ πᾶσαν γῆν κατοχῆς ὑμῶν λύτρα δώσετε τῆς γῆς. |
| 0324 | footnotes[(a)].text | [UNCERTAIN HEBREW] 70. Ἐνιαυτὸς ἀμώμ. Annus integer. Alius : Ἐνιαυτὸς ἀμώμ. Annus immaculatus. | שנה תמימה Les Septante. Ἐνιαυτὸς ὅλος. Annus integer. Autre traduction : Ἐνιαυτὸς ἄμωμος. Annus immaculatus. |
| 0326 | footnotes[(a)].text | נשך ותרבית 70. Τόκον καὶ πλεόνασμον. Neque duplicationem. Alius : Οὐδὲ πλεονασμόν. Alii : Οὐδὲ δαπανήματα. | נשך ותרבית Les Septante. Τόκον οὐδὲ ἐπὶ πλήθει. Autre traduction : Οὐδὲ πλεονασμόν. D’autres : Οὐδὲ διπλασίασμα. Neque duplicationem. |
| 0328 | footnotes[(a)].text | 70. Οὐ κατατρίψεις αὐτὸν ἐν τῷ μόχθῳ. Alius : Οὐ παιδεύσεις ἐν αὐλῷ ἐν ἐρασμομῷ. Vous ne le corrigerez point avec insulte. Ita et verset 46 et 53. infra. | Les Septante. Οὐ κατατενεῖς αὐτὸν ἐν τῷ μόχθῳ. Autre traduction : Οὐ παιδεύσεις ἐν αὐτῷ ἐν ἐμπαιγμῷ. Vous ne le corrigerez point avec insulte. De même aux versets 46 et 53 ci-dessous. |
| 0328 | footnotes[(c)].text | Tyrannus et Menochius. | Nicolas de Lyre et Ménochius. |
| 0330 | footnotes[(a)].text | Οὐ ποιήσετε ὑμιν χειροποίητα ἠδε γλυπτὰ. Hébreux לא תעשו לכם אלילם. | Οὐ ποιήσετε ὑμῖν αὐτοῖς χειροποίητα οὐδὲ γλυπτά. Hébreu : אלילים ופסל |
| 0331 | footnotes[(f)].text | Apuleius, Florid. initio. Neque enim jussibus religiosam moram viatori objecerit, aut ara floribus redimita, aut spelunca frondibus inumbrata, aut quercus cornibus onerata, aut fagus pellibus coronata, put etiam colliculus sepimine confecratus, vel truncus dolamine effigiatus, vel cespes libamine h… | Apulée, Florides, au début. Neque enim justius religiosam moram viatori objecerit, aut ara floribus redimita, aut spelunca frondibus inumbrata, aut quercus cornibus onerata, aut fagus pellibus coronata, aut etiam colliculus sepimine consecratus, vel truncus velamine effigiatus, vel cespes libamine h… |
| 0331 | footnotes[(g)].text | Ovid. τίλον σκόπον. | Οὐδὲ λίθον σκοπόν. |
| 0332 | footnotes[(c)].text | Scaliger, De emendatione temporum, livre 5. | Scaliger, De la correction des temps, livre 5. Ἱερὸν Ἑρμῇ με παραστείχοντες ἔχευαν ἄνθρωποι λίθινον σωρόν. |
| 0332 | footnotes[(d)].text | Εἴργει ἱερεὺς μὴ παρελθεῖν ἴχνος. Ἄνθρωπος οὐκ ἔστιν σαρκὸς. Dans Outram, Des sacrifices, livre 1, ch… | Dans Outram, Des sacrifices, livre 1, ch… |
| 0335 | footnotes[(b)].text | 70. Ἐπισκέψομαι εφ' ὑμᾶς σπεδῳ, τησιν ἀπορίαν, τησιν ψύξιν ην ἴκτερον, σφακελίζοντας τοὺς οφθαλμους ὑμῶν, καὶ τηλω ψυχὴν ὑμῶν εὐτηκυσαν. | Les Septante. Ἐπιστήσω ἐφ’ ὑμᾶς σπουδήν, τήν τε ἀπορίαν, τήν τε ψώραν καὶ τὸν ἴκτερον, σφακελίζοντας τοὺς ὀφθαλμοὺς ὑμῶν, καὶ τὴν ψυχὴν ὑμῶν ἐκτήκουσαν. |
| 0335 | footnotes[(c)].text | Quid. Gr. Ἐπισκέψομαι ὑμᾶς σπουδῇ τὴν ἀπομορφωσιν, καὶ τὸν συμφυρμὸν συλιלἧσαι ὀφθαλμοὺς. | Un interprète grec. Ἐπισκέψομαι ὑμᾶς σπουδῇ τὴν ἀπομοφθορίαν, καὶ τὸν συμφρυγμὸν συντελοῦντα ὀφθαλμούς. |
| 0336 | footnotes[(c)].text | קדחת | הקדחת |
| 0336 | footnotes[(d)].text | Τὰς ὕβρεις τῆς ὑπερηφανίας. | Τὴν ὕβριν τῆς ὑπερηφανίας. |
| 0337 | footnotes[(a)].text | Ἐὰν μετὰ ταῦτα πορεύησθε πλάγιοι. Alius : Σκολιῶς. Contrariè, adversè. | Ἐὰν μετὰ ταῦτα πορεύησθε πλάγιοι. Autre traduction : Ἐναντίως. Contrariè, adversè. |
| 0337 | footnotes[(c)].text | Voyez verset 28 40. 41. | Voyez les versets 28, 40 et 41. |
| 0338 | footnotes[(b)].text | Ouid. Gr. Εἰς τὰ ἀναγκαῖα, με ὁμῶς εὐπορήσετε αὐτῶν. | Un interprète grec. Ἐν τῷ συντρῖψαί με ὑμῖν στήριγμα ἄρτου. |
| 0338 | footnotes[(c)].text | 70. Εἰς τὰ ἀνάγκη ὑμᾶς σταθήσεται ἄρτων. | Les Septante. Ἐν τῷ θλῖψαι ὑμᾶς σιτοδείᾳ ἄρτων. |
| 0339 | footnotes[(d)].text | Hérodote, livre 1, chapitre 2. | Hérodote, livre 1, chapitre 11. |
| 0339 | footnotes[(g)].text | Homère, Iliade, vers 170. | Homère, Iliade, chant Ψ, vers 170. |
| 0339 | footnotes[(i)].text | Benjamin, in itinerario. | Benjamin, dans son Itinéraire. |
| 0340 | footnotes[(a)].text | Strabon, livre 15. Πυραιθεῖα. | Strabon, livre 15. Πυρεῖα. |
| 0340 | footnotes[(c)].text | ונתתי את פגריכם על פגרי גלוליכם וגעלה נפש… | נתתי את פגריכם על פגרי גלוליכם וגעלה נפש… |
| 0341 | footnotes[(b)].text | אז תרצה הארץ את שבתתיה | אז תרצה הארץ את שבתותיה |
| 0342 | footnotes[(a)].text | מרך 70. Δειλίαν | מרך Les Septante. Δειλίαν. |
| 0342 | footnotes[(b)].text | Δειλίαν. Ainsi lisent Bibles d'Anvers et de Paris et \| saint Augustin : Super ducam formidinem… | Δειλίαν. Ainsi lisent les Bibles d’Anvers et de Paris et saint Augustin : Super ducam formidinem… |
| 0343 | footnotes[(a)].text | Καταφθαρήσονται. Hébreux ימקו בעונם prò יכלו או יתמו או יסופו. Hébreux וילכו עמי בקרי אף אני אלך עמם בקרי | Καταφθαρήσονται. Hébreu : ימקו בעונם |
| 0343 | footnotes[(c)].text | Ἐπορεύθησαν ἐναντίοι μοι πλάγιοι, κἀγὼ ἐπο- | Ἐπορεύθησαν ἐναντίον μου πλάγιοι, καὶ ἐγὼ ἐπορεύθην μετ’ αὐτῶν ἐν θυμῷ πλαγίῳ. Hébreu : הלכו עמי בקרי אף אני אלך עמם בקרי |
| 0345 | footnotes[(a)].text | איש כי יפלא נדר בערכך נפשת ליהוה Separavit, les Septante. Voverit. Aquila, Théodotion : θαυμαστόν, Admirabile fecerit. Symmaque. | איש כי יפלא נדר בערכך נפשות ליהוה Aquila, Théodotion. Θαυματώσῃ. Admirabile fecerit. Symmaque. Separaverit. Les Septante. Voverit. |
| 0350 | footnotes[(a)].text | קדש ליהוה כשדה החרם. H. 27. ἀνάθεμα. Ager anathematis. ἀφωρισμένον. Terra segregata. Alius : ὁ ἀγрос τῆς ἀφορίσεως. | קדש ליהוה כשדה החרם Les Septante. Ἡ γῆ ἀφωρισμένη. Terra segregata. Autre traduction : Ὁ ἀγρὸς τοῦ ἀναθέματος. Ager anathematis. |
| 0352 | footnotes[(c)].text | Josué VIII. Voyez etiam Nombres 21:2. | Josué 8. Voyez aussi Nombres 21:2. |
| 0352 | footnotes[(d)].text | כל חרם אשר יחרם מן האדם לא יפדה מות יומת | כל חרם אשר יחרם מן האדם לא יפדה |
| 0353 | footnotes[(f)].text | נמנים | נאמנים |
| 0353 | footnotes[(g)].text | Maïmonide, De Decimis, chapitre 9. | Maïmonide, Des dîmes, chapitre 9. |
| 0354 | footnotes[(c)].text | Talmud. Seder-zeraïm, Massec. Machser. | Talmud, Seder Zeraïm, traité Machser. |
| 0354 | footnotes[(d)].text | L'auteur du Testament des douze patriarches, Testament de Lévi, numéro 9. Δώσετε δῶρον ἀπὸ ἑκάστου φόρου καὶ ἀπαρχήν τῷ Κυρίῳ, ὡς καὶ Ἀβραὰμ ἐδίδαξε. | L’auteur du Testament des douze patriarches, Testament de Lévi, numéro 9. Δώδεκα δένδρα ἀεὶ ἔχοντα φύλλα ἀνάγαγε τῷ Κυρίῳ, ὡς κἀμὲ Ἀβραὰμ ἐδίδαξε. |
| 0354 | footnotes[(e)].text | Talmud. in Seder-zeraïm, Massecbet, Biccurim. | Talmud, Seder Zeraïm, traité Biccurim. |
| 0355 | footnotes[(b)].text | Lyran sur le chapitre 26 du Deutéronome verse… | Nicolas de Lyre sur le chapitre 26 du Deutéronome verse… |
| 0356 | footnotes[(b)].text | Xénophon, Cyropédie, livre 4, chapitre 5, et livre 7. | Xénophon, Cyropédie, livre 4, livre 5, et livre 7. |
| 0356 | footnotes[(f)].text | Ἄλλα τοι ἀμφίπολος ἐπινέμεαι οὐδ᾽ ἀνιηρῶς | Ἄλλα τοι ἀμφιέτις δεκατηφόροι αἰὲν ἀπαρχαὶ πέμπονται. Callimaque. |
| 0357 | footnotes[(a)].text | Δέκατω ἐκείνων τῷ Θεῷ μάλλον ὡς πρόσοδον ἐξέπεμπεν. Diodore 20. | Δεκάτην ἀπέστελλον τῷ Θεῷ πάντων ὡς πρόσοδον πίπτουσαν. Diodore de Sicile, livre 20. |
| 0357 | footnotes[(b)].text | Justin 18:7. | Justin, livre 18, chapitre 7. |
| 0357 | footnotes[(c)].text | Quinte-Curce 4:2. | Quinte-Curce, livre 4, chapitre 2. |
| 0357 | footnotes[(d)].text | Excerpta de Polybe, légation 114. | Extraits de Polybe, légation 114. |
| 0357 | footnotes[(e)].text | Dionys. Halic. 1. Δέκατω ἐπέμψατε Φοίβῳ. | Denys d’Halicarnasse, colonne 1. Δεκάτην ἀπέμψατε Φοίβῳ. |
| 0357 | footnotes[(f)].text | Cassius, dans Victor, De origine gentis Romanæ. | Cassius, cité par Victor, De l’origine du peuple romain. |
| 0357 | footnotes[(g)].text | Macrobe, Saturnales 3. | Macrobe, Saturnales, livre 3. |
| 0357 | footnotes[(i)].text | Digest. 1, tite 12. de pollicit. § 1. leg. 2. | Digeste, livre 1, titre 12, Des promesses, § 1, loi 2. |

## 5d2301c80 Update Greek and Hebrew tags and clear checked reference flags

77 fields.

| page | field | before | after |
|---|---|---|---|
| 0050 | footnotes[(d)].tags[5] | abbrev |  |
| 0058 | footnotes[(a)].tags[2] | old-ref |  |
| 0071 | footnotes[(a)].tags[3] | abbrev |  |
| 0072 | footnotes[(e)].tags[0] | hebrew |  |
| 0079 | footnotes[(a)].tags[3] | abbrev |  |
| 0088 | footnotes[(b)].tags[3] | abbrev |  |
| 0097 | footnotes[(d)].tags[2] | abbrev |  |
| 0103 | footnotes[(b)].tags[0] | verse | hebrew |
| 0103 | footnotes[(b)].tags[1] |  | verse |
| 0105 | footnotes[(a)].tags[3] | abbrev |  |
| 0109 | footnotes[(b)].tags[1] | latin | greek |
| 0109 | footnotes[(b)].tags[2] |  | latin |
| 0121 | footnotes[(c)].tags[4] | abbrev |  |
| 0138 | footnotes[(a)].tags[1] | versions | greek |
| 0138 | footnotes[(a)].tags[2] | latin | versions |
| 0138 | footnotes[(a)].tags[3] |  | latin |
| 0139 | footnotes[(b)].tags[1] | versions | greek |
| 0139 | footnotes[(b)].tags[2] |  | versions |
| 0139 | footnotes[(e)].tags[1] | versions | greek |
| 0139 | footnotes[(e)].tags[2] |  | versions |
| 0159 | footnotes[(a)].tags[0] | verse | greek |
| 0159 | footnotes[(a)].tags[1] | fathers | verse |
| 0159 | footnotes[(a)].tags[2] | versions | fathers |
| 0159 | footnotes[(a)].tags[3] |  | versions |
| 0159 | footnotes[(b)].tags[0] | versions | greek |
| 0159 | footnotes[(b)].tags[1] | latin | versions |
| 0159 | footnotes[(b)].tags[2] |  | latin |
| 0165 | footnotes[(c)].tags[1] |  | greek |
| 0167 | footnotes[(b)].tags[2] | old-ref |  |
| 0173 | footnotes[(e)].tags[3] | abbrev |  |
| 0174 | footnotes[(a)].tags[3] | abbrev |  |
| 0174 | footnotes[(c)].tags[0] | rabbis | greek |
| 0174 | footnotes[(c)].tags[1] | classical | rabbis |
| 0174 | footnotes[(c)].tags[2] |  | classical |
| 0178 | footnotes[(a)].tags[1] | versions | greek |
| 0178 | footnotes[(a)].tags[2] | latin | versions |
| 0178 | footnotes[(a)].tags[3] |  | latin |
| 0207 | footnotes[(a)].tags[2] | abbrev |  |
| 0217 | footnotes[(c)].tags[2] | abbrev |  |
| 0221 | footnotes[(a)].tags[6] | abbrev |  |
| 0227 | footnotes[(a)].tags[3] | abbrev |  |
| 0230 | footnotes[(b)].tags[3] | abbrev |  |
| 0251 | footnotes[(e)].tags[3] | abbrev |  |
| 0254 | footnotes[(d)].tags[1] | abbrev |  |
| 0262 | footnotes[(d)].tags[3] | bad-ref |  |
| 0263 | footnotes[(b)].tags[0] | versions | greek |
| 0263 | footnotes[(b)].tags[1] |  | versions |
| 0264 | footnotes[(a)].tags[0] | classical | greek |
| 0264 | footnotes[(a)].tags[1] | latin | classical |
| 0264 | footnotes[(a)].tags[2] | uncertain | latin |
| 0268 | footnotes[(b)].tags[0] | latin | greek |
| 0268 | footnotes[(b)].tags[1] |  | latin |
| 0275 | footnotes[(a)].tags[3] | abbrev |  |
| 0276 | footnotes[(a)].tags[1] | abbrev |  |
| 0277 | footnotes[(c)].tags[0] | uncertain | hebrew |
| 0277 | footnotes[(d)].tags[0] | versions | greek |
| 0277 | footnotes[(d)].tags[1] | uncertain | versions |
| 0279 | footnotes[(c)].tags[2] | abbrev |  |
| 0288 | footnotes[(b)].tags[3] | abbrev |  |
| 0323 | footnotes[(a)].tags[1] | uncertain |  |
| 0324 | footnotes[(a)].tags[0] | greek | hebrew |
| 0324 | footnotes[(a)].tags[1] | versions | greek |
| 0324 | footnotes[(a)].tags[2] | latin | versions |
| 0324 | footnotes[(a)].tags[3] | uncertain | latin |
| 0332 | footnotes[(c)].tags[0] | commentators | greek |
| 0332 | footnotes[(c)].tags[1] | latin | commentators |
| 0332 | footnotes[(c)].tags[2] |  | latin |
| 0332 | footnotes[(d)].tags[0] | greek | classical |
| 0332 | footnotes[(d)].tags[1] | classical | commentators |
| 0332 | footnotes[(d)].tags[2] | commentators | title |
| 0332 | footnotes[(d)].tags[3] | title |  |
| 0335 | footnotes[(c)].tags[0] | hebrew | greek |
| 0335 | footnotes[(c)].tags[1] | greek |  |
| 0339 | footnotes[(g)].tags[0] | classical | greek |
| 0339 | footnotes[(g)].tags[1] |  | classical |
| 0343 | footnotes[(c)].tags[0] | greek | hebrew |
| 0343 | footnotes[(c)].tags[1] |  | greek |

## e80631b18 Recover omitted phrases in the offerings and check terms, tense and italic type against the scans

21 fields.

| page | field | before | after |
|---|---|---|---|
| 0050 | commentary[2].french_commentary | …gnibus æther, Ut sonet accensis spica cibissa facis._ | …gnibus æther, Ut sonet accensis spica cilissa facis._ |
| 0056 | commentary[2].latin_quote | OFFERENT TOTAM PINGUEDINEM QUÆ OPERIT VENTREM, ATQUE UN… | OFFERENT TOTAM CAUDAM CUM RENIBUS, ET PINGUEDINEM QUÆ OPERIT VENTREM, ATQUE UN… |
| 0056 | footnotes[(d)].text | …us illud ovium, quod pinguem et ponderosum caudam trahit, quæ modo trium aut quatuor, modo etiam octo aut decem librarum est. Quin imo in eam aliquamdo magnitudinem accrescit, ut duas rotul… | …us illud ovium, quod pinguem et ponderosam caudam trahit, quæ modo trium aut quatuor, modo etiam octo aut decem librarum est. Quin imo in eam aliquando magnitudinem accrescit, ut duas rotul… |
| 0070 | commentary[1].french_commentary | …s Septante l'ont aussi pris d'un simple serment. Junius ne l'entend ni de celui qui jure, ni de celui qui ne veut pas répondre en Jugement, parce que ces crimes ne peuvent pas passer pour des péchés d'ignorance, dont Moïse parle ici, de même qu'au Chapitre précédent ; et de plus, parce qu'il parle ci-après, verset 4, du serment téméraire, et au chapitre 6:2-4 du … | …s Septante l'ont aussi pris d'un simple jurement. Junius ne l'entend ni de celui qui jure, ni de celui qui ne veut pas répondre en Jugement, parce que ces crimes ne peuvent pas passer pour des péchés d'ignorance, dont Moïse parle ici, de même qu'au Chapitre précédent ; et de plus, parce qu'il parle ci-après, verset 4, du jurement téméraire, et au chapitre 6:2-4 du … |
| 0071 | verses[3].french | Et s'il a touché quelque chose de souillé, d'un homme qui ne soit pas pur, selon … | Et s'il a touché quelque chose _de souillé_, d'un homme qui ne soit pas pur, selon … |
| 0073 | commentary[1].french_commentary | …er ad bene faciendum_, peut marquer les serments que l'on exprime en termes favorab… | …er ad bene faciendum_, peut marquer les jurements que l'on exprime en termes favorab… |
| 0075 | footnotes[(c)].text | כי תמעל מעל יחטאה בשגגה מקדשי יהוה | כי תמעל מעל וחטאה בשגגה מקדשי יהוה |
| 0083 | commentary[2].french_commentary | …par rapport au devoir de ceux qui les amenaient pour être sacrifiés. | …par rapport au devoir de ceux qui les amènent pour être sacrifiés. |
| 0087 | footnotes[(e)].text | Ἐν τῇ ἡμέρᾳ ᾗ ἂν χρίσῃ αὐτόν. | Ἐν τῇ ἡμέρᾳ ᾗ ἂν χρίσεις αὐτόν. |
| 0088 | footnotes[(b)].text | …ila. Ζεστήν. Fervidam. Symmaque. Πεπλατυσμένην. Dilatatam. | …ila. Ζεστήν. Fervidam. Symmaque. Πεπλατυμένην. Dilatatam. |
| 0097 | footnotes[(d)].text | Les Septante. Μίασμα ἐστί. Théodotion. Φιγγοὺλ ἔσται. | Les Septante. Μίασμα ἐστί. Théodotion. Φεγγὼλ ἔσται. |
| 0102 | verses[3].french | Et assemblez tout le peup'e à l'entrée du Tabernacle. | Et assemblez tout le peuple à l'entrée du Tabernacle. |
| 0102 | verses[38].french | …is_ à Moïse sur la montagne de Sinaï, losrqu'il ordonna aux enfants d'Israël d'off… | …is_ à Moïse sur la montagne de Sinaï, lorsqu'il ordonna aux enfants d'Israël d'off… |
| 0109 | commentary[1].french_translation | Vous ne sortirez point du parvis de Tabernacle pendant sept jours. | Vous ne sortirez point du parvis du Tabernacle pendant sept jours. |
| 0110 | commentary[3].french_commentary | … fit lui-même la fonction de Prêtre consacrateur. Dans la suite, après la mort de… | … fit lui-même la fonction de Prêtre consécrateur. Dans la suite, après la mort de… |
| 0113 | commentary[2].french_commentary | … avec les mêmes cérémonies qu'il avait offert pour lui-même, et il en mit les pa… | … avec les mêmes cérémonies qu'il avait observées dans celui qu'il avait offert pour lui-même, et il en mit les pa… |
| 0119 | commentary[2].french_translation | Le feu qui vient du Seigneur, les dévora. | Le feu qui vint du Seigneur, les dévora. |
| 0120 | commentary[2].french_commentary | …'on lui vint annoncer que sa famille était en deuil pour la mort de son fils, il … | …'on lui vint annoncer que sa famille étant en deuil pour la mort de son fils, il … |
| 0121 | verses[4].french | Et Moïse ayant appelé, Misaël et Élisaphan, fils d'Oziel, qui … | Et Moïse ayant appelé Misaël et Élisaphan, fils d'Oziel, qui … |
| 0132 | commentary[1].french_commentary | thaginois descendants des Phéniciens, étaient dans des senti… | thaginois descendus des Phéniciens, étaient dans des senti… |
| 0142 | commentary[2].french_commentary | Voyez le verset 20. | _Voyez le verset_ 20. |

## 25e290d66 Levitique: uniform names; correct five Greek notes in the last pages

68 fields.

| page | field | before | after |
|---|---|---|---|
| 0037 | commentary[1].french_commentary | …ens, les Grecs, les Romains, les Cypriots, les Gaulois, les Perses ne différaien… | …ens, les Grecs, les Romains, les Cypriotes, les Gaulois, les Perses ne différaien… |
| 0039 | commentary[2].french_commentary | Le Caldéen, les Septante, et plusieurs Nouve… | Le Chaldéen, les Septante, et plusieurs Nouve… |
| 0039 | commentary[3].french_commentary | Ni l'Hébreu, ni le Caldéen, ni les Septante, ni les autres V… | Ni l'Hébreu, ni le Chaldéen, ni les Septante, ni les autres V… |
| 0041 | commentary[2].french_commentary | …ujours construit de la même manière. Onkélos se sert du même terme. | …ujours construit de la même manière. Onkelos se sert du même terme. |
| 0041 | commentary[3].french_commentary | Le Caldéen, le Syrien, et la Version Samarit… | Le Chaldéen, le Syrien, et la Version Samarit… |
| 0045 | commentary[2].french_commentary | … vient d'une racine, qui en Hébreu, en Caldéen et en Syriaque signifie, _se cach… | … vient d'une racine, qui en Hébreu, en Chaldéen et en Syriaque signifie, _se cach… |
| 0050 | commentary[2].french_commentary | …, et séparé de l'épi. Le Paraphraste Onkélos traduit ainsi : _Des épis verts gril… | …, et séparé de l'épi. Le Paraphraste Onkelos traduit ainsi : _Des épis verts gril… |
| 0051 | commentary[1].french_commentary | …, et séparé de l'épi. Les Paraphrastes Caldéens semblent l'entendre comme la Vul… | …, et séparé de l'épi. Les Paraphrastes Chaldéens semblent l'entendre comme la Vul… |
| 0052 | footnotes[(c)].text | … C'est apparemment dans ce sens que le Caldéen traduit, l'hostie des sanctifiés. | … C'est apparemment dans ce sens que le Chaldéen traduit, l'hostie des sanctifiés. |
| 0059 | commentary[1].french_commentary | …n a faite. Nous aimons mieux dire avec Menochius, que Moïse parlant ici sans dist… | …n a faite. Nous aimons mieux dire avec Ménochius, que Moïse parlant ici sans dist… |
| 0076 | commentary[2].french_commentary | … moins le nombre de deux. Radulphus, Hésichius et Hugues le Cardinal assurent que… | … moins le nombre de deux. Radulphus, Hésychius et Hugues le Cardinal assurent que… |
| 0078 | commentary[1].french_commentary | …_ ^{(b)} C'est ainsi que l'ont pris le Caldéen et la Vulgate. Mais le Syrien et … | …_ ^{(b)} C'est ainsi que l'ont pris le Chaldéen et la Vulgate. Mais le Syrien et … |
| 0078 | commentary[2].french_commentary | …éché, un péché contre le Seigneur._ Le Caldéen : _Cette hostie est pour le péché… | …éché, un péché contre le Seigneur._ Le Chaldéen : _Cette hostie est pour le péché… |
| 0082 | commentary[2].french_commentary | …, en forme d'intérêt. Les Septante, le Caldéen et l'Hébreu portent qu'il faisait… | …, en forme d'intérêt. Les Septante, le Chaldéen et l'Hébreu portent qu'il faisait… |
| 0084 | commentary[1].french_commentary | …ent observé dans le désert. Le Rabbin Maimonide assure que dans le Temple de Jéru… | …ent observé dans le désert. Le Rabbin Maïmonide assure que dans le Temple de Jéru… |
| 0092 | commentary[1].french_commentary | …_, n'est pas dans l'Hébreu, ni dans le Caldéen, ni dans les Septante, et ne fait… | …_, n'est pas dans l'Hébreu, ni dans le Chaldéen, ni dans les Septante, et ne fait… |
| 0094 | footnotes[(b)].text | Περὶ αἰνέσεως. Ainsi Oléaster. | Περὶ αἰνέσεως. Ainsi Oleaster. |
| 0095 | commentary[2].french_commentary | …âces. C'est le sentiment de Tostat, de Menochius, de Bonfrerius, et de quelques a… | …âces. C'est le sentiment de Tostat, de Ménochius, de Bonfrerius, et de quelques a… |
| 0097 | commentary[1].french_commentary | …{(a)} qui sont traduits diversement. Onkélos :^{(b)} _C'est une chose à jeter_. A… | …{(a)} qui sont traduits diversement. Onkelos :^{(b)} _C'est une chose à jeter_. A… |
| 0097 | commentary[3].french_commentary | …dessein, par quelque chose d'impur. Le Caldéen et les Septante marquent cette re… | …dessein, par quelque chose d'impur. Le Chaldéen et les Septante marquent cette re… |
| 0098 | commentary[3].french_commentary | … des victimes immolées. Grotius après Maimonide, ne donne point d'autre raison de… | … des victimes immolées. Grotius après Maïmonide, ne donne point d'autre raison de… |
| 0103 | commentary[1].french_commentary | …ait ceint que de l'éphod. L'Hébreu, le Caldéen et les Septante sont un peu plus … | …ait ceint que de l'éphod. L'Hébreu, le Chaldéen et les Septante sont un peu plus … |
| 0104 | commentary[3].french_commentary | …ecravit_. L'Hébreu, les Septante et le Caldéen mettent simplement qu'on les revê… | …ecravit_. L'Hébreu, les Septante et le Chaldéen mettent simplement qu'on les revê… |
| 0106 | commentary[3].french_commentary | …lon les Rabbins ; ou le haut, selon le Caldéen. ^{(d)} | …lon les Rabbins ; ou le haut, selon le Chaldéen. ^{(d)} |
| 0108 | commentary[4].french_commentary | L'Hébreu ^{(c)} et le Caldéen : _Comme je l'ai ordonné._ Les Se… | L'Hébreu ^{(c)} et le Chaldéen : _Comme je l'ai ordonné._ Les Se… |
| 0109 | commentary[4].french_commentary | L'Hébreu, ^{(b)} le Caldéen et les Septante : Vous demeurerez… | L'Hébreu, ^{(b)} le Chaldéen et les Septante : Vous demeurerez… |
| 0110 | commentary[2].french_commentary | …erver les ordonnances du Seigneur._ Le Caldéen : _Vous garderez les ordonnances … | …erver les ordonnances du Seigneur._ Le Chaldéen : _Vous garderez les ordonnances … |
| 0139 | commentary[3].french_commentary | …es, et ce qu'ont entendu la Vulgate, Onkélos et les Septante sous le terme _herod… | …es, et ce qu'ont entendu la Vulgate, Onkelos et les Septante sous le terme _herod… |
| 0139 | commentary[4].french_commentary | …pèce de milan qui s'irrite aisément. Onkélos l'explique du _coq de bois_ ; le Syr… | …pèce de milan qui s'irrite aisément. Onkelos l'explique du _coq de bois_ ; le Syr… |
| 0143 | commentary[2].french_commentary | L'Hébreu,^{(b)} Onkélos, Jonathan, le Syriaque et quelques a… | L'Hébreu,^{(b)} Onkelos, Jonathan, le Syriaque et quelques a… |
| 0153 | commentary[2].french_commentary | …ang impur_. Saint Augustin ^{(b)} et Hésichius reconnaissent cette variété ; et O… | …ang impur_. Saint Augustin ^{(b)} et Hésychius reconnaissent cette variété ; et O… |
| 0158 | footnotes[(a)].text | …ne plaie qu'on referme. Nahum 3:19. En Caldéen il signifie, faire des rides. | …ne plaie qu'on referme. Nahum 3:19. En Chaldéen il signifie, faire des rides. |
| 0165 | commentary[2].french_commentary | L'Hébreu, ^{(b)} le Caldéen, le Samaritain, le Syriaque et l'… | L'Hébreu, ^{(b)} le Chaldéen, le Samaritain, le Syriaque et l'… |
| 0168 | commentary[2].french_commentary | …dus, immundus_. Selon l'explication du Caldéen : _Il criera : Je suis impur, je … | …dus, immundus_. Selon l'explication du Chaldéen : _Il criera : Je suis impur, je … |
| 0170 | commentary[2].french_commentary | …res, _une lèpre qui se renouvelle_ ; Onkélos, _une lèpre rongeâtre_ ; Jonathan, _… | …res, _une lèpre qui se renouvelle_ ; Onkelos, _une lèpre rongeâtre_ ; Jonathan, _… |
| 0170 | commentary[4].french_commentary | …, dans la chaîne, ou dans la trame_. Onkélos : Le vêtement est rongé dans le vieu… | …, dans la chaîne, ou dans la trame_. Onkelos : Le vêtement est rongé dans le vieu… |
| 0171 | commentary[3].french_commentary | …, qui revient, qui est enracinée_ ; le Caldéen, _qui s'augmente._ Sur tout ce Ch… | …, qui revient, qui est enracinée_ ; le Chaldéen, _qui s'augmente._ Sur tout ce Ch… |
| 0174 | commentary[1].french_commentary | …é, et de pouvoir faire les aspersions. Menochius et Bonfrerius soutiennent qu'il … | …é, et de pouvoir faire les aspersions. Ménochius et Bonfrerius soutiennent qu'il … |
| 0178 | commentary[3].french_commentary | Le Caldéen : Sur le haut de l'oreille. D'aut… | Le Chaldéen : Sur le haut de l'oreille. D'aut… |
| 0187 | commentary[3].french_commentary | L'Hébreu, le Caldéen et les Septante : L'homme et la f… | L'Hébreu, le Chaldéen et les Septante : L'homme et la f… |
| 0201 | commentary[1].french_commentary | … mort, s'il manque à cette cérémonie. Maimonide dit que du temps du second Temple, il s'éleva un Hérésiarque, Chef des Saducéens, qui enseignait que le Grand-Prê… | … mort, s'il manque à cette cérémonie. Maïmonide dit que du temps du second Temple, il s'éleva un Hérésiarque, Chef des Sadducéens, qui enseignait que le Grand-Prê… |
| 0208 | commentary[1].french_commentary | …nt pardon à ceux qu'ils ont offensés. Maimonides ^{(c)} dit que cette Fête de l'Expiatio… | …nt pardon à ceux qu'ils ont offensés. Maïmonide ^{(c)} dit que cette Fête de l'Expiatio… |
| 0218 | commentary[2].french_commentary | … ces sortes de viandes. Voici comme Phocilide ^{(b)} s'exprime sur cela : _Ne man… | … ces sortes de viandes. Voici comme Phocylide ^{(b)} s'exprime sur cela : _Ne man… |
| 0227 | commentary[2].french_commentary | …le sentiment des Juifs Caraïtes, des Saducéens, et de quelques Interprètes ; ent… | …le sentiment des Juifs Caraïtes, des Sadducéens, et de quelques Interprètes ; ent… |
| 0240 | commentary[2].french_commentary | …oir altérées, mêlées, ou corrompues. Cajétan traduit : Ne soyez point un espion, … | …oir altérées, mêlées, ou corrompues. Cajetan traduit : Ne soyez point un espion, … |
| 0250 | commentary[2].french_commentary | …e sale, et les cheveux coupés en rond. Hesichius dit que les Phasélites portaient l… | …e sale, et les cheveux coupés en rond. Hésychius dit que les Phasélites portaient l… |
| 0253 | commentary[1].french_commentary | …lieres genas ne radunto._^{(g)} Épiménidés modéra la trop grande cruauté qui se p… | …lieres genas ne radunto._^{(g)} Épiménides modéra la trop grande cruauté qui se p… |
| 0254 | footnotes[(d)].text | 3 Macchabées. Ἀπογραφομένους χαράσσεσθαι καὶ δ… | 3 Machabées. Ἀπογραφομένους χαράσσεσθαι καὶ δ… |
| 0260 | commentary[5].french_commentary | …Septante :^{(b)} _Il sera coupable._ Onkélos : _Il est coupable de mort._ D'autre… | …Septante :^{(b)} _Il sera coupable._ Onkelos : _Il est coupable de mort._ D'autre… |
| 0264 | commentary[3].french_commentary | …une chose honteuse et ignominieuse_. Onkélos, par : _ignominie_ ; et Jonathan, pa… | …une chose honteuse et ignominieuse_. Onkelos, par : _ignominie_ ; et Jonathan, pa… |
| 0268 | commentary[1].french_commentary | …rères le portent dans les faubourgs de Jerapolis ; et l'ayant laissé là, ils ne r… | …rères le portent dans les faubourgs de Jérapolis ; et l'ayant laissé là, ils ne r… |
| 0276 | commentary[2].french_commentary | …nt. Mais Joseph,^{(c)} Philon,^{(d)} Onkélos, les Rabbins, et la Vulgate, l'entendent du seul grand-Prêtre, auquel la loi défend d'épouser une veuve ; ce qu'il ne défend pas aux simples Prêtres.^{(e)} Pour ceux-ci, il leur était interdit, comme au grand-Prêtre, de prendre une femme répudiée, une femme débauchée, une femme corrompue. Ceux qui veulent que ce passage regarde tous les Prêtres, croient qu'il leur était défendu d'épouser toute autre veuve que celle d'un Prêtre : ce qui est conforme à ce que dit Ézéchiel :^{(f)} _Viduam, et repudiatam non accipient uxores, sed virgines de semine domûs Israël accipient ; sed et viduam quæ fuerit vidua à Sacerdote, accipient._ Et c'est le sens que lui donnent Onkélos, et les Rabbins Jarchi et Kimchi. Ce… | …nt. Mais Joseph,^{(c)} Philon,^{(d)} Onkelos, les Rabbins, et la Vulgate, l'entendent du seul grand-Prêtre, auquel la loi défend d'épouser une veuve ; ce qu'il ne défend pas aux simples Prêtres.^{(e)} Pour ceux-ci, il leur était interdit, comme au grand-Prêtre, de prendre une femme répudiée, une femme débauchée, une femme corrompue. Ceux qui veulent que ce passage regarde tous les Prêtres, croient qu'il leur était défendu d'épouser toute autre veuve que celle d'un Prêtre : ce qui est conforme à ce que dit Ézéchiel :^{(f)} _Viduam, et repudiatam non accipient uxores, sed virgines de semine domûs Israël accipient ; sed et viduam quæ fuerit vidua à Sacerdote, accipient._ Et c'est le sens que lui donnent Onkelos, et les Rabbins Jarchi et Kimchi. Ce… |
| 0279 | commentary[4].french_commentary | …Septante : _Unum habens testiculum._ Onkélos : _Contritus testiculis._ | …Septante : _Unum habens testiculum._ Onkelos : _Contritus testiculis._ |
| 0287 | commentary[1].french_commentary | …_Charuz_, est expliqué différemment. Onkélos^{(b)} et Vatable : _concisum_ ; _s'i… | …_Charuz_, est expliqué différemment. Onkelos^{(b)} et Vatable : _concisum_ ; _s'i… |
| 0287 | commentary[3].french_commentary | …ux, est ou trop long, ou trop court. Onkélos : _superfluus aut diminutus_. Jonath… | …ux, est ou trop long, ou trop court. Onkelos : _superfluus aut diminutus_. Jonath… |
| 0295 | commentary[4].french_commentary | …le second jour de l'octave de Pâque. Onkélos :^{(e)} _Le lendemain du bon jour._ … | …le second jour de l'octave de Pâque. Onkelos :^{(e)} _Le lendemain du bon jour._ … |
| 0303 | commentary[2].french_commentary | …bre : _Fructus arboris pulcherrimæ._ Onkélos, Jonathan, le Targum de Jérusalem, l… | …bre : _Fructus arboris pulcherrimæ._ Onkelos, Jonathan, le Targum de Jérusalem, l… |
| 0315 | commentary[3].french_commentary | …azar_ signifie, séparer, sanctifier. Onkélos traduit : _Les raisins que vous avez… | …azar_ signifie, séparer, sanctifier. Onkelos traduit : _Les raisins que vous avez… |
| 0317 | commentary[1].french_commentary | …nt Grégoire le Grand,^{(e)} saint Isidor,^{(f)} un très grand nombre de Commenta… | …nt Grégoire le Grand,^{(e)} saint Isidore,^{(f)} un très grand nombre de Commenta… |
| 0320 | commentary[2].french_commentary | L'Hébreu, les Septante, et Onkélos : _Parce que c'est le Jubilé ; vous … | L'Hébreu, les Septante, et Onkelos : _Parce que c'est le Jubilé ; vous … |
| 0328 | commentary[1].french_commentary | Onkélos : _Ne le traitez point avec dureté._… | Onkelos : _Ne le traitez point avec dureté._… |
| 0331 | commentary[3].french_commentary | Onkélos traduit : _de pierre d'adoration_. L… | Onkelos traduit : _de pierre d'adoration_. L… |
| 0332 | footnotes[(c)].text | …correction des temps, livre 5. Ἱερὸν Ἑρμῇ με παραστείχοντες ἔχευαν ἄνθρωποι λίθιν… | …correction des temps, livre 5. Ἱερὸν Ἑρμείῃ με παραστείχοντες ἔχευαν ἄνθρωποι λίθιν… |
| 0335 | footnotes[(c)].text | …rète grec. Ἐπισκέψομαι ὑμᾶς σπουδῇ τὴν ἀπομοφθορίαν, καὶ τὸν συμφρυγμὸν συντελοῦντ… | …rète grec. Ἐπισκέψομαι ὑμᾶς σπουδῇ τὴν ἀνεμοφθορίαν, καὶ τὸν συμφρυγμὸν συντελοῦντ… |
| 0345 | footnotes[(a)].text | …כך נפשות ליהוה Aquila, Théodotion. Θαυματώσῃ. Admirabile fecerit. Symmaque. Sepa… | …כך נפשות ליהוה Aquila, Théodotion. Θαυμαστώσῃ. Admirabile fecerit. Symmaque. Sepa… |
| 0353 | commentary[2].french_commentary | …_, pour avoir soin de les recueillir. Maimonides^{(g)} assure que depuis la seconde dédi… | …_, pour avoir soin de les recueillir. Maïmonide^{(g)} assure que depuis la seconde dédi… |
| 0357 | footnotes[(a)].text | Δεκάτην ἀπέστελλον τῷ Θεῷ πάντων ὡς πρόσοδον πίπτουσαν. Diodore de Sicile, livre 20. | Δεκάτην ἀποστέλλειν τῷ Θεῷ πάντων εἰς πρόσοδον πιπτόντων. Diodore de Sicile, livre 20. |
| 0357 | footnotes[(e)].text | …enys d’Halicarnasse, colonne 1. Δεκάτην ἀπέμψατε Φοίβῳ. | …enys d’Halicarnasse, colonne 1. Δεκάτην ἐκπέμψατε Φοίβῳ. |

## 6de54748c Levitique: check changed references against the scans and the Vulgate

5 fields.

| page | field | before | after |
|---|---|---|---|
| 0229 | footnotes[(a)].text | … la paix, livre 2, chapitre 5, article 12. | … la paix, livre 2, chapitre 5, article 13. |
| 0246 | footnotes[(a)].text | …15-16, 19-20 ; 31:3, 8 ; Ecclésiaste 12:1, 5-6 etc. | …15-16, 19-20 ; 31:3, 8 ; Ecclésiaste 12:3, 5-6 etc. |
| 0284 | footnotes[(b)].text | Nombres 5:6. | Nombres 15:5. |
| 0288 | footnotes[(d)].text | …de Bâle, sur le titre Chagiga, chapitre 1 ; Moïse Mikolzi, Précepte négatif 120 ;… | …de Bâle, sur le titre Chagiga, chapitre 2 ; Moïse Mikolzi, Précepte négatif 120 ;… |
| 0341 | footnotes[(c)].text | Voyez Lévitique 1:4 ; 22:19, 27. | Voyez Lévitique 1:4 ; 22:20, 27. |

## f4d92aa12 Levitique: restore eight dropped phrases and correct wording against the scans

19 fields.

| page | field | before | after |
|---|---|---|---|
| 0062 | verses[4].french | …, en la présence du Seigneur, il mettra la main sur la tête _de la victime_, et l… | …, en la présence du Seigneur, il mettra sa main sur la tête _de la victime_, et l… |
| 0212 | commentary[1].french_commentary | …comme s'il avait commis un meurtre : il sera exterminé du milieu de son peuple._… | …comme s'il avait commis un meurtre : il a répandu le sang, et il sera exterminé du milieu de son peuple._… |
| 0221 | commentary[1].french_commentary | …ue parle Justinien dans le Droit Romain. Lois, est insinuée dans les premiers ver… | …ue parle Justinien dans le Droit Romain. La raison qui a porté à faire ces Lois, est insinuée dans les premiers ver… |
| 0228 | commentary[2].french_commentary | … de la femme ; 17°. la mère de la mère de la mère de la femme ; 18°. la mère de la mère du père de la femme ; 19°. et la mère du pèr… | … de la femme ; 17°. la mère de la mère du père de la femme ; 18°. la mère de la mère de la mère de la femme ; 19°. et la mère du pèr… |
| 0253 | commentary[1].french_commentary | …s Juifs. Ces derniers se sont toujours parmis, dans le deuil, ce qui était en usa… | …s Juifs. Ces derniers se sont toujours permis, dans le deuil, ce qui était en usa… |
| 0260 | commentary[2].french_commentary | …n, et les Septante : _Parce que je suis le Seigneur, etc._ | …n, et les Septante : _Parce que je suis saint, moi qui suis le Seigneur, etc._ |
| 0262 | commentary[1].french_commentary | …tre elle dans les formes. Et ceux qui amenèrent au Sauveur une femme surprise en adu… | …tre elle dans les formes. Et ceux qui amènent au Sauveur une femme surprise en adu… |
| 0270 | commentary[2].french_commentary | …une certaine manière, et en l'honneur _de mort_, c'est-à-dire, en l'honneur d'Ado… | …une certaine manière, et en l'honneur _du mort_, c'est-à-dire, en l'honneur d'Ado… |
| 0277 | commentary[5].french_translation | …nez ou trop petit, ou trop grand, ou tordu. | …nez ou trop petit, ou trop grand, ou tortu. |
| 0279 | commentary[5].french_commentary | … Saint du Parvis. Les Athéniens choisissaient pour Roi des cérémonies, des hommes … | … Saint du Parvis. Les Athéniens choisissent pour Roi des cérémonies, des hommes … |
| 0293 | commentary[2].french_commentary | …vec trois familles, dans trois champs différents. On mettait les épis et le reste dans … | …vec trois familles, dans trois champs divers. On mettait les épis et le reste dans … |
| 0297 | commentary[1].french_commentary | …arrassé tous les Interprètes. Le nom de _cinquantième jour_, parce que cette fête… | …arrassé tous les Interprètes. Le nom de Pentecôte signifie en Grec, _Le cinquantième jour_, parce que cette fête… |
| 0300 | commentary[1].french_commentary | …mençait. Ce soir-là les Juifs se souhaitaient l'un à l'autre une bonne année ; ils… | …mençait. Ce soir-là les Juifs se souhaitent l'un à l'autre une bonne année ; ils… |
| 0323 | commentary[1].french_commentary | …cette année, vous la traiterez comme un manœuvre, que l'on récompense à la fin d… | …cette année, vous la traiterez comme un esclave à qui l'on donne la liberté ; ou comme un manœuvre, que l'on récompense à la fin d… |
| 0323 | commentary[2].french_commentary | L'Hébreu à la lettre : _La terre est vendue, et il rendra le surp… | L'Hébreu à la lettre : _Il supputera les années depuis que la terre est vendue, et il rendra le surp… |
| 0330 | verses[1].french | …gerez point dans votre terre, de pierre élevée et remarquable, pour l'adorer : car je … | …gerez point dans votre terre, de pierre _élevée_ et remarquable, pour l'adorer : car je … |
| 0338 | commentary[2].french_commentary | … votre froment, tandis qu'il est encore sur le pied. Ou : J'ôterai à votre pain … | … votre froment, tandis qu'il est encore en herbe, ou tandis qu'il est encore sur le pied. Ou : J'ôterai à votre pain … |
| 0338 | commentary[5].french_commentary | … Si vous voulez vous raidir contre moi, si venir à ma rencontre, je vous renverser… | … Si vous voulez vous raidir contre moi, et venir à ma rencontre, je vous renverser… |
| 0339 | commentary[3].french_commentary | …hariots du soleil, dont il est parlé au 4 Rois 23:11, où il est dit que Josias br… | …hariots du soleil, dont il est parlé au quatrième Livre des Rois 23:11, où il est dit que Josias br… |

## ca3549269 Levitique: second look at doubtful notes on pages 242 to 328

7 fields.

| page | field | before | after |
|---|---|---|---|
| 0250 | footnotes[(f)].text | Αὐχμάλεοι κορυφὰς τροχοκούραδι. Cité par Josèphe, Contre Apion. | Αὐχμαλέοι κορυφὰς τροχοκουράδες. Cité par Josèphe, Contre Apion. |
| 0251 | footnotes[(c)].text | Κρόνιον ἀνάθημα. | Κρονικὸν ἀνάθεμα. |
| 0256 | footnotes[(g)].text | Πρὸς τοὺς θελητὰς, καὶ πρὸς τοὺς γνώτας. De même en Lévitique 20:6. | Πρὸς τοὺς θελητὰς, καὶ πρὸς τοὺς γνώστας. De même en Lévitique 20:6. |
| 0264 | footnotes[(a)].text | … 2, chapitre 46. Ἐγένετο δὲ ἐν τῷ νομῷ τῷ ἐπ' ἐμοῦ τοῦτο τὸ τέρας. Γυναικὶ τράγος ἐμίσγετο ἀναφανδόν. Τοῦτο δὲ ἐς ἐπίδειξιν ἀνθρώπων ἀπίκετο. | … 2, chapitre 46. Ἐγένετο δὲ ἐν τῷ νομῷ τούτῳ ἐπ' ἐμεῦ τοῦτο τὸ τέρας. Γυναικὶ τράγος ἐμίσγετο ἀναφανδόν. Τοῦτο δὲ εἰς ἐπίδειξιν ἀνθρώπων ἀπίκετο. |
| 0268 | footnotes[(a)].text | Εἰ δὲ οἱ τῶν τῇδε ἱερεῖς, καὶ ἱεροτῦποι, καὶ ἁφῶν ἀπέχεσθαι κελεύουσιν ἑαυτοῖς τε καὶ τοῖς ἄλλοις, καὶ ἀνδρῶν ἀνοσίων καὶ ἐμμήνων, καὶ συνουσιῶν, καὶ θέας ἤδη αἰσχρᾶς καὶ πενθικῆς καὶ ἀκροάσεως πάθος ἐγειρούσης, ἐπεὶ πολλάκις φαίνεται καὶ διὰ τοὺς παρόντας ἀκαθάρτους, ὁ παραπτὰ τὸν ἱεροσκόπον. Porphyre, De l’abstinen… | Εἰ δὲ οἱ τῶν τῇδε ἱερεῖς, καὶ ἱεροσκόποι, καὶ τάφων ἀπέχεσθαι κελεύουσιν ἑαυτοῖς τε καὶ τοῖς ἄλλοις, καὶ ἀνδρῶν ἀνοσίων καὶ ἐμμήνων, καὶ συνουσιῶν, καὶ θέας ἤδη αἰσχρᾶς καὶ πενθικῆς καὶ ἀκροάσεως πάθος ἐγειρούσης, ἐπεὶ πολλάκις φαίνεται καὶ διὰ τοὺς παρόντας ἀκαθάρτους, ὃ ταράττει τὸν ἱεροσκόπον. Porphyre, De l’abstinen… |
| 0276 | footnotes[(a)].text | …πτίοις, οἱ μὲν ἱερεῖς μίαν τῶν ἄλλων ὅσαι ἂν ἑκάστῳ προαιρῆται. | …πτίοις, οἱ μὲν ἱερεῖς μίαν τῶν ἄλλων ὅσας ἂν ἕκαστος προαιρῆται. |
| 0323 | footnotes[(b)].text | Κατὰ πᾶσαν γῆν κατοχῆς ὑμῶν λύτρα δώσετε τῆς γῆς. | Κατὰ πᾶσαν γῆν κατασχέσεως ὑμῶν λύτρα δώσετε τῆς γῆς. |

## 82975c36e Levitique: second look at doubtful notes on pages 204 to 235

8 fields.

| page | field | before | after |
|---|---|---|---|
| 0204 | footnotes[(a)].text | Philon, Ambassade à Caïus. Εὐξάμενος φόραν ἀγαθῶν, εὐητηρίαν τε καὶ εἰρήνην ἅπασιν ἀνθρώποις. | Philon, Ambassade à Caïus. Εὐξόμενος φορὰν ἀγαθῶν, εὐετηρίαν τε καὶ εἰρήνην ἅπασιν ἀνθρώποις. |
| 0207 | footnotes[(a)].text | Πάντες ἐν τούτῳ ὁμολογοῦσιν οἱ θεολόγοι ὡς οὔτε ἁπτέον ἐν ταῖς ἀποτροπαίοις θυσίαις τῶν θυομένων, καθαρτοῖς τε χρηστέον : μὴ γὰρ ἴοι τις εἰς ἄστυ,… | Πάντες ἐν τούτῳ ὡμολόγησαν οἱ θεολόγοι ὡς οὔτε ἁπτέον ἐν ταῖς ἀποτροπαίοις θυσίαις τῶν θυομένων, καθαρσίοις τε χρηστέον : μὴ γὰρ ἴοι τις εἰς ἄστυ,… |
| 0217 | footnotes[(b)].text | Homère, Odyssée, χ. Ἀλλ’ ἀποχάζεο βόθρου ἄπισχε δὲ φάσγανο… | Homère, Odyssée, chant Λ. Ἀλλ’ ἀποχάζεο βόθρου ἄπισχε δὲ φάσγανο… |
| 0218 | footnotes[(b)].text | …on de Scaliger, vers 131 et 136. Μὴ κτήνεος θνητοῖο βορήν κατὰ μέτραν ἕλκας… Μηδὲ τὶ θηρόβορον δαίση κρέας ἀργίποσι δὲ λείψανα λεῖπε κυσί, θηρῶν ἀ… | …on de Scaliger, vers 131 et 136. Μὴ κτήνους θνητοῖο βορὴν κατὰ μέτρον ἕληαι… Μηδὲ τι θηρόβορον δαίσῃ κρέας, ἀργίποσι δὲ λείψανα λεῖπε κυσί, θηρῶν ἀ… |
| 0228 | footnotes[(c)].text | לצכון | לצרור |
| 0230 | footnotes[(b)].text | … ἄλλοις ἄρχουσι μὴ διδόναι τοὺς παῖδας, ἀντὶ οἴκου αὐτῶν ἀναῖρες, etc. | … ἄλλοις ἄρχουσι μὴ διδόναι τοὺς παῖδας, ὥστε εἶναι αὐτῶν οἰκέτας, etc. |
| 0233 | footnotes[(a)].text | Προσοχθιεῖ ἡ γῆ τοῖς ἐγκαθημένοις ἐπ’ αὐτῆς. | Προσώχθισεν ἡ γῆ τοῖς ἐγκαθημένοις ἐπ’ αὐτῆς. |
| 0235 | footnotes[(d)].text | Ἄθυτον, ἔσται ᾧ διχθήσεται. | Ἄθυτόν ἐστιν, οὐ δεχθήσεται. |

## d9580ef43 Levitique: settle the last doubtful Greek and Hebrew notes checked on our scans

2 fields.

| page | field | before | after |
|---|---|---|---|
| 0274 | footnotes[(b)].text | …στὸν τοῦ Θεοῦ ἐπ’ αὐτῷ. Symmaque : Ὅτι ἄδικτον ἔλαιον τοῦ χρίσματος τοῦ Θεοῦ αὐτο… | …στὸν τοῦ Θεοῦ ἐπ’ αὐτῷ. Symmaque : Ὅτι ἄθικτον ἔλαιον τοῦ χρίσματος τοῦ Θεοῦ αὐτο… |
| 0282 | footnotes[(a)].text | שמרו את משמרתי ולא שאו עליו חטא ומתו בו כי יחללהו | שמרו את משמרותי ולא שאו עליו חטא ומתו בו כי יחללהו |

## 70670c0e4 Levitique: compare the whole text with the scans and correct 50 words

48 fields.

| page | field | before | after |
|---|---|---|---|
| 0038 | commentary[1].french_commentary | …urs Exemplaires Latins lisent, _Sacerdotes_, au singulier : _Les fils du Grand Pr… | …urs Exemplaires Latins lisent, _Sacerdotis_, au singulier : _Les fils du Grand Pr… |
| 0041 | verses[17].french | …l lui rompra les ailes sans les couper, sans diviser l'hostie avec le fer ; et i… | …l lui rompra les ailes sans les couper, et sans diviser l'hostie avec le fer ; et i… |
| 0056 | commentary[1].french_commentary | …l la coupera avec sa racine, ou jusqu'à la racine. L'on a parlé ailleurs^{(c)} de… | …l la coupera avec sa racine, ou jusqu'à sa racine. L'on a parlé ailleurs^{(c)} de… |
| 0068 | verses[35].french | … après avoir prié pour celui qui offre, la faute lui sera pardonnée. | … après avoir prié pour celui qui offre, sa faute lui sera pardonnée. |
| 0090 | commentary[3].latin_quote | …R IN TABERNACULUM TESTIMONII,… NON COMEDITUR. | …R IN TABERNACULUM TESTIMONII,… NON COMEDETUR. |
| 0100 | commentary[1].french_commentary | … marqués pour cela, ci-devant, Chapitre 2 et avec les cérémonies prescrites ici, … | … marqués pour cela, ci-devant, Chapitre 3 et avec les cérémonies prescrites ici, … |
| 0103 | verses[7].french | Il revêtit le Grand-Prêtre de la tunique de fin lin ; et le ceignit ave… | Il revêtit le Grand-Prêtre de sa tunique de fin lin ; et le ceignit ave… |
| 0106 | verses[23].french | …ille droite d'Aaron, et sur le pouce de la main droite, et de son pied droit. | …ille droite d'Aaron, et sur le pouce de sa main droite, et de son pied droit. |
| 0118 | commentary[2].french_commentary | … avec quelle attention il voulait qu'on se servît dans son Tabernacle. Ceux-ci on… | … avec quelle attention il voulait qu'on le servît dans son Tabernacle. Ceux-ci on… |
| 0123 | commentary[3].latin_quote | VINUM, ET OMNE QUOD INEBRIARI POTEST, NON BIBETIS, QUANDO INTRABITIS … | VINUM, ET OMNE QUOD INEBRIARE POTEST, NON BIBETIS, QUANDO INTRABITIS … |
| 0136 | commentary[2].latin_quote | …NON DEBETIS ; AQUILAM, GRYPHUM, ET HALIÆATUM. | …NON DEBETIS ; AQUILAM, GRYPHUM, ET HALIÆETUM. |
| 0140 | commentary[5].french_commentary | L'Hébreu _salab_, ^{(f)} signifie une sauterelle, nommé… | L'Hébreu _salah_, ^{(f)} signifie une sauterelle, nommé… |
| 0147 | commentary[3].french_commentary | …duire : _Sive furnus, sive concha, seu pellubrum_, soit un four, ou un vaisseau à… | …duire : _Sive furnus, sive concha, seu pollubrum_, soit un four, ou un vaisseau à… |
| 0149 | verses[42].french | …t ce qui ayant quatre pieds, marche sur la poitrine, ni de ce qui a plusieurs pie… | …t ce qui ayant quatre pieds, marche sur sa poitrine, ni de ce qui a plusieurs pie… |
| 0153 | verses[4].french | …Sanctuaire, jusqu'à ce que les jours de la purification soient accomplis. | …Sanctuaire, jusqu'à ce que les jours de sa purification soient accomplis. |
| 0158 | commentary[2].french_commentary | … Les Septante : _Si l'endroit affecté de la lèpre est demeuré obscur comme auparavant, et qu'il n'ait… | … Les Septante : _Si l'endroit affecté demeure obscur comme auparavant, et qu'il n'ait… |
| 0159 | commentary[1].french_commentary | …)} _C'est une pustule,_ ou une excrescense. Le terme Hébreu ^{(c)} signifie quelq… | …)} _C'est une pustule,_ ou une excrescence. Le terme Hébreu ^{(c)} signifie quelq… |
| 0166 | commentary[3].latin_quote | SCIAT NON ESSE LEFRAM, SED MACULAM COLORIS CANDIDI. | SCIAT NON ESSE LEPRAM, SED MACULAM COLORIS CANDIDI. |
| 0169 | commentary[1].latin_quote | VESTIS LANEA, SIVE LINEA, QUÆ LEBRAM HABUERIT. | VESTIS LANEA, SIVE LINEA, QUÆ LEPRAM HABUERIT. |
| 0170 | commentary[4].french_commentary | Le Texte Hébreu ^{(e)} le traduit diversement. Les Septante ^{(f… | Le Texte Hébreu ^{(e)} se traduit diversement. Les Septante ^{(f… |
| 0173 | commentary[2].french_commentary | …que sa tête était du côté du manche, et la queue et ses ailes du côté opposé ; et… | …que sa tête était du côté du manche, et sa queue et ses ailes du côté opposé ; et… |
| 0202 | verses[16].french | …retés des enfants d'Israël, et des violences qu'ils ont commises contre la Loi, et … | …retés des enfants d'Israël, et des violements qu'ils ont commises contre la Loi, et … |
| 0214 | commentary[1].french_commentary | …_. On peut concilier toutes ces différentes, en disant que les faux Dieux et les … | …_. On peut concilier toutes ces différences, en disant que les faux Dieux et les … |
| 0218 | commentary[3].french_commentary | …rée par une autre bête impure : _Non eris immundum, nisi fuerit morticinum ; ideo… | …rée par une autre bête impure : _Non erit immundum, nisi fuerit morticinum ; ideo… |
| 0221 | commentary[1].french_commentary | … inter patrem et filiam, vel avum et nepotem, vel matrem et filium, vel aviam et … | … inter patrem et filiam, vel avum et neptem, vel matrem et filium, vel aviam et … |
| 0223 | commentary[2].french_commentary | …ui avaient de la religion : ^{(a)} _Quand est antiquius compellente necessitate, … | …ui avaient de la religion : ^{(a)} _Quantò est antiquius compellente necessitate, … |
| 0232 | verses[25].french | …e ce pays, et il rejettera avec horreur les habitants hors de son sein. | …e ce pays, et il rejettera avec horreur ses habitants hors de son sein. |
| 0244 | commentary[2].french_commentary | …ires à la nature, et des alliances avec les Peuples d'une autre Religion. Spencer… | …ires à la nature, et des alliances avec des Peuples d'une autre Religion. Spencer… |
| 0247 | commentary[1].french_commentary | …te a rendu par, _nubilis_, l'Hébreu, _nesherephet_,^{(a)} que la plupart traduisent par, _despondata_, promise, ou même donnée en mariage… | …te a rendu par, _nubilis_, l'Hébreu, _necherephet_,^{(a)} que la plupart traduisent par, _desponsata_, promise, ou même donnée en mariage… |
| 0252 | commentary[1].french_commentary | … corps du mort. Achilles lui-même coupe la chevelure qu'il avait consacrée au fle… | … corps du mort. Achilles lui-même coupe sa chevelure qu'il avait consacrée au fle… |
| 0253 | commentary[1].french_commentary | …re le visage et le sein : _Unguibus ora fœdans, et pectora pugnis._ Les Lois des… | …re le visage et le sein : _Unguibus ora soror fœdans, et pectora pugnis._ Les Lois des… |
| 0258 | commentary[2].french_commentary | …f pintes, chopine, demi-setier, et un poisson. Le hin contient quatre pintes, chopine, demi-setier, un poisson, quinze pouces cubes, et quelque pe… | …f pintes, chopine, demi-setier, et un posson. Le hin contient quatre pintes, chopine, demi-setier, un posson, quinze pouces cubes, et quelque pe… |
| 0259 | commentary[1].french_commentary | …rminé ; ce que l'on ne peut entendre de la personne, puisqu'on le suppose lapidé … | …rminé ; ce que l'on ne peut entendre de sa personne, puisqu'on le suppose lapidé … |
| 0267 | commentary[2].french_translation | Quis a un esprit de Python, | Qui a un esprit de Python, |
| 0267 | commentary[3].french_commentary | …strictis animæ etiam corpus accepit animæ defunctum._ Les Prêtres ne devaient pas se sou… | …strictis animæ etiam corpus accepit animâ destitutum._ Les Prêtres ne devaient pas se sou… |
| 0269 | commentary[3].french_commentary | …ps de la captivité, les Prêtres n'ayant pas un exercice de leur charge, ils pouvaien… | …ps de la captivité, les Prêtres n'ayant aucun exercice de leur charge, ils pouvaien… |
| 0280 | commentary[1].french_commentary | …nt des choses consacrées à Dieu, profane en quelque sorte son Nom, et fait qu'on… | …nt des choses consacrées à Dieu, profanent en quelque sorte son Nom, et fait qu'on… |
| 0284 | commentary[3].french_translation | Il le donnera au Prêtre pour le Sanctuaire. | Il la donnera au Prêtre pour le Sanctuaire. |
| 0285 | commentary[2].french_commentary | …t le peuple dans son péché, en mangeant les offrandes hors du Tabernacle. Ou plut… | …t le peuple dans son péché, en mangeant ses offrandes hors du Tabernacle. Ou plut… |
| 0296 | commentary[4].french_commentary | …, et la fête de la Pentecôte, ou le six au troisième mois, tiraient leur dénomina… | …, et la fête de la Pentecôte, ou le six du troisième mois, tiraient leur dénomina… |
| 0305 | commentary[1].french_commentary | …u'ils y font. Il nomme ces fêtes : _Cladeforia_, et _Tyroforia_, à cause des branches et des thyrs… | …u'ils y font. Il nomme ces fêtes : _Cladéforia_, et _Tyrsophoria_, à cause des branches et des thyrs… |
| 0306 | commentary[2].french_translation | …urerez sous l'ombre des branches d'arbre, pendant sept jours. | …urerez sous l'ombre des branches d'arbres, pendant sept jours. |
| 0308 | commentary[2].french_commentary | Ce n'est pas que les Israélites présentaient les pains. Les Prêtres les pétrissai… | Ce n'est pas que les Israélites présentassent les pains. Les Prêtres les pétrissai… |
| 0311 | commentary[2].french_translation | Que tous ceux qui ont entendu les blasphèmes, lui mettent les mains sur… | Que tous ceux qui ont entendu ses blasphèmes, lui mettent les mains sur… |
| 0315 | commentary[3].french_commentary | …Nazaréat._ On sait que les Nazaréens se sacraient au Seigneur, et qu'une principale marque de leur consécration, consistait à laisser croître leurs cheveux sans les couper. Il semble que Moïse fasse allusion à cette coutume, lorsqu'il défend aux propriétaires de faire la vendange de leurs vignes. On peut aussi prendre l'Hébreu, _nézir_ dans un autre sens : Vous ne cueiller… | …Nazaréat._ On sait que les Nazaréens se consacraient au Seigneur, et qu'une principale marque de leur consécration, consistait à laisser croître leurs cheveux sans les couper. Il semble que Moïse fasse allusion à cette coutume, lorsqu'il défend aux propriétaires de faire la vendange de leurs vignes. On peut aussi prendre l'Hébreu, _nésér_ dans un autre sens : Vous ne cueiller… |
| 0322 | commentary[1].french_commentary | …année sabbatique ; mais si un autre les achetait, ils retournaient aux Prêtres. … | …année sabbatique ; mais si un autre les rachetait, ils retournaient aux Prêtres. … |
| 0332 | commentary[1].french_commentary | …st sûr au moins, que l'Interprète Latin gardait cette pratique qui est marquée d… | …st sûr au moins, que l'Interprète Latin regardait cette pratique qui est marquée d… |
| 0354 | commentary[1].french_commentary | …ts que les champs rapportaient, ainsi qu'un nous l'avons dit. 2°. On donnait aux Pr… | …ts que les champs rapportaient, ainsi que nous l'avons dit. 2°. On donnait aux Pr… |

## 86d2623cc punct.py: see a comma after italics; Levitique: 44 marks both scans agree on

47 fields.

| page | field | before | after |
|---|---|---|---|
| 0036 | verses[4].french | … mettra la main sur la tête de l'hostie ; et son holocauste sera agréable, et lui… | … mettra la main sur la tête de l'hostie : et son holocauste sera agréable, et lui… |
| 0037 | verses[5].latin | …mino, et offerent filii Aaron Sacerdotes sanguinem ejus, fundentes per altaris c… | …mino, et offerent filii Aaron Sacerdotes, sanguinem ejus, fundentes per altaris c… |
| 0053 | verses[2].french | …e à l'entrée du Tabernacle du témoignage, et les Prêtres enfants d'Aaron, répandr… | …e à l'entrée du Tabernacle du témoignage ; et les Prêtres enfants d'Aaron, répandr… |
| 0057 | verses[16].french | Et le Prêtre les fera brûler sur l'Autel ; afin qu'ils soient la nourriture du feu… | Et le Prêtre les fera brûler sur l'Autel, afin qu'ils soient la nourriture du feu… |
| 0061 | verses[3].latin | Si Sacerdos qui unctus est, peccaverit, delinquere faci… | Si Sacerdos qui, unctus est, peccaverit, delinquere faci… |
| 0064 | verses[12].french | …l'on a accoutumé de répandre les cendres. et il les brûlera sur du bois, où il au… | …l'on a accoutumé de répandre les cendres ; et il les brûlera sur du bois, où il au… |
| 0064 | verses[12].latin | Et reliquo corpore, efferet extra castra, in locum mundum, ubi cineres effundi so… | Et reliquo corpore, efferet extra castra ; in locum mundum, ubi cineres effundi so… |
| 0067 | verses[31].latin | …ut auferri solet de victimis pacificorum, adolebit super Altare in odorem suavita… | …ut auferri solet de victimis pacificorum ; adolebit super Altare in odorem suavita… |
| 0069 | commentary[1].french_commentary | …l en soit sommé en Justice par les Juges, il portera son iniquité, il en souffrir… | …l en soit sommé en Justice par les Juges ; il portera son iniquité, il en souffrir… |
| 0072 | commentary[2].french_commentary | …mpureté à un autre homme, en le touchant ; et qu'ils aient omis par inadvertance, … | …mpureté à un autre homme, en le touchant, et qu'ils aient omis par inadvertance, … |
| 0073 | commentary[1].french_commentary | …d'exécration, pour soi, ou pour d'autres ; comme : _Hæc faciat Deus inimicis David… | …d'exécration, pour soi, ou pour d'autres, comme : _Hæc faciat Deus inimicis David… |
| 0081 | footnotes[(c)].text | Ἐσυκοφάντησε | Ἐσυκοφάντησε. |
| 0082 | commentary[3].french_commentary | Les Septante ^{(a)} disent qu'_il présentera au Seigneur un bélier… | Les Septante ^{(a)} disent, qu'_il présentera au Seigneur un bélier… |
| 0085 | commentary[4].french_commentary | …ue l'huile qu'on répandait sur la farine ; et le vin qu'on versait au pied de l'Au… | …ue l'huile qu'on répandait sur la farine, et le vin qu'on versait au pied de l'Au… |
| 0086 | verses[16].latin | … Aaron cum filiis suis, absque fermento et comedet in loco sancto atrii Tabernac… | … Aaron cum filiis suis, absque fermento : et comedet in loco sancto atrii Tabernac… |
| 0087 | commentary[3].french_commentary | …es jours de leur vie, un gomor de farine, la moitié le soir, et l'autre moitié le… | …es jours de leur vie, un gomor de farine ; la moitié le soir, et l'autre moitié le… |
| 0089 | commentary[3].french_commentary | …es vaisseaux d'airain où on l'aura cuite ; briser les vaisseaux de terre qui auron… | …es vaisseaux d'airain où on l'aura cuite, briser les vaisseaux de terre qui auron… |
| 0090 | commentary[3].french_commentary | …auste, les Prêtres n'en mangeaient point ; mais ils mangeaient des autres hosties … | …auste, les Prêtres n'en mangeaient point, mais ils mangeaient des autres hosties … |
| 0100 | verses[33].latin | Qui obtulerit sanguinem et adipem filiorum Aaron, ipse habebit et armum d… | Qui obtulerit sanguinem et adipem, filiorum Aaron, ipse habebit et armum d… |
| 0103 | commentary[1].french_commentary | …nique ; et il le ceignit de sa ceinture : et il le revêtit de son manteau^{(a)} m… | …nique ; et il le ceignit de sa ceinture ; et il le revêtit de son manteau^{(a)} m… |
| 0105 | verses[21].french | …ier, il le brûla tout entier sur l'Autel ; parce que c'était un holocauste d'une o… | …ier, il le brûla tout entier sur l'Autel, parce que c'était un holocauste d'une o… |
| 0110 | commentary[3].french_commentary | …u la souveraine Sacrificature à Jonathan, fils d'Ananus, celui-ci dit qu'il n'éta… | …u la souveraine Sacrificature à Jonathan fils d'Ananus, celui-ci dit qu'il n'éta… |
| 0126 | verses[15].latin | Etquid armum, et pectus, et adipes qui cremantur in Altari, elevaverunt co… | Etquid armum, et pectus, et adipes, qui cremantur in Altari, elevaverunt co… |
| 0131 | verses[3].latin | …e quod habet divisam ungulam, et ruminat in pecoribus, comedetis. | …e quod habet divisam ungulam, et ruminat, in pecoribus, comedetis. |
| 0138 | commentary[3].french_commentary | …tendent du héron ; le Syriaque, du hibou, et l'Arabe, du vautour ; Lyran, du corm… | …tendent du héron ; le Syriaque, du hibou ; et l'Arabe, du vautour ; Lyran, du corm… |
| 0154 | verses[7].latin | …nis sui. Ista est lex parientis masculum aut foeminam. | …nis sui. Ista est lex parientis masculum, aut foeminam. |
| 0155 | commentary[3].french_commentary | …m_ signifie simplement l'impureté légale ; que la mère avait contractée ; ou enfin… | …m_ signifie simplement l'impureté légale, que la mère avait contractée ; ou enfin… |
| 0156 | commentary[1].french_commentary | …té de couleur_, et nous par, _élévation_ ou _tumeur_, selon la force du mot Hébr… | …té de couleur_, et nous par, _élévation_, ou _tumeur_, selon la force du mot Hébr… |
| 0159 | commentary[1].french_commentary | …n abcès_. Quelques-uns le traduisent par _scabiosa concretio_ : C'est une pustul… | …n abcès_. Quelques-uns le traduisent par, _scabiosa concretio_ : C'est une pustul… |
| 0161 | commentary[1].french_commentary | …mise dans la pureté de celle d'un enfant ; ^{(c)} et non pas qu'elle soit devenue … | …mise dans la pureté de celle d'un enfant, ^{(c)} et non pas qu'elle soit devenue … |
| 0166 | verses[36].latin | …capillus in flavum colorem sit immutatus ; quia aperte immundus est. | …capillus in flavum colorem sit immutatus, quia aperte immundus est. |
| 0173 | commentary[2].french_commentary | …aisceau de tout cela ; les deux branches l'une de cèdre, et l'autre d'hysope, ét… | …aisceau de tout cela ; les deux branches, l'une de cèdre, et l'autre d'hysope, ét… |
| 0174 | commentary[1].french_commentary | … l'idée qu'on avait de cette incommodité comme de quelque chose d'impur et de so… | … l'idée qu'on avait de cette incommodité, comme de quelque chose d'impur et de so… |
| 0186 | verses[11].latin | …is ante manibus, lavabit vestimenta sua et lotus aqua, immundus erit usque ad ve… | …is ante manibus, lavabit vestimenta sua : et lotus aqua, immundus erit usque ad ve… |
| 0188 | verses[25].latin | …xum sanguinis, non in tempore menstruali, vel quæ post menstruum sanguinem fluere… | …xum sanguinis, non in tempore menstruali : vel quæ post menstruum sanguinem fluere… |
| 0201 | verses[14].latin | …get digito septies contra propitiatorium ad orientem. | …get digito septies contra propitiatorium, ad orientem. |
| 0204 | verses[19].latin | Aspergatque digito septies, expiet et sanctificet illud ab immunditiis fil… | Aspergatque digito septies, expiet, et sanctificet illud ab immunditiis fil… |
| 0209 | commentary[1].french_commentary | …es fautes étaient des fautes d'ignorance ; soit à cause que les victimes qu'on y s… | …es fautes étaient des fautes d'ignorance, soit à cause que les victimes qu'on y s… |
| 0209 | commentary[2].french_commentary | …une manière plus exacte et plus parfaite, que les autres. Il n'est pas permis de … | …une manière plus exacte et plus parfaite que les autres. Il n'est pas permis de … |
| 0210 | commentary[2].french_commentary | …nter à Dieu au moins le sang de l'animal, qu'il tuait pour son usage ; et pour ce… | …nter à Dieu au moins le sang de l'animal qu'il tuait pour son usage ; et pour ce… |
| 0210 | verses[3].latin | … bovem aut ovem, sive capram, in castris, vel extra castra, | … bovem aut ovem, sive capram, in castris vel extra castra, |
| 0214 | commentary[1].french_commentary | …ypte, l'on n'immolait ni chèvre, ni bouc ; parce qu'on les y adorait : mais les bo… | …ypte, l'on n'immolait ni chèvre, ni bouc, parce qu'on les y adorait : mais les bo… |
| 0230 | footnotes[(a)].text | Λατρεύειν ἄρχοντι | Λατρεύειν ἄρχοντι. |
| 0239 | commentary[1].french_commentary | …i par leurs pratiques sourdes et cachées ruinent la réputation, et détruisent la… | …i par leurs pratiques sourdes et cachées, ruinent la réputation, et détruisent la… |
| 0281 | commentary[3].french_commentary | … le temps qu'ils servaient au Tabernacle ; puisque la souillure dont il est parlé … | … le temps qu'ils servaient au Tabernacle, puisque la souillure dont il est parlé … |
| 0286 | verses[21].latin | … offerens : tam de bobus, quam de ovibus immaculatum offeret, ut acceptabile sit… | … offerens : tam de bobus, quam de ovibus, immaculatum offeret, ut acceptabile sit… |
| 0304 | commentary[3].french_commentary | … Dieu, en criant à haute voix : _Ana hosah na, ana, Adonai, hesilcha._ C'est-à-dire : _Sauvez, je vous… | … Dieu, en criant à haute voix : _Ana hosiah na, ana, Adonai, hæsilcha._ C'est-à-dire : _Sauvez, je vous… |

## 892f39926 Levitique: agent review of files 33 to 82, f and long s mixed up on 20 pages, ten random pages read

107 fields.

| page | field | before | after |
|---|---|---|---|
| 0036 | commentary[1].french_commentary | …s : Elles doivent être sacrées, entières, qu'on n'en ait rien retranché, rien ôté… | …s : Elles doivent être sacrées, entières ; qu'on n'en ait rien retranché, rien ôté… |
| 0038 | commentary[4].french_commentary | On lui coupait la tête ; ensuite on ouvrait l'animal, o… | On lui coupait 1°. la tête ; ensuite on ouvrait l'animal, o… |
| 0038 | verses[6].latin | Detrahentque pelle hostiæ, artus in frusta concid… | Detractâque pelle hostiæ, artus in frusta concid… |
| 0039 | commentary[1].french_commentary | de même que les pieds de la victime ; ap… | bien, de même que les pieds de la victime ; ap… |
| 0039 | commentary[1].verse_ref | 8 | 8 |
| 0039 | commentary[2].verse_ref | 8 | 8 |
| 0039 | commentary[3].verse_ref | 10 | 10 |
| 0040 | commentary[4].french_commentary | …e vieilles tourterelles, parce qu'elles font meilleures que les jeunes ; et qu'au… | …e vieilles tourterelles, parce qu'elles sont meilleures que les jeunes ; et qu'au… |
| 0040 | verses[12].latin | …identque membra, caput, et omnia quæ adherent jecori : et ponent super ligna, qui… | …identque membra, caput, et omnia quæ adhærent jecori : et ponent super ligna, qui… |
| 0041 | commentary[1].verse_ref | 14 | 14 |
| 0041 | commentary[2].verse_ref | 15 | 15 |
| 0041 | commentary[3].verse_ref | 16 | 16 |
| 0041 | commentary[4].latin_quote | CONFRINGETQUE ASCELLAS EJUS, ET NON SCABIT. | CONFRINGETQUE ASCELLAS EJUS, ET NON SECABIT. |
| 0041 | commentary[4].verse_ref | 17 | 17 |
| 0042 | commentary[1].verse_ref | 17 | 17 |
| 0042 | commentary[2].french_commentary | …aux, de gruaux, _oblatio triticea, ou, de num farreum._ | …aux, de gruaux, _oblatio triticea, ou, donum farreum._ |
| 0042 | commentary[2].verse_ref | 1 | 1 |
| 0042 | verses[1].latin | Anima cum obtulerit oblationem sacrificii Domino… | Anima cùm obtulerit oblationem sacrificii Domino… |
| 0043 | commentary[1].french_commentary | …é :^{(l)} _Numa instituit fruge Deos colère, et mola salsa supplicare ; atque, ut… | …é :^{(l)} _Numa instituit fruge Deos colere, et mola salsa supplicare ; atque, ut… |
| 0044 | commentary[1].verse_ref | 1 | 1 |
| 0044 | commentary[2].verse_ref | 1 | 1 |
| 0044 | commentary[3].french_commentary | Le terme Hébreu _sacharab_,^{(d)} que les Septante et la Vulgate … | Le terme Hébreu _sacharah_,^{(d)} que les Septante et la Vulgate … |
| 0044 | commentary[3].verse_ref | 1 | 1 |
| 0044 | commentary[4].verse_ref | 3 | 3 |
| 0044 | commentary[5].verse_ref | 4 | 4 |
| 0044 | verses[4].latin | Cum autem obtuleris sacrificium coctum in … | Cùm autem obtuleris sacrificium coctum in … |
| 0045 | verses[6].french | Vous la réduirez en miettes, et vous verserez de l'huile par-dessus… | Vous la réduirez en miette, et vous verserez de l'huile par-dessus… |
| 0046 | commentary[1].french_commentary | … mains. Verset 2. _Pugillum plenum similæ._ | … mains. Verset 2. _Pugillum plenum similâ._ |
| 0046 | verses[7].latin | … autem de craticula fuerit sacrificium, aquæ simila oleo conspergetur : | … autem de craticula fuerit sacrificium, æquè simila oleo conspergetur : |
| 0047 | commentary[1].french_commentary | …t, succis quia dulcibus idem Gaudet, et a Baccho mella refersa ferunt._ Théodoret^{(k)} réfute ceux q… | …t, succis quia dulcibus idem Gaudet, et à Baccho mella referta ferunt._ Théodoret^{(k)} réfute ceux q… |
| 0047 | verses[12].latin | Primitias tantum eorum offeretis, ac munera : super Altare vero non imponentur in odorem suavitatis. | Primitias tantùm eorum offeretis, ac munera : super Altare verò non imponentur in odorem suavitatis. |
| 0049 | verses[13].latin | … de sacrificio tuo. In omni oblatione tua offeres sal. | … de sacrificio tuo. In omni oblatione tuâ offeres sal. |
| 0050 | commentary[2].latin_quote | DESPICIS ADHUC VIRENTIBUS, TORREBIS IGNI, … | DE SPICIS ADHUC VIRENTIBUS, TORREBIS IGNI, … |
| 0051 | commentary[1].french_commentary | e terme Hébreu _geresch_, signifie, selon les Septante, du grain froissé dans la main, et séparé de l'épi. Les Paraphrastes Chaldéens semblent l'entendre comme la Vulgate, d'un grain concassé et broyé dans le mortier, ou sous la meule. Un ancien Interprète Grec traduit :^{(a)} _Du grain rôti au feu_. Au commencement, c'était assez la coutume de griller le froment, avant que de le mettre sous la meule ; cela donnait beaucoup de facilité à le rompre, dans un temps où l'on n'avait pas l'usage des moulins. Virgile :^{(b)} _Nunc torresce igni fruges, nunc frangiste saxo._ Et Ovide :^{(c)} _Sola prius f… | Le terme Hébreu _geresch_, signifie, selon les Septante, du grain froissé dans la main, et séparé de l'épi. Les Paraphrastes Chaldéens semblent l'entendre comme la Vulgate, d'un grain concassé et broyé dans le mortier, ou sous la meule. Un ancien Interprète Grec traduit :^{(a)} _Du grain rôti au feu_. Au commencement, c'était assez la coutume de griller le froment, avant que de le mettre sous la meule ; cela donnait beaucoup de facilité à le rompre, dans un temps où l'on n'avait pas l'usage des moulins. Virgile :^{(b)} _Nunc torrete igni fruges, nunc frangite saxo._ Et Ovide :^{(c)} _Sola prius f… |
| 0051 | commentary[1].verse_ref | 16 | 16 |
| 0051 | footnotes[(e)].text | Belon, Observations, livre 1, chapitre 52. | Belon, Observations, livre 1, chapitre 59. |
| 0051 | verses[16].latin | De qua adolebit Sacerdos, in memoriam muneris,… | De quâ adolebit Sacerdos, in memoriam muneris,… |
| 0053 | verses[3].latin | …a, et quidquid pinguedinis est intrinsecus : | …a, et quidquid pinguedinis est intrinsecùs : |
| 0057 | footnotes[(a)].text | …es Juifs modernes, Nicolas de Lyre, Villot. | …es Juifs modernes, Nicolas de Lyre, Villet. |
| 0057 | verses[14].latin | Tollentque ex ea, in pastum ignis Domini, adipem qui operit ventrem, et qui tegi… | Tollentque ex ea, in pastum ignis Dominici, adipem qui operit ventrem, et qui tegi… |
| 0058 | commentary[1].french_commentary | …averis morticini, et ejus animalis quod a bestiis captum est, habebitis in varios… | …averis morticini, et ejus animalis quod à bestiis captum est, habebitis in varios… |
| 0061 | verses[3].latin | Si Sacerdos qui, unctus est, peccaverit, delinquere faci… | Si Sacerdos qui unctus est, peccaverit, delinquere faci… |
| 0064 | commentary[1].verse_ref | 9 | 9 |
| 0064 | commentary[2].verse_ref | 11 | 11 |
| 0064 | commentary[3].verse_ref | 12 | 12 |
| 0064 | commentary[4].latin_quote | QUOD SI OMNIS TURBA ISRÆL IGNOVERIT, ET PER IMPRUDENTIAM FECERIT. | QUOD SI OMNIS TURBA ISRAEL IGNORAVERIT, ET PER IMPRUDENTIAM FECERIT. |
| 0064 | commentary[4].verse_ref | 13 | 13 |
| 0064 | verses[11].latin | Pellem vero, et omnes carnes, cum capite, et pedibu… | Pellem verò, et omnes carnes, cum capite, et pedibu… |
| 0065 | commentary[1].french_commentary | …tion suppose que l'erreur dont il s'agit ; regarde le peuple assemblé, et non pas … | …tion suppose que l'erreur dont il s'agit, regarde le peuple assemblé, et non pas … |
| 0065 | commentary[1].verse_ref | 13 | 13 |
| 0065 | commentary[2].verse_ref | 14 | 14 |
| 0065 | verses[14].latin | …; offeret pro peccato suo vitulum, adductusque eum ad ostium Tabernaculi. | …; offeret pro peccato suo vitulum, adducetque eum ad ostium Tabernaculi. |
| 0066 | verses[22].latin | Si peccaverit Princeps, et fecerit unum e pluribus per ignorantiam, quod Domini L… | Si peccaverit Princeps, et fecerit unum è pluribus per ignorantiam, quod Domini L… |
| 0066 | verses[23].latin | Et postea intellexerit peccatum suum ; offerret h… | Et posteà intellexerit peccatum suum ; offerret h… |
| 0067 | verses[26].latin | Adipem vero adolebit supra, sicut in victimis pacif… | Adipem verò adolebit supra, sicut in victimis pacif… |
| 0067 | verses[27].latin | Quod si peccaverit anima per ignorantiam, d… | Quòd si peccaverit anima per ignorantiam, d… |
| 0068 | commentary[1].verse_ref | 27 | 27 |
| 0068 | commentary[2].verse_ref | 35 | 35 |
| 0068 | verses[34].latin | Sumtumque Sacerdos de sanguine ejus digito suo… | Sumétque Sacerdos de sanguine ejus digito suo… |
| 0069 | verses[1].latin | …erit vocem jurantis, testisque fuerit quod aut ipse vidit, aut conscius est : nis… | …erit vocem jurantis, testisque fuerit quòd aut ipse vidit, aut conscius est : nis… |
| 0070 | commentary[1].french_commentary | …uro rorante capillos_, _Et peragit solita fallere voce preces_. _Ablue præteriti … | …uro rorante capillos_, _Et peragit solitâ fallere voce preces_. _Ablue præteriti … |
| 0070 | verses[2].latin | …rit aliquid immundum, sive quod occisum a bestia est, aut per se mortuum, aut quo… | …rit aliquid immundum, sive quod occisum à bestia est, aut per se mortuum, aut quo… |
| 0071 | verses[3].french | …s qu'un homme peut contracter, et que n'ayant pas pris garde d'abord, il le reco… | …s qu'un homme peut contracter, et que n'y ayant pas pris garde d'abord, il le reco… |
| 0071 | verses[3].latin | …itia hominis, juxta omnem impuritatem qua pollui solet, oblitusque cognoverit postea, subjacebit delicto. | …itia hominis, juxta omnem impuritatem quâ pollui solet, oblitusque cognoverit posteà, subjacebit delicto. |
| 0072 | commentary[2].latin_quote | SI TIGERIT QUIDPIAM DE IMMUNDITIA HOMINIS. | SI TETIGERIT QUIDPIAM DE IMMUNDITIA HOMINIS. |
| 0072 | commentary[3].french_commentary | …r toutes choses : ou bien, _jurer ad bene faciendum_, marque un vœu d'une bonne c… | …r toutes choses : ou bien, _jurer ad benè faciendum_, marque un vœu d'une bonne c… |
| 0072 | verses[4].latin | … suis, ut vel male quid faceret, vel bene ; et idipsum juramento et sermone firmaverit, oblitaque postea intellexerit delictum suum, | … suis, ut vel male quid faceret, vel benè ; et idipsum juramento et sermone firmaverit, oblitàque posteà intellexerit delictum suum, |
| 0073 | commentary[1].french_commentary | …la peine du talion.^{(a)} Autrement _male_, peut marquer les promesses avec serment, de faire quelque œuvre pénible et mortifiante pour Dieu ; et _bene_, la promesse de faire quelque bien, d'offrir quelque présent à Dieu, ou d'accorder quelques grâces aux hommes en son nom. Enfin _jurer ad bene faciendum_, peut marquer les jurements que l'on exprime en termes favorables ; comme : _Ita me Deus amet ; ita me Deus adjuvet, etc._ Que Dieu m'aime, que Dieu m'aide, etc. et _jurer ad male faciendum_, marque les serments accompagnés d'exécration, pour soi, ou pour d'autres, comme : _Hæc faciat Deus inimicis David ; hæc faciat mihi Deus, et hæc addat, etc._ Que Dieu me punisse ; que Dieu frappe les ennemis de David. Voici comme Philon^{(b)} s'explique sur cette Loi : « On doit observer, dit-il, avec la dernière fidélité, tous les vœux qu'on fait pour un plus grand bien, présent ou à venir : mais il est de la dernière impiété de faire des serments, ou des vœux de malfaire ; car il y en a qui jurent de faire des vols, des sacrilèges, des adultères, des meurtres, ou d'autres maux semblables, et qui les font incontinent, sous prétexte d'exécuter leurs paroles ; comme s'il ne serait pas meilleur, et plus agréable à Dieu de ne pas faire de semblables serments, ou de ne pas commettre de semblables maux, après s'y être engagés mal à propos avec serment. Que celui donc qui n'exécute pas de semblables promesses, demande pardon à Dieu de s'y être engagé inconsidérément : Car n'est-ce pas une extrême folie de faire deux grands maux, lorsqu'on pourrait n'en faire qu'un ? Il y en a d'autres d'un esprit sauvage et farouche, qui se laissant aller à l'excès de leur mauvaise humeur, s'obligent par serment à ne manger jamais avec certaines personnes, et à ne loger jamais dans la même maison avec elles, ou de ne leur rendre jamais de services, ou de n'en recevoir jamais d'elles, jusqu'à la mort, et qui ne gardent que trop constamment leurs paroles, sans vouloir même jeter les yeux sur les corps morts de ces personnes, pour leur rendre les devoirs de la sépulture. Je leur conseillerais, ajoute-t-il, comme aux premiers, d'apaiser la justice de Dieu par des vœux et par des sacrifices, afin qu'il les guérisse de la maladie de leurs âmes. » Ce même Auteur rapporte comme une chose commune de son temps, d'autres vœux de certains jeunes étourdis, qui faisaient serment de vivre dans la licence, et de ne rien épargner, tandis que leurs biens dureraient. C'est donc, à son avis, ce que Moïse appelle ici, _jurer ad male faciendum_. Comme l'on pouvait jurer de… | …la peine du talion.^{(a)} Autrement _malè_, peut marquer les promesses avec serment, de faire quelque œuvre pénible et mortifiante pour Dieu ; et _benè_, la promesse de faire quelque bien, d'offrir quelque présent à Dieu, ou d'accorder quelques grâces aux hommes en son nom. Enfin jurer _ad benè faciendum_, peut marquer les jurements que l'on exprime en termes favorables ; comme : _Ita me Deus amet ; ita me Deus adjuvet, etc._ Que Dieu m'aide ; que Dieu m'aime, etc. et _jurer ad malè faciendum_, marque les serments accompagnés d'exécration, pour soi, ou pour d'autres, comme : _Hæc faciat Deus inimicis David ; hæc faciat mihi Deus, et hæc addat, etc._ Que Dieu me punisse ; que Dieu frappe les ennemis de David. Voici comme Philon^{(b)} s'explique sur cette Loi : « On doit observer, dit-il, avec la dernière fidélité, tous les vœux qu'on fait pour un plus grand bien, présent ou à venir : mais il est de la dernière impiété de faire des serments, ou des vœux de malfaire ; car il y en a qui jurent de faire des vols, des sacrilèges, des adultères, des meurtres, ou d'autres maux semblables, et qui les font incontinent, sous prétexte d'exécuter leurs paroles ; comme s'il ne serait pas meilleur, et plus agréable à Dieu de ne pas faire de semblables serments, ou de ne pas commettre de semblables maux, après s'y être engagés mal à propos avec serment. Que celui donc qui n'exécute pas de semblables promesses, demande pardon à Dieu de s'y être engagé inconsidérément : Car n'est-ce pas une extrême folie de faire deux grands maux, lorsqu'on pourrait n'en faire qu'un ? Il y en a d'autres d'un esprit sauvage et farouche, qui se laissant aller à l'excès de leur mauvaise humeur, s'obligent par serment à ne manger jamais avec certaines personnes, et à ne loger jamais dans la même maison avec elles, ou de ne leur rendre jamais de services, ou de n'en recevoir jamais d'elles, jusqu'à la mort, et qui ne gardent que trop constamment leurs paroles, sans vouloir même jeter les yeux sur les corps morts de ces personnes, pour leur rendre les devoirs de la sépulture. Je leur conseillerais, ajoute-t-il, comme aux premiers, d'apaiser la justice de Dieu par des vœux et par des sacrifices, afin qu'il les guérisse de la maladie de leurs âmes. » Ce même Auteur rapporte comme une chose commune de son temps, d'autres vœux de certains jeunes étourdis, qui faisaient serment de vivre dans la licence, et de ne rien épargner, tandis que leurs biens dureraient. C'est donc, à son avis, ce que Moïse appelle ici, _jurer ad malè faciendum_. Comme l'on pouvait jurer de… |
| 0073 | commentary[1].verse_ref | 4 | 4 |
| 0074 | verses[6].french | Et qu'il prenne dans les troupeaux une jeune brebis, ou une ch… | Et qu'il prenne dans ses troupeaux une jeune brebis, ou une ch… |
| 0074 | verses[7].latin | … autem non potuerit offerre pecus, offeret duos turtures, vel duos pullos columba… | … autem non potuerit offerre pecus, offerat duos turtures, vel duos pullos columba… |
| 0074 | verses[8].latin | Dabitque eas Sacerdoti : qui primum offerens pro pe… | Dabitque eos Sacerdoti : qui primum offerens pro pe… |
| 0075 | commentary[1].latin_quote | SIMILE PARTEM EPHI DECIMAM. | SIMILÆ PARTEM EPHI DECIMAM. |
| 0075 | verses[11].latin | …olumbarum, offeret pro peccato suo simile partem ephi decimam : non mittet in eam… | …olumbarum, offeret pro peccato suo similæ partem ephi decimam : non mittet in eam… |
| 0075 | verses[12].latin | Tradesque eam Sacerdoti, qui plenam ex ea pugillum hauriens, cremabit supe… | Tradesque eam Sacerdoti, qui plenum ex ea pugillum hauriens, cremabit supe… |
| 0076 | commentary[2].french_commentary | …t traduire l'Hébreu de cette manière : _offeres arietem immaculatum (aut) argenti siclos in æstimatione tua_. La particule _aut_, est quelquefois s… | …t traduire l'Hébreu de cette manière : _Offeret arietem immaculatum (aut) argenti siclos in æstimatione tuâ_. La particule _aut_, est quelquefois s… |
| 0077 | commentary[1].french_commentary | … en avons parlé sur l'Exode, Chapitre 30. | … en avons parlé sur l'Exode, Chapitre 30, verset 13. |
| 0078 | commentary[1].french_commentary | …u verset 15 qui y a un rapport manifeste_. | …u verset 15 qui y a un rapport manifeste. |
| 0080 | commentary[1].french_commentary | …r des crimes énoncés ici, en expliquant ce mépris de Dieu, _contempto Domino_, d… | …r des crimes énoncés ici, en expliquant 1°. ce mépris de Dieu, _contempto Domino_, d… |
| 0081 | commentary[1].verse_ref | 2 | 2 |
| 0081 | commentary[2].french_commentary | …éder. Les Jurisconsultes Romains ^{(d)} font en cela de même avis que les Théologiens : _Qui alienum quid jacens, lucri faciendi causa sustulit, furti obstringitur, sive scit cujus sit, sive ignorarit ; nihil enim ad furtum imminuendum facit, quod cujus sit ignores_. Les Dyrbéens, peuple qui habitait ent… | …éder. Les Jurisconsultes Romains ^{(d)} sont en cela de même avis que les Théologiens : _Qui alienum quid jacens, lucri faciendi causa sustulit, furti obstringitur, sive scit cujus sit, sive ignorarit ; nihil enim ad furtum imminuendum facit, quòd cujus sit ignoret_. Les Dyrbéens, peuple qui habitait ent… |
| 0081 | commentary[2].verse_ref | 3 | 3 |
| 0081 | commentary[3].verse_ref | 3 | 3 |
| 0082 | commentary[2].french_commentary | Il rendra le capital ; et il y ajoutera la cinquiè… | Il rendra 1°. le capital ; et il y ajoutera la cinquiè… |
| 0082 | verses[6].french | …, suivant l'estimation et la qualité de la faute. | …, suivant l'estimation et la qualité de sa faute. |
| 0135 | commentary[3].french_commentary | …um_ ordinaire ; ils en font d'une autre forte, avec des œufs de carpe salés. Chez… | …um_ ordinaire ; ils en font d'une autre sorte, avec des œufs de carpe salés. Chez… |
| 0135 | verses[10].french | …avoir de nageoires, ni d'écailles, vous fera en abomination, et en exécration. | …avoir de nageoires, ni d'écailles, vous sera en abomination, et en exécration. |
| 0142 | verses[23].french | …i volent, et qui ont quatre pieds, vous feront en exécration. | …i volent, et qui ont quatre pieds, vous seront en exécration. |
| 0165 | commentary[2].french_commentary | …et 32. mais les Grammairiens Hébreux ne font point de leur sentiment sur la signi… | …et 32. mais les Grammairiens Hébreux ne sont point de leur sentiment sur la signi… |
| 0166 | commentary[1].french_commentary | …qui tend au blond, et qui dans ceux qui font naturellement noirs, peut marquer di… | …qui tend au blond, et qui dans ceux qui sont naturellement noirs, peut marquer di… |
| 0177 | commentary[1].french_commentary | … mystiques de tout cela ; mais elles ne font point de notre dessein. | … mystiques de tout cela ; mais elles ne sont point de notre dessein. |
| 0179 | commentary[4].french_commentary | …e la chose souillée : car si les choses font pures avant l'arrivée du Prêtre, com… | …e la chose souillée : car si les choses sont pures avant l'arrivée du Prêtre, com… |
| 0182 | commentary[1].french_commentary | L'Hébreu : ^{(a)} _Toute forte de lèpre et de signe._ Ou bien : Vo… | L'Hébreu : ^{(a)} _Toute sorte de lèpre et de signe._ Ou bien : Vo… |
| 0221 | commentary[1].french_commentary | …iments aux Perses et aux Maguséens, qui font apparemment les mêmes que les Mages.… | …iments aux Perses et aux Maguséens, qui sont apparemment les mêmes que les Mages.… |
| 0240 | commentary[1].french_commentary | te : ^{(a)} _Vous ne serez point acception du pauvre, et vous … | te : ^{(a)} _Vous ne ferez point acception du pauvre, et vous … |
| 0268 | commentary[1].french_commentary | …s pratiques :^{(c)} _Funus prosecuti reduntes, ignem supergrediebantur) aquâ aspersi._ On ne rentrait pas dans … | …s pratiques :^{(c)} _Funus prosecuti redeuntes, ignem supergrediebantur aquâ aspersi._ On ne rentrait pas dans … |
| 0268 | footnotes[(f)].text | Virgile, Énéide, livre 6. | Servius, sur le livre 6 de l'Énéide. |
| 0269 | commentary[3].french_translation | Il ne sera rien qui le puisse rendre impur à la… | Il ne fera rien qui le puisse rendre impur à la… |
| 0269 | verses[4].french | Il ne sera rien qui le puisse rendre impur, à l… | Il ne fera rien qui le puisse rendre impur, à l… |
| 0274 | commentary[1].french_commentary | … d'y satisfaire. Les simples lévites ne font point distingués du reste du peuple,… | … d'y satisfaire. Les simples lévites ne sont point distingués du reste du peuple,… |
| 0324 | verses[32].latin | …æ in urbibus sunt, semper possunt redimi, | …æ in urbibus sunt, semper possunt redimi. |
| 0328 | verses[46].french | … par un droit héréditaire, et dont vous ferez les maîtres pour toujours : mais n'… | … par un droit héréditaire, et dont vous serez les maîtres pour toujours : mais n'… |
| 0334 | footnotes[(a)].text | אשר מטת עלכם | אשבר מטת עלכם |
| 0335 | commentary[1].french_commentary | …nimal. L'arabe traduit : j'ai rompu les ferrures de votre prison, et je vous ai m… | …nimal. L'arabe traduit : j'ai rompu les serrures de votre prison, et je vous ai m… |
| 0336 | commentary[1].french_commentary | …re allusion à ces vents brûlants qui se sont quelquefois sentir dans l'Égypte, et qui y causent tant de maladies, surtout aux yeux. Il dit qu'il le fera _à dessein,_ avec application, avec une espèce d'affectation. Le mot Hébreu : _behalah,_ ^{(a)} qui a été traduit par la Vulgate : _velociter, promptement,_ peut signifier : le trouble, la précipitation, ou une terreur subite, une suite précipitée. Le second terme^{(b)} s… | …re allusion à ces vents brûlants qui se font quelquefois sentir dans l'Égypte, et qui y causent tant de maladies, surtout aux yeux. Il dit qu'il le fera _à dessein,_ avec application, avec une espèce d'affectation. Le mot Hébreu : _behalah,_ ^{(a)} qui a été traduit par la Vulgate : _velociter, promptement,_ peut signifier : le trouble, la précipitation, ou une terreur subite, une fuite précipitée. Le second terme^{(b)} s… |
| 0346 | commentary[1].french_commentary | …a valeur sur ce qu'il a reconnu ; et ce fera entre ses mains que s'en fera le pai… | …a valeur sur ce qu'il a reconnu ; et ce sera entre ses mains que s'en fera le pai… |
| 0349 | commentary[1].french_commentary | …ux Prêtres cinquante sicles par an, qui sont environ quatre-vingt livres de notre… | …ux Prêtres cinquante sicles par an, qui font environ quatre-vingt livres de notre… |

## c0159a483 Levitique: agent review of files 83 to 102, Vienna map from the finished reading, three page turns

45 fields.

| page | field | before | after |
|---|---|---|---|
| 0058 | commentary[1].french_commentary | D'autres soutiennent que cette Loi ne do… | _ni graisse._ D'autres soutiennent que cette Loi ne do… |
| 0058 | commentary[1].french_translation | ni graisse. | None |
| 0084 | commentary[1].verse_ref | 9 | 9 |
| 0084 | commentary[2].verse_ref | 10 | 10 |
| 0084 | verses[10].latin | Vestietur tunica Sacerdos, et feminalibus lineis : tolle… | Vestietur tunicâ Sacerdos, et feminalibus lineis : tolle… |
| 0085 | commentary[2].latin_quote | INDUTISQUE ALIIS. | INDUTUSQUE ALIIS. |
| 0087 | commentary[1].verse_ref | 17 | 17 |
| 0087 | commentary[2].verse_ref | 18 | 18 |
| 0087 | commentary[3].verse_ref | 20 | 20 |
| 0087 | verses[20].latin | … offerent in sacrificio sempiterno, mediam ejus mane, et mediam ejus vespere : | … offerent in sacrificio sempiterno, medium ejus manè, et medium ejus vesperè : |
| 0089 | commentary[1].french_commentary | …rès le verset 30 et plus haut, Chapitre 5, verset 7. | …rès le verset 30 et plus haut, Chapitre 4, verset 7. |
| 0090 | chapter_summary | …r le délit, et des Sacrifices pacifiques, Défense de manger du sang et de la grai… | …r le délit, et des Sacrifices pacifiques. Défense de manger du sang et de la grai… |
| 0090 | commentary[1].verse_ref | 27 | 27 |
| 0090 | commentary[2].verse_ref | 29 | 29 |
| 0090 | commentary[3].verse_ref | 30 | 30 |
| 0090 | commentary[4].verse_ref | 1 | 1 |
| 0090 | verses[30].latin | …i, ad expiandum in Sanctuario, non comeditur, sed comburetur igni. | …i, ad expiandum in Sanctuario, non comedetur, sed comburetur igni. |
| 0091 | commentary[1].verse_ref | 1 | 1 |
| 0091 | commentary[2].verse_ref | 1 | 1 |
| 0091 | commentary[3].verse_ref | 1 | 1 |
| 0091 | commentary[4].verse_ref | 2 | 2 |
| 0091 | verses[2].latin | Idcirco ubi immolabitur holocaustum, mactabitur… | Idcircò ubi immolabitur holocaustum, mactabitur… |
| 0091 | verses[3].latin | Offerent ex ea caudam, et adipem qui operit vitalia : | Offerent ex eâ caudam, et adipem qui operit vitalia : |
| 0092 | commentary[4].latin_quote | OMNE SACRIFICIUM SIMILE, ERIT SACERDOTIS A QUO OFFERTUR. | OMNE SACRIFICIUM SIMILÆ, ERIT SACERDOTIS A QUO OFFERTUR. |
| 0092 | verses[9].latin | Et omne sacrificium simile, quod coquitur in clibano ; et quidquid in craticula, vel in sartagine præparatur, ejus erit Sacerdotis a quo offertur. | Et omne sacrificium similæ, quod coquitur in clibano ; et quidquid in craticula, vel in sartagine præparatur, ejus erit Sacerdotis à quo offertur. |
| 0095 | commentary[1].verse_ref | 13 | 13 |
| 0095 | commentary[2].verse_ref | 14 | 14 |
| 0095 | commentary[3].verse_ref | 15 | 15 |
| 0095 | verses[15].latin | Cujus carnes eadem comedentur die, nec remanebit ex eis quidquam usque mane. | Cujus carnes eâdem comedentur die, nec remanebit ex eis quidquam usque manè. |
| 0095 | verses[16].latin | …vel sponte quispiam obtulerit hostiam, eadem similiter edetur die : sed et si qui… | …vel sponte quispiam obtulerit hostiam, eâdem similiter edetur die : sed et si qui… |
| 0096 | commentary[2].french_commentary | …ute la victime, verset 15. _Non remanebis ex eis quidquam usque mane_ : mais cela… | …ute la victime, verset 15. _Non remanebit ex eis quidquam usque mane_ : mais cela… |
| 0097 | commentary[2].french_translation | Il sera coupable du violemment de la Loi. | Il sera coupable du violement de la Loi. |
| 0097 | verses[18].french | …de cette hostie, sera coupable du violemment de la Loi. | …de cette hostie, sera coupable du violement de la Loi. |
| 0098 | verses[24].latin | …averis morticini, et ejus animalis quod a bestiis captum est ; habebitis in vario… | …averis morticini, et ejus animalis quod à bestiis captum est ; habebitis in vario… |
| 0099 | verses[26].latin | …s non sumetis in cibo, tam de avibus, quam de pecoribus. | …s non sumetis in cibo, tam de avibus, quàm de pecoribus. |
| 0100 | verses[33].french | …raisse, aura aussi l'épaule droite pour la portion du sacrifice. | …raisse, aura aussi l'épaule droite pour sa portion du sacrifice. |
| 0101 | commentary[4].latin_quote | HÆC EST UNCITO AARON ; | HÆC EST UNCTIO AARON ; |
| 0102 | commentary[2].french_commentary | …re pour la consécration ; et enfin des sscrifices pacifiques._ | …re pour la consécration ; et enfin des sacrifices pacifiques._ |
| 0102 | commentary[2].french_translation | Voilà les Loixsde l'holocauste. | Voilà les Lois de l'holocauste. |
| 0102 | commentary[3].french_commentary | …m azymorum_, le panier des pains azymes.^{(a)} | …m azymorum_, le panier des pains azymes. |
| 0134 | commentary[2].french_commentary | …mais il est seul de son sentiment. _Nec corum cadavera con- | …mais il est seul de son sentiment. _Nec eorum cadavera con- |
| 0135 | commentary[1].french_commentary | Toute sorte de corps morts d'une mort na… | tingetis : Vous ne toucherez point leurs cadavres._ Toute sorte de corps morts d'une mort na… |
| 0135 | commentary[1].french_translation | Vous ne toucherez point leurs cadavres. | None |
| 0233 | commentary[1].french_commentary | ou, _afin qu'elle vomisse ses habitants_… | ses habitants ;_ ou, _afin qu'elle vomisse ses habitants_… |
| 0233 | commentary[1].french_translation | ses habitants ; | None |

## a6c7d4be0 Levitique: agent review of files 103 to 358

425 fields.

| page | field | before | after |
|---|---|---|---|
| 0103 | verses[7].french | …tit par-dessus de la robe d'hyacinthe ; et mit l'éphod sur la robe : | …tit par-dessus de la robe d'hyacinthe ; mit l'éphod sur la robe : |
| 0105 | verses[16].latin | …m jecoris, duosque renunculos, cum arvinnulis suis, adolevit super Altare : | …m jecoris, duosque renunculos, cum arvinulis suis, adolevit super Altare : |
| 0111 | commentary[1].verse_ref | 1 | 1 |
| 0111 | commentary[2].verse_ref | 2 | 2 |
| 0111 | commentary[3].latin_quote | ET AD FILIOS ISRÆL LOQUERIS. | ET AD FILIOS ISRAEL LOQUERIS. |
| 0111 | commentary[3].verse_ref | 3 | 3 |
| 0111 | commentary[4].verse_ref | 3 | 3 |
| 0113 | verses[13].latin | …obtulerunt, quæ omnia super altare cremarit igni. | …obtulerunt, quæ omnia super altare cremavit igni. |
| 0117 | chapter_summary | Nabab et Abiu sont étouffés par le feu envo… | Nadab et Abiu sont étouffés par le feu envo… |
| 0117 | commentary[1].verse_ref | 1 | 1 |
| 0120 | commentary[1].french_commentary | …ai sanctifié dans ceux qui m'approchent_. Je veux que mes Ministres soient d'une … | …ai sanctifié dans ceux qui m'approchent_ : Je veux que mes Ministres soient d'une … |
| 0120 | commentary[2].french_commentary | …e. Horace se contenta d'ordonner qu'on fit les obsèques de son fils, et continua … | …e. Horace se contenta d'ordonner qu'on fît les obsèques de son fils, et continua … |
| 0121 | verses[5].latin | Confestimque pergentes, tulerunt eos sicut jaceb… | Confestímque pergentes, tulerunt eos sicut jaceb… |
| 0121 | verses[6].latin | Locutusque est Moyses ad Aaron, et ad Eleazar, et Ithamar filios ejus : Capita vestra nolite nudare, et vestimenta nolite scindere, ne forte moriamini, et super omnem coetum oriatu… | Locutúsque est Moyses ad Aaron, et ad Eleazar, et Ithamar filios ejus : Capita vestra nolite nudare, et vestimenta nolite scindere, ne fortè moriamini, et super omnem coetum oriatu… |
| 0122 | footnotes[(a)].text | רישכון לא תרבון פירוע | רישיכון לא תרבון פירוע |
| 0123 | commentary[2].latin_quote | FRATRES VESTRI, ET OMNIS DOMUS ISRÆL PLANGANT INCENDIUM. | FRATRES VESTRI, ET OMNIS DOMUS ISRAEL PLANGANT INCENDIUM. |
| 0123 | verses[7].latin | Vos autem non egrediemini foras Tabernaculi ; alioquin peribitis : ole… | Vos autem non egrediemini fores Tabernaculi ; alioquin peribitis : ole… |
| 0123 | verses[9].french | …oignage ; de peur que vous ne soyez punis de mort : parce que c'est une ordonnanc… | …oignage ; de peur que vous ne soyez puni de mort : parce que c'est une ordonnanc… |
| 0123 | verses[9].latin | …n bibetis, tu et filii tui, quando intrabitis in Tabernaculum testimonii, ne moria… | …n bibetis, tu et filii tui, quando intratis in Tabernaculum testimonii, ne moria… |
| 0126 | commentary[1].verse_ref | 12 | 12 |
| 0126 | commentary[2].verse_ref | 14 | 14 |
| 0126 | commentary[3].verse_ref | 15 | 15 |
| 0126 | verses[15].latin | Etquid armum, et pectus, et adipes, qui crema… | Eò quòd armum, et pectus, et adipes, qui crema… |
| 0128 | commentary[1].verse_ref | 17 | 17 |
| 0128 | commentary[2].verse_ref | 18 | 18 |
| 0128 | commentary[3].verse_ref | 18 | 18 |
| 0128 | commentary[4].verse_ref | 19 | 19 |
| 0128 | commentary[5].latin_quote | … POTUI COMEDERE, AUT PLACERE DOMINO IN CÆREMONIIS MENTE LUGUBRI ? | … POTUI COMEDERE, AUT PLACERE DOMINO IN CEREMONIIS MENTE LUGUBRI ? |
| 0128 | commentary[5].verse_ref | 19 | 19 |
| 0132 | commentary[3].french_commentary | … est parlé dans l'Écriture. Le _choerogrillus_ est ce que nous appelons un hériss… | … est parlé dans l'Écriture. Le _choerogryllus_ est ce que nous appelons un hériss… |
| 0132 | verses[5].latin | Choerogrillus qui ruminat, ungulamque non dividit… | Choerogryllus qui ruminat, ungulamque non dividit… |
| 0133 | commentary[1].french_commentary | …rquées dans l'Écriture.^{(a)} L'_aliarbubo_ a le pied fourchu ; mais chacun de ses doigts est d'une corne entière et solide. Dans quelques Exemplaires des Septante, le lièvre est mis avant _choerogrillus_, et on y lit, _non ruminat_ : mais… | …rquées dans l'Écriture.^{(a)} L'_aliarbuho_ a le pied fourchu ; mais chacun de ses doigts est d'une corne entière et solide. Dans quelques Exemplaires des Septante, le lièvre est mis avant _chærogryllus_, et on y lit, _non ruminat_ : mais… |
| 0133 | commentary[1].verse_ref | 4 | 4 |
| 0133 | commentary[2].verse_ref | 6 | 6 |
| 0133 | commentary[3].verse_ref | 6 | 6 |
| 0134 | commentary[1].french_commentary | …qu'il n'est pas bon à autre chose : _Sui sum pecus datum ab natura dicunt ad epula… | …qu'il n'est pas bon à autre chose : _Suillum pecus datum ab natura dicunt ad epula… |
| 0134 | commentary[1].verse_ref | 6 | 6 |
| 0134 | commentary[2].verse_ref | 8 | 8 |
| 0135 | commentary[1].latin_quote | TINGETIS : | None |
| 0135 | commentary[2].verse_ref | 9 | 9 |
| 0135 | commentary[3].verse_ref | 9 | 9 |
| 0135 | footnotes[(c)].text | …onum, etiam sacris Iudæis dicatum, quod ex piscibus squama carentibus. Voyez Belon, Observations, … | …onum, etiam sacris Iudæis dicatum, quod fit è piscibus squamâ carentibus. Voyez Belon, Observations, … |
| 0136 | commentary[1].verse_ref | 9 | 9 |
| 0136 | commentary[2].verse_ref | 13 | 13 |
| 0136 | commentary[3].latin_quote | HALIÆTUS.^{(h)} | HALIÆETUS.^{(h)} |
| 0136 | commentary[3].verse_ref | 13 | 13 |
| 0136 | footnotes[(h)].text | עזניה haseniah. | עזניה haseninah. |
| 0140 | footnotes[(d)].text | …sta et bruchi ; quoniam altera est parents, et altera est foetus. | …sta et bruchi ; quoniam altera est parens, et altera est foetus. |
| 0140 | verses[21].latin | Quidquid autem ambulat quidem per quatuor pedes, sed habet longiora re… | Quidquid autem ambulat quidem super quatuor pedes, sed habet longiora re… |
| 0143 | commentary[1].verse_ref | 25 | 25 |
| 0143 | commentary[2].french_commentary | …Tout animal qui a la corne fendue, mais pas seulement en deux parties._ Il ne su… | …Tout animal qui a la corne fendue, mais non pas seulement en deux parties._ Il ne su… |
| 0143 | commentary[2].verse_ref | 26 | 26 |
| 0143 | commentary[3].verse_ref | 26 | 26 |
| 0143 | commentary[4].verse_ref | 27 | 27 |
| 0145 | commentary[2].latin_quote | CHAMELEON. | CHAMÆLEON. |
| 0146 | verses[32].latin | …estimentum, quam pelles et cilicia : et quocumque fit opus, tingentur aqua, et p… | …estimentum, quam pelles et cilicia : et in quocumque fit opus, tingentur aqua, et p… |
| 0148 | verses[38].french | … semence a été mouillée, et qu'après cella elle touche à une charogne, elle en se… | … semence a été mouillée, et qu'après cela elle touche à une charogne, elle en se… |
| 0151 | commentary[1].verse_ref | 2 | 2 |
| 0151 | commentary[2].verse_ref | 2 | 2 |
| 0151 | verses[2].french | …re pendant sept jours, de même que dans les purgations accoutumées. | …re pendant sept jours, de même que dans ses purgations accoutumées. |
| 0153 | verses[4].latin | Ipsa vero triginta tribus diebus manebit in sangu… | Ipsa verò triginta tribus diebus manebit in sangu… |
| 0154 | commentary[1].verse_ref | 4 | 4 |
| 0154 | commentary[2].verse_ref | 4 | 4 |
| 0154 | commentary[3].verse_ref | 5 | 5 |
| 0154 | verses[6].latin | Cumque expleti fuerint dies purificationis… | Cúmque expleti fuerint dies purificationis… |
| 0154 | verses[7].latin | …feret illa coram Domino, et orabit pro ea, et sic mundabitur a profluvio sanguinis sui. Ista est lex p… | …feret illa coram Domino, et orabit pro eâ, et sic mundabitur à profluvio sanguinis sui. Ista est lex p… |
| 0156 | commentary[1].french_commentary | …e ainsi l'Hébreu ^{(a)} à la lettre : _Cum fuerit in cute carnis hominis quispiam tumor, aut abscessus, aut candor, et fuerit in cute ejus in plagam lepræ_ : _Lorsqu'un homme aura quelque tumeur, quelque abcès, ou quelque pustule blanche sur sa chair, et que cela aura l'apparence de lèpre_, il sera ce qui est porté dans ce Chapitre. Cette explication me paraît la plus naturelle et la plus littérale ; car les termes du Texte insinuent, non pas trois diverses sortes de lèpre, mais trois causes qui peuvent contribuer à la faire venir, ou trois marques qui peuvent faire juger qu'elle est venue. La première est ce que la Vulgate a traduit par, _diversité de couleur_, et nous par, _élévation_, ou _tumeur_, selon la force du mot Hébreu. ^{(b)} La seconde est, _pustula_ ; Hébreu, _saphachas_ ; ^{(c)} ce qui est traduit par plusieurs par, _scabies_, de la gale. Arias Montanus traduit, _inhærentia_, une tache ; Malvenda, _suppuration_ ; Junius et Tremellius, _un abcès_. La troisième est ce que la Vulgate nomme, _quelque chose de luisant_ ; Hébreu, ^{(d)} _baheret_, qui est rendu par la plupart par… | …e ainsi l'Hébreu ^{(a)} à la lettre : _Cùm fuerit in cute carnis hominis quispiam tumor, aut abscessus, aut candor, et fuerit in cute ejus in plagam lepræ_ : _Lorsqu'un homme aura quelque tumeur, quelque abcès, ou quelque pustule blanche sur sa chair, et que cela aura l'apparence de lèpre_, il fera ce qui est porté dans ce Chapitre. Cette explication me paraît la plus naturelle et la plus littérale ; car les termes du Texte insinuent, non pas trois diverses sortes de lèpre, mais trois causes qui peuvent contribuer à la faire venir, ou trois marques qui peuvent faire juger qu'elle est venue. La première est ce que la Vulgate a traduit par, _diversité de couleur_, et nous par, _élévation_, ou _tumeur_, selon la force du mot Hébreu. ^{(b)} La seconde est, _pustula_ ; Hébreu, _saphachat_ ; ^{(c)} ce qui est traduit par plusieurs par, _scabies_, de la gale. Arias Montanus traduit, _inhærentia_, une tache ; Malvenda, _suppuration_ ; Junius et Tremellius, _un abcès_. La troisième est ce que la Vulgate nomme, _quelque chose de luisant_ ; Hébreu, ^{(d)} _bacheret_, qui est rendu par la plupart par… |
| 0156 | commentary[1].verse_ref | 2 | 2 |
| 0158 | verses[5].latin | Et considerabit die septimo : et si quidem lepra ultra non creverit, nec tra… | Et considerabit die septimo : et siquidem lepra ultra non creverit, nec tra… |
| 0158 | verses[7].latin | Quod si postquam a Sacerdote visus est, et redditus munditiæ, iterum lepra creverit, adducetur ad eum, | Quod si postquam à Sacerdote visus est, et redditus munditiæ, iterùm lepra creverit, adducetur ad eum, |
| 0160 | verses[11].latin | …Sacerdos, et non recludet, quia perspicua immunditia est. | …Sacerdos, et non recludet, quia perspicuæ immunditiæ est. |
| 0160 | verses[12].latin | …lepra in cute, et operuerit omnem cutem a capite usque ad pedes, quidquid sub aspectum oculorum cadit, | …lepra in cute, et operuerit omnem cutem à capite usque ad pedes, quidqùid sub aspectum oculorum cadit, |
| 0162 | verses[20].latin | Qui cum viderit locum lepræ humiliorem carne r… | Qui cùm viderit locum lepræ humiliorem carne r… |
| 0163 | commentary[4].french_commentary | …lanche._ Les Septante : ^{(b)} _Brillants, éclatant, blanc, ou rougeâtre._ | …lanche._ Les Septante : ^{(b)} _Brillant, éclatant, blanc, ou rougeâtre._ |
| 0165 | footnotes[(c)].text | שער צהב. ξανθίζουσα. | שער צהב. Θρὶξ ξανθίζουσα. |
| 0167 | commentary[3].french_commentary | … : _Caput nudum_, on peut voir dans les : Chapitre 16. et 21. §. 10. du Lévitique,… | … : _Caput nudum_, on peut voir dans les Chapitre 16. et 21. §. 10. du Lévitique,… |
| 0167 | verses[44].latin | Quicumque ergo maculatus fuerit lepra, et separatus est ad arbitrium Sacerdot… | Quicumque ergo maculatus fuerit leprâ, et separatus est ad arbitrium Sacerdot… |
| 0168 | commentary[1].verse_ref | 45 | 45 |
| 0168 | commentary[2].verse_ref | 45 | 45 |
| 0168 | commentary[3].verse_ref | 46 | 46 |
| 0168 | footnotes[(g)].text | Hérodote, livre 2, chapitre 138. | Hérodote, livre 1, chapitre 138. |
| 0171 | commentary[1].verse_ref | 55 | 55 |
| 0171 | commentary[2].latin_quote | SIN AUTEM OBSCURRIOR FUERIT LOCUS. | SIN AUTEM OBSCURIOR FUERIT LOCUS. |
| 0171 | commentary[2].verse_ref | 56 | 56 |
| 0171 | commentary[3].verse_ref | 57 | 57 |
| 0171 | verses[57].french | …avait point de taches auparavant, le tour doit être brûlé. | …avait point de taches auparavant, le tout doit être brûlé. |
| 0172 | verses[2].latin | Hæc est ritus leprosi, quando mundandus es… | Hic est ritus leprosi, quando mundandus es… |
| 0172 | verses[3].latin | Qui egressus de castris, cum invenerit lepram esse mundatam, | Qui egressus de castris, cùm invenerit lepram esse mundatam, |
| 0172 | verses[4].latin | …icitum est, et lignum cedrinum, vermiculumque, et hyssopum. | …icitum est, et lignum cedrinum, vermiculúmque, et hyssopum. |
| 0173 | commentary[3].latin_quote | UNUM EX PASSERIBUS IMMOLARE JUBEDIT IN VASE FICTILI SUPER AQUAS VIVENTES. | UNUM EX PASSERIBUS IMMOLARE JUBEBIT IN VASE FICTILI SUPER AQUAS VIVENTES. |
| 0174 | commentary[1].french_commentary | …eux, est ancienne dans le Paganisme. Joseph ^{(c)} raconte qu'un Païen de Césarée e… | …eux, est ancienne dans le Paganisme. Josèphe ^{(c)} raconte qu'un Païen de Césarée e… |
| 0174 | verses[6].latin | Aliam autem vivum cum ligno cedrino, et cocc… | Alium autem vivum cum ligno cedrino, et cocc… |
| 0175 | commentary[1].verse_ref | 5 | 5 |
| 0175 | commentary[2].verse_ref | 7 | 7 |
| 0175 | commentary[3].verse_ref | 8 | 8 |
| 0175 | commentary[4].verse_ref | 8 | 8 |
| 0175 | commentary[5].verse_ref | 10 | 10 |
| 0175 | verses[10].latin | …aculatos, et ovem anniculam absque macula, et tres decimas similæ in sacrificium,… | …aculatos, et ovem anniculam absque maculâ, et tres decimas similæ in sacrificium,… |
| 0175 | verses[8].french | …ins, qu'il demeurera sept jours hors de la tente. | …ins, qu'il demeurera sept jours hors de sa tente. |
| 0175 | verses[8].latin | …t omnes pilos corporis, et lavabitur aqua : purificatusque ingredietur castra ; i… | …t omnes pilos corporis, et lavabitur aquâ : purificatusque ingredietur castra ; i… |
| 0176 | commentary[1].verse_ref | 10 | 10 |
| 0176 | commentary[2].verse_ref | 10 | 10 |
| 0176 | commentary[3].verse_ref | 13 | 13 |
| 0176 | commentary[4].verse_ref | 13 | 13 |
| 0176 | commentary[5].verse_ref | 14 | 14 |
| 0176 | verses[14].latin | …ejus qui mundatur, et super pollices manus dextræ et pedis : | …ejus qui mundatur, et super pollices manûs dextræ et pedis : |
| 0177 | verses[17].latin | Quod autem reliquum est olei in lava manu, fundet super extremum auriculæ dextræ ejus qui mundatur, et super pollices manus ac pedis dextri, et super sanguinem qu… | Quod autem reliquum est olei in lavâ manu, fundet super extremum auriculæ dextræ ejus qui mundatur, et super pollices manûs ac pedis dextri, et super sanguinem qu… |
| 0177 | verses[20].latin | … Altari cum libamentis suis, et homo rite mundabitur. | … Altari cum libamentis suis, et homo ritè mundabitur. |
| 0177 | verses[21].latin | …erdos, decimamque partem similæ consperse oleo in sacrificium, et olei sextarium, | …erdos, decimamque partem similæ conspersæ oleo in sacrificium, et olei sextarium, |
| 0181 | commentary[1].verse_ref | 37 | 37 |
| 0181 | commentary[2].verse_ref | 53 | 53 |
| 0181 | verses[47].latin | Et qui dormierit in ea, et comederit quippiam, lavabit vestime… | Et qui dormierit in eâ, et comederit quippiam, lavabit vestime… |
| 0181 | verses[48].latin | …pram non crevisse in domo, postquam denuo lita fuerit, purificabit eam reddita sanitate : | …pram non crevisse in domo, postquam denuò lita fuerit, purificabit eam redditâ sanitate : |
| 0181 | verses[49].latin | …icationem ejus sumet duos passeres, lignumque cedrinum, et vermiculum, atque hyss… | …icationem ejus sumet duos passeres, lignúmque cedrinum, et vermiculum, atque hyss… |
| 0181 | verses[52].latin | Purificabitque eam tam in sanguine passeris, quam in aquis viventibus, et in passere vivo, lignoque cedrino, et hyssopo, atque vermiculo… | Purificabítque eam tam in sanguine passeris, quàm in aquis viventibus, et in passere vivo, lignóque cedrino, et hyssopo, atque vermiculo… |
| 0181 | verses[53].latin | Cumque dimiserit passerem avolare in agrum libere, orabit pro domo, et jure mundabitur. | Cúmque dimiserit passerem avolare in agrum liberè, orabit pro domo, et jure mundabitur. |
| 0182 | commentary[1].french_commentary | …eu : ^{(a)} _Toute sorte de lèpre et de signe._ Ou bien : Voilà la Loi qui regard… | …eu : ^{(a)} _Toute sorte de lèpre et de tigne._ Ou bien : Voilà la Loi qui regard… |
| 0183 | footnotes[(a)].text | … Dum fluit caro ejus fluxum suum ; aut cum obsignata est caro ejus a fluxu suo, impurus est. וזאת תהיה טמאתו… | … Dum fluit caro ejus fluxum suum ; aut cùm cessaverit caro ejus à fluxu suo, impurus est. וזאת תהיה טמאתו… |
| 0183 | verses[3].latin | …tunc judicabitur huic vitio subjacere, cum per singula momenta adhæserit carni ej… | …tunc judicabitur huic vitio subjacere, cùm per singula momenta adhæserit carni ej… |
| 0184 | footnotes[(b)].text | Perse, Satire 2. Hæc sancte ut poscas, Tiberino in gurgite mergis Mane caput bis terque, et noctem flumine pur… | Perse, Satire 2. Hæc sanctè ut poscas, Tiberino in gurgite mergis Manè caput bis terque, et noctem flumine pur… |
| 0184 | verses[5].latin | …vabit vestimenta sua : et ipse lotus aqua, immundus erit usque ad vesperum. | …vabit vestimenta sua : et ipse lotus aquâ, immundus erit usque ad vesperum. |
| 0184 | verses[6].latin | …se lavabit vestimenta sua : et lotus aqua, immundus erit usque ad vesperum. | …se lavabit vestimenta sua : et lotus aquâ, immundus erit usque ad vesperum. |
| 0185 | verses[10].french | …ortera quelqu'une de ces choses, lavera les vêtements ; et après s'être lui-même … | …ortera quelqu'une de ces choses, lavera ses vêtements ; et après s'être lui-même … |
| 0188 | commentary[1].verse_ref | 19 | 19 |
| 0188 | commentary[2].verse_ref | 24 | 24 |
| 0188 | footnotes[(a)].text | …on quit sibi avelli, ad omnem contactum hærens, præterquam filo quod tale virus … | …on quit sibi avelli, ad omnem contactum adhærens, præterquam filo quod tale virus … |
| 0188 | verses[22].french | Celui qui aura touché à son lit, lavera les vêtements, et après s'être lui-même lavé dans l'ea… | Celui qui aura touché à son lit, lavera ses vêtements ; et après s'être lui-même lavé dans l'ea… |
| 0188 | verses[23].french | … lesquelles elle se sera assise, lavera les vêtements, et s'étant lui-même lavé d… | … lesquelles elle se sera assise, lavera ses vêtements, et s'étant lui-même lavé d… |
| 0188 | verses[25].latin | …munda erit, quasi sit in tempore menstruæ. | …munda erit, quasi sit in tempore menstruo. |
| 0189 | verses[28].french | …arrête, et ne se fait plus sentir, elle fera encore sept jours séparée. | …arrête, et ne se fait plus sentir, elle sera encore sept jours séparée. |
| 0190 | commentary[1].verse_ref | 31 | 31 |
| 0190 | commentary[2].verse_ref | 1 | 1 |
| 0190 | commentary[3].verse_ref | 1 | 1 |
| 0190 | verses[33].latin | … vel quæ jugi fluit sanguine ; et homini, qui dormierit cum ea. | … vel quæ jugi fluit sanguine ; et hominis, qui dormierit cum ea. |
| 0191 | commentary[1].verse_ref | 1 | 1 |
| 0191 | commentary[2].verse_ref | 2 | 2 |
| 0191 | footnotes[(a)].text | …r saint Jean, numéro 27 ; et Question 185 sur l'Exode ; et Question 33 sur le Lév… | …r saint Jean, numéro 27 ; et Question 183 sur l'Exode ; et Question 33 sur le Lév… |
| 0192 | commentary[1].french_commentary | …ibi per somnum cum uxore congredi : et cum ob hoc ad rem divinam faciendam non es… | …ibi per somnum cum uxore congredi : et cùm ob hoc ad rem divinam faciendam non es… |
| 0192 | commentary[1].verse_ref | 2 | 2 |
| 0192 | commentary[2].verse_ref | 3 | 3 |
| 0192 | commentary[3].verse_ref | 4 | 4 |
| 0192 | verses[4].latin | …stimenta sunt sancta : quibus cunctis, cum lotus fuerit, induetur. | …stimenta sunt sancta : quibus cunctis, cùm lotus fuerit, induetur. |
| 0193 | commentary[1].verse_ref | 4 | 4 |
| 0193 | commentary[2].verse_ref | 5 | 5 |
| 0193 | verses[5].latin | Suscipietque ab universa multitudine filiorum Israel duos hircos… | Suscipiétque ab universâ multitudine filiorum Israel duos hircos… |
| 0193 | verses[6].latin | Cumque obtulerit vitulum, et oraverit pro se, et pro domo sua, | Cúmque obtulerit vitulum, et oraverit pro se, et pro domo suâ, |
| 0193 | verses[8].latin | Mittensque super utrumque sortem, unam Domino… | Mitténsque super utrumque sortem, unam Domino… |
| 0194 | footnotes[(c)].text | …fs, livre 5, chapitre 15, en grec, page 519, c. | …fs, livre 5, chapitre 15, en grec, page 919, c. |
| 0195 | commentary[1].french_commentary | …tait, selon les Rabbins, à s'abstenir, _a cibo, a potu, ab ablutione, unctione, indutione… | …tait, selon les Rabbins, à s'abstenir, _à cibo, à potu, ab ablutione, unctione, indutione… |
| 0196 | commentary[1].french_commentary | …aprum vagum et aberrantem, sine custode_ ; un bouc qu'on abandonne à lui-même, san… | …aprum vagum et aberrantem, sine custode_, un bouc qu'on abandonne à lui-même, san… |
| 0198 | commentary[1].french_commentary | …uit par toute la ville, orné de verveine, et de certains vêtements sacrés, en pr… | …uit par toute la ville, orné de verveines, et de certains vêtements sacrés, en pr… |
| 0198 | commentary[2].verse_ref | 11 | 11 |
| 0198 | verses[11].latin | His rite celebratis, offeret vitulum ; et rogans pro se, et pro domo sua, immolabit eum. | His ritè celebratis, offeret vitulum ; et rogans pro se, et pro domo suâ, immolabit eum. |
| 0199 | commentary[1].verse_ref | 11 | 11 |
| 0199 | commentary[2].verse_ref | 12 | 12 |
| 0199 | footnotes[(a)].text | Buxtorf, Synagogue judaïque, chapitre 20… | Buxtorf, Synagogue judaïque, chapitre 20. |
| 0199 | footnotes[(b)].text | …itentiæ, chapitre 22 ; livre 4, chapitre 6, paragraphes 25, 26. | …itentiæ, chapitre 22 ; livre 4, chapitres 35, 36. |
| 0200 | footnotes[(a)].text | Massachet Ioma, chapitre 4, Halacha 4 et 5, dans Braun, Du vêtement des prêtres hébreux, livre 1, chapitre 7, article 2. | Massechet Ioma, chapitre 4, Halacha 4 et 5, dans Braun, Du vêtement des prêtres hébreux, livre 1, chapitre 7, article 1. |
| 0202 | commentary[1].verse_ref | 15 | 15 |
| 0202 | commentary[2].latin_quote | … SANCTUARIUM AB IMMUNDITIIS FILIORUM ISRÆL. | … SANCTUARIUM AB IMMUNDITIIS FILIORUM ISRAEL. |
| 0202 | commentary[2].verse_ref | 16 | 16 |
| 0202 | verses[16].french | …aël, et des violements qu'ils ont commises contre la Loi, et de tous leurs péchés.… | …aël, et des violements qu'ils ont commis contre la Loi, et de tous leurs péchés.… |
| 0205 | commentary[1].verse_ref | 20 | 20 |
| 0205 | commentary[2].latin_quote | …NFITEATUR OMNES INIQUITATES FILIORUM ISRÆL. | …NFITEATUR OMNES INIQUITATES FILIORUM ISRAEL. |
| 0205 | commentary[2].verse_ref | 21 | 21 |
| 0205 | commentary[3].verse_ref | 22 | 22 |
| 0205 | verses[23].latin | …utus erat cum intraret Sanctuarium, relinquetque ibi, | …utus erat cum intraret Sanctuarium, relictisque ibi, |
| 0205 | verses[24].latin | …vabit carnem suam in loco sancto, induetque vestibus suis. Et postquam egressus … | …vabit carnem suam in loco sancto, indueturque vestibus suis. Et postquam egressus … |
| 0206 | commentary[1].verse_ref | 22 | 22 |
| 0206 | commentary[2].verse_ref | 24 | 24 |
| 0206 | commentary[3].verse_ref | 28 | 28 |
| 0206 | verses[25].french | Et il sera brûler sur l'Autel la graisse qui a … | Et il fera brûler sur l'Autel la graisse qui a … |
| 0207 | verses[29].latin | …timum sempiternum : Mense septimo, decima die mensis, affligetis animas vestras, nullumque opus facietis, sive indigena, sive … | …timum sempiternum : Mense septimo, decimâ die mensis, affligetis animas vestras, nullúmque opus facietis, sive indigena, sive … |
| 0209 | commentary[1].verse_ref | 30 | 30 |
| 0209 | commentary[2].verse_ref | 31 | 31 |
| 0209 | verses[34].latin | …um, ut oretis pro filiis Israel, et pro omnibus peccatis eorum semel in anno. Fecit igitur sicut preceperat Dominus Moysi. | …um, ut oretis pro filiis Israel, et pro cunctis peccatis eorum semel in anno. Fecit igitur sicut præceperat Dominus Moysi. |
| 0211 | commentary[2].verse_ref | 4 | 4 |
| 0211 | footnotes[(b)].text | Saint Augustin, Question 54 sur le Lévitique. | Saint Augustin, Question 56 sur le Lévitique. |
| 0212 | commentary[1].verse_ref | 4 | 4 |
| 0212 | commentary[2].latin_quote | IDEO SACERDOTI OFFERRE DEBENT FILII ISRÆL HOSTIAS SUAS QUAS OCCIDENT IN AGRO. | IDEO SACERDOTI OFFERRE DEBENT FILII ISRAEL HOSTIAS SUAS QUAS OCCIDENT IN AGRO. |
| 0212 | commentary[2].verse_ref | 5 | 5 |
| 0212 | verses[5].latin | Ideo Sacerdoti offerre debent filii Israel hostias suas, quas occident in agro, u… | Ideò Sacerdoti offerre debent filii Israël hostias suas, quas occident in agro, u… |
| 0213 | commentary[1].french_commentary | …enfin donnent pour nominatifs à _occidens_, non pas les Israélites, mais les Égyptiens, ou les Païens : _Ideo Sacerdoti offerre debent filii Israel h… | …enfin donnent pour nominatifs à _occident_, non pas les Israélites, mais les Égyptiens, ou les Païens : _Ideò Sacerdoti offerre debent filii Israel h… |
| 0213 | verses[6].latin | Fundetque Sacerdos sanguinem super Altare Dom… | Fundétque Sacerdos sanguinem super Altare Dom… |
| 0213 | verses[7].latin | Et nequaquam ultra immolabunt hostias suas dæmonibus, cum … | Et nequaquam ultrà immolabunt hostias suas dæmonibus, cum … |
| 0215 | commentary[1].verse_ref | 7 | 7 |
| 0215 | commentary[2].french_commentary | …mé de sa face, dit le Prophète : _Ignis a facie ejus exarsit_. Si le crime était … | …mé de sa face, dit le Prophète : _Ignis à facie ejus exarsit_. Si le crime était … |
| 0215 | commentary[2].verse_ref | 10 | 10 |
| 0215 | commentary[3].verse_ref | 11 | 11 |
| 0216 | verses[12].french | …trangers qui sont parmi vous, ne mange de sang. | …trangers qui sont parmi vous, ne mange du sang. |
| 0218 | verses[15].latin | …ma quæ comederit morticinum, vel captum a bestia, tam de indigenis, quam de advenis, lavabit vestimenta sua et semetipsum aqua, et contaminatus erit usque ad vesperum… | …ma quæ comederit morticinum, vel captum à bestiâ, tam de indigenis, quàm de advenis, lavabit vestimenta sua et semetipsum aquâ, et contaminatus erit usque ad vesperum… |
| 0218 | verses[16].latin | Quod si non laverit vestimenta sua et corpu… | Quòd si non laverit vestimenta sua et corpu… |
| 0223 | commentary[1].verse_ref | 8 | 8 |
| 0223 | commentary[2].french_commentary | … antiquius compellente necessitate, tanto postea factum est damnabilius prohibente religione._ Quelques Hébreux ^{(b)} ont prétendu que les mariages incestueux avaient été permis jusqu'à la Loi de Moïse : mais nous ne pouvons approuver leur sentiment. Nous ne croyons pas que l'exemple d'Abraham, quand il serait vrai que Sara eût été sa propre sœur, doive tirer à conséquence ; et Moïse conclut toutes ces Lois contre les mariages illicites, par ces paroles : ^{(c)} _Ne vous souillez point par toutes ces infamies, dont se sont souillés tous les peuples que je chasserai devant vous, qui ont déshonoré ce pays-là : et je punirai moi-même les crimes détestables de cette terre, et elle rejettera ses habitants avec horreur._ Il fait assez voir par ces expressions, que Dieu regardait avec horreur, même sous l'état de nature, les mariages des frères avec les sœurs, de même que toutes les autres sortes d'incestes. Saint Épiphane ^{(d)} soutient que longtemps avant la Loi de Moïse, ces mariages étaient défendus. Et Platon ^{(e)} nomme ces sortes d'alliances, des alliances criminelles, et haïes de Dieu ; et Sénèque avoue que les mariages des Dieux avec leurs sœurs, ne peuvent être considérés que comme des mariages impies : ^{(f)} _Matrimonia Deorum jungimus, et ne pie quidem, fratrum scilicet et sororum._ L… | … antiquius compellente necessitate, tantò posteà factum est damnabilius prohibente religione._ Quelques Hébreux ^{(b)} ont prétendu que les mariages incestueux avaient été permis jusqu'à la Loi de Moïse : mais nous ne pouvons approuver leur sentiment. Nous ne croyons pas que l'exemple d'Abraham, quand il serait vrai que Sara eût été sa propre sœur, doive tirer à conséquence ; et Moïse conclut toutes ces Lois contre les mariages illicites, par ces paroles : ^{(c)} _Ne vous souillez point par toutes ces infamies, dont se sont souillés tous les peuples que je chasserai devant vous, qui ont déshonoré ce pays-là : et je punirai moi-même les crimes détestables de cette terre, et elle rejettera ses habitants avec horreur._ Il fait assez voir par ces expressions, que Dieu regardait avec horreur, même sous l'état de nature, les mariages des frères avec les sœurs, de même que toutes les autres sortes d'incestes. Saint Épiphane ^{(d)} soutient que longtemps avant la Loi de Moïse, ces mariages étaient défendus. Et Platon ^{(e)} nomme ces sortes d'alliances, des alliances criminelles, et haïes de Dieu ; et Sénèque avoue que les mariages des Dieux avec leurs sœurs, ne peuvent être considérés que comme des mariages impies : ^{(f)} _Matrimonia Deorum jungimus, et ne piè quidem, fratrum scilicet et sororum._ L… |
| 0223 | commentary[2].verse_ref | 9 | 9 |
| 0227 | footnotes[(c)].text | …yez Drusius sur cet endroit, Hammond et Villet, cité dans la Synopse. | …yez Drusius sur cet endroit, Hammond et Willet, cité dans la Synopse. |
| 0229 | verses[20].latin | …roximi tui non coibis, nec seminis commixtione maculaberis. | …roximi tui non coibis, nec seminis commistione maculaberis. |
| 0231 | commentary[1].french_commentary | …l'Île de Chypre, on en immolait à Agraulius, fils de Cécrops. Dans l'Île de Chio,… | …l'Île de Chypre, on en immolait à Agraulus, fils de Cécrops. Dans l'Île de Chio,… |
| 0233 | verses[27].latin | …es istas fecerunt accolæ terræ, qui fuerant ante vos, et polluerunt eam. | …es istas fecerunt accolæ terræ, qui fuerunt ante vos, et polluerunt eam. |
| 0239 | footnotes[(c)].text | Juvénal, satire 18. | Juvénal, satire 14. |
| 0241 | commentary[2].french_commentary | …onserver de la haine dans son cœur pour pour se venger dans l'occasion. Elle permet d… | …onserver de la haine dans son cœur pour se venger dans l'occasion. Elle permet d… |
| 0241 | commentary[3].french_commentary | … aussi : ^{(e)} _Ne patiaris super illo isse peccatum_ : Ne le laissez point dans… | … aussi : ^{(e)} _Ne patiaris super illo esse peccatum_ : Ne le laissez point dans… |
| 0243 | commentary[2].french_commentary | L'Hébreu,^{(e)} _récha_, peut signifier, _votre ami, votre prochain_, ou tout homme en général, avec lequel on a quelque liaison de quelque nature qu'elle soit, même votre ennemi. Cette explication est approuvée dans ce même Chapitre,^{(f)} où Dieu ordonne aux Hébreux d'aimer les étrangers comme eux-mêmes ; et dans l'Exode,^{(g)} où il commande d'aider son ennemi à tirer son bœuf d'un fossé, et à relever son animal qui succombe sous sa charge. Jésus-Christ^{(h)} nous a clairement marqué le sens de ce précepte, contre la mauvaise interprétation des Juifs, qui en concluaient qu'il était permis de haïr son ennemi. Le Sauveur nous montre que tout homme est notre prochain, et que nous devons par conséquent aimer même nos ennemis comme nous-mêmes ; non pas autant que nous nous aimons nous-mêmes, car cela serait impossible ; mais comme nous-mêmes : c'est-à-dire, l… | L'Hébreu,^{(e)} _réécha_, peut signifier, _votre ami, votre prochain_, ou tout homme en général, avec lequel on a quelque liaison de quelque nature qu'elle soit, même votre ennemi. Cette explication est approuvée dans ce même Chapitre,^{(f)} où Dieu ordonne aux Hébreux d'aimer les étrangers comme eux-mêmes ; et dans l'Exode,^{(g)} où il commande d'aider son ennemi à tirer son bœuf d'un fossé, et à relever son animal qui succombe sous sa charge. Jésus-Christ^{(h)} nous a clairement marqué le sens de ce précepte, contre la mauvaise interprétation des Juifs, qui en concluaient qu'il était permis de haïr son ennemi. Le Sauveur nous montre que tout homme est notre prochain, et que nous devons par conséquent aimer même nos ennemis comme nous-mêmes ; non pas autant que nous nous aimons nous-mêmes, car cela serait impossible, mais comme nous-mêmes : c'est-à-dire, l… |
| 0243 | footnotes[(a)].text | לא תקם ולא תטר את בני עמך 70. Οὐ μηνιεῖς. Non succens… | לא תקם ולא תטור את בני עמך 70. Οὐ μηνιεῖς. Non succens… |
| 0244 | footnotes[(b)].text | …um illarum. Deutéronome 7:2. Percutias eos usque ad internecionem : non inibis cu… | …um illarum. Deutéronome 7:2. Percutias eas usque ad internecionem : non inibis cu… |
| 0244 | verses[19].french | … ne vous revêtirez point d'une robe tissée de fils différents. | … ne vous revêtirez point d'une robe tissue de fils différents. |
| 0247 | commentary[1].french_commentary | …te dans quelques Éditions, porte que la seule fille souffrira la peine du fouet. Onkelos … | …te dans quelques Éditions, porte que la fille seule souffrira la peine du fouet. Onkelos … |
| 0247 | footnotes[(c)].text | בקרת תהיה לו au lieu de לא. D’autres lisent לה. | בקרת תהיה לו au lieu de לא. D'autres lisent לה. |
| 0247 | verses[23].latin | … quæ germinant, immunda erunt vobis, necedetis ex eis. | … quæ germinant, immunda erunt vobis, nec edetis ex eis. |
| 0248 | commentary[1].verse_ref | 22 | 22 |
| 0248 | commentary[2].french_commentary | …és à maturité ; de même que l'on circoncît les enfants dès le huitième jour. Ou d… | …és à maturité ; de même que l'on circoncit les enfants dès le huitième jour. Ou d… |
| 0248 | commentary[2].verse_ref | 23 | 23 |
| 0248 | commentary[3].verse_ref | 25 | 25 |
| 0250 | commentary[1].french_commentary | …, _Non obnubilabitis_, supple, _oculos adfpicientium præstigiis_ : Vous ne fascine… | …, _Non obnubilabitis_, supple, _oculos aspicientium præstigiis_ : Vous ne fascine… |
| 0252 | commentary[1].french_commentary | …nvoyés, ne leur coupa pas toute la barbe ; mais seulement la moitié : il les rasa … | …nvoyés, ne leur coupa pas toute la barbe, mais seulement la moitié : il les rasa … |
| 0254 | commentary[1].verse_ref | 28 | 28 |
| 0254 | commentary[2].verse_ref | 28 | 28 |
| 0254 | footnotes[(e)].text | Prudence, hymne 10. Quid tam sacrandus accidit sphragitidas ? Acus … | Prudence, hymne 10. Quid cùm sacrandus accidit sphragitidas ? Acus … |
| 0255 | commentary[2].french_commentary | …m quæsituras, in quæstum ad littus maris' ducere, pro reliquâ pudicitiâ libamen V… | …m quæsituras, in quæstum ad littus maris ducere, pro reliquâ pudicitiâ libamen V… |
| 0255 | commentary[3].latin_quote | NON DECLINETIS AD MAGOS, NEC AB ARIOLIS' ALIQUID SCISCITEMINI. | NON DECLINETIS AD MAGOS, NEC AB ARIOLIS ALIQUID SCISCITEMINI. |
| 0255 | footnotes[(b)].text | 3 Rois 14:24. Effæminati fuerant in terra, fecerúntque omnes abominati… | 3 Rois 14:24. Effæminati fuerunt in terra, fecerúntque omnes abominati… |
| 0256 | commentary[1].french_commentary | …e moyen des os d'un animal nommé _Jadduab_, qu'ils tenaient entre leurs dents. Le… | …e moyen des os d'un animal nommé _Jadduah_, qu'ils tenaient entre leurs dents. Le… |
| 0256 | commentary[1].verse_ref | 31 | 31 |
| 0256 | commentary[2].verse_ref | 32 | 32 |
| 0256 | footnotes[(a)].text | אל תפנו אל האבות ואל הידענים | אל תפנו אל האבות ואל הידעונים |
| 0257 | commentary[1].french_commentary | …t, ils se lèvent pour lui faire honneur ; en quoi ils ne conviennent qu'avec les seuls Lacédémoniens entre tous les Grecs. Les Docteurs Juifs enseignent qu'on doit se lever, lorsqu'un vieillard est à quatre coudées de nous, et qu'on peut s'asseoir aussitôt qu'il est passé ; afin qu'il paraisse que c'est pour lui faire honneur que l'on s'est levé. Le Chaldéen, Philon, et quelques Interprètes, prétendent qu'en cet endroit on doit comprendre sous le nom de vieillards, les Savants dans la Loi : _Coram eo qui doctus est in lege surges_. Quelques Rabbins veulent que l'on n'… | …t, ils se lèvent pour lui faire honneur : en quoi ils ne conviennent qu'avec les seuls Lacédémoniens entre tous les Grecs. Les Docteurs Juifs enseignent qu'on doit se lever, lorsqu'un vieillard est à quatre coudées de nous, et qu'on peut s'asseoir aussitôt qu'il est passé, afin qu'il paraisse que c'est pour lui faire honneur que l'on s'est levé. Le Chaldéen, Philon, et quelques Interprètes, prétendent qu'en cet endroit on doit comprendre sous le nom de vieillards, les Savants dans la Loi : _Coram eo qui doctus est in lege surgas_. Quelques Rabbins veulent que l'on n'… |
| 0258 | verses[2].latin | … dederit de semine suo idolo Moloch, morse moriatur : populus terræ lapidabit eum… | … dederit de semine suo idolo Moloch, morte moriatur : populus terræ lapidabit eum… |
| 0259 | verses[3].latin | Et ego ponam faciem meam contra illum : et succidamque eum de medio populi sui, eo … | Et ego ponam faciem meam contra illum : succidamque eum de medio populi sui, eo … |
| 0260 | footnotes[(b)].text | Ἔνοχός ἐστι. | Ἔνοχος ἔσται. |
| 0261 | commentary[1].french_commentary | … a cité ailleurs Capitolin, qui remarqueque l'Empereur Macrin faisait brûler vif… | … a cité ailleurs Capitolin, qui remarque que l'Empereur Macrin faisait brûler vif… |
| 0261 | commentary[1].verse_ref | 10 | 10 |
| 0261 | footnotes[(c)].text | …on, livre Sur Joseph. Voyez Selden, De l’épouse hébraïque, livre 3, chapitre 12. | …on, livre Sur Joseph. Voyez Selden, De l'épouse hébraïque, livre 3, chapitre 12. |
| 0262 | commentary[1].french_commentary | après leur confession, ou leur conviction… | près leur confession, ou leur conviction… |
| 0263 | commentary[1].verse_ref | 11 | 11 |
| 0263 | commentary[2].verse_ref | 12 | 12 |
| 0263 | commentary[3].verse_ref | 14 | 14 |
| 0263 | commentary[4].verse_ref | 15 | 15 |
| 0263 | verses[13].latin | …fœmineo, uterque operatus est nefas, morie moriantur : sit sanguis eorum super eo… | …fœmineo, uterque operatus est nefas, morte moriantur : sit sanguis eorum super eo… |
| 0264 | commentary[3].french_commentary | … de l'Original, qui signifie communément ; miséricorde et bonté, marque ici tout a… | … de l'Original, qui signifie communément, miséricorde et bonté, marque ici tout a… |
| 0264 | verses[17].latin | …s suæ, et viderit turpitudinem ejus, illique conspexerit fratris ignominiam, nefa… | …s suæ, et viderit turpitudinem ejus, illaque conspexerit fratris ignominiam, nefa… |
| 0266 | commentary[1].verse_ref | 20 | 20 |
| 0266 | commentary[2].latin_quote | SEPARATE ERGO ET VOS IUMENTUM MUNDUM AB IMMUNDO. | SEPARATE ERGO ET VOS JUMENTUM MUNDUM AB IMMUNDO. |
| 0266 | commentary[2].verse_ref | 25 | 25 |
| 0266 | verses[24].latin | …o Dominus Deus vester, qui separavi vos a cæteris populis. | …o Dominus Deus vester, qui separavi vos à cæteris populis. |
| 0266 | verses[25].latin | …dum ab immundo, et avem mundam ab immunda : ne polluatis animas vestras in pecore et avibus, et cunctis quæ moventur in terra, et quæ vobis ostendi esse polluta. | …dum ab immundo, et avem mundam ab immundâ : ne polluatis animas vestras in pecore et avibus, et cunctis quæ moventur in terrâ ; et quæ vobis ostendi esse polluta. |
| 0266 | verses[26].latin | …anctus sum ego Dominus, et separavi vos a cæteris populis, ut essetis mei. | …anctus sum ego Dominus, et separavi vos à cæteris populis, ut essetis mei. |
| 0267 | commentary[3].french_commentary | …mais encore du cadavre :^{(c)} _Nomen restrictis animæ etiam corpus accepit animâ dest… | …mais encore du cadavre :^{(c)} _Nomen rectricis animæ etiam corpus accepit animâ dest… |
| 0268 | commentary[1].french_commentary | …jà rapporté des preuves au chapitre 10:6 Porphyre^{(a)} demandait à Anébon proph… | …jà rapporté des preuves au chapitre 10:6. Porphyre^{(a)} demandait à Anébon proph… |
| 0268 | footnotes[(a)].text | … ταράττει τὸν ἱεροσκόπον. Porphyre, De l’abstinence, livre 2, page 215, édition d… | … ταράττει τὸν ἱεροσκόπον. Porphyre, De l'abstinence, livre 2, page 215, édition d… |
| 0270 | verses[5].french | Les Prêtres ne raseront ni leur tête ; ni leur barbe ; et ils ne feront point … | Les Prêtres ne raseront ni leur tête, ni leur barbe ; et ils ne feront point … |
| 0272 | commentary[2].latin_quote | …LIA SI DEPREHENSA FUERIT IN STUPRO FLAMMJS EXURETUR. | …LIA SI DEPREHENSA FUERIT IN STUPRO FLAMMIS EXURETUR. |
| 0272 | verses[10].latin | …nus in Sacerdotio consecratæ sunt, vestibusque est sanctis vestitus, caput suum non discooperiet, vestime… | …nus in Sacerdotio consecratæ sunt, vestitusque est sanctis vestibus, caput suum non discooperiet, vestime… |
| 0273 | commentary[2].latin_quote | AD OMNEM MORTUUM NON INGREDIETUR OMNINO. | AD OMNEM MORTUUM NON INGREDIETUR OMNINÒ. |
| 0273 | verses[11].latin | …t ad omnem mortuum non ingredietur omnino ; super patre quoque suo et matre non c… | …t ad omnem mortuum non ingredietur omninò ; super patre quoque suo et matre non c… |
| 0275 | commentary[1].french_commentary | …est pas ; savoir, qu'il fallait que ce fut le grand-Prêtre lui-même, qui fit brûler cet encens. | …est pas ; savoir, qu'il fallait que ce fût le grand-Prêtre lui-même, qui fît brûler cet encens. |
| 0275 | commentary[2].french_commentary | … répudier après l'avoir épousée, dit Joseph.^{(a)} Il ne lui était pas permis d'avoir plus d'une femme, selon les Rabbins.^{(b)} Et quant à ce qu'on lit dans les Paralipomènes,^{(c)} que le grand-Prêtre Joiada avait deux femmes ; l'on répond : 1°. Qu'il n'est pas constant que Joiada ait été grand-Prêtre. 2°. On dit qu'il eut deux femmes successivement, mais non pas tout ensemble et à la fois. 3°. Qu'il put avant que d'être élevé à la souveraine sacrificature, épouser deux femmes ; mais qu'il fut obligé d'en répudier une avant la fête de l'Expiation ; car il était absolument défendu au grand-Prêtre d'avoir deux femmes durant cette solennité. L'épouse du grand-Prêtre devait être de la race d'Israël, verset 14. _Puellam de populo suo._ Elle ne pouvait être, ni étrangère, ni d'une autre Religion ; ce qui était permis aux autres Israélites, avec de certaines exceptions. Philon le Juif^{(d)} veut qu'elle soit de la race des Prêtres. Et c'est peut-être ce qu'ont voulu marquer les Septante,^{(e)} en ajoutant ici : _de sa race_, comme une explication de ce qui est dit au verset 14. _et de son peuple_ ; et c'est ce qu'a voulu dire la Vulgate,^{(f)} qui met au verset 15. _Ne commisceat stirpem generis sui_ : _Qu'il ne mêle point sa race._ Mais les Rabbins et les commentateurs n'exigent point cette condition. Ils enseignent de plus, que le grand-Prêtre n'est pas tenu d'épouser la veuve de son frère mort sans enfants,^{(g)} et qu'il ne doit prendre pour femme, qu'une fille vierge, au-dessus de douze ans et demi. Démosthène,^{(h)} dans l'Oraison contre Nérée, dit que Thésée ordonna que le Roi qui était crée seulement pour les sacrifices chez les … | … répudier après l'avoir épousée, dit Josèphe.^{(a)} Il ne lui était pas permis d'avoir plus d'une femme, selon les Rabbins.^{(b)} Et quant à ce qu'on lit dans les Paralipomènes,^{(c)} que le grand-Prêtre Joiada avait deux femmes ; l'on répond : 1°. Qu'il n'est pas constant que Joiada ait été grand-Prêtre. 2°. On dit qu'il eut deux femmes successivement, mais non pas tout ensemble et à la fois. 3°. Qu'il put avant que d'être élevé à la souveraine sacrificature, épouser deux femmes ; mais qu'il fut obligé d'en répudier une avant la fête de l'Expiation ; car il était absolument défendu au grand-Prêtre d'avoir deux femmes durant cette solennité. L'épouse du grand-Prêtre devait être de la race d'Israël, verset 14. _Puellam de populo suo._ Elle ne pouvait être, ni étrangère, ni d'une autre Religion ; ce qui était permis aux autres Israélites, avec de certaines exceptions. Philon le Juif^{(d)} veut qu'elle soit de la race des Prêtres. Et c'est peut-être ce qu'ont voulu marquer les Septante,^{(e)} en ajoutant ici : _de sa race_, comme une explication de ce qui est dit au verset 14. _et de son peuple_ ; et c'est ce qu'a voulu dire la Vulgate,^{(f)} qui met au verset 15. _Ne commisceat stirpem generis sui_ : _Qu'il ne mêle point sa race._ Mais les Rabbins et les commentateurs n'exigent point cette condition. Ils enseignent de plus, que le grand-Prêtre n'est pas tenu d'épouser la veuve de son frère mort sans enfants,^{(g)} et qu'il ne doit prendre pour femme, qu'une fille vierge, au-dessus de douze ans et demi. Démosthène,^{(h)} dans l'Oraison contre Nérée, dit que Thésée ordonna que le Roi qui était créé seulement pour les sacrifices chez les … |
| 0277 | commentary[1].verse_ref | 14 | 14 |
| 0277 | commentary[2].verse_ref | 15 | 15 |
| 0277 | commentary[3].verse_ref | 17 | 17 |
| 0277 | commentary[4].verse_ref | 17 | 17 |
| 0277 | commentary[5].latin_quote | SI GLAUDUS, SI PARVO, VEL GRANDI, VEL TORTO … | SI CLAUDUS, SI PARVO, VEL GRANDI, VEL TORTO … |
| 0277 | commentary[5].verse_ref | 18 | 18 |
| 0278 | commentary[1].verse_ref | 18 | 18 |
| 0278 | commentary[2].verse_ref | 20 | 20 |
| 0278 | commentary[3].verse_ref | 20 | 20 |
| 0278 | footnotes[(a)].text | גבן gibbon. | גבן gibben. |
| 0279 | commentary[3].latin_quote | SI JUGIEM SCABIEM, ETC. | SI JUGEM SCABIEM, ETC. |
| 0281 | commentary[1].verse_ref | 3 | 3 |
| 0281 | commentary[2].verse_ref | 4 | 4 |
| 0281 | commentary[3].verse_ref | 4 | 4 |
| 0281 | verses[6].latin | Immundus erit usque ad vesperam, et non vescetur his quæ sanctificata … | Immundus erit usque ad vesperum, et non vescetur his quæ sanctificata … |
| 0282 | verses[10].latin | …nus Sacerdotis, et mercenarius non vescetur ex eis. | …nus Sacerdotis, et mercenarius non vescentur ex eis. |
| 0282 | verses[9].latin | …t peccato, et moriantur in Sanctuario, cum polluerint illud : ego sum Dominus, qu… | …t peccato, et moriantur in Sanctuario, cùm polluerint illud : ego sum Dominus, qu… |
| 0283 | commentary[1].verse_ref | 10 | 10 |
| 0283 | commentary[2].verse_ref | 12 | 12 |
| 0283 | commentary[3].verse_ref | 13 | 13 |
| 0283 | commentary[4].verse_ref | 13 | 13 |
| 0283 | verses[11].latin | …m Sacerdos emerit, et qui vernaculus domus ejus fuerit, hi comedent ex eis. | …m Sacerdos emerit, et qui vernaculus domûs ejus fuerit, hi comedent ex eis. |
| 0284 | commentary[1].verse_ref | 13 | 13 |
| 0284 | commentary[2].french_translation | Il restituera tout ce qu'il aura consommé, en y ajoutant la cinquième partie. | Il restituera tout ce qu'il aura consumé, en y ajoutant la cinquième partie. |
| 0284 | commentary[2].verse_ref | 14 | 14 |
| 0284 | commentary[3].verse_ref | 14 | 14 |
| 0284 | commentary[4].french_commentary | …u Tabernacle ; elles y doivent être consommées par eux seuls. Mais la liaison qu'a… | …u Tabernacle ; elles y doivent être consumées par eux seuls. Mais la liaison qu'a… |
| 0284 | commentary[4].latin_quote | … CONTAMINABUNT SANCTIFICATA FILIORUM ISRÆL. | … CONTAMINABUNT SANCTIFICATA FILIORUM ISRAEL. |
| 0284 | commentary[4].verse_ref | 15 | 15 |
| 0284 | verses[14].french | …iées, restituera tout ce qu'il aura consommé, en y ajoutant la cinquième partie, q… | …iées, restituera tout ce qu'il aura consumé, en y ajoutant la cinquième partie, q… |
| 0284 | verses[15].latin | …contaminabunt sanctificata filiorum Israel, quæ offerunt Domino, | …contaminabunt sanctificata filiorum Israël, quæ offerunt Domino, |
| 0285 | commentary[3].latin_quote | HOMO DE DOMO ISRÆL, VEL DE ADVENIS, QUI OBTULERIT OBLATIO… | HOMO DE DOMO ISRAEL, VEL DE ADVENIS, QUI OBTULERIT OBLATIO… |
| 0285 | footnotes[(b)].text | … chaldéens, les Septante, le Syriaque, l’Arabe. | … chaldéens, les Septante, le Syriaque, l'Arabe. |
| 0285 | verses[16].latin | Ne forte sustineant iniquitatem delicti sui, cum sanctificata comederint : ego Dominus … | Ne fortè sustineant iniquitatem delicti sui, cùm sanctificata comederint : ego Dominus … |
| 0285 | verses[18].latin | …ns, vel sponte offerens, quidquid illud : obtulerit in holocaustum Domini, | …ns, vel sponte offerens, quidquid illud obtulerit in holocaustum Domini, |
| 0286 | commentary[1].french_commentary | …aux qu'on apportait sur les épaules, ne suffisaient pas, et n'étaient pas agréables a… | …aux qu'on apportait sur les épaules, ne réussissaient pas, et n'étaient pas agréables a… |
| 0286 | verses[21].latin | …, vel sponte offerens : tam de bobus, quam de ovibus, immaculatum offeret, ut acc… | …, vel sponte offerens : tam de bobus, quàm de ovibus, immaculatum offeret, ut acc… |
| 0287 | commentary[1].french_commentary | …. Onkelos^{(b)} et Vatable : _concisum_ ; _s'il est coupé_. Eugubin : _elisum_, _… | …. Onkelos^{(b)} et Vatable : _concisum_ : _s'il est coupé_. Eugubin : _elisum_, _… |
| 0287 | verses[23].latin | Bovem et ovem, aure et cauda amputatis, voluntarie offerre potes, votum autem ex eis solvi… | Bovem et ovem, aure et caudâ amputatis, voluntariè offerre potes, votum autem ex eis solvi… |
| 0288 | commentary[3].latin_quote | ET IN TERRA VESTRA HÆC OMNINO NE FACIATIS. | ET IN TERRA VESTRA HÆC OMNINÒ NE FACIATIS. |
| 0288 | footnotes[(d)].text | …e titre Chagiga, chapitre 2 ; Moïse Mikolzi, Précepte négatif 120 ; Maïmonide, Ha… | …e titre Chagiga, chapitre 2 ; Moïse Mikotzi, Précepte négatif 120 ; Maïmonide, Ha… |
| 0289 | footnotes[(a)].text | …daïques, livre 18, chapitre 7, et livre 2, chapitre 8 ; Philon, De la légation à … | …daïques, livre 18, chapitre 7, et livre 11, chapitre 8 ; Philon, De la légation à … |
| 0290 | verses[27].latin | Bos, ovis, et capra, cum genita fuerint, septem diebus erunt su… | Bos, ovis, et capra, cùm genita fuerint, septem diebus erunt su… |
| 0290 | verses[28].latin | …illa bos, sive ovis, non immolabuntur una die cum fœtibus suis. | …illa bos, sive ovis, non immolabuntur unâ die cum fœtibus suis. |
| 0290 | verses[32].french | …: Je suis le Seigneur qui vous sanctifie. | …: Je suis le Seigneur qui vous sanctifie, |
| 0291 | verses[4].french | Voici donc les fêtes du Seigneur qui. seront saintes, que vous devez célébrer… | Voici donc les fêtes du Seigneur qui seront saintes, que vous devez célébrer… |
| 0292 | commentary[1].verse_ref | 5 | 5 |
| 0292 | commentary[2].verse_ref | 8 | 8 |
| 0292 | commentary[3].verse_ref | 8 | 8 |
| 0292 | commentary[4].verse_ref | 8 | 8 |
| 0292 | verses[10].french | Parlez aux enfants d'Israël, et ditesleur : Lorsque vous serez entrés dans la… | Parlez aux enfants d'Israël, et dites-leur : Lorsque vous serez entrés dans la… |
| 0292 | verses[10].latin | …quere filiis Israel, et dices ad eos : Cum ingressi fueritis terram, quam ego dab… | …quere filiis Israel, et dices ad eos : Cùm ingressi fueritis terram, quam ego dab… |
| 0292 | verses[6].latin | Et quinta decima die mensis hujus, solemnitas azymorum D… | Et quintâ decimâ die mensis hujus, solemnitas azymorum D… |
| 0292 | verses[8].latin | …ptimus erit celebrior et sanctior ; nullumque servile opus facietis in eo : | …ptimus erit celebrior et sanctior ; nullúmque servile opus facietis in eo : |
| 0292 | verses[9].latin | Locutusque est Dominus ad Moysen, dicens : | Locutúsque est Dominus ad Moysen, dicens : |
| 0293 | commentary[2].french_commentary | …i pour l'offrande de la gerbe, ou du gomer de grains des prémices. L'Écriture ne … | …i pour l'offrande de la gerbe, ou du gomor de grains des prémices. L'Écriture ne … |
| 0294 | commentary[1].french_commentary | …nt tout d'un coup détruits, sans qu'on vit aucun reste ni de leurs villes, ni de … | …nt tout d'un coup détruits, sans qu'on vît aucun reste ni de leurs villes, ni de … |
| 0295 | verses[13].latin | … conspersæ oleo in incensum Domini, odoremque suavissimum : liba quoque vini, qua… | … conspersæ oleo in incensum Domini, odorémque suavissimum : liba quoque vini, qua… |
| 0296 | commentary[4].french_commentary | …le des Juifs et des Hellénistes, _Sabbatum_, signifie une semaine. Tous les jour… | …le des Juifs et des Hellénistes, _Sabbathum_, signifie une semaine. Tous les jour… |
| 0296 | verses[14].latin | Panem, et polentam, et pultes non comederis ex segete, usque ad diem qua offeretis ex ea Deo vestro. Præceptum e… | Panem, et polentam, et pultes non comedetis ex segete, usque ad diem quâ offeretis ex ea Deo vestro. Præceptum e… |
| 0297 | commentary[1].verse_ref | 15 | 15 |
| 0297 | commentary[2].french_commentary | …de deux pains. Les termes de l'original ; _Ex omnibus habitaculis vestris_, ne dé… | …de deux pains. Les termes de l'original : _Ex omnibus habitaculis vestris_, ne dé… |
| 0297 | commentary[2].verse_ref | 16 | 16 |
| 0297 | verses[17].latin | …entatæ, quos coquetis in primitias Domino. | …entatæ, quos coquetis in primitias Domini. |
| 0298 | commentary[1].verse_ref | 16 | 16 |
| 0298 | commentary[2].verse_ref | 18 | 18 |
| 0298 | commentary[3].verse_ref | 20 | 20 |
| 0298 | verses[18].french | …n veau pris du troupeau, et deux béliers ; et seront offerts en holocauste, avec les … | …n veau pris du troupeau, et deux béliers, qui seront offerts en holocauste, avec les … |
| 0300 | commentary[1].french_commentary | …sur le mont Sinaï, lorsque Dieu y donna La Loi à Moïse. Les Rabbins assurent, que… | …sur le mont Sinaï, lorsque Dieu y donna la Loi à Moïse. Les Rabbins assurent, que… |
| 0300 | commentary[2].french_commentary | Voyez le chapitre 26:29 et Nombres chapitre 29. | Voyez le chapitre 16:29 et Nombres chapitre 29. |
| 0301 | commentary[1].verse_ref | 28 | 28 |
| 0301 | commentary[2].french_commentary | …comptaient d'un soir à l'autre.^{(a)} L'église dans son Office, suit encore cette… | …comptaient d'un soir à l'autre.^{(a)} L'Église dans son Office, suit encore cette… |
| 0301 | commentary[2].verse_ref | 32 | 32 |
| 0301 | commentary[3].verse_ref | 34 | 34 |
| 0302 | commentary[1].verse_ref | 34 | 34 |
| 0302 | commentary[2].verse_ref | 36 | 36 |
| 0302 | verses[36].latin | …um Domino : est enim cœtus atque collectæ : omne opus servile non facietis in eo. | …um Domino : est enim cœtus atque collecta : omne opus servile non facietis in eo. |
| 0306 | commentary[1].verse_ref | 40 | 40 |
| 0306 | commentary[2].verse_ref | 42 | 42 |
| 0306 | commentary[3].latin_quote | PRÆCIPE FILIIS ISRÆL. | PRÆCIPE FILIIS ISRAEL. |
| 0306 | commentary[3].verse_ref | 2 | 2 |
| 0306 | verses[43].latin | Ut discant posteri vestri, quod in Tabernaculis habitare fecerim filios Israel, cum educerem eos de terra Ægypti. Ego Dominus Deus vester. | Ut discant posteri vestri, quòd in Tabernaculis habitare fecerim filios Israel, cùm educerem eos de terrâ Ægypti. Ego Dominus Deus vester. |
| 0306 | verses[44].latin | Locutusque est Moyses super solemnitatibus Dom… | Locutúsque est Moyses super solemnitatibus Dom… |
| 0307 | verses[3].latin | …re usque ad mane coram Domino, cultu ritque perpetuo in generationibus vestris. | …re usque ad mane coram Domino, cultu rituque perpetuo in generationibus vestris. |
| 0308 | commentary[2].latin_quote | SUSCEPTI A FILIIS ISRÆL FOEDERE PERPETUO : | SUSCEPTI A FILIIS ISRAEL FOEDERE PERPETUO : |
| 0308 | commentary[3].french_commentary | …ith_, fille de Dabri, de la Tribu de Daniel Les Rabbins croient que cet homme qui b… | …ith_, fille de Dabri, de la Tribu de Dan. Les Rabbins croient que cet homme qui b… |
| 0308 | commentary[3].latin_quote | FILIUS MULIERIS ISRÆLITIDIS. | FILIUS MULIERIS ISRAELITIDIS. |
| 0308 | verses[10].latin | …l, jurgatus est in castris cum viro Israelitica. | …l, jurgatus est in castris cum viro Israëlitâ. |
| 0309 | commentary[2].latin_quote | CUMQUE BLASPHEMASSET NOMEN, ET MALEDIXISSE… | CÚMQUE BLASPHEMASSET NOMEN, ET MALEDIXISSE… |
| 0309 | verses[11].latin | Cumque blasphemasset nomen, et maledixisse… | Cúmque blasphemasset nomen, et maledixisse… |
| 0311 | commentary[3].french_commentary | …massent à blasphémer contre le vrai Dieu ; dont le Nom est toujours sacré, auguste… | …massent à blasphémer contre le vrai Dieu, dont le Nom est toujours sacré, auguste… |
| 0311 | verses[18].latin | …reddet vicarium, id est, animam pro anima. | …reddet vicarium, id est, animam pro animâ. |
| 0312 | commentary[1].french_commentary | …st dit ailleurs : Son sang sera sur lui ; _Sanguis ejus super eum_. Ce qui persua… | …st dit ailleurs : Son sang sera sur lui : _Sanguis ejus super eum_. Ce qui persua… |
| 0313 | commentary[2].latin_quote | ÆQUUM IUDICIUM SIT INTER VOS, SIVE PEREGRINUS, … | ÆQUUM JUDICIUM SIT INTER VOS, SIVE PEREGRINUS, … |
| 0314 | commentary[1].verse_ref | 2 | 2 |
| 0314 | verses[2].french | Parlez aux enfants d'Israël, et ditesleur : Quand vous serez entrés dans la t… | Parlez aux enfants d'Israël, et dites-leur : Quand vous serez entrés dans la t… |
| 0314 | verses[2].latin | …ritis terram quam ego dabo vobis, sabbatizes Sabbathum Domino. | …ritis terram quam ego dabo vobis, sabbathises Sabbathum Domino. |
| 0315 | commentary[3].french_commentary | …émices au Seigneur. L'Hébreu à la lettre.^{(b)} _Vous ne vendangerez point les ra… | …émices au Seigneur. L'Hébreu à la lettre :^{(b)} _Vous ne vendangerez point les ra… |
| 0315 | verses[5].latin | …liges quasi vindemiam : annus enim requisitionis terræ est : | …liges quasi vindemiam : annus enim requietionis terræ est : |
| 0316 | verses[9].latin | Et clanges buccina, mense septimo, decima die mensis, propitiationis tempore, in … | Et clanges buccinâ, mense septimo, decimâ die mensis, propitiationis tempore, in … |
| 0317 | verses[10].latin | …atoribus terræ tuæ : ipse est enim jubileus. Revertetur homo ad possessionem suam… | …atoribus terræ tuæ : ipse est enim jubilæus. Revertetur homo ad possessionem suam… |
| 0318 | commentary[1].french_commentary | …e Dieu y donna sa Loi à Moïse. On entendait alors des sons éclatants semblables à ceux d'une trompette. Philon^{(e)} appelle cette fête, _Jérôménie_ ; c'est-à-dire le saint Mois, et il dit qu'on y sonnait de la trompette dans le temps qu'on présentait les victimes au Temple. L'année du Jubilé se commençait au premier jour du premier mois de l'année civile, vers l'Équinoxe d'Automne ; mais on ne mettait les esclaves en liberté, et l'on ne restituait les champs à leurs premiers maîtres, qu'au dixième jour du même mois, auquel on faisait la fête de l'Expiation générale, comme pour se disposer à bien commencer l'année ; c'était seulement ce jour-là qu'on publiait la liberté et la rémission pour les esclaves et les débiteurs, et qu"on annonçait la communauté des biens et … | …e Dieu y donna sa Loi à Moïse. On entendit alors des sons éclatants semblables à ceux d'une trompette. Philon^{(e)} appelle cette fête, _Jérôménie_ ; c'est-à-dire le saint Mois, et il dit qu'on y sonnait de la trompette dans le temps qu'on présentait les victimes au Temple. L'année du Jubilé se commençait au premier jour du premier mois de l'année civile, vers l'Équinoxe d'Automne ; mais on ne mettait les esclaves en liberté, et l'on ne restituait les champs à leurs premiers maîtres, qu'au dixième jour du même mois, auquel on faisait la fête de l'Expiation générale, comme pour se disposer à bien commencer l'année ; c'était seulement ce jour-là qu'on publiait la liberté et la rémission pour les esclaves et les débiteurs, et qu'on annonçait la communauté des biens et … |
| 0321 | commentary[1].verse_ref | 14 | 14 |
| 0321 | commentary[2].french_commentary | …année. On ne semait pas dès ce temps-là et durant toute la septième année, on ne… | …année. On ne semait pas dès ce temps-là ; et durant toute la septième année, on ne… |
| 0321 | commentary[2].verse_ref | 21 | 21 |
| 0322 | commentary[1].french_commentary | …toujours, sans que le premier maître y put jamais rentrer. La raison de ces deux … | …toujours, sans que le premier maître y pût jamais rentrer. La raison de ces deux … |
| 0322 | commentary[1].verse_ref | 23 | 23 |
| 0322 | commentary[2].verse_ref | 24 | 24 |
| 0322 | verses[26].french | S'il n'a point de proches parents, et qu'… | Que s'il n'a point de proches parents, et qu'… |
| 0325 | commentary[1].verse_ref | 32 | 32 |
| 0325 | commentary[2].verse_ref | 34 | 34 |
| 0325 | commentary[3].verse_ref | 35 | 35 |
| 0325 | footnotes[(b)].text | … Jérémie 32:7 Suburbana sacerdotum nullis alii poterant venundari, usque ad annum… | … Jérémie 32:7 Suburbana sacerdotum nulli alii poterant venundari, usque ad annum… |
| 0328 | verses[46].latin | …rnum : fratres autem vestros filios Israel, ne opprimatis per potentiam. | …rnum : fratres autem vestros filios Israël, ne opprimatis per potentiam. |
| 0329 | commentary[1].verse_ref | 49 | 49 |
| 0329 | commentary[2].verse_ref | 50 | 50 |
| 0329 | verses[50].latin | Supputatis duntaxat annis, a tempore venditionis suæ, usque ad annum Jubilæum ; et pecunia, qua venditus fuerat, juxta annorum numerum, et rationem mercenarii, supputata. | Supputatis duntaxat annis, à tempore venditionis suæ, usque ad annum Jubilæum ; et pecuniâ, quâ venditus fuerat, juxta annorum numerum, et rationem mercenarii, supputatâ. |
| 0329 | verses[51].latin | …, qui remanent usque ad Jubilæum, secundum hos reddet et pretium. | …, qui remanent usque ad Jubilæum, secundùm hos reddet et pretium. |
| 0330 | commentary[1].verse_ref | 50 | 50 |
| 0330 | commentary[2].verse_ref | 1 | 1 |
| 0330 | verses[1].latin | … Non facietis vobis idolum, et sculptile nec titulos erigetis, nec insignem lapi… | … Non facietis vobis idolum, et sculptile, nec titulos erigetis, nec insignem lapi… |
| 0334 | commentary[2].french_translation | J'ai brisé les chaînes dont votre cou était chargé, et je vous ai fait marche… | J'ai brisé les chaînes dont votre col était chargé, et je vous ai fait marche… |
| 0334 | verses[13].french | …, qui ai brisé les chaînes dont votre cou était chargé, qui vous ai relevé, et qu… | …, qui ai brisé les chaînes dont votre col était chargé, qui vous ai relevé, et qu… |
| 0335 | commentary[2].french_commentary | …ptante :^{(b)} _Je vous punirai par une suite précipitée, par l'indigence,_ ou pa… | …ptante :^{(b)} _Je vous punirai par une fuite précipitée, par l'indigence,_ ou pa… |
| 0336 | commentary[2].french_translation | Je vous châtirai encore sept fois davantage. | Je vous châtierai encore sept fois davantage. |
| 0336 | footnotes[(b)].text | שחפת | השחפת |
| 0336 | verses[18].french | Que si après cela même vous ne m'obéissiez point, je vous châtierai encore sept … | Que si après cela même vous ne m'obéissez point, je vous châtierai encore sept … |
| 0340 | verses[31].french | Que je changerai vos villes en solitude ; je ferai de vos sanctuaires des lieux… | Que je changerai vos villes en solitudes ; je ferai de vos sanctuaires des lieux… |
| 0340 | verses[31].latin | In tantum ut urbes vestras redigam in solitudinem, et deserta faciam Sanctuaria vestra : nec recipiam ultra odorem suavissimum. | In tantùm ut urbes vestras redigam in solitudinem, et deserta faciam Sanctuaria vestra : nec recipiam ultrà odorem suavissimum. |
| 0340 | verses[32].latin | … et stupebunt super ea inimici vestri, cum habitatores illius fuerint. | … et stupebunt super ea inimici vestri, cùm habitatores illius fuerint. |
| 0341 | commentary[1].verse_ref | 32 | 32 |
| 0341 | commentary[2].verse_ref | 34 | 34 |
| 0341 | commentary[3].verse_ref | 34 | 34 |
| 0341 | verses[35].latin | Quando fueritis in terra hostili, sabbathizabit, et requiescet in Sabbatis solitudinis suæ, eo quod non requieverit in Sabbathis vestris, quando habitabatis in ea. | Quando fueritis in terrâ hostili, sabbathizabit, et requiescet in Sabbathis solitudinis suæ, eò quòd non requieverit in Sabbathis vestris, quando habitabatis in eâ. |
| 0342 | footnotes[(a)].text | מרך Les Septante. Δειλίαν. | מרך Les Septante. Δουλείαν. |
| 0342 | footnotes[(b)].text | Δειλίαν. Ainsi lisent les Bibles d’Anvers et de Paris et saint Augustin : S… | Δειλίαν. Ainsi lisent les Bibles d'Anvers et de Paris et saint Augustin : S… |
| 0346 | commentary[1].verse_ref | 2 | 2 |
| 0346 | commentary[2].verse_ref | 9 | 9 |
| 0346 | verses[10].french | …ée, et celle qui aura été substituée en la place, seront consacrées au Seigneur. | …ée, et celle qui aura été substituée en sa place, seront consacrées au Seigneur. |
| 0347 | commentary[1].verse_ref | 9 | 9 |
| 0347 | commentary[2].verse_ref | 11 | 11 |
| 0347 | commentary[3].verse_ref | 13 | 13 |
| 0347 | commentary[4].verse_ref | 14 | 14 |
| 0347 | verses[11].latin | …d immolari Domino non potest, si quis vouerit, adducetur ante Sacerdotem : | …d immolari Domino non potest, si quis voverit, adducetur ante Sacerdotem : |
| 0347 | verses[12].latin | …dicans utrum bonum, an malum sit, statuer pretium. | …dicans utrum bonum, an malum sit, statuet pretium. |
| 0347 | verses[14].latin | …it Domino, considerabit eam Sacerdos utrum bona an mala sit, et juxta pretium, qu… | …it Domino, considerabit eam Sacerdos utrùm bona an mala sit, et juxta pretium, qu… |
| 0347 | verses[15].latin | …, dabit quintam partem æstimationis supra, et habebit domum. | …, dabit quintam partem æstimationis suprà, et habebit domum. |
| 0349 | commentary[1].french_commentary | …'Hébreu met, _chomer_, au lieu de, _modiam_. Le Chaldéen, le Syriaque, l'Arabe, l… | …'Hébreu met, _chomer_, au lieu de, _modium_. Le Chaldéen, le Syriaque, l'Arabe, l… |
| 0349 | commentary[1].verse_ref | 16 | 16 |
| 0349 | commentary[2].verse_ref | 19 | 19 |
| 0349 | commentary[3].verse_ref | 20 | 20 |
| 0349 | verses[18].latin | Sin autem potest aliquantum temporis : supputabit Sace… | Sin autem post aliquantum temporis : supputabit Sace… |
| 0350 | commentary[1].verse_ref | 20 | 20 |
| 0350 | commentary[2].french_commentary | …e au Seigneur, c'est un champ d'anathème_ C'est-à-dire, il est dévoué à Dieu, en… | …e au Seigneur, c'est un champ d'anathème._ C'est-à-dire, il est dévoué à Dieu, en… |
| 0350 | commentary[2].verse_ref | 21 | 21 |
| 0350 | commentary[3].verse_ref | 25 | 25 |
| 0350 | commentary[4].verse_ref | 26 | 26 |
| 0350 | verses[24].latin | In Jubileo autem revertetur ad priorem dominum, q… | In Jubilæo autem revertetur ad priorem dominum, q… |
| 0350 | verses[26].latin | …t, nemo sanctificare poterit, et vovere sive bos, sive ovis fuerit, Domini sunt. | …t, nemo sanctificare poterit, et vovere : sive bos, sive ovis fuerit, Domini sunt. |
| 0353 | commentary[1].verse_ref | 29 | 29 |
| 0353 | commentary[2].french_commentary | …tablit des inspecteurs,^{(f)} nommés, _Nemanim_, pour avoir soin de les recueillir. Maïmonide^{(g)} assure que depuis la seconde dédicace du Temple par Judas Machabée, on ne donna plus certaines décimes, dont on parlera ci-après ; on se contentait de donner les prémices,… | …tablit des inspecteurs,^{(f)} nommés, _Némanim_, pour avoir soin de les recueillir. Maïmonide^{(g)} assure que depuis la seconde dédicace du Temple par Judas Machabée, on ne donna plus certaines décimes, dont on parlera ci-après ; l'on se contentait de donner les prémices,… |
| 0353 | commentary[2].verse_ref | 30 | 30 |
| 0354 | commentary[1].french_commentary | … aux diverses sortes de prémices et de dîmes, voici ce qu'il y a à observer sur cela. 1°. On payait à Dieu les prémices de ces sept sortes de fruits : du froment, de l'orge, des figues, des raisins, des olives, des grenades, des dattes.^{(e)} L'on ne trouve rien de déterminé dans l'Écriture sur la quantité qui se donnait pour les prémices. Les uns croient que cette quantité était laissée à la dévotion de chacun, les autres soutiennent qu'elle était fixée par la coutume, entre la quarantième et la soixantième partie des fruits que les champs rapportaient, ainsi que nous l'avons dit. 2°. On donnait aux Prêtres l'offrande qui est nommée,^{(f)} _Terumah_, _elata oblatio_. C'était du froment, du vin, de l'huile, et de la laine. Les Rabbins enseignent que les plus libéraux donnaient la cinquantième partie de leur revenu ; et les autres la soixantième. 3°. La dîme se prenait sur tout ce qui restait après les prémices et les offrandes payées. L'on apportait les dîmes aux Lévites dans la ville de Jérusal… | … aux diverses sortes de prémices et de décimes, voici ce qu'il y a à observer sur cela. 1°. L'on payait à Dieu les prémices de ces sept sortes de fruits : du froment, de l'orge, des figues, des raisins, des olives, des grenades, des dattes.^{(e)} L'on ne trouve rien de déterminé dans l'Écriture sur la quantité qui se donnait pour les prémices. Les uns croient que cette quantité était laissée à la dévotion de chacun, les autres soutiennent qu'elle était fixée par la coutume, entre la quarantième et la soixantième partie des fruits que les champs rapportaient, ainsi que nous l'avons dit. 2°. On donnait aux Prêtres l'offrande qui est nommée,^{(f)} _Terumah_, _elata oblatio_. C'était du froment, du vin, de l'huile, et de la laine. Les Rabbins enseignent que les plus libéraux donnaient la cinquantième partie de leur revenu ; et les autres la soixantième. 3°. La dîme se prenait sur tout ce qui restait après les prémices et les offrandes payées. L'on apportait les décimes aux Lévites dans la ville de Jérusal… |
| 0354 | commentary[1].verse_ref | 30 | 30 |
| 0354 | footnotes[(b)].text | תבואה | תבואת |
| 0354 | footnotes[(d)].text | L’auteur du Testament des douze patriarche… | L'auteur du Testament des douze patriarche… |
| 0357 | commentary[1].french_commentary | On pourrait rapporter cent autres exemples de cette pratique chez les Grecs. Les Carthaginois avaient coutume d'envoyer à Tyr, dont ils étaient originaires, la dîme de tous leurs biens.^{(a)} Justin^{(b)} remarque qu'ils envoyèrent à Hercule de Tyr la dîme des dépouilles qu'ils avaient prises en Sicile. Et un peu avant la prise de Tyr par Alexandre le Grand, le vaisseau des Carthaginois qui apportait la dîme ordinaire, était arrivé à Tyr.^{(c)} Dès que cette ville se fut un peu rétablie, les Carthaginois continuèrent leur dévotion envers Hercule de Tyr, comme nous l'apprend Polybe.^{(d)} Les peuples d'Italie prirent apparemment des Grecs la coutume de donner la dîme. Les Pélasges^{(e)} qui étaient venus s'établir de la Grèce en Italie, reçurent ordre de l'oracle,^{(f)} d'envoyer leurs dîmes à Apollon de Delphes. On rapportait l'origine de cet usage parmi les Romains, à _Recaran_, qui vivait du temps d'Évander. Caton dans son premier livre des Origines, cité par Macrobe,^{(g)} dit que Mézentius ordonna aux Rutules de lui donner les prémices qu'ils avaient accoutumé de donner aux Dieux. Plutarque^{(h)} fait mention en plus d'un endroit, de la coutume qu'avaient les Romains d'offrir à Hercule la dîme de ce qu'ils avaient gagné. Camillus voua à Apollon la dîme de ce qu'il prendrait sur l'ennemi. Cet usage dura fort longtemps parmi les Romains ; mais il n'était pas d'obligation.^{(i)} _Si decimam quis bonorum vovit, decima non priùs esse in bonis définit, quàm fuerit separata ; et si fortè… | L'on pourrait rapporter cent autres exemples de cette pratique chez les Grecs. Les Carthaginois avaient coutume d'envoyer à Tyr, dont ils étaient originaires, la dîme de tous leurs biens.^{(a)} Justin^{(b)} remarque qu'ils envoyèrent à Hercule de Tyr la dîme des dépouilles qu'ils avaient prises en Sicile. Et un peu avant la prise de Tyr par Alexandre le Grand, le vaisseau des Carthaginois qui apportait la dîme ordinaire, était arrivé à Tyr.^{(c)} Dès que cette ville se fut un peu rétablie, les Carthaginois continuèrent leur dévotion envers Hercule de Tyr, comme nous l'apprend Polybe.^{(d)} Les peuples d'Italie prirent apparemment des Grecs la coutume de donner la dîme. Les Pélasges^{(e)} qui s'étaient venus établir de la Grèce en Italie, reçurent ordre de l'oracle,^{(f)} d'envoyer leurs décimes à Apollon de Delphes. On rapportait l'origine de cet usage parmi les Romains, à _Recaran_, qui vivait du temps d'Évander. Caton dans son premier livre des Origines, cité par Macrobe,^{(g)} dit que Mézentius ordonna aux Rutules de lui donner les prémices qu'ils avaient accoutumé de donner aux Dieux. Plutarque^{(h)} fait mention en plus d'un endroit, de la coutume qu'avaient les Romains d'offrir à Hercule la dîme de ce qu'ils avaient gagné. Camillus voua à Apollon la dîme de ce qu'il prendrait sur l'ennemi. Cet usage dura fort longtemps parmi les Romains ; mais il n'était pas d'obligation.^{(i)} _Si decimam quis bonorum vovit, decima non priùs esse in bonis desinit, quàm fuerit separata ; et si fortè… |
| 0357 | footnotes[(e)].text | Denys d’Halicarnasse, colonne 1. Δεκάτην ἐκπέμψα… | Denys d'Halicarnasse, colonne 1. Δεκάτην ἐκπέμψα… |
| 0357 | footnotes[(f)].text | Cassius, cité par Victor, De l’origine du peuple romain. | Cassius, cité par Victor, De l'origine du peuple romain. |

## d37f10eb2 Levitique: settle the open cards of the review, register the print's errors

42 fields.

| page | field | before | after |
|---|---|---|---|
| 0058 | commentary[1].french_commentary | _ni graisse._ D'autres soutiennent que ce… | ni graisse._ D'autres soutiennent que ce… |
| 0104 | commentary[2].french_commentary | …ies de l'onction sur l'Exode, Chapitre 24, verset 7. | …ies de l'onction sur l'Exode, Chapitre 29, verset 7. |
| 0112 | verses[7].french | …ez sacrifié l'hostie pour le peuple, prié pour lui, ainsi que le Seigneur l'a com… | …ez sacrifié l'hostie pour le peuple, priez pour lui, ainsi que le Seigneur l'a com… |
| 0123 | verses[8].french | Le Seigneur dit Aussi à Aaron : | Le Seigneur dit aussi à Aaron : |
| 0124 | footnotes[(c)].text | Pline, livre 4, chapitre 16. Vinum factitium primum f… | Pline, livre 14, chapitre 16. Vinum factitium primum f… |
| 0127 | commentary[3].french_commentary | et que vous le réconciliez à Dieu | et que vous le réconciliiez à Dieu |
| 0127 | commentary[3].french_translation | …n que vous portiez l'iniquité du peuple, et que vous le réconciliez à Dieu, | …n que vous portiez l'iniquité du peuple, |
| 0136 | commentary[2].french_commentary | …air, et les laisse tomber sur les rocher, pour en pouvoir tirer la moelle, après… | …air, et les laisse tomber sur les rochers, pour en pouvoir tirer la moelle, après… |
| 0141 | commentary[3].french_commentary | …un dans l'Afrique et dans la Syrie. Rabam Maur sur saint Matthieu, dit que l'on t… | …un dans l'Afrique et dans la Syrie. Raban Maur sur saint Matthieu, dit que l'on t… |
| 0163 | footnotes[(c)].text | נהפך שער לבן בבהרת סס. Αὐγάζον. Lucens. Symmaque : Τηλαύγημα. … | נהפך שער לבן בבהרת. Les Septante : Αὐγάζον. Lucens. Symmaque : Τηλαύγημα. … |
| 0168 | footnotes[(i)].text | Voyez 4 Rois 7:3 et suivants. | Voyez 4 Rois 7:3, 8. |
| 0174 | footnotes[(b)].text | Lévitique 15:8. | Lévitique 16:8. |
| 0174 | footnotes[(c)].text | …he, Guerre des Juifs, livre 2, chapitre 40, en grec, page 799. Στασιαστής τις Καισ… | …he, Guerre des Juifs, livre 2, chapitre 11, en grec, page 799. Στασιαστής τις Καισ… |
| 0176 | verses[15].french | …ssi de l'huile du vaisseau dans sa main droite ; | …ssi de l'huile du vaisseau dans sa main gauche ; |
| 0179 | commentary[4].french_commentary | …re s'y transporte. Tout cela fait assez avoir qu'il y avait dans ceci plus de pré… | …re s'y transporte. Tout cela fait assez voir qu'il y avait dans ceci plus de pré… |
| 0192 | verses[4].latin | …a celabit : accingetur zona linea, cidarum lineam imponet capiti : hæc enim vesti… | …a celabit : accingetur zona linea, cidarim lineam imponet capiti : hæc enim vesti… |
| 0204 | verses[19].latin | Aspergatque digito septies, expiet, et sanctific… | Aspergensque digito septies, expiet, et sanctific… |
| 0208 | footnotes[(d)].text | …ême, verset 20. la troisième, Exode 34:2 etc. | …ême, verset 20. la troisième, Exode 34:2, 3 etc. |
| 0242 | commentary[1].french_commentary | …it : et enfin, s'ils demeurent incorrigiles, d'avertir l'Église du tort qui nous… | …it : et enfin, s'ils demeurent incorrigibles, d'avertir l'Église du tort qui nous… |
| 0248 | footnotes[(a)].text | ערלתם את ערלתו את פריו | ערלתם ערלתו את פריו |
| 0249 | footnotes[(k)].text | … divination, livre 1 ; Horace, Odes, 3, 37. | … divination, livre 1 ; Horace, Odes, 3, 27. |
| 0250 | commentary[2].latin_quote | NEQUE IN ROTUNDUM ATTUNDEBITIS COMAM. | NEQUE IN ROTUNDUM ATTONDEBITIS COMAM. |
| 0251 | commentary[1].french_commentary | …ur le Lévitique, explique ainsi _sisoë_.^{(c)} C'est, dit-il, une tresse de cheveux que l'on offrait à _Cronos_, ou à _Saturne_. Les Sarasins portaient cette sorte de b… | …ur le Lévitique, explique ainsi _sisoë_. C'est, dit-il, une tresse de cheveux que l'on offrait à _Cronos_, ou à _Saturne_.^{(c)} Les Sarasins portaient cette sorte de b… |
| 0251 | footnotes[(e)].text | …פאת ראשכם Aquila. Οὐ περικυκλώσεις τὸ κλῆμα τῆς κεφαλῆς σου. Symmaque. Οὐ περιξυρήσετε κύκλῳ τὴν ὄψιν τῆς κεφαλῆς ὑμῶν τὸ φαλί (melius τὸ φαὰθ) τοῦ πώγωνός σου. | …פאת ראשכם Aquila. Οὐ περικυκλώσεις τὸ κλίμα τῆς κεφαλῆς σου. Symmaque. Οὐ περιξυρήσετε κύκλῳ τὴν ὄψιν τῆς κεφαλῆς ὑμῶν τὸ φαλὲ (melius τὸ φαὰθ) τοῦ πώγωνός σου. |
| 0252 | commentary[1].french_commentary | …tement en ce point ; soit que Moïse ne défendît que d'une certaine manière superstitieu… | …tement en ce point ; soit que Moïse ne dût s'entendre que d'une certaine manière superstitieu… |
| 0254 | commentary[2].french_commentary | …s uns dans les mains, les autres sur le Colossiens Philon^{(c)} marque aussi bien claireme… | …s uns dans les mains, les autres sur le col. Philon^{(c)} marque aussi bien claireme… |
| 0255 | commentary[2].french_commentary | …uvent des jeunes hommes prostitués, _effeminati_. Joël reproche aux Juifs, d'avoi… | …uvent des jeunes hommes prostitués, _effœminati_. Joël reproche aux Juifs, d'avoi… |
| 0263 | commentary[3].french_commentary | …suspecte, et les termes de Moïse enferme l'idée d'un homme consumé par le feu mi… | …suspecte, et les termes de Moïse enferment l'idée d'un homme consumé par le feu mi… |
| 0267 | commentary[1].french_commentary | …et de la manière pleine de bonté dont ils les avait séparés des autres Nations, p… | …et de la manière pleine de bonté dont il les avait séparés des autres Nations, p… |
| 0275 | commentary[2].french_commentary | … Joiada avait deux femmes ; l'on répond : 1°. Qu'il n'est pas constant que Joiada ait é… | … Joiada avait deux femmes ; l'on répond premièrement, qu'il n'est pas constant que Joiada ait é… |
| 0299 | commentary[2].french_commentary | …re qu'on en offrît en celle-ci. Nombres chapiters 28 et 29. Toutefois la plupart des comme… | …re qu'on en offrît en celle-ci. Nombres 28 et 29. Toutefois la plupart des comme… |
| 0299 | verses[24].latin | …langentibus tubis, et vocabitur sanctum.^{(a)} | …langentibus tubis, et vocabitur sanctum. |
| 0300 | footnotes[(a)].text | Nombres 29:1 et suivants. | Nombres 29:3 et suivants. |
| 0302 | commentary[1].french_commentary | …t._ _Pars sibi pro rigidis calamos statuèrent columnis ;_ _Desuper extentas imposuêre… | …t._ _Pars sibi pro rigidis calamos statuêre columnis ;_ _Desuper extentas imposuêre… |
| 0318 | footnotes[(f)].text | Maïmonide ; Halachot Schmiita Vejobel, chapitre 10, dans Cunæus, De… | Maïmonide ; Halachot Schemitta Vejobel, chapitre 10, dans Cunæus, De… |
| 0329 | commentary[2].french_commentary | …était obligé de servir pour cent sicles. 2°. Le second sens qu'on peut donner à ce p… | …était obligé de servir pour cent sicles. Le second sens qu'on peut donner à ce p… |
| 0331 | commentary[3].french_commentary | … à qui on attribuait une espèce de vie où de mouvement, et mêmes des oracles. Nou… | … à qui on attribuait une espèce de vie ou de mouvement, et mêmes des oracles. Nou… |
| 0335 | verses[17].latin | Ponam faciam meam contra vos, et corruetis coram ho… | Ponam faciem meam contra vos, et corruetis coram ho… |
| 0338 | commentary[5].french_commentary | …ez insolemment contre moi, je vous châtirai dans la dernière rigueur : Si vous v… | …ez insolemment contre moi, je vous châtierai dans la dernière rigueur : Si vous v… |
| 0338 | verses[28].french | …e l'opposerai à la vôtre : je vous châtirai de sept plaies nouvelles, à cause de… | …e l'opposerai à la vôtre : je vous châtierai de sept plaies nouvelles, à cause de… |
| 0350 | verses[22].latin | …i ager emptus est, et non de possessionem majorum sanctificatus fuerit Domino, | …i ager emptus est, et non de possessione majorum sanctificatus fuerit Domino, |
| 0352 | footnotes[(c)].text | Josué 8. Voyez aussi Nombres 21:2. | Josué 7. Voyez aussi Nombres 21:2. |

## 6c14601d2 Levitique: numbers in the notes read once more on a hundred pages

7 fields.

| page | field | before | after |
|---|---|---|---|
| 0174 | footnotes[(c)].text | …he, Guerre des Juifs, livre 2, chapitre 11, en grec, page 799. Στασιαστής τις Καισ… | …he, Guerre des Juifs, livre 2, chapitre 25, en grec, page 799. Στασιαστής τις Καισ… |
| 0184 | commentary[2].french_commentary | …-après, au verset 31. où il dit que Dieu, veut que son peuple ne souille point so… | …-après, au verset 31. où il dit que Dieu veut que son peuple ne souille point so… |
| 0184 | footnotes[(b)].text | …t noctem flumine purgas. Tibulle, livre 1, Élégie 1 ; Plaute, Aululaire, acte 3, … | …t noctem flumine purgas. Tibulle, livre 2, Élégie 1 ; Plaute, Aululaire, acte 3, … |
| 0255 | footnotes[(b)].text | 3 Rois 14:24. Effæminati fuerunt in terra, fecerúntque omnes abominationes gentium. 4 Rois 23:7. Destruxit ædiculas effæminatorum pro quibus mulieres texebant q… | 3 Rois 14:24. Effœminati fuerunt in terra, fecerúntque omnes abominationes gentium. 4 Rois 23:7. Destruxit ædiculas effœminatorum pro quibus mulieres texebant q… |
| 0273 | footnotes[(c)].text | …he, Guerre des Juifs, livre 2, chapitre 12, page 802 a, b. | …he, Guerre des Juifs, livre 2, chapitre 27, page 802 a, b. |
| 0275 | footnotes[(b)].text | … Babylone ; Maïmonide, Halachot Ischot, § 14 ; Tertullien, livre De l'exhortation… | … Babylone ; Maïmonide, Halachot Ischot, chapitre 14 ; Tertullien, livre De l'exhortation… |
| 0357 | footnotes[(i)].text | …te, livre 1, titre 12, Des promesses, § 1, loi 2. | …te, livre 1, titre 12, Des promesses, § 2, loi 2. |

## c57ddd8af Levitique: seven missing italics in the verses; verse_italics.py finds them

7 fields.

| page | field | before | after |
|---|---|---|---|
| 0074 | verses[6].french | …t le Prêtre priera pour lui, et pour le pardon de son péché. | …t le Prêtre priera pour lui, et pour le _pardon de_ son péché. |
| 0180 | verses[44].french | …lles soient gâtées de ces mêmes taches, il jugera que c'est une lèpre enracinée, et que l… | …lles soient gâtées de ces mêmes taches, _il jugera_ que c'est une lèpre enracinée, et que l… |
| 0209 | verses[32].french | Cette expiation se fera par le grand-Prêtre qui aura reçu l'onction sainte, … | Cette expiation se fera par le _grand_-Prêtre qui aura reçu l'onction sainte, … |
| 0233 | verses[27].french | …outes ces infamies exécrables, et l'ont tout à fait souillée. | …outes ces infamies exécrables, et l'ont _tout à fait_ souillée. |
| 0277 | verses[17].french | Dites ceci à Aaron : Si un homme de votre race se … | Dites _ceci_ à Aaron : Si un homme de votre race se … |
| 0307 | verses[4].french | …ttront tous les jours sur le chandelier d'or très pur, devant le Seigneur. | …ttront tous les jours sur le chandelier _d'or_ très pur, devant le Seigneur. |
| 0338 | verses[28].french | …ôtre : je vous châtierai de sept plaies nouvelles, à cause de vos péchés : | …ôtre : je vous châtierai de sept plaies _nouvelles_, à cause de vos péchés : |
