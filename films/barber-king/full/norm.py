# compare what the recogniser heard with the script after folding spellings that sound the same in Burmese
import re,glob
def n(s):
    s=re.sub('္','်',s)
    for a,b in (('ိတ်','ိပ်'),('ုတ်','ုပ်'),('ုန်','ုံ'),('ုံ်','ုံ'),('ုန','ုံ'),('ည်','ယ်'),('ဲ်','ယ်'),('တ်','ပ်'),('န်','င်'),('မ်','င်'),('ဆ','စ'),('ကျ','က်ရ'),('ကြ','က်ရ'),('ဒ','သ'),('ဓ','ထ'),('ဲ','ယ်'),('့',''),('း','')): s=s.replace(a,b)
    return s
def ed(a,b):
    d=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        p,d[0]=d[0],i
        for j,y in enumerate(b,1): p,d[j]=d[j],min(d[j]+1,d[j-1]+1,p+(x!=y))
    return d[-1]
R=[]
import os
for f in [x for x in sorted(glob.glob('score*.log'))]:
    L=open(f).read().split('\n')
    for i,l in enumerate(L):
        m=re.match(r'(\d\d_s\d+) cer ([\d.]+) dur ([\d.]+).*gap ([\d.]+)',l)
        if m: a,b=n(L[i+1].strip()),n(L[i+2].strip()); R.append((m[1],round(ed(a,b)/len(a),3),float(m[2]),float(m[3]),float(m[4]),b))
for r in sorted(R): print(*r)
