import json,re,textwrap
from PIL import Image,ImageDraw,ImageFont
exec(open('gk.py').read().split("tiles=[];index")[0])
src=open('gk.py').read()
# rerun locator to get the list of unlocated notes
g={}; exec(src.split("# pack two columns")[0],g)
nf=g['nofind'];pages=sorted({p for p,m in nf})
tiles=[]
for p in pages:
    d=json.load(open(B+'scripts/cache/onb_ocr/01_genese_1707/page_%04d.json'%(p+8)));W,H=d['size']
    v=Image.open('/Volumes/muzik4djay/commentary/archive/calmet_onb/01_genese_1707/page_%04d.jpg'%(p+8)).convert('L');s=v.width/W
    A=[l['box'] for l in d['lines'] if l['box'][1]>H*.4 and MK.match(' '.join(w['t'] for w in l['words'])) and MK.match(' '.join(w['t'] for w in l['words']))[1] in 'abc']
    top=(min(b[1] for b in A)-40) if A else H*.72
    bot=max((l['box'][1]+l['box'][3] for l in d['lines'] if l['box'][2]>60),default=H*.93)+20
    low=[l['box'] for l in d['lines'] if l['box'][1]>=top and l['box'][2]>60]
    x0=max(0,min(b[0] for b in low)-20);x1=min(W,max(b[0]+b[2] for b in low)+20)
    c=v.crop((int(x0*s),int(top*s),int(x1*s),int(min(H,bot)*s)));c=c.resize((900,int(c.height*900/c.width)))
    notes={x['marker'].strip('()'):x['text'] for x in json.load(open(B+'data/01_genese/normalized/page_%04d.json'%p))['footnotes']}
    txt=[]
    for q,m in nf:
        if q==p: txt+=textwrap.wrap('p%d %s %s'%(p,m,notes[m].replace('\n',' ')),84)
    t=Image.new('L',(900,c.height+len(txt)*25+14),255);t.paste(c,(0,0));dr=ImageDraw.Draw(t);y=c.height+2
    for ln in txt:dr.text((8,y),ln,fill=0,font=F);y+=25
    dr.line((0,t.height-3,900,t.height-3),fill=0,width=6);tiles.append(t)
sheets=[];cur=[[],[]];hs=[0,0]
for t in tiles:
    c=0 if hs[0]<=hs[1] else 1
    if hs[c]+t.height>1700 and cur[0]: sheets.append(cur);cur=[[],[]];hs=[0,0];c=0
    cur[c].append(t);hs[c]+=t.height
sheets.append(cur)
for k,cs in enumerate(sheets):
    o=Image.new('L',(1800,max(sum(t.height for t in c) for c in cs)),255)
    for j,c in enumerate(cs):
        y=0
        for t in c:o.paste(t,(j*900,y));y+=t.height
    o.save('fn/r%02d.png'%k)
print(len(pages),'pages',len(sheets),'sheets')
