import pickle
from PIL import Image,ImageDraw,ImageFont
M,O,ops=pickle.load(open("align.pkl","rb"));keep=pickle.load(open("keep.pkl","rb"))
def rng(s):
    out=[]
    for p in s.split():
        if "-" in p: a,b=map(int,p.split("-"));out+=range(a,b+1)
        else: out.append(int(p))
    return out
import sys
ids=rng(sys.argv[1])
def path(n): return "/Volumes/muzik4djay/commentary/archive/calmet_onb/01_genese_1707/page_%04d.jpg"%n
font=ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc",20)
cells=[];cache={}
for k in ids:
    r,kind,i1,i2,j1,j2=keep[k]
    j=j1 if j2>j1 else j1-1
    x,y,w,h=O[j][3]; n=O[j][2]
    if n not in cache: cache={n:Image.open(path(n)).convert("L")}
    for q in range(j+1,j2):
        X,Y,W,H=O[q][3]
        if O[q][2]==n and abs(Y-y)<40: w=max(w,X+W-x)
    if kind=="drop": x=x+w; w=10
    c=cache[n].crop((x-270,y-6,x+w+270,y+h+6)); d=ImageDraw.Draw(c); d.line((270,c.height-3,270+w,c.height-3),fill=0,width=4)
    if c.width>820: c=c.crop((0,0,820,c.height))
    c.thumbnail((640,100))
    t=" ".join(M[i][1] for i in range(i1,i2)) or "(none)"; o=" ".join(O[q][1] for q in range(j1,j2)) or "(none)"
    cell=Image.new("L",(850,max(c.height,54)),255); d=ImageDraw.Draw(cell)
    d.text((3,2),f"#{k}\nT: {t[:18]}\nO: {o[:18]}",font=font,fill=0); cell.paste(c,(200,0)); cells.append(cell)
for s in range(0,len(cells),36):
    g=cells[s:s+36]; cols=[g[:18],g[18:]]
    H=max(sum(c.height+5 for c in col) for col in cols)
    S=Image.new("L",(1710,H),110)
    for ci,col in enumerate(cols):
        y=0
        for c in col: S.paste(c,(ci*860,y)); y+=c.height+5
    S.save(f"r{s//36+1:02d}.png")
print(len(cells),(len(cells)+35)//36)
