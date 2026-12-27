#!/usr/bin/env python3
"""sfx5.py: playful effect kit for film 5. Every sound: name(seed=0, **opts) -> float array, 48 kHz, mono (n,) or stereo (n,2), peak .95, starts and ends at zero.
Stand-alone (numpy + scipy). Use:  import sfx5 as X; fx(120, X.plop(1), 'story').  Another seed = another take of the same thing.
Physics used: decaying modes struck by a half-sine contact (wood, stone, metal, clay), Minnaert bubbles (water), stick-slip pulse trains (creak, squeak), a glottal pulse through
moving formants (people, buffalo, egret), a stiffening beam (boing). Pitched sounds default to A major pentatonic, the key of music5.py. No whoosh, no paper."""
import numpy as np,zlib,os,subprocess
from scipy.signal import butter,sosfilt,fftconvolve,lfilter,stft,istft
from scipy.ndimage import map_coordinates,uniform_filter
SR=48000; W2=2*np.pi
# ------------------------------------------------------------------ toolbox
def rg(name,seed): return np.random.default_rng([zlib.crc32(name.encode()),int(seed)])
def T(d): return np.arange(int(round(d*SR)))/SR
def nz(r,d): return r.standard_normal(int(round(d*SR)))
def _so(kind,f,o): return butter(o,f,kind,fs=SR,output='sos')
def bp(x,a,b,o=2): return sosfilt(_so('band',[a,b],o),x,axis=0)
def lp(x,f,o=2): return sosfilt(_so('low',f,o),x,axis=0)
def hp(x,f,o=2): return sosfilt(_so('high',f,o),x,axis=0)
def pts(d,p,sm=.06):
    """smooth curve through (0..1, value) points"""
    n=int(round(d*SR)); a,b=zip(*p); y=np.interp(np.linspace(0,1,n),a,b); k=max(3,int(n*sm)|1); w=np.hanning(k+2)[1:-1]; return np.convolve(np.pad(y,k//2,'edge'),w/w.sum(),'valid')[:n]
def env(d,a,tau): t=T(d); return (1-np.exp(-t/a))*np.exp(-t/tau)
def hump(d,p=.7): return np.sin(np.pi*np.linspace(0,1,int(round(d*SR))))**p
def osc(f,ph=0): return np.sin(W2*np.cumsum(f)/SR+ph)
def put(o,t,y,g=1):
    k=int(t*SR); y=y[-k:] if k<0 else y; k=max(0,k); e=min(len(o),k+len(y))
    if e>k: o[k:e]+=g*y[:e-k]
    return o
def buf(d,st=False): n=int(round(d*SR)); return np.zeros((n,2)) if st else np.zeros(n)
def mix(*xs):
    """mix(a,b,(t,c),(t,c,gain)): sum of sounds, some of them later"""
    q=[(0,x,1) if not isinstance(x,tuple) else (x+(1,))[:3] for x in xs]; st=any(np.ndim(x)==2 for _,x,_ in q); o=np.zeros((max(int(t*SR)+len(x) for t,x,_ in q),)+((2,) if st else ()))
    for t,x,g in q: put(o,t,x if not st or np.ndim(x)==2 else np.repeat(x[:,None],2,1),g)
    return o
def pan(x,p):
    if x.ndim==2: return place(x,p)                                                                                       # a recording: to one spot, a bit of its own width stays
    return np.stack([x*np.cos(p*np.pi/2),x*np.sin(p*np.pi/2)],1)*1.414
def hit(x,tc): n=max(2,int(tc*SR)); p=np.sin(np.pi*(np.arange(n)+.5)/n); return fftconvolve(x,p/p.sum())[:len(x)]        # contact time tc: a soft hammer takes the top off by itself
def modes(d,f,a,al,be,tc=.0005,r=None,det=.012):
    """struck body: partials f with levels a, damping al + be*f per second (wood 12/.02, stone 14/.01, clay 12/.006, metal 1.5/.001)"""
    t=T(d); o=np.zeros(len(t))
    for i,(fi,ai) in enumerate(zip(f,a)):
        if r is not None: fi*=1+det*r.normal(); ai*=1+.22*r.normal()
        if fi<19000: o+=ai*np.sin(W2*fi*t)*np.exp(-t*(al+be*fi))
    return hit(o,tc)
BAR=(1,2.756,5.404,8.933); PLATE=(1,1.73,2.33,3.91,4.11,6.3,6.71); BELL=(.5,1,1.19,1.5,2,2.74,3.76)
def pink(r,d,a=1.,lo=20):
    n=int(round(d*SR)); f=np.fft.rfftfreq(n,1/SR); X=np.fft.rfft(r.standard_normal(n))*np.maximum(f,lo)**(-a/2); x=np.fft.irfft(X,n); return x/x.std()
def flut(r,d,f,depth=.5): x=lp(nz(r,d+.3),f)[int(.3*SR):]; n=int(round(d*SR)); return np.maximum(0,1+depth*x[:n]/x.std())                                      # irregular slow level change (turbulence)
def swn(r,f,bw): n=len(f); x=lp(r.standard_normal(n),bw); y=lp(r.standard_normal(n),bw); p=W2*np.cumsum(f)/SR; return (x*np.cos(p)+y*np.sin(p))/x.std()/1.4                    # narrow noise that follows a pitch
def grains(r,d,n,when,flo,fhi,tau=(.0012,.005),pw=1.6,q=1):
    """gravel, crumbs, shards: n tiny damped knocks; when(u) maps 0..1 to seconds; levels follow a power law, few big and many small"""
    o=buf(d+.03)
    for _ in range(int(n)): f=np.exp(r.uniform(np.log(flo),np.log(fhi))); ta=r.uniform(*tau)*(1000/f)**.35; t=T(min(.03,ta*6)); y=(np.sin(W2*f*t+r.uniform(0,6))+.6*np.sin(W2*f*1.83*t+1))*np.exp(-t/ta)*(1-np.exp(-t*9000)); put(o,max(0,when(r.random())),y,(.05+r.random()**(2*pw))*q)
    return o
def bub(rad,xi=.12,g=1,cut=6):
    """one Minnaert bubble, radius in m: f=3/r, damping .13/r+.0072 r^-1.5, pitch rises while it comes up"""
    dm=.13/rad+.0072*rad**-1.5; t=T(min(.35,cut/dm)); f=3/rad*(1+xi*dm*t); return g*np.sin(W2*np.cumsum(f)/SR)*np.exp(-dm*t)*(1-np.exp(-t*3/rad*4))
def cloud(r,d,n,when,rlo=.0012,rhi=.009,al=1.5,xi=(.03,.18)):
    """water texture: n bubbles, many small and few big (radius ^ -al), bigger = louder"""
    o=buf(d+.2); a=1-al
    for _ in range(int(n)): u=r.random(); rad=(rlo**a+u*(rhi**a-rlo**a))**(1/a); put(o,max(0,when(r.random())),bub(rad,r.uniform(*xi)),(rad/.004)**.9*r.uniform(.25,1))
    return o
def pulses(r,rate,jit=.12):
    """stick-slip: one impulse per period of rate(t); irregular like a dry hinge"""
    ph=np.cumsum(rate)/SR; k=np.nonzero(np.diff(np.floor(ph)))[0]; o=np.zeros(len(rate)); 
    for i in k: j=int(np.clip(i+r.normal(0,jit)*SR/max(20,rate[i]),0,len(o)-1)); o[j]+=1+.35*r.normal()
    return o
def reson(x,f,q,g):
    o=np.zeros(len(x))
    for fi,qi,gi in zip(f,q,g): w=W2*fi/SR; rr=np.exp(-w/(2*qi)); o+=gi*lfilter([1-rr],[1,-2*rr*np.cos(w),rr*rr],x)*2*np.sin(w)**.5
    return o
_IR={}
def ir(kind):
    """five fixed places, so all effects of one scene stand in the same air: room, street (house fronts), hole (ditch), shaft (deep well), hall"""
    if kind in _IR: return _IR[kind]
    t60,taps,cut,lo=dict(room=(.28,(3.1,4.7,7.1,9.8,13.7,18.3,22.9),5200,180),street=(.42,(9,14,23,31,41,52,67),3800,160),hole=(.6,(6,10.5,19,21.5,30,41,44.5,62),2600,170),shaft=(1.5,(24,48,71,96,119,145,190,240),1900,190),hall=(1.1,(11,17,29,37,53,71,88),4200,120))[kind]
    r=np.random.default_rng(zlib.crc32(kind.encode())); n=int(t60*1.15*SR); t=np.arange(n)/SR; o=[]
    for c in (0,1):
        h=bp(r.standard_normal(n),lo,cut)*np.exp(-6.9*t/t60)*np.minimum(1,t/.014); h/=np.sqrt((h**2).sum()); e=np.zeros(n)
        for i,m in enumerate(taps): e[int((m+r.uniform(-.5,.5))*.001*SR)]+=(.62 if i%2 else -.62)*.86**i*(1 if (i+c)%2 else .7)
        o.append(h+lp(e,cut)*.8)
    _IR[kind]=o; return o
def room(x,kind='room',wet=.22,st=False):
    a=ir(kind); x=np.array(x,float); k=min(len(x)//3,1200); x[-k:]=(x[-k:].T*np.hanning(2*k)[k:]).T; m=x if x.ndim==1 else x.mean(1); n=len(x)+len(a[0]); e=max(1e-9,np.sqrt((m**2).sum()))
    w=[fftconvolve(m,h)[:n-1] for h in a]; w=[wet*y*e/max(1e-9,np.sqrt((y**2).sum()))*1.6 for y in w]
    if x.ndim==2 or st: o=np.stack(w,1); o[:len(x)]+=x if x.ndim==2 else x[:,None]; return o
    o=w[0]; o[:len(x)]+=x; return o
def snap(r,g=1,tau=.004,a=1700,b=12500,at=.0003): d=tau*9; return g*bp(nz(r,d),a,b)*env(d,at,tau)                                                     # the top end of a contact: every real hit has it, 12-14 dB under the whole
def dust(r,d,g=1,tau=.12,a=2600,b=11500): return g*bp(nz(r,d),a,b)*env(d,.012,tau)*flut(r,d,28,.5)
def shelf(x,f,g,hi=True):
    A=10**(g/40); w=W2*f/SR; c=np.cos(w); al=np.sin(w)/2*2**.5; s=2*A**.5*al; k=1 if hi else -1
    b=np.array([A*((A+1)+k*(A-1)*c+s),-2*k*A*((A-1)+k*(A+1)*c),A*((A+1)+k*(A-1)*c-s)]); a=np.array([(A+1)-k*(A-1)*c+s,2*k*((A-1)-k*(A+1)*c),(A+1)-k*(A-1)*c-s]); return lfilter(b/a[0],a/a[0],x,axis=0)
def peq(x,f,g,q=.8): A=10**(g/40); w=W2*f/SR; al=np.sin(w)/(2*q); c=np.cos(w); return lfilter(np.array([1+al*A,-2*c,1-al*A])/(1+al/A),np.array([1+al/A,-2*c,1-al/A])/(1+al/A),x,axis=0)
def share(x,a,b): m=x if x.ndim==1 else x.mean(1); X=np.abs(np.fft.rfft(m))**2; f=np.fft.rfftfreq(len(m),1/SR); return X[(f>=a)&(f<b)].sum()/max(1e-20,X[f>25].sum())
def sat(x,k=1.5): p=np.abs(x).max()+1e-9; return np.tanh(k*x/p)/np.tanh(k)*p
def fin(x,harsh=.32,end=.02,cut=28,keep=False,top=None,phone=-6.5):
    """last step of every sound: no DC; `top`: energy above 3.5 kHz lifted to this level (dB re whole sound, reference films: hits -10...-14); `phone`: loss on a small speaker (all below 300 Hz gone) held at this value by
    turning the bottom down; 2-5 kHz never more than `harsh` of the energy; tail trimmed at -62 dB, soft edges, peak .95"""
    x=hp(np.asarray(x,float),cut)
    for _ in range(3):
        q=10*np.log10(share(x,300,20000)+1e-9)
        if q>=phone: break
        x=shelf(x,210,max(-7,q-phone-1),False)
    for _ in range(2):
        q=10*np.log10(share(x,3500,16000)+1e-9)
        if top is None or q>=top-.5: break
        x=shelf(x,2900,min(8,top-q),True)
    for _ in range(3):
        p=share(x,2000,5000)
        if p<=harsh: break
        x=peq(x,3100,max(-9,10*np.log10(harsh*(1-p)/(p*(1-harsh)))-.6),.75)
    a=np.abs(x) if x.ndim==1 else np.abs(x).max(1); pk=a.max()
    if not keep: k=np.nonzero(a>pk*8e-4)[0]; x=x[:min(len(x),k[-1]+int(.03*SR))]
    n=min(len(x)//2,int(end*SR)); m=min(24,n); q=np.hanning(2*n)[n:]; p=np.hanning(2*m+1)[:m]; x[-n:]=(x[-n:].T*q).T; x[:m]=(x[:m].T*p).T; a=np.abs(x).max(); return x/a*.95
def loopit(x,d,xf=.25): n=int(d*SR); k=int(xf*SR); y=x[:n].copy(); w=np.linspace(0,1,k); y[:k]=(y[:k].T*np.sqrt(w)).T+(x[n:n+k].T*np.sqrt(1-w)).T; return y                              # end flows into the start
def nf(s):
    """note name (or Hz) to Hz"""
    if not isinstance(s,str): return float(s)
    i=1; k=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)[s[0]]
    while s[i] in '#b': k+=1 if s[i]=='#' else -1; i+=1
    return 440*2**((k+12*(int(s[i:])+1)-69)/12)
PENTA=('A','B','C#','E','F#')
def penta(k,o=4): return nf(PENTA[k%5]+str(o+k//5+(1 if k%5 in (2,3,4) else 0)))                                           # k-th step of A major pentatonic from A(o)
def smp(n,_c={}):
    """recording samples/n.mp3 (beside this file) as 48 kHz stereo, peak .95; noisy ones pass a spectral gate (what sits near the level of the quiet frames goes down 20 dB). None when the file or ffmpeg is missing: then the synthetic *_syn version plays"""
    if n not in _c:
        try: x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',os.path.join(os.path.dirname(os.path.abspath(__file__)),'samples',n+'.mp3'),'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float)
        except (OSError,subprocess.CalledProcessError): x=np.zeros((0,2))
        if len(x)<SR//2: _c[n]=None; return None
        x=hp(x,dict(chew=140,tea_well=320,snicker=90,egret=150,dig3=70).get(n,30))
        if n in ('chew','tea_well','rafts','dig3','snicker','palace_slide'):
            _,_,Z=stft(x.T,SR,nperseg=1024,noverlap=768); A=np.abs(Z); lv=A.mean((0,1)); q=A[...,lv>lv.max()*1e-4]; N=np.percentile(q,20 if n!='tea_well' else 8,axis=-1,keepdims=True)*2.4; G=np.clip((A/(N+1e-12)-1)/1.5,.1,1); G=uniform_filter(G,(0,5,3)); x=istft(Z*G,SR,nperseg=1024,noverlap=768)[1].T[:len(x)]
        _c[n]=x/np.abs(x).max()*.95
    return _c[n]
def sm(n,a,b,st=0,fi=.0015,fo=.04,bend=None,flip=False,vib=0):
    """second a..b of recording n, st semitones up (tape style: shorter too), bend=[(0..1, semitones)] on top, soft edges, peak 1, stereo; flip swaps left and right"""
    x=smp(n); y=x[max(0,int(a*SR)):int(b*SR)]; m=len(y); rt=2**(st/12)
    if st or bend or vib:
        L=int(m/rt/(np.mean([2**(s/12) for _,s in bend]) if bend else 1)); c=np.zeros(L) if not bend else pts(L/SR,bend)[:L]; c=np.pad(c,(0,L-len(c)),'edge')+vib*np.sin(W2*5.3*np.arange(L)/SR); p=np.cumsum(2**(c/12)); p=(p-p[0])/(p[-1]-p[0])*(m-1)
        if rt>1.03: y=lp(y,min(20000,SR*.47/rt),4)
        y=np.stack([map_coordinates(y[:,i],[p],order=3,mode='nearest') for i in (0,1)],1)
    n1=max(2,int(fi*SR)); n2=max(2,min(len(y)//2,int(fo*SR))); y=y.copy(); y[:n1]*=np.hanning(2*n1+1)[:n1,None]; y[-n2:]*=np.hanning(2*n2)[n2:,None]; y=y[:,::-1] if flip else y; return y/max(1e-9,np.abs(y).max())
def even(x,p=.5,w=.06):
    """squeeze the slow level by power p (.5 = half the dB), so the soft part of a recording comes up"""
    e=np.sqrt(np.maximum(0,fftconvolve((x**2).mean(1),np.hanning(int(w*SR))/np.hanning(int(w*SR)).sum(),'same')))+1e-5; y=x*((e/e.max())**-p)[:,None]*np.minimum(1,e/e.max()/.02)[:,None]; return y/np.abs(y).max()
def place(y,p,w=.35): m=y.mean(1); s=y-m[:,None]; return pan(m,p)+w*s                                                     # recording to one spot p, a bit of its own width stays
# ------------------------------------------------------------------ voices: glottal pulse + moving formants
VOW=dict(a=(760,1180,2550,3500),A=(660,1720,2480,3500),e=(530,1840,2500,3500),i=(290,2250,2950,3600),o=(560,860,2450,3300),u=(320,820,2300,3300),h=(500,1450,2480,3400),v=(640,1190,2450,3400),m=(260,980,2150,3300),w=(330,680,2250,3300),r=(420,1250,1700,3300))
_GL={}
def glot(ph,tl):
    k=round(tl,1)
    if k not in _GL: p=np.arange(4096)/4096; _GL[k]=sum(np.sin(W2*h*p)*h**-k for h in range(1,42))
    return np.interp((ph%1)*4096,np.arange(4097),np.append(_GL[k],_GL[k][0]))
def tract(x,vow,sc=1,bw=(80,110,160,240),bl=120):
    """x through 4 moving resonances; vow=[(0..1,'a'),...]"""
    n=len(x); m=n//bl+1; u=(np.arange(m)+.5)*bl/n; F=np.stack([np.interp(u,[p for p,_ in vow],[VOW[v][i] for _,v in vow]) for i in range(4)])*sc; k=9; F=np.stack([np.convolve(np.pad(q,k//2,'edge'),np.ones(k)/k,'valid') for q in F])
    o=np.zeros(n); z=np.zeros((5,2)); B=np.array(bw)*sc
    for j in range(m):
        s=[]
        for i in range(4): c=-np.exp(-W2*B[i]/SR); b=2*np.exp(-np.pi*B[i]/SR)*np.cos(W2*F[i,j]/SR); s.append([1-b-c,0,0,1,-b,-c])
        c=-np.exp(-W2*320/SR); b=2*np.exp(-np.pi*320/SR)*np.cos(W2*4500*min(sc,1.25)/SR); s.append([1-b-c,0,0,1,-b,-c]); y=x[j*bl:(j+1)*bl]
        if len(y): o[j*bl:(j+1)*bl],z=sosfilt(np.array(s),y,zi=z)
    return o
def voice(r,f0,amp,vow,br=.06,sc=1.,tl=1.3,rough=0,vib=0):
    """one cartoon person: f0 and amp are arrays (Hz, 0-1), br = breath share"""
    n=len(f0); t=np.arange(n)/SR; dr=lp(r.standard_normal(n+4800),9)[4800:]; f=f0*(1+.018*dr/max(1e-9,dr.std())+vib*np.sin(W2*5.6*t+r.uniform(0,6))); ph=np.cumsum(f)/SR; g=glot(ph,tl)
    if rough: g=g*(1-rough*.5*(1+np.sin(W2*ph/2)))*(1-rough*.4*(1+np.sin(W2*27*t+r.uniform(0,6))))
    a=r.standard_normal(n)*(.45+.55*np.maximum(0,np.sin(W2*ph))); return tract((g+a*br*3)*amp,vow,sc)
def person(r,kid=.2,fem=.4):
    """random member of a crowd: (f0, tract scale)"""
    u=r.random(); return (r.uniform(300,400),1.36) if u<kid else (r.uniform(195,270),1.18) if u<kid+fem else (r.uniform(105,165),r.uniform(.96,1.06))
def crowd(r,n,make,d,spread=.8,late=.08):
    """n people on a line from left to right; the ones further back are later, softer and duller"""
    o=buf(d+.3,True)
    for i in range(n): far=r.random(); y=make(i); y=y/max(1e-9,np.abs(y).max()); y=lp(y,7500-4300*far); put(o,late*far*r.uniform(.4,1),pan(y,.5+spread*((i+.5)/n-.5)),1-.55*far)
    return o

# ================================================================== DIG
def shovel_dig_syn(seed=0,hard=.5,toss=False):
    """shovel into gravel: steel bite, then a short crunch of stones, a soft push of soil under it. toss=True adds the earth pattering down .4 s later"""
    r=rg('dig',seed); d=.34; bite=modes(.12,(410,1130,1790,2650,5900),(1,.8,.5,.3,.25),52,.010,.0003,r,.05); cr=grains(r,d,190+90*hard,lambda u:.012+.17*u**1.5+.02*r.random(),480,7500,(.0015,.006)); soil=bp(nz(r,d),90,420)*env(d,.012,.055)
    x=mix(bite*.8,cr*1.1,soil*.9,(.015,bp(nz(r,.2),700,2600)*env(.2,.02,.04),.22),snap(r,.25))
    if toss: x=mix(x,(.38,grains(r,.45,80,lambda u:.3*u**1.2,300,4200,(.002,.007)),.5),(.40,bp(nz(r,.3),110,600)*env(.3,.02,.07),.4))
    return fin(room(x,'street',.14),.32,top=-9)
def shovel_dig(seed=0,hard=.5,toss=False):
    """shovel into gravel, RECORDED: steel bite, then a scoop of stones, 3 bites x 4 scoops x 5 pitches; the old soil push and blade modes under it. toss=True adds the earth pattering down .4 s later"""
    if smp('dig3') is None: return shovel_dig_syn(seed,hard,toss)
    r=rg('digr',seed); B=((.338,.52),(2.555,2.80),(4.782,4.93))[seed%3]; S=((1.14,1.33),(1.87,2.17),(3.25,3.56),(3.965,4.27)); s=S[(seed+seed//3)%4]; q=(0,-2,1,-3,2)[seed%5]; f=bool(seed%2); d=.34
    x=mix(sm('dig3',*B,q-1,.001,.05,flip=f),(.055,sm('dig3',*s,q,.004,.09,flip=not f),.55+.5*hard),(0,pan(bp(nz(r,d),85,420)*env(d,.008,.055),.5),.55),(0,pan(modes(.12,(410,1130,1790,2650),(1,.8,.5,.3),52,.010,.0003,r,.05),.5),.28))
    if toss: x=mix(x,(.38,lp(sm('dig3',*S[(seed+2)%4],-4,.03,.12,flip=f),3800),.5),(.40,pan(bp(nz(r,.3),110,600)*env(.3,.02,.07),.5),.3))
    return fin(room(x,'street',.12),.32,top=-9)
def shovel_ring(seed=0,note='E5'):
    """the blade hits a stone: a bright 'tank' with a hand-damped metal ring, two close partials beat"""
    r=rg('ring',seed); f=nf(note)*(1+.012*r.normal()); a=modes(.9,[f,f*1.006,f*1.73,f*2.33,f*3.91,f*6.3,f*8.6,f*11.2],(.8,.55,.75,.7,.42,.34,.26,.2),4.5,.0026,.00012,r,.006); k=modes(.08,(260,700,1500),(1,.8,.4),70,.03,.0003,r)
    return fin(room(mix(a,k*.9,snap(r,.35),grains(r,.15,14,lambda u:.09*u,900,5000)*.5),'street',.16),.26,top=-13)
def thud_light(seed=0):
    """a clod of earth lands: soft 'pf-tup', a few crumbs roll away"""
    r=rg('thl',seed); d=.3; f=r.uniform(128,172); t=T(d); b=np.sin(W2*(f*t-f*.021*(1-np.exp(-t/.05))))*env(d,.002,r.uniform(.03,.045)); n=bp(nz(r,d),170,1500)*env(d,.0025,.024)
    return fin(room(mix(b,n*.95,snap(r,.10,.007,1200,9000,.001),(.03,grains(r,.25,24,lambda u:.2*u**1.4,350,5200,(.002,.006)),.45)),'street',.12),top=-17)
def thud_heavy(seed=0):
    """a barrow-load of earth lands: deep push, wide body, crumbling tail. Overtones at 150-500 Hz so that a phone plays it too"""
    r=rg('thh',seed); d=.75; f=r.uniform(47,60); t=T(d); s=np.sin(W2*(f*t+f*r.uniform(.8,1.1)*.045*(1-np.exp(-t/.045))))*env(d,.003,r.uniform(.10,.15)); n=bp(nz(r,d),130,1100)*env(d,.003,.06); m=modes(d,(134,208,311,462,690),(1,.95,.8,.6,.4),15,.018,.0009,r,.06)
    return fin(room(mix(sat(s,3)*.8,n*1.2,m*.75,snap(r,.16,.010,900,9000,.001),(.05,grains(r,.6,110,lambda u:.45*u**1.5,280,6000,(.002,.007)),.8)),'street',.22,True),top=-15)
def slab_crack(seed=0,big=False):
    """a paving stone splits: 'krk-KRAK', four fractures within 80 ms on dry stone partials, then chips"""
    r=rg('crk',seed); d=.55; o=buf(d); f0=r.uniform(430,520)*(.72 if big else 1); ts=np.sort(r.uniform(0,.055,3)).tolist()+[.075]
    for i,tq in enumerate(ts): g=(.45,.35,.6,1)[i]; put(o,tq,modes(.2,[f0*q*(1+.12*r.normal()) for q in (1,1.58,2.24,2.92,4.4,7.1,11,15)],(1,.9,.85,.7,.6,.5,.42,.35),34,.012,.00009,r,.03),g); put(o,tq,snap(r,1,.0035,900,13000,.0002),g*.42)
    put(o,.075,modes(.25,(142,214,330),(1,.8,.6),24,.03,.0012,r,.04),.8); put(o,.09,grains(r,.4,60,lambda u:.36*u**1.7,700,8500,(.0015,.005)),.55); return fin(room(o,'street',.2),.30,top=-8)
def slab_land(seed=0):
    """a paving slab falls flat: stone 'dopp', rocks once on its edge, grit"""
    r=rg('sld',seed); d=.7; o=buf(d); f0=r.uniform(225,265)
    for tq,g in ((0,1),(r.uniform(.085,.115),.42),(r.uniform(.15,.175),.2)): put(o,tq,modes(.35,[f0*q for q in (1,1.52,2.2,3.1,4.6,6.9,9.7)],(1,.9,.75,.6,.45,.35,.25),20,.013,.0003,r,.03),g); put(o,tq,snap(r,1,.005,1000,11000,.0004),g*.30)
    t=T(.4); put(o,0,np.sin(W2*(66*t+2.2*(1-np.exp(-t/.03))))*env(.4,.002,.06),.8); put(o,0,bp(nz(r,.3),180,1500)*env(.3,.002,.03),.8); put(o,.02,grains(r,.35,55,lambda u:.28*u**1.4,600,7000),.5); return fin(room(o,'street',.22),top=-13)
def cart_loop(seed=0,d=3.2,rev=.8):
    """wooden cart that needs oil: 'eee-uh ... eee-uh' once per turn, planks rumble, a clack per stone. Seamless loop of d seconds"""
    r=rg('cart',seed); D=d+.4; k=max(1,round(d/rev)); rev=d/k; t=T(D); o=bp(pink(r,D,1),90,520)*(.6+.4*np.sin(W2*t/rev*3)**2)*.34+bp(nz(r,D),900,5200)*(.3+.7*np.sin(W2*t/rev*2.5)**4)*.03; base=r.uniform(430,500)
    for i in range(int(D/rev)+1):
        i_=i%k; q=np.random.default_rng([seed,i_,5]); L=rev*.46; u=np.linspace(0,1,int(L*SR)); f=base*(1+.42*np.sin(np.pi*u)**1.3)*(1+.02*q.normal()); ph=np.cumsum(f)/SR; y=np.tanh(1.6*np.sin(W2*ph)+.5*np.sin(W2*ph*2))*(1+.25*np.sin(W2*ph/3)); put(o,i*rev+.05,bp(y,480,4200)*np.sin(np.pi*u)**1.3*flut(q,L,30,.25)[:len(u)],.42)
        L=rev*.2; u=np.linspace(0,1,int(L*SR)); f=base*.72*(1-.2*u); put(o,i*rev+rev*.62,bp(np.tanh(1.4*osc(f)),300,2400)*np.sin(np.pi*u),.22)
        for j in range(5): z=(i+(j+.1*q.random())/5)*rev; g=q.uniform(.4,1); put(o,z,modes(.12,(205*(1+.1*q.random()),412,790,1380,2600),(1,.8,.6,.4,.2),30,.022,.0004,q,.05),.5*g); put(o,z,snap(q,1,.003),.07*g)
    x=loopit(o,d); return x/np.abs(x).max()*.95
def ground_collapse(seed=0,d=2.4):
    """the street caves in: a crack, a growing rumble with rocks inside it, big lumps landing, sand running at the end"""
    r=rg('col',seed); t=T(d); e=pts(d,[(0,.25),(.12,.8),(.3,1),(.6,.55),(1,0)]); W=lambda a,b,co,p,fl,g:np.stack([(lambda y:y/y.std())(bp(pink(r,d,co),a,b))*e**p*flut(r,d,fl,.42) for _ in (0,1)],1)*g; o=W(34,150,1.4,1,7,.26)+W(150,900,1,1.3,12,.24)+W(900,3600,1,1.6,18,.11)+W(3600,11000,.6,1.3,24,.065)
    for _ in range(30): u=r.random()**1.1; f=r.uniform(85,260); g=r.random()**1.8+.12; y=mix(modes(.35,(f,f*1.7,f*2.6,f*4.1,f*6.3,f*10),(1,.85,.75,.6,.45,.3),13,.022,.0007,r,.06),snap(r,.22,.005,900,10000)); put(o,u*d*.72,pan(y,r.uniform(.15,.85)),g*1.1*(1-.4*u))
    for c in (0,1): o[:,c]+=grains(r,d-.03,620,lambda u:.1+(d-.4)*u**.9,350,7500,(.0015,.006))[:len(o)]*e**.5*.5
    s=slab_crack(seed+7,True); put(o,0,pan(s,.5),.9); return fin(room(o,'hole',.16),.22,.12,top=-13)
# ================================================================== WATER
def drip(seed=0,note=None,hole=True):
    """one drop: 'plink', a tiny tick and then a bubble whose pitch rises; a smaller second bubble"""
    r=rg('drip',seed); f=nf(note) if note else penta(int(r.integers(0,4)),5); f*=1+.01*r.normal(); a=3/f; x=mix(bub(a,r.uniform(.06,.15),1,8),snap(r,.16,.0012,1500,12000),(r.uniform(.05,.095),bub(a*r.uniform(.6,.8),.12,1,7),r.uniform(.2,.42))); return fin(room(x,'hole' if hole else 'room',.22),.3)
def plop(seed=0,note='E4'):
    """a stone into deep water: hollow 'blop', a large air bubble that slides up a fifth, small drops after it"""
    r=rg('plop',seed); f=nf(note)*(1+.05*r.normal()); d=.26; t=T(d); g=f*(.86+.75*(1-np.exp(-t/.06))); b=osc(g)*env(d,.004,.05); s=bp(nz(r,.12),500,7500)*env(.12,.001,.010); return fin(room(mix(s*.5,(.018,b*1.05),(.03,.26*osc(2*g)*env(d,.004,.03)),(.09,cloud(r,.3,18,lambda u:.22*u,.0011,.005),.5)),'hole',.2),top=-17)
def _splash(seed,size):
    k=dict(small=0,big=1,huge=2)[size]; r=rg('spl'+size,seed); d=(.55,1.25,2.3)[k]; n=(90,340,820)[k]; wd=(.10,.28,.62)[k]; o=buf(d,True); t=T(d)
    for a,b,g,q in ((280,1300,.62,1),(1300,4500,.42,.85),(4500,13000,.36,.72)): o+=np.stack([(lambda y:y/y.std())(bp(nz(r,d),a,b))*env(d,(.0012,.003,.006)[k],(.020,.062,.15)[k]*q)*flut(r,d,60,.35) for _ in (0,1)],1)*g*.4                                                   # the slap in three bands, the top dies first
    f=(170,104,66)[k]; o+=(sat(np.sin(W2*(f*t+f*.7*.05*(1-np.exp(-t/.05))))*env(d,.004,(.04,.09,.16)[k]),2)*(.45,.62,.8)[k])[:,None]                                                              # the cavity: water pushed away
    for c in (0,1): put(o[:,c],0,cloud(r,d-.2,n/2,lambda u:.01-wd*np.log(1-.985*u)*.62,.0010,(.006,.0085,.011)[k],1.7),(.62,.52,.46)[k])
    if k: # the thrown water comes down again: a second, softer rain
        e=pts(d,[(0,0),(.22,.15),(.42,1),(1,0)]); o+=np.stack([bp(nz(r,d),1100,11000)*e*flut(r,d,26,.7) for _ in (0,1)],1)*(.055,.075)[k-1]
        for c in (0,1): put(o[:,c],d*.25,cloud(r,d*.6,n/4,lambda u:d*.5*u,.0009,.005,1.7)*1.0,.42)
    return fin(room(o,'hole',.12),.30,.05,top=(-10,-10,-11)[k])
def splash_small(seed=0):
    """somebody steps into it: short 'plish'"""
    return _splash(seed,'small')
def splash_big(seed=0):
    """a person falls in: slap, deep hollow under it, drops rain back"""
    return _splash(seed,'big')
def splash_huge(seed=0):
    """a barrow or a tree falls in: heavy 'ka-woosh of water' with a real low end and a long rain"""
    return _splash(seed,'huge')
def wave_roar_syn(seed=0,d=4.6,peak=.55,left=.25,right=.8):
    """the flood comes round the corner and passes: far rumble first, then the top opens, loud foam at `peak`, then it runs away boiling. Bubbles and uneven turbulence keep it wet, it is no whoosh"""
    r=rg('wave',seed); t=np.linspace(0,1,int(round(d*SR))); near=np.where(t<peak,(np.maximum(t,1e-3)/peak)**2.2,np.exp(-(t-peak)/(1-peak)*2.1)); near=np.convolve(np.pad(near,2400,'edge'),np.ones(4801)/4801,'valid')[:len(t)]; end=np.minimum(1,(1-t)/.12); o=np.zeros((len(t),2)); P=left+(right-left)/(1+np.exp(-(t-peak)*16))
    lay=((36,130,1.4,.6,.62),(130,420,1.,.9,.85),(400,1300,1,1.4,.72),(1200,3600,1,2.0,.42),(3600,12000,.8,2.8,.34))
    for a,b,co,pw,g in lay:
        for c in (0,1): y=bp(pink(r,d,co),a,b); o[:,c]+=y/y.std()*g*near**pw*flut(r,d,5+3*c,.34)*flut(r,d,38,.22)*(np.cos if c==0 else np.sin)(P*np.pi/2)*1.3
    n=int(1100*d/4.6)
    for c in (0,1): q=cloud(r,d-.2,n,lambda u:d*(peak*u**.42 if r.random()<.42 else peak+(1-peak)*u**1.1)*.97,.0011,.012,1.5); m=min(len(q),len(o)); o[:m,c]+=q[:m]/q.std()*.75*near[:m]**.8
    s=np.sin(W2*np.cumsum(46+10*near)/SR)*near**1.2*flut(r,d,4,.3)*.6; o+=s[:,None]; return fin(room((o.T*end).T,'street',.12),.24,.2,top=-12)
def wave_roar(seed=0,d=4.6,peak=.55,left=.25,right=.8):
    """the flood comes round the corner and passes: far rumble first, then the top opens, loud foam at `peak`, then it runs away boiling. RECORDED water (its own fade flattened, a new one drawn), my bubbles in it; it is no whoosh"""
    if smp('wave_wall') is None or smp('dam_burst') is None: return wave_roar_syn(seed,d,peak,left,right)
    r=rg('wave',seed); n=int(round(d*SR)); t=np.linspace(0,1,n); near=np.where(t<peak,(np.maximum(t,1e-3)/peak)**2.2,np.exp(-(t-peak)/(1-peak)*2.1)); near=np.convolve(np.pad(near,2400,'edge'),np.ones(4801)/4801,'valid')[:n]; near/=near.max(); end=np.minimum(1,(1-t)/.12); q=(0,-2,1.5)[seed%3]; k=2**(q/12)
    fit=lambda y:np.pad(y,((0,max(0,n-len(y))),(0,0)))[:n]; y=fit(even(sm('wave_wall',.75,min(8.5,.75+d*k+.05),q,.02,.05,flip=bool(seed%2)),.93,.25)); z=fit(even(sm('dam_burst',5.7,min(13,5.7+d*k+.05),q,.02,.05),.9,.25))
    y*=1/y.std(); z*=1/z.std(); o=lp(z,420)*near[:,None]**.8*.55+bp(y,150,1400)*near[:,None]**1.2*.75+hp(y,1400)*near[:,None]**2.*.95; P=left+(right-left)/(1+np.exp(-(t-peak)*16)); o=np.stack([o[:,0]*np.cos(P*np.pi/2),o[:,1]*np.sin(P*np.pi/2)],1)*1.414
    for c in (0,1): q=cloud(r,d-.2,int(800*d/4.6),lambda u:d*(peak*u**.42 if r.random()<.42 else peak+(1-peak)*u**1.1)*.97,.0011,.012,1.5); m=min(len(q),n); o[:m,c]+=q[:m]/q.std()*.45*near[:m]**.8
    o+=(np.sin(W2*np.cumsum(46+10*near)/SR)*near**1.2*flut(r,d,4,.3)*.45)[:,None]; return fin(room((o.T*end).T,'street',.10),.24,.2,top=-12)
def lapping_loop(seed=0,d=6.0):
    """canal at rest: soft irregular laps against the wall, a hollow 'glup' now and then. Seamless loop"""
    r=rg('lap',seed); D=d+.6; o=np.stack([bp(pink(r,D,1),150,900)*.08*flut(r,D,1.2,.4)+bp(nz(r,D),1500,8000)*.008*flut(r,D,2,.6) for _ in (0,1)],1); q=0
    while q<d-.3:
        L=r.uniform(.5,.85); y=bp(nz(r,L),210,r.uniform(900,2400))*hump(L,1.8)*flut(r,L,16,.5)*r.uniform(.5,1)+bp(nz(r,L),2500,9000)*hump(L,3)*.12; p=r.uniform(.2,.8); put(o,q,pan(y,p),.55); put(o,q+L*.45,pan(cloud(r,.4,int(r.integers(5,14)),lambda u:.3*u,.0016,.009,1.4),p),.6)
        if r.random()<.45: put(o,q+L*.6,pan(bub(r.uniform(.009,.013),.25,1,7),p),.8)
        q+=r.uniform(.75,1.35)
    x=loopit(hp(o,60),d,.5); return x/np.abs(x).max()*.95
def gurgle(seed=0,d=1.1):
    """the last water goes down a drain: 'glug-lug-lug', big round bubbles in pulses that get faster"""
    r=rg('gur',seed); o=buf(d+.3); q=0; k=0
    while q<d: L=.16-.075*q/d; o=put(o,q,bub(r.uniform(.0072,.0115)*(1-.25*q/d),.32,1,8),1); [put(o,q+r.uniform(0,L),bub(r.uniform(.003,.006),.2,1),.35) for _ in range(5)]; q+=L*r.uniform(.85,1.15); k+=1
    o+=put(buf(d+.3),0,bp(nz(r,d),240,1300)*flut(r,d,15,.7)*hump(d,.5),.12); return fin(room(o,'hole',.22))
def bubbles(seed=0,d=1.2,rate=13):
    """the buffalo blows bubbles, blissful: separate round pops, 280-900 Hz, each one rises"""
    r=rg('bubs',seed); o=buf(d+.3); q=0
    while q<d: rad=np.exp(r.uniform(np.log(.0036),np.log(.0105))); put(o,q,bub(rad,r.uniform(.18,.34),1,8),(rad/.007)**.6*r.uniform(.5,1)); q+=r.exponential(1/rate)+.018
    return fin(room(o,'hole',.18))
def dam_crack_syn(seed=0):
    """the dam gives way: ticks that come faster and faster, then one thick snap with a low knock; water begins to dribble"""
    r=rg('dcr',seed); o=buf(1.5); q=0; L=.085
    while q<.5: g=.22+.5*q; put(o,q,modes(.09,[f*(1+.1*r.normal()) for f in (310,610,1040,1850,3900)],(1,.9,.8,.6,.4),40,.02,.0002,r,.05),g); put(o,q,snap(r,1,.002),g*.25); q+=L; L=max(.009,L*.82)
    put(o,.52,slab_crack(seed+3,True),1.); put(o,.52,modes(.5,(84,141,218,345,560),(1,1,.9,.8,.6),14,.022,.0009,r,.04),.95); put(o,.72,cloud(r,.7,90,lambda u:.6*u,.0012,.007,1.5),.5); return fin(room(o,'hole',.2,True),.28,top=-11)
def dam_crack(seed=0):
    """the dam gives way: RECORDED ticks that come faster, then one thick snap (.52 s) with my low knock and stone crack under it; water begins to dribble"""
    if smp('dam_burst') is None: return dam_crack_syn(seed)
    r=rg('dcr',seed); q0=(0,-2,2)[seed%3]; f=bool(seed%2); o=buf(1.6,True); K=((1.0865,.07),(1.1665,.10),(1.287,.08),(1.376,.09)); q=0; L=.12; i=0
    while q<.49: a,l=K[(i+seed)%4]; put(o,q,sm('dam_burst',a,a+l,q0+r.uniform(-2,2),.0008,.03,flip=bool(i%2)),.22+.6*q); q+=L; L=max(.016,L*.78); i+=1
    put(o,.52,sm('dam_burst',2.2185,2.60,q0-2,.0008,.12,flip=f),1.); put(o,.52,sm('dam_burst',2.3625,2.60,q0-5,.0008,.12,flip=not f),.55); put(o,.52,pan(slab_crack(seed+3,True),.5),.40); put(o,.52,pan(modes(.5,(84,141,218,345,560),(1,1,.9,.8,.6),14,.022,.0009,r,.04),.5),.65); put(o,.60,sm('dam_burst',2.96,3.55,q0,.06,.25),.30); put(o,.72,pan(cloud(r,.7,60,lambda u:.6*u,.0012,.007,1.5),.5),.16); return fin(room(o,'hole',.16),.28,top=-11)
def dam_burst_syn(seed=0,d=3.0):
    """hero sound: the earth wall bursts. Blow (low boom + snap), then a wall of water with foam and lumps of earth in it, stereo"""
    r=rg('dbu',seed); o=buf(d,True); b=hero_boom(seed); put(o,.02,b,1.0); put(o,0,pan(slab_crack(seed+5,True),.45),.9); put(o,.10,splash_huge(seed+2),.9)
    e=pts(d,[(0,0),(.05,.4),(.16,1),(.45,.7),(1,0)]); lay=((45,150,1.4,.20),(150,700,1.,.24),(700,2400,1,.17),(2400,11500,.8,.12))
    for a,c1,co,g in lay:
        for c in (0,1): y=bp(pink(r,d,co),a,c1); o[:,c]+=y/y.std()*g*e*flut(r,d,6+2*c,.35)*flut(r,d,34,.2)
    for c in (0,1): q=cloud(r,d-.2,800,lambda u:.08+(d-.5)*u**1.2,.0012,.012,1.5); m=min(len(q),len(o)); o[:m,c]+=q[:m]/q.std()*.28*e[:m]
    for _ in range(9): put(o,.15+r.random()*1.1,pan(thud_light(seed+int(r.integers(99))),r.uniform(.2,.8)),.35)
    return fin(sat(o,1.25),.24,.25,top=-12,phone=-5)
def dam_burst(seed=0,d=3.0):
    """hero sound: the earth wall bursts, RECORDED: snap at 0, a wall of water with lumps of earth in it, more lumps after 1.1 s; under it my boom, over it splash and foam (the recording has no top)"""
    if smp('dam_burst') is None: return dam_burst_syn(seed,d)
    r=rg('dbu',seed); q=(0,-2,1)[seed%3]; f=bool(seed%2); o=buf(d,True); put(o,.0,hero_boom(seed),.8); put(o,0,sm('dam_burst',2.2185,2.42,q-1,.0008,.06),.9); put(o,.01,sm('dam_burst',5.78,min(8.5,5.78+d-.05),q,.006,1.1,flip=f),1.); put(o,.03,splash_huge(seed+2),.5); put(o,1.05,sm('dam_burst',8.60,10.3,q,.01,.6,flip=not f),.55); put(o,0,pan(slab_crack(seed+5,True),.45),.4)
    if smp('wave_wall') is not None: put(o,.02,hp(sm('wave_wall',.125,.125+d*.8,q,.01,1.2,flip=f),1300),.55)
    for c in (0,1): c1=cloud(r,d-.4,350,lambda u:.08+(d-.6)*u**1.2,.0012,.012,1.5); m=min(len(c1),len(o)); o[:m,c]+=c1[:m]/c1.std()*.10*np.linspace(1,0,m)
    return fin(sat(room(o,'street',.08)[:len(o)],1.2),.24,.25,top=-12,phone=-5)
# ================================================================== WOOD
def log_knock(seed=0,note='A3'):
    """a hollow log is hit: round 'tock' with air in it"""
    r=rg('log',seed); f=nf(note)*(1+.02*r.normal()); return fin(room(mix(modes(.4,[f*q for q in (1,2.02,2.756,4.1,5.404,8.9,13.3)],(.8,.6,.9,.5,.5,.3,.2),16,.018,.0005,r,.02),snap(r,.30,.0035),bp(nz(r,.05),400,2600)*env(.05,.0008,.006)*.4),'street',.16),top=-15)
def logs_bump_syn(seed=0,wet=True):
    """two floating logs meet: 'tok-tonk', a fourth apart, a small slosh under it"""
    r=rg('logs',seed); a,b=((nf('E3'),nf('A3')) if seed%2==0 else (nf('A3'),nf('E3'))); y=lambda f:mix(modes(.45,[f*q for q in (1,2.02,2.756,4.1,5.4,8.9)],(.8,.7,.9,.55,.45,.3),14,.018,.0007,r,.02),snap(r,.24,.0045)); x=mix(y(a),(r.uniform(.05,.085),y(b),.8),(r.uniform(.17,.22),y(a),.22))
    if wet: x=mix(x,(.03,bp(nz(r,.5),300,3600)*hump(.5,1.5)*flut(r,.5,14,.5),.13),(.1,cloud(r,.4,24,lambda u:.35*u,.0015,.009,1.4),.42))
    return fin(room(x,'street',.17,True),top=-16)
def logs_bump(seed=0,wet=True):
    """two floating logs meet, RECORDED knocks (11 to choose from): 'tok-tonk'; my tuned logs (E3-A3, a fourth) under them, a small slosh"""
    if smp('rafts') is None: return logs_bump_syn(seed,wet)
    r=rg('logr',seed); K=((1.291,.13),(1.6765,.22),(5.351,.20),(6.1715,.10),(11.461,.24),(13.2455,.20),(14.5125,.2),(16.186,.19),(18.2315,.19),(1.5565,.11),(1.1515,.13)); A=K[seed%11]; B=K[(seed*3+4)%11 if (seed*3+4)%11!=seed%11 else (seed+5)%11]; q=float(r.uniform(-2.5,2.5)); f=bool(seed%2)
    a,b=((nf('E3'),nf('A3')) if seed%2==0 else (nf('A3'),nf('E3'))); y=lambda f:modes(.45,[f*q for q in (1,2.02,2.756,4.1,5.4)],(.9,.7,.8,.4,.3),14,.018,.0007,r,.02); w=r.uniform(.06,.10); x=mix(sm('rafts',A[0],sum(A),q,.001,.08,flip=f),(w,sm('rafts',B[0],sum(B),q+1,.001,.08,flip=not f),.85),(0,pan(y(a),.5),.26),(w,pan(y(b),.5),.22))
    if wet: s=(3.2,8.55,11.9)[seed%3]; x=mix(x,(.05,hp(sm('rafts',s,s+.55,1,.05,.2),350),.22),(.1,pan(cloud(r,.4,18,lambda u:.35*u,.0015,.009,1.4),.5),.13))
    return fin(room(x,'street',.12),top=-15)
def raft_creak(seed=0,d=.95):
    """raft of logs and rope under load: dry slow creak that bends up and gives in ('krrreeeek-uh')"""
    r=rg('crk2',seed); p=pts(d,[(0,26),(.35,62),(.62,96),(.8,70),(1,30)])*r.uniform(.85,1.18); e=hump(d,.7)*flut(r,d,9,.3); y=pulses(r,p,.10)*e; k=r.uniform(.9,1.12); y=hit(y,.0003); gl=pts(d,[(0,.94),(.62,1.12),(1,.92)]); a=reson(y,[q*k for q in (315,690,1180,1850,2900,5600)],(9,12,13,13,10,6),(.8,1.0,1.0,.8,.45,.35)); b=reson(y,[q*k*1.09 for q in (315,690,1180,1850,2900,5600)],(9,12,13,13,10,6),(.8,1.0,1.0,.8,.45,.35)); w=(gl-gl.min())/(gl.max()-gl.min()); return fin(room(a*(1-w)+b*w,'street',.16),.26,.04,top=-16)
def hammer_tap(seed=0,k=0,note=None):
    """wooden mallet on a wooden peg: dry 'tok'. k=0,1,2... the peg goes in, the pitch climbs the scale"""
    r=rg('ham',seed*31+k); f=(nf(note) if note else penta(k,4))*(1+.008*r.normal()); return fin(room(mix(modes(.2,[f*q for q in BAR],(1,.75,.45,.3),r.uniform(26,36),.022,.0004,r,.02),modes(.12,(228*r.uniform(.9,1.1),362),(1,.7),34,.03,.001,r,.05)*.6,snap(r,r.uniform(.3,.5),.003)),'street',.14),top=-13)
def column_thump(seed=0,note='A1'):
    """a red column lands on its stone foot: floor-shaking 'dommm', wood body, a stone clack on top, dust"""
    r=rg('col2',seed); f=nf(note)*(1+.012*r.normal()); d=.8; t=T(d); s=sat(np.sin(W2*(f*t+f*.8*.03*(1-np.exp(-t/.03))))*env(d,.002,r.uniform(.12,.17)),4); m=modes(d,(f*2,f*3.02,f*4.76,f*7.5,f*11,f*16),(1,1.1,1.1,.9,.6,.4),11,.018,.0008,r,.02); c=modes(.15,(640,1050,1720,3300),(1,.8,.6,.4),40,.015,.0002,r,.05)
    return fin(room(mix(s*.62,m*.85,c*.6,snap(r,.42,.006),bp(nz(r,.25),200,1600)*env(.25,.002,.03)*.8,(.05,grains(r,.4,40,lambda u:.35*u,500,7000),.3)),'street',.24,True),top=-14)
def beam_click(seed=0,note='E5'):
    """tenon slides into mortise and locks: tiny rub, 'tk-TOCK'"""
    r=rg('beam',seed); f=nf(note)*(1+.01*r.normal()); L=r.uniform(.05,.075); rub=bp(nz(r,L),700,5000)*np.linspace(0,1,len(nz(r,L)))**1.5*flut(r,L,60,.5); k=lambda q,g:mix(modes(.16,[f*q,f*q*2.1,f*q*3.3,f*q*6],(1,.7,.45,.3),30,.02,.0003,r,.015),snap(r,.4,.003))*g; g=r.uniform(.034,.048); return fin(room(mix(rub*.2,(L-.008,k(1.26,.42)),(L-.008+g,k(1,1)),(L-.008+g,modes(.16,(215,341),(1,.6),26,.03,.001,r,.03),.55)),'room',.18),top=-12)
def roof_tiles(seed=0,n=9,dt=.075,up=True,start=0,octave=4,rush=.985):
    """roof tiles run up the roof like a xylophone: clay clacks on the A pentatonic scale, left to right. dt = seconds between tiles, last one rings"""
    r=rg('tile',seed); o=buf(n*dt+.9,True); q=0; L=dt
    for i in range(n):
        f=penta(start+(i if up else n-1-i),octave); g=.62+.38*i/max(1,n-1); la=i==n-1; y=mix(modes(.55,[f,f*2.71,f*5.1,f*8.2],(1,.6,.28,.2),(9 if la else 16),.009,.0002,r,.003),modes(.06,(430,970,1700,3600),(1,.8,.6,.5),70,.02,.0002,r,.06)*.6,snap(r,.30,.003)); put(o,q,pan(y,.25+.5*i/max(1,n-1)),g*(1+.08*r.normal())); q+=L*(1+.05*r.normal()); L*=rush
    return fin(room(o,'street',.15),.28,top=-13)
def finish_chime(seed=0,root='A4'):
    """the building is finished: four small bells roll up A-C#-E-A over a warm wooden chord; soft sparkle above 6 kHz"""
    r=rg('chi',seed); f=nf(root); o=buf(2.4,True)
    for i,q in enumerate((1,1.26,1.498,2,2.52)): b=modes(2.2-.12*i,[f*q*h for h in (1,2.0,2.99,4.2,6.8)],(1,.4,.2,.12,.08),1.7,.0011,.0003,r,.0015); put(o,.058*i,pan(mix(b,snap(r,.08,.003)),.3+.1*i),.8 if i<4 else .5)
    for q in (.5,.749): put(o,0,pan(modes(1.2,[f*q,f*q*2],(1,.3),3,.004,.004,r,.001),.5),.45)
    for _ in range(30): g=r.uniform(6200,11500); put(o,.10+.9*r.random(),pan(np.sin(W2*g*T(.22))*np.exp(-T(.22)*r.uniform(16,30))*np.minimum(1,T(.22)*700),r.uniform(.2,.8)),.10)
    return fin(room(o,'hall',.2),.22,.2,top=-16)
# ================================================================== PEOPLE
def crowd_gasp_syn(seed=0,n=9):
    """a dozen cartoon people breathe IN: 'hhhAAH!', rises for .25 s and stops dead"""
    r=rg('gasp',seed)
    def one(i):
        f,sc=person(r,.3,.45); L=r.uniform(.30,.42); u=np.linspace(0,1,int(L*SR)); a=np.minimum(1,(u/.62)**1.6)*np.clip((1-u)/.10,0,1)**.7; f0=f*(1.25+.75*u**1.3); return voice(r,f0,a,[(0,'h'),(.35,'v'),(1,'A' if i%2 else 'a')],.55,sc*1.05,1.1)
    o=crowd(r,n,one,.6,.8,.05); u=np.linspace(0,1,int(.36*SR)); air=bp(nz(r,.36),1500,9000)*u**1.8*np.clip((1-u)/.08,0,1); put(o,.01,pan(air/np.abs(air).max(),.5),.5*np.abs(o).max()); return fin(room(o,'street',.18),.30,.04,top=-13)
def crowd_gasp(seed=0,n=9):
    """a street full of people breathes IN, RECORDED: 'hhhAAH!', swells for .3 s and stops dead; my cartoon gasp under it for the edge"""
    if smp('gasp') is None: return crowd_gasp_syn(seed,n)
    q=(1,3,-1,2)[seed%4]; x=sm('gasp',.33,1.0,q,.03,.07,flip=bool(seed%2)); u=np.linspace(0,1,len(x))[:,None]; x=x*(.35+.65*np.minimum(1,u/.55)**1.3); s=crowd_gasp_syn(seed,n)[:int(.5*SR)]; s=s*np.linspace(1,0,len(s))[:,None]**.3; return fin(room(mix(x,(.08,s,.38)),'street',.14),.30,.05,top=-14)
def _laugh(r,f,sc,n,rate,v,drop=.75,g=1):
    L=n/rate+.12; m=int(L*SR); f0=np.full(m,f*1.); a=np.zeros(m); h=np.zeros(m); q=0
    for i in range(n):
        p=1/rate*(1+.07*r.normal()); k=int(q*SR); s=int(p*SR); u=np.linspace(0,1,s); e=min(m,k+s); y=np.where(u<.26,0,np.sin(np.pi*np.clip((u-.26)/.60,0,1))**.75); f_=f*(1.22 if i else 1.32)*(1-(1-drop)*i/max(1,n-1))*(1.10-.26*u)*(1+.03*r.normal()); a[k:e]=(y*(1-.55*i/n))[:e-k]; h[k:e]=(np.sin(np.pi*np.clip(u/.34,0,1))*.5*(1-.5*i/n))[:e-k]; f0[k:e]=f_[:e-k]; q+=p
    f0=np.convolve(np.pad(f0,240,'edge'),np.ones(481)/481,'valid')[:m]; y=voice(r,f0,a,[(0,v),(1,v)],.12,sc,.95,0); return y+tract(r.standard_normal(m)*h*.45,[(0,v),(1,v)],sc)+bp(r.standard_normal(m),3000,11000)*h*.05*np.abs(y).max()
def laugh_small_syn(seed=0,n=3):
    """two or three neighbours giggle: 'hihihi', light, high, 5-6 a second"""
    r=rg('las',seed)
    def one(i): f,sc=person(r,.45,.55); return _laugh(r,f*1.12,sc,int(r.integers(4,7)),r.uniform(5.3,6.3),('i','e','A')[i%3],.82)
    return fin(room(crowd(r,n,one,1.5,.5,.16),'street',.16),.30,.05,top=-17)
def laugh_small(seed=0,n=3):
    """two or three neighbours snicker behind their hands, RECORDED, 5 cuts, own pitch and place each time"""
    if smp('snicker') is None: return laugh_small_syn(seed,n)
    r=rg('lsr',seed); C=((.925,1.86),(1.69,2.52),(2.255,3.12),(2.55,3.42),(1.385,2.24)); o=buf(1.5,True)
    for i in range(max(1,min(3,n))): a,b=C[(seed+2*i)%5]; q=(2,5,-1,3,1,4)[(seed+i)%6]; y=sm('snicker',a,b,q,.006,.12); put(o,.0 if i==0 else r.uniform(.10,.3),place(y,(.35,.72,.5)[(i+seed)%3]),(1,.6,.45)[i])
    o=shelf(o,700,7); return fin(room(o,'street',.14),.30,.06,top=-17,phone=-6)
def laugh_big_syn(seed=0,n=13):
    """the whole street laughs: men 'HO-HO', women 'HA-HA', children on top, everybody on an own clock, falls down in pitch"""
    r=rg('lab',seed)
    def one(i): f,sc=person(r,.2,.4); return np.concatenate([np.zeros(int(r.uniform(0,.22)*SR)),_laugh(r,f*r.uniform(1.0,1.35),sc,int(r.integers(5,10)),r.uniform(4.3,5.6),('a','o','a','A','v')[i%5],.66)])
    return fin(room(crowd(r,n,one,2.2,.9,.1),'street',.2),.30,.06,top=-17)
def laugh_big(seed=0,n=13):
    """the whole street laughs, RECORDED: starts at once (cut into the full roar), single laughs of the same crowd stand in front left and right, three of my 'ha-ha' voices sharpen the rhythm"""
    if smp('laugh_crowd') is None: return laugh_big_syn(seed,n)
    r=rg('lbr',seed); q=(0,2,-2,1)[seed%4]; f=bool(seed%2); a=(.66,.80,.95)[seed%3]; o=buf(2.9,True); put(o,0,even(sm('laugh_crowd',a,a+2.6*2**(q/12),q,.008,.9,flip=f),.35,.1),1.)
    for i,(t0,b,l) in enumerate(((.12,5.63,.75),(.5,3.80,.75),(.95,4.36,.75),(1.35,6.33,.65))): put(o,t0,place(sm('laugh_crowd',b,b+l,(2,-1,3,0)[(i+seed)%4],.012,.18),(.15,.85,.3,.7)[(i+seed)%4]),(.6,.5,.42,.32)[i])
    def one(i): z,sc=person(r,.2,.4); return np.concatenate([np.zeros(int(r.uniform(0,.12)*SR)),_laugh(r,z*r.uniform(1.0,1.3),sc,int(r.integers(5,8)),r.uniform(4.5,5.5),('a','o','A')[i%3],.66)])
    s=crowd(r,3,one,1.9,.8,.05); put(o,0,s/np.abs(s).max(),.22); return fin(room(o,'street',.12),.30,.10,top=-17)
def laugh_stop_syn(seed=0,stops=(1.0,1.35,1.65,1.95,2.5),uh=True):
    """the laughter dies one voice at a time: each neighbour stops at an own second (stops=...), the last one goes on alone, notices it, and says a small 'uh?'"""
    r=rg('lst',seed); o=buf(max(stops)+.9,True); n=len(stops)
    for i,q in enumerate(stops):
        f,sc=((118,1.),(232,1.18),(150,1.03),(330,1.36),(205,1.14),(128,1.))[i%6]; rate=r.uniform(4.5,5.4); y=_laugh(r,f*1.12,sc,max(2,int(q*rate)),rate,('a','A','o','e','a','v')[i%6],.9); y=y/np.abs(y).max(); L=len(y); y=y*np.linspace(1,1.5 if i==n-1 else 1.15,L); k=int(q*SR); y=y[:k]; y[-700:]*=np.linspace(1,0,700); put(o,.02*i,pan(y,.12+.76*i/max(1,n-1)),1 if i==n-1 else .85)
    if uh: L=.26; y=voice(r,150*pts(L,[(0,1),(.4,.95),(1,1.6)]),pts(L,[(0,0),(.1,1),(.7,.8),(1,0)]),[(0,'v'),(1,'m')],.08,1.05,1.05); put(o,max(stops)+.22,pan(y/np.abs(y).max(),.8),.5)
    return fin(room(o,'street',.18),.30,.05,top=-18)
def laugh_stop(seed=0,stops=(1.0,1.35,1.65,1.95,2.5),uh=True):
    """the laughter dies one voice at a time, RECORDED: single laughs of the crowd, each neighbour stops at an own second (stops=...), the last one goes on alone, giggles once more, notices it, and says my small 'uh?'"""
    if smp('laugh_crowd') is None or smp('snicker') is None: return laugh_stop_syn(seed,stops,uh)
    r=rg('lsp',seed); m=max(stops); o=buf(m+1.,True); n=len(stops); S=(3.78,5.58,4.34,2.95,4.9,3.4)
    for i,q in enumerate(stops):
        if i==n-1:                                                                                                        # the last one: snicker, bits of it joined until the stop
            t0=.0; k=0; C=((1.69,2.52),(2.255,3.12),(.925,1.68))
            while t0<q-.08: a,b=C[(k+seed)%3]; L=min(b-a,(q-t0)*1.19); y=sm('snicker',a,a+L,3,.01,.05); put(o,t0,place(shelf(y,700,6),.80),.55+.45*t0/q); t0+=len(y)/SR-.04; k+=1
            continue
        s=(0,3,-2,5,1,-3)[(i+seed)%6]; L=q*2**(s/12); a=min(S[(i+seed)%6],7.05-L) if L<3.3 else 3.6; y=even(sm('laugh_crowd',max(2.5,a),max(2.5,a)+L,s,.012,.05),.45,.12); put(o,0,place(y,.12+.76*i/max(1,n-1)),.62)
    if uh: L=.26; y=voice(r,150*pts(L,[(0,1),(.4,.95),(1,1.6)]),pts(L,[(0,0),(.1,1),(.7,.8),(1,0)]),[(0,'v'),(1,'m')],.08,1.05,1.05); put(o,m+.22,pan(y/np.abs(y).max(),.8),.38)
    return fin(room(o,'street',.14),.30,.05,top=-18)
def _mumble(r,d,f,sc,rate,vs,close=.85):
    m=int(d*SR); q=0; vow=[]; a=np.zeros(m); f0=np.zeros(m); base=f
    while q<d:
        p=1/rate*r.uniform(.7,1.5); k=int(q*SR); s=int(p*SR); e=min(m,k+s); u=np.linspace(0,1,s); a[k:e]=((1-close)+close*np.sin(np.pi*u)**.6)[:e-k]*r.uniform(.6,1)
        if r.random()<.16: a[k:e]*=.1; base=f*r.uniform(.95,1.2)
        f0[k:e]=(base*(1.10-.2*u)*r.uniform(.93,1.1))[:e-k]; vow+=[(min(1,q/d),'m' if r.random()<.3 else 'w'),(min(1,(q+p*.45)/d),vs[int(r.integers(len(vs)))])]; q+=p; base*=.985
    f0=np.convolve(np.pad(f0,600,'edge'),np.ones(1201)/1201,'valid')[:m]; a=np.convolve(np.pad(a,240,'edge'),np.ones(481)/481,'valid')[:m]; return voice(r,f0,a*np.minimum(1,np.minimum(np.linspace(0,8,m),np.linspace(8,0,m))),vow,.07,sc,1.1,.25)
def crowd_grumble_syn(seed=0,d=2.2,n=9):
    """angry street: low 'rhubarb rhubarb', half-closed mouths, 4 syllables a second, falling sentences, no word to understand"""
    r=rg('gru',seed)
    def one(i): f,sc=person(r,0,.33); return lp(_mumble(r,d*r.uniform(.8,1),f*1.0,sc,r.uniform(3.6,5),'ouvaoh'),4200)
    return fin(room(crowd(r,n,one,d,.9,.15),'street',.18),.24,.1,top=-22,phone=-2.5)
def crowd_grumble(seed=0,d=2.2,n=9):
    """angry street: the RECORDED yell, 8 semitones down, dull and in slow waves, my 'rhubarb rhubarb' in it gives the syllables; no word to understand"""
    if smp('crowd_yell') is None: return crowd_grumble_syn(seed,d,n)
    r=rg('grr',seed); a=(.6,3.4,5.6)[seed%3]; k=2**(-8/12); o=buf(d+.3,True)
    for i,q in enumerate((-8,-11)): L=min(d,3.4/k)*2**(q/12); y=sm('crowd_yell',a+i*.9,min(9.2,a+i*.9+L),q,.12,.25); y=lp(y,1150)*(flut(r,len(y)/SR,3.6,.42)[:len(y),None]+.0); put(o,.0,place(y,(.3,.72)[(i+seed)%2],.5),(.62,.5)[i])
    s=crowd_grumble_syn(seed,d,n); return fin(room(mix(o,(0,s,.62)),'street',.14),.24,.12,top=-22,phone=-2.5)
def crowd_scream_syn(seed=0,d=1.5,n=12):
    """the whole street screams at him, cartoon size: 'WAAAAH!' all at once, every voice shakes, the end falls down. Round vowels and wide vibrato, one child far too high, so it is funny and not frightening"""
    r=rg('scr',seed)
    def one(i): f,sc=person(r,.25,.45); L=d*r.uniform(.75,1); return voice(r,f*pts(L,[(0,1.3),(.12,2.25),(.55,2.1),(1,1.2)]),pts(L,[(0,0),(.05,1),(.65,.95),(1,0)]),[(0,'w'),(.12,'a'),(.7,'A' if i%3 else 'a'),(1,'v')],.10,sc,.9,.15,.03)
    return fin(room(crowd(r,n,one,d,.95,.06),'street',.2),.30,.08,top=-16)
def crowd_scream(seed=0,d=1.5,n=12):
    """the whole street screams at him, RECORDED, cartoon cut: 'WAAAAH!' at full level after 20 ms, two groups left and right, a third too high, the end falls down; two shaky voices of mine on top keep it funny"""
    if smp('crowd_yell') is None: return crowd_scream_syn(seed,d,n)
    r=rg('scrr',seed); q=(0,2,-2)[seed%3]; o=buf(d+.3,True); bd=[(0,-3),(.08,.6),(.6,0),(1,-5)]
    for a,s,p,g in ((.52,q,.34,1.),(2.3,q-3,.68,.75),(7.35,q+4,.5,.42)): k=2**(s/12); put(o,.012*(s!=q),place(sm('crowd_yell',a,min(9.3,a+d*k*.86),s,.018,.30*d,bd),p,.8),g)
    def one(i): f,sc=((330,1.34),(150,1.02))[i%2]; L=d*r.uniform(.8,1); return voice(r,f*pts(L,[(0,1.3),(.12,2.25),(.55,2.1),(1,1.2)]),pts(L,[(0,0),(.05,1),(.65,.95),(1,0)]),[(0,'w'),(.12,'a'),(1,'v')],.10,sc,.9,.15,.03)
    s=crowd(r,2,one,d,.8,.02); put(o,0,s/np.abs(s).max(),.24); return fin(room(o,'street',.12),.30,.08,top=-15)
def crowd_push_syn(seed=0,d=1.25,n=5):
    """eight men push the buffalo: 'hhhnnnNNNG...', pitch and pressure climb, then all let go: 'pfaah'"""
    r=rg('pus',seed); o=buf(d+.75,True)
    for i in range(n):
        f=r.uniform(100,160); L=d*r.uniform(.92,1); y=voice(r,f*pts(L,[(0,1),(.6,1.45),(1,1.85)]),pts(L,[(0,0),(.12,.5),(.9,1),(1,0)]),[(0,'h'),(.2,'m'),(.8,'r'),(1,'e')],.07,r.uniform(.96,1.1),.95,.55); p=.15+.7*i/(n-1); put(o,.05*r.random(),pan(y/np.abs(y).max(),p),.8); m=int(.42*SR); u=np.linspace(0,1,m); z=tract(r.standard_normal(m)*np.sin(np.pi*u**.5)**1.2,[(0,'e'),(.4,'a'),(1,'v')],1.05); put(o,d+.03+.10*r.random(),pan(z/np.abs(z).max(),p),.6)
    return fin(room(o,'street',.16),.28,.06,top=-18)
def crowd_push(seed=0,d=1.25,n=5):
    """eight men push the buffalo, RECORDED: 'hhhnnnNNNG...', pressure climbs for d seconds, then all let go: 'pfaah'. My strained voices under it carry the rise in pitch"""
    if smp('push_give_up') is None: return crowd_push_syn(seed,d,n)
    f=bool(seed%2); k=2**(-1/12); e=1.02 if (d*k<=.95 and seed%2==0) else 2.78; a=max(.04,e-d*k); y=even(sm('push_give_up',a,e,(e-a)/d and 12*np.log2((e-a)/d),.05,.03,[(0,-1.5),(.6,0),(1,2)],flip=f),.5,.12); u=np.linspace(0,1,len(y))[:,None]; o=buf(d+1.0,True); put(o,0,y*(.6+.4*u),.95)
    b,l=((5.835,.70),(3.655,.95))[(seed//2)%2]; put(o,d+.02,sm('push_give_up',b,b+l,1,.012,.35,flip=f),.85); put(o,d+.06,sm('push_give_up',7.465,7.75,0,.004,.12),.35); s=crowd_push_syn(seed,d,n); return fin(room(mix(o,(0,s[:int((d+.75)*SR)],.30)),'street',.12),.28,.08,top=-17)
def crowd_cheer(seed=0,d=1.9,n=15,claps=True):
    """hooray: 'yeeaAAH' and 'woo-hoo' jump up a fifth and hold, some claps inside"""
    r=rg('che',seed)
    def one(i):
        f,sc=person(r,.3,.4); L=d*r.uniform(.62,1); w=i%3
        if w==0: return voice(r,f*pts(L,[(0,1.2),(.18,1.95),(.6,1.8),(1,1.25)]),pts(L,[(0,0),(.08,1),(.6,.9),(1,0)]),[(0,'i'),(.16,'e'),(.4,'a'),(1,'a')],.10,sc,.9,.12,.012)
        if w==1: return voice(r,f*pts(L,[(0,1.3),(.2,2.2),(.36,1.5),(.5,2.4),(1,1.7)],.05),pts(L,[(0,0),(.06,1),(.33,.7),(.38,.25),(.45,1),(1,0)],.04),[(0,'w'),(.2,'u'),(.38,'h'),(.5,'u'),(1,'o')],.08,sc,1.05,0,.015)
        return voice(r,f*pts(L,[(0,1.1),(.12,1.4),(.3,1.9),(1,1.5)]),pts(L,[(0,0),(.05,.8),(.16,.4),(.26,1),(.7,.8),(1,0)],.05),[(0,'h'),(.12,'u'),(.24,'r'),(.4,'A'),(1,'e')],.12,sc,.95,.1,.01)
    o=crowd(r,n,one,d,.95,.12); o/=np.abs(o).max()
    if claps:
        for _ in range(int(d*17)): f=r.uniform(850,1700); put(o,.12+r.random()*(d-.35),pan(mix(bp(nz(r,.05),f*.7,f*2.2)*env(.05,.0006,.007),snap(r,.3,.0025)),r.uniform(.1,.9)),r.uniform(.05,.16))
    return fin(room(o,'street',.2),.30,.1,top=-15)
def market_loop(seed=0,d=8.0):
    """RECORDED street market: voices, steps, bowls, no word stands out. For a very quiet bed under the street until everybody is angry. Seamless loop, stereo; without the recording: soft talking of nine neighbours"""
    if smp('market') is None: x=crowd_grumble_syn(seed,d+1,9); x=np.pad(x,((0,max(0,int((d+.8)*SR)-len(x))),(0,0))); x=loopit(x,d,.7); return x/np.abs(x).max()*.95
    a=1+(seed*7.3)%max(1,27.5-d); x=even(sm('market',a,a+d+.9,0,.01,.01,flip=bool(seed%2)),.35,.12); x=loopit(lp(hp(np.tanh(1.8*x),170),6500),d,.8); return x/np.abs(x).max()*.95
def hm(seed=0,mood='question'):
    """one closed-mouth 'hm?' (question: dips and jumps up), 'hm.' (flat: sceptical) or 'hmm!' (happy: up and bright)"""
    r=rg('hm',seed); L=dict(question=.42,flat=.36,happy=.5)[mood]; f=nf('A2')*1.3*(1+.03*r.normal()); c=dict(question=[(0,1.12),(.35,.98),(.6,1.1),(1,1.75)],flat=[(0,1.15),(.4,1.0),(1,.84)],happy=[(0,1.2),(.25,1.7),(.55,1.5),(1,2.05)])[mood]
    x=voice(r,f*pts(L,c),pts(L,[(0,0),(.12,1),(.55,.85),(.8,1 if mood!='flat' else .5),(1,0)]),[(0,'m'),(.5,'m'),(1,'m')],.05,1.15,.95); return fin(room(mix(x*.6,bp(x,450,2600)*1.0),'room',.16),phone=-4)
def steam(seed=0,d=.85,puffs=2):
    """head boils over: 'pf-pf-TSSSS' with a small kettle whistle inside that climbs and gives up"""
    r=rg('ste',seed); o=buf(d+.3); q=0
    for _ in range(puffs): put(o,q,bp(nz(r,.11),320,4200)*env(.11,.004,.022),.75); q+=.105
    L=d-q; n=int(L*SR); e=pts(L,[(0,0),(.05,1),(.35,.8),(1,0)]); n=min(n,len(e)); e=e[:n]; j=(bp(nz(r,L),650,1900)*.9+bp(nz(r,L),5000,11000)*.42+bp(nz(r,L),1900,5200)*.24)[:n]*e*flut(r,L,24,.3)[:n]; f=pts(L,[(0,820),(.4,1480),(.75,1560),(1,1050)])[:n]; w=(osc(f)+.25*osc(2*f)+.5*swn(r,f,60))*e*.32*(1+.3*np.sin(W2*17*T(L)[:n])); put(o,q,j*.8+w); return fin(room(o,'room',.12),.24,.05)
# ================================================================== ANIMALS
def moo_syn(seed=0,mood='calm'):
    """water buffalo. calm: 'mmmoooh' falls; ask: 'mmmoo-uh?' ends high; bliss: long, soft, shaking, through the nose; huff: short and rough"""
    r=rg('moo',seed); L=dict(calm=1.35,ask=1.15,bliss=1.9,huff=.6)[mood]*r.uniform(.94,1.06); f=118*(1+.04*r.normal()); c=dict(calm=[(0,.86),(.25,1.22),(.6,1.12),(1,.74)],ask=[(0,.85),(.35,1.05),(.62,1.0),(1,1.75)],bliss=[(0,.8),(.2,1.05),(.7,1.0),(1,.72)],huff=[(0,1.2),(.4,1.1),(1,.7)])[mood]; v=dict(calm=[(0,'m'),(.20,'m'),(.42,'o'),(.8,'u'),(1,'m')],ask=[(0,'m'),(.3,'u'),(.7,'o'),(1,'v')],bliss=[(0,'m'),(.45,'m'),(.6,'u'),(1,'m')],huff=[(0,'w'),(.3,'v'),(1,'u')])[mood]
    a=pts(L,[(0,0),(.14,.75),(.5,1),(.82,.7),(1,0)]); x=voice(r,f*pts(L,c),a,v,.05 if mood!='bliss' else .09,.86,.85,dict(calm=.28,ask=.2,bliss=.35,huff=.6)[mood],.022 if mood=='bliss' else .006); y=voice(r,f*1.004*pts(L,c),a,v,.02,.66,1.1,.2); return fin(room(x+.4*y,'street',.2),.22,.05,phone=-3.5)
def moo(seed=0,mood='calm'):
    """water buffalo, a RECORDED cow taken down to buffalo size. calm: 'mmmoooh' falls; ask: ends high, 'mmmoo-uh?'; bliss: long, soft, shaking, mouth closed; huff: short and rough with breath"""
    if smp('moo') is None: return moo_syn(seed,mood)
    r=rg('mooo',seed); q=float((-1.6,.4,1.8,-.6,1.1)[seed%5]+r.uniform(-.3,.3)); a,b,st,sq,bd,v=dict(calm=(.98,2.085,-5,.45,[(0,-2),(.3,0),(.7,.3),(1,-3)],0),ask=(1.06,2.00,-3.5,.45,[(0,-2),(.35,-.5),(.62,0),(1,7)],0),bliss=(.55,2.085,-7,.80,[(0,-1),(.25,1),(.7,.5),(1,-3)],.35),huff=(1.385,1.70,-7,.2,[(0,1),(.4,0),(1,-5)],0))[mood]
    if mood!='huff': a+=(0,.16,-.12,.24,.08)[seed%5]                                                                       # another length of the 'mmm'
    x=even(sm('moo',a,b,st+q,.012 if mood!='bliss' else .1,.10 if mood!='bliss' else .4,[(u,s*(.7+.15*(seed*2%5))) for u,s in bd],vib=v),sq,.05); L=len(x)/SR
    if mood=='bliss': x=lp(x,1300)+.12*x
    if mood=='huff': x=x*(1-.35*(1+np.sin(W2*31*T(L)[:len(x)]))[:,None]*.5); x=mix(x,(0,pan(bp(nz(r,L),500,3800)*hump(L,.6)*flut(r,L,24,.4),.5),.16))
    y=pan(lp(moo_syn(seed,mood),420),.5)[:int(1.1*len(x))]; return fin(room(mix(x,(0,y/np.abs(y).max(),.20)),'street',.16),.22,.06,phone=-3.5)
def chew_syn(seed=0,n=3,rate=1.55):
    """buffalo chews: 'crumsh ... crumsh', wet grass between slow teeth, jaw click at the end of each bite"""
    r=rg('chew',seed); o=buf(n/rate+.35)
    for i in range(n):
        q=(i+.06*r.normal()*(i>0))/rate; L=.26; g=grains(r,L,130,lambda u:.02+.19*(u if r.random()<.6 else u**2),420,5200,(.0018,.006)); e=hump(L,.8); y=mix(g[:int(L*SR)]*e[:int(L*SR)]*.9,bp(nz(r,L),260,1300)*e*flut(r,L,26,.8)*.30,bp(nz(r,L),2200,8000)*e*flut(r,L,34,.9)*.10); y=reson(y,(330,760,1320),(3,4,4),(1,.9,.6))*.55+y*.65; put(o,q,y); put(o,q+.02,modes(.12,(138,235),(1,.6),34,.03,.002,r,.04),.4); put(o,q+.27,cloud(r,.12,6,lambda u:.09*u,.002,.006,1.2),.4)
    return fin(room(o,'room',.12),.26,top=-15)
def chew(seed=0,n=3,rate=1.55):
    """buffalo chews, RECORDED bites (9 to choose from, no bite twice in a row), 4 semitones down: 'crumsh ... crumsh'; my jaw and some wet grass give the size"""
    if smp('chew') is None: return chew_syn(seed,n,rate)
    r=rg('chr',seed); K=((1.717,.17),(2.366,.16),(1.017,.16),(2.728,.13),(3.026,.19),(1.990,.14),(3.652,.18),(4.236,.19),(6.448,.12)); o=buf(n/rate+.45,True); c=chew_syn(seed,1,rate)[:int(.34*SR)]; i0=int(r.integers(9))
    for i in range(n):
        q=(i+.05*r.normal()*(i>0))/rate; a,l=K[(i0+i*2)%9]; b,m=K[(i0+i*2+5)%9]; s=-4+r.uniform(-1.5,1.5); put(o,q,sm('chew',a,a+l,s,.002,.06,flip=bool(i%2)),1.); put(o,q+.085,sm('chew',b,b+m,s-1,.004,.06),.42); put(o,q+.01,pan(modes(.12,(138,235,410),(1,.6,.4),34,.03,.002,r,.04),.5),.34); put(o,q,pan(c,.5),.34)
    return fin(room(o,'room',.10),.26,top=-13)
def snort_water(seed=0):
    """nostrils under water: fluttering 'pbbbbrrh' and a burst of bubbles"""
    r=rg('sno',seed); d=.55; p=(.2+.8*np.maximum(0,osc(pts(d,[(0,31),(1,21)])))**1.5); e=pts(d,[(0,0),(.08,1),(.5,.75),(1,0)]); x=reson(nz(r,d)*p*e,(240,520,980,1700,3100),(4,4,5,5,4),(1,1,.8,.5,.25)); return fin(room(mix(x/np.abs(x).max(),(.06,cloud(r,.6,60,lambda u:.5*u**.8,.0016,.011,1.4)*.7),bp(nz(r,.08),200,4500)*env(.08,.003,.02)*.35),'hole',.14),top=-19)
def ear_flick(seed=0):
    """one buffalo ear, very small: 'fip'"""
    r=rg('ear',seed); return fin(room(mix(bp(nz(r,.05),500,2600)*env(.05,.002,.008),(.028,bp(nz(r,.05),700,3600)*env(.05,.001,.005),.55),modes(.06,(330,520),(1,.5),60,.04,.0015,r,.05)*.35),'street',.1),top=-16)
def egret_squawk_syn(seed=0,n=1):
    """white egret, offended: hoarse 'kraaak', nasal and dry"""
    r=rg('egr',seed); o=buf(n*.36+.3)
    for i in range(n):
        L=r.uniform(.24,.33)*(1 if i==0 else .8); f=r.uniform(190,250)*pts(L,[(0,.9),(.2,1.25),(.7,1.1),(1,.72)]); u=osc(f*0+r.uniform(58,78)); x=voice(r,f,pts(L,[(0,0),(.05,1),(.6,.85),(1,0)],.04)*(1+.45*u),[(0,'h'),(.25,'A'),(1,'v')],.35,1.18,.7,.75); x=x+bp(x,900,3000)*.8; put(o,i*.33,x/np.abs(x).max(),1-.2*i)
    return fin(room(o,'street',.2),.30,.03,top=-16)
def egret_squawk(seed=0,n=1):
    """white egret, offended, RECORDED: hoarse 'kraaak', cut to a hard start, every call another length and pitch"""
    if smp('egret') is None: return egret_squawk_syn(seed,n)
    r=rg('egrr',seed); o=buf(n*.40+.4,True)
    for i in range(n): a=(.40,.33,.47)[(seed+i)%3]; put(o,i*.36,sm('egret',a,.772,(1,-2,3,0)[(seed+i)%4]-2*i,.004,.03,[(0,2),(.25,0),(.8,-1),(1,-4)]),1-.2*i)
    s=egret_squawk_syn(seed,n); return fin(room(mix(o,(0,pan(s,.5),.22)),'street',.16),.30,.03,top=-16)
def bird_ask(seed=0):
    """the bird still sitting on the floating branch: one short question 'twi-it?', soft, 1.6-2.4 kHz"""
    r=rg('bir',seed); o=buf(.5); c=1+.05*r.normal()
    for q,L,a,b,g in ((0,.055,1950,1650,.6),(.085,.12,1600,2450,1)): u=np.linspace(0,1,int(L*SR)); f=c*(a+(b-a)*u**1.4+60*np.sin(W2*38*u*L)); put(o,q,(osc(f)+.12*osc(2*f))*np.sin(np.pi*u)**.6,g)
    return fin(room(o,'street',.3),.45)
def wing_flap(seed=0,n=4,rate=9):
    """egret takes off: 'fup-fup-fup-fup', soft feathers, each beat a pressure push and a short rustle; short separate beats, so no whoosh"""
    r=rg('flap',seed); o=buf(n/rate+.25)
    for i in range(n): L=.07; g=.65+.35*np.sin(np.pi*(i+.7)/n); y=mix(bp(nz(r,L),220,1500)*hump(L,1.4),.35*modes(L,(126,201),(1,.6),45,.05,.005,r,.06)); put(o,i/rate*(1+.03*r.normal()),y,g); put(o,i/rate+.042,grains(r,.05,16,lambda u:.03*u,900,6000,(.001,.003)),.35*g)
    return fin(room(o,'street',.12),top=-17)
# ================================================================== COMEDY
def _duff(d,f1,a0,kap,damp):
    """a beam bends so far that it gets stiffer: x'' = -w^2 (1+kap x^2) x - 2 damp x'. RK4 at 4.8 kHz"""
    h=1/4800; n=int(d*4800)+2; w=(W2*f1)**2; x,v=a0,0.; o=np.empty(n); A=lambda x,v:-w*(1+kap*x*x)*x-2*damp*v
    for i in range(n): o[i]=x; k1=v; l1=A(x,v); k2=v+h/2*l1; l2=A(x+h/2*k1,k2); k3=v+h/2*l2; l3=A(x+h/2*k2,k3); k4=v+h*l3; l4=A(x+h*k3,k4); x+=h/6*(k1+2*k2+2*k3+k4); v+=h/6*(l1+2*l2+2*l3+l4)
    return np.interp(np.arange(int(d*SR))/SR,np.arange(n)/4800,o)
def wing_boing(seed=0,note='A3',d=.95,wob=10.,bend=1.):
    """the hat wing springs back: 'b-doi-oi-oi-oing'. A clamped beam: the slow swing (wob Hz) makes it stiffer twice per swing, so the pitch of the higher modes (1 : 2.80 : 5.49 : 9.07) wobbles wide and then settles on `note`"""
    r=rg('boi',seed); f=nf(note)*(1+.012*r.normal()); x=_duff(d,wob*r.uniform(.92,1.08),1,1.3*bend,2.7); k=np.sqrt(1+1.5*bend*x*x); o=np.zeros(len(x)); t=T(d)[:len(x)]
    for q,a,dm in ((1,.8,3.6),(2.80,.8,5.0),(5.49,.48,7.5),(9.07,.26,12),(13.5,.14,17)): o[:len(t)]+=(a*k**-.5*np.sin(W2*np.cumsum(f*q*k)/SR))[:len(t)]*np.exp(-t*dm)*(.72+.28*np.abs(x[:len(t)])*np.exp(-t))
    o[:len(t)]*=1-np.exp(-t*900); return fin(room(mix(o,modes(.05,(640,1480,3300),(1,.7,.5),80,.02,.0002,r)*.7,snap(r,.4,.003)),'room',.14),.24,.05,top=-18)
def wing_slap(seed=0,tail=.3):
    """a hat wing across somebody's face: flat 'PAK!' with cheek under it, a small twang after it"""
    r=rg('slap',seed); x=mix(bp(nz(r,.09),700,3800)*env(.09,.0004,.009)*1.4,bp(nz(r,.05),4500,12500)*env(.05,.0003,.0035)*.8,modes(.16,(245,398,660),(1,.8,.6),36,.03,.0008,r,.05)*.7,(.011,bp(nz(r,.06),600,2800)*env(.06,.0008,.009),.45)); y=wing_boing(seed+11,'E4',.5,13,.7)
    return fin(room(mix(x,(.02,y,tail*.75)),'street',.2),.32,top=-10)
def beads(seed=0,d=.55,n=38):
    """the emperor's bead curtain: jade and wood pearls clack against each other, dense at first, last ones single"""
    r=rg('bead',seed); o=buf(d+.12,True)
    for i in range(n): q=d*r.random()**1.7; f=r.choice([1108,1319,1480,1760,2217])*r.uniform(.98,1.02); y=mix(modes(.07,(f,f*2.4,f*3.8,f*5.3),(1,.5,.38,.3),45,.014,.0001,r,.01),snap(r,.3,.0018,2500)); put(o,q,pan(y,r.uniform(.25,.75)),(.25+.75*r.random())*(1-.45*q/d)); r.random()<.4 and put(o,q+r.uniform(.012,.03),pan(y,r.uniform(.3,.7)),.35)
    return fin(room(o,'room',.12),.26,top=-9)
def ladle_pot(seed=0,note='C#5',hard=.6):
    """the noodle seller bangs the ladle on the pot: 'BONG' of thick iron with a small bright edge, wobbling because the soup moves"""
    r=rg('pot',seed); f=nf(note)*(1+.006*r.normal()); t=T(1.3); a=modes(1.3,[f*.5,f,f*1.007,f*1.79,f*2.61,f*3.7,f*5.9,f*8.3,f*11.6],(.4,.9,.6,.85,.8*hard,.6*hard,.5*hard,.42*hard,.36*hard),3.0,.0028,.0002,r,.004)*(1+.12*np.sin(W2*5.5*t)*np.exp(-t*2)); return fin(room(mix(a,modes(.06,(410,1250,2700),(1,.6,.5),80,.03,.0003,r)*.6,snap(r,.5,.003)),'street',.16),.26,top=-12)
def chopstick_tick(seed=0):
    """two chopsticks: dry little 'tik-tk' of bamboo"""
    r=rg('cho',seed); k=lambda f:mix(modes(.06,(f,f*2.6,f*.52,f*4.7),(1,.5,.4,.3),70,.03,.0002,r,.02),snap(r,.5,.0018)); return fin(room(mix(k(1319),(r.uniform(.035,.05),k(1175),.5)),'room',.14),.30,top=-10)
def pour_hole_syn(seed=0,d=1.5,wait=.75,stop=True):
    """tea is poured, and goes on falling: a thin trickle at the spout, then nothing, then far below a late 'plop' with a deep echo (stop=False: only the pouring)"""
    r=rg('pour',seed); e=pts(d,[(0,0),(.08,1),(.8,.85),(1,0)]); n=len(e); c=cloud(r,d,230,lambda u:d*.96*u,.0011,.0055,1.5)[:n]; f=pts(d,[(0,520),(.7,700),(1,980)]); s=c/c.std()*.5*e+swn(r,f,120)*.18*e*flut(r,d,19,.5)+bp(nz(r,d),1500,9000)*.08*e*flut(r,d,40,.6); x=room(s/np.abs(s).max()*.8,'room',.12)
    if not stop: return fin(x,.28,.05,top=-17)
    p=plop(seed+1,'A3'); lt=room(mix(p,(.21,bub(.0045,.2,1,7),.4)),'shaft',.8); return fin(mix(x,(d+wait,lt,.95)),.28,.1,top=-20)
def pour_hole(seed=0,d=1.5,wait=.75,stop=True):
    """tea is poured, and goes on falling: RECORDED trickle, my rising tone in it, then nothing, then far below a late 'plop' with a deep echo (stop=False: only the pouring)"""
    if smp('tea_well') is None: return pour_hole_syn(seed,d,wait,stop)
    r=rg('pour',seed); a=(.735,.86,1.13)[seed%3]; e=pts(d,[(0,.3),(.05,1),(.8,.85),(1,0)]); q=(0,-2,2)[seed%3]; y=even(sm('tea_well',a,min(5.2,a+d*2**(q/12)+.02),q,.004,.05,flip=bool(seed%2)),.35,.05); m=min(len(y),len(e)); y=y[:m]*e[:m,None]; f=pts(d,[(0,520),(.7,700),(1,980)]); s=pan(swn(r,f,120)*e*flut(r,d,19,.5),.5); x=mix(y,(0,s/np.abs(s).max(),.20),(0,pan(cloud(r,d,90,lambda u:d*.96*u,.0015,.0055,1.5),.5),.22)); x=room(x/np.abs(x).max(),'room',.10)
    if not stop: return fin(x,.28,.05,top=-15)
    p=plop(seed+1,'A3'); lt=room(mix(p,(.21,bub(.0045,.2,1,7),.4)),'shaft',.8); return fin(mix(x*.85,(d+wait,lt,.95)),.28,.1,top=-18)
def snip(seed=0,n=1,dt=.24):
    """barber's giant scissors: blades slide 'shhk' and close 'tk'"""
    r=rg('snip',seed); o=buf(n*dt+.35)
    for i in range(n): L=.085; u=np.linspace(0,1,len(T(L))); s=(bp(nz(r,L),4600,10500)*.6+bp(nz(r,L),900,3600)*.45)*u**1.4*(.6+.4*osc(np.linspace(95,190,len(u)))); s+=.10*osc(np.linspace(1180,1650,len(u)))*u**2; put(o,i*dt,s,.9); put(o,i*dt+L-.003,mix(modes(.22,(740,1420,1960,5700,8100),(1,.7,.4,.45,.35),20,.010,.00012,r,.02),snap(r,.6,.0025,3000)),.9)
    return fin(room(o,'room',.14),.24,top=-7)
def razor(seed=0,d=.42,stop=True):
    """the razor goes down the cheek 'shhhrrp' ... and stops in the middle: 'tk'"""
    r=rg('raz',seed); e=pts(d,[(0,0),(.12,1),(.85,.9),(1,.75)]); y=(bp(nz(r,d),4200,10500)*.5+bp(nz(r,d),700,2600)*.5)*e*(.55+.45*np.maximum(0,osc(np.linspace(120,175,len(e)))))*flut(r,d,30,.3)
    if stop: y[-90:]*=np.linspace(1,0,90); y=mix(y*.6,(d+.004,mix(modes(.3,(1480,2217,5200),(1,.5,.4),14,.004,.0002,r,.01),snap(r,.5,.002)),.55))
    return fin(room(y,'room',.12),.24,top=-7)
def reel(seed=0,d=1.0,r0=16,r1=46):
    """the girl's fishing reel: wooden pawl clicks that speed up and slow down, 'trrrRRRRrrr-k'"""
    r=rg('reel',seed); p=pts(d,[(0,r0),(.45,r1),(.7,r1*.9),(1,r0*.6)]); y=pulses(r,p,.02)*pts(d,[(0,.6),(.5,1),(1,.8)]); x=reson(hit(y,.00012),(690,1390,1930,3300,6100),(7,9,8,7,5),(.8,1,.7,.6,.6)); return fin(room(mix(x/np.abs(x).max(),bp(nz(r,d),250,900)*hump(d)*.02),'room',.12),.30,top=-9)
def cork(seed=0,note='A4',sq=True):
    """'p-TOK!': squeak of the cork, then the bottle neck sounds as a hollow pop"""
    r=rg('cork',seed); f=nf(note)*(1+.035*r.normal()); t=T(.14); L=r.uniform(.04,.07); u=np.linspace(0,1,int(L*SR)); z=bp(np.tanh(2*osc(f*(1.5+r.uniform(.5,.9)*u))),500,4000)*u**1.5; b=np.sin(W2*(f*t+f*.5*.012*(1-np.exp(-t/.012))))*env(.14,.0006,r.uniform(.022,.03)); L,z=(L,z*.13) if sq else (0,np.zeros(9)); return fin(room(mix(z,(L,b),(L,.35*np.sin(W2*f*2.6*t)*env(.14,.0005,.012)),(L,bp(nz(r,.04),350,5000)*env(.04,.0004,.005),.6),(L,snap(r,.4,.0025)),(L,np.sin(W2*190*t)*env(.14,.002,.02),.3)),'room',.2),top=-14)
def _whistle(r,d,f,vib=.012):
    t=T(d)[:len(f)]; f=f[:len(t)]; f=f*(1+vib*np.sin(W2*r.uniform(5.8,7)*t+r.uniform(0,6))*np.minimum(1,t/.25)); a=np.minimum(1,t/.014)*np.clip((d-t)/.05,0,1)*(1+.35*np.exp(-t/.02)); return (osc(f)+.20*osc(2*f,.4)+.10*osc(3*f,1)+.04*osc(4*f,2))*a+swn(r,f,240)*.16*a+bp(nz(r,d),1500,9000)[:len(t)]*.05*a
def slide_down(seed=0,d=.8,hi='E6',lo='A4'):
    """slide whistle falls: 'peeeeeooooo', wooden pipe with breath and a little vibrato"""
    r=rg('sld1',seed); a,b=nf(hi)*(1+.02*r.normal()),nf(lo); u=np.linspace(0,1,len(T(d))); return fin(room(_whistle(r,d,a*(b/a)**(u**r.uniform(1.2,1.5))),'room',.18),.28,.03)
def slide_up(seed=0,d=.6,lo='A4',hi='E6'):
    """slide whistle rises: 'ooooweeep!', faster at the end"""
    r=rg('sld2',seed); a,b=nf(lo)*(1+.02*r.normal()),nf(hi)*(1+.02*r.normal()); u=np.linspace(0,1,len(T(d))); return fin(room(_whistle(r,d,a*(b/a)**(u**r.uniform(1.4,1.8))),'room',.18),.28,.03)
def wobble_board(seed=0,d=1.1,note='E3',wob=5.2):
    """a thin board is shaken: 'wubba-wubba-wub', the tone and its mouth-like colour open twice per swing"""
    r=rg('wob',seed); t=T(d); x=_duff(d+.01,wob*r.uniform(.94,1.06),1,.5,1.3)[:len(t)]; k=np.sqrt(1+1.15*x*x); f=nf(note)*(1+.01*r.normal())*k; s=sum(np.sin(W2*np.cumsum(f*q)/SR)*a for q,a in ((1,1),(2,.7),(3.01,.6),(4.03,.5),(5.05,.4),(6.1,.3),(8.2,.22),(11.3,.14))); c=np.clip(np.abs(x),0,1); y=lp(s,420)*(1-.7*c)*.8+bp(s,450,2400)*1.9*c+bp(nz(r,d),800,5000)*.10*c**3; return fin(room(y*np.minimum(1,t/.02)*np.exp(-t*1.5),'room',.12),.24,.08)
def stretch(seed=0,d=.8,snap_=True):
    """rubber is pulled: squeaky stick-slip that climbs 'nnnrrreeEEEK', then lets go with a 'pwip'"""
    r=rg('str',seed); f=pts(d,[(0,120),(.4,210),(.75,390),(1,640)]); e=pts(d,[(0,0),(.15,.6),(.8,1),(1,.75)]); j=lp(nz(r,d),40); f=f*(1+.05*j/j.std()); ph=np.cumsum(f)/SR; y=np.tanh(3*np.sin(W2*ph)+1.2*np.sin(W2*ph*2+.5))*(.7+.3*np.sin(W2*ph/2)); y=reson(y*e,(480,980,1650,2700,4200),(3,4,4,4,4),(1,1,.8,.45,.3)); y/=np.abs(y).max(); y[-240:]*=np.linspace(1,0,240)
    if snap_: t=T(.16); y=mix(y*.75,(d,osc(300+620*np.exp(-t/.018))*env(.16,.0006,.03)),(d,bp(nz(r,.04),500,6000)*env(.04,.0004,.006),.6))
    return fin(room(y,'room',.12),.28,.03,top=-18)
def tada(seed=0,lo='E4',hi='A4',crackle=True):
    """tiny tin trumpet: 'ta-DAAA', proud, a little flat, the last note breaks"""
    r=rg('tada',seed); c=1+.01*r.normal(); g_=r.uniform(.12,.15); D=r.uniform(.55,.68)
    def n(f,d,br): t=T(d); g=f*c*(1-r.uniform(.03,.06)*np.exp(-t/.03))*(1+.012*np.sin(W2*r.uniform(5.7,6.8)*t)*np.clip((t-.12)/.2,0,1)); g=g*np.where((t>d-.09)&br,1.26,1); s=glot(np.cumsum(g)/SR,.6); y=reson(s,(660,1280,2100,3400,5200),(2.2,4,4,4,3),(.6,1,.55,.35,.25)); y/=np.abs(y).max(); return y*np.minimum(1,t/.012)*np.clip((d-t)/.03,0,1)*(1-.35*np.clip(t/d,0,1))+.03*bp(nz(r,d),900,5200)*np.minimum(1,t/.01)
    x=mix(n(nf(lo),g_-.03,False)*.8,(g_,n(nf(hi),D,crackle)),(g_,n(nf(hi)*1.2599,D-.02,False),.42)); return fin(room(x,'room',.2),.30,.03,top=-17)
def coin_hole(seed=0,wait=1.5,note='E6'):
    """a coin drops into a deep hole: 'ting', two smaller tings on the way, further away each time, a long wait ... and a tiny wet 'plink' at the bottom"""
    r=rg('coin',seed); f=nf(note)*(1+.012*r.normal()); c=lambda g,h:mix(modes(.7*h+.1,[f*g,f*g*1.004,f*g*1.62,f*g*4.4,f*g*6.1],(1,.8,.5,.40,.3),5/h,.0022,.0001,r,.003),snap(r,.35,.002,3000)); q=r.uniform(.29,.38); o=mix(room(c(1,1),'room',.12),(q,room(lp(c(1.0,.6),6000),'shaft',.4),.42),(q+.26,room(lp(c(1.0,.4),3600),'shaft',.7),.24),(q+.26+wait,room(mix(drip(seed+2,'B4'),(.01,lp(c(.5,.3),2600),.35)),'shaft',.9),.52)); return fin(o,.30,.1,top=-13)
def plaque_drop(seed=0,k=0,wrong=False):
    """a wooden problem plaque falls into its cords: 'TOCK', the cords twang, it swings back and forth and creaks ('eek . uk . k'). k=0,1,2: F#, E, C#, the three-problems motif. wrong=True (number four): Bb, a semitone off, a duller board, it hits its neighbour"""
    r=rg('plq',seed+9*k+(100 if wrong else 0)); f=nf(('F#4','E4','C#4','Bb3')[3 if wrong else k%3])*(1+.004*r.normal()); o=buf(1.5); kn=lambda g,f_:mix(modes(.3,[f_*q for q in (1,1.94,2.756,4.3,6.1,9.4)],(1,.8,.7,.5,.4,.25),17,.02,.0004,r,.008),snap(r,.35,.003))*g
    put(o,0,kn(1,f)); put(o,.004,modes(.4,(f*3.01,f*3.03,f*6.05),(1,.8,.4),9,.004,.0004,r,.002),.16)                                                                              # board, then the cords
    for i,(q,g) in enumerate(((.21,.30),(.62,.20),(1.0,.11))): L=.15; u=np.linspace(0,1,int(L*SR)); y=pulses(r,150*(1.25+.5*np.sin(np.pi*u))*(1-.12*i),.03)*np.sin(np.pi*u); y=reson(hit(y,.0002),(620,1240,2050,3700),(8,9,8,6),(1,.9,.5,.3)); put(o,q,y/np.abs(y).max(),g)
    if wrong: put(o,.115,kn(.55,nf('B3'))); put(o,.24,kn(.25,nf('Bb3')))
    return fin(room(o,'street',.15),.28,top=-14)
def brush_tick(seed=0,k=0):
    """problem solved: an ink brush makes a tick, short stroke down, long stroke up ('sk-shhk'), and a small wood-and-bell note answers .175 s after the start. k=0,1,2: A, C#, E, each a step higher; k=3: high A, all done"""
    r=rg('btk',seed+7*k); o=buf(1.2)
    def b(L,g): n=len(T(L)); return grains(r,L,int(900*L),lambda u:u*L,900,7000,(.0008,.0025))[:n]*hump(L,.8)*g+bp(nz(r,L),600,3800)*hump(L,1.2)*flut(r,L,70,.6)*.22*g
    put(o,0,b(.055,.6)); put(o,.075,b(.12,.8)); put(o,.175,tick123(seed,k),.95); f=nf(('A5','C#6','E6','A6')[k%4]); put(o,.175,modes(.9,(f,f*2.01,f*3.0),(1,.3,.12),4.5,.0015,.0005,r,.001),.32); return fin(room(o,'room',.14),.28,top=-15)
def rain_crown(seed=0,note='E6'):
    """one single raindrop hits the emperor's crown: 'tnk', tiny tin ring and a wet dot"""
    r=rg('rcr',seed); f=nf(note)*(1+.01*r.normal()); return fin(room(mix(modes(.6,(f,f*1.53,f*2.31,f*4.6),(1,.55,.3,.3),8,.003,.00012,r,.004),bub(.0021,.1,1,7)*.5,snap(r,.4,.0012,2500)),'street',.2),.30,top=-14)
def umbrella_pop(seed=0):
    """oil-paper umbrella: bamboo catch 'k-k-k' and it snaps open at .115 s: 'FUMP', a tight drum skin, ribs rattle, one spring. The air is short (60 ms), so it is a pop and no whoosh"""
    r=rg('umb',seed); o=buf(.9)
    for i in range(3): put(o,.032*i,mix(modes(.05,(1175*(1+.06*i),2900),(1,.5),75,.02,.0002,r,.02),snap(r,.4,.0015)),.32+.06*i)
    z=.115; put(o,z,modes(.35,(172,274,395,560,905),(1,.9,.75,.5,.3),15,.02,.0011,r,.03),1.); put(o,z,bp(nz(r,.2),350,2600)*env(.2,.004,.020),1.0); put(o,z,bp(nz(r,.1),2500,10000)*env(.1,.002,.010),.45); put(o,z+.03,grains(r,.25,30,lambda u:.2*u**1.5,900,5200,(.001,.004)),.35); put(o,z+.02,wing_boing(seed+3,'C#4',.45,14,.6),.20); return fin(room(o,'street',.15),.28,top=-14)
def heap_slump(seed=0,d=1.5):
    """the burnt palace sags into the picture: 'krrk ... flump', charred beams knock, broken tiles clatter down, soot settles"""
    r=rg('hsl',seed); o=buf(d+.3,True); put(o,0,pan(raft_creak(seed+4,.35),.4),.3); put(o,.24,thud_heavy(seed+1),.75)
    for _ in range(9): q=.18+r.random()**1.2*(d-.55); put(o,q,pan(log_knock(seed+int(r.integers(90)),str(r.choice(['E3','F#3','A3','B2','C#3']))),r.uniform(.2,.8)),r.uniform(.2,.6)*(1-.4*q/d))
    for _ in range(26): q=.2+r.random()**1.1*(d-.35); f=r.uniform(620,1500); put(o,q,pan(mix(modes(.12,(f,f*2.71,f*5.1),(1,.6,.4),30,.012,.0002,r),snap(r,.3,.002)),r.uniform(.15,.85)),r.random()**1.5*.5*(1-.4*q/d))
    e=pts(d,[(0,0),(.12,.3),(.22,1),(.6,.4),(1,0)])
    for c in (0,1): o[:len(e),c]+=bp(pink(r,d,1),140,1400)*e*flut(r,d,13,.5)*.16+bp(nz(r,d),2500,9500)*e**1.4*flut(r,d,22,.7)*.05
    return fin(room(o,'street',.18),.26,.1,top=-14)
def palace_slide_syn(seed=0,pause=.30,d=1.5,n=15):
    """THE comic hit. One finger: 'tip'. Nothing for `pause` s. A tiny 'crk'. Then the whole old palace goes: a creak that bends down, beams, roof tiles running DOWN the scale faster and faster, rumble growing, and the landing 'WHUMMP' (hero boom + earth + last beams), one late tile: 'tink'.
    The landing is palace_land(pause,d) seconds after the start (1.59 s with the defaults)"""
    r=rg('psl',seed); L=palace_land(pause,d); o=buf(L+2.3,True); put(o,0,pan(mix(modes(.07,(392,820,1900),(1,.6,.35),55,.03,.0009,r,.02),snap(r,.2,.002)),.5),.34); put(o,pause,pan(mix(modes(.08,(520,1100,2300),(1,.8,.6),45,.02,.0002,r,.04),snap(r,.5,.002)),.5),.4)
    D=L-pause; u=np.linspace(0,1,len(T(D))); g=u**1.7; p=pts(D,[(0,120),(.3,95),(1,38)]); c=reson(hit(pulses(r,p,.08),.0003)*(.4+.6*u)*(1-u**6),(290,640,1150,1900,3300),(9,11,12,11,8),(.9,1,1,.7,.4)); put(o,pause+.02,pan(c/np.abs(c).max(),.45),.42)
    for a,b,co,w_ in ((45,170,1.3,.17),(170,900,1,.22),(900,3400,1,.12),(3400,11500,.7,.08)): put(o,pause,np.stack([(lambda y:y/y.std())(bp(pink(r,D,co),a,b))*w_*g*flut(r,D,14,.5) for _ in (0,1)],1))
    for i in range(n): q=pause+.16+(D-.2)*(1-(1-i/(n-1))**1.75)*.97; f=penta(n-1-i,4); y=mix(modes(.2,(f,f*2.71,f*5.1),(1,.6,.35),20,.010,.0002,r,.004),snap(r,.35,.0025)); put(o,q,pan(y,.25+.5*r.random()),.30+.25*i/n)                    # the roof tune, backwards
    for _ in range(12): q=r.random()**.6; put(o,pause+.12+q*(D-.15),pan(log_knock(seed+int(r.integers(90)),str(r.choice(['E3','C#3','A2','F#3']))),r.uniform(.15,.85)),.25+.45*q)
    put(o,L,hero_boom(seed+1,'A1',1.4),1.35); put(o,L,thud_heavy(seed+2),.8); put(o,L-.075,pan(slab_crack(seed+9,True),.5),.55); put(o,L+.07,(lambda h:(h[int(.2*SR):].T*np.minimum(1,np.arange(len(h)-int(.2*SR))/960)).T)(heap_slump(seed+5,.8)),.55); f=nf('A5'); put(o,L+1.25,pan(mix(modes(.5,(f,f*2.71,f*5.1),(1,.45,.2),11,.007,.0002,r,.003),snap(r,.3,.002)),.68),.34); return fin(room(o,'street',.14),.26,.15,top=-12,phone=-5)
def palace_slide(seed=0,pause=.30,d=1.5,n=15):
    """THE comic hit. One finger: 'tip'. Nothing for `pause` s. A tiny 'crk'. Then the whole old palace goes, RECORDED roof tiles and beams that come faster and faster, my xylophone roof running DOWN the scale under them, a tumbling wash that grows, and the landing 'WHUMMP' (hero boom + falling earth + recorded last pieces), one late tile: 'tink'.
    The landing is palace_land(pause,d) seconds after the start (1.59 s with the defaults)"""
    if smp('palace_slide') is None: return palace_slide_syn(seed,pause,d,n)
    r=rg('pslr',seed); L=palace_land(pause,d); o=buf(L+2.5,True); P=lambda a,l,st=0,**k:sm('palace_slide',a,a+l,st,.001,min(.12,l*.6),**k); H=((1.3185,.18),(1.886,.2),(2.134,.28),(2.466,.22),(2.753,.28),(6.163,.16),(6.418,.2),(6.879,.2),(6.664,.1),(1.523,.15),(6.332,.08))
    put(o,0,pan(mix(modes(.07,(392,820,1900),(1,.6,.35),55,.03,.0009,r,.02),snap(r,.2,.002)),.5),.24); put(o,0,P(1.523,.12,3),.22); put(o,pause,P(1.728,.12,1),.42); D=L-pause; u=np.linspace(0,1,len(T(D))); g=u**1.7
    p=pts(D,[(0,120),(.3,95),(1,38)]); c=reson(hit(pulses(r,p,.08),.0003)*(.4+.6*u)*(1-u**6),(290,640,1150,1900,3300),(9,11,12,11,8),(.9,1,1,.7,.4)); put(o,pause+.02,pan(c/np.abs(c).max(),.45),.26)
    w=even(sm('palace_slide',4.15,4.15+D*1.0,0,.02,.02),.7,.12); put(o,pause,w[:len(u)]*g[:len(w),None],.62); put(o,pause,np.stack([(lambda y:y/y.std())(bp(pink(r,D,1.3),45,190))*.15*g*flut(r,D,14,.5) for _ in (0,1)],1))
    k=n+4
    for i in range(k): q=pause+.10+(D-.14)*(1-(1-i/(k-1))**1.75)*.98; a,l=H[int(r.integers(len(H)))]; put(o,q,place(P(a,l,float(r.choice([-4,-2,0,2,3]))-3*i/k),r.uniform(.1,.9)),.34+.42*i/k)
    for i in range(n): q=pause+.16+(D-.2)*(1-(1-i/(n-1))**1.75)*.97; f=penta(n-1-i,4); put(o,q,pan(mix(modes(.2,(f,f*2.71,f*5.1),(1,.6,.35),20,.010,.0002,r,.004),snap(r,.2,.0025)),.25+.5*r.random()),.20+.13*i/n)      # the roof tune, backwards
    for _ in range(6): q=r.random()**.6; put(o,pause+.12+q*(D-.15),pan(log_knock(seed+int(r.integers(90)),str(r.choice(['E3','C#3','A2','F#3']))),r.uniform(.15,.85)),.18+.3*q)
    put(o,L,hero_boom(seed+1,'A1',1.4),1.3); put(o,L,thud_heavy(seed+2),.7); put(o,L,P(1.3185,.18,-6),.95); put(o,L+.018,P(6.163,.16,-4,flip=True),.6); put(o,L-.03,pan(slab_crack(seed+9,True),.5),.35)
    if smp('dam_burst') is not None: put(o,L,sm('dam_burst',5.80,7.1,1,.004,.7),.55)
    put(o,L+.10,sm('palace_slide',6.30,7.45,-1,.02,.5),.42); f=nf('A5'); put(o,L+1.25,pan(mix(modes(.5,(f,f*2.71,f*5.1),(1,.45,.2),11,.007,.0002,r,.003),snap(r,.3,.002)),.68),.30); put(o,L+1.25,place(P(6.879,.12,4),.68),.16); return fin(room(o,'street',.12),.26,.15,top=-12,phone=-5)
def palace_land(pause=.30,d=1.5): return pause+d*.86
def shovel_slam_syn(seed=0):
    """HERO 1, the first sound of the film: the blade bites the main street: 'TCHUNK' (steel edge, .25 s of cracking stone) on a deep 'BOOM' (45-60 Hz body, 1.2 s), the blade rings on, crumbs fall. Contact at 0"""
    r=rg('slam',seed); o=buf(1.9,True); put(o,0,hero_boom(seed+3,'A1',1.4),1.); t=T(.9); put(o,0,pan(sat(np.sin(W2*(47*t+16*.05*(1-np.exp(-t/.05))))*env(.9,.003,.26),1.5),.5),.75)
    put(o,0,pan(shovel_dig(seed+1),.42),.75); put(o,-.045,pan(slab_crack(seed+2,True),.58),.80); put(o,.006,pan(shovel_ring(seed+4),.40),.34); put(o,0,pan(snap(r,1,.004),.5),.8)
    for _ in range(26): q=.10+.95*r.random()**1.5; f=r.uniform(700,2600); put(o,q,pan(mix(modes(.05,(f,f*1.71),(1,.5),60,.02,.0002,r),snap(r,.2,.0015)),r.random()),.22*r.random()**1.4)
    return fin(room(o,'street',.16),.26,.15,cut=24,top=-11,phone=-6)
def shovel_slam(seed=0):
    """HERO 1, the first sound of the film: RECORDED blade into stone ('TCHUNK', two layers 3 semitones apart) on my deep 'BOOM' (45-60 Hz body, 1.2 s); the blade rings on, recorded crumbs fall. Contact at 0"""
    if smp('shovel_slam') is None: return shovel_slam_syn(seed)
    r=rg('slam',seed); q=(0,-1.5,1,-2.5)[seed%4]; o=buf(1.9,True); put(o,0,hero_boom(seed+3,'A1',1.4),.85); t=T(.9); put(o,0,pan(sat(np.sin(W2*(47*t+16*.05*(1-np.exp(-t/.05))))*env(.9,.003,.26),1.5),.5),.65)
    a=sm('shovel_slam',.0705,.62,q-1,.0008,.2,flip=bool(seed%2)); b=sm('shovel_slam',.0705,.30,q-5,.0008,.08,flip=not seed%2); put(o,0,a,1.); put(o,0,b,.55); put(o,0,sm('dig3',4.79,4.93,-2,.001,.05),.35); put(o,-.045,pan(slab_crack(seed+2,True),.58),.42); put(o,.004,pan(shovel_ring(seed+4),.40),.16); put(o,0,pan(snap(r,1,.0025),.5),.35)
    put(o,.24,sm('dig3',(1.87,3.25,3.965)[seed%3],(2.17,3.56,4.27)[seed%3],-3,.02,.15),.17); put(o,.50,sm('shovel_slam',.62,1.34,q,.02,.15),.15); put(o,.62,sm('palace_slide',3.10,3.80,2,.02,.2),.10); return fin(room(o,'street',.14),.26,.15,cut=24,top=-10.5,phone=-6)
def flood_hit_syn(seed=0,d=2.2):
    """HERO 2: a wall of water hits: 'WHUMM-PSHHH'. Deep slap at 0 (42-60 Hz), then white water with big bubbles inside, .3-1 s, drops rain down at the end"""
    r=rg('flood',seed); o=buf(d+.4,True); put(o,0,hero_boom(seed+7,'G1',1.3),.85); t=T(1.1); put(o,0,pan(sat(np.sin(W2*(43*t+22*.07*(1-np.exp(-t/.07))))*env(1.1,.006,.33),1.5),.5),.8); put(o,.0,splash_huge(seed+1),.95); u=np.linspace(0,1,len(T(d))); e=np.minimum(1,u*d/.05)*(1-u)**2.2
    for c in (0,1): put(o[:,c],0,(bp(pink(r,d,1),160,1500)*.16+bp(nz(r,d),1500,9500)*.075)*e*flut(r,d,18,.35)); put(o[:,c],.05,cloud(r,d-.3,90,lambda v:(d-.5)*v**1.4,.004,.022,1.4),.35)
    for _ in range(18): put(o,.7+(d-.9)*r.random(),pan(drip(seed+int(r.integers(99))),r.random()),.10*r.random()+.03)
    return fin(room(o,'street',.14),.26,.2,cut=24,top=-12,phone=-6)
def flood_hit(seed=0,d=2.2):
    """HERO 2: a wall of water hits: 'WHUMM-PSHHH'. RECORDED wave (its second slap .4 s later stays in), my deep slap at 0 (42-60 Hz), splash edge and big bubbles inside, drops rain down at the end"""
    if smp('wave_wall') is None: return flood_hit_syn(seed,d)
    r=rg('flood',seed); q=(0,-1.5,1)[seed%3]; o=buf(d+.4,True); w=sm('wave_wall',.138,.138+(d+.2)*2**(q/12),q,.0008,1.3,flip=bool(seed%2)); v=np.arange(len(w))/SR; w*=(.42+.58*np.exp(-v/.09)+.20*np.exp(-((v-.40)/.09)**2))[:,None]; put(o,0,w,1.); put(o,0,sm('shovel_slam',.0705,.24,-7,.0008,.08),.38); put(o,0,hero_boom(seed+7,'G1',1.3),.60); t=T(1.1); put(o,0,pan(sat(np.sin(W2*(43*t+22*.07*(1-np.exp(-t/.07))))*env(1.1,.006,.33),1.5),.5),.42); put(o,0,splash_huge(seed+1),.40); put(o,0,pan(snap(r,1,.003),.5),.30)
    for c in (0,1): put(o[:,c],.05,cloud(r,d-.3,90,lambda v:(d-.5)*v**1.4,.004,.022,1.4),.13)
    for _ in range(18): put(o,.7+(d-.9)*r.random(),pan(drip(seed+int(r.integers(99))),r.random()),.10*r.random()+.03)
    return fin(room(o,'street',.10),.26,.2,cut=24,top=-11.5,phone=-6)
def river_hit_syn(seed=0,d=2.8):
    """HERO 3: the dam gives way: 'CRACK-BOOOM', three planks fly, then the whole river, fuller and lower than flood_hit, it comes nearer for .5 s"""
    r=rg('river',seed); o=buf(d+.3,True); put(o,0,hero_boom(seed+5,'F#1',1.6),1.0); t=T(1.3); put(o,0,pan(sat(np.sin(W2*(41*t+26*.08*(1-np.exp(-t/.08))))*env(1.3,.005,.4),1.5),.5),.85); b=dam_burst(seed+1); b=b if b.ndim==2 else pan(b,.5); put(o,.02,b,.95)
    for q,g,p in ((0,.9,.3),(.07,.7,.75),(.19,.55,.5),(.34,.35,.15)): put(o,q,pan(log_knock(seed+int(q*100),('E3','C#3','A2','F#3')[int(q*10)%4]),p),g)
    put(o,-.045,pan(slab_crack(seed+9,True),.5),.45); return fin(room(o,'street',.12),.26,.25,cut=24,top=-13,phone=-6)
def river_hit(seed=0,d=2.8):
    """HERO 3: the dam gives way: RECORDED snap, then the whole river (burst + wave, 4 semitones lower than flood_hit), three planks fly, my boom and sub under it; it comes nearer for .5 s"""
    if smp('wave_wall') is None or smp('dam_burst') is None: return river_hit_syn(seed,d)
    r=rg('river',seed); f=bool(seed%2); o=buf(d+.3,True); put(o,0,hero_boom(seed+5,'F#1',1.6),.8); t=T(1.3); put(o,0,pan(sat(np.sin(W2*(41*t+26*.08*(1-np.exp(-t/.08))))*env(1.3,.005,.4),1.5),.5),.6)
    put(o,0,sm('dam_burst',2.2185,2.42,-2,.0008,.06),.95); put(o,.004,sm('dam_burst',5.80,8.6,-1,.006,1.2,flip=f),.85); put(o,.06,sm('wave_wall',.115,.115+d*.79,-4,.05,1.2,flip=not f),.70); put(o,0,splash_huge(seed+2),.35); put(o,.55,sm('dam_burst',8.60,10.2,1,.01,.5,flip=not f),.40)
    for q,g,p in ((0,.8,.3),(.07,.65,.75),(.19,.5,.5),(.34,.35,.15)): put(o,q,pan(log_knock(seed+int(q*100),('E3','C#3','A2','F#3')[int(q*10)%4]),p),g)
    for q,a,l,p in ((.05,6.17,.2,.75),(.16,1.68,.2,.35),(.31,5.352,.2,.12)): smp('rafts') is not None and put(o,q,place(sm('rafts',a,a+l,2),p),.45)
    put(o,-.045,pan(slab_crack(seed+9,True),.5),.30); return fin(room(o,'street',.10),.26,.25,cut=24,top=-12.5,phone=-6)
def rubble_pan(seed=0,d=.6,left=True):
    """broken paving slabs tumble past the lens from one side to the other: three hollow 'tok-dok-tak' and gravel. Only stones knocking, no air, no whoosh. left=True: left to right"""
    r=rg('rbp',seed); o=buf(d+.45,True); w_=lambda u:u if left else 1-u
    for i in range(4): u=(i+.3*r.random())/4; f=r.uniform(230,420)*(1+.25*i); put(o,u*d,pan(mix(modes(.2,[f*q for q in (1,1.73,2.6,3.9,6.3)],(1,.8,.6,.45,.3),24,.012,.0004,r,.03),snap(r,.45,.003)),w_(u)),1-.12*i)
    for _ in range(34): u=r.random(); f=r.uniform(600,2600); put(o,u*d,pan(modes(.05,(f,f*1.8),(1,.6),60,.02,.0002,r),np.clip(w_(u)+.12*r.normal(),0,1)),.35*r.random()**1.3)
    return fin(room(o,'street',.14),.28,.05,top=-13)
def lens_gulp(seed=0):
    """water swallows the lens: 'GLOOMP', everything goes dull in .15 s, one very big bubble and five small ones climb"""
    r=rg('lgu',seed); d=.75; u=np.linspace(0,1,len(T(d))); n=nz(r,d); o=buf(d+.35); a=bp(n,300,6000)*np.exp(-T(d)/.05)*.5+lp(bp(n,90,700),500)*np.exp(-T(d)/.22)*.8*np.minimum(1,T(d)/.01); put(o,0,a)
    t=T(.3); g=190+260*(1-np.exp(-t/.10)); put(o,.03,osc(g)*env(.3,.012,.07)+.3*osc(2.02*g)*env(.3,.01,.04),1.); [put(o,.17+.075*i*(1+.15*r.normal()),bub(.0095*.80**i,.2,1,6),.6-.07*i) for i in range(6)]; return fin(room(o,'hole',.18),.2,.05,top=-22,phone=-4)
def schlonk(seed=0,k=0):
    """one scoop of wet street: 'sch-LONK': blade in (short gravel), the mud holds on and lets go with a hollow pop on a note. k=0,1,2: A, F#, E going down with the hole; eight in a row make the digging rhythm. The pop comes .11 s after the start"""
    r=rg('schl',seed+11*k); f=nf(('A3','F#3','E3','C#3')[k%4])*(1+.012*r.normal()); z=.11; o=buf(.75); g=grains(r,.12,95,lambda u:.10*u,700,5200,(.0012,.004)); put(o,0,g/np.abs(g).max(),.50); put(o,0,bp(nz(r,.1),400,4800)*hump(.1,1.2),.16); t=T(.26); gl=f*(.72+.55*(1-np.exp(-t/.022))); put(o,z,osc(gl)*env(.26,.002,.055)+.45*osc(2.01*gl)*env(.26,.002,.03)+.25*osc(3.1*gl)*env(.26,.001,.018),1.)
    put(o,z,modes(.3,(f*2,f*3.4,f*5.7,f*9.1),(.55,.45,.35,.25),17,.012,.0004,r,.01),.7); put(o,z,snap(r,.55,.003)); put(o,z+.03,cloud(r,.14,9,lambda u:.10*u,.0025,.008,1.3),.35); put(o,z,thud_light(seed),.35); return fin(room(o,'hole',.16),.28,top=-13,phone=-4)
def mud_suck(seed=0):
    """something is pulled out of mud: 'schlllup-POK', the pitch climbs while the hole closes"""
    r=rg('msk',seed); d=.34; e=pts(d,[(0,0),(.2,.6),(.9,1),(1,0)],.03); f=pts(d,[(0,190),(.6,310),(1,720)]); p=.45+.55*np.maximum(0,osc(pts(d,[(0,26),(1,58)]))); x=(swn(r,f,140)*.8+swn(r,f*2.7,320)*.5+bp(nz(r,d),900,6000)*.14)*e*p; return fin(room(mix(x/np.abs(x).max()*.6,(d-.01,cork(seed+3,'E4',False),1.),(d,cloud(r,.2,10,lambda u:.15*u,.002,.007),.35)),'hole',.15),.28,top=-16)
def door_creak(seed=0,d=1.0):
    """the tea-house door swings open onto nothing: 'iiirrr-eeeEEK', slow then fast, stops dead, and .25 s later the latch swings alone: 'tik'"""
    r=rg('dcr',seed); f=pts(d,[(0,46),(.35,70),(.6,64),(.85,150),(1,240)])*(1+.05*r.normal()); e=pts(d,[(0,0),(.08,.7),(.55,.55),(.9,1),(1,.9)],.03); y=hit(pulses(r,f,.05)*e,.00022); x=reson(y,(470,1130,1720,2600,4300),(12,16,16,13,8),(.9,1,.9,.55,.4)); x/=np.abs(x).max(); x[-160:]*=np.linspace(1,0,160); return fin(room(mix(x,(d,log_knock(seed+1,'B2'),.35),(d+.25,modes(.25,(1480,2960,5100),(1,.5,.35),16,.004,.0002,r),.16)),'hole',.22),.28,.04,top=-14)
def dungeon_clank(seed=0):
    """somebody guesses 'a dungeon': iron door 'KLANNG', chain links rattle down, big stone echo"""
    r=rg('dng',seed); f=196*(1+.02*r.normal()); o=buf(1.5); put(o,0,mix(modes(1.0,[f*q for q in (1,1.47,2.09,2.56,3.39,4.08,5.9,8.2,11.5)],(.8,.9,1,.7,.6,.5,.45,.35,.3),4.5,.0024,.0003,r,.01),snap(r,.6,.004)))
    for i in range(9): q=.16+.55*(i/9)**.8+.02*r.random(); g=r.uniform(1100,1900); put(o,q,mix(modes(.12,(g,g*1.6,g*2.9,g*4.6),(1,.7,.5,.4),30,.006,.00015,r),snap(r,.3,.0015)),.26*(1-.07*i))
    return fin(room(o,'hall',.42),.27,.08,top=-13)
def hook_tok(seed=0):
    """the girl's hook lands on dry mud: 'tok', then the line falls, 'tk'"""
    r=rg('hkt',seed); f=430*(1+.05*r.normal()); return fin(room(mix(modes(.12,(f,f*1.9,f*3.3,f*6.2),(1,.7,.5,.3),45,.02,.0004,r),snap(r,.45,.002),(.075,modes(.05,(1650,3100),(1,.5),75,.02,.0002,r),.22),(.01,grains(r,.08,12,lambda u:.06*u,900,4500),.2)),'hole',.24),.28,top=-13)
def slurp(seed=0,d=.55):
    """one long noodle goes in: 'ssslllLLURP-p', wet lips, the pitch climbs, ends with a small smack"""
    r=rg('slu',seed); f=pts(d,[(0,520),(.5,900),(.85,1500),(1,2050)]); e=pts(d,[(0,0),(.12,.7),(.85,1),(1,0)],.03); fl=.35+.65*np.maximum(0,osc(pts(d,[(0,24),(1,46)])))**.7; x=(swn(r,f,260)*.8+swn(r,f*.45,120)*.55+bp(nz(r,d),1800,9000)*.13)*e*fl; x=x/np.abs(x).max()+.0; return fin(room(mix(x*.8,(d+.01,guess_pop(seed+2,3),.7),(d*.2,cloud(r,d*.7,26,lambda u:d*.6*u,.0011,.003),.25)),'room',.12),.28,top=-14)
def log_tune(seed=0,k=0):
    """the floating forest is a xylophone: log number k sounds on the k-th step of the scale (A3 B C# E F# A4 ...), rosewood 'bonk' with water under it"""
    r=rg('ltu',seed+5*k); f=penta(k,3)*(1+.003*r.normal()); return fin(room(mix(modes(.7,(f,f*3.93,f*9.2,f*2.02),(1,.55,.22,.18),7.5,.010,.0005,r,.003),modes(.1,(f*1.48,f*2.7),(.5,.4),40,.02,.0004,r)*.6,snap(r,.32,.0025),(.03,bub(.008,.15,1,6),.18)),'street',.18),.28,.03,top=-15)
def foot_tok(seed=0,n=2,dt=.24):
    """the emperor stamps twice on the new ground: 'tok tok', dead solid, wood on stone, no hollow under it: the proof"""
    r=rg('ftk',seed); o=buf(n*dt+.4)
    for i in range(n): put(o,i*dt,mix(modes(.16,(155,310,620,1180,2350,4700),(.9,1,.8,.6,.4,.25),38,.014,.0005,r,.01),snap(r,.45,.003)),.85+.15*i)
    return fin(room(o,'street',.12),.28,top=-12,phone=-4)
def plank_pull(seed=0,d=.75):
    """he pulls the last plank out of the dam as if he opened a door for a guest: wet wood slides 'eeeerrk' upwards, 'pok' it is out (at d), a polite latch 'k-tk'"""
    r=rg('plk',seed); f=pts(d,[(0,64),(.5,118),(.85,205),(1,235)])*(1+.04*r.normal()); e=pts(d,[(0,0),(.1,.6),(.8,1),(1,.85)])*flut(r,d,8,.25); y=hit(pulses(r,f,.03)*e,.0003); x=reson(y,(360,780,1350,2250,4600),(8,10,10,9,6),(.9,1,1,.6,.45)); x=x/np.abs(x).max(); x[-200:]*=np.linspace(1,0,200)
    return fin(room(mix(x*.55,bp(nz(r,d),500,3000)*e*.045,(d,cork(seed+1,'E4',False),.95),(d,log_knock(seed+2,'E3'),.5),(d+.17,beam_click(seed+3,'A4'),.33)),'street',.16),.27,.03,top=-15)
def trickle(seed=0,d=1.3,grow=False):
    """the river sends a polite scout: thin clear 'tititi-blip', single drops you could count. grow=True: it gets fuller towards the end, ready for the burst"""
    r=rg('tri',seed); w=(lambda u:d*u**.55) if grow else (lambda u:d*u); o=cloud(r,d,int((120 if grow else 62)*d),w,.0011,.0065 if grow else .0042,1.3); e=(pts(d,[(0,.35),(.6,.6),(1,1)]) if grow else pts(d,[(0,.8),(1,.9)])); n=len(e); o[:n]*=e; o[:n]+=bp(nz(r,d),1500,8500)*flut(r,d,26,.8)*e**2*.045; return fin(room(np.stack([o,np.roll(o,37)],1),'hole',.16),.28,.08,top=-19)
def set_down(seed=0,bell=True,light=False):
    """the river puts the stall down like a bus at its stop: water sighs 'pshh', wood settles 'dunk-tk' softly at .24 s, small bell 'ding-ding'. light=True for the barber's chair: smaller, one higher bell"""
    r=rg('sdn',seed); o=buf(1.6,True); L=.42; e=pts(L,[(0,0),(.12,1),(.4,.6),(1,0)])
    for c in (0,1): put(o[:,c],0,bp(nz(r,L),700,3800)*e*.16+bp(nz(r,L),3800,10500)*e*.13*flut(r,L,50,.4)); put(o[:,c],.05,cloud(r,.5,26,lambda u:.45*u,.0014,.008,1.4),.42)
    f=nf('A3' if light else 'E3'); y=mix(modes(.35,[f*q for q in (1,2.02,2.756,4.3,7)],(1,.8,.7,.4,.25),16,.022,.0013,r,.02),(.075,modes(.2,[f*1.5*q for q in (1,2.02,2.9,5)],(1,.7,.5,.3),24,.022,.0006,r,.02),.4)); put(o,.24,pan(y,.45),.95); put(o,.24,pan(thud_light(seed),.5),.35)
    if bell:
        for i in range(1 if light else 2): b=nf('E6' if light else 'C#6'); put(o,.52+.17*i,pan(mix(modes(.8,(b,b*1.003,b*2.4,b*4.1),(1,.7,.35,.22),5.5,.0012,.0002,r,.001),snap(r,.25,.002)),.6),.42-.08*i)
    return fin(room(o,'street',.15),.28,.06,top=-14)
def fish_blub(seed=0,flap=True):
    """a live fish looks out of the soup: 'blub ... blub?', the second one ends higher; then the tail slaps the broth once, 'plit'"""
    r=rg('fis',seed); o=buf(1.0); t=T(.2); b=lambda f0,f1:osc((f0+(f1-f0)*(1-np.exp(-t/.045))))*env(.2,.005,.036)+.3*osc(2*(f0+(f1-f0)*(1-np.exp(-t/.045))))*env(.2,.004,.02)
    c=1+.05*r.normal(); put(o,0,b(300*c,470*c)); put(o,r.uniform(.22,.27),b(340*c,820*c),.9); [put(o,q,bub(r.uniform(.002,.0035),.15,1,7),.25) for q in (.06,.30,.34)]
    if flap: put(o,.52,mix(bp(nz(r,.06),700,6500)*env(.06,.0006,.008),cloud(r,.2,14,lambda u:.15*u,.0011,.003,1.4)*.6),.7)
    return fin(room(o,'room',.16),.28,top=-19)
def float_twitch(seed=0):
    """the girl's float in the dry mud moves by itself: 'plip', one small round dot, twice as quick as a drip, and a hair of fishing line"""
    r=rg('flo',seed); f=nf('E5')*(1+.02*r.normal()); return fin(room(mix(bub(3/f,.28,1,7),(.052,bub(3/f/1.26,.2,1,7),.45),snap(r,.10,.001),(.02,modes(.35,(1760,1767),(1,.8),12,.002,.0002,r,.001),.07)),'room',.14),.3)
def heads_turn(seed=0,n=7,d=.42):
    """all heads turn to us: a run of tiny wooden ticks from both sides that ends together: 'tk-k-tk-k-TK' (last one at d)"""
    r=rg('hea',seed); o=buf(d+.3,True)
    for i in range(n): la=i==n-1; q=d*(1-(1-i/(n-1))**1.5); f=(1047 if la else r.uniform(780,1300)); y=mix(modes(.07,(f,f*1.9,f*3.6),(1,.5,.35),60,.025,.0002,r,.02),snap(r,.3,.0015)); put(o,q,pan(y,.5 if la else (.12+.76*(i/n) if i%2 else .88-.76*(i/n))),1 if la else r.uniform(.3,.55))
    return fin(room(o,'street',.12),.30,top=-13)
def door_knock(seed=0,n=2,dt=.19):
    """the tea man knocks on his own door in the palace wall: 'tok-tok', a real hollow door, polite"""
    r=rg('dkn',seed); o=buf(n*dt+.5); f=nf('F#3')*(1+.02*r.normal())
    for i in range(n): put(o,i*dt*(1+.03*r.normal()),mix(modes(.3,[f*q for q in (1,1.62,2.41,3.7,5.6,8.8)],(.8,1,.8,.6,.4,.3),20,.018,.0006,r,.01),bp(nz(r,.05),500,3000)*env(.05,.0006,.005)*.4,snap(r,.25,.003)),.85+.15*(i==n-1))
    return fin(room(o,'room',.2),top=-16)
def pat_earth(seed=0,n=3,dt=.16):
    """the shovel pats the ground flat round the buffalo: 'pat pat pat', satisfied"""
    r=rg('pat',seed); o=buf(n*dt+.35)
    for i in range(n): put(o,i*dt*(1+.02*r.normal()),mix(thud_light(seed+i),modes(.2,(330,790,1470,3100),(1,.7,.5,.35),38,.018,.0005,r,.04)*.45),.75+.25*(i==n-1))
    return fin(o,top=-15)
def raft_loop_syn(seed=0,d=5.0):
    """the forest floats by: slow deep log knocks, rope creaks, water along the bark. Seamless loop, stereo"""
    r=rg('rfl',seed); D=d+.6; o=np.stack([bp(pink(r,D,1),140,900)*.075*flut(r,D,1.5,.4)+bp(nz(r,D),1400,8500)*.011*flut(r,D,3,.6) for _ in (0,1)],1); q=.1
    while q<d-.8: put(o,q,logs_bump(seed+int(r.integers(99)),False),r.uniform(.25,.7)); q+=r.uniform(.35,.8)
    q=.4
    while q<d-1.2: put(o,q,pan(raft_creak(seed+int(r.integers(99)),r.uniform(.6,.95)),r.uniform(.25,.75)),r.uniform(.16,.3)); q+=r.uniform(1.1,1.9)
    q=cloud(r,d-.3,int(26*d),lambda u:(d-.4)*u,.0014,.009,1.4)
    for c in (0,1): put(o[:,c],0,np.roll(q,c*271),.22)
    x=loopit(hp(o,45),d,.5); return x/np.abs(x).max()*.95
def raft_loop(seed=0,d=5.0):
    """the forest floats by: RECORDED rafts (knocks, ropes, water along the bark), louder knocks squeezed, my slow creaks between. Seamless loop, stereo"""
    if smp('rafts') is None: return raft_loop_syn(seed,d)
    r=rg('rfl',seed); D=d+.6; a=(2.45,11.35,7.2)[seed%3]; a=min(a,19.6-D); x=even(sm('rafts',a,a+D,0,.01,.01,flip=bool(seed%2)),.35,.08); q=.5
    while q<d-1.2: put(x,q,pan(raft_creak(seed+int(r.integers(99)),r.uniform(.6,.95)),r.uniform(.25,.75)),r.uniform(.08,.16)); q+=r.uniform(1.4,2.2)
    x=loopit(hp(np.tanh(1.6*x),45),d,.5); return x/np.abs(x).max()*.95
def gulp(seed=0):
    """somebody swallows: 'glp'"""
    r=rg('gul',seed); L=.15; u=np.linspace(0,1,int(L*SR)); f=np.interp(u,[0,.35,1],[430,170,290])*(1+.04*r.normal()); return fin(room(mix(osc(f)*np.sin(np.pi*u)**.7,.35*osc(2.1*f)*np.sin(np.pi*u)**1.2,(.075,snap(r,.14,.002)),(.08,bub(.0055,.2,1,6),.35)),'room',.12),top=-22)
# ================================================================== SMALL SIGNS
def guess_pop(seed=0,k=0):
    """a guess appears: soft round 'pop' from a mouth; k=0,1,2... climbs the scale"""
    r=rg('pop',seed+17*k); f=penta(k,4)*(1+.03*r.normal()); t=T(.15); g=f*(r.uniform(.6,.85)+r.uniform(.35,.65)*(1-np.exp(-t/r.uniform(.014,.034)))); return fin(room(mix(osc(g)*env(.15,.0016,r.uniform(.016,.034)),r.uniform(.15,.45)*osc(2*g)*env(.15,.001,.012),bp(nz(r,.02),600,6000)*env(.02,.0005,.003)*r.uniform(.2,.5)),'room',.16),top=-22)
def tick123(seed=0,k=0):
    """counting 'one, two, three': wood tick with a small bell inside; k=0,1,2 = A, C#, E, the third one rings longer"""
    r=rg('t123',seed+7*k); f=nf(('A4','C#5','E5','A5')[k%4]); return fin(room(mix(modes(.12,(f,f*2.7,f*5.3),(1,.6,.35),r.uniform(32,44),.022,.0002,r,.006),modes(.5+.3*(k>1),(f*2,f*4.02,f*6.4),(1,.3,.15),(9 if k<2 else 4.5),.003,.0002,r,.002)*.36,modes(.08,(260,),(1,),50,.03,.001,r)*.35,snap(r,.4,.0025)),'room',.18),.28,top=-13)
def wrong_honk(seed=0,n=2):
    """wrong guess: rubber-ball horn, 'honk-hoonk', second one lower and tired"""
    r=rg('honk',seed); o=buf(.8); c=1+.02*r.normal(); g_=r.uniform(.155,.185)
    for i in range(n): L=(.13,r.uniform(.27,.34))[min(i,1)]; f=nf('A3')*c*(1,.841)[min(i,1)]*pts(L,[(0,.93),(.2,1.04),(1,.9)]); s=glot(np.cumsum(f)/SR,.7); y=reson(s,(520,1120,1950,3300),(3,5,5,4),(.9,1,.5,.3)); put(o,i*g_,y/np.abs(y).max()*pts(L,[(0,0),(.08,1),(.7,.85),(1,0)],.05))
    return fin(room(o,'room',.16),.26,.03,top=-18,phone=-3)
# ================================================================== MUSICAL HITS
def hero_boom(seed=0,note='A1',d=1.5):
    """the big one: felt transient, drum skin that drops from 110 to 55 Hz, saturated so that 110-330 Hz carries it on a phone, a push of air, hall tail"""
    r=rg('boom',seed); f=nf(note)*(1+.02*r.normal()); t=T(d); s=np.sin(W2*(f*t+f*r.uniform(1.3,1.7)*.05*(1-np.exp(-t/.05))))*env(d,.002,r.uniform(.24,.31)); s=sat(s,5)*.62; sk=modes(d,(f*2,f*2.98,f*4.2,f*5.9,f*8.1,f*11.4),(1,1.05,1,.85,.6,.4),7,.014,.0014,r,.02); air=bp(nz(r,d),190,1500)*env(d,.003,.075); tr=bp(nz(r,.05),900,11000)*env(.05,.0005,.007); tail=bp(nz(r,d),1500,9000)*env(d,.01,.16)*flut(r,d,24,.4)*.10; return fin(room(mix(s,sk*.95,air*1.15,tr*.9,tail),'hall',.30,True),.2,.15,top=-12,phone=-5.5)
def gong(seed=0,hard=False,note='A3',d=2.8):
    """soft: warm 'dooong' of a big temple gong, swells for 60 ms. hard: opera gong, 'DANGgg', the top blooms after the stroke and the pitch sinks a semitone"""
    r=rg('gong',seed+(50 if hard else 0)); f=nf(note)*(1 if hard else .5); t=T(d); o=np.zeros((len(t),2)); gl=1+(.055*np.exp(-t/.22) if hard else 0*t); R_=(1,1.006,1.48,1.99,2.53,2.98,3.55,4.21,4.9,5.7,6.6,7.7,9.1,10.8,13.2,16.1,19.7,24.3,29.8)
    for i,q in enumerate(R_):
        fi=f*q*(1+.006*r.normal())
        if not hard and i>13: break
        a=q**(-.42 if hard else -.8)*(1+.25*r.normal())*(.62 if i<2 and not hard else 1); b=.004+(.02+.03*min(1,(q-1)/3) if hard else .045); dm=(1.5+.42*min(q,10)) if hard else (1.0+.6*q); y=a*np.sin(W2*np.cumsum(fi*gl)/SR+r.uniform(0,6))*(1-np.exp(-t/b))*np.exp(-t*dm)*(1+.12*np.sin(W2*r.uniform(1.5,5)*t+i)); o+=pan(y,.5+.22*np.sin(i*2.1))
    k=mix(modes(.2,(f,f*2.3,f*3.9,f*7),(1,.7,.5,.3),30,.02,.0008 if hard else .003,r,.02),snap(r,.5 if hard else .12,.006,900)); return fin(room(mix(o,pan(k,.5)*(.9 if hard else .5)),'hall',.2),.26,.35,top=-13 if hard else None,phone=-5.5)
def gong_soft(seed=0,**k): return gong(seed,False,**k)
def gong_hard(seed=0,**k): return gong(seed,True,**k)
def sub_drop(seed=0,d=1.1,hi=132,lo=36):
    """the floor goes away: a bass tone slides down two octaves; its overtones make it readable on a phone"""
    r=rg('sub',seed); u=np.linspace(0,1,int(d*SR)); f=hi*(lo/hi)**(u**r.uniform(.7,.95))*(1+.03*r.normal()); s=osc(f); y=.55*s+.5*np.tanh(4*s)+.42*osc(2*f,.4)+.38*osc(3*f)+.30*osc(5*f,1)+.2*osc(7*f,2); return fin(room(y*np.minimum(1,u*d/.012)*(1-u)**1.1,'room',.06),.2,.1,phone=-8)
def opera_block(seed=0,n=2,dt=.085,note='A5'):
    """Peking-opera clapper: hard little 'da-da', dry"""
    r=rg('opb',seed); f=nf(note); o=buf(n*dt+.15)
    for i in range(n): put(o,i*dt*(1+.02*r.normal()),mix(modes(.09,(f,f*1.71,f*2.9,f*.5,f*5.2),(1,.65,.4,.25,.35),65,.028,.00016,r,.008),snap(r,.55,.002)),.7+.3*(i==n-1))
    return fin(room(o,'street',.14),.28,top=-11)
def opera_cymbal(seed=0,open_=False):
    """small hand cymbals: 'tsai!', choked after .2 s by the hands, or open"""
    r=rg('opc',seed); d=1.1 if open_ else .42; t=T(d); o=np.zeros((len(t),2))
    for i in range(64): f=np.exp(r.uniform(np.log(760),np.log(12500))); a=(.55 if f<1900 else .34 if f<5000 else .75)*r.uniform(.4,1); o+=pan(a*np.sin(W2*f*t+r.uniform(0,6))*np.exp(-t*((3+.0006*f) if open_ else (7+.0009*f))),r.uniform(.3,.7))
    o+=pan(bp(nz(r,d),5200,12500)*env(d,.0008,.07)*2.4,.5); g=1-np.exp(-t/.0012); g*=1 if open_ else 1/(1+np.exp((t-.21)/.018)); return fin(room((o.T*g).T,'street',.12),.26,.05)
def small_gong(seed=0,note='E5',d=.9):
    """xiaoluo, the small opera gong: 'tai~', the pitch bends UP after the stroke, that is its joke"""
    r=rg('xlo',seed); f=nf(note)*(1+.008*r.normal()); t=T(d); gl=1+r.uniform(.10,.13)*(1-np.exp(-t/r.uniform(.08,.10))); o=sum(a*(1+.2*r.normal())*np.sin(W2*np.cumsum(f*q*.93*gl)/SR+i)*np.exp(-t*(4.2+1.1*i)) for i,(q,a) in enumerate(((1,.9),(1.51,.6),(2.03,.62),(2.62,.38),(3.4,.28),(5.1,.24),(6.8,.24),(9.4,.2),(12.1,.16)))); return fin(room(mix(o*(1-np.exp(-t/.0015)),modes(.05,(480,1300,3100),(1,.6,.5),90,.03,.0003,r)*.5,snap(r,.35,.003)),'street',.16),.26,.05,top=-14)
def opera_pattern(seed=0,q=.5):
    """entrance of the minister in five strokes on the beat (q = seconds per beat): da-da | CANG - tsai - CANG . tai~"""
    b=opera_block(seed,2,q/4); g=lambda s:gong(seed+s,True,'A3',1.3); return fin(mix(b*.75,(q/2,g(1),.9),(q,opera_cymbal(seed),.55),(q*1.5,g(2),1.),(q*2,opera_cymbal(seed+1),.45),(q*2.5,small_gong(seed),.7)),.26,.2)

KIT=dict(DIG=('shovel_slam','schlonk','mud_suck','rubble_pan','shovel_dig','shovel_ring','thud_light','thud_heavy','slab_crack','slab_land','cart_loop','ground_collapse','pat_earth','heap_slump','palace_slide'),
 WATER=('flood_hit','river_hit','lens_gulp','drip','plop','splash_small','splash_big','splash_huge','wave_roar','lapping_loop','gurgle','bubbles','plank_pull','trickle','dam_crack','dam_burst','set_down','fish_blub','float_twitch','rain_crown'),
 WOOD=('log_knock','log_tune','door_creak','foot_tok','logs_bump','raft_creak','raft_loop','hammer_tap','column_thump','beam_click','roof_tiles','finish_chime','plaque_drop','door_knock','heads_turn'),
 PEOPLE=('crowd_gasp','laugh_small','laugh_big','laugh_stop','crowd_grumble','crowd_scream','crowd_push','crowd_cheer','market_loop','hm','steam','gulp'),
 ANIMALS=('moo:calm','moo:ask','moo:bliss','moo:huff','chew','snort_water','ear_flick','egret_squawk','bird_ask','wing_flap'),
 COMEDY=('dungeon_clank','hook_tok','slurp','wing_boing','wing_slap','beads','ladle_pot','chopstick_tick','pour_hole','snip','razor','reel','cork','slide_down','slide_up','wobble_board','stretch','tada','coin_hole','umbrella_pop'),
 SIGNS=('guess_pop','tick123','brush_tick','wrong_honk'),
 HITS=('hero_boom','gong_soft','gong_hard','sub_drop','opera_block','opera_cymbal','small_gong','opera_pattern'))
def make(name,seed=0,**k):
    """make('moo:ask',2) or make('plop',1)"""
    n,_,m=name.partition(':'); return globals()[n](seed,**(dict(mood=m) if m else {}),**k)
