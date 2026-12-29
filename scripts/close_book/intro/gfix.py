import re
KEEP_EZ={'assez','chez','nez','rez','Chez','Voyez','voyez','Remarquez','remarquez','Comparez','estimez','ferrez','étendez','Ajoutez','Prenez','Venez','irez','pesez','mettez','aurez','descendrez','reposerez','Aschenez'}
KEEP_OI={'lois','Lois','quelquefois','Quelquefois','rois','Rois','soit','Soit','autrefois','bois','boit','fois','mois','soient','trois','voit','voient','croient','croit','droit','détroit','endroit','doit','doivent','conçoit','reçoit','emploient','emploit','toit','froid','Chinois','Gaulois','Carthaginois','voix','vois','crois','dois','pois','Gallois','Iroquois','Danois','Suédois','minois','Blois','Valois','exploit','exploits','Artois'}
OI={'approsondissoient':'approfondissaient','signisioit':'signifiait','ratiffoit':'ratifiait','avoüoient':'avouaient','avoüoit':'avouait','obéïssoient':'obéissaient','celebroit':'célébrait','consideroit':'considérait','connoissoit':'connaissait','connoist':'connaît','esperoit':'espérait','separoit':'séparait','inferoit':'inférait','paroit':'paraît','naîtroient':'naîtraient','pésoient':'pesaient','François':'Français','Hollandois':'Hollandais','Carthagininois':'Carthaginois','paroist':'paraît','connoissans':'connaissants'}
W={ # word for word, whole words
'tres':'très','Sabath':'Sabbat','embarassez':'embarrassés','débarassez':'débarrassés','embarassés':'embarrassés','débarassés':'débarrassés','varietés':'variétés','litterales':'littérales','litterale':'littérale','pueriles':'puériles','incongruïtés':'incongruités','abrege':'abrège','abregée':'abrégée','achete':'achète','ajouterent':'ajoutèrent','alterer':'altérer','apparemmént':'apparemment','apperçûës':'aperçues','appuier':'appuyer','apres':'après','avancerent':'avancèrent','barrieres':'barrières','bévûë':'bévue','bévûës':'bévues','chifre':'chiffre','chifres':'chiffres','ortographe':'orthographe','breveté':'brièveté','credit':'crédit','decisions':'décisions','regles':'règles','negligée':'négligée','Interpretes':'Interprètes','Interprete':'Interprète','allegoriques':'allégoriques','Jesus':'Jésus','recüeils':'recueils','recüeil':'recueil','sauroit':'saurait','fraié':'frayé','raport':'rapport','raporter':'rapporter','raportons':'rapportons','raportez':'rapportés','résute':'réfute','guadatfuy':'guadatfuy',
'circonçis':'circoncis','cotté':'coté','chifrés':'chiffrés','inventerent':'inventèrent','Protestans':'Protestants','Decalogue':'Décalogue','Prolégomenes':'Prolégomènes','Theologie':'Théologie','Elie':'Élie','domter':'dompter','Machabée':'Maccabée','Trithem':'Trithem','Theophylacte':'Théophylacte','crêpus':'crépus','cuilliere':'cuillère','décifif':'décisif','décriyant':'décriant','désaprouve':'désapprouve','dévelope':'développe','dévelopât':'développât','embroüillé':'embrouillé','emploierent':'employèrent','employerent':'employèrent','expliquerent':'expliquèrent','faisseau':'faisceau','faisseaux':'faisceaux','frapé':'frappé','frapées':'frappées','fraper':'frapper','frequentée':'fréquentée','gibeciere':'gibecière','golphe':'golfe','Golphe':'Golfe','gueres':'guères','hebraïques':'hébraïques','hesité':'hésité','hierogliphes':'hiéroglyphes','hieroglyphes':'hiéroglyphes','hipocrites':'hypocrites','imperatif':'impératif','incominode':'incommode','longtems':'longtemps','memoires':'mémoires','politici':'politici','predictions':'prédictions','prophane':'profane','prophanes':'profanes','raisonable':'raisonnable','racourci':'raccourci','reglemens':'règlements','refléxions':'réflexions','releve':'relève','remuerent':'remuèrent','repetées':'répétées','représenterent':'représentèrent','reünis':'réunis','roleaux':'rouleaux','rompiffent':'rompissent','régne':'règne','réitere':'réitère','réserverent':'réservèrent','résuter':'réfuter','réveries':'rêveries','séches':'sèches','seussent':'sussent','travaillerent':'travaillèrent','voyageans':'voyageant','éguille':'aiguille','épha':'épha','éxminons':'examinons','préscrire':'prescrire','prémieres':'premières','prémiéres':'premières','posterieures':'postérieures','nommerent':'nommèrent','periode':'période','periodes':'périodes','perseveré':'persévéré','perducere':'perducere','poid':'poids','connoissans':'connaissant','payerent':'payèrent','marqner':'marquer','malfondé':'mal fondé','mença':'mena','ay-je':'ai-je','monnoye':'monnaie','Monnoye':'Monnaie','monnoyé':'monnayé','monnoyés':'monnayés','monnoyée':'monnayée','plaçions':'placions','odoriferans':'odoriférants','attribuoiënt':'attribuaient','aussibien':'aussi bien',
'Gréque':'Grecque','Gréques':'Grecques','Grêque':'Grecque','Grêques':'Grecques','Grécques':'Grecques','Grèques':'Grecques','Greques':'Grecques','gréque':'grecque','Allemans':'Allemands','Chrêtiens':'Chrétiens','Babilone':'Babylone','Babiloniens':'Babyloniens','Babilonien':'Babylonien','Babilonie':'Babylonie','Amerique':'Amérique','Ezechiel':'Ézéchiel','Ezechias':'Ézéchias','Heber':'Héber','Herode':'Hérode','Herodes':'Hérodes','Hesiode':'Hésiode','Egypte':'Égypte','Elam':'Élam','Demosthene':'Démosthène','Dictionaire':'Dictionnaire','Cesarée':'Césarée','Geographe':'Géographe','Bibliotheques':'Bibliothèques','Enos':'Énos','Jeremie':'Jérémie',
}
def glob_fix(t):
    def ez(m):
        w=m.group()
        if w in KEEP_EZ: return w
        return w[:-2]+'és'
    t=re.sub(r"\b[A-Za-zÀ-ÿœ]+ez\b",ez,t)
    def oi(m):
        w=m.group()
        if w in KEEP_OI: return w
        if w in OI: return OI[w]
        if w.endswith('oient'): return w[:-5]+'aient'
        if w.endswith('oit'): return w[:-3]+'ait'
        if w.endswith('ois') and (w.endswith(('rois','vois','drois')) and len(w)>5 or w=='voulois'): return w[:-3]+'ais'
        return OI.get(w,w)
    t=re.sub(r"\b[A-Za-zÀ-ÿœ]+(?:oit|oient|ois)\b",oi,t)
    t=re.sub(r"\b[A-Za-zÀ-ÿœ'-]+\b",lambda m:W.get(m.group(),m.group()) if '-' not in m.group() else m.group(),t) if False else t
    t=re.sub(r"[A-Za-zÀ-ÿœ]+",lambda m:W.get(m.group(),m.group()),t)
    t=re.sub(r"\b([Tt]rès)-(?=\w)",r'\1 ',t)
    t=t.replace("d'entr'eux","d'entre eux").replace("entr'eux","entre eux")
    t=re.sub(r"\b([Ll])ong-temps\b",r"\1ongtemps",t); t=re.sub(r"\b([Pp]ar|[Cc]'était)-là\b",r"\1 là",t); t=t.replace("premier né","premier-né")
    t=re.sub(r"\bay-je\b",'ai-je',t); t=re.sub(r"\bau-dela\b",'au-delà',t)
    t=re.sub(r"\b([cC])'est à dire\b",r"\1'est-à-dire",t); t=re.sub(r"\b([Cc])'est-là\b",r"\1'est là",t)
    return t
