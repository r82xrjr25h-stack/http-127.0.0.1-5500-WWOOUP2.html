import json,numpy as np,soundfile as sf
J=json.load(open('film/words.json'));m,sr=sf.read('mix0.wav');v,_=sf.read('vo.wav');m=m.mean(1);n=min(len(m),len(v));v=v[:n];m=m[:n]
g=(v@m)/(v@v);r=m-g*v;db=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9);w=int(.2*sr)
for i,(p,e) in enumerate(zip(J['pieces'],J['ends'])):
    a,b=int(p[0]/30*sr),int(e/30*sr);q=[(round(db(r[k:k+w])-db(g*v[a:b]),1),round(k/sr*30)) for k in range(a,b-w,w)];print(i,'effects minus voice %.1f'%(db(r[a:b])-db(g*v[a:b])),'loudest',sorted(q)[-2:])
