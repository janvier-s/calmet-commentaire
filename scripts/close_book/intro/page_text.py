import sys; from lib import *
n=int(sys.argv[1]); h=int(sys.argv[2]); d=load(n)
t=mod(d['body_text'])+'\n'+'\n'.join(f["marker"]+' '+f['text'].replace('ſ','s') for f in d.get('footnotes') or [])
print(t[h*3500:(h+1)*3500])
