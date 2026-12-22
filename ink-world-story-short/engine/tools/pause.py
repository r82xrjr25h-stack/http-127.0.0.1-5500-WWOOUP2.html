#!/usr/bin/env python3
"""pause.py "turn.=.45" "soup?=.25" ...   adds silence after a word (first match, or word#index) in work/vo.wav and moves all later word times. Run once, directly after `make.sh voice`."""
import sys,json,wave,numpy as np
W=json.load(open('work/words.json')); r=wave.open('work/vo.wav'); SR=r.getframerate(); a=np.frombuffer(r.readframes(r.getnframes()),np.int16).copy(); r.close()
P=[]
for s in sys.argv[1:]:
    k,v=s.rsplit('=',1); i=int(k[1:]) if k[0]=='#' else next(i for i,w in enumerate(W) if w['w']==k); P.append((i,float(v)))
for i,v in sorted(P,reverse=True):
    t0,t1=W[i]['e'],W[i+1]['s'] if i+1<len(W) else W[i]['e']+.2
    s0,s1=int((t0-.05)*SR),int((t1+.03)*SR); h=int(.012*SR); e=np.array([np.abs(a[j:j+h].astype(float)).mean() for j in range(s0,max(s0+1,s1-h),h//2)]); c=s0+int(e.argmin())*(h//2)+h//2
    f=int(.004*SR); L,R=a[:c].copy(),a[c:].copy(); L[-f:]=(L[-f:]*np.linspace(1,0,f)).astype(np.int16); R[:f]=(R[:f]*np.linspace(0,1,f)).astype(np.int16); a=np.concatenate([L,np.zeros(int(v*SR),np.int16),R])
    for w in W[i+1:]: w['s']=round(w['s']+v,3); w['e']=round(w['e']+v,3)
    print(W[i]['w'],'+',v,'cut at',round(c/SR,3),'level there',round(e.min(),1))
o=wave.open('work/vo.wav','w'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes(a.tobytes()); o.close(); json.dump(W,open('work/words.json','w'))
open('web/words.js','w').write('// written by make.sh voice + pause.py: do not edit\nexport const WORDS = '+json.dumps(W)+';\n'); print('voice ends',W[-1]['e'],'s')
