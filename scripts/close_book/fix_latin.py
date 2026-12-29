import json,re
D='data/01_genese/normalized/page_%04d.json'
# page, marker, old, new   (old None = replace whole note)
F=[
(102,'a','quicquam','quidquam'),(110,'f','forsan','forsitan'),(113,'b','Terra solum','Terræ solum'),
(121,'a','arbitratur','arbitrantur'),
(127,'e','livre 1, chapitre 73. Serratorum et dentium','livre 10, chapitre 73. Serratorum dentium'),(127,'e','vinidemiâ','vindemiâ'),
(151,'b','adhærascit','adhærescit'),(153,'a','edis Persis','edit Persis'),(153,'a','Pelloribus','Pectoribus'),
(153,'b','milia','millia'),(154,'a','capere','cœpere'),(154,'a','notaverant','notaverunt'),(159,'b','appellantur','appellati'),(159,'b','minus vini','minus vitii'),
(160,'a','aususque','auctusque'),(193,'a','4:6.','4:6. עד שיפוח היום'),(193,'b','עד שיפוח היום ',''),
(212,'g','sua se quas','sua si quas'),(212,'g','ferebat ais','ferebat ait'),
(227,'a',None,'Ἑπτάκις ἐκδεδίκηται Κάϊν, etc.'),
(259,'b','Hebræorum','Hebraïcarum'),(284,'e','1695','1693'),
(285,'a','Et edens, vel et edens omnino.','Ἐξ ὕδατος, καὶ δι\' ὕδατος συνεστῶσα.'),
(323,'a','Tanta Justitia','Tantæ Justitiæ'),(323,'a','Saint Justin','Justin'),
(324,'a','ac Insulis','ut Insulis'),
(326,'a','Cusias Derçeto','Ctesias Derceto'),(326,'a','Dariæum','Dariacem'),
(331,'f','Madi, vel Mœdi, Mœdian.','Μήδοι, vel Μάδοι, Μαιδικὴ.'),
(345,'a','Defexitur','Deseritur'),
(360,'l','Susidis Babylonica vicina ist Sitasena','Susidi Babylonicæ vicina est Sitacena'),(360,'l','Apolloniatis-','Apolloniatis'),
(368,'a','Hérodote, livre 1','Hérodote, livre 2'),
(382,'b',"A'rtaxnvn, vel potius A'gaxnvn",'Ἀρτακηνὴ, vel potius ἀρρακτήνη'),
(391,'f',"A'pameæ regio.",'Ἀμύκης πέδιον.'),
(431,'b','Abrahe','Abrahæ'),(440,'b','tueatur','tueretur'),
(440,'e','appellant,','appellans,'),(440,'e','duabus','duobus'),(440,'e','asseris vendidisse','asserit venditasse'),
(455,'a','חמן','המון'),(462,'g','Hypopolyr.','Hyppolyt.'),(497,'f','glans de cytis','glande curti'),
(507,'a',' inquitib. acte 2, scène 4.',''),(507,'c',"Scoliaste d'Aristophane.","Scoliaste d'Aristophane, sur Les Cavaliers, acte 2, scène 4."),(507,'c','Arparis et son Seigneur','Arpatis et son Seigneur'),(507,'c','Arparis et son mari','Arpatis et son mari'),
(525,'e','Descendens igne','Descendente igne'),(608,'c','Quamvis idem','Quamvis tamen'),(609,'c','faelicis','fœlicis'),
(613,'a','nos opinatim','nec opinanti'),(615,'d','Barvel','Batrel'),
(649,'c','Bæticis','Bactris'),(649,'c','taslas','tactas'),(649,'c','nutriente','nutriens'),
(663,'d','adulabar, assabam','adulabar, astabam'),
(669,'a',None,'4 Rois 18:26. Voyez aussi Jérémie 5:15 ; Baruch 4:15.'),
(686,'k','Terra sancta descriptio, page 181','Terræ sanctæ descriptio, page 281'),
(705,'b','Volge','Vosge'),(708,'e','régna','regna'),
(710,'a',None,'נקודים varia, עקודים fasciata.'),
(714,'g','dimidiam','dimidium'),
(717,'d',None,'Θεμιστεύει δὲ ἕκαστος παίδων ἠδ\' ἀλόχων.'),
(763,'c','הרב cibus, et sicut ב','ברה cibus, et כ sicut.'),
(783,'f','série','serie'),(808,'e','sunt ab armorum','sunt ob armorum'),(876,'b','Diis precor','Dii precor'),
(903,'c','meruit. peregrinus','meruit peregrinus'),(918,'c','dessendere','defendere'),
(929,'e','משכם','משם'),
(932,'c',None,"בנימין זאב יטרף בבקר יאכל עד. 70. Ἔδεται ἔτι, comedet adhuc ; d'autres, comedet prædam, עד signifie la proie. Isaïe 33:23 ; Sophonie 3:8."),
(938,'b','Mortuos simo','Mortuos fimo'),
(107,'e','sert monstra','fert monstra'),
]
bad=[];n=0
for p,m,old,new in F:
    raw=open(D%p).read();d=json.loads(raw)
    xs=[x for x in d['footnotes'] if x['marker'].strip('()')==m]
    if len(xs)!=1 or (old and xs[0]['text'].count(old)!=1): bad.append((p,m,old,[x['text'] for x in xs]));continue
    was=xs[0]['text'];now=new if old is None else was.replace(old,new)
    a=json.dumps(was,ensure_ascii=False)
    if raw.count(a)<1: bad.append((p,m,'encoding'));continue
    # replace this note only
    i=raw.index('"footnotes"');j=raw.index(a,i);open(D%p,'w').write(raw[:j]+json.dumps(now,ensure_ascii=False)+raw[j+len(a):]);n+=1
print(n,'of',len(F));[print(b) for b in bad]
