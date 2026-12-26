#!/usr/bin/env python3
"""audio9.py: effects of "Castle in One Night" on the picture hits. c(frame, sound, size, left/right -1..1, dB, at=second inside the sound that lands on the frame): S light, N story, B story +1.5, H hero. Music: music9.py. New here: axe, falling cedar, forest wave, wrapped hammers, laughter that stops, paper wall."""
import json
from score import *
import sfx5 as X,music9 as M
from line9 import *
M.film()
def c(f,x,z='S',lr=0,db=0,**k): 0<=f<NF_-4 and fx(f,x,dict(S='light',N='story',B='story',H='hero')[z],.5+.5*lr,db+(0 if z=='H' else -2.2 if z=='S' else -1.6)+1.3*(z=='B'),**k)
def sh(x,d,f=.05): x=x[:int(d*SR)].copy(); n=min(len(x)//2,int(f*SR)); x[-n:]=(x[-n:].T*np.linspace(1,0,n)).T; return x
def seq(items,d):
    o=np.zeros((int(d*SR),2))
    for t,x,g in items:
        x=np.stack([x,x],1) if x.ndim==1 else x; k=int(t*SR); q=min(len(o),k+len(x)); 
        if q>k: o[k:q]+=g*x[:q-k]
    return o
st_=lambda y,room='street',w=.10: X.fin(X.room(X.pan(y,.5),room,w,True))
def chop(seed=0):
    """axe in a trunk: blade click, hollow trunk 95 and 210 Hz, a long split that runs up the wood"""
    r=X.rg('chp',seed); u=X.T(.8); y=1.2*np.sin(2*np.pi*95*u)*np.exp(-u/.09)+.8*np.sin(2*np.pi*212*u)*np.exp(-u/.05)+.7*bp(r.standard_normal(len(u)),1200,6500)*np.exp(-u/.006); p=np.zeros(len(u)); k=(r.uniform(.03,.5,46)*SR).astype(int); p[k]=r.uniform(.3,1,46); w=X.T(.02); y+=1.1*np.convolve(p,bp(r.standard_normal(len(w)),700,4200)*np.exp(-w/.004))[:len(u)]*np.exp(-u/.22); return st_(y)
def tree(seed=0,d=1.0):
    """a cedar goes over: fibres tick faster and faster, then trunk and branches hit the ground (at about .55 d)"""
    r=X.rg('tre',seed); n=int(d*SR); u=np.arange(n)/SR; a=.55*d; p=np.zeros(n); k=(a*(1-r.uniform(0,1,34)**2.2)*SR).astype(int); p[np.clip(k,0,n-1)]+=r.uniform(.2,1,len(k)); w=X.T(.03); y=.8*np.convolve(p,bp(r.standard_normal(len(w)),420,2600)*np.exp(-w/.006))[:n]; v=np.maximum(0,u-a); on=(u>=a); y+=on*(1.5*np.sin(2*np.pi*(62*v+20*.05*(1-np.exp(-v/.05))))*np.exp(-v/.12)+.55*bp(r.standard_normal(n),260,2200)*np.exp(-v/.16)*(1-np.exp(-v/.01))); return st_(y)
def wave(n=16,d=2.2,seed=0,l=-1):
    """the forest falls in a wave from one side to the other"""
    r=X.rg('wav',seed); o=[]
    for i in range(n): q=i/n; x=tree(seed*20+i,.8); p=.5+.5*l*(1-2*q); o.append((q*(d-.9)+r.uniform(0,.03),x*[1.3*np.cos(p*np.pi/2),1.3*np.sin(p*np.pi/2)],.55+.45*np.sin(np.pi*min(1,q*1.2+.1))))
    return seq(o,d)
def muffle(seed=0): r=X.rg('muf',seed); u=X.T(.22); f=r.uniform(150,190); return st_(np.sin(2*np.pi*f*u)*np.exp(-u/.035)+.5*np.sin(2*np.pi*f*2.3*u)*np.exp(-u/.02)+.25*lp(r.standard_normal(len(u)),700)*np.exp(-u/.02))
def works(d,seed=0,soft=True):
    """a building site that must not be heard: wrapped hammers, tiptoe, a saw that stops at once"""
    r=X.rg('wks',seed); o=[(t,muffle(i%12)*[r.uniform(.4,1.2),r.uniform(.4,1.2)],r.uniform(.3,.9)) for i,t in enumerate(np.sort(r.uniform(0,d,int(d*(9 if soft else 13)))))]
    if not soft: o+=[(t,X.hammer_tap(i,i%3),r.uniform(.15,.4)) for i,t in enumerate(np.sort(r.uniform(0,d,int(d*5))))]
    return seq(o,d+.3)[:int(d*SR)]
def night(d,seed=1):
    """crickets, very thin"""
    r=X.rg('nig',seed); n=int(d*SR); u=np.arange(n)/SR; return np.stack([sum(np.sin(2*np.pi*f*u)*(np.sin(2*np.pi*q*u+p)>.3)*(np.sin(2*np.pi*.9*u+p*2)>-.2) for f,q,p in ((4100+90*c_,21,0),(3650,17,2+c_))) for c_ in (0,1)],1)*.3+.05*bp(r.standard_normal(n),200,900)[:,None]
def snore(seed=0): r=X.rg('sno',seed); u=X.T(.8); f=70+18*np.sin(np.pi*u/.8); y=bp(np.tanh(4*np.sin(2*np.pi*np.cumsum(f)/SR))*(.6+.4*np.sin(2*np.pi*24*u)),120,900)*np.sin(np.pi*u/.8); return st_(y)
def paper(seed=0):
    """a light wooden frame claps down on two horns"""
    return seq([(0,X.column_thump(seed,'D2'),.7),(0,X.log_knock(1,'D4'),.8),(.07,X.log_knock(2,'A3'),.55),(.13,X.log_knock(3,'F4'),.35),(.02,X.wing_boing(1,'D3',.8),.5)],1.1)
def feet(n,d,seed=0): return seq([(d*k/n,X.foot_tok(seed+k,1),.7+.3*(k%2)) for k in range(n)],d+.3)
wind_=lambda a,b:(lambda d:wind(d,a,b))
# --- 0-2 hook
bed(0,POP-8,night,'air'); c(1,X.hm(2,'question'),'S',.1,-1)
c(HIT,dip(seq([(0,chop(1),1.),(0,X.hero_boom(1,'D2'),.55),(.01,X.log_knock(2,'D3'),.5)],1.5),.5,-7),'H',.1,hush=5)
c(HIT+11,wave(18,(POP-HIT-6)/30,1,-1),'B',0,1.5); c(HIT+20,X.moo(3,'ask'),'S',-.5); c(HIT+34,X.slab_land(2),'N',-.4); c(HIT+46,X.slab_land(3),'N',.4); c(HIT+58,X.thud_heavy(1),'N',.1); c(HIT+30,X.egret_squawk(2),'S',.5)
c(POP,dip(seq([(0,X.slab_land(4),.7),(.0,X.tada(0),.55),(0,X.hero_boom(2,'D2'),.6)],1.6),.5,-7),'H',0,-1.5)
for k in range(4): c(POP+5+5*k,X.wing_boing(k,('D3','F3','A3','D4')[k],.4),'S' if k<3 else 'N',(-.4,.4,-.2,.1)[k])
c(POP+27,X.finish_chime(1),'N',.2); c(POP+38,X.roof_tiles(1,9,.05),'S',-.4); c(POP+50,X.bird_ask(1),'S',.5); bed(POP+6,D1+8,wind_(180,800),'air')
g=D1+14; c(D1+2,X.slide_down(1,.45,'D6','A4'),'S',0); c(g,X.crowd_gasp(3),'B',0,1.5,at=.15); c(g+9,X.stretch(1,.3,False),'S',-.3)
for i in range(3): c(g+22+2*i,X.ladle_pot(i,('C#5','E5','G5')[i],.7),'N' if i==0 else 'S',(-.4,.4,.6)[i])
c(at(2,.72),X.hm(3,'question'),'N',.1); c(e(2)+3,X.gulp(1),'S',-.2,1)
# --- 3-5 army, gate, feast, fish
bed(s(3)-4,BONK-6,lambda d:tile(X.market_loop(0),d),'bed',db=-2); c(s(3)-2,X.gong_soft(1),'N',-.2,-1)
for k,f in enumerate(np.arange(s(3)+8,BONK-10,9)): c(f,feet(3,.2,k),'S',(-.5,.5)[k%2])
c(at(3,.30),X.moo(1,'calm'),'S',-.4); c(at(3,.52),X.crowd_push(0,.7),'S',.4)
c(BONK,dip(seq([(0,X.column_thump(1,'A1'),1.),(.0,X.door_knock(1,1),.8),(.02,X.wing_boing(2,'A2',.9),.6),(.02,X.log_knock(1,'A3'),.5)],1.3),.4,-7),'H',-.1,-1); c(BONK+10,X.beads(1,.4,24),'S',.3); c(BONK+20,X.wobble_board(1,.5),'S',.2); c(BONK+26,X.moo(2,'huff'),'S',-.6)
c(s(4)-6,X.wing_flap(1,3),'S',-.4); c(s(4)+1,dip(X.laugh_big(0),.55,-6),'B',.1); c(at(4,.42),X.chopstick_tick(1),'S',-.5); c(at(4,.55),X.slurp(1),'N',.5); c(at(4,.80),X.laugh_small(3,3),'N',-.4); c(e(4)+3,X.chew(1,2),'S',.4)
c(s(5)-1,X.reel(1,.7),'N',.4); c(at(5,.36),X.fish_blub(1),'S',.3); c(at(5,.60),X.hm(5,'question'),'N',-.2,1); c(at(5,.86),X.fish_blub(2),'S',.4); c(e(5)+2,X.laugh_small(5,3),'N',.4); bed(s(5),s(6)-6,lambda d:tile(X.lapping_loop(1),d),'bed',db=-3)
# --- 6-7 mountain, only trees
bed(s(6)-6,s(7),wind_(200,900),'air')
for k,f in enumerate(np.arange(s(6)-2,s(7)-8,10.5)): c(f,X.thud_light(k%5),'S',(-.25,.25)[k%2],-1)
c(at(6,.12),X.hm(6,'happy'),'N',.1); c(at(6,.50),X.moo(4,'calm'),'N',-.3); c(at(6,.80),X.egret_squawk(1),'S',.5); c(e(6)+3,X.ear_flick(1),'S',-.3)
c(s(7)+5,X.foot_tok(1,2,.12),'S',.3); c(at(7,.34),X.hm(3,'question'),'N',.3); c(Z1+3,sh(X.stretch(2,.6,False),.6),'S'); c(Z1+27,X.wing_boing(1,'D4',.4),'N',-.3,1); c(Z1+38,X.moo(2,'bliss'),'S',.3); c(s(8)-5,X.cork(1,'A4'),'S',-.3); bed(s(7),s(8),wind_(200,700),'air')
# --- 8-9 days fly, they laugh more
for k,f in enumerate(np.linspace(s(8)+2,s(9)-10,5)): c(f,X.ladle_pot(k,('D5','F5','G5','A5','C6')[k],.4),'S',(-.5,-.4,-.5,.5,.4)[k])
c(at(8,.35),X.bird_ask(2),'S',.5); c(at(8,.70),snore(1),'S',-.3); c(s(9)-2,dip(X.laugh_big(1),.7,-5),'B',0,1.5); c(at(9,.75),X.laugh_small(2,3),'S',.6); c(e(9)+2,X.laugh_stop(1,(.35,.6,.8)),'N',-.3)
# --- 10-11 the night
bed(s(10)-8,s(11)-10,night,'bed',db=-3); c(s(10)-7,snore(2),'N',.2); c(F0:=s(10)+4,tree(5,1.0),'N',-.5,at=.4)
d=(s(11)-s(10)-2)/30; c(s(10)+9,wave(int(12*d)+4,d+.8,2,1),'B',0,3); c(at(10,.45),X.slab_land(3),'N',-.5); c(at(10,.75),X.thud_heavy(2),'N',.5); c(e(10)+3,X.slab_crack(1,True),'N',.1)
c(s(11)-1,dip(seq([(0,X.hero_boom(2,'D2'),1.),(.0,X.gong_hard(1),.6),(.02,X.tada(1),.4)],2.),.5,-8),'H',0,-.5,hush=6); c(at(11,.35),X.finish_chime(0),'N',.3); c(at(11,.62),X.wing_flap(1,6),'S',-.4); c(at(11,.8),X.bird_ask(1),'S',.5); c(e(11)+2,X.wing_flap(2,4),'S',.3); bed(s(11)+8,s(12),wind_(180,800),'air')
# --- 12-13 silence
c(s(12)-3,X.laugh_stop(2,(.12,)),'N',0); c(s(12)+12,X.ladle_pot(3,'C#5',.9),'B',-.2,2); c(s(12)+22,X.beads(2,.4,14),'S',-.3); c(at(12,.9),X.gulp(2),'N',.1,2); c(s(13)+1,X.hm(7,'flat'),'N',.1); c(OV-2,X.crowd_gasp(1),'N',-.2); c(at(13,.62),X.moo(1,'bliss'),'S',-.5); c(at(13,.84),X.tada(0),'S',.4,-2)
# --- 14-15 no magic, forty thousand
for k in range(4): c(s(14)+k*10,X.chopstick_tick(k),'S',(-.2,.2)[k%2],1)
c(at(14,.75),X.guess_pop(1,1),'N',.1); c(s(15)-22,sh(X.slide_up(2,.6,'D4','D6'),.6),'S',0); a,b=s(15)-14,s(16)-6; bed(a,b,lambda d:works(d,1),'bed',db=3); c(s(15)+2,X.raft_creak(1),'N',.4); c(at(15,.36),feet(6,.6,2),'N',.3); c(at(15,.52),X.steam(1,.35,1),'N',-.2,1); c(at(15,.60),X.moo(3,'huff'),'N',-.4); c(at(15,.80),X.plank_pull(1,.5),'S',.5); c(e(15)+3,X.log_tune(1,2),'S',-.4)
# --- 16 eighty days
bed(s(16)-6,s(17)-12,lambda d:works(d,2,False),'bed',db=4); n=8
for k in range(n): f=s(16)+(s(17)-22-s(16))*k/(n-1); c(f,(X.slab_land,X.column_thump,X.logs_bump)[k%3](k%5),'N',(-.5,.5,-.1)[k%3],1); c(f+5,X.wing_boing(k,('D3','F3','G3','A3','C4','D4','F4','G4')[k],.3),'S',(.4,-.4)[k%2])
c(s(17)-16,X.roof_tiles(2,12,.045),'N',.2); c(s(17)-7,X.finish_chime(1),'N',0)
# --- 17 the gate
bed(s(17)-4,s(18)-4,wind_(180,700),'air'); c(OP-7,sh(X.door_creak(1,.9),.9),'B',-.2,1); c(OP+12,X.column_thump(2,'A1'),'N',.1); c(at(17,.50),feet(5,.8,4),'S',.3); c(at(17,.44),X.crowd_cheer(0,1.1),'N',-.5); c(at(17,.72),X.hm(7,'flat'),'N',.2); c(at(17,.80),X.moo(4,'bliss'),'S',-.5); c(e(17)+4,X.beads(3,.4,16),'S',.3)
# --- 18 then and now
bed(s(18)-4,s(19)-6,wind_(160,900),'air'); c(s(18),X.gong_soft(2),'N',0,-1); c(J1-6,X.heap_slump(1,1.0),'N',.2); c(at(18,.62),X.bird_ask(3),'S',-.5); c(at(18,.76),X.slab_land(1),'S',.1); c(at(18,.90),X.chew(2,3),'N',.4)
# --- 19 legend
c(s(19)+2,X.hm(2,'happy'),'S',.3); c(PF-10,sh(X.door_creak(3,.5),.5),'N',-.1); c(PF,sh(X.slide_down(2,.45,'D6','D4'),.45),'N',0); c(PL,dip(paper(1),.4,-6),'H',-.2,-1.5); c(PL+12,X.moo(2,'ask'),'N',-.4,1); c(e(19)+4,X.wobble_board(2,.5),'S',.2)
# --- 20-21 clever? liar? you?
c(s(20)-1,X.crowd_cheer(1,1.),'N',-.5,1); c(at(20,.28),X.laugh_small(3,2),'S',-.4); c(ZM,X.crowd_grumble(1,.9),'N',.5,1); c(ZM+8,X.wrong_honk(1,1),'S',.5); c(at(20,.92),X.hm(4,'question'),'S',.1)
c(s(21)-2,X.guess_pop(2,2),'N',.1,1); c(e(21)+5,X.chew(1,3),'N',-.3,1); c(e(21)+18,X.moo(1,'bliss'),'S',-.3); c(NF_-30,seq([(0,X.tada(1),.6),(0,X.hero_boom(1,'D2'),.5)],1.),'H',0,-3,hush=0); bed(e(21)+4,NF_-2,wind_(180,800),'air')
json.dump([[int(at(i,a))-1,int(at(i,a))+9,-7] for i,a in ((0,.5),(1,.55),(2,.6),(5,.2),(7,.2),(10,.4),(11,.5),(13,.1),(14,.1),(15,.2),(16,.35),(17,.2),(18,.2),(19,.1),(20,.1),(21,.1))],open('work/key.json','w'))
finish(mute=M.MUTE,ride=M.RIDE)
