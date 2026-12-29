import pickle,re,collections
M,O,ops=pickle.load(open("align.pkl","rb"));m,e,nums,words=pickle.load(open("cats.pkl","rb"))
body=lambda j:107<=O[j][2]<960
N=[p for p in nums if body(p[1])];W=[p for p in words if body(p[1])]
done={(N if k[0]=="N" else W)[int(k[1:])] for k in "N0 N1 N2 N3 N4 N6 N7 N9 N20 N21 W1 W9 W11 W12 W18 W23 W29 W30 W43 W51 W73 W95 W106 W133 W137 W145 W146 W148 W175 W179 W199 W211 W214 W219 W221 W226 W236 W250 W263 W287 W288 W289 W295 W316 W320 W356 W364 W372 W420 W427 W444 W445 W452 W164 W182 W268".split()}
def norm(s):
    for a,b in(("ae","e"),("oe","e"),("y","i"),("ph","f"),("th","t"),("ch","c"),("h",""),("j","i"),("ss","s")): s=s.replace(a,b)
    s=re.sub(r"(.)\1",r"\1",s)
    s=re.sub(r"ai(s|t|ent)?$",r"e\1",s)
    return s
eqlen=[i2-i1 if t=="equal" else 0 for t,i1,i2,j1,j2 in ops]
C=[]
for k,(t,i1,i2,j1,j2) in enumerate(ops):
    if t=="equal" or not(0<k<len(ops)-1): continue
    a=[M[i][0] for i in range(i1,i2)];b=[O[j][0] for j in range(j1,j2)]
    if len(a)>4 or len(b)>4 or not body(min(j1,len(O)-1)): continue
    if eqlen[k-1]<3 or eqlen[k+1]<3: continue
    sa,sb="".join(a),"".join(b)
    if sa==sb or norm(sa)==norm(sb): continue
    if any(O[j][4]<.97 for j in range(j1,j2)): continue
    if len(a)==1==len(b) and (i1,j1) in done: continue
    if any(len(x)<2 and not x.isdigit() and x not in "aioy" for x in b): continue   # stray marks
    kind=("num" if any(x.isdigit() for x in a+b) else "add" if not a else "drop" if not b else "sub")
    C.append((kind,i1,i2,j1,j2))
pickle.dump(C,open("rest.pkl","wb"))
print(collections.Counter(c[0] for c in C))
for kind in ("add","drop","sub","num"):
    r=[c for c in C if c[0]==kind]
    print("==",kind, collections.Counter((" ".join(M[i][0] for i in range(c[1],c[2]))," ".join(O[j][0] for j in range(c[3],c[4]))) for c in r).most_common(45))
