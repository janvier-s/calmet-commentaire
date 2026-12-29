# usage: python3 fncrop.py PAGE:MARK ...  -> fn/pPAGE_MARK.png (JM above, Vienna below)
import json,re,sys
from PIL import Image,ImageDraw
R='/Users/Janvier/Work/30-39-publications/31-calmet/31.01-calmet-commentaire/'
def lines(p):
    d=json.load(open(R+'scripts/cache/onb_ocr/01_genese_1707/page_%04d.json'%(p+8)))
    return d,sorted(d['lines'],key=lambda l:(l['box'][1],l['box'][0]))
for a in sys.argv[1:]:
    p,m=a.split(':');p=int(p)
    d,ls=lines(p);H=d['size'][1];W=d['size'][0]
    hit=[l['box'] for l in ls if l['box'][1]>H*.45 and re.search(r'\(\s?%s\s?\)'%m,' '.join(w['t'] for w in l['words'][:5]))]
    v=Image.open('/Volumes/muzik4djay/commentary/archive/calmet_onb/01_genese_1707/page_%04d.jpg'%(p+8)).convert('L')
    s=v.width/W
    y0=(max(h[1] for h in hit) if hit else H*.72)-40
    y1=min(H,y0+(360 if hit else H*.25))
    vc=v.crop((0,int(y0*s),v.width,int(y1*s)));vc=vc.resize((1500,int(vc.height*1500/vc.width)))
    j=Image.open(R+'data/01_genese/source_images/commentaire/page_%04d.png'%p).convert('L')
    f=y0/H
    jc=j.crop((0,int(j.height*max(0,f-.04)),j.width,int(j.height*min(1,f+(y1-y0)/H+.04))));jc=jc.resize((1500,int(jc.height*1500/jc.width)))
    o=Image.new('L',(1500,jc.height+vc.height+30),255);o.paste(jc,(0,0));o.paste(vc,(0,jc.height+30))
    ImageDraw.Draw(o).rectangle((0,jc.height+10,1500,jc.height+20),fill=0)
    o.save('fn/p%d_%s.png'%(p,m));print(p,m,bool(hit),o.size)
