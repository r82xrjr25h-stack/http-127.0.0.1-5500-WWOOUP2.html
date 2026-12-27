#!/usr/bin/env python3
"""audio_my.py: effects of the Bayinnaung film on the picture hits. c(frame, sound, size, left/right -1..1, dB, at=second inside the sound that lands on the frame): S light, N story, B story +1.5, H hero. Music: music_my.py."""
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
# --- 0-3 the seal, the letter, the other bank, his name
c(max(0,HIT-8),X.hm(4,'happy'),'S',-.3); c(HIT,dip(stampy(0),.5,-8),'H',0,hush=4); c(HIT+8,X.wing_boing(1,'D3',.4),'S',.2); c(pc(0,1)+2,tip('A5'),'S',-.2); c(UP+4,tip('D6'),'N',.1); c(UP+8,X.crowd_gasp(0),'S',-.5,-2,at=.3)
c(THROW,sh(X.slide_up(1,.3,'D5','D6'),.3),'S',.3); c(THROW+9,X.wood_tok(1) if hasattr(X,'wood_tok') else X.hook_tok(0),'N',.4); c(e(0)+2,X.foot_tok(2,4,.12),'S',.5)
bed(s(1)-6,s(3)-4,lap(1),'bed',db=-3); c(s(1)+4,X.crowd_grumble(1,1.2),'S',.5); c(pc(1,1)+2,ele(1,.8),'N',.4); c(pc(1,2)-1,X.crowd_cheer(1,1.4),'N',-.2,-1); c(e(1)+2,gun(3,.7),'S',-.5)
c(s(2)-1,X.foot_tok(1,3,.13),'S',-.4); c(EYE,seq([(k*.07,X.wing_boing(k,('D4','F#4','A4')[k%3],.3),.8) for k in range(3)],.8),'N',0); c(EYE+9,X.wrong_honk(1,2),'S',.3); c(pc(2,2)+3,laugh2(3),'S',.5); c(e(2)+1,X.gulp(1),'S',-.3)
c(s(3)-1,X.small_gong(1,'A4'),'N',-.2); c(at(3,.4),ele(2,.6,1.15),'S',-.5); c(PLN,dip(big_((0,X.thud_heavy(1),1),(0,X.small_gong(0,'D5',1.2),.8)),.5,-7),'B',.1,1); c(PLN+10,X.crowd_cheer(0,1.0),'S',.3)
# --- 4-7 eight blocks, elephants and guns, the palace, the answer
c(s(4)+3,X.foot_tok(3,4,.11),'S',-.3); c(pc(4,1)+3,X.hm(2,'happy'),'S',.2)
for k,f in enumerate(POP): c(f,big_((0,X.thud_heavy(k%3),.9),(0,hull(k),.6),(.03,X.crowd_push(k%2,.4),.25),d=.8),'N' if k%2==0 else 'B',(-.5,.5)[k%2],-1+.25*k)
c(POP[-1]+9,X.gulp(4),'S',0,1); n=max(3,int((SHOT-6-s(5))/9))
for k in range(n): c(R(s(5)+(SHOT-8-s(5))*k/n),foot(k),'N',(-.4,.4)[k%2],-1)
c(s(5)+5,ele(3,.9,.9),'N',-.4); [c(SHOT-9+3*k,X.hook_tok(k),'S',.2) for k in range(3)]
for k in range(4): c(SHOT+k%3+(k>2)*4,gun(k,1.),'B' if k==0 else 'N',(-.5,.3,-.1,.6)[k],(1.5,-1,-2,-2)[k])
c(SHOT+8,X.crowd_cheer(1,1.6),'S',.3); c(e(5)-3,ele(4,.8,1.1),'S',.5); bed(s(4)-4,s(6)-7,wind_(180,700),'air')
c(s(6)-5,X.gong_soft(1),'N',0); c(s(6)+9,X.beads(1),'S',.4); c(KING-1,X.small_gong(2,'D5'),'S',-.2); c(KING+5,X.hm(1,'question'),'S',-.4); c(pc(6,2)+3,X.pat_earth(1,2,.15),'N',.1); c(e(6),X.hm(7,'happy'),'S',-.4)
c(s(7)+2,X.brush_tick(1),'S',-.2); c(s(7)+8,X.brush_tick(2),'S',-.1); c(STAMP,dip(stampy(1),.4,-7),'B',-.1,2); c(STAMP+8,X.beads(0),'S',.3); c(RD+6,tip('D6'),'N',.2); c(pc(7,3)+2,X.guess_pop(1,1),'S',.4); c(e(7),X.gulp(2),'S',.4,1); bed(s(7)-4,s(8)-2,lap(0),'bed',db=-3)
# --- 8-10 fear, calm, ghosts
c(s(8)+1,X.crowd_gasp(1),'N',-.3,at=.3); c(DARK+2,X.wobble_board(1,.9,'D3'),'S',.3); c(pc(8,2),big_((0,X.gong(1,False,'D3',2.),.8),(0,X.thud_heavy(0),.7),d=1.8),'B',0); c(pc(8,3)+3,seq([(k*.06,X.chopstick_tick(k),.8) for k in range(9)],.8),'S',-.4); c(e(8)-2,X.crowd_scream(0,.9),'S',.4,-2)
def fire_(d):
    r=X.rg('fir',1); n=int(d*SR)+1; y=.16*bp(r.standard_normal(n),120,700)
    for k in r.integers(0,max(1,n-900),int(d*13)): m=min(800,n-k); y[k:k+m]+=r.uniform(.3,1.2)*bp(r.standard_normal(m),1500,7000)*np.exp(-np.arange(m)/r.uniform(40,160))
    return y
bed(s(9)-6,s(10)-5,fire_,'bed'); c(SMILE-3,X.hm(6,'happy'),'N',.1); c(at(9,.5),X.chew(1,2),'S',-.5); c(PAT,X.pat_earth(0,2,.14),'N',.1); c(PAT+9,X.gulp(5),'S',.5)
c(s(10)-1,X.small_gong(1,'F4',1.4),'S',-.2)
for k in range(5): c(GR+1+3*k,X.wing_boing(k,('D4','F4','A4','B4','D5')[k],.3),'N' if k==0 else 'S',(-.5,-.2,.1,.35,.6)[k])
c(pc(10,2)+2,X.hm(3,'question'),'S',-.3); c(pc(10,2)+10,X.hm(4,'question'),'S',.4); c(at(10,.9),laugh2(5),'S',.2); c(e(10)+3,X.guess_pop(2,2),'S',-.3)
# --- 11-12 over the river
c(s(11)-3,X.splash_big(0),'N',-.4); bed(s(11)-5,s(13)-3,lap(0),'bed',db=1); m=max(3,int((WADE-6-s(11))/15))
for k in range(m): c(s(11)+6+15*k,big_((0,X.splash_small(k),.9),(.03,X.raft_creak(k,.5),.7),d=.8),'N',(-.5,.5)[k%2],-1); c(s(11)+12+15*k,X.crowd_push(k%2,.5),'S',(.3,-.3)[k%2])
c(pc(11,2)+4,X.egret_squawk(0),'S',.6); c(WADE+1,X.splash_big(3),'N',.2); c(WADE+8,X.moo(1,'calm'),'N',.1); c(pc(12,1)+3,X.chew(1,2),'S',.3); c(pc(12,2)+1,X.splash_small(4),'S',-.4); c(at(12,.85),X.snort_water(1),'S',.2); c(e(12)+2,X.egret_squawk(1),'S',.4)
# --- 13-15 the order, the rafts, the empty river
c(s(13)+1,X.splash_small(6),'S',-.5); c(s(13)+5,X.foot_tok(1,4,.11),'S',.4); c(pc(13,1)+2,X.small_gong(0,'A4'),'S',0); c(ORDER-5,blade(0),'N',.3); c(ORDER,dip(big_((0,X.thud_heavy(1),.8),(0,X.hero_boom(1,'D2'),.6),(.02,X.crowd_gasp(1),.7)),.4,-7),'B',0,1); c(ORDER+13,X.gulp(3),'S',.4)
for k,f in enumerate(BRK): c(f-1,rope(k),'S',(-.4,.4)[k%2]); c(f,dip(big_((0,X.logs_bump(k),.9),(0,X.hero_boom(k,'D2'),.6 if k==0 else .25),(.05,X.splash_big(k),.8),(.02,X.raft_creak(4+k,.5),.5),d=1.4),.35,-6),'H' if k==0 else 'B',(0,-.5,.5,-.3,.3)[k],0 if k==0 else -1)
c(BRK[-1]+12,X.log_knock(1),'S',-.4); c(BRK[-1]+19,X.log_knock(2,'D3'),'S',.4); c(pc(14,2)+3,X.bubbles(1,.7),'S',0); bed(BRK[0]+6,TURN+4,lap(3),'bed',db=-1); c(s(15)+2,X.egret_squawk(2),'S',.5); c(pc(15,1)+2,X.crowd_grumble(2,.8),'S',-.3); c(TURN+4,blade(1),'N',.2); c(pc(15,3)-2,X.thud_heavy(2),'N',0); c(e(15)+1,X.crowd_cheer(0,1.0),'N',-.1)
# --- 16-17 the charge
c(s(16)-1,X.gong_hard(1),'B',0); c(GO3+1,X.foot_tok(1,3,.1),'S',-.5); c(GO3+4,X.foot_tok(2,3,.1),'S',.5); fx(GO3+2,steps((HITF-8-GO3)/30,1,11),'story',.5,-1); c(pc(16,2),X.crowd_cheer(1,1.6),'N',.2); c(RUN-1,X.crowd_cheer(0,1.4),'B',-.1); c(RUN+6,ele(5,.7,1.1),'N',.5)
c(HITF,dip(big_((0,X.shovel_slam(1),.8),(0,X.hero_boom(2,'D2'),.9),(.01,X.ground_collapse(1,.8),.6),(.02,X.thud_heavy(0),.8),(.05,X.crowd_gasp(2),.4)),.45,-8),'H',0,hush=5); c(HITF+9,ele(6,.8,1.2),'N',-.5); c(SPLIT+2,X.crowd_scream(1,1.2),'N',.5); c(SPLIT+9,steps(1.2,2,13),'N',-.3); c(SPLIT+13,ele(7,.6,1.3),'S',.6); c(COW-2,X.crowd_scream(0,.8),'S',-.5,-2)
for k in range(3): c(COW+3+9*k,foot(k),'S',(-.1,.1)[k%2])
c(COW+8,X.moo(3,'huff'),'N',.1); c(e(17)+2,X.chew(1,1),'S',.2)
# --- 18-20 it came true, the name, and you
c(s(18)-2,tip('D6'),'N',0); c(DOWN+3,X.set_down(1),'S',.1)
for k in range(4): c(DOWN+4+4*k,big_((0,X.wood_tok(k) if hasattr(X,'wood_tok') else X.hook_tok(k),.8),(0,X.thud_light(k%2),.8),d=.5),'S',(-.6,.6,-.3,.3)[k])
c(DOWN+6,X.crowd_cheer(1,2.0),'B',0); c(pc(18,2)+4,ele(8,.8,1.2),'N',-.5); c(e(18)+2,X.moo(2,'bliss'),'S',-.4)
c(s(19)-5,X.gong_soft(1),'N',0); c(s(19)+6,X.beads(1),'S',.4); c(s(19)+14,X.egret_squawk(0),'S',-.5); c(pc(19,1)+4,X.hm(6,'happy'),'S',-.2); c(DROP-11,X.reel(1,.4),'S',0); c(DROP,dip(big_((0,X.gong(2,True,'D3',2.4),.8),(0,X.hero_boom(1,'D2'),.8),(.02,X.tada(1),.5),d=2.2),.5,-7),'H',0,hush=6); c(DROP+8,X.crowd_cheer(0,2.0),'B',.1); c(DROP+14,ele(9,.8,1.25),'N',-.5); c(e(19)+2,X.finish_chime(1,'D5'),'S',.3)
bed(s(20)-5,NF_-2,lap(2),'bed',db=-2); c(s(20)-3,X.guess_pop(1,1),'N',-.1,1); c(at(20,.45),X.chew(2,2),'S',.5,1); c(e(20)-2,X.crowd_gasp(1),'S',-.5,-2,at=.3); c(e(20)+9,X.moo(4,'bliss'),'N',.4); c(NF_-14,seq([(0,X.tada(1),.6),(0,X.hero_boom(1,'D2'),.4)],.5),'N',0)
json.dump([[at(i,a)-1,at(i,a)+9,-6] for i,a in ((0,.55),(0,.9),(1,.35),(2,.4),(3,.75),(4,.4),(4,.85),(5,.3),(5,.6),(6,.6),(6,.85),(7,.7),(8,.5),(9,.8),(10,.5),(11,.6),(13,.5),(13,.8),(14,.4),(15,.4),(16,.35),(17,.45),(18,.6),(19,.45),(19,.88),(20,.5))],open('work/key.json','w'))
finish(mute=M.MUTE,ride=M.RIDE)
