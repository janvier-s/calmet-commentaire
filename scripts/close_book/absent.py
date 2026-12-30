import pickle,glob,json,os,re
import sys
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"compare.py")).read().split("# modernised text")[0])
M,O,ops=pickle.load(open("align.pkl","rb"))
def raw():
    R=[]
    for f in map(str,book.ocr_files()):
        ws=[]
        for l in json.load(open(f))["lines"]:
            for w in l["words"]:
                if ws and re.search(r"[¬\-]$",ws[-1]): ws[-1]=ws[-1][:-1]+w["t"]
                else: ws.append(w["t"])
        for w in ws: R+=[a for a,b in toks(re.sub(r"\([a-z]\)"," ",w))]
    return R
def G(s,n=3): return {tuple(s[i:i+n]) for i in range(len(s)-n+1)}
def runs(seq,other,n=3,minlen=12):
    cov=[False]*len(seq)
    for i in range(len(seq)-n+1):
        if tuple(seq[i:i+n]) in other: cov[i:i+n]=[True]*n
    out=[];s=None;i=0
    while i<len(seq):
        if not cov[i]:
            j=i
            # extend across isolated covered bits
            while j<len(seq) and (not cov[j] or not all(cov[j:j+5])): j+=1
            if sum(not c for c in cov[i:j])>=minlen: out.append((i,j))
            i=max(j,i+1)
        else: i+=1
    return out
A=[m[0] for m in M];B=[o[0] for o in O]
x=runs(A,G(raw())); y=runs(B,G(A))
def words(s): return sum(len(w)>2 for w in s)/max(1,len(s))
IMAGES={book.vienna(p) for p in book.PAGES}
y=[(i,j) for i,j in y if words(B[i:j])>.6 and sum(O[k][4] for k in range(i,j))/(j-i)>.93 and O[i][2] in IMAGES]
for name,rs,S,pg in (("absent_in_ocr.md",x,M,lambda i:f"text p.{M[i][2]}"),("absent_in_text.md",y,O,lambda i:f"img {O[i][2]}")):
    rs.sort(key=lambda r:r[0]-r[1])
    with open(name,"w") as f:
        for n,(i,j) in enumerate(rs):
            f.write(f"## {n} {pg(i)} ({j-i} words)\n{' '.join(t[1] for t in S[max(0,i-6):i])} [[{' '.join(t[1] for t in S[i:j])[:900]}]] {' '.join(t[1] for t in S[j:j+6])}\n\n")
    print(name,len(rs),sum(j-i for i,j in rs),"runs>=40:",sum(j-i>=40 for i,j in rs))

# A line skipped between two like phrases hides above: its words turn up somewhere else in the book.
# So look again page by page, against our text of that page and its neighbours (Exodus 402).
def skipped(M,O,vienna,pages,minlen=4):
    P={};Q={};out=[]
    for m in M: P.setdefault(m[2],[]).append(m[0])
    for o in O: Q.setdefault(o[2],[]).append(o)
    known={m[0] for m in M}
    for p in pages:
        s=Q.get(vienna(p),[]); near=[w for q in (p-1,p,p+1) for w in P.get(q,[])]
        for i,j in runs([o[0] for o in s],G(near),3,minlen):
            if sum(o[0] in known for o in s[i:j])/(j-i)>=.8:
                out.append((p," ".join(o[1] for o in s[max(0,i-4):i])," ".join(o[1] for o in s[i:j])," ".join(o[1] for o in s[j:j+4])))
    return out
z=skipped(M,O,book.vienna,book.PAGES)
with open("skipped.md","w") as f:
    for p,a,b,c in z: f.write(f"p.{p} {a} [[{b}]] {c}\n")
print("skipped.md",len(z))
