# apply_patch.py FILM/src kit_patch.json : puts our changes into fresh copies of the kit files
import sys,json,hashlib
for f,p in json.load(open(sys.argv[2])).items():
    q=f'{sys.argv[1]}/{f}'; s=open(q).read(); assert hashlib.sha256(s.encode()).hexdigest()==p['sha256'],f+' is not the untouched kit file'
    for i,j,t in reversed(p['ops']): s=s[:i]+t+s[j:]
    open(q,'w').write(s); print('ok',f)
