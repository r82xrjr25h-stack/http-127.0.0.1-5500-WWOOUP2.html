#!/usr/bin/env python3
"""mix.py voice.wav music.wav sfx.wav out.wav seconds [music_db=-19] [fx_db=0] [pocket=1]
Voice in front, music at a fixed level under it, effects already class-levelled by score.py (they are 3 to 4 dB louder than in film 4). What is new:
 pocket   while the voice speaks, music and effects (-4 dB) make room in 1.5-4 kHz only: 15 ms ahead of the word, back in 120 ms. The hits keep their weight and their top.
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
    g=np.interp(np.arange(n)+.012*SR,np.arange(len(g))*48,g)[:,None]; h=firwin(767,[1450,4300],pass_zero=False,fs=SR)[:,None]
    for X,d in ((M,-4.*pocket),(S,-4.*pocket)): X-=fftconvolve(X,h,'same',axes=0)*(1-10**(d*g/20))
S,gs=limit(S,.60,.06); x=V+M+S
if os.path.exists('work/ride.json'):                                # level ride written by score.finish(ride=...), eased over .4 s
    G=np.zeros(n+1); 
    for a,b,d in json.load(open('work/ride.json')): G[int(a/30*SR):int(b/30*SR)]=d
    r=int(.4*SR); C=np.concatenate([[0],np.cumsum(np.pad(G[:n],(r//2,r-r//2),'edge'))]); x=x*10**(((C[r:]-C[:-r])[:n]/r)/20)[:,None]
f=int(.12*SR); x[-f:]*=np.linspace(1,0,f)[:,None]
def lufs(x):
    y=lfilter([1.53512485958697,-2.69169618940638,1.19839281085285],[1,-1.69065929318241,.73248077421585],x,axis=0); y=lfilter([1,-2,1],[1,-1.99004745483398,.99007225036621],y,axis=0); k=int(.1*SR); e=(y[:len(y)//k*k]**2).reshape(-1,k,2).mean(1).sum(1); b=np.convolve(e,np.ones(4)/4,'valid'); L=-.691+10*np.log10(b+1e-12); a=b[L>-70]; a=a[-.691+10*np.log10(a)>-.691+10*np.log10(a.mean())-10]; return -.691+10*np.log10(a.mean())
g=-14-lufs(x)
for _ in range(4): y,gm=limit(x*10**(g/20),10**(-2.25/20),.09,4); g+=-14-lufs(y)
y,gm=limit(x*10**(g/20),10**(-2.25/20),.09,4)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","2","-i","-","-c:a","pcm_s24le",out],input=y.astype(np.float32).tobytes())
r=subprocess.run(["ffmpeg","-hide_banner","-i",out,"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr
print(re.findall(r"I:\s+-?[\d.]+ LUFS|LRA:\s+[\d.]+ LU|Peak:\s+-?[\d.]+ dBFS",r)[-3:],"target: -14 LUFS, LRA 2-4, peak under -2")
print(f"limiters: effects bus works {100*(gs<.97).mean():.1f}% of the time (deepest {20*np.log10(gs.min()):.1f} dB), master {100*(gm<.97).mean():.1f}% (deepest {20*np.log10(gm.min()):.1f} dB); voice sits at {Q.act(V)+g:.1f} dBFS"); Q.report(V,M,S,None,os.path.basename(out)[:14])
if os.path.exists('work/words.json'): Q.words(V,M+S,json.load(open('work/words.json')))
