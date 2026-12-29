import json,glob,os,re,unicodedata,bisect,difflib,collections,pickle
P=os.path.expanduser("~/Work/30-39-publications/31-calmet/31.01-calmet-commentaire")
def fold(w):
    w=w.lower().replace("æ","ae").replace("œ","oe").replace("&","et")
    w="".join(c for c in unicodedata.normalize("NFD",w) if not unicodedata.combining(c))
    w=re.sub(r"[^a-z0-9]","",w)
    w=re.sub(r"oi(s|t|ent)$",r"ai\1",w)
    w=re.sub(r"ez$","es",w); w=re.sub(r"an(s|ts)$",r"ants",w); w=w.replace("tems","temps")
    return w
def toks(s):
    for m in re.finditer(r"[^\s'’\-/]+",s):
        f=fold(m.group())
        if f: yield f,m.group()
# modernised text, in page order
M=[]  # (fold, raw, page)
def walk(o):
    if isinstance(o,str): yield o
    elif isinstance(o,list):
        for x in o: yield from walk(x)
    elif isinstance(o,dict):
        for k,v in o.items():
            if k in("footnotes","tags","marker","verse_ref","book_title","chapter_number","book_end_marker","commentary_id","chapter","verse_number","number","type","id"): continue
            yield from walk(v)
for f in sorted(glob.glob(P+"/data/01_genese/normalized/page_*.json")):
    pg=int(f[-9:-5])
    for s in walk(json.load(open(f))):
        s=re.sub(r"\^\{[^}]*\}|\([a-z]\)|[_*{}^]"," ",s)
        M+=[(a,b,pg) for a,b in toks(s)]
# OCR
O=[]  # (fold, raw, image, box, conf)
for f in sorted(glob.glob(P+"/scripts/cache/onb_ocr/01_genese_1707/page_*.json")):
    pg=int(f[-9:-5]); d=json.load(open(f)); H=d["size"][1]; note=False; ws=[]
    for n,l in enumerate(d["lines"]):
        t=" ".join(w["t"] for w in l["words"]); y=l["box"][1]
        if y>H*.5 and re.match(r"\s*\(\s*[a-z*]\s*[\)\.]",t): note=True
        if note: continue
        if y<H*.09: continue   # running head
        for w in l["words"]:
            r=w["t"]
            if ws and re.search(r"[¬\-]$",ws[-1][0]): 
                ws[-1]=[ws[-1][0][:-1]+r,ws[-1][1],min(ws[-1][2],w["wc"])]
            else: ws.append([r,w["box"],w["wc"]])
    for r,box,wc in ws:
        r=re.sub(r"\([a-z]\)"," ",r)
        O+=[(a,b,pg,box,wc) for a,b in toks(r)]
A=[m[0] for m in M]; B=[o[0] for o in O]
def grams(s,n=5):
    d={}
    for i in range(len(s)-n+1):
        k=tuple(s[i:i+n]); d[k]=None if k in d else i
    return d
ga,gb=grams(A),grams(B)
pairs=sorted((i,gb[k]) for k,i in ga.items() if i is not None and gb.get(k) is not None)
# longest increasing chain
tails=[];idx=[];prev=[None]*len(pairs)
for n,(i,j) in enumerate(pairs):
    p=bisect.bisect_left(tails,j)
    if p==len(tails): tails.append(j);idx.append(n)
    else: tails[p]=j;idx[p]=n
    prev[n]=idx[p-1] if p else None
ch=[];n=idx[-1]
while n is not None: ch.append(pairs[n]);n=prev[n]
ch.reverse()
ops=[];ai=bj=0
def gap(a1,a2,b1,b2):
    if a2-a1>6000 or b2-b1>6000: ops.append(("replace",a1,a2,b1,b2));return
    for t,i1,i2,j1,j2 in difflib.SequenceMatcher(None,A[a1:a2],B[b1:b2],autojunk=False).get_opcodes():
        ops.append((t,a1+i1,a1+i2,b1+j1,b1+j2))
for i,j in ch:
    if i>=ai and j>=bj:
        gap(ai,i,bj,j); ops.append(("equal",i,i+5,j,j+5)); ai,bj=i+5,j+5
gap(ai,len(A),bj,len(B))
# merge adjacent equals
mg=[]
for o in ops:
    if o[2]==o[1] and o[4]==o[3]: continue
    if mg and o[0]=="equal"==mg[-1][0]: mg[-1]=("equal",mg[-1][1],o[2],mg[-1][3],o[4])
    else: mg.append(o)
pickle.dump((M,O,mg),open(os.path.dirname(__file__)+"/align.pkl","wb"))
eq=sum(o[2]-o[1] for o in mg if o[0]=="equal")
print("modern",len(A),"ocr",len(B),"anchors",len(ch),"matched %.1f%% of modern"%(100*eq/len(A)))
