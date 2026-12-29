import json
D='data/01_genese/normalized/page_%04d.json'
F={ # (page, marker): [(old, new)]  old None = whole note
(114,'(c)'):[(None,'Apologétique, au commencement.')],
(116,'(e)'):[('Jérémie, verset 22','Jérémie 5:22')],
(116,'(g)'):[('Au contraire, saint Ambroise','Ainsi saint Ambroise')],
(205,'(a)'):[('livres 3, 100, 9','livre 3, chapitre 11')],
(279,'(b)'):[('livre 18, page 547','livre 17, page 547')],
(499,'(d)'):[(None,"Voyez saint Ambroise, D'Abraham, livre 1, chapitre 5 ; et saint Augustin, Sermon 179, sur les paroles de l'apôtre Jacques.")],
(659,'(a)'):[(None,'Strabon, livre 16, page 501.')],
(779,'(e)'):[('Voyez Juges','Voyez Bochart, De animalibus sacris, partie 1, livre 2, chapitre 1. Voyez aussi Juges')],
(919,'(f)'):[('5erset 12','5:12')],
(925,'(e)'):[(', verset 18',' 5:18')],
(940,'(a)'):[(None,'Jérémie 41:5 ; Ézéchiel 5:1.')],
(942,'(d)'):[('Amos Verset 16','Amos 5:16')],
(824,'(b)'):[(', verset 12',' 5:12')],
}
for p in (165,343,358,374,437,547,808,821):
    for x in json.load(open(D%p))['footnotes']:
        if 'Saint Justin' in x['text']: F[(p,x['marker'])]=[('Saint Justin','Justin')]
n=0
for (p,m),reps in F.items():
    d=json.load(open(D%p));raw=open(D%p).read()
    xs=[x for x in d['footnotes'] if x['marker']==m]; assert len(xs)==1,(p,m,len(xs))
    was=now=xs[0]['text']
    for o,new in reps:
        assert o is None or now.count(o)==1,(p,m,o,now)
        now=new if o is None else now.replace(o,new)
    a=json.dumps(was,ensure_ascii=False);i=raw.index('"footnotes"')
    # the same text may occur in an earlier note: find the one after this marker
    i=raw.index(json.dumps(m),i);j=raw.index(a,i)
    open(D%p,'w').write(raw[:j]+json.dumps(now,ensure_ascii=False)+raw[j+len(a):]);n+=1
print(n)
