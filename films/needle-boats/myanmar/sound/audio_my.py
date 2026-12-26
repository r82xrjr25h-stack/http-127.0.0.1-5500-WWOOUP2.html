#!/usr/bin/env python3
"""audio_my.py: effects of the Burmese "two boats" film on the picture hits. c(frame, sound, size, left/right -1..1, dB, at=second inside the sound that lands on the frame): S light, N story, B story +1.5, H hero. Music: music_my.py."""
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
# --- 0-3 ride down, rocks, water, laughter, king
c(0,sh(X.slide_down(1,.42,'D6','D4'),.42),'N',0,-1); c(4,X.laugh_small(2,2),'S',.2)
c(HIT,dip(seq([(0,X.splash_huge(0),.95),(0,X.shovel_slam(0),.6),(.02,hull(0),.9),(0,X.hero_boom(1,'D2'),.5)],1.6),.5,-8),'H',-.1,hush=5); c(HIT+7,X.wing_boing(1,'D3',.6),'N',.1); c(HIT+12,X.splash_big(1),'S',.5)
d=(s(1)-30)/30; fx(27,rocks_in(int(24*d),d+.3),'story',.5,.5); c(34,hull(1),'S',.5); c(48,X.laugh_small(0,2),'S',-.3); c(62,rock(3,1.5),'N',.4); c(78,rock(4,1.6),'N',-.4)
bed(HIT+12,s(2)-4,lap(1),'bed',db=-2); c(s(1)+1,X.raft_creak(1,.5),'N',-.3); c(DIP,dip(X.flood_hit(0),.35,-10),'B',0,1.5); c(DIP+9,X.bubbles(1,.7),'N',.4); c(DIP+18,X.gulp(1),'N',-.1,1); c(e(1)+3,X.fish_blub(1),'S',.4)
c(s(2)-1,dip(X.laugh_big(0),.6,-5),'B',.1); c(at(2,.35),laugh2(3),'S',-.5); c(WR-1,X.wrong_honk(1,2),'N',.3); c(WR+8,laugh2(5),'S',.5); c(e(2)+2,X.laugh_small(7,2),'S',-.4)
c(s(3)-1,X.small_gong(1,'A4'),'N',-.2); c(at(3,.25),X.beads(0),'S',.3); c(NE-2,X.umbrella_pop(0),'N',.1); c(NE+8,tip('D6'),'N',.3); c(e(3)+2,X.hm(2,'happy'),'S',-.2)
# --- 4 ten houses, it falls
for k,f in enumerate(POP): c(f+5,sh(rock(20+k,1.15-.05*k,.1),.16),'N' if k%3==0 else 'S',-.3+.07*k,1); c(f+5,X.wing_boing(k,('D3','Eb3','F#3','G3','A3','Bb3','C4','D4','Eb4','F#4')[k],.2),'S',.2)
c(TOP+9,tip('D6'),'N',.1); c(TOP+12,X.crowd_gasp(0),'S',-.4,at=.3); c(FALL-8,X.raft_creak(3,.5),'N',0,1); c(FALL+2,sh(X.slide_down(2,.5,'A5','D4'),.5),'S',-.2)
c(BANG,dip(seq([(0,X.shovel_slam(1),.7),(0,X.hero_boom(2,'D2'),.8),(.01,X.slab_land(1),.9),(.04,X.ground_collapse(0,.8),.5)],1.7),.5,-8),'H',-.1,hush=4); c(BANG+13,X.roof_tiles(1,8,.05),'S',.4); c(e(4)+2,X.egret_squawk(1),'S',.5); bed(BANG+4,s(7),wind_(200,900),'air')
# --- 5-6 men, sleeper
c(s(5)+6,X.foot_tok(1,3,.16),'S',.4); c(LIFT-2,X.crowd_push(0,1.2),'N',-.2); c(LIFT+4,X.stretch(1,.8,False),'S',.3,1); c((LIFT+FAIL)//2,X.raft_creak(4,.4),'S',-.3,1); c(FAIL,dip(X.thud_heavy(0),.4,-5),'B',0,1); c(FAIL+5,X.crowd_grumble(1,.7),'N',-.3); c(FAIL+13,X.wobble_board(1,.4),'S',.3)
c(s(6)+3,X.moo(0,'bliss'),'N',.2,-1); c(pc(6,1)+4,X.crowd_push(1,.7),'N',.4); c(ZZ-4,snore(1),'N',0,1); c(ZZ+20,X.ear_flick(1),'S',.3,1); c(e(6)+2,snore(2),'S',0)
# --- 7-9 no touching, digging, river, bridge
c(s(7)+5,sh(X.slide_up(1,.24),.24),'S',.2); c(NO+2,seq([(0,X.chopstick_tick(1),1),(.17,X.chopstick_tick(2),1),(.34,X.chopstick_tick(3),1)],.6),'N',.1,1); c(DG-3,X.razor(1,.25,False),'N',.2); c(DIG,dip(X.shovel_slam(1),.25,-9),'H',0); c(DIG+4,X.slab_crack(1),'N',.4); c(DIG+7,X.ground_collapse(1,.7),'N',.1)
for k,f in enumerate(np.arange(DIG+11,pc(8,1)-10,9)): c(R(f),X.shovel_dig(k%5,toss=k%2==0),'N',(-.4,.3)[k%2])
c(s(8)+2,X.crowd_cheer(0,.7),'S',-.4); c(pc(8,1)-3,X.gulp(0),'N',.2,1); c(IN,dip(X.river_hit(0),.4,-8),'H',0); c(IN+6,X.splash_big(2),'N',-.5); fx(IN+10,sh(X.wave_roar(1,2.4,.3),1.6,.5),'story',.5,-3); bed(s(9)-6,s(10)-4,lap(0),'bed',db=1)
c(s(9)+2,X.crowd_cheer(1,1.2),'N',.1); c(pc(9,1),X.egret_squawk(2),'S',.5); c(pc(9,2),X.foot_tok(2,4,.16),'S',.2,1); c(at(9,.75),X.moo(2,'bliss'),'S',-.3,1); c(e(9)+3,X.fish_blub(0),'S',-.5)
# --- 10-11 twice as heavy, down, under
c(s(10)-2,X.lens_gulp(1),'S',0); c(s(10)+10,seq([(k*.035,rock(80+k,1,.2),.8) for k in range(8)],.7),'N',-.4); c(pc(10,1)-4,tip('A5'),'S',-.3,1); c(pc(10,1)+5,seq([(k*.035,rock(90+k,1,.2),.8) for k in range(8)],.7),'N',.4); c(pc(10,2),tip('D6'),'N',.3,1); c(e(10),X.gulp(4),'S',0,1)
c(s(11)-1,X.cork(1,'A3'),'S',-.3); a,b=s(11)+4,FIT-8; fx(a,rocks_in(max(8,int((b-a)*.7)),(b-a)/30+.35,9),'story',.5,1)
for k in range(3): c(R(a+(b-a)*(k+.5)/3),plop_big(k),'N',(-.5,.5,0)[k])
c(FIT-1,seq([(0,X.thud_heavy(2),1),(.01,hull(4),.8)],1.),'B',0,1.5); bed(FIT,s(13)-3,lap(2),'bed'); c(FIT+12,X.raft_creak(2),'S',.3)
for k,f in enumerate((UND-6,UND+5,UND+16)): c(f,scrape(k),'N',(-.4,.4,0)[k],1)
c(UND+24,X.drip(0),'S',.3,2); c(e(11)+3,X.hm(7,'happy'),'S',-.2)
# --- 12-13 out, one by one; more laughter
for k,f in enumerate(H): c(f-2,rock(60+k,1-.05*k,.3),'N',(-.3,.3)[k%2]); c(f+14,plop_big(k),'B',(.5,.3,.6,.4)[k],-.5); c(f+8,X.wing_boing(k,('D4','F#4','A4','D5')[k],.3),'S',0)
c(s(12)+3,X.hm(6,'happy'),'S',.1); c(s(13)-2,dip(X.laugh_big(2),.8,-5),'B',0,1); c(at(13,.38),laugh2(4),'S',-.5); c(pc(13,1)+2,plop_big(1),'N',-.4); c(pc(13,1)+18,plop_big(2),'N',.4); c(at(13,.62),laugh2(6),'S',.5,-2); c(e(13)+2,X.laugh_stop(0,(.3,.55,.8)),'N',.1)
# --- 14-15 he goes up; the river pushes
c(s(14)-2,X.chew(2,2,2.2),'S',.2,2); c(RISE-6,X.raft_creak(12,.25),'S',0,1); c(RISE,dip(seq([(0,X.logs_bump(1),.8),(.02,X.hero_boom(0,'D2'),.9),(.05,X.raft_creak(4,1.),.8)],1.6),.5,-8),'H',0,-1); c(RISE+10,X.splash_big(4),'N',.4); c(RISE+18,X.moo(1,'calm'),'N',.1); c(RISE+30,X.crowd_gasp(1),'N',-.3,at=.3)
bed(s(15)-4,s(16)-4,lap(3),'bed',db=1); n=7
for k in range(n): f=R(s(15)+2+(s(16)-14-s(15))*k/(n-1)); c(f,rock(110+k,1.15-.06*k,.3),'N',(-.5,.5)[k%2]); c(f+5,X.plop(k,('D3','E3','F#3','G3','A3','B3','C#4')[k]),'S',(.6,-.6)[k%2],1)
c(at(15,.5),X.raft_creak(13,.6),'S',.1); c(e(15)+2,X.stretch(2,.35,False),'S',0)
# --- 16-17 the ground lets go; empty boats
c(s(16)+8,X.crowd_grumble(2,.6),'S',-.3); c(GO-7,X.raft_creak(14,.25),'S',.2,1); c(GO,dip(seq([(0,X.slab_crack(2,True),1),(0,X.hero_boom(2,'D2'),.7),(.02,X.schlonk(2,2)[int(.09*SR):],.7)],1.4),.5,-7),'H',0,hush=6); c(GO+9,X.crowd_gasp(2),'N',.3,at=.3); c(GO+16,X.trickle(0,.6),'S',.3); c(pc(16,3)+4,X.finish_chime(1),'N',0); c(e(16),X.crowd_cheer(0,1.2),'N',-.2); bed(pc(16,3),s(17)-2,lap(0),'bed')
for k in range(3): c(s(17)+3+5*k,X.schlonk(3+k,k),'N',(-.4,0,.4)[k],-1,at=.11)
c(pc(17,1)+2,X.gulp(5),'S',-.3,1); bed(RV-4,s(18)-2,lap(1),'bed',db=1); c(RV,X.splash_big(5),'B',-.3); c(RV+10,X.crowd_cheer(1,1.5),'N',.2,-1); c(RV+24,X.moo(4,'bliss'),'N',.3); c(at(17,.88),X.egret_squawk(0),'S',.5); c(e(17)+2,X.splash_small(8),'S',-.4)
# --- 18 the book; 19-20 clever, lazy, you
c(s(18)+2,tip('A5'),'S',0,1); bed(s(18)+6,s(19)-6,wind_(160,600),'air'); c(pc(18,1)+4,X.wood_tok(1) if hasattr(X,'wood_tok') else X.hook_tok(0),'S',-.4); c(BK,X.hm(4,'question'),'N',-.2,1); c(BK+18,X.moo(2,'ask'),'N',.5,1); c(PEN+2,tip('D6'),'S',.2,1); c(PEN+16,X.chew(1,2),'S',.5); c(at(18,.92),X.hm(2,'happy'),'S',-.2)
c(s(19)-3,X.gong_soft(1),'N',0,-1); c(pc(19,1)+3,seq([(0,X.chopstick_tick(1),1),(.36,X.chopstick_tick(2),1)],.7),'S',.2,1); c(at(19,.40),X.finish_chime(0),'N',.2); c(JMP-4,sh(X.slide_up(2,.4,'D4','D6'),.4),'N',.2); c(LAND,seq([(0,X.thud_light(1),1),(.02,X.wing_boing(2,'A2',.7),.8)],.9),'B',.1); c(LAND+8,X.moo(3,'huff'),'S',.2); c(at(19,.86),snore(1),'S',0,1); c(e(19)+3,X.beads(3,.4,16),'S',.4)
c(YOU-4,X.guess_pop(1,1),'N',.1,1); c(e(20)+6,tip('D6'),'N',.1); c(e(20)+16,X.moo(4,'bliss'),'S',-.2); c(NF_-14,seq([(0,X.tada(1),.6),(0,X.hero_boom(1,'D2'),.4)],.5),'N',0,0); bed(s(19)-4,NF_-2,wind_(180,800),'air')
json.dump([[at(i,a)-1,at(i,a)+9,-6] for i,a in ((0,.2),(0,.55),(0,.85),(3,.92),(1,.5),(3,.6),(4,.15),(6,.4),(7,.3),(8,.7),(10,.5),(11,.55),(12,.5),(7,.93),(13,.95),(14,.6),(15,.45),(15,.6),(16,.35),(17,.5),(18,.6),(19,.4),(20,.5))],open('work/key.json','w'))
finish(mute=M.MUTE,ride=M.RIDE)
