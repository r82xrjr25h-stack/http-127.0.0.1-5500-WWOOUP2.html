#!/usr/bin/env python3
"""audio_my.py: effects of the ear-piercing film on the picture hits. c(frame, sound, size, left/right -1..1, dB, at=second inside the sound that lands on the frame): S light, N story, B story +1.5, H hero. Music: music_my.py."""
import json
from score import *
import sfx5 as X,music_my as M
from line_my import *
M.film()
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
# --- 0-2 the needle, the enemy city, eyes that do not blink, hands that do nothing else
c(2,ting(0,2349.,1.1),'H',.1,hush=2); c(9,tremb(1,.7),'N',.35); c(s(0)+20,chain(1,.5,5),'S',-.4); c(pc(0,2)+2,X.crowd_gasp(1),'S',.4,-1,at=.3); c(pc(0,3)-1,run_army(1.1,1),'N',-.2); c(e(0)-4,conch(1,146.8,1.2),'N',.5)
c(s(1)+4,big_((0,X.hero_boom(0,'D2'),.8),(.02,run_army(1.2,2),.7)),'B',0); c(pc(1,1)+2,X.gong_soft(0),'N',0); c(pc(1,1)+18,X.egret_squawk(0),'S',.5); c(R2+6,heart(0),'B',0,1); c(R2+26,heart(1),'N',0); c(e(1)-6,tip('A5'),'S',.1)
c(s(2)-1,tremb(2,1.2),'N',.3,1); c(pc(2,1)+2,X.hm(3,'question'),'S',.4); c(G2M+3,X.wing_boing(1,'D4',.5),'N',.3); c(at(2,.8),tremb(4,.9),'N',.3); c(e(2)+1,X.gulp(1),'B',.2); c(e(2)+8,X.moo(1,'calm'),'S',.6)
# --- 3-5 the ball, the name, the golden hall, no
for k,f in enumerate(KICK): f>s(3)-3 and c(f,ballt(k),'N',(-.2,.2)[k%2],1)
c(s(3)+4,laugh2(2),'S',-.5); c(NAME-1,X.reel(1,.3),'S',0); c(NAME+7,dip(big_((0,X.thud_heavy(1),1),(0,X.gong(1,True,'D3',2.),.7),(.02,X.crowd_cheer(1,1.2),.35),d=2.),.5,-7),'B',.1,1)
c(SHOOT,big_((0,ballt(5),1.),(0,X.thud_heavy(0),.7),d=.6),'B',.1,1); c(SHOOT+5,X.slide_up(1,.5,'D5','D6'),'S',.3); c(SHOOT+26,big_((0,X.wing_boing(2,'A3',.6),.9),(0,ballt(2),.8),d=.8),'B',.5); c(SHOOT+34,laugh2(4),'S',-.4)
c(s(4)+1,X.crowd_grumble(1,1.1),'N',.3); c(at(4,.22),X.hm(7,'question'),'S',-.4); c(pc(4,1)+3,X.beads(1),'S',-.3); c(pc(4,1)+14,tip('F#5'),'N',.2); c(pc(4,2)+3,X.crowd_cheer(0,.9),'S',.4,-1); c(pc(4,2)+12,X.small_gong(1,'A4'),'N',-.2); c(at(4,.86),X.hm(6,'happy'),'S',.4); c(e(4)+2,X.gulp(3),'S',.3)
c(pc(5,1),X.wood_tok(1) if hasattr(X,'wood_tok') else X.hook_tok(0),'N',-.1); c(pc(5,1)+9,X.wood_tok(2) if hasattr(X,'wood_tok') else X.hook_tok(1),'N',.1); c(GO+2,dip(stampy(1),.4,-7),'B',.2,2); c(GO+6,X.crowd_gasp(0),'N',-.3,at=.3)
for k,f in enumerate(FALL): c(f,X.thud_heavy(k%3),'N' if k%2==0 else 'S',(.4,.6,-.4,-.2)[k])
c(FLY+4,X.wing_flap(1,5,9),'S',.4); c(FLY+16,X.gong_soft(1),'B',0); c(FLY+30,chain(3,.8,9),'S',-.4); c(pc(5,4)-2,X.egret_squawk(1),'S',.5); c(pc(5,4)+8,X.gong(1,False,'A3',2.),'N',0); c(e(5)+1,chain(4,.6,6),'S',.3); bed(FLY+6,s(6)-4,wind_(180,800),'air')
# --- 6-9 five hundred, the mallet, the one who runs home, the one who stays
bed(s(6)-4,s(10)-5,lambda d: fire_(d),'bed',db=-1); c(s(6)+1,X.foot_tok(1,4,.12),'N',-.4); c(pc(6,1)+1,X.foot_tok(2,3,.12),'S',.1); c(pc(6,2)-2,X.crowd_cheer(1,1.6),'N',-.2); c(DR+7,dip(big_((0,X.thud_heavy(1),1),(0,X.hero_boom(1,'D2'),.7),(.02,X.crowd_cheer(0,1.4),.45),d=1.8),.5,-7),'B',0,2); c(e(6)+1,X.crowd_cheer(0,1.2),'S',.4)
c(s(7)+2,X.brush_tick(1),'S',-.3)
for k,f in enumerate(TAP): c(f,dip(tock(k),.25,-6),'H' if k==0 else 'B',-.15,0 if k==0 else 1,**(dict(hush=5) if k==0 else {})); c(f+6,tip(('A5','B5','D6','E6')[k%4]),'S',.2)
c(e(7)-2,X.hm(1,'question'),'S',-.5); c(H2,dip(tock(1),.25,-6),'B',.1,1); c(H2+4,X.crowd_scream(0,.7),'N',.1); c(H2+13,X.wrong_honk(1,2),'S',-.2); c(D1+4,X.hm(4,'question'),'S',.3); c(D1+8,X.foot_tok(3,5,.09),'N',-.4); c(H3,dip(tock(2),.25,-6),'B',.3,1); c(H3+8,tip('D6'),'N',.3); c(D3+3,X.guess_pop(1,1),'N',.3); c(D3+8,X.crowd_gasp(2),'S',-.4,at=.3); c(e(8)-3,X.chew(1,2),'S',.6,1)
c(s(9)+3,X.hm(6,'happy'),'S',-.3); c(pc(9,1)+2,chain(2,.8,8),'N',.2); c(ON,dip(big_((0,X.gong(2,True,'D3',2.4),.8),(0,X.hero_boom(1,'D2'),.8),(.03,X.tada(1),.35),(.04,X.crowd_cheer(1,1.6),.4),d=2.4),.5,-7),'H',0,hush=5); c(ON+17,X.thud_heavy(2),'N',0); c(at(9,.62),ele(3,.8,1.1),'S',-.5); c(OFF,big_((0,X.wing_boing(3,'D4',.5),.7),(0,chain(5,.5,7),.7),d=.8),'N',.1); c(OFF+13,X.guess_pop(2,2),'N',.1)
# --- 10-12 the night ride, somebody is late, the sun
fx(s(10)-6,gallop((BUF-s(10)+2)/30,5,0,1),'story',.4,1.5); fx(s(10)+8,gallop((BUF-s(10)-12)/30,6,0,5),'story',.7,-.5); c(s(10)-3,neigh(1,1.,1.),'B',-.5); c(NA+2,puffn(1),'S',.1); c(NA+8,chain(6,.7,9),'S',.2); c(at(10,.55),neigh(2,.8,1.15),'N',.5); c(NB+3,X.crowd_cheer(0,1.2),'N',-.2); c(NB+15,X.splash_small(1),'S',-.5); c(e(10)-2,puffn(2),'S',.4)
fx(BUF-3,gallop((SUN-BUF-2)/30,1,0,9,11/30),'story',.45,3); c(BUF+4,X.moo(3,'huff'),'B',-.2); c(BUF+16,chain(7,.6,6),'S',.2); c(BB+1,X.crowd_scream(1,.8),'N',0); c(BB+14,X.egret_squawk(2),'S',-.5); c(e(11)-3,puffn(3),'N',.1,1); c(e(11)+4,X.crowd_scream(0,.6),'S',.3)
c(SUN+1,X.gong_soft(1),'B',0); c(SUN+13,chain(8,.9,10),'S',.4); c(DA-8,conch(0,196.,1.9),'N',-.5); c(DA+10,conch(1,220.,1.9),'N',.5); c(DB-2,X.small_gong(1,'D5'),'N',0); c(DB+9,X.wing_flap(2,5,9),'S',.6); c(e(12)-3,X.small_gong(2,'A4'),'S',-.3)
# --- 13-16 the ring, time, one hand, ting ting
c(s(13)+8,X.crowd_gasp(0),'N',-.3,at=.3); c(s(13)+15,X.wrong_honk(1,1),'S',.3); c(C1-3,conch(2,130.8,1.3),'B',.4); fx(C1+2,run_army((RING-C1)/30,3),'story',.35,2); c(C2+2,X.crowd_scream(1,.9),'N',-.4,-1); c(C2+16,run_army(1.,6),'N',.5); c(C3+1,X.crowd_push(1,.8),'S',-.3); c(RING,dip(big_((0,X.shovel_slam(1),.8),(0,X.hero_boom(2,'D2'),.9),(.02,X.thud_heavy(1),.7)),.45,-8),'B',0,2); c(RING+9,X.gong_hard(1),'N',0)
bed(s(14)-3,s(17)-6,wind_(200,700),'air'); c(s(14)+4,tip('A5'),'N',0); c(pc(14,1)+2,tremb(5,.9),'N',.35); c(pc(14,2)-2,X.foot_tok(2,5,.1),'S',-.4); c(e(14)+2,X.crowd_scream(0,.5),'S',.5,-2); c(e(14)+5,X.gulp(2),'S',.4)
c(s(15)-1,tremb(7,.4),'N',.3,1); c(HOLD,big_((0,X.pat_earth(1,1,.1),.8),(.02,chain(9,.5,5),.4),d=.8),'B',.2); c(HOLD+7,X.hm(6,'happy'),'S',.4); c(pc(15,1)+4,X.hm(2,'happy'),'S',-.1); c(LV-2,X.slide_up(2,.35,'A4','D5'),'S',.1); c(LV+7,tip('F#5'),'N',-.4); c(LV+13,tip('A5'),'N',.4); c(LV3+3,ting(2,2093.,.8),'N',0); c(e(15)+2,X.guess_pop(1,0),'S',.3)
c(TA-6,X.stretch(1,.2,False),'S',.3); c(TA,dip(ting(1,2349.,1.4),.32,-11),'H',.4,hush=6); c(TA+7,chain(10,.4,5),'S',.4); c(TA+13,X.foot_tok(1,4,.12),'S',0); c(TB,dip(ting(3,2794.,1.4),.28,-13),'H',-.4,hush=6); c(TB+7,chain(11,.4,5),'N',-.4); c(TB+14,X.guess_pop(2,1),'S',0)
# --- 17-19 through, five mouths, seven years
c(s(17)-2,big_((0,X.gong(1,True,'D3',2.),.7),(0,X.hero_boom(0,'D2'),.7),d=1.8),'B',0); fx(s(17)-2,gallop((LEAP-s(17)-3)/30,6,.35,2),'story',.45,2); c(s(17)+9,neigh(3,.9,1.05),'N',-.4); c(HIT-4,X.crowd_cheer(1,1.2),'S',.2); c(HIT+2,dip(big_((0,X.shovel_slam(0),.8),(0,X.thud_heavy(0),.8),(.02,X.crowd_scream(1,1.),.5)),.4,-7),'B',0,2); c(HIT+15,X.crowd_push(1,.7),'N',-.5)
c(LEAP-5,big_((0,X.shovel_slam(2),.8),(0,X.ground_collapse(1,.8),.6),(.02,X.crowd_gasp(2),.5)),'H',0,hush=4); c(LEAP+3,neigh(4,1.3,1.2),'B',.1); c(LEAP+8,chain(12,.9,12),'S',.2); c(LEAP+22,dip(big_((0,hoof(1,1.),1.),(.09,hoof(2,1.),.9),(0,X.thud_heavy(1),.9),(0,X.hero_boom(1,'D2'),.6)),.35,-6),'B',0,2); fx(LEAP+25,gallop((OPEN-LEAP+8)/30,5,.8,4),'story',.55,2); c(LEAP+31,X.crowd_cheer(0,1.4),'N',.3)
c(OPEN+3,gallop(1.4,3,.5,7)*np.linspace(1,.1,len(gallop(1.4,3,.5,7)))[:,None],'S',.6); c(OPEN+12,X.set_down(1),'S',-.5); c(BUF2+2,chain(13,.7,8),'N',0); c(BUF2+12,X.moo(2,'bliss'),'N',.2); c(THUMB+1,X.guess_pop(1,2),'S',.4); c(THUMB+12,X.chew(2,2),'S',.3); c(e(18)-2,chain(14,.6,6),'S',.4)
c(s(19)+1,X.egret_squawk(1),'S',-.3)
for k,f in enumerate(THUMP): c(f,big_((0,foot(k),1.),(0,X.hero_boom(k%2,'D2'),.5),(.05,chain(k,.4,4),.25),d=.9),'B' if k in (1,3) else 'N',0,k*.5)
c(THUMP[0]+4,X.crowd_gasp(1),'N',.3,at=.3); c(THUMP[1]+3,X.wing_flap(3,6,10),'S',.5); c(ELE+1,ele(5,1.,1.),'B',.1,1); c(e(19)+3,X.gulp(4),'S',-.4)
# --- 20-21 the city, and you
c(s(20)-2,big_((0,X.gong(2,True,'D3',2.2),.8),(.02,X.crowd_cheer(1,1.8),.5),d=2.4),'B',0,1)
for k in range(6): c(FLAG+6+7*k,X.set_down(k,False,True) if k%2 else tip(('D5','E5','F#5','A5','B5','D6')[k]),'S',(-.6,.6,-.4,.4,-.2,.2)[k])
c(pc(20,1)+3,X.crowd_cheer(0,2.0),'N',-.1); c(pc(20,2)+2,X.gong_soft(1),'N',0); c(pc(20,2)+9,ele(7,.8,1.2),'N',.5); c(pc(20,3)-1,X.crowd_cheer(1,2.0),'B',.1); c(pc(20,3)+6,X.finish_chime(1,'D5'),'S',.3); c(e(20)-3,X.egret_squawk(0),'S',-.5)
c(s(21)-3,X.guess_pop(1,1),'N',.2,1); c(QA+3,ting(2,2794.,.8),'B',.3); c(QA+8,X.crowd_gasp(1),'S',-.4,-1,at=.3); c(e(21)+4,tremb(3,.4),'S',-.3); c(e(21)+13,X.moo(4,'bliss'),'N',.2); c(NF_-14,seq([(0,X.tada(1),.5),(0,X.hero_boom(1,'D2'),.4),(0,ting(1,2349.,.45),.4)],.5),'N',0)
json.dump([[at(i,a)-1,at(i,a)+9,-6] for i,a in ((0,.15),(0,.6),(1,.35),(1,.85),(2,.3),(2,.8),(3,.4),(4,.35),(4,.85),(5,.2),(5,.7),(6,.6),(6,.9),(7,.3),(7,.7),(8,.3),(8,.8),(9,.6),(10,.5),(11,.6),(12,.5),(13,.6),(14,.6),(14,.9),(15,.4),(15,.8),(16,.3),(16,.85),(16,.97),(17,.3),(17,.75),(18,.5),(19,.5),(20,.5),(20,.85),(21,.6))],open('work/key.json','w'))
finish(mute=M.MUTE,ride=M.RIDE)
