#!/usr/bin/env python3
"""audio.py: film 8, effects on the picture frames. c(frame, sound, size, left/right -1..1, dB, at=second inside the sound that lands on the frame): S light, N story, B story +1.5, H hero. Music: music8.py. New sounds: bucket, blocks of tuff, pine kettle, wood gate, water in a stone pipe, jets."""
from score import *
import sfx5 as X,music8 as M
M.film()
OUT={30,72,114,119,142,178,207,224,265,334,378,476,487,512,519,697,750,791,812,858,902,935,1015,1062,1088,1101,1112,1121,1148,1194,1213,1281,1300,1342,1377,1410,1457,1488,1548,1583,1614,1665,1698,1741,1781,1812,1842,1900,1943,1976}
def c(f,x,z='S',lr=0,db=0,**k): f in OUT or fx(f,x,dict(S='light',N='story',B='story',H='hero')[z],.5+.5*lr,db+(0 if z=='H' else -2.2 if z=='S' else -1.6)+1.3*(z=='B'),**k)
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

lap=lambda k: (lambda d:tile(X.lapping_loop(k),d))
def bucket(seed=0,size=1.):
    """a wooden bucket lands: hollow tub 180 Hz, staves rattle, rope handle"""
    r=X.rg('bkt',seed); u=X.T(.45); f=r.uniform(165,200)/size; y=sum(a*np.sin(2*np.pi*f*q*u)*np.exp(-u/t) for q,a,t in ((1,1,.07),(1.62,.7,.05),(2.41,.5,.035),(3.9,.35,.02)))+.4*bp(r.standard_normal(len(u)),600,4200)*np.exp(-u/.008); return X.fin(X.room(X.pan(y,.5),'street',.10,True))
def bonk(seed=0): return seq([(0,bucket(seed,.8),1.),(.004,X.wing_boing(seed,'D4',.35),.45),(.16,bucket(seed+3,.6),.25)],.7)
def tumble(n=5,d=1.0,seed=0):
    """a bucket falls down stairs of rock: knocks, quicker and softer"""
    r=X.rg('tmb',seed); return seq([(d*(1-(1-k/n)**1.4),bucket(seed+k,r.uniform(.8,1.1)),.9*.82**k) for k in range(n)],d+.4)
def boil(d,seed=1):
    r=X.rg('boi',seed); n=int(d*SR); o=np.zeros(n)
    for t in np.sort(r.uniform(0,max(.1,d-.1),int(d*16))): u=X.T(.06); f=r.uniform(260,620); y=np.sin(2*np.pi*(f*u+f*2.2*u*u))*np.exp(-u/.016)*r.uniform(.3,1); k=int(t*SR); e=min(n,k+len(y)); o[k:e]+=y[:e-k]
    return o+.10*bp(r.standard_normal(n),300,2400)
def fireloop(d,seed=3):
    r=X.rg('flp',seed); n=int(d*SR); m=int(d*17); p=np.zeros(n); p[r.integers(0,n,m)]=r.uniform(.2,1.,m); k=X.T(.012); return np.convolve(p,bp(r.standard_normal(len(k)),900,6000)*np.exp(-k/.003))[:n]+.12*bp(r.standard_normal(n),90,420)
def gate_up(d=.55,seed=0):
    """wet planks slide up between two posts: stick and slip, rising, a knock at the top"""
    r=X.rg('gat',seed); u=X.T(d); p=X.hit(X.pulses(r,26+46*(u/d)**1.5,.12),.0005); y=sum(g*X.reson(p,[q],[8.],[1.]) for q,g in ((190,1.),(430,.8),(820,.5),(1500,.25))); y*=np.sin(np.pi*np.clip(u/d,0,1))**.5; return seq([(0,X.fin(X.pan(y,.5)),.8),(d-.03,bucket(7,1.3),1.)],d+.4)
def pipe(d,seed=0,up=False):
    """water runs in a stone pipe: noise in two hollow bands that slide down (or up), gurgles"""
    r=X.rg('pip',seed); u=X.T(d); q=u/d if up else 1-u/d; n=r.standard_normal(len(u)); f=180+240*q; y=2.2*X.swn(r,f,60)+1.2*X.swn(r,f*2.7,120)+.35*bp(n,700,3200); y*=(1+.5*np.sin(2*np.pi*7*u)*np.sin(2*np.pi*1.7*u))*np.minimum(1,u/.05)*np.minimum(1,(d-u)/.12); return X.fin(X.room(X.pan(y,.5),'street',.14,True))
def jetloop(d,seed=2):
    """big jets: broad rush with a low roar, falling into the river far below"""
    r=X.rg('jet',seed); n=int(d*SR); u=np.arange(n)/SR; g=1+.16*np.sin(2*np.pi*.9*u)+.10*np.sin(2*np.pi*2.3*u+1); x=np.stack([bp(r.standard_normal(n),140,900)*1.2+.5*bp(r.standard_normal(n),900,5200) for _ in (0,1)],1); return x*g[:,None]
def stones(n=9,d=.95,seed=0): return seq([(d*(k/n)**.8,rock(seed+k,1+.1*(k%3),.1),.55+.45*k/n) for k in range(n)],d+.4)
c(0,sh(X.wing_boing(5,'A3',.5),.18),'S',.2,-2); c(1,X.splash_small(2),'S',-.3,-1)
# --- 1 (0-480)
c(6,dip(seq([(0,X.slab_land(1),1.),(0,X.hero_boom(1,'D2'),.6),(.01,X.splash_big(0),.8),(.02,bucket(1),.7),(.12,X.rubble_pan(0,.5),.35)],1.6),.42,-8),'H',.1,hush=5)
c(16,X.slide_down(1,.7,'D5','D4'),'S',.3,1); c(30,X.egret_squawk(1),'S',-.5); c(43,X.thud_light(1),'N',.2); c(49,X.crowd_gasp(3),'S',.5,at=.2); bed(20,60,lambda d:wind(d,160,700),'bed',db=-1)
c(64,bonk(2),'B',.1,2); c(72,X.ear_flick(1),'S',-.3,1); c(79,X.cork(1,'D4'),'N',.1); c(86,X.wing_boing(1,'F4',.35),'S',-.1); c(92,X.thud_light(2),'S',-.2,1); c(98,X.moo(3,'calm'),'S',-.3); c(104,X.stretch(1,.45,False),'N',.1); c(114,X.stretch(2,.3,False),'S',.2); c(119,X.drip(0),'S',.2,2)
c(128,dip(X.laugh_big(0),.6,-7),'B',.3,-1); c(142,X.wing_slap(3),'S',.5); c(152,X.laugh_small(0,3),'N',-.3); c(166,sh(X.laugh_small(3,2),.6,.2),'N',.5); c(178,X.foot_tok(1,2,.12),'S',-.1)
c(193,X.slide_up(1,.32),'N',0); c(195,X.splash_small(4),'S',-.1); c(207,X.lens_gulp(1),'S'); c(216,dip(seq([(0,X.splash_big(1),1.),(0,X.thud_light(3),.6)],1.3),.4,-8),'B',0,2.5); c(224,X.drip(1),'S',.3,2)
c(228,X.foot_tok(4,1),'S',.4); c(243,X.laugh_small(5,2),'S',-.4); c(259,X.splash_small(6),'S',.2,1); c(265,X.hm(3,'question'),'N',.1)
bed(292,340,lap(1),'bed',db=1); c(284,X.slide_down(0,.8,'D6','D4'),'N',-.1); c(310,X.splash_small(1),'N',0); c(322,X.hm(6,'happy'),'S',-.4); c(334,X.wing_flap(1,4),'S',.2); c(352,X.egret_squawk(2),'S',-.5); c(372,X.thud_light(4),'S',.2); c(378,X.hm(2,'happy'),'S',.4)
bed(388,432,lap(3),'bed',db=0)
for k,f in enumerate((391,405,419)): c(f,X.beads(k,.35,22),'S',(-.4,.4,-.1)[k],1)
c(398,X.crowd_cheer(0,1.0),'S',.2); c(426,X.laugh_small(7,2),'S',.3)
c(438,X.foot_tok(2,1),'S',0); c(446,X.stretch(3,.5,False),'N',0); c(463,seq([(0,X.steam(0),1.),(0,X.thud_heavy(0),.8),(.02,X.crowd_push(1,.3),.4)],1.2),'B',0,2); c(470,X.beads(3,.4,20),'S',.4); c(476,X.chew(1,1),'S',.5,2)
# --- 2 (481-1045)
c(487,X.foot_tok(3,3,.13),'S',-.4); c(497,X.hm(8,'flat'),'S',-.2,1); 
for k,f in enumerate((508,512,516)): c(f,X.wing_flap(k,2),'S',(-.5,0,.5)[k],1)
c(519,X.bird_ask(0),'S',.2)
for k,f in enumerate((536,544,552,560)): c(f,rock(k,1.),'N',(-.2,.2)[k%2])
c(567,X.raft_creak(3,.5),'N',0); c(577,X.crowd_gasp(1),'S',.4,at=.2); c(584,X.slide_down(2,.6,'D5','A4'),'S',-.2); c(594,stones(9,.42,3),'N',-.2,1); c(605,dip(seq([(0,X.slab_land(0),1.),(0,X.hero_boom(2,'D2'),.8),(.04,stones(6,.5,20),.6),(.05,X.heap_slump(1,1.2),.5)],1.8),.4,-8),'H',-.1,hush=4)
for k in range(5): c(612+9*k if k else 613,X.hammer_tap(k,k),'N' if k%2==0 else 'S',(-.2,.2)[k%2],1)
for k,f in enumerate((651,657,663,669)): c(f,rock(10+k,1.2,.1),'S' if k%2 else 'N',(-.5,.5)[k%2])
c(674,seq([(0,X.slab_land(2),1.),(0,X.column_thump(1,'D2'),.8)],1.2),'B',0,1); c(686,X.slide_up(2,.2),'S',.2); c(697,X.drip(2,'D4'),'S',.4,2)
c(704,X.slide_down(3,.45,'F5','D4'),'S',.1); c(719,seq([(0,X.thud_heavy(1),1.),(.01,X.column_thump(0,'D2'),.8),(.05,X.moo(1,'bliss'),.3)],1.4),'B',.1,2.5); c(728,X.crowd_push(0,.7),'N',.4); c(742,X.moo(4,'calm'),'S',0,1); c(750,X.ear_flick(0),'S',-.3,1)
for k,f in enumerate((760,767,774,781,788,795,802,809)): c(f,rock(30+k,1.4,.1),'N' if k%2==0 else 'S',-.6+.15*k)
c(784,X.wing_boing(3,'D4',.5),'B',.1); c(791,X.chew(2,1),'S',.1,2)
bed(808,854,boil,'bed',db=2); bed(808,854,fireloop,'air',db=5); c(812,X.steam(1),'S',-.2); c(826,X.splash_small(5),'N',.1); c(840,X.gulp(1),'N',-.1,1); c(847,X.finish_chime(1),'S',0,-2)
c(858,X.raft_creak(6,.5),'S',.2); c(868,X.crowd_cheer(1,.8),'S',-.4); c(879,X.reel(0,.33),'N',.2); c(889,seq([(0,bonk(5),1.),(0,X.thud_heavy(2),.6)],1.2),'B',0,2.5); c(896,X.laugh_small(4,3),'N',.5); c(902,X.cork(2,'G4'),'S',0,1)
c(908,X.foot_tok(5,2,.13),'S',.4); c(921,X.guess_pop(0,0),'N',-.2); c(928,X.bubbles(1,.6),'S',-.2,1); c(935,X.laugh_small(2,2),'S',.5); c(950,X.guess_pop(0,1),'N',.2); c(957,X.slide_down(4,.4,'A5','D5'),'S',.2)
c(966,X.foot_tok(6,6,.12),'N',.6); c(990,X.hm(7,'happy'),'S',-.2); c(1006,X.small_gong(1,'D6',.6),'N',.1); c(1015,X.small_gong(2,'A6',.4),'S',.2); c(1026,X.chew(2,1),'S',-.4,2); c(1036,X.small_gong(3,'D6',.4),'S',.1,1)
# --- 3 (1045-1485)
c(1050,seq([(0,bucket(9,1.2),1.),(.05,bucket(8,.9),.5)],.7),'N',.4); c(1062,X.foot_tok(2,3,.12),'S',.4); c(1070,X.laugh_big(2),'B',-.3,-4); c(1078,X.hm(4,'flat'),'S',.4)
bed(1084,1142,lap(2),'bed',db=-1); c(1088,X.egret_squawk(0),'S',.5); c(1101,X.wing_slap(2),'S',.2); c(1112,X.cork(3,'D4'),'S',.1); c(1121,X.crowd_push(1,.35),'N',.1); c(1127,gate_up(),'N',0,1); c(1148,X.gurgle(1,.35),'S',-.2,1)
c(1156,dip(seq([(0,X.flood_hit(1),1.),(0,X.hero_boom(3,'D2'),.6)],2.2),.45,-8),'H',0,-1); fx(1166,pipe(.8,1),'story',.4,-2); c(1174,X.crowd_cheer(0,1.),'S',.4)
fx(1186,pipe(1.15,2),'story',.45,1); c(1194,X.bubbles(2,.6),'S',-.3); c(1206,X.foot_tok(7,6,.10),'S',.3); c(1213,X.laugh_small(1,2),'S',.2)
c(1222,X.gurgle(2,.7),'N',.1); c(1234,X.hm(1,'question'),'S',-.1); c(1244,X.bubbles(4,.4),'S',.2,1); c(1254,X.drip(3,'D5'),'S',-.2,1); c(1272,X.drip(4,'A4'),'N',0,3); c(1281,X.ear_flick(2),'S',.4,1)
c(1289,X.crowd_gasp(0),'S',-.3,at=.2); c(1300,X.wing_slap(4),'S',.3); c(1318,X.gulp(3),'N',.3)
c(1328,dip(X.laugh_big(1),.7,-6),'B',0); c(1342,X.wing_slap(3),'S',-.5); c(1352,X.laugh_small(6,3),'N',.5); c(1364,X.laugh_big(3),'N',-.3,-4); c(1377,X.wing_slap(1),'S',.4); c(1384,sh(X.laugh_small(4,2),.6,.2),'S',-.5); fx(1392,pipe(1.1,5,True),'story',.5,-1); c(1410,X.bubbles(3,.5),'S',.2)
c(1425,X.trickle(1,1.0,True),'N',.1,1); bed(1430,1486,lap(0),'bed',db=1); c(1440,X.moo(0,'bliss'),'N',.4); c(1449,X.slurp(1,.4),'S',.4,1); c(1457,X.foot_tok(4,2,.1),'S',-.4); c(1470,X.crowd_cheer(1,1.2),'S',0)
# --- 4 (1486-1824)
c(1488,X.small_gong(5,'D6',.6),'N',0); c(1497,X.finish_chime(2),'S',.1,-1); c(1498,dip(X.pour_hole(1,.9,.1,False),.4,-6),'N',0,-2); c(1514,X.gurgle(0,.5),'S',-.1); 
for k,f in enumerate((1524,1536,1548)): c(f,X.gurgle(3+k,.4),'S',(-.4,.4,-.3)[k],1)
c(1546,X.slide_up(4,.5),'N',.2); c(1564,X.finish_chime(3),'S',.2,-2); c(1573,X.crowd_gasp(2),'S',.3,at=.2); c(1583,X.hm(5,'happy'),'S',-.3)
fx(1600,pipe(1.5,7),'story',.35,0); c(1614,X.wing_flap(2,4),'S',-.4); bed(1618,1642,lap(1),'bed'); c(1632,X.hm(6,'happy'),'S',-.3,1); fx(1642,pipe(1.0,8,True),'story',.6,0); c(1668,X.splash_small(3),'N',.3); c(1665,X.foot_tok(2,1),'S',.3); c(1677,X.small_gong(6,'D6',.5),'N',.1); c(1689,X.small_gong(7,'C6',.5),'N',-.1); c(1698,X.stretch(4,.3,False),'S',.2); bed(1662,1708,lap(0),'bed')
c(1713,X.mud_suck(0),'N',0); c(1725,X.gurgle(1,.4),'S',.2,1); c(1731,X.mud_suck(1),'N',-.2); c(1739,X.slide_down(1,.36,'D6','G4'),'N',-.1); c(1750,X.stretch(0,.38,False),'N',.1,1); c(1762,X.cork(1,'D4',False),'B',-.4,2); c(1768,X.cork(2,'G4',False),'B',.4,2); c(1775,X.trickle(2,.35),'S',0,1); c(1781,X.lens_gulp(0),'S')
c(1786,dip(seq([(0,X.dam_burst(1,2.2),1.),(0,X.hero_boom(4,'D2'),.8)],2.),.35,-9),'H',0,.5); bed(1792,1826,jetloop,'bed',db=4,fade=6); c(1799,X.crowd_cheer(0,1.2),'N',.4,-1); c(1812,X.wing_boing(2,'A4',.4),'S',-.2)
# --- 5 (1824-1983)
bed(1826,1886,lap(3),'bed'); c(1830,X.beads(1,.4,24),'S',-.4); c(1842,X.hm(7,'happy'),'S',.3); c(1853,X.beads(2,.4,24),'S',.4); c(1866,X.laugh_small(5,2),'S',-.4); c(1877,X.slurp(2,.5),'N',.1); c(1888,X.moo(2,'bliss'),'N',.1); c(1900,X.wing_flap(0,3),'S',.3)
bed(1908,1983,jetloop,'bed',db=1,fade=12); c(1914,X.crowd_cheer(1,1.4),'S',-.3); c(1930,X.foot_tok(5,3,.12),'S',.2); c(1943,X.hm(3,'happy'),'S',.2); c(1952,X.stretch(1,.2,False),'S',.1,1); c(1957,seq([(0,X.wing_boing(3,'D4',.6),1.),(0,X.thud_light(5),.6)],.9),'B',.2,1); c(1965,X.slide_up(0,.5),'S',.2); c(1976,X.wing_flap(3,2),'S',-.4)
json.dump([[1022,1046,-3],[1244,1282,-3],[1430,1482,-3],[1770,1785,-3]],open("work/key.json","w"))
finish(mute=M.MUTE,ride=M.RIDE)
