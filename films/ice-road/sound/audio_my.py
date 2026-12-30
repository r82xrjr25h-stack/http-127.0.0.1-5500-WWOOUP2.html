#!/usr/bin/env python3
"""audio_my.py: effects of the film "The minister who poured water on the road" on the picture hits. c(frame, sound, size, left/right -1..1, dB, at=second inside the sound that lands on the frame): S light, N story, B story +1.5, H hero. Helpers: fx_tools.py. Music: music_my.py. Frames: line_my.py"""
from fx_tools import *
import music_my as M
M.film()
# ---- bamboo, a sword, a wave of light, cloth, boots, oars (from the film before)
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
# ---- new for this film: thrown water, freezing, a sledge on ice, a sledge that flies, a crank, wheels
def slosh(seed=0,big=1.): return big_((0,whoosh(30+seed,.34,240,2600),.55),(.10,X.splash_small(seed%4),.6),(.52,X.splash_big(seed%3),1.*big),(.62,X.gurgle(seed%3,.6),.35),d=1.7)
def freeze(seed=0,d=1.4):
    """water turns to ice: fine cracks that run away, small glass on top, rising"""
    r=X.rg('frz',seed); u=X.T(d); n=len(u); y=np.zeros(n)
    for k in range(int(d*70)):
        t0=r.uniform(0,d-.06)**1.0; m=int(t0*SR); q=min(int(.05*SR),n-m); f=r.uniform(1600,3200)*(1+1.6*t0/d); w=np.arange(q)/SR; y[m:m+q]+=r.uniform(.1,.9)**2*(np.sin(2*np.pi*f*w)+.5*np.sin(2*np.pi*f*1.53*w))*np.exp(-w/r.uniform(.004,.016))
    y+=.25*bp(r.standard_normal(n),3000,9000)*np.sin(np.pi*u/d)**1.5; it=[(0,X.pan(y,.5),1.)]+[(k/9*(d-.2),ting(k,X.nf(('D5','F#5','A5','B5','D6','E6','F#6','A6','B6')[k])*2,.6),.32) for k in range(9)]; return X.fin(seq(it,d+.5))
def crackle(seed=0): return big_((0,X.chopstick_tick(seed),.8),(.03,X.chopstick_tick(seed+1),.5),(.05,ting(seed,3520.,.4),.5),d=.6)
def glide(d,lo=90,hi=1500,seed=0):
    """a heavy sledge on ice: deep, smooth, a singing edge"""
    r=X.rg('gld',seed); u=X.T(d+.1); n=r.standard_normal(len(u)); return bp(n,lo,lo*3.2)*.9*(.8+.2*np.sin(2*np.pi*2.3*u))+.30*bp(n,hi,hi*3)*(.7+.3*np.sin(2*np.pi*5.1*u+1))+.05*np.sin(2*np.pi*(640+20*np.sin(2*np.pi*.7*u))*u)
def drag(d,seed=0):
    """the same stone on earth: it grinds"""
    r=X.rg('drg',seed); u=X.T(d+.1); n=r.standard_normal(len(u)); return 1.1*bp(n,60,320)*(.55+.45*np.clip(np.sin(2*np.pi*1.6*u),0,1))+.45*bp(n,400,1800)*(.4+.6*np.clip(np.sin(2*np.pi*1.6*u+.2),0,1))
def flyby(d=1.6,seed=0): u=X.T(d); v=u/d; r=X.rg('fby',seed); n=r.standard_normal(len(u)); g=np.exp(-((v-.42)/.17)**2); y=(1.2*bp(n,70,420)+.9*bp(n,420,2600)+.5*bp(n,2600,8000)*g)*g; p=np.clip((v-.15)/.6,0,1); return X.fin(np.stack([y*np.cos(p*np.pi/2),y*np.sin(p*np.pi/2)],1))
def ratch(n=8,st=.075): return seq([(k*st,big_((0,X.log_knock(k%3,('D4','E4','F#4')[k%3]),.6),(0,X.chopstick_tick(k),.6),d=.3),.7+.03*k) for k in range(n)],n*st+.4)
def bucket(seed=0): return big_((0,X.log_knock(seed,'A3'),.9),(.01,X.thud_light(seed%2),.5),(.03,X.splash_small(seed%4),.35),d=.7)
def sigh(k=1): return X.hm(k,'flat')
def digit(k=0): return big_((0,stampy(k%3),.75),(0,gongb(k,(146.8,185.,220.)[k%3],2.2),.65),(0,chain(k,.4,6),.35),d=2.4)
def clockt(a,b,step=9,db=-1):
    for k,f in enumerate(range(int(a),int(b),step)): c(f,X.beam_click(k%4,('D5','A4')[k%2]),'S',(-.15,.15)[k%2],db)
night=lambda d: wind(d,170,620); town=lambda d: tile(X.market_loop(1),d); mill=lambda d: tile(X.market_loop(2),d)
# --- 0 the water comes at us; steps; three more throws; 1 the village runs in and asks
bed(0,s(1)+4,town,'air',db=0,fade=4); c(THR[0]-3,whoosh(1,.4,260,3000),'N',0,2); c(THR[0]+3,dip(big_((0,X.splash_huge(1),1.),(.05,X.splash_big(1),.8),(.35,X.bubbles(1,.8) if X.bubbles.__code__.co_argcount>1 else X.bubbles(1),.4),d=2.),.45,-5),'B',0,1)
for k,f in enumerate(THR[1:]): c(f-2,slosh(k+1),'N',(-.4,.35,-.2)[k],-1); c(f+6,X.hm(3+k,'happy'),'S',.1)
for k in range(5): c(20+14*k,X.foot_tok(k%4,1,.1),'S',(-.1,.1)[k%2],1)
c(s(1)-6,X.foot_tok(1,3,.12),'S',-.4,1); c(s(1)+2,X.crowd_gasp(1),'N',.2); c(pc(1,1)+2,X.hm(5,'question'),'S',-.4,2); c(pc(1,1)+13,X.hm(4,'question'),'S',.4,1); c(e(1)+4,X.moo(0,'ask'),'S',.5)
# --- 2-3 he turns the bucket over, sits; the clock
c(s(2)-5,bucket(1),'N',0,1); c(s(2)+4,X.set_down(1) if hasattr(X,'set_down') else bucket(2),'S',0); clockt(pc(2,1),J4+6); c(pc(2,1)+7,X.hm(2,'happy'),'S',0,1); c(s(3)+3,X.hm(6,'question'),'S',-.3,1); c(pc(3,1)+5,X.crowd_grumble(1,.8,5),'S',.4); c(pc(3,1)+16,X.ear_flick(1),'S',.5)
# --- 4 through the gate to the fire; the plan of gold; 5 the slab of light
c(J4+3,dip(big_((0,whoosh(2,1.,110,2000),1.),(.5,gongb(1,98.,2.4),.5),d=2.4),.6,-4),'N',0,2); bed(FIRE-16,PLAN+8,fire_,'bed',db=7,fade=10); bed(PLAN+8,J6-4,fire_,'air',db=3,fade=14); c(FIRE,big_((0,X.hero_boom(1,'D2'),1.),(.0,X.crowd_scream(1,1.2),.7),(.1,X.ground_collapse(1,1.2),.6),d=1.8),'N',0,2); c(FIRE+13,X.crowd_grumble(2,1.,7),'S',-.5)
c(PLAN-5,X.hm(1,'stern') if False else X.guess_pop(1,1),'S',-.3); c(PLAN,dip(big_((0,gongb(2,73.4,3.4),1.),(.03,wave_(1.8,1),1.),(.05,X.finish_chime(1,'D5'),.5),d=3.4),.5,-5),'B',0,2); c(s(5)-3,whoosh(3,.6,160,1800),'S',0); c(s(5)+6,wave_(1.0,2),'S',0,1); c(SLAB,dip(big_((0,X.slab_land(1) if X.slab_land.__code__.co_argcount else X.slab_land(),.9),(0,gongb(3,146.8,2.6),.7),(.02,ting(1,2349.,1.1),.6),d=2.6),.4,-5),'N',0,2); c(SLAB+12,X.hm(5,'question'),'S',.2,1)
# --- 6 the scales
c(J6+2,whoosh(4,.8,120,1900),'N',0,1); bed(J6+6,J7,mill,'air',db=0,fade=8); c(s(6)+4,X.pat_earth(1,2,.12),'S',-.3,1); c(pc(6,1)-4,creak(1,.9),'S',.2)
for k,f in enumerate(ELE): c(f,big_((0,X.thud_heavy(k%3),1.),(0,hull(k,.4),.5),d=.6),'N' if k%2==0 else 'S',(-.5,.4,-.3,.55)[k%4],-2+.15*k)
c(ELE[1],ele(1,.7),'S',-.4,1); c(ELE[4],ele(2,.6,1.2),'S',.5,1); c(ELE[8],ele(3,.6,.85),'S',.1,1); c(N25,digit(1),'B',0,1); c(N25+6,creak(2,1.),'S',0,1); c(N25+12,ele(4,1.),'N',.3,1); c(e(6)+6,X.crowd_gasp(2),'S',.5)
# --- 7 the road
c(J7,whoosh(5,1.2,100,1600),'N',0,2); bed(J7+8,J8,wind_(160,900),'air',db=4,fade=10); c(LINE7,big_((0,wave_(1.7,4),1.),(.1,X.beads(1,1.2,22),.4),d=1.9),'N',0,1); c(N70+4,digit(2),'N',0,1); c(N70+22,X.egret_squawk(1),'S',.6,-1)
# --- 8 left, right; two nights
c(J8,whoosh(6,.7,150,2000),'N',0,1)
for k in range(9): f=J8+8+7*k; f<CART and c(f,big_((0,X.foot_tok(k%4,1,.1),1.),(.01,X.pat_earth(k%3,1,.1),.7),d=.4),'S',(-.15,.15)[k%2],2-.2*k)
bed(NIGHT8[0]-6,CART,night,'air',db=3,fade=8); c(NIGHT8[0]+2,ting(1,1760.,1.),'S',-.4); c(NIGHT8[0]+10,X.moo(1,'calm'),'S',.4,1); c(NIGHT8[1]+2,ting(2,1318.,1.),'S',.4); c(NIGHT8[1]+8,sigh(1),'S',-.1,2); c(e(8)-2,puffn(2),'S',.4,1)
# --- 9 the cart
bed(CART-6,STDN+4,lambda d: tile(X.cart_loop(1) if X.cart_loop.__code__.co_argcount else X.cart_loop(),d),'bed',db=5,fade=6); c(CART+6,rope(1),'S',.3,1); c(STDN,big_((0,X.thud_heavy(1),1.),(0,creak(3,1.),.9),(.02,hull(1,.5),.7),d=1.3),'N',0,2); c(STDN+12,creak(1,1.1),'N',-.2,2); c(STDN+17,tremb(1,.7),'S',.4,1); c(BREAK-7,X.crowd_gasp(0),'S',.4,1)
c(BREAK,dip(big_((0,X.dam_burst(1) if X.dam_burst.__code__.co_argcount else X.dam_burst(),.7),(0,X.slab_crack(1) if X.slab_crack.__code__.co_argcount else X.slab_crack(),1.),(.0,X.hero_boom(2,'D2'),1.),(.03,X.ground_collapse(2,1.6),.9),d=2.4),.6,-7),'H',0,hush=5)
for k in range(4): c(BREAK+14+6*k,big_((0,X.log_knock(k,('A3','D4','B3','E4')[k]),1.),(0,X.dungeon_clank(k%2),.3),d=.6),'S',(-.7,.6,-.4,.8)[k],1-k*.6)
c(BREAK+36,X.wobble_board(1,.8,'D4',9.),'S',.5); c(BREAK+18,X.crowd_scream(2,.7),'S',.5,1)
# --- 10 fifteen hundred
bed(PULL-4,J11,drag,'bed',db=9,fade=8); [c(PULL+13*k,big_((0,X.crowd_push(k%3,.6,10),1.),(0,X.thud_heavy(k%3),.6),d=.9),'N' if k%2==0 else 'S',(-.35,.35)[k%2],-.5+.3*k) for k in range(5) if PULL+13*k<N15-3]; c(N15,dip(digit(3),.4,-5),'B',0,2); c(N15+4,X.crowd_push(1,1.4,16),'N',-.3,1); c(N15+20,X.crowd_push(2,1.2,16),'N',.1,2); c(e(10)+2,sigh(4),'S',-.3,1)
# --- 11 spades, wells
c(J11-4,whoosh(7,.8,140,2000),'N',0,1); bed(J11+4,CRANK,town,'air',db=0,fade=8)
for k,f in enumerate(DIG): f<WELLF[0]-2 and c(f,spade(k),'N',0,2)
c(DIG[0]+6,X.hm(3,'happy'),'S',0)
for k,f in enumerate(WELLF): c(f,big_((0,X.guess_pop(k%3,k%3),.9),(0,X.shovel_slam(k%3),.45),(.02,X.beam_click(k%4,('D5','E5','F#5','A5','B5','D6','E6')[k]),.6),d=.8),'N' if k%2==0 else 'S',(-.4,.4,-.5,.45,-.3,.6,-.6)[k],1-.2*k)
# --- 12 down in the well; up; two throws; he sits
c(CRANK-6,big_((0,whoosh(8,.4,150,1200),.6),(.25,X.splash_big(2),1.),(.35,X.gurgle(2,.8),.6),d=1.5),'N',0,1); bed(CRANK-4,UP12,lap(1),'air',db=3,fade=4); c(CRANK+2,ratch(8,.055),'N',0,1)
for k in range(3): c(CRANK+5+4*k,X.drip(k) if X.drip.__code__.co_argcount else X.drip(),'S',(-.4,.5,.1)[k],1)
c(T1-9,X.hm(3,'happy'),'S',0); c(T1-1,slosh(2),'N',.3,2); c(T1+8,slosh(3,.8),'S',-.5,1); c(T2-1,slosh(4),'N',-.3,2); c(T2+7,slosh(5,.8),'S',.5,1); c(SIT+2,bucket(2),'S',0,1); clockt(SIT+7,COLD-4)
# --- 13 the night comes; colder
bed(SIT+6,DAWN+8,night,'air',db=5,fade=14); c(NIGHT+6,whoosh(9,1.4,120,700),'S',0,1); c(NIGHT+16,X.egret_squawk(0),'S',-.7,-3); c(COLD-1,freeze(1,1.),'S',.2,0); c(COLD+4,tremb(1,.8),'S',0,1); c(FREEZE-3,freeze(2,1.6),'N',0,1); c(FREEZE+4,tremb(2,1.3),'S',0,2); c(FREEZE+10,X.moo(0,'huff'),'S',.5,1); c(FREEZE+18,crackle(1),'S',-.3,1)
# --- 14 the sun; the ice comes
c(DAWN+6,wave_(1.6,5),'S',-.2,0); c(DAWN+14,X.egret_squawk(1),'S',.6,-2); c(FRONT,dip(big_((0,freeze(3,1.3),1.),(0,flyby(1.7,1),.8),(.2,X.beads(2,1.,24),.4),d=2.1),.8,-5),'B',0,2); c(ARR,dip(big_((0,gongb(4,146.8,3.2),.8),(0,ting(1,2349.,1.6),.8),(.0,X.hero_boom(1,'D2'),.6),(.05,freeze(4,.8),.6),d=3.2),.5,-5),'N',0,2); c(ARR+8,X.crowd_gasp(1),'S',.4)
# --- 15 not a sound; the ice bursts
clockt(s(15)+1,BURST-6,9,0); c(s(15)+12,crackle(2),'S',.2,2); c(BURST-7,crackle(3),'S',-.2,3); c(BURST,dip(big_((0,X.slab_crack(2) if X.slab_crack.__code__.co_argcount else X.slab_crack(),.9),(0,X.beads(1,.9,30),.9),(0,freeze(5,.6),.8),(0,X.hero_boom(2,'D2'),.9),(.06,X.crowd_cheer(1,1.6),.6),d=2.4),.5,-6),'H',0,hush=4); c(BURST+11,X.thud_light(1),'S',0,1); c(BURST+16,bucket(3),'S',-.4); c(BURST+14,X.moo(1,'ask'),'S',.5,1); c(e(15)+8,X.laugh_small(1,4),'S',0)
# --- 16 the stone on ropes; a wheel; land
c(s(16)-8,whoosh(10,.8,140,2000),'N',0,1); bed(s(16)-4,LAND,lambda d: tile(X.raft_loop(1) if X.raft_loop.__code__.co_argcount else X.raft_loop(),d),'air',db=6,fade=6); c(s(16)+4,creak(2,1.),'S',0,1); c(KICK-8,X.trickle(1) if False else ballt(1),'S',.4,1); c(KICK,big_((0,X.wing_slap(1),.9),(0,boo(2,'D4'),1.),(.03,X.wing_boing(1,'A3',.6),.7),d=1.),'N',.3,2); c(KICK+13,X.wobble_board(2,.9,'D4',9.),'S',.6,1)
c(LAND,dip(big_((0,X.slab_land(2) if X.slab_land.__code__.co_argcount else X.slab_land(),1.),(0,X.hero_boom(1,'D2'),.8),(.02,creak(1,.8),.6),(.03,crackle(4),.5),d=1.8),.5,-5),'B',0,1); c(LAND+7,rope(2),'S',.2,1); c(ROPE,big_((0,X.crowd_push(1,.8,10),1.),(0,rope(3),.6),d=1.),'N',0,1); bed(ROPE,TEAF-4,lambda d: glide(d,80,1300,1),'bed',db=2,fade=10)
# --- 17 most of them go home
c(P15,digit(3),'N',0,1); c(P15+4,X.crowd_push(2,1.1,16),'S',0,2); c(GO17-1,big_((0,run_army(1.1,2),1.),(.05,X.crowd_cheer(2,1.),.5),(.1,X.wing_flap(1,6,14),.4),d=1.4),'N',0,2); c(P338,dip(digit(1),.35,-4),'B',0,1); c(P338+12,X.crowd_cheer(0,1.4),'S',.3,1)
# --- 18 again
c(e(17)+8,whoosh(11,.6,160,2000),'S',0); c(s(18)+6,X.hm(5,'question'),'S',-.4,1); c(T3-9,X.hm(2,'happy'),'S',0); c(T3-1,slosh(6),'N',-.3,2); c(T3+12,X.crowd_gasp(2),'S',.5,-2); c(T4-1,slosh(7),'S',.4,0); c(T4+14,X.crowd_scream(1,.7),'S',.5,0); c(T4+22,X.guess_pop(2,2),'S',0)
# --- 19 the tea house: steps on a wet floor; oh!; out of the door; plop
c(TEAF,whoosh(12,.6,160,2100),'N',0,1); bed(TEAF+4,SLIP,mill,'air',db=2,fade=6); bed(TEAF+4,SLIP+8,lap(3),'air',db=1,fade=6)
for k in range(5): f=s(19)+1+8*k; f<SLIP-3 and c(f,big_((0,X.foot_tok(k%4,1,.1),.8),(0,X.splash_small(k%4),.5),d=.5),'S',.5-.08*k,2)
c(s(19)+8,X.hm(4,'happy'),'S',.4,1); c(SLIP,dip(big_((0,X.wing_boing(2,'D4',.5),.7),(0,whoosh(13,.5,300,3600),.9),(.03,X.crowd_scream(0,1.2),.8),d=1.5),.4,-5),'N',.3,2); c(SLIP+6,big_((0,X.foot_tok(1,8,.05),1.),d=.7),'S',.2,1); bed(SLIP+2,SITD,lambda d: glide(d,200,2200,2),'bed',db=3,fade=4); c(FLY,X.slide_down(1,.7,'D6','A4'),'S',0,1)
c(SITD-10,X.wing_flap(2,3,9),'S',.2); c(SITD,big_((0,X.thud_heavy(2),1.),(0,X.heap_slump(1,.5),.6),(.02,X.wing_boing(1,'D3',.5),.5),d=1.),'N',0,2); c(SITD+9,X.plop(1,'D4'),'S',0,2); c(SITD+16,X.dungeon_clank(1),'S',-.4); c(SITD+20,X.chew(1,2),'S',.4,1)
# --- 20 it comes ... it is gone
bed(COME-12,PASS+4,lambda d: glide(d,60,900,3)*np.linspace(.2,1.,int((d+.1)*SR)+1)[:len(X.T(d+.1))],'bed',db=12,fade=8); c(COME,X.crowd_gasp(1),'S',0,1); c(COME+12,X.crowd_cheer(1,1.2),'S',-.4,1); c(PASS,dip(big_((0,flyby(1.5,2),1.),(.35,X.splash_huge(2),.6),(.45,X.hero_boom(2,'D2'),.8),d=2.2),.9,-6),'H',0,hush=3,at=.5); c(PASS+9,X.crowd_cheer(2,1.6),'N',.2,1); c(PASS+12,X.crowd_scream(2,.8),'S',-.2,1); bed(PASS+6,SCH,lambda d: glide(d,80,1500,4),'bed',db=4,fade=12); c(PASS+22,X.wing_boing(1,'A3',.5),'S',-.2)
# --- 21 forty-six; the board
c(s(21)+4,X.crowd_cheer(0,1.1),'S',.3); c(P46,dip(digit(2),.35,-4),'B',0,1); c(P46+12,X.crowd_push(0,.6,4),'S',0,1); c(SCH-3,whoosh(14,.6,170,2200),'S',0,1); c(SCH+3,X.brush_tick(1,2),'S',-.1,2); c(SCH+8,X.brush_tick(2,3),'S',.1,2); c(SCH+5,X.hm(5,'question'),'S',.3,1); c(TAP,dip(big_((0,ting(1,2349.,1.4),1.),(0,X.finish_chime(1,'D5'),.7),(0,boo(1,'D4'),.6),d=1.6),.3,-4),'N',0,2); c(TAP+8,X.crowd_cheer(1,.9),'S',.2)
# --- 22 four legs
c(SLIDE,big_((0,whoosh(15,.5,220,2600),.8),(.05,X.slide_down(2,.4,'A5','D4'),.6),d=.9),'N',-.2,2); c(FACE,dip(big_((0,eyes(0),.9),(.07,eyes(1),.9),(.0,pump(2),.6),d=.9),.3,-5),'N',.05,3); c(FACE+9,X.moo(1,'ask'),'N',0,3)
for k in range(5): f=TRY+3*k; f<SPLAT-3 and c(f,X.foot_tok(k%4,1,.1),'S',(-.3,.3)[k%2],2)
c(TRY+2,creak(1,.4),'S',0); c(SPLAT,dip(big_((0,X.thud_heavy(1),1.),(0,X.wing_slap(2),.8),(.02,X.wing_boing(1,'D3',.6),.7),(.05,crackle(5),.5),d=1.1),.3,-5),'B',0,3); c(SPLAT+6,X.moo(0,'huff'),'N',0,2); c(RUNL,big_((0,X.foot_tok(1,12,.05),1.),(.1,X.foot_tok(2,10,.055),.8),d=.9),'S',0,2); c(FACE2,big_((0,eyes(0),.8),(.07,eyes(1),.8),d=.6),'S',0,2); c(FACE2+5,puffn(1),'S',0,2); c(FACE2+12,X.moo(2,'bliss'),'N',0,2)
# --- 23 days; the gate; the stairs; the hall
c(WH,dip(big_((0,flyby(1.4,3),1.),(.2,X.moo(1,'huff'),.6),d=1.6),.5,-4),'N',0,2); bed(WH+6,FLYS,lambda d: glide(d,90,1700,5),'bed',db=8,fade=8); bed(WH+6,GATE,lambda d: steps(d,4,16),'bed',db=3,fade=8)
for k,f in enumerate(DAYS): c(f,big_((0,X.wing_slap(k%3),.5),(0,X.beam_click(k%4,('D5','E5','F#5','A5','D6')[k]),.9),d=.6) if k<4 else digit(2),'N',(-.2,.2)[k%2],-.5+.6*k)
c(GATE,big_((0,gongb(5,98.,3.),.8),(0,whoosh(16,.6,130,1800),.8),d=3.),'N',0,1); c(GATE+8,X.crowd_cheer(1,1.6),'S',.3,1); c(FLYS-2,whoosh(17,.6,140,2200),'N',0,1); c(INST,dip(big_((0,X.slab_land(1) if X.slab_land.__code__.co_argcount else X.slab_land(),1.),(0,X.hero_boom(1,'D2'),1.),(.02,gongb(6,146.8,3.),.7),d=3.),.4,-5),'B',0,1)
c(HALL+3,dip(big_((0,X.slab_land(3),.7),(0,X.hero_boom(2,'D2'),1.),(.05,gongb(7,73.4,4.),1.),(.08,wave_(2.,6),.8),(.12,X.crowd_cheer(1,1.9),.8),d=4.),.7,-6),'H',0,hush=3); [c(e(23)-4+5*k,big_((0,gun(k,.5),.7),(.12,X.beads(k%3,.7,22),.7),d=1.),'S',(-.6,.6,-.3,.4,0)[k],-.5) for k in range(5)]; c(e(23)+6,X.crowd_cheer(2,1.8),'N',-.2,1)
# --- 24 spring
c(SPR-6,whoosh(18,1.1,120,1900),'N',0,1); c(SPR+3,big_((0,wave_(2.,7),1.),(.2,X.trickle(1,1.2) if X.trickle.__code__.co_argcount>1 else X.trickle(1),.6),(.4,X.egret_squawk(1),.3),d=2.6),'N',0,2); bed(SPR+8,NF_-3,town,'air',db=1,fade=14); bed(SPR+8,NF_-3,lap(1),'air',db=-2,fade=14)
for k in range(4): c(SPR+24+9*k,X.bird_ask(k%3),'S',(-.7,.6,-.4,.7)[k],-1)
c(ASK,X.foot_tok(1,6,.09),'S',-.3,2); c(ASK+6,X.foot_tok(2,6,.09),'S',.4,2); c(DOWN-2,X.hm(5,'question'),'S',.4,2); c(DOWN+6,X.pat_earth(1,2,.12),'S',-.3,1); c(SHRUG+2,X.crowd_gasp(0),'S',0,1); c(e(24)+3,X.hm(6,'question'),'S',-.4,2); clockt(e(24)-4,s(25)-2)
# --- 25 the finger; 26 the buffalo
c(LOOKB,X.heads_turn(1,3,.3),'S',0,1); c(POINT,big_((0,whoosh(19,.3,400,3200),.8),(.06,X.guess_pop(1,1),.7),d=.7),'N',.1,2); c(POINT+9,X.heads_turn(2,4,.4),'S',.2,1)
for k in range(3): f=POINT+10+9*k; f<FACE3-4 and c(f,X.slurp(k%2) if X.slurp.__code__.co_argcount else X.slurp(),'S',.4,1)
c(FACE3,dip(big_((0,eyes(0),.9),(.07,eyes(1),.9),(.0,pump(2),.6),(.05,X.drip(1) if X.drip.__code__.co_argcount else X.drip(),.6),d=.9),.3,-5),'N',.05,3); c(FACE3+8,X.moo(2,'ask'),'N',.05,2)
for k in range(5): f=SLURP+7*k; f<UPH-2 and c(f,(X.slurp(k%2) if X.slurp.__code__.co_argcount else X.slurp()) if k%2==0 else X.gulp(k%3),'N' if k==0 else 'S',.1,2)
c(UPH+4,X.gulp(1),'S',.1,3); c(UPH+10,X.crowd_gasp(2),'S',-.4,1); c(BURP,dip(big_((0,X.moo(0,'huff'),.8),(0,X.snort_water(1),.9),(.05,pump(0),.6),d=1.),.3,-5),'N',.1,4); c(BURP+10,X.laugh_big(1,5),'S',-.4,1)
KEY=[(i,a) for i in range(27) for a in ((.35,.9) if e(i)-s(i)<60 else (.25,.55,.92))]
DEEP={(4,.92),(6,.92),(9,.92),(12,.92),(14,.92),(15,.9),(20,.92),(22,.92),(23,.92),(26,.9)}
json.dump([[at(i,a)-(4 if (i,a) in DEEP else 1),at(i,a)+(12 if (i,a) in DEEP else 9),-13 if (i,a) in DEEP else -6] for i,a in KEY],open('work/key.json','w'))
finish(mute=M.MUTE,ride=M.RIDE)
