import json,re,collections
B='/Users/Janvier/Work/30-39-publications/31-calmet/31.01-calmet-commentaire/data/01_genese'
V=dict(i=1,v=5,x=10,l=50,c=100)
def rom(s):
    t=0
    for i,c in enumerate(s): t+=-V[c] if i+1<len(s) and V[c]<V[s[i+1]] else V[c]
    return t
def nums(s):
    out=[int(x) for x in re.findall(r'\d+',s)]
    for w in re.findall(r'(?<![\w’\'])[IVXLCivxl]+(?=\.|,|$|\s|;|:)',s):
        if w.upper()==w or (w.lower()==w and len(w)>1): out.append(rom(w.lower()))
    return collections.Counter(out)
res=[]
for p in range(99,953):
    try:
        n=json.load(open(f'{B}/normalized/page_{p:04d}.json')); r=json.load(open(f'{B}/raw_json/commentaire/page_{p:04d}.json'))
    except: continue
    nm={x['marker']:x['text'] for x in n.get('footnotes',[])}
    for x in r.get('footnotes',[]):
        t=nm.get(x['marker'])
        if t is None: continue
        a,b=nums(x['text']),nums(t)
        lost=a-b; new=b-a
        if lost and new: res.append((p,x['marker'],sorted(lost.elements()),sorted(new.elements())))
json.dump(res,open('nums.json','w'))
print(len(res))
for r in res: print(*r)
