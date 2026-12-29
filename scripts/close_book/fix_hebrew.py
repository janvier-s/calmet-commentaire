"""Hebrew footnotes of Genesis checked against the Vienna print. Run once, from the repo root."""
import json, re, unicodedata

D = 'data/01_genese/normalized/page_%04d.json'
# (page, marker, old substring, new); old None replaces the whole note
FIX = [
 (100,'f',None,'אלהים ברא'), (116,'c','Linca.','Linea.'), (155,'b',None,'פשון'),
 (210,'b',None,'קין'), (289,'a',' הזה',''), (296,'b','Ruth 1:16.','Ruth 1:16 ; Ézéchiel 18:26.'),
 (296,'c',None,'יצא ושוב'), (296,'d',None,'Matthieu 1:25.'), (309,'e','שפך דם האדם באדם דמו ישפך','דם האדם באדם'),
 (317,'d','איש','איש'), (317,'d','ויחל נח ','ויחל נוח '), (318,'c',None,'יתגל'), (361,'a',None,'שבא'),
 (387,'b',None,'Suidas, au même endroit, et Jean d\'Antioche, dans Saumaise, sur Solin, page 1235.'),
 (387,'c',None,'ארפכשד'), (441,'a',None,'יגדו'), (441,'b',None,'יראו'), (452,'d',' Siddim.',''),
 (457,'e',None,'אלון'), (460,'a','את חניכיו','וירק את חניכיו'),
 (472,'c','כרות ברית. et scindituripsum','כרות ברית, et ὁρκία τέμνειν.'),
 (498,'a','אלון ','אלוני '), (501,'c','על כן עברתם','כי על כן'), (503,'c','בספל Symbulum','ספל Sympulum'),
 (516,'b','ויעש','יעש'), (519,'c','כי על כן באו','כי על כן'),
 (520,'c',None,'וילאו למצא הפתח. 70. Παρελύθησαν. Dissoluti sunt.'), (523,'b',None,'אדוני'),
 (549,'c',None,'ילדו'), (563,'e','Esdras.','Ἐδόξασε.'), (583,'c','Voyez.vers. 17.','Voyez verset 17.'),
 (584,'e','אם אתה לי','אם אתה לו'), (633,'f','ועבדה','עבדה'), (639,'a','תלי','תלי סיף'),
 (669,'b','רעה הוא','כי רעה הוא'), (696,'b',None,'נקיד'),
 (699,'a',None,'מקל לבנת לח ולוז וערמון'), (699,'b','καρυΐνην.','καρυΐνην, καὶ πλατάνων.'),
 (700,'b','ברהטים','יצג'), (700,'c','ברהטיא','דעיץ'), (708,'g',None,'מונים'),
 (710,'b',None,'הלוא נכריות נחשבנו לו כי מכרנו ויאכל גם אכל את כספנו'),
 (716,'c',None,'תוף'), (717,'a','יד לאל','יש לאל'),
 (719,'a',None,'אכל'), (719,'b','Isaïe 8.','Isaïe 8:13. etc. Et le Poète. Primus in orbe Deos fecit timor.'),
 (721,'a',None,'גלעד'), (721,'b',None,'המצפה'), (729,'a',None,'יאבק'),
 (733,'a','שרר','שרה'), (733,'c','איש ראה אלהים','איש ראה אל'), (735,'b','ויחץ','יחץ'),
 (737,'a','על כן ראיתי פניך','כי על כן'), (737,'b','Raƶab','Raƶah'), (739,'f','להגל','לרגל'),
 (742,'a','Éκατὸν','Ἑκατὸν'), (742,'b','דרפא','חרפא'), (748,'a','ויענה','יענה'),
 (748,'b','וידבר','ירהב - וידבר'), (760,'c','אלהי ישראל','בית אל'),
 (763,'a',None,'כרב'), (763,'b',None,'כבר'), (773,'b','אהליבמה','אהלי במה'),
 (774,'a','לארץ','וילך אל ארץ'), (776,'f','נשיאי ','נשיאים '), (795,'a',None,'שאל ᾅδης.'),
 (804,'a','ותתכס בצעיף ',''), (820,'b',None,'ימים'), (835,'f','ישק','נשק'), (837,'d','רובא','ריבא'),
 (838,'b','מלך רך ומשח','רך ומשוח מלך'), (843,'d','דחל craindre','ירא craindre'),
 (854,'a','אני כאשר','ואני כאשר'), (857,'b','Athenæum.','Athenæum. Livre 12, chapitre 6.'),
 (857,'c','Livre 12, chapitre 6. ',''), (864,'a','עתה כדבריכם','גם עתה כדבריכם'),
 (883,'a',None,'צון'), (887,'c',None,'מקצה pars, ou מקצה ex parte, ex fine.'),
 (888,'a','אנושי','אנשי'), (894,'a','והיינו','החיתני נמצא חן בעני אדני והינו'),
 (911,'e','לא יסור','לא יסר'), (913,'a','שליח','שליא'), (913,'b','שילה','שלה'),
 (913,'c',None,'Ici שלה est mis pour שלו'),
 (913,'d',None,'Quidam, dans Origène, Homélie 17 sur la Genèse ; Saint Cyrille, Contre Julien, livre 8. Saint Jérôme, sur Sophonie, chapitre 1.'),
 (918,'g',None,'Il lit איתנו au lieu de אתנות.'), (925,'b','יגוד עקב','יגד עקב'),
 (928,'d',None,'מררהו'), (928,'e','רבו.de','רבו de'), (928,'f','Oude','Ou de'),
 (929,'c',None,'ויפזו זרעי ידיו'), (935,'b',None,'רפאים'),
]

def points(s):
    return re.sub('[\u0591-\u05bd\u05bf\u05c1\u05c2\u05c4\u05c5\u05c7]', '', s)

def put(p, m, old, new):
    raw = open(D % p).read(); d = json.loads(raw)
    xs = [x for x in d['footnotes'] if x['marker'] == '(%s)' % m]; assert len(xs) == 1, (p, m)
    was = xs[0]['text']
    if old is not None:
        assert was.count(old) == 1, (p, m, old, was)
        new = was.replace(old, new)
    if new == was:
        return 0
    a = json.dumps(was, ensure_ascii=False)
    i = raw.index('"footnotes"'); i = raw.index(json.dumps('(%s)' % m), i); j = raw.index(a, i)
    open(D % p, 'w').write(raw[:j] + json.dumps(new, ensure_ascii=False) + raw[j + len(a):])
    return 1

n = sum(put(*f) for f in FIX)
# the print has no vowel points
for p in range(99, 953):
    try:
        d = json.load(open(D % p))
    except FileNotFoundError:
        continue
    for x in d['footnotes']:
        if points(x['text']) != x['text']:
            n += put(p, x['marker'].strip('()'), None, points(x['text']))
print(n, 'notes changed')
