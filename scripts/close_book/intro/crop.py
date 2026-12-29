# usage: crop.py out.png n:word[:before:after] ...  -> lines around the OCR line holding word, stacked
import sys,json
from PIL import Image
from lib import OCR,key
V='/Volumes/muzik4djay/commentary/archive/calmet_onb/01_genese_1707'
parts=[]
for a in sys.argv[2:]:
    p=a.split(':'); n=int(p[0]); w=p[1]; b=int(p[2]) if len(p)>2 else 1; af=int(p[3]) if len(p)>3 else 1
    L=json.load(open(f'{OCR}/page_{n+6:04d}.json'))['lines']
    i=next((i for i,l in enumerate(L) if key(w) in key(''.join(x['t'] for x in l['words']))),None)
    if i is None: print('not found',a); continue
    sel=L[max(0,i-b):i+af+1]
    x0=min(l['box'][0] for l in sel)-10; y0=min(l['box'][1] for l in sel); x1=max(l['box'][0]+l['box'][2] for l in sel)+10; y1=max(l['box'][1]+l['box'][3] for l in sel)
    c=Image.open(f'{V}/page_{n+6:04d}.jpg').convert('L').crop((x0,y0,x1,y1)); c.thumbnail((1100,2000)); parts.append(c)
W=max(c.width for c in parts); H=sum(c.height+12 for c in parts)
o=Image.new('L',(W,H),0); y=0
for c in parts:
    bg=Image.new('L',(W,c.height),255); bg.paste(c,(0,0)); o.paste(bg,(0,y)); y+=c.height+12
o.save(sys.argv[1])
