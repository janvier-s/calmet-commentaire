import pickle,collections,re,os
M,O,ops=pickle.load(open("align.pkl","rb"))
A=[m[0] for m in M]; B=[o[0] for o in O]
freq=collections.Counter(A)
missing=[];extra=[];words=[];nums=[]
for t,i1,i2,j1,j2 in ops:
    if t=="equal": continue
    a=A[i1:i2];b=B[j1:j2]
    if "".join(a)=="".join(b): continue
    if len(b)-len(a)>=15: missing.append((len(b)-len(a),i1,i2,j1,j2))
    elif len(a)-len(b)>=15: extra.append((len(a)-len(b),i1,i2,j1,j2))
    elif t=="replace" and len(a)==1==len(b) or (t=="replace" and len(a)==len(b)<=2):
        for k,(x,y) in enumerate(zip(a,b)):
            if x==y or min(O[j1+k][4],1)<.98: continue
            if x.isdigit() and y.isdigit(): nums.append((i1+k,j1+k))
            elif freq[x]>=5 and freq[y]>=5 and x.isalpha() and y.isalpha(): words.append((i1+k,j1+k))
def ctx(i1,i2,j1,j2,c=8):
    return (f"text p.{M[min(i1,len(M)-1)][2]} | img {O[min(j1,len(O)-1)][2]}",
      " ".join(m[1] for m in M[max(0,i1-c):i1])+" [["+" ".join(m[1] for m in M[i1:i2])[:600]+"]] "+" ".join(m[1] for m in M[i2:i2+c]),
      " ".join(o[1] for o in O[max(0,j1-c):j1])+" [["+" ".join(o[1] for o in O[j1:j2])[:600]+"]] "+" ".join(o[1] for o in O[j2:j2+c]))
def dump(name,rows):
    with open(name,"w") as f:
        for n,r in enumerate(rows):
            w,a,b=ctx(*r); f.write(f"## {n} {w}\nTEXT: {a}\nOCR:  {b}\n\n")
missing.sort(reverse=True); extra.sort(reverse=True)
dump("missing_from_text.md",[m[1:] for m in missing]); dump("only_in_text.md",[m[1:] for m in extra])
dump("numbers.md",[(i,i+1,j,j+1) for i,j in nums]); dump("words.md",[(i,i+1,j,j+1) for i,j in words])
pickle.dump((missing,extra,nums,words),open("cats.pkl","wb"))
for n,l in (("missing",missing),("extra",extra)):
    c=collections.Counter(min(x[0]//50*50,300) for x in l); print(n,len(l),sum(x[0] for x in l),sorted(c.items()))
print("nums",len(nums),"words",len(words))
print(collections.Counter((A[i],B[j]) for i,j in words).most_common(40))
