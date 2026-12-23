#!/usr/bin/env python3
"""audio.py: film 6, effects on the picture frames. c(frame, sound, size, left/right -1..1, dB, at=second inside the sound that lands on the frame): S light, N story, B story +1.5, H hero. Music: music6.py. New sounds for this film: rock, granite, rocks_in, plop_big, hull, scrape, tip_ring."""
from score import *
import sfx5 as X,music6 as M
M.film()
OUT={58,66,108,152,163,209,233,281,305,315,358,478,516,541,553,592,611,634,686,707,722,752,797,824,860,886,933,941,995,1012,1025,1050,1109,1192,1214,1248,1262,1283,1331,1404,1449,1469,1507,1514,1557,1602,1681,1693,1739,1772,1838,1893,1903,1955,1998,2018,2036,2080,2109}   # too much of a good thing: written, heard, left out
def c(f,x,z='S',lr=0,db=0,**k): f in OUT or fx(f,x,dict(S='light',N='story',B='story',H='hero')[z],.5+.5*lr,db+(0 if z=='H' else -1.3 if z=='S' else -.6)+1.3*(z=='B'),**k)
def sh(x,d,f=.05): x=x[:int(d*SR)].copy(); n=int(f*SR); x[:480]=(x[:480].T*np.linspace(0,1,480)).T if abs(x[0]).max()>.01 else x[:480]; x[-n:]=(x[-n:].T*np.linspace(1,0,n)).T; return x
def rock(seed=0,size=1.,wood=.5):
    """one granite block: a dull knock (90-160 Hz), a short dry stone clack of six partials that do not fit together, grit, and the boat's planks under it"""
    r=X.rg('rock',seed); d=.34; u=X.T(d); f0=r.uniform(105,150)/size; y=1.1*np.sin(2*np.pi*(f0*u+.5*f0*.02*(1-np.exp(-u/.02))))*np.exp(-u/.045)
    for q in (4.1,6.7,9.3,13.9,18.7,25.): f=f0*q*r.uniform(.93,1.07); y=y+.42*r.uniform(.5,1)*np.sin(2*np.pi*f*u+r.uniform(0,6))*np.exp(-u/(.020*(4.1/q)**.6))
    y+=.55*bp(r.standard_normal(len(u)),1400,7000)*np.exp(-u/.007); y=y+wood*(.6*np.sin(2*np.pi*210*u)+.4*np.sin(2*np.pi*337*u))*np.exp(-u/.05); y*=1-np.exp(-u/.0004); return X.fin(X.room(X.pan(y,.5) if y.ndim==1 else y,'street',.10,True))
def seq(items,d):
    """[(seconds, sound, gain)] on one line of d seconds, stereo"""
    o=np.zeros((int(d*SR),2))
    for t,x,g in items:
        x=np.stack([x,x],1) if x.ndim==1 else x; k=int(t*SR); e=min(len(o),k+len(x)); 
        if e>k: o[k:e]+=g*x[:e-k]
    return o
def rocks_in(n=30,d=1.35,seed=3):
    """a rain of blocks into two hulls, left and right by turns, getting lower as the boats fill"""
    r=X.rg('rin',seed); return seq([(i/n*(d-.35)+r.uniform(0,.012),rock(seed+i%9,1+.35*i/n,.7)*[1.25,.6] if i%2==0 else rock(seed+i%9,1+.35*i/n,.7)*[.6,1.25],r.uniform(.6,1)) for i in range(n)],d)
def plop_big(seed=0): return seq([(0,X.splash_small(seed),.8),(.02,X.plop(seed,('C3','D3','E3','F3')[seed%4]),1.)],.9)
def hull(seed=0,d=.5):
    """a wooden boat bumps something: hollow box"""
    r=X.rg('hull',seed); u=X.T(d); f=r.uniform(82,104); y=sum(a*np.sin(2*np.pi*f*q*u)*np.exp(-u/t) for q,a,t in ((1,1,.12),(2.3,.55,.07),(3.9,.4,.045),(5.7,.25,.03)))+.3*bp(r.standard_normal(len(u)),300,1800)*np.exp(-u/.012); return X.fin(X.room(X.pan(y,.5),'street',.12,True))
def scrape(seed=0,d=.42):
    """stone against wood while the boat squeezes under: stick and slip, rising"""
    r=X.rg('scr',seed); u=X.T(d); p=X.hit(X.pulses(r,34+60*(u/d)**1.4,.10),.0004); y=sum(g*X.reson(p,[q],[8.],[1.]) for q,g in ((260,1.),(610,.8),(1140,.5),(1900,.3)))+.12*bp(r.standard_normal(len(u)),700,4200)*np.sin(np.pi*u/d); y*=np.sin(np.pi*np.clip(u/d,0,1))**.6; return X.fin(X.room(X.pan(y,.5),'street',.10,True))
def tip_ring(n='D6'): return X.small_gong(0,n,.7)
c(0,sh(X.wing_boing(5,'A3',.5),.2),'S',.2,-2)
# --- 1 (0-458): he jumps, rocks rain, the river comes in, everybody laughs; the king
bed(10,86,lambda d:tile(X.lapping_loop(1),d),'bed',db=-3)
c(6,dip(seq([(0,X.shovel_slam(0),.75),(.01,X.splash_huge(0),.9),(.03,hull(0),.8)],1.6),.5,-8),'H',-.1,hush=5); c(25,X.splash_big(1),'N',.5,-2)
fx(41,rocks_in(),'story',.5,-1); c(33,X.cork(2,'D5',False),'S',-.3); c(47,rock(1,1.3),'N',-.5); c(58,rock(2,1.4),'N',.5); c(66,rock(3,1.5),'N',-.4); c(74,rock(4,1.6),'B',.4)
c(80,X.gulp(1),'S',0,1); c(89,dip(X.flood_hit(0),.30,-13),'H',0); c(96,X.bubbles(1,.8),'N',.4,-2); c(108,X.fish_blub(1),'S',-.5)
c(121,X.laugh_small(0,3),'N',-.5); c(137,dip(X.laugh_big(0),.6,-7),'B',.2,-1); c(152,X.splash_small(1),'S',.4); c(163,sh(X.laugh_small(3,2),.6,.2),'N',.6); c(178,sh(X.laugh_small(5,2),.6,.2),'N',-.6,-1); c(196,X.laugh_big(1),'N',.1,-5); c(209,X.ear_flick(0),'S',.5); c(224,X.hm(1,'question'),'S',-.3,1); c(233,X.chew(1,2,2.4),'S',.3,2)
c(243,X.door_knock(3,1),'N',-.4,-1); c(256,X.wrong_honk(1,2),'S',.3); c(268,X.wing_slap(1),'N',.2); c(281,X.laugh_small(7,2),'S',-.5,1); c(293,X.gulp(2),'S',0,1)
c(305,X.small_gong(1,'A4'),'S',-.3); c(315,X.beads(0),'S',.3); c(328,X.umbrella_pop(0),'N',.1); c(334,X.wing_boing(1,'D4',.6),'S',.2); c(350,X.hammer_tap(0),'S',.2,1); c(358,X.hm(2,'happy'),'S',-.3); c(366,X.hammer_tap(1),'S',.2,2)
for k in range(10): c(384+3.9*k+5,sh(rock(20+k,1.15-.05*k,.1),.16),'S',-.6+.13*k,1)
c(424,X.slide_up(1,.24),'S',.2,-1); c(431,tip_ring('D6'),'N',.2,-1); c(440,X.crowd_gasp(0),'N',-.3,-2,at=.32)
# --- 2 (459-983): lying stone, strongest men, buffalo, ditch, second loading, captain
c(459,X.slab_land(1),'B',0); c(466,X.thud_heavy(1),'N',.2,-1); c(478,X.pat_earth(1,2),'S',.4); c(487,X.crowd_push(0,1.25),'N',-.2,-2); c(500,X.stretch(1,.8,False),'S',.3,1); c(516,X.raft_creak(3,.4),'S',-.4,1); c(531,X.thud_heavy(0),'B',0); c(536,X.crowd_grumble(1,.7),'S',-.4,-1); c(541,X.wing_slap(2),'S',.5)
c(553,X.foot_tok(1,2,.2),'S',.3); c(562,X.crowd_push(1,1.0),'N',-.3,-2); c(577,X.moo(0,'bliss'),'N',.3,-2); c(592,X.ear_flick(1),'S',.4,1); c(601,X.slide_down(0,.3,'C5','D4'),'N',-.2,-2); c(611,X.wing_slap(3),'N',-.3)
c(619,X.foot_tok(3,3,.2),'S',-.4,1); c(634,X.hm(6,'happy'),'S',-.2); c(643,X.razor(1,.25,False),'S',.2); c(658,dip(X.shovel_slam(1),.22,-10),'H',0,.3); c(661,X.slab_crack(1),'N',.4,-2); c(666,X.ground_collapse(0,.5),'N',.1,-2)
for k,f in enumerate((671,681,691,701,711)): c(f,X.shovel_dig(k,toss=k%2==0),'N',(-.4,.3)[k%2],1-k*.3)
c(686,X.chew(3,1),'S',.6,2); c(707,rock(6),'S',.5); c(717,X.reel(0,.25),'S',-.4,-1); c(722,X.wing_slap(4),'N',-.2); c(728,X.gulp(0),'S',.2,1)
c(741,dip(X.river_hit(0),.36,-9),'H',0); c(746,X.splash_big(2),'N',-.5,-1); c(752,X.splash_big(3),'N',.5,-2); fx(757,sh(X.wave_roar(1,2.4,.3),1.9,.5),'story',.5,-5); bed(790,858,lambda d:tile(X.lapping_loop(0),d),'bed'); c(769,X.crowd_scream(1,.8),'N',.3,-3); c(781,X.crowd_cheer(0,1.3),'N',-.1,-4); c(797,X.foot_tok(2,3,.2),'S',.3,1); c(812,X.moo(2,'bliss'),'S',.5,1); c(824,X.fish_blub(0),'S',-.4,1)
c(843,X.raft_creak(1),'S',-.3); c(857,hull(1),'B',-.4); c(860,X.splash_small(2),'S',-.4); c(871,X.plop(1,'G3'),'S',.4); c(882,hull(2),'B',.5); c(886,X.wing_boing(2,'F3',.6),'S',.5)
for k,f in enumerate((893,904,912,920)): c(f,seq([(0,rock(30+k,1.2+.1*k),1),(.05,rock(40+k,1.1+.1*k),.7),(.11,rock(50+k,1.3),.5)],.6),'N',(-.5,.5)[k%2],1)
c(928,X.splash_small(4),'S',.5); c(933,X.bubbles(3,.6),'S',-.4); c(941,X.chopstick_tick(0),'S',.2,1); c(954,X.plaque_drop(1,0),'B',.1,1); c(957,X.gong_soft(0,note='D3'),'N',0,-3); c(970,X.wrong_honk(0,1),'S',-.3,1); c(978,X.laugh_small(2,2),'N',.5,-1)
# --- 3 (984-1640): guesses, fish, dawn, rocks out one by one, unpacking, laughter, the buffalo rises
c(995,X.hm(3,'question'),'S',-.5); c(1006,X.guess_pop(0,0),'N',-.4); c(1012,X.beads(3,.4,20),'S',-.4,2); c(1025,X.hm(4,'flat'),'S',.5); c(1038,X.guess_pop(0,1),'N',.4); c(1050,X.crowd_grumble(0,.7),'S',.3)
c(1070,X.foot_tok(5,4,.16),'S',.6,1); c(1080,X.foot_tok(6,3,.16),'S',.4,1); c(1097,X.schlonk(1,1),'N',.2,at=.11); c(1101,X.splash_small(5),'N',.2,-2); c(1109,X.drip(0),'S',.2,2); c(1118,X.heads_turn(1,7,.4),'N',0,-1); c(1131,X.drip(1,'A4'),'S',.2,2); c(1143,X.hm(5,'question'),'S',.2); c(1151,X.drip(2,'D4'),'S',-.2,2)
c(1166,X.guess_pop(1,2),'N',.1); c(1168,X.fish_blub(2),'B',.1); c(1182,X.wing_flap(3,3),'S',-.2); c(1192,X.bubbles(2,.4),'S',.2)
bed(1062,1162,lambda d:tile(X.lapping_loop(4),d),'air',db=3); bed(272,300,lambda d:tile(X.lapping_loop(4),d),'air',db=3); bed(1198,1424,lambda d:tile(X.lapping_loop(2),d),'bed'); c(1203,X.egret_squawk(1),'S',-.6,-1); c(1214,X.raft_creak(2),'S',.3); 
for k,f in enumerate((1229,1243,1254)): c(f,scrape(k),'N',(-.4,.4,0)[k],1)
c(1248,X.crowd_push(3,.5),'S',-.3); c(1262,X.splash_small(6),'S',.5); c(1271,hull(3),'B',0); c(1283,X.hm(7,'happy'),'S',-.3)
for k,(a,b) in enumerate(((1309,1323),(1341,1355),(1360,1374),(1379,1393))): c(a-2,rock(60+k,1-.05*k,.3),'N',(-.4,.4)[k%2]); c(b,plop_big(k),'B',(-.6,.6)[k%2],-.5); k<3 and c(a+8,X.raft_creak(5+k,.35),'S',0,-1)
c(1331,X.gulp(3),'S',0,1); c(1400,X.raft_creak(9,.3),'S',-.3,1); c(1404,X.wing_boing(4,'A4',.3),'S',.2,1); c(1409,X.raft_creak(10,.3),'S',.3,1); c(1418,X.raft_creak(11,.3),'S',0,2); c(1424,seq([(0,rock(70,.9,.9),1),(0,X.hook_tok(0),.8)],.5),'B',0,1); c(1427,X.egret_squawk(2),'N',.3,-2)
c(1441,X.door_knock(5,1),'S',-.4,1); c(1449,X.hm(8,'flat'),'S',.4); c(1461,plop_big(1),'N',.5,-1); c(1477,plop_big(2),'N',-.5,-1); c(1469,X.laugh_small(4,2),'S',-.4,1)
c(1486,X.laugh_small(0,3),'N',.4); c(1496,dip(X.laugh_big(2),.9,-6),'B',0); c(1507,X.splash_small(3),'S',.5); c(1514,sh(X.laugh_small(6,2),.6,.2),'N',-.6); c(1526,X.laugh_big(3),'N',.3,-5); c(1541,X.laugh_stop(0,(.3,.55,.8,1.05,1.3)),'N',.1,-3); c(1557,X.splash_small(7),'S',.4,-1); c(1577,X.chew(2,2,2.2),'S',.2,3); c(1592,X.ear_flick(2),'S',.3,2)
c(1602,X.raft_creak(12,.25),'S',0,1); c(1609,dip(seq([(0,X.logs_bump(1),.8),(.02,X.hero_boom(0,'D2'),.9),(.05,X.raft_creak(4,1.0),.8)],1.7),.6,-8),'H',0); c(1616,X.splash_big(4),'N',.4,-1); c(1622,X.moo(1,'calm'),'B',.1); c(1631,X.crowd_gasp(1),'N',-.3,-1,at=.32)
# --- 4 (1641-2133): the cut-away, strongest men, out on the river
c(1642,X.lens_gulp(1),'S',0); c(1648,seq([(k*.035,rock(80+k,1,.2),.8) for k in range(6)],.6),'N',-.4); c(1651,tip_ring('A5'),'S',-.4,1); c(1664,seq([(k*.035,rock(90+k,1,.2),.8) for k in range(6)],.6),'N',.4); c(1667,tip_ring('D6'),'S',.4,1); c(1681,X.gulp(4),'S',0,1); c(1693,X.stretch(2,.5,False),'S',.2); c(1706,X.cork(1,'A3'),'S',-.3)
for k,f in enumerate((1721,1732,1747)): c(f,plop_big(k),'N',(-.5,.5,0)[k]); c(f+2,rock(100+k,1.4),'N',(-.4,.4,.1)[k],-1)
c(1739,X.bubbles(4,.6),'S',.3); c(1760,seq([(0,X.thud_heavy(2),1),(.01,hull(4),.8)],1.),'B',0,1.5); c(1772,X.wing_slap(5),'S',.4,1)
for k in range(8): f=1783+13.2*k; c(f,rock(110+k,1.15-.06*k,.3),'N',(-.5,.5)[k%2],-1); c(f+7,X.plop(k,('D3','E3','F#3','G3','A3','B3','C#4','D4')[k]),'S',(.6,-.6)[k%2],1)
bed(1776,1884,lambda d:tile(X.lapping_loop(3),d),'bed',db=1); c(1838,X.raft_creak(13,.6),'S',.1); c(1864,X.raft_creak(14,.5),'S',-.1,1)
c(1883,seq([(0,X.slab_crack(2,True),1),(.02,X.schlonk(2,2)[int(.09*SR):],.7)],1.2),'B',0,1.5); c(1893,X.trickle(0,.6),'S',.3); c(1903,X.raft_creak(15,.5),'S',-.2); c(1924,X.drip(3,'D5'),'S',.3,2); c(1933,X.drip(4,'A4'),'S',-.3,2); c(1943,X.finish_chime(1),'N',0,-2); c(1955,X.crowd_gasp(2),'S',.2,at=.32)
for k,f in enumerate((1974,1980,1985)): c(f,X.schlonk(3+k,k),'N',(-.5,0,.5)[k],-1,at=.11)
c(1998,X.gulp(5),'S',-.4,1); c(2010,X.crowd_grumble(2,.6),'S',.2); c(2018,X.stretch(3,.35,False),'S',-.3); c(2029,X.beam_click(0),'N',.2,1); c(2036,X.beam_click(1),'S',.2,2)
bed(2044,2132,lambda d:tile(X.lapping_loop(1),d),'bed',db=1); c(2044,X.splash_big(5),'B',-.4); c(2052,X.crowd_cheer(1,1.6),'N',.2,-3); c(2061,plop_big(0),'S',.5); c(2071,X.moo(4,'bliss'),'N',.4,-2); c(2080,X.splash_small(8),'S',-.5); c(2091,hull(5),'N',-.2); c(2101,X.egret_squawk(0),'S',.6); c(2109,X.foot_tok(4,2,.14),'S',-.2,2); c(2114,X.wing_boing(5,'A3',.7),'N',0); c(2121,X.slide_up(2,.4),'S',.1)
json.dump([[242,293,-3],[1881,1900,-8],[1941,1955,-6],[1690,1700,-5]],open('work/key.json','w'))
finish(mute=M.MUTE,ride=M.RIDE)
