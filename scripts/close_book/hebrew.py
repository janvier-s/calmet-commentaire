"""Genesis: sheets of each page's footnote area with our Hebrew notes under it. Usage (repo root): hebrew.py OUTDIR"""
import json,re,sys,glob,textwrap
from PIL import Image,ImageDraw,ImageFont
O=sys.argv[1]
F=ImageFont.truetype('/System/Library/Fonts/Supplemental/Times New Roman.ttf',27)
HE=re.compile('[\u0590-\u05ff]')
tiles=[];pages=[]
for f in sorted(glob.glob('data/01_genese/normalized/page_*.json')):
    p=int(f[-9:-5]);notes=[x for x in json.load(open(f)).get('footnotes',[]) if HE.search(x['text'])]
    if not notes: continue
    d=json.load(open('scripts/cache/onb_ocr/01_genese_1707/page_%04d.json'%(p+8)));W,H=d['size']
    v=Image.open('/Volumes/muzik4djay/commentary/archive/calmet_onb/01_genese_1707/page_%04d.jpg'%(p+8)).convert('L');s=v.width/W
    MK=re.compile(r'^\W{0,2}\(\s?a\s?[\)\}J\]]')
    A=[l['box'] for l in d['lines'] if l['box'][1]>H*.4 and MK.match(' '.join(w['t'] for w in l['words']))]
    top=(max(b[1] for b in A)-25) if A else H*.68
    low=[l['box'] for l in d['lines'] if l['box'][1]>=top and l['box'][2]>60]
    if not low: top=H*.5;low=[l['box'] for l in d['lines'] if l['box'][1]>=top and l['box'][2]>60]
    x0=max(0,min(b[0] for b in low)-20);x1=min(W,max(b[0]+b[2] for b in low)+20);bot=max(b[1]+b[3] for b in low)+15
    c=v.crop((int(x0*s),int(top*s),int(x1*s),int(min(H,bot)*s)));c=c.resize((900,int(c.height*900/c.width)))
    txt=[]
    for x in notes: txt+=textwrap.wrap('%s %s'%(x['marker'],x['text'].replace('\n',' ')),68)
    t=Image.new('L',(900,c.height+32+len(txt)*34+8),255);dr=ImageDraw.Draw(t);dr.text((4,2),'p%d'%p,fill=0,font=F);t.paste(c,(0,32));y=c.height+36
    for ln in txt: dr.text((10,y),ln,fill=0,font=F,direction='ltr');y+=34
    dr.line((0,t.height-3,900,t.height-3),fill=0,width=6);tiles.append(t);pages.append(p)
sheets=[[[],[]]];hs=[0,0];ps=[[]]
for t,p in zip(tiles,pages):
    c=0 if hs[0]<=hs[1] else 1
    if hs[c]+t.height>1800 and sheets[-1][0]: sheets.append([[],[]]);ps.append([]);hs=[0,0];c=0
    sheets[-1][c].append(t);hs[c]+=t.height;ps[-1].append(p)
for k,cs in enumerate(sheets):
    o=Image.new('L',(1810,max(sum(t.height for t in c) for c in cs)),128)
    for j,c in enumerate(cs):
        y=0
        for t in c:o.paste(t,(j*910,y));y+=t.height
    o.save(O+'/h%02d.png'%k)
print(len(tiles),'pages',len(sheets),'sheets')
