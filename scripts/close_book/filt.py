import pickle,re,collections,glob,json,os
import sys
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"compare.py")).read().split("# modernised text")[0])
M,O,ops=pickle.load(open("align.pkl","rb"));C=pickle.load(open("rest.pkl","rb"))
def rom(s):
    v={"i":1,"v":5,"x":10,"l":50,"c":100};t=0
    for k,c in enumerate(s): t+=-v[c] if k+1<len(s) and v[c]<v[s[k+1]] else v[c]
    return t
def nums(ws):
    out=[]
    for w in ws:
        for p in re.findall(r"\d+|[ivxlc]+(?![a-z])|[a-z]+",w.lower()):
            if p.isdigit():
                out.append({int(p)}|({2} if p=="11" else set())|({3} if p=="111" else set())|({rom("i"*0+"x")} if 0 else set())|({4,9} if p in("1v","1x") else set()))
            elif re.fullmatch(r"[ivxlc]+",p): out.append({rom(p)})
    return out
def n2(s):
    s=re.sub(r"s(?=[tlnmpqc])","",s); s=s.replace("ct","t").replace("sc","s").replace("y","i")
    for a,b in(("ae","e"),("oe","e"),("ph","f"),("th","t"),("h",""),("j","i"),("mp","m"),("z","s")): s=s.replace(a,b)
    s=re.sub(r"(.)\1",r"\1",s); s=s.replace("oi","ai").replace("ei","ai").replace("eu","u")
    s=re.sub(r"an(?=t)","en",s)
    return s
fm=collections.Counter(m[0] for m in M); fo=collections.Counter(o[0] for o in O)
pages={}
def page(n):
    if n not in pages:
        f=str(book.ocr_file(n))
        t=" ".join(w["t"] for l in json.load(open(f))["lines"] for w in l["words"]) if os.path.exists(f) else ""
        pages[n]="".join(a for a,b in toks(re.sub(r"[¬\-] ","",t)))
    return pages[n]
keep=[]
for kind,i1,i2,j1,j2 in C:
    a=[M[i][0] for i in range(i1,i2)];b=[O[j][0] for j in range(j1,j2)]
    ar=[M[i][1] for i in range(i1,i2)];br=[O[j][1] for j in range(j1,j2)]
    b=[x for x in b if x not in("commentaire",)]
    if not a and not b: continue
    if n2("".join(a))==n2("".join(b)): continue
    if "".join(a) in("septante",) and "".join(b)=="70": continue
    na,nb=nums(ar),nums(br)
    if (na or nb) and len(na)==len(nb) and all(x&y for x,y in zip(na,nb)): continue
    if kind=="add" and all(x.isdigit() or len(x)<3 and x not in("ne","pas","et","de","la","le","un") for x in b): continue
    if kind=="drop":
        nx=M[i2][0] if i2<len(M) else ""; pv=M[i1-1][0]
        s="".join(a)
        img=O[min(j1,len(O)-1)][2]
        if any(pv+s in page(p) or s+nx in page(p) for p in(img-1,img,img+1)): continue
    real=lambda x:x.isdigit() or fm[x]>=3 or fo[x]>=8
    rank="A" if all(real(x) for x in a+b) else "B"
    if na or nb: rank="N"
    keep.append((rank,kind,i1,i2,j1,j2))
pickle.dump(keep,open("keep.pkl","wb"))
print(collections.Counter((k[0],k[1]) for k in keep))
