import json,os,re,sys
from lib import *
import importlib
X=importlib.import_module('fixes_'+VOL); F,FN,TITLE=X.F,X.FN,X.TITLE
def typo(s):  # footnotes: as printed, long s and ampersand only (Latin is never run through the French rules)
    return s.replace('ſ','s').replace('ċ','c').replace('&c.','etc.').replace('&c;','etc.').replace('&','et')
bad=0
for n in sorted(F):
    d=load(n); out={}
    for k,v in d.items():
        if k=='body_text':
            t=getattr(X,'tidy',str)(mod(v))
            for old,new in F[n]:
                c=t.count(old)
                if c!=1: print(n,'BODY count',c,repr(old)); bad+=1
                t=t.replace(old,new)
            out[k]=getattr(X,'finish',str)(t)
        elif k=='footnotes':
            if getattr(X,'WHOLE_NOTES',False):  # the fixes file lists every note of the page, read on the image
                out[k]=[{'marker':m,'text':typo(t)} for m,t in FN[n].items()]
            else:
                out[k]=[{'marker':f['marker'],'text':FN.get(n,{}).get(f['marker'],typo(f['text']))} for f in v]
        elif k=='section_title': out[k]=TITLE.get(n) or ('PRÉFACE' if 'preface' in path(n) else re.sub(r'\.\s*[xlvij]*$','',mod(v),flags=re.I))
        else: out[k]=v
    dst=path(n).replace('/raw_json/intro/','/intro/')
    os.makedirs(os.path.dirname(dst),exist_ok=True)
    json.dump(out,open(dst,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
for n,page in getattr(X,'PAGES',{}).items():  # written out whole in the fixes file
    # 'part/page_NNNN': the second part of a page two parts share
    dst=OUT+'/'+n+'.json' if isinstance(n,str) else path(n).replace('/raw_json/intro/','/intro/')
    os.makedirs(os.path.dirname(dst),exist_ok=True)
    json.dump(page,open(dst,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
for n,(part,head) in getattr(X,'SPLIT',{}).items():  # a page two parts share: cut at the heading
    src=path(n).replace('/raw_json/intro/','/intro/'); d=json.load(open(src,encoding='utf-8'))
    i=d['body_text'].find(head); assert i>0,(n,head)
    for dst,body in ((src,d['body_text'][:i].rstrip()),(f'{OUT}/{part}/page_{n:04d}.json',d['body_text'][i:])):
        os.makedirs(os.path.dirname(dst),exist_ok=True)
        notes=[f for f in d['footnotes'] if '^{'+f['marker']+'}' in body]
        title=TITLE.get((n,os.path.basename(os.path.dirname(dst))),d['section_title'])
        json.dump({**d,'body_text':body,'footnotes':notes,'section_title':title},open(dst,'w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('pages',len(F)+len(getattr(X,'PAGES',{})),'bad',bad)
