# mkpatch.py KITSRC OURSRC OUT.json : only our own insertions and cuts, as positions in the kit files, so the kit itself stays out of the repository
import sys,re,json,hashlib,difflib,os
K,O,F=sys.argv[1:]; R={}
def opc(x,y,base):
    pos=[base]
    for t in x: pos.append(pos[-1]+len(t))
    return [(pos[i],pos[j],i,j,k,l) for g,i,j,k,l in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes() if g!='equal']
tk=lambda s:re.findall(r'\w+|\s+|[^\w\s]',s)
for f in sorted(os.listdir(O)):
    a=f'{K}/{f}'; b=f'{O}/{f}'
    if not f.endswith('.js') or not os.path.exists(a): continue
    A,B=open(a).read(),open(b).read()
    if A==B: continue
    x,y=re.findall(r'[^;\n]*[;\n]|[^;\n]+$',A),re.findall(r'[^;\n]*[;\n]|[^;\n]+$',B); ops=[]
    for p0,p1,i,j,k,l in opc(x,y,0):
        s,t=tk(''.join(x[i:j])),tk(''.join(y[k:l]))
        if not s or not t or len(s)*len(t)>4e6: ops.append([p0,p1,''.join(t)]); continue
        ops+=[[a0,a1,''.join(t[kk:ll])] for a0,a1,_,_,kk,ll in opc(s,t,p0)]
    s=A
    for i,j,t in reversed(ops): s=s[:i]+t+s[j:]
    assert s==B; R[f]={'sha256':hashlib.sha256(A.encode()).hexdigest(),'ops':ops}; print(f,len(ops),'changes',sum(len(o[2]) for o in ops),'letters')
json.dump(R,open(F,'w'),ensure_ascii=False,indent=0)
