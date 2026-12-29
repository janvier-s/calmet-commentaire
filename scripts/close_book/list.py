import pickle,re
M,O,ops=pickle.load(open("align.pkl","rb"));keep=pickle.load(open("keep.pkl","rb"))
order={"A":0,"N":1,"B":2}
keep.sort(key=lambda k:(order[k[0]],k[2]))
pickle.dump(keep,open("keep.pkl","wb"))
with open("list.txt","w") as f:
    for n,(r,kind,i1,i2,j1,j2) in enumerate(keep):
        t=" ".join(M[i][1] for i in range(i1,i2)); o=" ".join(O[j][1] for j in range(j1,j2))
        p=M[i1-1][1] if r!="N" else " ".join(M[i][1] for i in range(i1-2,i1))
        f.write(f"{n} {p} | {t or '-'} > {o or '-'} | {M[i2][1]}\n")
import collections; c=collections.Counter(k[0] for k in keep); print(c)
