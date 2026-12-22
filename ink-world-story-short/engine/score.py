import json
"""score.py — the layer every film's audio.py imports: class-levelled effects, tempo-locked music, one writer.
Levels are dB against the speaking voice and were measured on three reference films (references/sound.md):
hero 0 (at most 2 per film) · story -8 · light -14 · tick -13 · wash -12 · bed -16 · air -22."""
from alib import *
import alib
CLS=dict(hero=0,story=-8,wash=-12,tick=-13,light=-14,bed=-16,air=-22); REF=10**(-20/20) # voice RMS inside sfx.wav; mix.py lines the two up
FX=np.zeros((N,2)); LOG=[]
def loud(x):
    k=int(.04*SR); 
    if len(x)<k: x=np.pad(x,(0,k-len(x)))
    e=np.sqrt((x[:len(x)//k*k].reshape(-1,k)**2).mean(1)); return max(1e-9,np.sqrt((e[e>.5*e.max()]**2).mean()))
def fx(f,x,cls='light',pan=.5,db=0):
    """fx(frame, sound, class, pan 0-1, extra dB): the loud part of the sound lands exactly at its class level"""
    x=np.asarray(x,float); g=REF*10**((CLS[cls]+db)/20)/loud(x); k=int(f/30*SR); pan=.5+(pan-.5)*.55
    if k<0: x=x[-k:]; k=0
    e=min(N,k+len(x)); 
    if e<=k: return
    y=x[:e-k]*g; FX[k:e,0]+=y*np.cos(pan*np.pi/2)*1.414; FX[k:e,1]+=y*np.sin(pan*np.pi/2)*1.414; LOG.append((round(f),cls))
def bed(f0,f1,make,cls='air',fade=9,pan=.5,db=0):
    d=(f1-f0)/30; x=np.asarray(make(d+.02),float)[:int(d*SR)]; n=int(fade/30*SR); x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n); fx(f0,x,cls,pan,db)
# --- extra sounds -------------------------------------------------------------------------------------------
def lp(x,f): return sosfilt(butter(2,f,'low',fs=SR,output='sos'),x)
def splash_(d=.9,big=1): t=tt(d); a=bp(noise(d),350,5200)*np.exp(-t*6.5/big)*(1-np.exp(-t*160)); b=np.sin(2*np.pi*(150*t-70*t*t))*np.exp(-t*12)*.8*big; q=bubble(d,24)*np.exp(-t*3)*.5; return a+b+q[:len(t)]
def drip(f=1300): t=tt(.09); return np.sin(2*np.pi*(f*t+2600*t*t))*np.exp(-t*42)
def lap(d): t=tt(d); return bp(noise(d),160,850)*(.45+.55*np.abs(np.sin(2*np.pi*.42*t)))
def deep(d): t=tt(d); return lp(noise(d),170)*5*(.7+.3*np.sin(2*np.pi*.3*t))+.25*bubble(d,5)[:len(t)]
def gull(): return np.concatenate([slide(.17,1500,1050),np.zeros(int(.05*SR)),slide(.15,1420,1000),np.zeros(int(.05*SR)),slide(.22,1350,900)])
def pulley(d=.5): return .6*creak(d,70)+.5*squeak(d,520,640)*np.sin(np.pi*tt(d)/d)
def shimmer(notes=(1319,1661,1976,2637)): 
    o=np.zeros(int(1.5*SR)); 
    for i,f in enumerate(notes): y=ding(f,1.1); k=int(i*.045*SR); o[k:k+len(y)]+=y*(.9-.1*i)
    return o
def mixed(*xs):
    o=np.zeros(max(len(x) for x in xs)); 
    for x in xs: o[:len(x)]+=x
    return o
def knock(): return mixed(wood(.22),.5*boom(.22,95))
# --- write --------------------------------------------------------------------------------------------------
def wrf(p,x):
    from scipy.io import wavfile; wavfile.write(p,SR,x[:int(DUR*SR)].astype(np.float32))
def finish(under=None,mute=(),ride=()):
    """under=(f0,f1): music goes under water there. mute=[(f0,f1)]: stop bars, the band is silent. ride=[(f0,f1,dB)]: whole mix up or down by up to 1.5 dB, laughs up, suspense down"""
    json.dump([list(q) for q in ride],open('work/ride.json','w'))
    m=verb(render(E,DR),.20)
    if under:
        w_=np.zeros(len(m)); a,b=[int(q/30*SR) for q in under]; b=min(b,len(m)); r=int(.35*SR); w_[a:b]=1; w_[a:a+r]=np.linspace(0,1,r)[:max(0,len(m)-a)]; d=np.stack([lp(m[:,c],620) for c in (0,1)],1)*1.5; m=m*(1-w_[:,None])+d*w_[:,None]
    for a,b in mute: a,b=int(a/30*SR),int(b/30*SR); r=int(.03*SR); g=np.ones(len(m)); g[a:b]=0; g[max(0,a-r):a]=np.linspace(1,0,r)[-a if a<r else 0:]; m*=g[:,None]
    wrf('work/music.wav',m/np.abs(m).max()*.9); wrf('work/sfx.wav',FX); n=len(LOG); print(f"{len(E)} notes, {n} effects = {n/DUR:.2f} per second (target 0.55-0.85), hero hits {sum(c=='hero' for _,c in LOG)} (max 2)")
