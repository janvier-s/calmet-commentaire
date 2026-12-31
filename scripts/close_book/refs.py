"""Flag reference notes whose numbers or names differ from the first transcription (raw_json)."""
import json,re,collections,unicodedata,sys
import book
from book import DATA
B=str(DATA/book.VOL)
V=dict(i=1,v=5,x=10,l=50,c=100)
def rom(s): return sum(-V[c] if i+1<len(s) and V[c]<V[s[i+1]] else V[c] for i,c in enumerate(s))
def nums(s):
    out={int(x) for x in re.findall(r'\d+',s)}
    for w in re.findall(r'(?<![\w’\'])(?:[IVXLC]+|[ivxlc]+)(?![\w’\'])',s):
        if len(w)>1 or w in 'IVXL': out.add(rom(w.lower()))
    return out
def key(w):
    w=''.join(c for c in unicodedata.normalize('NFD',w.lower().replace('æ','e').replace('œ','e')) if not unicodedata.combining(c))
    return w.replace('y','i').replace('j','i').replace('ph','f').replace('th','t').replace('h','').replace('ae','e')
ALIAS={'ier':'ier','gen':'gen','matt':'mat','reg':'roi','par':'par','psal':'psa','eccli':'ecclesiastique','eccle':'ecclesiaste','sap':'sagesse','joan':'iean','ioan':'iean','ioh':'iean','ios':'io','aug':'augustin','cant':'cantique','esdr':'esdras','num':'nombre','judic':'iuge','iudic':'iuge','isai':'isaie','ezec':'ezecie','plin':'pline','strab':'strabon','euseb':'eusebe','clem':'clement','hier':'ierome','ieron':'ierome','exod':'exode','levit':'levitique','deut':'deuteronome','rom':'romain','heb':'ebreu','act':'acte','petr':'pierre','diod':'diodore','herodot':'erodote','bochart':'bocart','apoc':'apocalipse','vid':'voiez','vide':'voiez','theodoret':'teodoret'}
STOP={'lib','cap','hom','homil','in','de','ad','et','pag','tom','liv','chap','s','v','vide','vid','contra','epist','ep','quaest','qu','art','dist','serm','orat','ibid','apud','voyez','saint','sur','le','la'}
def names(s): return [key(w) for w in re.findall(r'[A-ZÉÆ][\wæœ]{2,}',s) if key(w) not in STOP and not re.fullmatch('[ivxlc]+',w.lower())]
def match(n,ours):
    n2=ALIAS.get(n,n)
    return any(o.startswith(n2[:3]) or o.startswith(n[:3]) for o in ours)
out=[];total=0;noraw=[]
for p in book.PAGES:
    try: n=json.load(open(f'{B}/normalized/page_{p:04d}.json'));r=json.loads(open(f'{B}/raw_json/commentaire/page_{p:04d}.json').read(),strict=False)
    except (FileNotFoundError,json.JSONDecodeError): print('skip',p);continue
    rm={x.get('marker'):x.get('text') or '' for x in r.get('footnotes') or []}
    for x in n.get('footnotes',[]):
        t=x['text']
        if re.search('[\u0590-\u05ff\u0370-\u03ff\u1f00-\u1fff]',t): continue
        a=rm.get(x['marker'])
        if a is None: noraw.append((p,x['marker'],t));continue
        total+=1
        lost=nums(a)-nums(t);new=nums(t)-nums(a)
        an=names(a);ours=[key(w) for w in re.findall(r'[\wæœ]{3,}',t)]
        miss=[w for w in an if not match(w,ours)]
        why=[]
        if lost: why.append('-%s'%sorted(lost))
        if new: why.append('+%s'%sorted(new))
        if an and len(miss)*2>len(an): why.append('names')
        if why: out.append((p,x['marker'],' '.join(why),a,t))
json.dump(out,open(sys.argv[1],'w'),ensure_ascii=False)
json.dump(noraw,open(sys.argv[1]+'.noraw','w'),ensure_ascii=False)
c=collections.Counter()
for o in out: c['names' if 'names' in o[2] else 'lost+new' if '-' in o[2] and '+' in o[2] else 'lost' if '-' in o[2] else 'new']+=1
print(total,'compared',len(out),'flagged',dict(c),'noraw',len(noraw))
print('chars',sum(len(o[3])+len(o[4]) for o in out))
