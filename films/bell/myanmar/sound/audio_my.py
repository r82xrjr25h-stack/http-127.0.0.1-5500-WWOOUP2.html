#!/usr/bin/env python3
"""audio_my.py: effects of the bell film on the picture hits. c(frame, sound, size, left/right -1..1, dB, at=second inside the sound that lands on the frame): S light, N story, B story +1.5, H hero. Helpers: fx_tools.py. Music: music_my.py. Frames: line_my.py"""
from fx_tools import *
import music_my as M
M.film()
# ---- new for this film: a big bronze bell, everything under water, ropes and bamboo
def bronze(seed=0,f=82.,d=5.,hard=1.):
    """a Burmese bell struck with a wooden pole: soft blow, deep hum, the note swims"""
    r=X.rg('brz',seed); u=X.T(d); y=np.zeros(len(u))
    for q,a,t in ((.5,.55,2.6),(1.,1.,2.2),(1.19,.55,1.5),(1.5,.40,1.1),(2.,.80,1.2),(2.51,.34,.7),(3.01,.30,.55),(4.07,.22,.36),(5.4,.13,.22),(6.9,.08,.14)):
        for k in (-1,1): g=f*q*(1+k*r.uniform(.0012,.0030)); y+=.5*a*np.sin(2*np.pi*g*u+r.uniform(0,6))*np.exp(-u/t)
    y*=1-np.exp(-u/.004); y+=hard*(.9*np.sin(2*np.pi*150*u)*np.exp(-u/.03)+.35*bp(r.standard_normal(len(u)),180,1400)*np.exp(-u/.02)); return X.fin(X.room(X.pan(y,.5),'street',.34,True))
def uw(x,f=900.,wob=.25):
    """heard through water: dull, a little wobbly"""
    x=np.asarray(x,float); x=np.stack([x,x],1) if x.ndim==1 else x; y=np.stack([X.lp(x[:,k],f) for k in (0,1)],1); u=np.arange(len(y))/SR; return y*(1+wob*np.sin(2*np.pi*5.3*u))[:,None]
def under_(d):
    """the ear is under water: low murmur, small bubbles far and near"""
    r=X.rg('und',4); n=int(d*SR)+1; u=np.arange(n)/SR; y=.8*X.lp(r.standard_normal(n),190)*(.75+.25*np.sin(2*np.pi*.23*u))+.10*bp(r.standard_normal(n),300,900)*(.6+.4*np.sin(2*np.pi*.41*u+1)); o=np.stack([y,np.roll(y,900)],1)
    for k in range(int(d*2.2)): t=r.uniform(0,max(.1,d-.7)); b=X.bubbles(int(r.integers(0,6)),.45,9); b=np.stack([b,b],1) if b.ndim==1 else b; i=int(t*SR); m=min(len(b),n-i); o[i:i+m]+=b[:m]*r.uniform(.05,.16)*[r.uniform(.4,1),r.uniform(.4,1)]
    return o
def sails(seed=0,d=.9):
    """canvas fills with wind"""
    r=X.rg('sai',seed); u=X.T(d); y=bp(r.standard_normal(len(u)),110,1400)*np.sin(np.pi*np.clip(u/d,0,1))**.7*(.6+.4*np.sin(2*np.pi*(13-6*u/d)*u)); y[:900]+=1.4*bp(r.standard_normal(900),200,2400)*np.exp(-np.arange(900)/160); return X.fin(X.room(X.pan(y,.5),'street',.18,True))
def night(d,seed=0):
    r=X.rg('nig',seed); n=int(d*SR)+1; u=np.arange(n)/SR; y=np.zeros(n)
    for k in range(5): f=r.uniform(3600,5200); p=r.uniform(0,6); y+=r.uniform(.3,1)*np.sin(2*np.pi*f*u)*np.clip(np.sin(2*np.pi*r.uniform(17,24)*u+p),0,1)**2*np.clip(np.sin(2*np.pi*r.uniform(.7,1.2)*u+p),0,1)**.7
    return y*.35
ship_=lambda k=0: X.raft_creak(k,.9)
def dive_(seed=0,big=1.): return big_((0,X.splash_big(seed) if big>=1 else X.splash_small(seed),1.),(.10,uw(X.bubbles(seed,.9,17),2200),.9),(.02,uw(X.thud_heavy(seed%3),500),.7),d=1.5)
def bubs(seed=0,d=.8,n=14): return uw(X.bubbles(seed,d,n),2600,.15)
def boo(seed=0,note='A3',g=1.): return big_((0,X.log_knock(seed,note),1.),(.004,X.chopstick_tick(seed),.5*g),d=.5)       # bamboo, hollow
def bundle(n=9,d=.7,seed=0): r=X.rg('bdl',seed); return seq([(d*(k/n)**1.3+r.uniform(0,.02),boo(seed+k%4,('A3','D4','E4','B3','F#4')[k%5]),r.uniform(.5,1)) for k in range(n)],d+.4)
def pull(seed=0,d=.42): return big_((0,X.stretch(seed%3,d*.8,False),.7),(.02,scrape(seed,d),.55),d=d+.25)                    # rope goes tight
def ho(seed=0,n=6): return X.crowd_push(seed%3,.55,n)
def march_(d,seed=0): return steps(d,seed,7)
def boilr(d):
    r=X.rg('boi',2); n=int(d*SR)+1; u=np.arange(n)/SR; o=np.zeros((n,2)); y=.5*X.lp(r.standard_normal(n),240)
    o+=np.stack([y,np.roll(y,700)],1)
    for k in range(int(d*9)): t=d*(r.uniform(0,1)**.6)*.96; b=X.plop(int(r.integers(0,6)),('C3','D3','E3','F3')[k%4]) if k%3==0 else X.bubbles(k%6,.35,12); b=np.stack([b,b],1) if b.ndim==1 else b; i=int(t*SR); m=min(len(b),n-i); o[i:i+m]+=b[:m]*r.uniform(.25,.7)*(.4+.6*t/d)*[r.uniform(.4,1),r.uniform(.4,1)]
    return o
water=lambda d: tile(X.lapping_loop(1),d); water2=lambda d: tile(X.lapping_loop(3),d)
for a,b in WET: bed(a,b,under_,'bed',db=2,fade=12)
# --- 0-1 one look at the evening, then the water closes; the bell speaks once, deep; the number; three divers; up they go again
bed(0,DOWN+5,water,'bed',db=3,fade=5); c(4,X.egret_squawk(1),'S',.4); c(DOWN-2,dip(big_((0,X.splash_huge(1),.9),(.05,uw(X.thud_heavy(1),420),.9),(.22,bubs(1,1.1,20),.8),d=1.9),.6,-6),'B',0,2)
c(pc(0,2)-3,uw(bronze(1,73.,3.4,.6),1500,.12),'N',0,2)
for k,f in enumerate(W23): c(f,big_((0,X.guess_pop(k,k),.8),(0,X.gong(k,True,('D3','A2')[k],1.4),.7),(.02,bubs(2+k,.5,16),.5),d=1.5),'B',(-.35,.35)[k],k)
c(pc(0,3)+2,uw(X.thud_heavy(2),500),'N',0,1); c(e(0)+6,bubs(4,.8,18),'S',-.2); c(s(1)-8,X.gurgle(1,.8),'S',.6)
for k,f in enumerate(DIVE): c(f+12,big_((0,uw(X.splash_small(k),1500),.8),(.05,bubs(5+k,.8,16),.8),d=1.1),'N' if k==0 else 'S',(.4,-.5,.6)[k])
c(pc(1,1)+3,boo(1,'D4'),'S',-.3); c(pc(1,1)+9,boo(2,'F#4'),'S',.3); c(pc(1,2)+4,X.hm(5,'question'),'N',.3); c(pc(1,2)+13,bubs(3,.9,22),'S',.1); c(e(1)-1,X.hm(1,'happy'),'S',-.4)
# --- 2-3 out of the ring of water into the gold hall; the king gives; the name
c(HALL+4,dip(big_((0,bronze(2,98.,4.2,.8),1.),(0,X.finish_chime(1,'D5'),.4),d=4.),.6,-6),'B',0,2); bed(HALL+2,s(3)+4,lambda d:tile(X.market_loop(1),d),'air',db=2,fade=16); c(HALL+12,X.crowd_cheer(1,1.4),'S',-.4); c(pc(2,1)+3,ele(1,.8),'S',.6,-1); c(GIFT-2,X.beads(1,.6,22),'S',-.2); c(GIFT+3,big_((0,X.tada(1),.8),(.05,X.crowd_cheer(2,1.3),.6),d=1.6),'N',.1); c(e(2)+3,X.wing_flap(1,6,9),'S',.5)
for k,f in enumerate(NAMEF): c(f+9,big_((0,ting(k,X.nf(('A4','D5','F#5','A5')[k])*2,.9),.8),(0,X.small_gong(k,('D4','F#4','A4','D5')[k],1.),.9),(.02,X.finish_chime(k%2,'D5') if k==3 else bubs(1,.1,2)*0,.5),d=1.4),'N',(-.45,-.15,.15,.45)[k],k*.5)
c(s(3)+2,X.hm(2,'question'),'S',-.3)
# --- 4 the scale: creak; five elephants; the beam tips; a trumpet
c(SCALE+5,X.raft_creak(1,.9),'S',-.3); c(s(4)+2,X.hm(4,'question'),'S',-.4)
for k,f in enumerate(sorted(LAND)): c(f,big_((0,X.thud_heavy(k%3),1.),(0,foot(k),.8),(.03,X.dungeon_clank(k) if hasattr(X,'dungeon_clank') else tock(k),.35),(.05,ele(k+2,.35,.9+.06*k),.30),d=1.),'B' if k==4 else 'N',.15+.17*k,-1.5+.7*k)
c(sorted(LAND)[-1]+7,dip(big_((0,X.raft_creak(3,.9),.9),(.18,X.thud_heavy(2),.8),d=1.2),.5,-4),'N',0,1); c(TIPF+4,ele(4,.9,1.05),'N',.5); c(e(4)+3,X.crowd_cheer(1,.9),'S',-.4)
# --- 5-6 boots; a sign slammed on bronze; Calcutta; ropes, rollers, whee
bed(s(5)-6,LOAD+4,wind_(180,800),'air',db=1,fade=14); c(s(5)-4,march_(1.2,3),'S',-.4); c(s(5)+10,march_(1.,5),'S',.4); c(pc(5,1)+3,X.hm(3,'flat'),'S',.2); c(TAGF-8,X.crowd_gasp(1),'S',-.3,-1)
c(TAGF,dip(big_((0,tock(2),1.),(0,X.shovel_slam(1),.7),(0,bronze(3,110.,2.6,1.),.75),(.03,chain(2,.5,7),.4),d=2.6),.35,-7),'H',0,hush=4); c(TAGF+9,X.hm(1,'happy'),'S',.3); c(CAL+2,X.steam(1,.7,1),'S',.4); c(CAL+11,X.laugh_big(1,5),'S',.3)
for k in range(3): c(SLIDE-3+9*k,big_((0,pull(k),.8),(0,ho(k),.8),d=.9),'N',(-.4,.2,-.2)[k],k*.4)
c(SLIDE+4,X.raft_creak(2,.9),'S',.1); bed(SLIDE+6,LOAD+4,lambda d: tile(X.cart_loop(2),d),'bed',db=5,fade=8)
for k,f in enumerate(ROLLS): c(f,big_((0,X.logs_bump(k),1.),(0,X.thud_light(k%2),.6),d=.7),'N',(-.3,.3)[k%2],k*.7)
c(ROLLS[1]+3,X.crowd_scream(1,1.1),'S',.3); c(LOAD-10,X.slide_up(1,.3,'A4','D6'),'S',0); c(LOAD-1,bronze(4,98.,1.8,.5),'S',0)
bed(LOAD-4,SINK+4,water,'bed',db=3,fade=16); c(LOAD+4,chain(3,.8,12),'S',.4); c(LOAD+9,X.raft_creak(1,.9),'S',-.3); c(LOAD+24,dip(big_((0,X.thud_heavy(1),1.),(0,hull(1,.5),.8),(.02,bronze(5,98.,2.,.6),.5),(.05,X.raft_creak(3,.8),.5),d=2.),.4,-5),'B',.1,0); c(LOAD+30,X.crowd_cheer(2,1.1),'S',-.3); c(LOAD+31,X.egret_squawk(0),'S',.6)
# --- 7 she leans; everybody leans; over; down
c(s(7)-1,big_((0,ship_(1),1.),(.3,ship_(3),.8),d=1.3),'N',0,1); c(s(7)+9,X.hm(3,'question'),'S',.4); c(s(7)+15,X.gulp(1),'S',-.2); c(TILT-3,X.crowd_scream(2,1.3),'N',.1); c(TILT+1,big_((0,scrape(3,.8),.8),(.1,chain(5,.7,12),.6),d=1.1),'S',-.3)
for k in range(3): c(TILT+10+5*k,X.splash_big(k),'S' if k<2 else 'N',(-.4,.5,.1)[k],k)
c(SINK,dip(big_((0,X.splash_huge(2),1.),(.03,X.thud_heavy(2),.8),(.08,uw(X.ground_collapse(1,1.6),700),.8),(.3,bubs(2,1.3,26),.8),d=2.2),.55,-7),'H',0,hush=2)
c(SINK+14,uw(ship_(2),900),'S',-.4,1); c(HITB,dip(big_((0,uw(bronze(6,65.,3.6,1.),1300,.1),1.),(0,uw(X.thud_heavy(0),420),1.),(.06,uw(X.heap_slump(1,.9),900),.6),(.15,bubs(1,.9,18),.4),d=3.2),.5,-6),'B',0,3)
# --- 8 up, up, up, snap; 9 out of the water, wet; the hat (one kick)
c(s(8)+2,uw(chain(1,.7,9),1600),'S',-.3); c(LIFT-4,big_((0,pull(1,.6),1.),(.1,uw(X.raft_creak(2,.9),1200),.8),d=1.1),'N',0,1); c(LIFT+9,uw(ho(1,8),1100),'S',.3,1); c(SNAP-1,big_((0,X.stretch(1,.12,True),1.),(.02,X.snip(1,1),1.),(.03,bubs(4,.7,24),.5),d=.9),'N',.1,2); c(SNAP+7,dip(big_((0,uw(bronze(7,65.,3.,1.),1200,.1),1.),(0,uw(X.thud_heavy(1),420),1.),d=3.),.4,-6),'B',0,2); c(SNAP+13,X.wrong_honk(1,2),'S',.4) if hasattr(X,'wrong_honk') else None
bed(s(9)+2,POLE+4,water2,'bed',db=1,fade=14); c(UP9+7,big_((0,X.splash_big(1),.8),(.05,X.gurgle(2,.7),.6),d=1.2),'N',0); [c(UP9+15+5*k,X.drip(k),'S',(-.5,.4,0)[k]) for k in range(3)]; c(THROW-1,big_((0,X.crowd_scream(0,.7),.7),(.10,X.wing_flap(1,3,14),.5),d=.9),'N',.1); c(THROW+11,X.splash_small(2),'N',.5,1); c(THROW+20,X.steam(1,1.,2),'S',.2); c(THROW+34,X.egret_squawk(2),'S',-.5)
# --- 10-11 oars; the bow; hands to the sky; a splash of gold; it flies
for k in range(3): c(BOAT-16+12*k,big_((0,X.splash_small(k),.8),(.05,X.raft_creak(k,.4),.5),d=.8),'S',-.6+.15*k,1)
c(pc(10,1)+6,X.logs_bump(1),'S',-.3); c(pc(10,2)+2,X.hm(2,'happy'),'S',-.2); c(e(10)+4,X.hm(3,'question'),'S',.4); c(s(11)+4,X.pat_earth(1,1,.1) if hasattr(X,'pat_earth') else tock(1),'S',-.3); c(POP-1,big_((0,X.splash_big(2),.8),(.02,bronze(8,196.,2.2,.4),.6),(.03,X.finish_chime(1,'D5'),.6),d=2.2),'N',.1,1); c(FLY+2,X.slide_up(2,.7,'D5','A6'),'S',.2,-2); c(FLY+4,X.beads(2,.9,26),'S',.3); c(HOME,big_((0,bronze(9,131.,2.6,.3),.6),(0,X.small_gong(1,'D5',1.2),.8),d=2.4),'N',.2)
# --- 12 the big laugh; the hand; 13 the raft slides in; what is it? poles
c(LAUGH-3,X.laugh_big(1,9),'N',.4,2); c(LAUGH+11,X.laugh_big(2,7),'S',.6,1); c(HAND-10,X.hm(5,'flat'),'S',-.3); c(HAND+2,big_((0,X.guess_pop(1,1),.8),(0,X.pat_earth(1,1,.1) if hasattr(X,'pat_earth') else tock(0),1.),d=.6),'N',.1,1); c(HAND+9,X.hm(6,'happy'),'S',-.2)
c(RAFT+4,big_((0,X.raft_creak(3,.9),.8),(.2,X.splash_small(1),.6),d=1.2),'S',-.4,1); c(s(13)+6,X.crowd_grumble(1,.8,5),'S',.4,-3); c(pc(13,1)+4,X.hm(4,'question'),'S',.4); c(CLOTH-9,X.beads(3,.25,8),'S',-.3); c(CLOTH-1,dip(big_((0,sails(2,.6),1.),(.05,X.tada(1),.6),(.10,bundle(11,.6,1),.8),d=1.4),.45,-5),'B',0,2); c(CLOTH+16,boo(3,'A3'),'N',.2); c(CLOTH+22,X.crowd_gasp(1),'S',.5)
# --- 14 through the open end; inside: hollow; knock knock; air
c(POLE+2,big_((0,X.cork(1,'A3'),.7),(.04,boo(1,'D3'),1.),(.08,conch(2,131.,1.1),.25),d=1.3),'N',0,1); bed(POLE+4,KID+6,lambda d: wind(d,110,420),'bed',db=2,fade=14)
c(KNOCK+4,X.room(X.pan(boo(1,'D4').mean(1),.5),'street',.6,True),'N',-.2); c(KNOCK+10,X.room(X.pan(boo(2,'A3').mean(1),.5),'street',.6,True),'N',.3); c(pc(14,2)+2,X.hm(5,'question'),'S',-.1); c(AIR-1,big_((0,X.steam(2,.9,1),.9),(.05,X.finish_chime(2,'D5'),.35),d=1.1),'N',0); c(AIR+10,X.beads(1,.5,14),'S',.3)
# --- 15 the child on a pole; sit, sink, gulp
bed(KID+4,JUMP[2]+6,water,'bed',db=3,fade=12); c(KID+6,X.splash_small(3),'S',0,1); c(s(15)+8,X.hm(6,'happy'),'S',-.1); c(pc(15,2)+4,X.laugh_small(1,4),'S',-.1); c(pc(15,2)+16,X.splash_small(0),'S',.4); c(WETF+1,dip(big_((0,X.splash_big(1),.9),(.10,X.gurgle(1,.6),.8),d=1.1),.4,-4),'N',.1,1); c(WETF+13,X.hm(3,'flat'),'S',-.1); c(WETF+19,bubs(2,.4,12),'S',.2)
# --- 16 one, two, three in; the pole wants up; wind, wind, heave, heave, there
for k,f in enumerate(JUMP): c(f-9,X.hm((2,6,1)[k],'happy') if k else X.crowd_push(1,.4,2),'S',(.5,-.5,.5)[k]); c(f,dive_(k),'N' if k else 'B',(.3,-.4,.45)[k],1)
c(JUMP[2]+10,bubs(1,1.2,24),'S',.1); c(YANK,big_((0,X.slide_up(1,.28,'A3','A4'),.7),(.02,bubs(3,.7,22),.6),(.0,X.hm(4,'question'),.6),d=.9),'N',.2,1); c(YANK+12,uw(X.crowd_push(2,.5,2),1500),'S',.2,1); c(STANDF,big_((0,uw(boo(1,'D4'),2400),1.),(0,uw(bronze(2,130.,1.4,.5),1500),.45),d=1.3),'N',.1,1)
for k in range(3): c(STANDF+4+5*k,big_((0,scrape(k,.16),.8),(.0,X.stretch(k,.12,False),.5),d=.35),'S',.15,k*.5)
for k,f in enumerate(KNOT): c(f,dip(big_((0,pull(k,.40),1.),(0,uw(X.crowd_push(k,.55,3),1900),.9),(.16,uw(X.thud_heavy(k),600),.6),(.18,bubs(k,.6,18),.5),d=1.1),.6,-4),'B',.15,1+k)
c(KNOT[1]+6,big_((0,X.chopstick_tick(1),.7),(0,uw(boo(2,'A3'),2600),1.),d=.6),'N',.1); c(THUMB,ting(1,2350.,.8),'N',.2); c(THUMB-22,X.hm(6,'happy'),'S',-.5); c(UPT,big_((0,X.crowd_gasp(0),.5),(0,X.slide_up(2,.9,'A3','D6'),.9),(.1,bubs(1,.9,26),.6),d=1.3),'N',-.4,1)
# --- 17 the forest: poles knock in, faster and faster, the team pulls in time
r_=X.rg('forest',1)
for k in range(26): f=FOREST+(s(18)-17-FOREST)*(k/26)**.8; c(f,uw(boo(k%4,('A3','D4','E4','B3','F#4','D3')[k%6]),2800,.05),'S' if k%4 else 'N',float(r_.uniform(-.7,.7)),-2+2.5*k/26)
for k in range(4): c(FOREST+36+13*k,big_((0,uw(ho(k,7),1700),1.),(0,pull(k,.35),.6),d=.9),'S',(-.4,.4)[k%2],1)
c(e(17)+6,uw(bundle(16,.9,3),2600),'S',0,1)
# --- 18 the buffalo: up out of the water, he turns to us, the tip of his nose blows up in three pumps, the eyes pop, he holds it ... and sneezes; the minister shoots up
def pump(k,d=.27):                                                            # one breath into a rubber balloon: air 'fff' and skin that creaks higher every time
    r=X.rg('pump',k); q=1.26**k; f=X.pts(d,[(0,170*q),(.7,300*q),(1,345*q)]); e=X.pts(d,[(0,0),(.12,1),(.75,.8),(1,0)]); n=len(e); ph=np.cumsum(f[:n])/X.SR; y=np.tanh(2.6*np.sin(2*np.pi*ph)+.9*np.sin(4*np.pi*ph+.5))*e; y=X.reson(y,(520*q,1050*q,1900,2900),(3,4,4,4),(1,.9,.6,.35)); a=bp(r.standard_normal(n),500,4200)*e; return X.fin(X.room(y/np.abs(y).max()*.75+a/np.abs(a).max()*.42,'street',.10),.27,.02)
def tremble(d=.62):                                                           # full to bursting: the skin squeaks and shakes
    r=X.rg('trem',1); t=np.arange(int(d*X.SR))/X.SR; e=np.clip(t/.08,0,1)*np.clip((d-t)/.05,0,1)*(.45+.55*t/d); f=(620+210*(t/d)**2)*(1+.045*np.sin(2*np.pi*19*t)); y=np.tanh(2*np.sin(2*np.pi*np.cumsum(f)/X.SR))*e*(.55+.45*np.sin(2*np.pi*19*t)); return X.fin(X.room(bp(y,480,3400),'street',.10),d,.04)
def eyes(k):                                                                  # one eye: 'doink', a drop of wood and a spring
    d=.34; t=np.arange(int(d*X.SR))/X.SR; f=(430,560)[k]*(1+.55*np.exp(-t*30)+.10*np.sin(2*np.pi*21*t)*np.exp(-t*9)); return X.fin(X.room(np.sin(2*np.pi*np.cumsum(f)/X.SR)*np.exp(-t*13)+.35*np.sin(4*np.pi*np.cumsum(f)/X.SR)*np.exp(-t*24),'street',.14),d,.03)
def inhale(d=.30):
    r=X.rg('inh',2); t=np.arange(int(d*X.SR))/X.SR; y=bp(r.standard_normal(len(t)),350,1500)*(t/d)**1.6+.7*bp(r.standard_normal(len(t)),1200,5200)*(t/d)**2.6; y[-300:]*=np.linspace(1,0,300); return X.fin(X.room(y,'street',.08),d,.01)
def achoo():                                                                  # wet nostrils, a chest like a barrel
    r=X.rg('ach',3); d=.62; t=np.arange(int(d*X.SR))/X.SR; e=np.clip(t/.006,0,1)*np.exp(-t*6.5); n=bp(r.standard_normal(len(t)),260,6200)*e*(.65+.35*np.sin(2*np.pi*(34-16*t/d)*t)); b=np.sin(2*np.pi*np.cumsum(155*np.exp(-t*5)+52)/X.SR)*np.exp(-t*7)
    return X.fin(X.room(1.0*n/np.abs(n).max()+.75*b,'street',.22),d+.2,.08)
c(BUFF-7,X.gurgle(1,.8),'S',-.3); bed(BUFF+2,RISE-4,water,'bed',db=2,fade=12); c(BUFF+3,X.splash_small(1),'N',.1,1); c(s(18)-11,X.ear_flick(2),'S',0,1); c(s(18)-9,X.hm(3,'question'),'S',0,-1)
for k,f in enumerate(PUMP): c(f,pump(k),'N',(-.08,.08,0)[k],-1.5+.6*k)
c(s(18)+2,eyes(0),'N',-.2,-2); c(s(18)+4,eyes(1),'N',.2,-2); c(PUMP[2]+9,tremble(.8),'S',0,2); c(SNZ-9,inhale(),'S',0,1)
c(SNZ,dip(big_((0,achoo(),1.),(0,X.moo(2,'huff'),.75),(.02,X.snort_water(1),.55),(.04,X.splash_big(1),.8),(.05,X.slide_up(3,.42,'D4','D6'),.55),d=1.5),.42,-5),'N',.05,7.5)
c(SNZ+4,X.crowd_gasp(3),'S',.4); c(SNZ+21,big_((0,X.splash_big(3),1.),(.03,X.thud_light(1),.5),d=1.2),'N',.35,3); c(e(18)+27,X.chew(1,1),'S',-.2); c(SNZ+31,X.egret_squawk(1),'S',-.5,-2)
bed(BOIL,OUTF+16,boilr,'bed',db=6,fade=20); c(BOIL+2,uw(bronze(3,55.,2.6,.2),500),'N',0,1); c(s(19)+13,X.hm(4,'question'),'S',.5); c(pc(19,1)+6,X.crowd_gasp(1),'S',.4); c(pc(19,1)+2,X.ear_flick(1),'S',-.3)
k=0
while PULL+19*k<OUTF+2: c(PULL+19*k,big_((0,ho(k,8),1.),(.02,pull(k,.45),.7),(.12,X.raft_creak(k%3,.5),.5),d=1.),'N',-.5,min(3,k*.6)); k+=1
# --- 20 up; out; joy
c(RISE,uw(X.ground_collapse(2,1.8),420),'N',0,1); c(OUTF-5,X.splash_big(2),'N',-.3,1); c(OUTF+2,dip(big_((0,X.splash_huge(1),1.),(0,X.hero_boom(1,'D2'),.8),(.05,bronze(10,82.,4.,.9),.9),(.10,X.crowd_cheer(1,1.9),.6),d=4.),.75,-5),'H',0,hush=5); c(OUTF+12,X.splash_big(0),'S',.5); c(TOPF+3,big_((0,X.crowd_cheer(2,1.9),1.),(.1,X.finish_chime(1,'D5'),.5),d=2.),'N',-.4,1); c(TOPF+8,X.crowd_gasp(2),'S',.6); c(TOPF+13,X.moo(2,'calm'),'S',-.6); c(TOPF+17,ele(3,.8),'S',.3); [c(TOPF+6+7*k,X.drip(k+2),'S',(.3,-.3,.1)[k]) for k in range(3)]
# --- 21 two pulls, it hangs; garlands
bed(BACKF+4,NF_-6,lambda d: tile(X.market_loop(2),d),'air',db=0,fade=20); c(BACKF+3,X.crowd_cheer(0,1.2),'S',.3)
for k,f in enumerate(HOIST): c(f,big_((0,ho(k+1,8),1.),(0,pull(k,.5),.8),(.18,tock(k),.5),d=1.),'N',(-.3,.3)[k],1+k)
c(LOCK,dip(big_((0,X.dungeon_clank(1),.6),(0,bronze(11,98.,4.2,1.),1.),(.05,X.crowd_cheer(1,1.8),.5),d=4.),.5,-7),'B',0,3); c(GARL+2,X.beads(4,.7,24),'S',-.2); c(e(21)-6,ele(5,.8),'S',-.6); c(e(21)+5,X.laugh_small(2,4),'S',-.2)
# --- 22 the years; today; the stroke; 23 and you?
c(s(22)-3,X.wing_flap(2,7,8),'S',.4); c(pc(22,1)+4,boo(1,'D4'),'S',-.4); c(pc(22,1)+10,boo(2,'A3'),'S',-.2); c(TODAY-8,ting(3,2350.,1.2),'N',.2); bed(TODAY-4,NF_-4,night,'air',db=0,fade=20); c(TODAY+7,X.laugh_small(3,4),'S',.5); c(HIT1-11,X.crowd_push(1,.4,2),'S',-.3); c(HIT1,dip(big_((0,bronze(12,82.,5.,1.),1.),(0,tock(1),.35),d=5.),.55,-6),'B',0,4); c(HIT1+9,X.hm(6,'happy'),'S',.5)
c(ASK+2,tip('A5'),'S',-.3); c(pc(23,1)+2,X.hm(2,'question'),'N',-.2); c(e(23)+3,tip('D6'),'S',.3); c(HIT2,big_((0,bronze(13,82.,5.4,1.),1.),(0,tock(1),.3),d=5.4),'H',0,hush=8); c(HIT2+13,X.crowd_cheer(0,1.3),'S',.4,-2); c(HIT2+20,X.wing_flap(1,4,8),'S',.5)
KEY=((0,.35),(0,.9),(1,.5),(1,.9),(2,.45),(2,.9),(3,.7),(4,.4),(4,.9),(5,.2),(5,.6),(5,.9),(6,.4),(6,.9),(7,.3),(7,.85),(8,.4),(8,.9),(9,.3),(9,.9),(10,.4),(10,.9),(11,.2),(11,.5),(11,.9),(12,.4),(12,.9),(13,.3),(13,.6),(13,.95),(14,.3),(14,.6),(14,.95),(15,.3),(15,.6),(15,.95),(16,.4),(16,.7),(16,.95),(17,.4),(17,.9),(18,.2),(18,.9),(19,.4),(19,.95),(20,.2),(20,.6),(20,.95),(21,.2),(21,.5),(21,.95),(22,.2),(22,.6),(22,.95),(23,.2),(23,.9))
DEEP={(13,.6),(6,.9),(4,.9),(20,.6),(12,.4),(12,.9),(11,.5),(14,.95),(5,.9),(16,.95),(15,.95),(18,.9)}
json.dump([[at(i,a)-(4 if (i,a) in DEEP else 1),at(i,a)+(12 if (i,a) in DEEP else 9),-13 if (i,a) in DEEP else -6] for i,a in KEY],open('work/key.json','w'))
finish(under=M.WET,mute=M.MUTE,ride=M.RIDE)
