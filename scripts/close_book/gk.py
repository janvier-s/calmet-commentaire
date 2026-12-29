import json,glob,re,textwrap
from PIL import Image,ImageDraw,ImageFont
B='/Users/Janvier/Work/30-39-publications/31-calmet/31.01-calmet-commentaire/'
F=ImageFont.truetype('/System/Library/Fonts/Supplemental/Times New Roman.ttf',21)
done=set()
for o in json.load(open('fnloss.json')): done.add((o['page'],o['marker']))
done|={(349,'(f)'),(349,'(h)'),(139,'(f)'),(519,'(b)'),(683,'(i)'),(759,'(g)'),(804,'(f)'),(857,'(d)'),(906,'(a)'),(912,'(e)')}
MK=re.compile(r'^\W{0,2}\(\s?([a-z]{1,2})\s?[\)\}J\]]')
tiles=[];index=[];nofind=[]
for f in sorted(glob.glob(B+'data/01_genese/normalized/page_*.json')):
    p=int(f[-9:-5])
    notes=[x for x in json.load(open(f)).get('footnotes',[]) if re.search('[Ͱ-Ͽἀ-῿]{2}',x['text']) and (p,x['marker']) not in done]
    if not notes: continue
    d=json.load(open(B+'scripts/cache/onb_ocr/01_genese_1707/page_%04d.json'%(p+8)));W,H=d['size']
    L=[(l['box'],' '.join(w['t'] for w in l['words'])) for l in d['lines']]
    A=[b for b,t in L if b[1]>H*.4 and MK.match(t) and MK.match(t)[1]=='a']
    v=Image.open('/Volumes/muzik4djay/commentary/archive/calmet_onb/01_genese_1707/page_%04d.jpg'%(p+8)).convert('L');s=v.width/W
    order=[]
    if A:
        a=max(A,key=lambda b:b[1]);top=a[1]-12;mid=a[0]+W*.30
        area=[(b,t) for b,t in L if b[1]>=top and b[2]>40]
        for col in (0,1): order+=[(col,b,t) for b,t in sorted(area,key=lambda x:x[0][1]) if (b[0]>mid)==col]
    for x in notes:
        m=x['marker'].strip('()')
        st=[i for i,(c,b,t) in enumerate(order) if MK.match(t) and MK.match(t)[1]==m]
        seg=[]
        if st:
            for c,b,t in order[st[0]:]:
                if seg and MK.match(t): break
                seg.append((c,b))
        if not seg: nofind.append((p,m));continue
        parts=[]
        for col in (0,1):
            bs=[b for c,b in seg[:14] if c==col]
            if not bs: continue
            x0=min(b[0] for b in bs)-10;x1=max(b[0]+b[2] for b in bs)+15;x1=max(x1,x0+W*.31)
            y0=min(b[1] for b in bs)-6;y1=max(b[1]+b[3] for b in bs)+10
            c_=v.crop((int(x0*s),int(y0*s),int(x1*s),int(y1*s)));k=690/c_.width
            parts.append(c_.resize((690,max(1,int(c_.height*k)))))
        txt=[]
        for ln in x['text'].split('\n'): txt+=textwrap.wrap(ln,66) or ['']
        h=22+sum(q.height for q in parts)+len(txt)*25+10
        t=Image.new('L',(700,h),255);dr=ImageDraw.Draw(t);n=len(index);dr.text((4,0),'[%d] p%d %s'%(n,p,m),fill=0,font=F);y=22
        for q in parts:t.paste(q,(5,y));y+=q.height
        for ln in txt:dr.text((8,y+2),ln,fill=0,font=F);y+=25
        dr.line((0,h-2,700,h-2),fill=0,width=4);tiles.append(t);index.append((p,x['marker'],x['text']))
# pack two columns, max height 1500
sheets=[];cols=[[],[]];hs=[0,0]
for t in tiles:
    c=0 if hs[0]<=hs[1] else 1
    if hs[c]+t.height>1500 and (cols[0] or cols[1]):
        sheets.append(cols);cols=[[],[]];hs=[0,0];c=0
    cols[c].append(t);hs[c]+=t.height
sheets.append(cols)
for k,cs in enumerate(sheets):
    o=Image.new('L',(1400,max(sum(t.height for t in c) for c in cs)),255)
    for j,c in enumerate(cs):
        y=0
        for t in c:o.paste(t,(j*700,y));y+=t.height
    o.save('fn/g%02d.png'%k)
json.dump(index,open('gk.json','w'),ensure_ascii=False)
print(len(index),'notes',len(sheets),'sheets; not located',len(nofind),nofind[:60])
