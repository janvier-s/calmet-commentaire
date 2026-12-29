import pickle,re
M,O,ops=pickle.load(open("align.pkl","rb"));keep=pickle.load(open("keep.pkl","rb"))
full=" ".join(m[0] for m in M)
for k in(155,379,601,609,725,647):
    r,kind,i1,i2,j1,j2=keep[k]; s=" ".join(O[j][0] for j in range(max(j1-3,0),j2))
    print(k,"in text elsewhere" if s in full else "absent","|",s,"|| text:"," ".join(M[i][1] for i in range(i1-8,i2+4)))

cat={
"Wrong name headings (Gen 25)":"554 558 561 572 574",
"Wrong numbers and fractions":"854 855 856",
"Wrong or missing words":"14 37 47 102 212 257 262 331 390 408 417 429 435 447 499 509 516 575 579 580 587 599 600 610 619 643 644 646 651 652 660 661 663 664 667 700 710 716 732 733 735 777 796 842 1002 1025 1120 1283 1314 1649 1701 567",
"la/sa, les/ses, des/les":"9 22 61 286 399 407 409 410 448 463 465 484 491 495 513 517 540 731 738 749 751 804 819 835 836 837 838",
"Latin missing or wrong":"155 379 601 609 725 645 647 770 376 430",
"Calmet's wording updated (maybe on purpose)":"702 789 236 1160 701 717 828 1114 234 434",
}
pickle.dump(cat,open("cat.pkl","wb"))
def ctx(i,a=6): return " ".join(m[1] for m in M[max(0,i-a):i+a+1])
with open("confirmed_errors.md") as f: first=f.read()
first=first.split("\n# Second pass")[0]
with open("confirmed_errors.md","w") as f:
    f.write(first)
    f.write("\n# Second pass\n\nColumns: text page, image, your text, print, context.\n")
    tot=0
    for name,ids in cat.items():
        ids=[int(x) for x in ids.split()]; tot+=len(ids)
        f.write(f"\n## {name} ({len(ids)})\n\n| text page | image | your text | print (OCR) | context |\n|---|---|---|---|---|\n")
        for k in sorted(ids,key=lambda k:keep[k][2]):
            r,kind,i1,i2,j1,j2=keep[k]
            t=" ".join(M[i][1] for i in range(i1,i2)) or "(missing)"
            o=" ".join(O[j][1] for j in range(j1,j2) if O[j][1]!="COMMENTAIRE.") or "(not in print)"
            if k in(854,855,856): o={854:"32/89",855:"35/89",856:"21/89"}[k]
            f.write(f"| {M[i1][2]} | {O[min(j1,len(O)-1)][2]} | {t} | {o} | {ctx(i1)} |\n")
    print({n:len(v.split()) for n,v in cat.items()},tot)
