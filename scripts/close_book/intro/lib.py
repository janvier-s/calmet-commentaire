"""A volume's intro (CALMET_BOOK, 01_genese if unset): rule pass on raw_json/intro (mod), and word diffs against the Vienna OCR (diffs). RUNBOOK 6c."""
import json,glob,sys,re,os,unicodedata,difflib,subprocess
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0,R+'/scripts')
import clean_mechanical as cm, modernize_inplace as mi
sys.path.insert(0,os.path.dirname(__file__)); import gfix
VOL=os.environ.get('CALMET_BOOK') or '01_genese'
RAW=f'{R}/data/{VOL}/raw_json/intro'; OUT=f'{R}/data/{VOL}/intro'
ROW=json.load(open(R+'/scripts/close_book/volumes.json'))[VOL]
OCR=f"{R}/scripts/cache/onb_ocr/{ROW['onb']}"
SCANS=(os.environ.get('CALMET_ONB') or '/Volumes/muzik4djay/commentary/archive/calmet_onb')+'/'+ROW['onb']
def image(n): # Vienna image number of intro page n: "intro" in volumes.json, one offset or page ranges
    o=ROW['intro']
    return n+o if isinstance(o,int) else next((n+x for a,b,x in o if a<=n<=b),None)
def mt(s):
    r=mi.modernize_text(s); return r[0] if isinstance(r,tuple) else r
def mod(s):
    s=unicodedata.normalize('NFC',s).replace('ċ','c').replace('Ċ','C').replace('’',"'").replace('ſ','s').replace('&c.','etc.').replace('&','et')
    out=[]
    for para in s.split('\n'):
        out.append(mt(cm.fix_spelling(para)) if para.strip() else para)
    return gfix.glob_fix("\n".join(out))
def path(n): return glob.glob(f'{RAW}/*/page_{n:04d}.json')[0]
def load(n): return json.load(open(path(n),encoding='utf-8'))
def key(w):
    w=unicodedata.normalize('NFD',w.lower().replace('ſ','s'))
    w=''.join(c for c in w if c.isalnum())
    return w.replace('f','s').replace('oi','ai').replace('y','i').replace('z','s')
def ocr_text(n):
    d=json.load(open(f'{OCR}/page_{image(n):04d}.json'))
    t=''
    for l in d['lines']:
        s=' '.join(w['t'] for w in l['words'])
        if t.endswith('-'): t=t[:-1]+s
        else: t+=' '+s
    return t
def diffs(n,body):
    o=mod(ocr_text(n)); a=[w for w in re.split(r"[\s'’]+",body) if key(w)]; b=[w for w in re.split(r"[\s'’]+",o) if key(w)]
    sm=difflib.SequenceMatcher(None,[key(w) for w in a],[key(w) for w in b],autojunk=False)
    ops=sm.get_opcodes(); out=[]
    matched=[i for i,x in enumerate(ops) if x[0]=='equal' and x[2]-x[1]>2]
    for i,(t,i1,i2,j1,j2) in enumerate(ops):
        if t=='equal' or not matched or i<matched[0] or i>matched[-1]: continue
        x=''.join(key(w) for w in a[i1:i2]); y=''.join(key(w) for w in b[j1:j2])
        if x==y or re.fullmatch(r'[a-z]?',x+y): continue
        if x and y and i2-i1<=2 and j2-j1<=2 and difflib.SequenceMatcher(None,x,y).ratio()>0.8 : continue
        if i2-i1==0 and j2-j1==1 and len(y)<3: continue
        out.append(f"{' '.join(a[max(0,i1-2):i1])} [{' '.join(a[i1:i2])} | {' '.join(b[j1:j2])}]")
    return out

