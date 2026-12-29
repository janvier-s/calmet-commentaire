import pickle
M,O,ops=pickle.load(open("align.pkl","rb"));m,e,nums,words=pickle.load(open("cats.pkl","rb"))
body=lambda j:107<=O[j][2]<960
N=[p for p in nums if body(p[1])];W=[p for p in words if body(p[1])]
ok="N0 W9 W11 W12 W29 W43 W51 W73 W95 W133 W137 W179 W211 W221 W236 W250 W288 W320 W364 W372 W420 W427 W444 W445 W164 W182".split()
def c(s,i,a=6): return " ".join(x[1] for x in s[max(0,i-a):i+a+1])
with open("confirmed_errors.md","w") as f:
    f.write("# Places where the 1707 print differs from the modernized text (checked on the image)\n\n| text page | image | your text | print | context (your text) |\n|---|---|---|---|---|\n")
    for k in ok:
        i,j=(N if k[0]=="N" else W)[int(k[1:])]
        a,b=M[i][1],O[j][1]
        if k=="W288": a,b="vingt trois livres trois sols","vingt-une livres onze sols"
        f.write(f"| {M[i][2]} | {O[j][2]} | {a} | {b} | {c(M,i)} |\n")
print(len(ok),len(N)+len(W))
