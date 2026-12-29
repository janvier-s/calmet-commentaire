"""Genesis preface: footnotes written out in French, as in the commentary. Run once, from the repo root."""
import json
D = 'data/01_genese/intro/03_preface/page_%04d.json'
N = {
 (13,'a'):"Le P. Fournier, le P. Lubin, M. Samson, Carver, Reinerus, etc.",
 (13,'b'):"Origène, Homélie 7 sur le Lévitique ; et saint Augustin, De la doctrine chrétienne, livre 3, numéro 42.",
 (14,'a'):"Deutéronome 6:6-8 etc.",
 (14,'b'):"Psaume 118.",
 (14,'c'):"1 Pierre 1:10-11.",
 (14,'d'):"Daniel 9:2-4.",
 (15,'a'):"Tite 1:9.",
 (18,'a'):"Saint Hilaire, Préface sur les Psaumes.",
 (18,'b'):"Saint Augustin, Les Rétractations, livre 2, chapitre 24.",
 (18,'c'):"Voyez les Prolégomènes de M. Du Pin.",
 (18,'d'):"Préface sur Isaïe.",
 (18,'e'):"Préface sur les livres des Paralipomènes.",
 (19,'a'):"Eusèbe de Césarée, Histoire ecclésiastique, livre 6, chapitre 16.",
 (19,'f'):"Notes sur les Commentaires d'Origène, page 19.",
 (19,'g'):"Voyez Buxtorf, préface de la Concordance hébraïque ; Balæus, Histoire ecclésiastique, centurie 13, chapitre 7, chapitre 10.",
 (19,'h'):"Trithème, Chronologie, livre 4, à l'an 1140.",
 (20,'a'):"Scaligerana.",
 (20,'b'):"Ouvrages des Savants, tome 1. Voyez aussi le Journal des Savants, tome 27, page 345, édition d'Amsterdam.",
 (20,'c'):"Clément d'Alexandrie, Stromates, livre 3.",
 (20,'d'):"Philocalie, chapitre 14.",
 (21,'a'):"Nombres 21:14.",
 (21,'b'):"Deutéronome 1:1 ; 3:8 ; 11:30.",
 (21,'c'):"Avot Jaïr. Nombres 32:41 et Deutéronome 3:14.",
 (22,'a'):"Joseph et Philon ont cru que Moïse avait lui-même ajouté le récit de sa mort par un esprit prophétique; mais ce sentiment n'est pas suivi. Philon, Vie de Moïse, livre 3, vers la fin, et Joseph, Antiquités, livre 4, chapitre 8.",
 (24,'a'):"Genèse 32:32.",
 (24,'b'):"Eusèbe de Césarée, Préparation évangélique, livre 7, chapitre 9. L'on peut voir aussi les chapitres 7 et 8 de ce même livre.",
 (24,'c'):"Le même, au même endroit, chapitre 11.",
 (25,'a'):"Origène, Contre Celse, livre 1, page 15.",
 (26,'a'):"Deutéronome 6:5.",
 (27,'a'):None,
 (27,'b'):"Tertullien, Apologétique contre les Gentils, chapitre 47.",
 (28,'a'):"Josué 10:13.",
 (28,'b'):"2 Rois 1:18.",
 (28,'c'):"1 Paralipomènes 7:20-22.",
}
for (p, m), new in N.items():
    if new is None:  # already French prose
        continue
    raw = open(D % p).read(); d = json.loads(raw)
    x, = [x for x in d['footnotes'] if x['marker'] == '(%s)' % m]
    a = json.dumps(x['text'], ensure_ascii=False)
    i = raw.index('"footnotes"'); i = raw.index(json.dumps('(%s)' % m), i); j = raw.index(a, i)
    open(D % p, 'w').write(raw[:j] + json.dumps(new, ensure_ascii=False) + raw[j + len(a):])
