import json
"""score.py — the layer every film's audio.py imports: class-levelled effects, tempo-locked music, one writer.  Version for film 5 (louder effects, wider, silence before the big hits).
Levels are dB against the speaking voice (RMS of the loud 40 ms windows), targets measured on mirror / jar / rail (notes/ref/GAP.md, section D):
hero 0 to +1, FOUR or FIVE per film, each after .35 s of near silence · story -5 to -6 · light and tick -10 to -11 · bed -14. CLS is 1 dB lower than that because the loudest 40 ms of a
sound lie about 1 dB over its loud part; checked with tools/meter5.py on the first draft of film 5: median peak -9, top quarter -6, max 0. About 1.5 effects per second, a third of them clearly left or right."""
from alib import *
import alib
from scipy.signal import lfilter
CLS=dict(hero=-.5,story=-6.5,wash=-10,tick=-11.5,light=-11.5,bed=-14.5,air=-21); REF=10**(-20/20) # voice RMS inside sfx.wav; mix.py lines the two up
FX=np.zeros((N,2)); BD=np.zeros((N,2)); MX=np.zeros((N,2)); LOG=[]; HUSH=[]; HER=[]                      # effects, beds (loops), extra synthesised music, list of effects, silences
WIDE=.85                                                                                        # pan as given is used almost fully (last film: .55)
def loud(x,top=False):
    x=np.asarray(x,float); p=(x**2) if x.ndim==1 else (x**2).mean(1); k=int(.04*SR)
    if len(p)<k: p=np.pad(p,(0,k-len(p)))
    e=np.sqrt(p[:len(p)//k*k].reshape(-1,k).mean(1)); return max(1e-9,e.max() if top else np.sqrt((e[e>.5*e.max()]**2).mean()))   # hero hits are set by their loudest 40 ms, everything else by its loud part
def fx(f,x,cls='light',pan=.5,db=0,hush=None,at=0):
    """fx(frame, sound, class, pan 0-1, extra dB): the loud part of the sound lands exactly at its class level. Mono or stereo sound (stereo: pan is a balance). at = seconds inside the sound that must sit on the frame
    (contact, landing). hush = frames of near silence before it for music, beds and the tails of other effects (default 11 for a hero hit, else 0; use 0 for a hero that has its own run-up, like palace_slide)"""
    x=np.asarray(x,float); g=REF*10**((CLS[cls]+db)/20)/loud(x,cls=='hero'); k=int((f/30-at)*SR); pan=.5+(pan-.5)*WIDE; a,b=np.cos(pan*np.pi/2)*1.414,np.sin(pan*np.pi/2)*1.414
    if k<0: x=x[-k:]; k=0
    e=min(N,k+len(x))
    if e<=k: return
    y=x[:e-k]*g; y=np.stack([y,y],1) if y.ndim==1 else y; O=BD if cls in ('bed','air') else FX; O[k:e]+=y*[a,b]; LOG.append((round(f),cls,pan)); h=(11 if cls=='hero' else 0) if hush is None else hush
    if cls=='hero': HER.append(f)
    if h: HUSH.append((f-h,f,'hero' if cls=='hero' else 'soft'))
def bed(f0,f1,make,cls='air',fade=9,pan=.5,db=0):
    d=(f1-f0)/30; x=np.asarray(make(d+.02),float)[:int(d*SR)]; n=min(len(x)//2,int(fade/30*SR)); x=(x.T*np.minimum(1,np.minimum(np.arange(len(x)),np.arange(len(x))[::-1])/n)).T; fx(f0,x,cls,pan,db)
def dip(x,t,db=-7,r=.15):
    """the rest of a long hit gets out of the way of the next word: from second t on db quieter"""
    u=np.arange(len(x))/SR; return (x.T*10**(db*np.clip((u-t)/r,0,1)/20)).T
def tile(x,d):
    """repeat a seamless loop to d seconds: bed(f0,f1,lambda d:tile(X.lapping_loop(1),d),'bed')"""
    n=int(d*SR)+1; return np.concatenate([x]*(n//len(x)+1))[:n]
def shelf_(x,f,g,hi=True):
    A=10**(g/40); w_=2*np.pi*f/SR; c=np.cos(w_); s=2*A**.5*np.sin(w_)/2*2**.5; k=1 if hi else -1
    b=np.array([A*((A+1)+k*(A-1)*c+s),-2*k*A*((A-1)+k*(A+1)*c),A*((A+1)+k*(A-1)*c-s)]); a=np.array([(A+1)-k*(A-1)*c+s,2*k*((A-1)-k*(A+1)*c),(A+1)-k*(A-1)*c-s]); return lfilter(b/a[0],a/a[0],x,axis=0)
def peq_(x,f,g,q=.8): A=10**(g/40); w_=2*np.pi*f/SR; al=np.sin(w_)/(2*q); c=np.cos(w_); return lfilter(np.array([1+al*A,-2*c,1-al*A])/(1+al/A),np.array([1+al/A,-2*c,1-al/A])/(1+al/A),x,axis=0)
# --- extra sounds -------------------------------------------------------------------------------------------
def lp(x,f): return sosfilt(butter(2,f,'low',fs=SR,output='sos'),x)
def mixed(*xs):
    o=np.zeros(max(len(x) for x in xs)); 
    for x in xs: o[:len(x)]+=x
    return o
# --- write --------------------------------------------------------------------------------------------------
def wrf(p,x):
    from scipy.io import wavfile; wavfile.write(p,SR,x[:int(DUR*SR)].astype(np.float32))
def gates(spans,r0=.05,r1=.02):
    """gain curve from [(frame0,frame1,dB)]: down in r0 s, up in r1 s"""
    g=np.zeros(N)
    for a,b,d in spans:
        a,b=max(0,int(a/30*SR)),min(N,int(b/30*SR)); y=np.zeros(N); y[a:b]=d; ra,rb=int(r0*SR),int(r1*SR); i=max(0,a-ra); y[i:a]=np.linspace(0,d,a-i); e=min(N,b+rb); y[b:e]=np.linspace(d,0,e-b); g=np.minimum(g,y)
    return 10**(g/20)[:,None]
def finish(under=None,mute=(),ride=()):
    """under=(f0,f1): music goes under water there. mute=[(f0,f1)]: stop bars, the band is silent. ride=[(f0,f1,dB)]: whole mix up or down by up to 1.5 dB.
    Hero hits by themselves: .35 s before the frame music -26 dB and beds -20 dB, for .5 s after it music -4 dB."""
    json.dump([list(q) for q in ride],open('work/ride.json','w')); her=sorted(HER); json.dump(her,open('work/hits.json','w'))
    m=verb(render(E,DR),.20) if E or DR else np.zeros((N,2)); m=m/max(1e-9,np.abs(m).max()); m=m+verb(MX,.16)
    if under:   # list of (f0,f1): the band is heard through the water
        w_=np.zeros(len(m)); r=int(.35*SR)
        for a,b in ([under] if isinstance(under[0],(int,float)) else under):
            a,b=int(a/30*SR),min(int(b/30*SR),len(m)); w_[a:b]=1; w_[a:a+r]=np.linspace(0,1,r)[:max(0,len(m)-a)]; q=min(r,b-a); w_[b-q:b]=np.minimum(w_[b-q:b],np.linspace(1,0,q))
        w_*=.78; d=np.stack([lp(m[:,c],760) for c in (0,1)],1)*1.45; m=m*(1-w_[:,None])+d*w_[:,None]
    m*=gates([(a,b,-80) for a,b in mute],.05,.012)*gates([(a,b,-26) for a,b,k in HUSH],.07,.004)*gates([(b,b+15,-4) for b in her],.01,.35)
    s=FX*gates([(a,b-.4,-14) for a,b,k in HUSH if k=='hero'],.05,.004)+BD*gates([(a,b,-20) for a,b,k in HUSH],.08,.01)
    s=peq_(s,4900,-3.2,.75)                                                                             # 3 dB less at 3-8 kHz
    wrf('work/music.wav',m/np.abs(m).max()*.9); wrf('work/sfx.wav',s); L=[q for q in LOG if q[1] not in ('bed','air')]; n=len(L); t=sorted(q[0]/30 for q in L); gap=max(np.diff([0]+t+[DUR]))
    print(f"{len(E)} notes, {n} effects = {n/DUR:.2f}/s (target 1.3-1.6; the music adds attacks), first 5 s {sum(q<5 for q in t)}, longest hole {gap:.1f} s (max 2.5), hero {sum(c=='hero' for _,c,_ in LOG)} (4-5), clearly left/right {sum(abs(p-.5)>.12 for *_,p in L)/DUR:.2f}/s")
