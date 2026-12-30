# lay.py - put the chosen takes on one time line -> film/words.json (frames of every caption piece) and vo.wav
import json,sys,numpy as np,soundfile as sf
P=json.load(open('picks.json')); SR=48000; START=.12
#      0    1    2    3    4    5    6    7     8     9    10   11   12   13   14   15   16   17   18   19   20
GAP=[ .52, .50, .58, .62, .64, .55, .95, 1.30, 1.15, 1.0, .68, .85, .95, 1.15, 1.20, 1.0, 1.05, 1.10, 1.0, 1.50, 2.5]
HOLD={17:(4,.38)} # extra silence before a piece: line -> (piece, seconds)
def lev(y):
    w=int(.05*SR); e=np.sqrt(np.convolve(y*y,np.ones(w)/w,'same')); return np.sqrt(np.mean(y[e>e.max()*.1]**2))
pieces=[];ends=[];caps=[];t=START;out=np.zeros(SR*150)
for i,p in enumerate(P):
    j=json.load(open(p+'.json')); y,sr=sf.read(p+'.wav'); y=y if y.ndim==1 else y.mean(1)
    y=y[int(j['a']*sr):int(j['b']*sr)+int(.03*sr)]; n=int(len(y)*SR/sr); y=np.interp(np.linspace(0,len(y)-1,n),np.arange(len(y)),y) if sr!=SR else y
    y=y*.12/lev(y); pc=[dict(w) for w in j['pcs']]
    if i in HOLD:
        q,h=HOLD[i]; lo=pc[q-1]['e']; hi=pc[q]['s']; a=int(max(0,lo-.03)*SR); b=int((hi+.03)*SR); e=np.convolve(y[a:b]**2,np.ones(960)/960,'same'); c=a+int(np.argmin(e)) # cut at the quietest point
        f=int(.012*SR); L=y[:c].copy(); L[-f:]*=np.linspace(1,0,f); R=y[c:].copy(); R[:f]*=np.linspace(0,1,f); y=np.concatenate([L,np.zeros(int(h*SR)),R])
        for w in pc[q:]: w['s']+=h; w['e']+=h
    f=int(.008*SR); y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f); a=int(t*SR); out[a:a+len(y)]+=y; dur=len(y)/SR
    pieces.append([max(0,round((t+max(0,w['s']))*30)) for w in pc]); ends.append(round((t+dur)*30)); caps+=[{'w':w['w'],'s':round(t+max(0,w['s']),3),'e':round(t+w['e'],3)} for w in pc]; t+=dur+GAP[i]
LEN=round(t*30); out=out[:int(LEN/30*SR)]; out*=.7/np.abs(out).max(); sf.write('vo.wav',out,SR); json.dump({'pieces':pieces,'ends':ends,'len':LEN,'caps':caps},open('film/words.json','w'),ensure_ascii=False,indent=0)
for i,(p,e) in enumerate(zip(pieces,ends)): print(i,p,e,'%.1f s'%((e-p[0])/30))
print('LEN',LEN,LEN/30)
