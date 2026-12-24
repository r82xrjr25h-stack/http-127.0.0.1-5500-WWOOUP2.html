#!/usr/bin/env python3
"""audio.py: film 7, effects on the picture frames. c(frame, sound, size, left/right -1..1, dB, at=second inside the sound that lands on the frame): S light, N story, B story +1.5, H hero. Music: music7.py. New sounds for this film: thunder, sneeze, clinks, fire, coins (rock, hull, plop_big, tip_ring are from film 6)."""
from score import *
import sfx5 as X,music7 as M
M.film()
OUT={48,497,149,183,234,303,338,356,393,416,449,478,520,541,564,640,711,720,757,772,804,866,887,912,976,1026,1062,1112,1158,1192,1300,1311,1334,1398,1416,1440,1481,1520,1598,1636,1669,1726,1731,1755,1762,1817,1833,1893,1931,1991}   # written, heard, left out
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
def thunder(seed=0,d=1.5):
    """a crack and a roll: broken noise clicks, then low rumble that comes in three swells"""
    r=X.rg('thu',seed); u=X.T(d); y=1.0*bp(r.standard_normal(len(u)),900,6000)*np.exp(-u/.035); g=np.exp(-u/.5)*(1+.7*np.sin(2*np.pi*3.1*u+seed))*np.minimum(1,u/.02); y=y+3.2*bp(r.standard_normal(len(u)),45,240)*g+.7*np.sin(2*np.pi*52*u)*np.exp(-u/.22); return X.fin(X.room(X.pan(np.tanh(1.2*y),.5),'street',.18,True))
def sneeze(seed=0):
    """the volcano: a drawn breath of steam, then POOF, low and round, and pebbles coming down"""
    r=X.rg('snz',seed); d=1.3; u=X.T(d); y=1.2*np.sin(2*np.pi*(70*u+60*.05*(1-np.exp(-u/.05))))*np.exp(-u/.16)+.9*bp(r.standard_normal(len(u)),220,2600)*np.exp(-u/.10)*(1-np.exp(-u/.004)); o=seq([(0,X.pan(X.fin(y),.5),1.)]+[(.45+.055*k+.02*r.uniform(),rock(200+k,.7,.1),.35) for k in range(12)],d); return o
def clinks(n=16,d=.95,seed=0):
    """mud turns to stone: small dry stone clicks that climb"""
    r=X.rg('clk',seed); L=[]
    for k in range(n): t=(k/n)**.9*(d-.12); u=X.T(.12); f=700*2**(1.6*k/n); y=sum(a*np.sin(2*np.pi*f*q*u)*np.exp(-u/z) for q,a,z in ((1,1,.022),(2.7,.6,.012),(5.1,.35,.007)))+.4*bp(r.standard_normal(len(u)),2000,8000)*np.exp(-u/.004); L.append((t,X.pan(y,.3+.4*(k%2)),.6+.4*k/n))
    return X.fin(X.room(seq(L,d+.1),'street',.12,True))
def flame(seed=0,d=1.5):
    """the fire catches: a soft low FOOMP and crackle"""
    r=X.rg('flm',seed); u=X.T(d); y=1.3*np.sin(2*np.pi*(62*u+50*.06*(1-np.exp(-u/.06))))*np.exp(-u/.20)*(1-np.exp(-u/.008))+.5*bp(r.standard_normal(len(u)),120,700)*np.exp(-u/.30)*(1-np.exp(-u/.02)); p=np.zeros(len(u)); q=r.uniform(.05,d,46); p[(q*SR).astype(int).clip(0,len(u)-1)]=r.uniform(.3,1.,46); k=X.T(.012); y+=1.1*np.convolve(p,bp(r.standard_normal(len(k)),1200,7000)*np.exp(-k/.003))[:len(u)]; return X.fin(X.room(X.pan(y,.5),'street',.10,True))
def fireloop(d,seed=3):
    r=X.rg('flp',seed); n=int(d*SR); m=int(d*17); p=np.zeros(n); p[r.integers(0,n,m)]=r.uniform(.2,1.,m); k=X.T(.012); return np.convolve(p,bp(r.standard_normal(len(k)),900,6000)*np.exp(-k/.003))[:n]+.12*bp(r.standard_normal(n),90,420)
def coins(n=7,dt=.09,seed=0): return seq([(k*dt,X.small_gong(seed+k,('E6','G6','D6','B6')[k%4],.35),.8) for k in range(n)],n*dt+.4)
lap=lambda k: (lambda d:tile(X.lapping_loop(k),d))
c(0,sh(X.wing_boing(5,'A3',.5),.2),'S',.2,-2)
# --- 1 (0-402): bow dive, plug away, everybody parks, sailors, dry hold, "Wrong way!", the bread
bed(10,133,lap(1),'bed',db=-2); c(6,dip(seq([(0,X.splash_huge(0),1.),(.02,hull(0),.9),(.04,X.raft_creak(4,1.0),.5)],1.7),.5,-8),'H',-.1,hush=5); c(25,X.thud_light(1),'N',.1); c(34,X.egret_squawk(1),'S',.6)
c(48,X.raft_creak(2),'S',-.4); c(62,X.wing_boing(1,'D4',.4),'S',0,-1); c(70,X.slide_up(1,.2),'S',.2,-2); c(81,X.wing_slap(1),'N',.3); c(88,X.plop(1,'D3'),'B',.4)
for k,f in enumerate((92,96,101,104,106)): c(f,(X.raft_creak(6+k,.35),hull(1),hull(2),X.splash_small(1),hull(3))[k],'SNNSN'[k],(-.3,.5,.6,.2,.7)[k])
c(118,X.chew(1,2,2.4),'N',.1,1); c(127,X.moo(2,'bliss'),'S',.1)
c(136,dip(X.laugh_big(0),.6,-7),'B',-.3,-1); c(149,X.wing_slap(3),'S',.4); c(157,X.laugh_small(0,3),'N',.4); c(172,sh(X.laugh_small(3,2),.6,.2),'N',-.5); c(183,X.laugh_small(5,2),'S',.5)
c(197,X.drip(0),'S',.4,1); c(205,X.drip(2,'D4'),'S',-.4); 
for k,f in enumerate((215,221,227)): c(f,X.hook_tok(k),'N',.2,1)
c(234,X.hm(6,'happy'),'S',-.2)
c(243,X.wrong_honk(1,2),'N',.3); c(258,sh(X.laugh_small(7,2),.5,.2),'S',-.5); c(282,X.slide_up(2,.25),'S',.2); c(290,X.finish_chime(1),'S',.2,-2); c(297,plop_big(1),'B',-.2,1); c(303,X.bubbles(1,.5),'S',-.2)
bed(304,402,lap(0),'bed',db=-2); c(309,X.crowd_cheer(0,1.0),'S',.2); 
for k,f in enumerate((318,328,338,348)): c(f,X.pat_earth(k,1),'S',(-.5,.5)[k%2],1)
c(356,hull(4),'S',-.4); c(371,X.hm(4,'flat'),'S',.4,1); c(378,hull(5),'N',.5); c(385,X.hm(3,'question'),'S',-.5,1); c(393,hull(2),'N',-.3)
# --- 2 (402-1045): storm eats bread, fat fish, price list, famous ship, needle, buffalo, towers, Admiral, guesses
c(404,thunder(1),'B',-.4,1); bed(404,444,lambda d:X.wave_roar(1,max(2.4,d),.4),'bed',db=2); c(416,X.crowd_scream(1,.7),'S',.4)
for k,f in enumerate((421,425,429,433)): c(f,X.gulp(k),'N',(.2,-.2)[k%2],1)
c(441,seq([(0,X.gulp(4),1),(.18,X.moo(3,'calm'),.6)],.9),'B',0,-1); c(449,X.lens_gulp(1),'S')
c(456,X.fish_blub(1),'N',-.2); c(462,X.gulp(2),'N',.1); c(470,X.wing_boing(3,'F3',.6),'B',0); c(478,X.bubbles(3,.5),'S',.4)
c(488,X.reel(0,.9),'N',.1); c(497,coins(8,.09,1),'S',-.3,1); c(511,coins(6,.09,4),'S',.3,1); c(493,X.foot_tok(7,8,.10),"N",.1); c(518,X.wing_boing(6,"D4",.4),"S",.1); c(520,X.wing_slap(2),'S',.2); c(529,X.gong_soft(0,note='D3'),'N',0,-2); c(541,X.crowd_grumble(1,.7),'S',-.4); 
for k,f in enumerate((556,564,571)): c(f,X.ear_flick(k),'S',(-.4,.4)[k%2],2)
c(577,X.hm(8,'flat'),'S',0,1)
bed(584,759,lap(2),'bed',db=-2); c(588,X.raft_creak(5,.4),'S',-.3); c(600,X.beads(0),'S',.3); c(609,X.slide_up(3,.3),'S',.2); c(622,X.bird_ask(0),'S',.3,1); c(630,X.raft_creak(12,.8),'N',0); c(640,X.hm(2,'happy'),'S',0,1); c(648,X.wing_flap(2,3),'S',-.4)
c(664,X.finish_chime(2),'S',.3,-1); c(676,X.crowd_cheer(1,1.2),'N',-.3,-2); c(698,tip_ring('A5'),'N',.4); c(711,tip_ring('D6'),'S',.4); c(720,X.foot_tok(1,2,.2),'S',.2,1)
c(735,X.moo(0,'bliss'),'B',.1,-1); c(742,X.stretch(1,.5,False),'S',-.3,1); c(748,X.ear_flick(1),'S',.4,1); c(757,X.slide_down(0,.25,'C5','D4'),'S',-.3); c(762,X.wing_slap(4),'N',-.2,-1); c(772,X.foot_tok(3,3,.18),'S',.3,1)
for k,f in enumerate((788,797,812)): c(f,seq([(0,X.schlonk(k,k)[int(.09*SR):],.8),(.01,X.column_thump(k,('G1','B1','D2')[k]),1.),(.12,X.splash_small(k),.5)],1.1),'B',(-.4,.4,0)[k],1.5)
c(804,X.raft_creak(9,.4),'S',.2); c(818,X.moo(1,'calm'),'S',.1); c(826,X.chew(3,1),'S',.2,2)
c(840,X.hammer_tap(0),'S',.2,1); c(850,X.plaque_drop(1,0),'B',.1,2); c(856,X.wing_boing(4,'A4',.3),'S',.1); c(866,X.beads(3,.4,20),'S',.3); c(876,X.hm(7,'happy'),'S',.1)
c(887,X.foot_tok(5,3,.16),'S',-.4,1); c(899,X.guess_pop(0,0),'N',-.3); c(912,X.crowd_grumble(0,.6),'S',.4); c(935,X.guess_pop(0,1),'N',.3); c(946,X.fish_blub(0),'S',.3,1)
c(960,X.foot_tok(6,5,.13),'N',.6); c(976,X.wing_slap(5),'S',.3); c(991,X.finish_chime(3),'S',.2,-1); c(1004,X.heads_turn(1,7,.4),'N',0); c(1019,X.guess_pop(1,2),'N',0); c(1026,X.chew(2,1),'S',-.4,2); c(1034,X.drip(1,'A4'),'S',.2,2)
# --- 3 (1045-1500): Down!, calm, plug, sinking, low, laughter, it stops
c(1048,X.hm(5,'question'),'S',.1); c(1062,X.foot_tok(2,2,.2),'S',.3); c(1076,X.shovel_slam(1),'N',0,-1); c(1080,dip(X.laugh_big(2),.5,-8),'B',-.1,-1)
bed(1094,1132,lap(4),'bed'); c(1097,X.egret_squawk(2),'S',.6,-1); c(1112,X.raft_creak(1),'S',-.2); 
c(1134,X.stretch(2,.45,False),'N',-.1); c(1141,X.stretch(3,.3,False),'S',.1,1); c(1149,seq([(0,X.cork(1,'A3',False),1.),(.015,X.plop(2,'C3'),.9)],.8),'H',0,-1); c(1158,X.drip(3,'D5'),'S',.3,2); c(1168,X.gurgle(1,.35),'S',0,1)
c(1176,dip(X.flood_hit(0),.5,-9),'B',0,2); c(1185,X.crowd_gasp(0),'S',.3,at=.32); c(1192,X.trickle(1,.8),'S',-.3)
bed(1186,1290,lambda d:tile(X.lapping_loop(1),d),'bed',db=1); c(1204,X.raft_creak(4,.95),'N',-.3); c(1216,X.gurgle(2,.8),'N',.2)
for k,(f,x) in enumerate(((1229,X.splash_small(3)),(1235,X.bubbles(4,.8)),(1253,X.plop(3,'E3')),(1258,X.bubbles(5,.6)),(1264,plop_big(2)),(1267,plop_big(3)))): c(f,x,'NSNSNN'[k],(.1,-.4,0,.4,-.5,.5)[k])
c(1284,X.chew(1,2,2.4),'N',0,1); c(1300,X.drip(4,'A4'),'S',.4,1); c(1311,X.ear_flick(2),'S',.3,1); c(1322,X.hm(1,'question'),'S',0); c(1334,X.chew(3,1),'S',0,3)
c(1343,X.foot_tok(4,1),'S',.5); c(1350,hull(1),'N',.4); c(1358,X.splash_small(4),'N',-.4); c(1370,X.laugh_small(2,3),'N',.4)
c(1386,dip(X.laugh_big(1),.9,-6),'B',0); c(1398,X.wing_slap(3),'S',-.5); c(1406,X.laugh_small(4,2),'N',-.5); c(1416,X.splash_small(6),'S',.5); c(1424,X.laugh_big(3),'N',.3,-4); c(1440,sh(X.laugh_small(6,2),.6,.2),'S',-.5)
c(1450,X.lens_gulp(2),'S'); c(1454,X.bubbles(2,.5),'S',.3); c(1468,seq([(0,X.thud_heavy(1),1.),(.03,X.raft_creak(10,.9),.5)],1.3),'B',0,1.5); c(1481,X.hm(6,'happy'),'N',0); c(1490,X.fish_blub(2),'S',.5)
# --- 4 (1501-1735): storm, ash, stone
c(1502,thunder(0),'N',-.5); fx(1508,sh(X.wave_roar(0,2.6,.75),1.55,.05),'story',.5,-3); c(1520,X.crowd_grumble(3,.5),'S',.4); c(1531,X.chew(2,1),'S',-.1,2); c(1538,thunder(2),'N',.5)
c(1558,dip(seq([(0,X.river_hit(0),1.),(0,X.hero_boom(1,'G1'),.8),(.02,thunder(3),.5)],2.),.55,-7),'H',0); c(1572,X.splash_big(1),'N',-.6,-1); c(1579,X.splash_big(2),'N',.6,-1); c(1590,X.crowd_gasp(1),'S',0,at=.32); c(1598,X.trickle(2,.6),'S',-.4); c(1604,X.drip(2,'D5'),'N',0,2)
for k,f in enumerate((1618,1626)): c(f,X.pat_earth(k,1),'S',.2,1)
c(1622,X.bubbles(1,.6),'S',-.4); c(1636,X.steam(1),'S',0,1); c(1643,X.slide_up(4,.18),'S',0); c(1648,sneeze(0),'H',0,-1,hush=5); c(1661,X.finish_chime(4),'S',.4,-2); c(1669,X.rubble_pan(1,.5),'S',.3)
c(1675,X.lens_gulp(0),'S'); c(1683,X.fish_blub(1),'S',-.4); fx(1692,clinks(18,.95),'story',.5,1); c(1715,X.wing_boing(2,'F3',.5),'B',.5); c(1719,rock(3,1.2),'N',0); c(1726,X.beads(1),'S',.5); c(1731,X.bubbles(4,.5),'S',.2)
# --- 5 (1735-2046): island, lighthouse, fire, ships come home, wink, towel
bed(1738,1808,lap(0),'bed',db=-1); c(1743,X.hm(3,'question'),'S',-.4,1); c(1755,X.chew(1,1),'S',.2,2); c(1762,X.sub_drop(0,.3),'S',0); c(1772,dip(seq([(0,X.slab_land(0),1.),(0,X.hero_boom(2,'G1'),.7),(.03,X.splash_huge(1),.7)],1.9),.6,-8),'H',0); c(1781,X.moo(4,'bliss'),'N',.2); c(1790,X.crowd_gasp(2),'N',-.3,at=.32); c(1799,X.crowd_cheer(0,1.0),'S',.4)
for k,f in enumerate((1809,1826,1838,1850)): c(f,seq([(0,X.slab_land(1+k%2),1.),(0,X.column_thump(k,('G1','B1','D2','G2')[k]),.9),(.10,rock(40+k,.8),.4),(.17,rock(50+k,.7),.3)],1.1),'B',(-.2,.2,-.1,0)[k],1.5-.3*k)
c(1817,X.wing_slap(1),'S',.3); c(1833,X.wing_slap(2),'S',-.3); c(1844,X.foot_tok(2,1),'S',.2); c(1860,X.hm(7,'happy'),'S',.2); c(1870,flame(0),'B',0,2); bed(1872,1900,fireloop,'bed',db=2); c(1880,X.crowd_cheer(1,1.4),'S',-.4); c(1893,X.wing_flap(1,3),'S',.4)
bed(1900,1985,lap(3),'bed',db=-1); bed(1900,1950,fireloop,'air',db=5)
for k,f in enumerate((1908,1923,1939,1952)): c(f,X.small_gong(10+k,('D5','G5','B4','D5')[k]),'N' if k%2 else 'S',(-.6,.6)[k%2])
c(1931,X.raft_creak(11,.5),'S',-.5); c(1945,hull(2),'S',.5); c(1957,X.foot_tok(5,2,.15),'S',.4); c(1962,X.wing_slap(4),'N',.1,1); c(1968,X.moo(2,'bliss'),'N',0); c(1977,X.laugh_small(1,2),'S',.4)
c(1984,X.lens_gulp(1),'N',0); c(1991,X.bubbles(2,.7),'S',-.4); c(2000,X.wing_boing(3,'A4',.3),'S',.2); c(2002,tip_ring('G6'),'N',.2); c(2011,X.fish_blub(0),'S',.4)
c(2017,X.plop(1,'G3'),'N',0); c(2026,X.finish_chime(0),'S',0); c(2029,X.chew(2,1),'S',0,3); c(2036,sh(X.wave_roar(2,1.6,.2),.36,.05),'N',0)
json.dump([[238,290,-3],[1361,1380,-3],[1463,1498,-4],[1696,1724,-3],[1765,1790,-3],[1983,2012,-4]],open("work/key.json","w"))
finish(mute=M.MUTE,ride=M.RIDE)
