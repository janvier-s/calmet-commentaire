import json,re
D='data/01_genese/normalized/page_%04d.json'
# page, marker, old, new   (old None = replace whole note)
F=[
(304,'e',None,'Ἢ ψυχὴν ἐκπίνουσι.'),
(391,'d',None,'Πέδιον κοῖλον.'),
(569,'d','Homère, Iliade, T.',"Homère, Iliade, T. Ἀτρείδης δὲ ἐρυσσάμενος χείρεσσι μάχαιραν, Ἥ οἱ πὰρ ξίφεος μέγα κουλεὸν αἰὲν ἄωρτο."),
(811,'a',None,'Saint Augustin, Contre Fauste, livre 22, chapitre 61.'),
(819,'a',None,'משקה, Οἰνοχόος.'),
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
