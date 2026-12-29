import sys; from lib import *
for n in map(int,sys.argv[1:]):
    d=load(n)
    body=' '.join(mod(v) for k,v in d.items() if k.startswith('body_text'))
    ws=sorted(set(re.findall(r"[A-Za-zÀ-ÿœæ]{3,}",body)))
    print(f'## {n}:',' ¦ '.join(diffs(n,body)))
