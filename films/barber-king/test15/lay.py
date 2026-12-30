# lay.py - put the chosen takes on one time line -> words.json (frames of every caption piece) and vo.wav
import json,sys,numpy as np,soundfile as sf
picks=sys.argv[1:4]; START=.12; GAPS=[.52,.50]; SR=48000
pieces=[];ends=[];caps=[];t=START;out=np.zeros(int(SR*17))
for i,p in enumerate(picks):
    j=json.load(open(p+'.json')); y,sr=sf.read(p+'.wav'); y=y if y.ndim==1 else y.mean(1)
    y=y[int(j['a']*sr):int(j['b']*sr)+int(.03*sr)]
    n=int(len(y)*SR/sr); y=np.interp(np.linspace(0,len(y)-1,n),np.arange(len(y)),y) if sr!=SR else y
    f=int(.008*SR); y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f)
    a=int(t*SR); out[a:a+len(y)]+=y; dur=len(y)/SR
    fr=[max(0,round((t+max(0,w['s']))*30)) for w in j['pcs']]; pieces.append(fr); ends.append(round((t+dur)*30))
    caps+=[{'w':w['w'],'s':round(t+max(0,w['s']),3),'e':round(t+w['e'],3)} for w in j['pcs']]
    t+=dur+(GAPS[i] if i<2 else 0)
LEN=round((t+.85)*30); out=out[:int(LEN/30*SR)]; out*=.7/np.abs(out).max(); sf.write('vo.wav',out,SR)
json.dump({'pieces':pieces,'ends':ends,'len':LEN,'caps':caps},open('film/words.json','w'),ensure_ascii=False,indent=0); print(pieces,ends,LEN,LEN/30)
