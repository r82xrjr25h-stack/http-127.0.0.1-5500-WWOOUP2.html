#!/usr/bin/env python3
"""mix.py voice.wav music.wav sfx.wav out.wav seconds [music_db=-19] [fx_db=0] [pocket=1]
Voice in front, music at a fixed level under it, effects already class-levelled by score.py (they are 3 to 4 dB louder than in film 4). What is new:
 pocket   while the voice speaks, music and effects make room in .85-4.6 kHz only: attacks -2.5 dB, long textures (after 40 ms) -10 dB, key words (work/key.json) more: 15 ms ahead of the word, back in 120 ms. The hits keep their weight and their top.
 bus      clean look-ahead limiter on the effects instead of a tanh, so a hero hit keeps its transient and gets no distortion.
 master   -14 LUFS, own look-ahead limiter on the 4 times oversampled signal: true peak under -2 dBTP.
Prints loudness and the numbers of notes/ref/GAP.md section D (tools/meter5.py)."""
import sys,os,json,subprocess,re,numpy as np
from scipy.signal import lfilter,firwin,fftconvolve,resample_poly,butter,sosfilt
from scipy.ndimage import minimum_filter1d
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import meter5 as Q
v,m,s,out,dur=sys.argv[1:6]; dur=float(dur); opt=[float(a) for a in sys.argv[6:]]; md,fd,pocket=(opt+[-19,0,1][len(opt):])[:3]; SR=48000
def rd(p): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)
n=int(dur*SR); fit=lambda x:np.pad(x,((0,max(0,n-len(x))),(0,0)))[:n]; V,M,S=map(fit,map(rd,(v,m,s)))
def act(x,q): k=int(.05*SR); e=np.sqrt((x[:len(x)//k*k].mean(1).reshape(-1,k)**2).mean(1)); return np.sqrt((e[e>q*e.max()]**2).mean())
V*=.1/act(V,.08); M*=.1/act(M,.02)*10**(md/20); S*=10**(fd/20)       # voice RMS = -20 dBFS = the reference inside sfx.wav
def limit(x,ceil,rel=.09,over=1,ms=1.0):
    """look-ahead limiter: gain per 1 ms block, down before the peak, back up with time constant rel"""
    p=np.abs(x).max(1) if over==1 else np.abs(resample_poly(x,over,1,axis=0)).reshape(len(x),over,2).max((1,2)); k=int(ms*.001*SR); b=np.maximum.reduceat(p,np.arange(0,len(p),k)); g=np.minimum(1,ceil/np.maximum(b,1e-9)); g=minimum_filter1d(g,7); a=1-np.exp(-ms*.001/rel); y=np.empty(len(g)); c=1.
    for i,q in enumerate(g): c=min(q,c+(1-c)*a); y[i]=c
    w=np.hanning(7)[1:-1]; y=np.minimum(np.convolve(np.pad(y,2,'edge'),w/w.sum(),'valid'),minimum_filter1d(g,3)); G=np.interp(np.arange(len(x)),(np.arange(len(y))+.5)*k,y); return x*G[:,None],G
if pocket:
    key=np.convolve(sosfilt(butter(2,[250,5000],'band',fs=SR,output='sos'),V.mean(1))**2,np.ones(480)/480,'same')[::48]; on=np.clip((10*np.log10(key+1e-12)+20+19)/9,0,1); g=np.empty(len(on)); c=0.
    for i,q in enumerate(on): c+=(q-c)*(1-np.exp(-1/(8 if q>c else 120))); g[i]=c
    g=np.interp(np.arange(n)+.012*SR,np.arange(len(g))*48,g)[:,None]; 
    w=firwin(1535,[850,4600],pass_zero=False,fs=SR)[:,None]; K=json.load(open('work/key.json')) if os.path.exists('work/key.json') else []
    def lev(y,ms): k=int(ms*.001*SR); return 10*np.log10(np.convolve((y**2).mean(1),np.ones(k)/k,'same')[::48]+1e-9)
    deep=np.zeros(len(g[::48]))                                          # key words: [(frame0,frame1,dB)] from score: textures go down much further there
    for a,b,d in K: deep[int(a/30*1000):int(b/30*1000)]=d
    deep=np.minimum(0,np.convolve(np.pad(deep,15,'edge'),np.ones(31)/31,'valid'))
    for X,hd,sus in ((M,-3.*pocket,-3.5*pocket),(S,-2.5*pocket,-7.5*pocket)):       # hd: every sound; sus: on top of it for what goes on longer than an attack (foam, debris, crowd, tails)
        B=fftconvolve(X,w,'same',axes=0); f=lev(B,6); sl=np.concatenate([np.full(70,f.min()),np.convolve(f,np.ones(90)/90,'same')])[:len(f)]; t=np.clip((f-sl-5)/6,0,1); c=0.; T_=np.empty(len(t))
        for i,q in enumerate(t): c=max(q,c*np.exp(-1/28)); T_[i]=c               # 1 = inside an attack, gone after about 40 ms
        G=np.interp(np.arange(n),np.arange(len(T_))*48,hd+(1-T_)*(sus+deep[:len(T_)])+T_*deep[:len(T_)]*.25)[:,None]; X-=B*(1-10**(G*g/20))
S,gs=limit(S,.60,.06); x=V+M+S
if os.path.exists('work/ride.json'):                                # level ride written by score.finish(ride=...), eased over .4 s
    G=np.zeros(n+1); 
    for a,b,d in json.load(open('work/ride.json')): G[int(a/30*SR):int(b/30*SR)]=d
    r=int(.4*SR); C=np.concatenate([[0],np.cumsum(np.pad(G[:n],(r//2,r-r//2),'edge'))]); x=x*10**(((C[r:]-C[:-r])[:n]/r)/20)[:,None]
f=int(.010*SR); x[-f:]*=np.linspace(1,0,f)[:,None]
def lufs(x):
    y=lfilter([1.53512485958697,-2.69169618940638,1.19839281085285],[1,-1.69065929318241,.73248077421585],x,axis=0); y=lfilter([1,-2,1],[1,-1.99004745483398,.99007225036621],y,axis=0); k=int(.1*SR); e=(y[:len(y)//k*k]**2).reshape(-1,k,2).mean(1).sum(1); b=np.convolve(e,np.ones(4)/4,'valid'); L=-.691+10*np.log10(b+1e-12); a=b[L>-70]; a=a[-.691+10*np.log10(a)>-.691+10*np.log10(a.mean())-10]; return -.691+10*np.log10(a.mean())
g=-14-lufs(x)
for _ in range(4): y,gm=limit(x*10**(g/20),10**(-2.25/20),.09,4); g+=-14-lufs(y)
y,gm=limit(x*10**(g/20),10**(-2.25/20),.09,4)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","2","-i","-","-c:a","pcm_s24le",out],input=y.astype(np.float32).tobytes())
r=subprocess.run(["ffmpeg","-hide_banner","-i",out,"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr
print(re.findall(r"I:\s+-?[\d.]+ LUFS|LRA:\s+[\d.]+ LU|Peak:\s+-?[\d.]+ dBFS",r)[-3:],"target: -14 LUFS, LRA 2-4, peak under -2")
print(f"limiters: effects bus works {100*(gs<.97).mean():.1f}% of the time (deepest {20*np.log10(gs.min()):.1f} dB), master {100*(gm<.97).mean():.1f}% (deepest {20*np.log10(gm.min()):.1f} dB); voice sits at {Q.act(V)+g:.1f} dBFS"); Q.report(V,M,S,None,os.path.basename(out)[:14])
if os.path.exists('work/words.json'): Q.words(V,M+S,json.load(open('work/words.json')),12); print('clarity: voice over music alone %.3f, over effects alone %.3f'%(Q.clear(V,M)[2],Q.clear(V,S)[2]))
