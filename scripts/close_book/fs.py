import json,glob,re,collections
R='/Users/Janvier/Work/30-39-publications/31-calmet/31.01-calmet-commentaire/data/01_genese/'
def fs(o):
  if isinstance(o,dict):
    if 'marker' in o and 'text' in o: yield o
    for v in o.values(): yield from fs(v)
  elif isinstance(o,list):
    for v in o: yield from fs(v)
def load(d,p): return {f['marker'].strip('()'):f['text'] for f in fs(json.load(open(R+d+'/page_%04d.json'%p)))}
