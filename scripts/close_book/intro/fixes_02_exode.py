"""Exodus: corrections read on the scans, after the rule pass. F: body (old, new), each found once. FN: notes in full."""
import re
def tidy(t):
    t=re.sub(r'\u00a0',' ',t)
    t=re.sub(r"(?<=[^\s;:?!]) ?([;:?!])(?=[\s_^]|$)",r" \1",t)
    t=re.sub(r'(?<=[\w,;.:]) ?(\^\{\(\w\)\})',r'\1',t)
    for a,b in (('Jétro','Jéthro'),('Eliézer','Éliézer'),('Beseléel','Béséléel'),('Hooliab','Ooliab'),('Soccoth','Socoth'),('aussi-tost','aussitôt'),('parce-qu','parce qu'),
                ('sur tout','surtout'),('même-temps','même temps'),("demande-t'il","demande-t-il"),('rassûra','rassura'),('campemens','campements'),
                ('Apprenés','Apprenez'),('souillés poin','souillez poin'),('exclud','exclut'),('rits','rites'),('premiers-nez','premiers-nés'),('regnaient','régnaient'),('Abimélec ','Abimelech '),('Abimélec,','Abimelech,'),('Origènes','Origène')): t=t.replace(a,b)
    return t
C=lambda s:{'(%s)'%m:t for m,t in s.items()}
F={
7:[("en danger de la vie","en danger de sa vie"),("CE Livre est appelé _Exode_, d'un mot Grec, qui signifie la _sortie_ ;","Ce Livre est appelé _Exode_, d'un mot Grec, qui signifie _la sortie_ ;")],
8:[("il change en sa présence la verge","il change en sa présence sa verge"),
   ("et ensuite des mouches ; les animaux furent","et ensuite des mouches, désoler les hommes et les animaux. Les animaux furent"),
   ("au Chapitre XII. les","au Chapitre 12 les"),("dans la fuite de toutes","dans la suite de toutes"),
   ("à Ramesé ; de Ramesé à","à Ramessé ; de Ramessé à"),("dans le Chapitre XVIII. Mais","dans le Chapitre 18. Mais"),
   ("colonne, qui était","colonne, qui était")],
9:[("les Chapitres 21. 22. 23. Moïse","les Chapitres 21, 22, 23. Moïse"),("25. 26. 27. 28. 29. 30. 31. Mais","25, 26, 27, 28, 29, 30, 31. Mais"),
   ("il se manifesta à lui,^{(d)} et lui donna de","il se manifeste à lui,^{(d)} et lui donne de"),
   ("tout brillant de lumière, le peuple","tout brillant de lumière. Le peuple"),
   ("Béséléel et Ooliab","_Béséléel_ et _Ooliab_"),
   ("au milieu de son camp le bruit","au milieu de son camp le bruit"),
   ("qui déclare la guerre et la paix : c'est lui","qui déclare la guerre, c'est lui"),
   ("pour partir, et pour s'arrêter.","pour partir, et pour")],
10:[("appelé une _Théocratie_","appelé _une Théocratie_"),("les prémices et des fruits","les prémices et les dîmes, non seulement des fruits"),
   ("qu'ils égorgent ;^{(d)} ils ne","qu'ils égorgent.^{(d)} Ils ne"),("reconnoissait","reconnaissait"),
   ("avec les Prêtres, pour marquer en quelque sorte la réconciliation et son amitié à","avec ses Prêtres, pour marquer en quelque sorte sa réconciliation et son amitié à"),
   ("comme s'ils recevaient eux-mêmes","comme s'ils recevaient eux-mêmes")],
11:[("_l'Urim et Thummim_","l'_Urim et Thummim_"),
   ("le jugement marque de sa dignité","_le jugement des enfants d'Israël_ ; c'est-à-dire, la marque de sa dignité"),
   ("à cet Urim la","à cet _Urim_ la"),("à leurs frères, soient libres","à leurs frères, sortent libres")],
12:[("frappés de mort, s'ils viennent à fouiller la pureté de mon Tabernacle, qui est au milieu d'eux. Il ordonne","_frappés de mort, s'ils viennent à souiller la pureté de mon Tabernacle, qui est au milieu d'eux._ Il ordonne"),
   ("solennelle, on expie toutes les souillures des enfants d'Israël, commises dans son Tabernacle.^{(a)}","solennelle, _on expie toutes les souillures des enfants d'Israël, commises dans son Tabernacle._^{(a)}"),
   ("crimes sécrets","crimes secrets"),("il police un État ; il donne","il police un État, il donne"),("d'une République ; il descend","d'une République, il descend"),
   ("et de Juge. il tolère","et de Juge. Il tolère"),("Loi nouvelle.\nDans quelques","Loi nouvelle. Dans quelques"),
   ("commander le mal ; comme","commander le mal, comme"),("aucun tort aux Hébreux ; mais Dieu","aucun tort aux Hébreux : mais Dieu"),
   ("commandé l'exécution.","commandé l'exécution à son peuple."),("à l'esprit ; elles ont","à l'esprit : elles ont")],
13:[("taché exprès","caché exprès"),("qu'ils nous ont laissé.","qu'ils nous ont laissés."),("dit Joseph,","dit Josèphe,"),("qu'ils l'ont cru propre","qu'ils l'ont cru propre")],
14:[("Il ne borne pas","Il ne borne")],
15:[("Judaicósque","Judaicosque"),("Judaicisque","Judaicisque"),("sacrásque","sacrasque"),("_Cæremonias externas","_Ceremonias externas"),("sacrificia, cæremonias","sacrificia, ceremonias")],
16:[("des Égyptiens ; et de leurs","des Égyptiens, et de leurs"),("Joseph^{(e)} l'Historien","Josèphe^{(e)} l'Historien"),("d'estime pour les pratiques","d'estime pour ses pratiques"),
   ("dit que _Moyse, pour","dit que _Moïse, pour"),("les plus estimez chez","les plus estimés chez")],
17:[("on reconnaîtra aussi que les uns","on reconnaîtra aussi que les Égyptiens se sont souvent conformés aux Hébreux, et que les uns"),
   ("de se suivre, il se sont","de se suivre, ils se sont"),("qu'il se propose ;^{(a)}","qu'il se propose,^{(a)}"),("dans un corps.","dans un corps")],
18:[("ont voulu le distinguer","ont voulu se distinguer"),("n'ont pu imiter des Hébreux","n'ont pu imiter que des Hébreux")],
19:[],
}
A="Contre Apion, livre"
FN={
7:C(dict(a='ואלה שמות',b='Chapitre 1.',c='Chapitre 2.',d='Chapitres 3 et 4.',e='Chapitres 5 et 6.')),
8:C(dict(a='Chapitre 7.',b='Chapitre 8.',c='Chapitre 9.',d='Chapitre 10.',e='Chapitre 11.',f='Chapitre 13.',g='Chapitre 14.',h='Chapitre 15.',i='Chapitre 16.',k='Chapitre 17.',l='Chapitre 19.',m='Chapitre 20.')),
9:C(dict(a='Chapitre 24.',b='Chapitre 32.',c='Chapitre 33.',d='Chapitre 34.',e='Chapitre 35.',f='Chapitres 36, 37, 38, 39.',g='Chapitre 40.',h='Nombres 23:21.')),
10:C(dict(a='Josèphe, Contre Apion, livre 2. Θεοκρατίαν ἀπεῖπε τὸ πολίτευμα, Θεῷ μᾶλλον μόνῳ τὴν ἀρχὴν καὶ τὸ κράτος ἀναθείς.',b='1 Rois 8:16.',c='Philon, Des honneurs des Prêtres.',d="Voyez Eusèbe, Démonstration évangélique, livre 1, chapitre 10 ; Théodoret, Question 61 sur l'Exode.",e='Genèse 26:28.',f='Genèse 31:46.',g='Josué 9:14-15.',h='1 Corinthiens 10:20. Voyez Outram, Des sacrifices, livre 1, chapitre 16 ; et Grotius, sur Deutéronome 18:3.')),
11:C(dict(a='Exode 28:36, 38.',b='Deutéronome 17:8-9.',c='Exode 28:30.',d='Lévitique 21:17-18.',e='Daniel 1:4.',f='Exode 21 ; et Lévitique 25.',g='Athénée, livre 6, chapitre 14.',h='Lévitique 11:43-44 ; et 15:31.')),
12:C(dict(a='Lévitique 16:16.',b="Grotius, Prolégomènes du Droit de la guerre et de la paix. Distinguamus accuratè jus Dei, quod Deus per homines aliquando exequitur, et jus hominum inter se. Le même, livre 1, chapitre 1. Si Deus res alicujus auferri præcipiat, non licitum fiet furtum : quæ vox vitium involvit ; sed non erit furtum, quòd rerum supremo Domino auctore fit.")),
13:C(dict(a='Platon, dans Josèphe, Contre Apion, livre 2. Τὴν ἀληθῆ περὶ Θεοῦ δόξαν εἰς τὴν τῶν ὄχλων ἄγνοιαν οὐκ ἦν ἀσφαλὲς ἐξενεγκεῖν.',b='Josèphe, Contre Apion, livre 2.')),
14:C(dict(a='Galates 3:24.',b='Romains 10:4.')),
15:C(dict(a='Hébreux 7:19. Nihil ad perfectum adduxit lex. Ézéchiel 20:25. Dedi eis præcepta non bona, et judicia in quibus non vivent. Hébreux 7:18. Reprobatio fit præcedentis mandati, propter infirmitatem ejus et inutilitatem.',b='Suétone, Tibère, chapitre 36.',c='Tacite, Annales, livre 2.',d='Kircher, Propylée, chapitre 2.',e='Marsham, Canon chronologique égyptien, siècle 9.',f='Spencer, De legibus Hebræorum ritualibus.')),
16:C(dict(a='Lévitique 18:2-3.',b='Deutéronome 12:30-31.',c='Exode 8:26.',d='Genèse 43:32.',e='Josèphe, Contre Apion, livre 1. Φαίνονται μάλιστα πρὸς ἡμᾶς δυσμενῶς διατεθέντες κοινῇ μὲν πάντες Αἰγύπτιοι.',f='Hérodote, livre 2, chapitre 78. Πατρίοισι δὲ χρεώμενοι νόμοισι ἄλλον οὐδένα ἐπικτέωνται.',g="Porphyre, De l'abstinence, livre 4.",h='Tacite, Histoires, livre 5. Moses quò sibi in posterum gentem firmaret, novos ritus contrariosque cæteris mortalibus indidit. Profana illis omnia quæ apud nos sacra ; rursum concessa apud illos, quæ nobis incesta… Hi ritus quoquo modo inducti, antiquitate defenduntur.')),
17:C(dict(a="Voyez saint Thomas, Somme théologique, 1-2, question 102, article 2, réponse à l'objection 3 ; et Rabbi Maïmonide, partie 3.")),
18:C(dict(a='Josué 24:14. Auferte Deos quibus servierunt patres vestri in Mesopotamia, et in Ægypto.',b='Amos 5:26 ; Ézéchiel 23 ; Exode 32:4.',c='Voyez sur Genèse 43:16.',d='Exode 20:23.',e="Tertullien, De la prescription des hérétiques. A Diabolo scilicet ; cujus sunt partes intervertendi veritatem, qui ipsas quoque res divinorum sacramentorum in idolorum mysteriis æmulatur. Voyez aussi saint Augustin, Lettre 102 de la nouvelle édition, question 3, numéros 18 et 20.",f="Dissertation sur l'antiquité de la Circoncision.")),
19:C(dict(a='Saint Augustin, Lettre 3 de la nouvelle édition.')),
}
TITLE={7:"PRÉFACE SUR L'EXODE."}
