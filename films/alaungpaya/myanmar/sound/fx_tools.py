#!/usr/bin/env python3
"""audio_my.py: effects of the ear-piercing film on the picture hits. c(frame, sound, size, left/right -1..1, dB, at=second inside the sound that lands on the frame): S light, N story, B story +1.5, H hero. Music: music_my.py."""
import json
from score import *
import sfx5 as X
from line_my import *

def c(f,x,z='S',lr=0,db=0,**k): 0<=f<NF_-4 and fx(f,x,dict(S='light',N='story',B='story',H='hero')[z],.5+.5*lr,db+(0 if z=='H' else -1.7 if z=='S' else -1.1)+1.3*(z=='B'),**k)
def sh(x,d,f=.05): x=x[:int(d*SR)].copy(); n=min(len(x)//2,int(f*SR)); x[-n:]=(x[-n:].T*np.linspace(1,0,n)).T; return x
def rock(seed=0,size=1.,wood=.5):
    r=X.rg('rock',seed); d=.34; u=X.T(d); f0=r.uniform(105,150)/size; y=1.1*np.sin(2*np.pi*(f0*u+.5*f0*.02*(1-np.exp(-u/.02))))*np.exp(-u/.045)
    for q in (4.1,6.7,9.3,13.9,18.7,25.): f=f0*q*r.uniform(.93,1.07); y=y+.42*r.uniform(.5,1)*np.sin(2*np.pi*f*u+r.uniform(0,6))*np.exp(-u/(.020*(4.1/q)**.6))
    y+=.55*bp(r.standard_normal(len(u)),1400,7000)*np.exp(-u/.007); y=y+wood*(.6*np.sin(2*np.pi*210*u)+.4*np.sin(2*np.pi*337*u))*np.exp(-u/.05); y*=1-np.exp(-u/.0004); return X.fin(X.room(X.pan(y,.5) if y.ndim==1 else y,'street',.10,True))
def seq(items,d):
    o=np.zeros((int(d*SR),2))
    for t,x,g in items:
        x=np.stack([x,x],1) if x.ndim==1 else x; k=int(t*SR); q=min(len(o),k+len(x))
        if q>k: o[k:q]+=g*x[:q-k]
    return o
def rocks_in(n=30,d=1.35,seed=3):
    r=X.rg('rin',seed); return seq([(i/n*(d-.35)+r.uniform(0,.012),rock(seed+i%9,1+.35*i/n,.7)*([1.25,.6] if i%2==0 else [.6,1.25]),r.uniform(.6,1)) for i in range(n)],d)
def plop_big(seed=0): return seq([(0,X.splash_small(seed),.8),(.02,X.plop(seed,('C3','D3','E3','F3')[seed%4]),1.)],.9)
def hull(seed=0,d=.5):
    r=X.rg('hull',seed); u=X.T(d); f=r.uniform(82,104); y=sum(a*np.sin(2*np.pi*f*q*u)*np.exp(-u/t) for q,a,t in ((1,1,.12),(2.3,.55,.07),(3.9,.4,.045),(5.7,.25,.03)))+.3*bp(r.standard_normal(len(u)),300,1800)*np.exp(-u/.012); return X.fin(X.room(X.pan(y,.5),'street',.12,True))
def scrape(seed=0,d=.42):
    r=X.rg('scr',seed); u=X.T(d); p=X.hit(X.pulses(r,34+60*(u/d)**1.4,.10),.0004); y=sum(g*X.reson(p,[q],[8.],[1.]) for q,g in ((260,1.),(610,.8),(1140,.5),(1900,.3)))+.12*bp(r.standard_normal(len(u)),700,4200)*np.sin(np.pi*u/d); y*=np.sin(np.pi*np.clip(u/d,0,1))**.6; return X.fin(X.room(X.pan(y,.5),'street',.10,True))
def snore(seed=0): r=X.rg('sno',seed); u=X.T(.8); f=70+18*np.sin(np.pi*u/.8); y=bp(np.tanh(4*np.sin(2*np.pi*np.cumsum(f)/SR))*(.6+.4*np.sin(2*np.pi*24*u)),120,900)*np.sin(np.pi*u/.8); return X.fin(X.room(X.pan(y,.5),'street',.10,True))
tip=lambda n='D6': X.small_gong(0,n,.7); lap=lambda k:(lambda d:tile(X.lapping_loop(k),d)); wind_=lambda a,b:(lambda d:wind(d,a,b)); laugh2=lambda k:sh(X.laugh_small(k,2),.6,.2)
def ele(seed=0,d=.8,hi=1.):
    """an elephant trumpets: buzzing brass-like voice, up and over"""
    r=X.rg('ele',seed); u=X.T(d); f=hi*(330+260*np.sin(np.pi*np.clip(u/d,0,1)**.7)+26*np.sin(2*np.pi*27*u))*(1+.01*np.cumsum(r.standard_normal(len(u)))/np.sqrt(len(u))); p=np.cumsum(f)/SR; y=np.tanh(2.6*(np.sin(2*np.pi*p)+.6*np.sin(4*np.pi*p+.4)+.35*np.sin(6*np.pi*p)))+.35*bp(r.standard_normal(len(u)),900,5000); y=bp(y,260,4200)*np.sin(np.pi*np.clip(u/d,0,1))**.5; return X.fin(X.room(X.pan(y,.5),'street',.22,True))
def gun(seed=0,big=1.):
    r=X.rg('gun',seed); u=X.T(.6); y=1.2*np.sin(2*np.pi*(62*u+70*.02*(1-np.exp(-u/.02))))*np.exp(-u/.09)*big+bp(r.standard_normal(len(u)),300,6500)*np.exp(-u/.018)+.4*bp(r.standard_normal(len(u)),150,1400)*np.exp(-u/.11); y*=1-np.exp(-u/.0004); return X.fin(X.room(X.pan(y,.5),'street',.25,True))
def foot(seed=0): return seq([(0,X.thud_heavy(seed%3),1.),(.03,hull(seed,.4),.5)],.7)
def steps(d,seed=0,rate=9): r=X.rg('stp',seed); return seq([(i/rate+r.uniform(0,.03),X.foot_tok(seed+i%4,1,.1),r.uniform(.5,1)) for i in range(int(d*rate))],d+.2)
def blade(seed=0):
    u=X.T(.7); y=sum(a*np.sin(2*np.pi*f*u)*np.exp(-u/t) for f,a,t in ((2150,.5,.22),(3320,.4,.16),(4710,.25,.10),(6100,.15,.07)))*(1-np.exp(-u/.012)); return X.fin(X.room(X.pan(y,.5),'street',.16,True))
def rope(seed=0): return seq([(0,X.snip(seed) if hasattr(X,'snip') else X.hook_tok(seed),.7),(.03,X.stretch(seed,.25,True),.6)],.6)
def big_(*q,d=1.6): return seq(list(q),d)
stampy=lambda k=0: big_((0,X.shovel_slam(k),.7),(0,X.hero_boom(k,'D2'),.8),(.01,X.thud_heavy(k),.8))
def fire_(d):
    r=X.rg('fir',1); n=int(d*SR)+1; y=.16*bp(r.standard_normal(n),120,700)
    for k in r.integers(0,max(1,n-900),int(d*13)): m=min(800,n-k); y[k:k+m]+=r.uniform(.3,1.2)*bp(r.standard_normal(m),1500,7000)*np.exp(-np.arange(m)/r.uniform(40,160))
    return y

# ---- new for this film: horses, needle, mallet, shell, rattan ball, chains of small bells
def hoof(seed=0,hard=0.):
    """one hoof: soft earth (hard=0) .. brick (hard=1)"""
    r=X.rg('hoof',seed); u=X.T(.22); f=r.uniform(74,96); y=1.1*np.sin(2*np.pi*(f*u+30*.015*(1-np.exp(-u/.015))))*np.exp(-u/.038)+(.5-.3*hard)*bp(r.standard_normal(len(u)),160,900)*np.exp(-u/.03)
    if hard: g=r.uniform(620,900); y=y*.75+hard*sum(a*np.sin(2*np.pi*g*q*u+r.uniform(0,6))*np.exp(-u/v) for q,a,v in ((1,.75,.016),(1.62,.5,.011),(2.7,.35,.007),(4.4,.2,.004)))
    y*=1-np.exp(-u/.0006); return X.fin(X.room(X.pan(y,r.uniform(.3,.7)),'street',.10,True))
def gallop(d,n=3,hard=0.,seed=0,rate=13/30):
    """n horses, three beats and a breath per stride"""
    r=X.rg('gal',seed); it=[]
    for h in range(n):
        o=r.uniform(0,rate); g=r.uniform(.45,1)/(1+.18*h)
        for k in range(int(d/rate)+1):
            for j,(b,w) in enumerate(((0,.7),(.24,.85),(.47,1.))): it.append((max(0,o+(k+b)*rate+r.uniform(-.012,.012)),hoof((h*3+j)%12,hard),g*w*r.uniform(.8,1)))
    return X.fin(seq([q for q in it if q[0]<d-.05],d+.2))
def neigh(seed=0,d=1.1,hi=1.):
    r=X.rg('nei',seed); u=X.T(d); v=u/d; f=hi*np.interp(v,[0,.10,.35,.8,1],[620,1080,980,620,430])*(1+.085*np.sin(2*np.pi*(9+4*v)*u)*np.clip(v*6,0,1)); p=np.cumsum(f)/SR; y=np.tanh(2.2*(np.sin(2*np.pi*p)+.65*np.sin(4*np.pi*p+.5)+.35*np.sin(6*np.pi*p+1))); y=y*(.62+.38*np.sin(2*np.pi*(9+4*v)*u+1))+.30*bp(r.standard_normal(len(u)),1200,5200); y=bp(y,480,4600)*np.interp(v,[0,.05,.7,1],[0,1,.7,0]); return X.fin(X.room(X.pan(y,.5),'street',.20,True))
def puffn(seed=0):
    r=X.rg('pfn',seed); u=X.T(.42); y=bp(r.standard_normal(len(u)),200,2600)*(.5+.5*np.sin(2*np.pi*27*u))*np.sin(np.pi*u/.42)**.6; return X.fin(X.room(X.pan(y,.5),'street',.10,True))
def ting(seed=0,f=2794.,d=1.3):
    """the needle goes through: a tiny soft pop, then one clear bell"""
    u=X.T(d); y=sum(a*np.sin(2*np.pi*f*q*u+i)*np.exp(-u/v) for i,(q,a,v) in enumerate(((1,.8,.42),(1.003,.5,.38),(2.41,.35,.16),(3.93,.22,.08),(5.6,.12,.04))))*(1-np.exp(-u/.0012)); k=int(.05*SR); w=X.T(.05); y[:k]+=1.0*np.sin(2*np.pi*(310*w+2600*w*w))*np.exp(-w/.012); return X.fin(X.room(X.pan(y,.5),'street',.22,True))
def tock(seed=0): return big_((0,rock(seed,1.1,1.3),1.),(0,X.log_knock(seed,('A3','B3','D4','E4')[seed%4]),.8),(.01,X.thud_light(seed%2),.6),d=.6)
def conch(seed=0,note=196.,d=1.7):
    """a shell blown like a horn"""
    r=X.rg('con',seed); u=X.T(d); v=u/d; f=note*np.interp(v,[0,.12,.8,1],[.90,1,1.005,.965])*(1+.004*np.sin(2*np.pi*4.6*u)); p=np.cumsum(f)/SR; y=sum(a*np.sin(2*np.pi*p*k+k) for k,a in ((1,1.),(2,.55),(3,.42),(4,.20),(5,.14),(6,.07)))*(1+.06*X.lp(r.standard_normal(len(u)),12)*20)+.10*bp(r.standard_normal(len(u)),400,2600); return X.fin(X.room(X.pan(lp_(y,2600)*np.interp(v,[0,.10,.82,1],[0,1,.9,0]),.5),'street',.34,True))
def lp_(y,f): return X.lp(y,f)
def ballt(seed=0): return seq([(0,X.foot_tok(seed%4,1,.1),1.),(.004,X.beads(seed%3,.16,9),.45),(0,X.thud_light(seed%2),.4)],.45)
def chain(seed=0,d=.7,n=9):
    """small brass bells on a strap"""
    r=X.rg('chn',seed); it=[]
    for k in range(n): u=X.T(.35); f=r.uniform(2300,4300); it.append((k/n*(d-.35)+r.uniform(0,.03),X.pan(sum(a*np.sin(2*np.pi*f*q*u)*np.exp(-u/v) for q,a,v in ((1,.7,.09),(1.52,.4,.05),(2.3,.25,.03)))*(1-np.exp(-u/.0008)),r.uniform(.3,.7)),r.uniform(.4,1)))
    return X.fin(seq(it,d))
def run_army(d,seed=0): return X.fin(seq([(0,steps(d,seed,15),1.),(.05,steps(d-.1,seed+3,13),.8)]+[(k*.24+.1,chain(seed+k,.5,5),.18) for k in range(int(d/.24)-1)],d+.3))
def tremb(seed=0,d=.9): return seq([(k*.062,X.chopstick_tick(k),.35+.65*((k*7+seed)%5)/4) for k in range(int(d/.062))],d+.2)
heart=lambda k=0: big_((0,X.hero_boom(k,'A1'),.55),(.16,X.hero_boom(k,'A1'),.4),d=.7)
