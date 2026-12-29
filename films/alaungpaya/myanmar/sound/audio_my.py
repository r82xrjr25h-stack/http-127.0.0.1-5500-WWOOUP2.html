#!/usr/bin/env python3
"""audio_my.py: effects of the film "The headman who became king" on the picture hits. c(frame, sound, size, left/right -1..1, dB, at=second inside the sound that lands on the frame): S light, N story, B story +1.5, H hero. Helpers: fx_tools.py. Music: music_my.py. Frames: line_my.py"""
from fx_tools import *
import music_my as M
M.film()
# ---- new for this film: earth and bamboo work, a sword in the ground, a wave of gold, cloth, many boots, oars
def gongb(seed=0,f=110.,d=3.2):
    r=X.rg('gbz',seed); u=X.T(d); y=sum(a*np.sin(2*np.pi*f*q*u+r.uniform(0,6))*np.exp(-u/t) for q,a,t in ((1.,1.,1.6),(1.5,.4,1.),(2.,.7,.9),(2.7,.35,.5),(4.1,.2,.3),(5.6,.1,.16)))*(1-np.exp(-u/.004)); return X.fin(X.room(X.pan(y,.5),'street',.30,True))
def wave_(d=1.6,seed=0):
    """light that rolls over the land: air going up, small bells on top"""
    r=X.rg('wvg',seed); u=X.T(d); v=u/d; e_=np.sin(np.pi*np.clip(v,0,1)**.6); n=r.standard_normal(len(u)); y=.9*bp(n,140,900)*e_*(1-v)+.6*bp(n,900,3800)*np.sin(np.pi*np.clip(v*1.05,0,1)**1.4)
    return X.fin(big_((0,X.room(X.pan(y,.5),'street',.25,True),1.),(.12,X.beads(seed%3,d*.7,26),.35),d=d+.3))
def sails(seed=0,d=.9):
    r=X.rg('sai',seed); u=X.T(d); y=bp(r.standard_normal(len(u)),110,1400)*np.sin(np.pi*np.clip(u/d,0,1))**.7*(.6+.4*np.sin(2*np.pi*(13-6*u/d)*u)); y[:900]+=1.4*bp(r.standard_normal(900),200,2400)*np.exp(-np.arange(900)/160); return X.fin(X.room(X.pan(y,.5),'street',.18,True))
def whoosh(seed=0,d=.5,a=260,b=2600): r=X.rg('who',seed); u=X.T(d); v=u/d; n=r.standard_normal(len(u)); y=bp(n,a,b*.5)*np.sin(np.pi*v)**1.6+.7*bp(n,b*.5,b*1.8)*np.sin(np.pi*np.clip(v*1.1,0,1))**3; return X.fin(X.room(X.pan(y,.5),'street',.14,True))
def boo(seed=0,note='A3',g=1.): return big_((0,X.log_knock(seed,note),1.),(.004,X.chopstick_tick(seed),.5*g),d=.5)
def spade(seed=0): return big_((0,X.shovel_dig(seed%4,.55,True),1.),(.02,X.thud_light(seed%2),.5),d=.9)
def post(seed=0): return big_((0,X.log_knock(seed%4,('A3','B3','D4','E4')[seed%4]),1.),(0,X.thud_heavy(seed%3),.8),d=.6)
def oar(seed=0): return big_((0,X.splash_small(seed%4),.8),(.05,X.raft_creak(seed%3,.4),.5),d=.8)
def creak(seed=0,d=.9): return X.raft_creak(seed%3,d)
def stab(): return big_((0,blade(1),1.),(0,X.shovel_slam(2),.9),(0,X.hero_boom(1,'D2'),.9),(.02,gongb(1,146.8,2.6),.55),(.04,X.ground_collapse(1,1.3),.35),d=2.8)
def stroke(): return big_((0,blade(3),1.),(.0,whoosh(3,.55,200,3400),1.),(.10,X.hero_boom(2,'D2'),.8),(.12,wave_(1.5,2),.8),d=2.)
def howl(k,n=9): return big_((0,X.laugh_big(k%3,n),1.),(.12,X.laugh_small((k+1)%3,4),.6),d=1.7)
def buffl():
    """a buffalo that laughs: four short moos going up and down"""
    return seq([(.0,X.moo(1,'huff'),.8),(.17,X.moo(0,'huff'),1.),(.34,X.moo(2,'huff'),.95),(.51,X.moo(1,'huff'),.8),(.70,X.snort_water(1),.5)],1.5)
def pump(k,d=.27):
    r=X.rg('pump',k); q=1.26**k; f=X.pts(d,[(0,170*q),(.7,300*q),(1,345*q)]); e=X.pts(d,[(0,0),(.12,1),(.75,.8),(1,0)]); n=len(e); ph=np.cumsum(f[:n])/X.SR; y=np.tanh(2.6*np.sin(2*np.pi*ph)+.9*np.sin(4*np.pi*ph+.5))*e; y=X.reson(y,(520*q,1050*q,1900,2900),(3,4,4,4),(1,.9,.6,.35)); return X.fin(X.room(y+.25*bp(r.standard_normal(n),500,4200)*e,'street',.08),d+.06,.03)
def eyes(k):
    d=.34; t=np.arange(int(d*X.SR))/X.SR; f=(430,560)[k]*(1+.55*np.exp(-t*30)+.10*np.sin(2*np.pi*21*t)*np.exp(-t*9)); return X.fin(X.room(np.sin(2*np.pi*np.cumsum(f)/X.SR)*np.exp(-t*13)+.35*np.sin(4*np.pi*np.cumsum(f)/X.SR)*np.exp(-t*24),'street',.14),d,.03)
def motor(d,seed=0,f0=62.):
    """a small moped, politely slow"""
    r=X.rg('mot',seed); u=X.T(d); f=f0*(1+.05*np.sin(2*np.pi*.7*u+seed)); p=np.cumsum(f)/SR; y=np.tanh(2.2*(np.sin(2*np.pi*p)+.6*np.sin(4*np.pi*p+.6)+.35*np.sin(6*np.pi*p)))*(.7+.3*np.sin(np.pi*p)); return bp(y,70,1500)*.5+.05*bp(r.standard_normal(len(u)),800,3000)
def honk(seed=0): u=X.T(.34); y=sum(np.sign(np.sin(2*np.pi*f*u))*.35 for f in (523.,659.))*((u<.11)|(u>.17))*np.clip((.33-u)/.03,0,1); return X.fin(X.room(bp(y,350,3000),'street',.18),.4,.03)
def crick(d,seed=0):
    r=X.rg('nig',seed); n=int(d*SR)+1; u=np.arange(n)/SR; y=np.zeros(n)
    for k in range(5): f=r.uniform(3600,5200); p=r.uniform(0,6); y+=r.uniform(.3,1)*np.sin(2*np.pi*f*u)*np.clip(np.sin(2*np.pi*r.uniform(17,24)*u+p),0,1)**2*np.clip(np.sin(2*np.pi*r.uniform(.7,1.2)*u+p),0,1)**.7
    return y*.30
water=lambda d: tile(X.lapping_loop(1),d); water2=lambda d: tile(X.lapping_loop(3),d); village=lambda d: tile(X.market_loop(1),d); troops=lambda sd,rate:(lambda d: steps(d,sd,rate)); horses=lambda n,h=0.:(lambda d: gallop(d,n,h,1))
# --- 0-1 the toy village in the hand; pull back: a giant; the wave of gold
bed(0,WAVE+4,village,'air',db=2,fade=5); c(2,X.egret_squawk(1),'S',.4); c(10,X.moo(0,'calm'),'S',-.3); c(pc(0,1)-1,X.wing_flap(1,4,9),'S',.5); c(pc(0,2)-3,dip(big_((0,X.hero_boom(1,'D2'),.8),(0,whoosh(1,.6,120,1200),.8),d=1.4),.5,-5),'B',0,2); c(pc(0,2)+12,X.hm(3,'happy'),'S',.3,2)
c(s(1)-3,sails(1,.8),'S',-.3); c(WAVE,dip(big_((0,X.hero_boom(2,'D2'),1.),(0,gongb(2,73.4,3.6),.8),(.03,wave_(1.8,1),1.),(.10,X.crowd_cheer(1,1.6),.45),d=3.6),.6,-6),'H',0,hush=4); c(WAVE+14,X.finish_chime(1,'D5'),'S',.3); c(e(1)+2,X.crowd_cheer(2,1.2),'S',-.4,-1)
# --- 2-3 the dive; three letters; the bow; he
c(J2+2,big_((0,whoosh(2,.7,160,2200),1.),(.1,X.wing_flap(2,5,8),.4),d=1.),'N',0,1); bed(J2+14,PLATE-4,village,'air',db=1,fade=10)
for k,f in enumerate(NAME): c(f+5,big_((0,gongb(3+k,(146.8,220.,293.7)[k],2.),.8),(0,ting(k,X.nf(('A4','D5','F#5')[k])*2,.9),.6),d=2.),'N',(-.4,0,.4)[k],k*.6)
c(s(3)-1,X.foot_tok(1,2,.2),'S',.2); c(s(3)+3,boo(1,'D4'),'S',-.3); c(BOW-2,big_((0,X.crowd_push(1,.4,4),.6),(.05,rope(2),.5),d=.7),'S',.4); c(BOW+8,X.hm(2,'happy'),'S',-.3)
# --- 4 measured: buffalo walks in, the bar drops tok, squeak on his forehead; a hot sizzle; proud
c(s(4)-12,X.foot_tok(2,2,.2),'S',.5); c(s(4)-4,X.moo(1,'calm'),'S',.5,1); c(s(4)+5,X.hm(5,'question'),'S',.5); c(BAR-8,X.slide_down(1,.28,'D6','A4'),'S',.3); c(BAR,big_((0,tock(1),1.),(.02,X.wing_boing(1,'D4',.5),.5),d=.8),'N',.1,1); c(BAR+10,X.laugh_small(1,3),'S',.5)
c(WIPE+2,X.steam(1,.8,2),'S',-.1,2); c(WIPE+10,X.hm(4,'question'),'S',0); c(PROUD,big_((0,X.guess_pop(1,1),.7),(0,X.finish_chime(0,'A4'),.6),d=1.),'N',0); c(PROUD+12,X.ear_flick(1),'S',.4)
# --- 5 the year; the flight; smoke, fire, boots, elephants
c(PLATE,dip(big_((0,stampy(1),1.),(0,chain(1,.5,8),.4),(0,gongb(4,92.5,3.),.7),d=3.),.4,-5),'B',0,1); c(PLATE+12,whoosh(3,.9,110,1500),'N',0,1); bed(FIRE-14,s(6)-8,fire_,'bed',db=5,fade=14); bed(ARMY,s(6)-8,troops(3,15),'bed',db=6,fade=14); c(FIRE,ele(1,.9),'N',.4); c(FIRE+14,big_((0,X.crowd_push(2,.9,9),.9),(.1,X.crowd_cheer(1,1.),.5),d=1.3),'N',-.3); c(pc(5,2)+2,X.ground_collapse(1,1.4),'S',.4,2); c(pc(5,3),conch(1,147.,1.4),'N',-.4); c(e(5)-4,X.crowd_cheer(0,1.3),'S',.2); c(e(5)+4,ele(3,.7,.9),'S',.5,-1)
# --- 6 the crown rolls, rings, falls over
bed(s(6)-10,J7+8,wind_(150,700),'air',db=4,fade=8)
for k,f in enumerate([ROLL+6,ROLL+14,ROLL+21,ROLL+27]): f<LIE-2 and c(f,big_((0,X.dungeon_clank(k%2),.5),(0,ting(k,1760.*(1+.12*(k%2)),.7),.7),(0,X.thud_light(k%2),.4),d=.8),'N' if k%2==0 else 'S',(-.3,.3,-.15,.15)[k],1-k*.6)
c(LIE,big_((0,X.wobble_board(1,.9,'D4',9.),.55),(0,ting(2,1480.,1.4),.8),(.02,gongb(5,185.,1.6),.4),d=1.6),'N',0,1); c(J7+3,whoosh(4,.5,140,900),'S',0)
# --- 7 sighs, the white cloth, the buffalo's ears; one pair of boots; 8 the sword
bed(J7+6,HIT8-6,wind_(140,600),'air',db=3,fade=10); c(s(7)+1,X.crowd_grumble(1,1.2,8),'N',-.2); c(s(7)+7,sails(2,.6),'S',-.5); c(s(7)+15,X.hm(1,'flat'),'S',-.5,1); c(pc(7,1)+4,X.moo(2,'bliss'),'S',.5,1); c(pc(7,1)+16,X.gulp(1),'S',-.4)
for k in range(5): f=WALK+4+9*k; f<s(8)-2 and c(f,big_((0,X.foot_tok(k%4,1,.1),1.),(0,X.thud_light(k%2),.7),(.03,chain(k,.5,4),.2),d=.5),'N' if k%2==0 else 'S',(-.12,.12)[k%2],k*.5)
c(pc(7,3)+4,X.crowd_gasp(1),'S',.4); c(RAISE,big_((0,blade(2),1.),(0,whoosh(5,.35,500,4200),.6),d=.9),'N',.2,1); c(HIT8,dip(stab(),.7,-7),'H',0,hush=6); c(HIT8+7,X.crowd_gasp(2),'S',-.4); c(HIT8+9,X.moo(1,'huff'),'S',.5,1); c(HIT8+18,X.crowd_cheer(1,1.9),'N',0,1); c(e(8)+6,X.crowd_cheer(2,1.4),'S',.3)
# --- 9 up; a light and a small gong for every village; the counter
c(s(9)-1,whoosh(6,1.,120,1900),'N',0,1); r_=X.rg('tw',1)
for i,f in enumerate(TOWN):
    if i%3==0: c(f,big_((0,ting(i%4,X.nf(('D5','E5','F#5','A5','B5')[(i//3)%5])*2,.7),.7),(.01,X.guess_pop(i%3,i%3),.35),d=.8),'S',float(r_.uniform(-.75,.75)),-1.5+.05*i)
for k,f in enumerate(NUMF): c(f,X.beam_click(k,('E5','F#5','A5','B5')[k]),'S',.1,1)
c(N46,big_((0,stampy(2),.7),(0,gongb(6,146.8,2.6),.8),(.03,X.crowd_cheer(0,1.5),.5),d=2.6),'B',0); c(e(9)+4,whoosh(7,.9,110,1600),'S',0,1)
# --- 10 spades, earth; the buffalo comes up; posts in a row; 11 the board
bed(s(10)-2,FENCE[0],lambda d: tile(X.market_loop(2),d),'air',db=2,fade=10)
for k in range(5): f=DIGF+13*k; f<FENCE[0]-3 and c(f,spade(k),'N',-.25,1)
for k in range(4): f=HATF+13*k; f<FENCE[0]+6 and c(f,big_((0,X.heap_slump(k%3,.5),.7),(0,X.pat_earth(k%3,1,.1),.8),d=.7),'S',.35,1)
c(HATF+5,X.hm(3,'flat'),'S',.35,2); c(s(10)+2,X.crowd_push(1,.5,6),'S',.3); c(POP,big_((0,X.splash_big(1),1.),(.10,X.moo(0,'huff'),.8),(.15,X.gurgle(1,.7),.5),d=1.3),'N',.2,1); c(POP+12,X.chew(1,2),'S',.3)
for k,f in enumerate(FENCE): c(f,post(k),'N' if k%3==0 else 'S',-.6+.15*k,-1+.35*k)
c(FENCE[-1]+4,X.crowd_cheer(1,1.4),'S',.2); c(s(11)-1,whoosh(8,.6,160,1500),'S',0); c(s(11)+4,X.hm(6,'question'),'S',-.3); c(s(11)+10,creak(1),'S',.1,1); c(TURN,big_((0,X.crowd_scream(1,.7),.7),(0,creak(2,.6),1.),(.05,whoosh(9,.4,200,1800),.8),d=1.),'N',-.2,1); c(BOARD+1,dip(big_((0,tock(2),1.),(0,X.thud_heavy(1),.9),(0,gongb(7,196.,2.4),.7),(.05,X.tada(1),.45),d=2.4),.4,-5),'B',0,1); c(BOARD+10,X.laugh_small(2,4),'S',-.3); c(pc(11,2)+4,X.crowd_cheer(2,1.5),'S',.3)
# --- 12 the crown goes up, comes down; 13 his name
c(s(12)-4,big_((0,X.door_creak(1,1.0),1.),d=1.1),'S',.2); c(s(12)+3,X.foot_tok(3,2,.2),'S',0); c(LIFTC,big_((0,X.beads(1,.7,18),.8),(0,whoosh(10,.6,300,2400),.5),d=1.),'S',0,1); c(LIFTC+13,X.crowd_gasp(0),'S',-.4); c(CR,dip(big_((0,X.hero_boom(1,'D2'),1.),(0,gongb(8,98.,4.),1.),(.02,X.finish_chime(1,'D5'),.6),(.08,X.crowd_cheer(1,1.9),.6),d=4.),.65,-6),'H',0,hush=6); c(pc(12,3)+5,ele(4,.8),'S',.6); c(e(12)+2,conch(2,196.,1.2),'S',-.5)
c(KNAME,big_((0,stampy(3),.9),(0,chain(3,.5,8),.4),(0,gongb(9,146.8,2.6),.7),d=2.6),'B',0,1); c(KNAME+12,X.crowd_cheer(0,1.8),'N',.2); c(e(13)+8,X.egret_squawk(0),'S',-.5)
# --- 14 they laugh, a pot becomes a crown, the buffalo too
c(s(14)-1,X.heads_turn(1,5,.4),'S',.2); c(HOWL,howl(1),'N',-.3,1); c(HOWL+13,howl(2,7),'S',.4); c(POT-5,whoosh(11,.3,500,3000),'S',-.3); c(POT+2,big_((0,X.ladle_pot(1,'C#5',.8),1.),(0,X.dungeon_clank(1),.5),d=.8),'N',-.3,1); c(POT+10,X.hm(5,'happy'),'S',-.3); c(BLAUGH-6,X.crowd_scream(0,.5),'S',.4); c(BLAUGH+1,dip(buffl(),.35,-4),'B',.1,3); c(BLAUGH+14,howl(0,11),'N',-.2,1); c(BLAUGH+24,pump(1),'S',.1)
# --- 15 they come
bed(RUNB,SL-3,troops(5,16),'bed',db=8,fade=14); bed(s(15)-6,SL+4,wind_(120,500),'air',db=3,fade=14); c(RUNB+1,X.crowd_scream(2,1.),'S',.3); c(s(15)-6,conch(3,131.,1.5),'N',.5,1); c(s(15)+6,big_((0,X.crowd_push(1,1.2,9),1.),(.05,X.ground_collapse(2,1.4),.5),d=1.5),'N',0,1); c(s(15)+20,ele(2,.9,.9),'N',.5); c(FISTF,big_((0,X.pat_earth(1,1,.1),1.),(0,rope(1),.6),d=.6),'S',-.1); c(FISTF+8,ele(5,.8,1.05),'S',-.5); c(e(15)-2,X.crowd_scream(1,1.4),'S',.2,1)
# --- 16 on the horse, the gate opens, the stroke, everybody flies; the horse stands up
c(MOUNT-3,big_((0,X.door_creak(2,.7),.9),(0,hull(1,.5),.7),d=.9),'N',0,1); c(MOUNT+4,neigh(1,.9),'N',-.2); c(SL-10,big_((0,blade(1),.9),(0,whoosh(12,.35,300,3600),.8),d=.8),'S',.2,1); c(SL,dip(stroke(),.7,-7),'H',0,hush=5); c(SL+6,X.crowd_scream(0,1.6),'N',.1,2); c(SL+13,ele(1,1.,1.25),'S',.5,1)
for k in range(5): c(SL+20+4*k,big_((0,X.thud_heavy(k%3),1.),(.02,X.dungeon_clank(k%2),.3),d=.7),'S',(-.6,.5,-.2,.7,-.5)[k],k*.2)
bed(MOUNT+6,REAR+4,horses(4),'bed',db=6,fade=8); c(REAR,neigh(2,1.2,.95),'N',0,1); c(REAR+8,X.crowd_cheer(1,1.8),'N',.2,1); c(e(16)+4,blade(4),'S',.3)
# --- 17 the ride; the flags
bed(GO,s(18)-6,horses(6),'bed',db=9,fade=10); c(GO+1,neigh(3,.9,1.05),'S',-.4); c(s(17)+8,whoosh(13,.9,130,1800),'N',0,1); c(pc(17,1)+2,X.crowd_push(2,.8,9),'S',.3,1); c(pc(17,1)+14,conch(1,196.,1.),'S',-.5); c(FLAGS,dip(big_((0,X.hero_boom(1,'D2'),.8),(0,sails(3,1.),.9),(0,gongb(10,110.,3.4),.8),(.06,X.crowd_cheer(2,1.9),.7),d=3.4),.5,-5),'B',0,2)
for k in range(4): c(FLAGS+5+5*k,big_((0,sails(4+k,.5),.8),(0,ting(k,2350.,.8),.4),d=.9),'S',-.6+.4*k)
# --- 18 the river
c(J18-6,whoosh(14,1.,120,1500),'N',0,1); bed(J18+4,J19+6,water,'bed',db=5,fade=10)
for k in range(5): f=s(18)+3+9*k; f<J19-2 and c(f,big_((0,oar(k),1.),(0,X.crowd_push(k%3,.4,6),.6),d=.9),'N' if k%2==0 else 'S',(-.3,.3)[k%2],k*.3)
c(pc(18,1)+8,big_((0,X.moo(0,'calm'),.9),(0,X.splash_small(1),.5),d=1.2),'S',.4); c(pc(18,2)+5,X.egret_squawk(1),'S',-.5); c(J19+2,whoosh(15,.7,160,2000),'N',0,1)
# --- 19 Dagon; the letters: wood, then gold
bed(J19+10,J22+4,water2,'bed',db=3,fade=14); [c(f+9,big_((0,boo(k,('A3','D4')[k]),1.),(0,X.thud_light(k),.6),d=.7),'N',(-.4,.4)[k]) for k,f in enumerate(LETA)]; c(s(19)+16,creak(2,.8),'S',-.5); c(pc(19,1)-2,X.foot_tok(1,3,.2),'S',0); c(pc(19,1)+7,X.hm(3,'happy'),'S',0)
for k,f in enumerate(LETB): c(f-5,whoosh(16+k,.35,300,2600),'S',(-.4,.4)[k]); c(f,big_((0,gongb(11+k,(110.,146.8)[k],3.),.9),(0,X.finish_chime(k,('A4','D5')[k]),.6),(.0,tock(k),.5),d=3.),'B' if k else 'N',(-.35,.35)[k],k)
c(LETB[1]+9,X.crowd_cheer(1,1.6),'S',.3,1); c(e(19)-3,ele(5,.8),'S',-.5)
# --- 20 enemies climb up under the word; heave; slam; seven splashes
c(FOES+2,X.crowd_grumble(1,.9,6),'N',-.4,1); c(FOES+6,X.wing_boing(1,'A3',.6),'S',-.3); c(FOES+17,X.hm(4,'flat'),'S',-.5,2); c(HEAVE-9,big_((0,X.crowd_push(1,.5,2),1.),(0,creak(1,.5),.7),d=.7),'S',.3,1); c(TH,dip(big_((0,stampy(1),1.),(0,gongb(13,73.4,3.2),.8),(.02,X.ground_collapse(1,1.),.5),(.04,X.crowd_scream(1,1.2),.8),d=3.2),.6,-6),'H',0,hush=3)
for k in range(7): c(TH+22+3*k,X.splash_big(k%3) if k%2==0 else X.splash_small(k),'N' if k%3==0 else 'S',-.7+.12*k,.5)
c(TH+36,X.crowd_cheer(0,1.5),'S',.4); c(TH+30,X.moo(2,'huff'),'S',.5)
# --- 21 two captains; oh; two boats shake; the spyglass
c(s(21)+3,oar(1),'S',-.2); c(s(21)+9,X.hm(2,'happy'),'S',-.4,1); c(pc(21,1)+2,X.hm(6,'happy'),'S',.4,1); c(pc(21,1)+10,X.wing_flap(1,3,9),'S',.6); c(SEE,big_((0,X.crowd_gasp(2),1.),(0,X.guess_pop(2,2),.6),d=1.),'N',.1,2); c(SEE+9,X.gulp(1),'S',-.4,1); c(SHAKE-2,tremb(1,1.2),'N',-.3,1); c(SHAKE+8,tremb(2,1.1),'S',.4); c(SHAKE+5,big_((0,X.splash_small(1),.8),(.2,X.splash_small(2),.8),d=.9),'S',.2); c(SHAKE+15,X.crowd_scream(2,.7),'S',0,-1)
[c(SPYF+3*k,X.beam_click(k,('A4','D5','F#5')[k]),'S',.4,1) for k in range(3)]; c(J22+3,whoosh(17,.5,200,2200),'S',0)
# --- 22 Pegu
bed(J22+8,J23+4,troops(7,12),'bed',db=6,fade=10); c(s(22)-1,big_((0,X.door_creak(1,1.),1.),(0,hull(2,.6),.8),d=1.2),'N',0,1); [c(s(22)+8+13*k,foot(k),'N' if k%2==0 else 'S',(-.15,.15)[k%2],1) for k in range(3) if s(22)+8+13*k<FLAG2-3]; c(pc(22,1)+3,X.crowd_scream(1,1.),'S',-.5); c(FLAG2+1,ele(4,1.1),'N',.1,1); c(FLAG2+3,dip(big_((0,X.hero_boom(2,'D2'),.8),(0,sails(6,1.),.9),(0,gongb(14,98.,3.6),.9),(.06,X.crowd_cheer(1,1.9),.8),d=3.6),.5,-5),'B',0,2); [c(FLAG2+9+6*k,sails(8+k,.5),'S',(-.6,.6,-.3)[k]) for k in range(3)]; c(J23-3,whoosh(18,1.,120,1700),'N',0,1)
# --- 23 years like cards; eight
for k,f in enumerate(YEAR): c(f+1,big_((0,X.brush_tick(k%3,k%4),.7),(0,X.beam_click(k%4,('D5','E5','F#5','A5','B5','D6','E6','F#6','A6')[k]),.7),d=.4),'S' if k%3 else 'N',(-.2,.2)[k%2],-1+.2*k)
c(Y8+2,big_((0,stampy(2),.8),(0,gongb(15,146.8,2.6),.7),d=2.6),'N',0,1)
# --- 24 the giant stands up out of the land; the gold runs to every border; 25 three
c(GIANT,dip(big_((0,X.ground_collapse(2,1.6),.8),(0,X.hero_boom(1,'D2'),1.),(.1,whoosh(19,.8,120,1500),.7),d=2.),.5,-5),'B',0,2); c(GIANT+14,X.moo(0,'calm'),'S',.2,-1); c(pc(24,1),big_((0,wave_(2.,3),1.),(0,gongb(16,73.4,3.4),.7),(.1,X.crowd_cheer(2,1.8),.5),d=3.4),'N',0,2); c(e(24)-3,X.finish_chime(1,'D5'),'S',.4)
c(s(25)+3,X.hm(3,'happy'),'S',0,1); c(pc(25,1)+3,conch(2,147.,1.2),'S',-.4)
for k,f in enumerate(THREE): c(f+4,big_((0,X.ground_collapse(k,1.1),.6),(0,X.thud_heavy(k),1.),(0,whoosh(20+k,.5,140,1400),.6),d=1.3),'N',(-.6,.6)[k],1)
for k,f in enumerate(NUM3): c(f+5,big_((0,gongb(17+k,(98.,123.5,146.8)[k],2.8),.8),(0,ting(k,X.nf(('D5','F#5','A5')[k])*2,.9),.6),d=2.8),'N' if k<2 else 'B',(-.5,.5,0)[k],k)
c(JOY,big_((0,X.crowd_cheer(1,1.9),1.),(.05,X.finish_chime(1,'D5'),.6),(.1,wave_(1.6,4),.6),d=2.2),'B',0,1); c(e(25)+4,ele(1,.8),'S',-.6)
# --- 26 today: dive, mopeds, lamps, horn; the same buffalo
c(J26+1,whoosh(22,.8,160,2100),'N',0,1); bed(J26+10,NF_-6,crick,'air',db=0,fade=20); bed(J26+12,NF_-6,lambda d: tile(X.market_loop(2),d),'air',db=0,fade=20); bed(s(26)-6,BTURN+14,lambda d: motor(d,1),'bed',db=2,fade=14); bed(s(26)+2,BTURN+22,lambda d: motor(d,2,74.),'bed',db=0,fade=14)
c(pc(26,1)+3,honk(1),'N',-.4,-1); c(pc(26,1)+16,chain(2,.5,6),'S',.4); c(BTURN+4,X.ear_flick(2),'S',.1,2); c(BTURN+9,X.chew(1,2),'S',.1,2)
c(EYES,dip(big_((0,eyes(0),.9),(.07,eyes(1),.9),(.0,pump(2),.5),d=.9),.3,-5),'N',.05,3); c(EYES+13,X.moo(1,'ask'),'N',.1,3); c(EYES+22,X.laugh_small(3,4),'S',-.5); c(e(26)+22,honk(2),'S',.5,-2); c(NF_-26,X.snort_water(1),'S',.1,-1)
KEY=[(i,a) for i in range(27) for a in ((.35,.9) if e(i)-s(i)<60 else (.25,.55,.92))]
DEEP={(1,.9),(5,.92),(9,.92),(10,.55),(12,.92),(16,.9),(20,.92),(22,.9),(25,.92),(14,.92)}
json.dump([[at(i,a)-(4 if (i,a) in DEEP else 1),at(i,a)+(12 if (i,a) in DEEP else 9),-13 if (i,a) in DEEP else -6] for i,a in KEY],open('work/key.json','w'))
finish(mute=M.MUTE,ride=M.RIDE)
