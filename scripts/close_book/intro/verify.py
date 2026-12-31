import glob,json,subprocess
from lib import *
words={}
for f in sorted(glob.glob(OUT+'/*/*.json')):
    n=int(f[-9:-5]); d=json.load(open(f))
    if 'body_text' not in d: continue  # a table
    body=d['body_text']
    o=mod(ocr_text(n))
    a=[w for w in re.split(r"[\s'’]+",body) if key(w)]; b=[w for w in re.split(r"[\s'’]+",o) if key(w)]
    sm=difflib.SequenceMatcher(None,[key(w) for w in a],[key(w) for w in b],autojunk=False)
    ops=sm.get_opcodes(); big=[i for i,x in enumerate(ops) if x[0]=='equal' and x[2]-x[1]>2]
    out=[]
    for i,(t,i1,i2,j1,j2) in enumerate(ops):
        if t=='equal' or i<big[0] or i>big[-1]: continue
        x=''.join(key(w) for w in a[i1:i2]); y=''.join(key(w) for w in b[j1:j2])
        if x==y or len(x+y)<2: continue
        if difflib.SequenceMatcher(None,x,y).ratio()>0.85: continue
        out.append(f"[{' '.join(a[i1:i2])}|{' '.join(b[j1:j2])}]")
    if out: print(n,''.join(out)[:400])
    for w in re.findall(r"[A-Za-zÀ-ÿœæ]{3,}",body+' '+' '.join(x['text'] for x in d['footnotes'] if re.search(r'[éèêà]',x['text']))): words.setdefault(w,n)
r=subprocess.run(['hunspell','-d',os.path.expanduser('~/Library/Spelling/fr_FR'),'-l','-i','utf-8'],input='\n'.join(words),capture_output=True,text=True)
print('UNK',' '.join(f'{w}:{words[w]}' for w in r.stdout.split() if w[0].islower()))
print('OLD',' '.join(f'{w}:{words[w]}' for w in words if re.search(r'(ez|oit|oient|oître|ans|ens)$',w) and re.search(r'(ez|oit|oient|oître|[^ai]ans|[^ie]ens)$',w)))
