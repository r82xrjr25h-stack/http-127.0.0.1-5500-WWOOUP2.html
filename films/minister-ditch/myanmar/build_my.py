"""build_my.py : best take per line -> work/vo.wav, work/words.json, work/caps.txt (one caption picture track)"""
import json,glob,re,subprocess,numpy as np
SR=48000; W=json.load(open('windows.json')); END=70.0; out=np.zeros(int(END*SR)); words=[]; ev=[]
try: PICK=json.load(open('pick.json'))
except FileNotFoundError: PICK={}
PAD={3:{4:.6},18:{2:.35},20:{2:.45,4:.42}}      # extra breath before a piece, so that the word meets its picture
for i,(s,e) in enumerate(W):
    best=None
    for f in sorted(glob.glob(f'vo/{i:02d}_s*.json')):
        d=json.load(open(f)); seed=re.search(r'_s(\d+)',f)[1]; r=(d['b']-d['a'])/(e-s-.06); t=max(1.0,min(r,1.25)); cost=d['cer']+max(0,r-1.06)*1.2+(9 if r>1.2 else 0)
        if str(i) in PICK and str(PICK[str(i)])!=seed: continue
        if best is None or cost<best[0]: best=(cost,f,d,r,t,seed)
    c,f,d,r,t,seed=best
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(d['a']),'-t',str(d['b']-d['a']),'-i',f[:-5]+'.wav','-af',f'atempo={t:.4f},highpass=f=70','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
    k=int(.012*SR); x[:k]*=np.linspace(0,1,k); x[-2*k:]*=np.linspace(1,0,2*k); q=int(.05*SR); en=np.sqrt((x[:len(x)//q*q].reshape(-1,q)**2).mean(1)); x*=.1/np.sqrt((en[en>.1*en.max()]**2).mean())
    sh=[0.]*len(d['pcs'])
    for j,g in sorted(PAD.get(i,{}).items(),reverse=True):
        lo,hi=int((d['pcs'][j-1]['e']/t-.06)*SR),int((d['pcs'][j]['s']/t+.06)*SR); h=int(.004*SR); ee=[(x[z-2*h:z+2*h]**2).mean() for z in range(lo,hi,h)]; z=lo+h*int(np.argmin(ee)); print('   breath',i,j,'cut level %.1f dB'%(10*np.log10(min(ee)/.01+1e-9)))
        l=x[:z].copy(); r2=x[z:].copy(); q=int(.015*SR); l[-q:]*=np.linspace(1,0,q); r2[:q]*=np.linspace(0,1,q); x=np.concatenate([l,np.zeros(int(g*SR)),r2])
        for v in range(j,len(sh)): sh[v]+=g
    a=int(s*SR); x=x[:len(out)-a]; out[a:a+len(x)]+=x
    for j,p in enumerate(d['pcs']):
        ps,pe=s+max(0,p['s'])/t+sh[j],s+p['e']/t+sh[j]; ev.append([i,j,ps]); ww=p['w'].split(); u=np.cumsum([0]+[len(z) for z in ww])/sum(map(len,ww))
        words+=[dict(w=z,s=round(ps+(pe-ps)*u[n],3),e=round(ps+(pe-ps)*u[n+1],3)) for n,z in enumerate(ww)]; last=pe
    ev[-1].append(last)
    print(f'{i:2d} seed {seed} cer {d["cer"]:.2f} fits x{r:.2f} speed {t:.2f} ends {s+len(x)/SR:.2f} next {e:.2f}')
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2,alimiter=limit=0.9','-ar',str(SR),'-c:a','pcm_s16le','work/vo.wav'],input=out.astype(np.float32).tobytes(),check=True)
json.dump(words,open('work/words.json','w'),ensure_ascii=False)
# captions: exact 30 fps list, blank after a pause
F=['blank']*2100
for n,x in enumerate(ev):
    a=0 if n==0 else max(0,round((x[2]-.04)*30)); nx=round((ev[n+1][2]-.04)*30) if n+1<len(ev) else 2100
    if len(x)>3: nx=min(nx,round((x[3]+.5)*30))
    for f in range(a,min(nx,2100)): F[f]=f'{x[0]:02d}_{x[1]}'
with open('work/caps.txt','w') as o:
    for f in F: o.write(f"file '../caps/{f}.png'\nduration 0.0333333\n")
L=[(k,len(list(g))) for k,g in __import__('itertools').groupby(F)]; print(len([1 for k,_ in L if k!='blank']),'captions, shortest',min(n for k,n in L if k!='blank'),'frames',[k for k,n in L if n<8 and k!='blank'])
