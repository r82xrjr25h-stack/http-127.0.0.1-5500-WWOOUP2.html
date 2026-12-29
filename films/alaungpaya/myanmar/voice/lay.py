"""lay.py : best take per line, natural speed, short breaths -> work/vo.wav, work/words.json, work/time.json (frames of every caption piece), work/caps.txt, work/N"""
import json,glob,re,subprocess,numpy as np
SR=48000; L=[l.strip() for l in open('script_my.txt') if l.strip()]
try: PICK={int(k):str(v) for k,v in json.load(open('pick.json')).items()}
except FileNotFoundError: PICK={}
GAP={0:.35,1:1.0,2:.50,3:.45,4:.90,5:.45,6:.80,7:.35,8:1.05,9:.50,10:.55,11:.65,12:.35,13:.90,14:.75,15:.45,16:.85,17:.75,18:.60,19:.50,20:.95,21:.85,22:.95,23:.75,24:.70,25:.85,26:1.9}   # breath after a line
SPEED=1.0; t0=.0; X=[]; ev=[]; words=[]; T=[]
for i in range(len(L)):
    c=[]
    for f in sorted(glob.glob(f'vo/{i:02d}_s*.json')):
        s=re.search(r'_s(\d+)',f)[1]; d=json.load(open(f)); c.append((d['cer'] if i not in PICK or PICK[i]==s else 9,s,f,d))
    cer,seed,f,d=min(c,key=lambda q:q[0])
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(d['a']),'-t',str(d['b']-d['a']),'-i',f[:-5]+'.wav','-af',f'atempo={SPEED:.4f},highpass=f=70','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
    k=int(.012*SR); x[:k]*=np.linspace(0,1,k); x[-2*k:]*=np.linspace(1,0,2*k); q=int(.05*SR); en=np.sqrt((x[:len(x)//q*q].reshape(-1,q)**2).mean(1)); x*=.1/np.sqrt((en[en>.1*en.max()]**2).mean())
    P=[(t0+max(0,p['s'])/SPEED,t0+p['e']/SPEED) for p in d['pcs']]; T.append([[round(a*30,2),round(b*30,2)] for a,b in P])
    for j,(p,(a,b)) in enumerate(zip(d['pcs'],P)):
        ev.append([i,j,a,b]); ww=p['w'].split(); u=np.cumsum([0]+[len(z) for z in ww])/sum(map(len,ww)); words+=[dict(w=z,s=round(a+(b-a)*u[n],3),e=round(a+(b-a)*u[n+1],3)) for n,z in enumerate(ww)]
    X.append((t0,x)); end=P[-1][1]; print(f'{i:2d} seed {seed} cer {cer:.2f} {t0:6.2f} - {end:6.2f}  length {end-t0:.2f}'); t0=max(end,t0+len(x)/SR-.12)+GAP[i]
N=int(np.ceil(t0*30)); out=np.zeros(int(N/30*SR)); 
for a,x in X: a=int(a*SR); x=x[:len(out)-a]; out[a:a+len(x)]+=x
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2,alimiter=limit=0.9','-ar',str(SR),'-c:a','pcm_s16le','work/vo.wav'],input=out.astype(np.float32).tobytes(),check=True)
json.dump(words,open('work/words.json','w'),ensure_ascii=False); json.dump(dict(N=N,T=T),open('work/time.json','w')); open('work/N','w').write(str(N))
F=['blank']*N
for n,x in enumerate(ev):
    a=0 if n==0 else max(0,round((x[2]-.04)*30)); nx=round((ev[n+1][2]-.04)*30) if n+1<len(ev) else N
    if n+1==len(ev) or ev[n+1][0]!=x[0]: nx=min(nx,round((x[3]+.45)*30))
    for f in range(a,min(nx,N)): F[f]=f'{x[0]:02d}_{x[1]}'
open('work/caps.txt','w').write('\n'.join(F)); G=[(k,len(list(g))) for k,g in __import__('itertools').groupby(F)]
print('N',N,'=',round(N/30,2),'s,',len([1 for k,_ in G if k!='blank']),'captions, shortest',min(n for k,n in G if k!='blank'),[k for k,n in G if n<9 and k!='blank'])
