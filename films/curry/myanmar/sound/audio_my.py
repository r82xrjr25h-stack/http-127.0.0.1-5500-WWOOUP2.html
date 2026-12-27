#!/usr/bin/env python3
"""audio_my.py: effects of the 300-curries film on the picture hits. c(frame, sound, size, left/right -1..1, dB, at=second inside the sound that lands on the frame): S light, N story, B story +1.5, H hero. Helpers: fx_tools.py. Music: music_my.py."""
from fx_tools import *
import music_my as M
M.film()
# ---- new for this film: lacquer bowls, spoons, sobs, sizzling soup, a rolling bowl, a crown on wood, oars
def dish(seed=0,big=1.,soup=.4):
    """a lacquered bowl with soup is put down: short woody ring, one small wave inside"""
    r=X.rg('dish',seed); d=.40; u=X.T(d); f=r.uniform(560,860)/big; y=sum(a*np.sin(2*np.pi*f*q*u+r.uniform(0,6))*np.exp(-u/v) for q,a,v in ((1,1.,.050),(1.71,.6,.034),(2.63,.42,.022),(4.05,.25,.012),(6.2,.14,.007)))+.7*np.sin(2*np.pi*150/big*u)*np.exp(-u/.035)+.25*bp(r.standard_normal(len(u)),2500,8000)*np.exp(-u/.003); y*=1-np.exp(-u/.0003)
    return X.fin(X.room(seq([(0,X.pan(y,r.uniform(.3,.7)),1.),(.045,X.plop(seed%4,('A4','C5','D5','E5')[seed%4]),soup*.35)],d+.25),'room',.14,True))
def dishes_in(d,n,seed=0,big=1.):
    """many bowls land, first a few, then all"""
    r=X.rg('dsi',seed); return X.fin(seq([((i/n)**.75*(d-.4)+r.uniform(0,.03),dish(seed+i%11,big*(1.3-.6*i/n),.3)*([1.3,.6] if i%2 else [.6,1.3]),r.uniform(.45,1)) for i in range(n)],d+.2))
def spoon(seed=0,n='D6'): return seq([(0,X.chopstick_tick(seed),.8),(.01,dish(seed+3,.75,.5),.9),(.03,tip(n),.35)],.8)
def tasted(seed=0): return seq([(0,X.slurp(seed,.30),.9),(.30,X.guess_pop(seed%3,seed%3),.35)],.7)
def boil(d,seed=0):
    """soup on a slow fire: bubbles and a breath of steam"""
    r=X.rg('boil',seed); n=int(d*SR)+1; y=.10*bp(r.standard_normal(n),900,4200)*(1+.4*np.sin(2*np.pi*.7*np.arange(n)/SR))
    for k in r.integers(0,max(1,n-6000),int(d*16)): m=min(2600,n-k); u=np.arange(m)/SR; f=r.uniform(240,620); y[k:k+m]+=r.uniform(.15,.6)*np.sin(2*np.pi*(f*u+f*9*u*u))*np.exp(-u/.016)
    return y
def sizz(d=1.4,seed=0):
    """poison: a hiss that crackles and sinks, with a thin glassy whine"""
    r=X.rg('siz',seed); u=X.T(d); e=np.minimum(1,u/.05)*np.exp(-u/(d*.42)); y=bp(r.standard_normal(len(u)),2600,9500)*e*(.6+.4*np.sin(2*np.pi*31*u)**2)+.35*X.osc(X.pts(d,[(0,1480),(.3,1290),(1,880)]))*e*(1+.4*np.sin(2*np.pi*7*u))
    for k in r.integers(0,len(u)-900,int(d*46)): m=700; y[k:k+m]+=r.uniform(.2,1.)*e[k]*bp(r.standard_normal(m),1200,6000)*np.exp(-np.arange(m)/r.uniform(30,110))
    return X.fin(X.room(X.pan(y,.5),'room',.18,True))
def sob(seed=0,n=4,f=205.,rate=2.7,big=1.):
    """a king cries: 'hu-hu-huuuh', every breath a step lower, wet and wobbling, more funny than sad"""
    r=X.rg('sob',seed); L=n/rate+.55; m=int(L*SR); f0=np.full(m,f*1.); a=np.zeros(m); b=np.zeros(m); q=0
    for i in range(n+1):
        last=i==n; p=(.55 if last else 1/rate*(1+.08*r.normal())); k=int(q*SR); w=int(p*SR); u=np.linspace(0,1,w); e_=min(m,k+w); g=np.where(u<.22,0,np.sin(np.pi*np.clip((u-.22)/.72,0,1))**.6); a[k:e_]=(g*(1.1 if last else 1-.06*i))[:e_-k]; b[k:e_]=(np.sin(np.pi*np.clip(u/.24,0,1)))[:e_-k]; f0[k:e_]=(f*(1.42-.06*i)*(1.16-.42*u))[:e_-k]; q+=p
    f0=np.convolve(np.pad(f0,300,'edge'),np.ones(601)/601,'valid')[:m]; y=X.voice(r,f0,a,[(0,'u'),(.5,'u'),(1,'a')],.14,1.0,1.0,.15,.05)*big; y=y/np.abs(y).max(); y+=.35*bp(r.standard_normal(m),900,5200)*b*.6; return X.fin(X.room(X.pan(y,.5),'street',.20,True))
def sniff(seed=0): r=X.rg('snf',seed); u=X.T(.26); y=bp(r.standard_normal(len(u)),1500,6500)*np.sin(np.pi*u/.26)**1.4*(1+.6*np.sin(2*np.pi*38*u)); return X.fin(X.room(X.pan(y,.5),'room',.10,True))
def wobble(seed=0,d=1.3,f=640.):
    """a bowl rolls on its rim, faster and faster, and lies still"""
    it=[]; t=0; g=.21
    while t<d: it.append((t,dish(seed+len(it)%5,.8+.04*(len(it)%3),0),.95*(1-t/d)**.55+.05)); t+=g; g=max(.028,g*.84)
    return X.fin(seq(it,d+.3))
def crownfall(seed=0):
    """a gold crown lands on boards: heavy ring, two small hops"""
    r=X.rg('crw',seed); d=2.2; u=X.T(d); one=lambda g:X.pan(sum(a*np.sin(2*np.pi*g*q*u+r.uniform(0,6))*np.exp(-u/v) for q,a,v in ((1,.9,.55),(1.52,.6,.42),(2.31,.5,.30),(3.47,.36,.20),(5.1,.22,.11)))*(1-np.exp(-u/.0006)),.5)
    return X.fin(X.room(seq([(0,X.thud_heavy(1),1.),(0,one(610.),.55),(.30,X.thud_light(0),.5),(.30,one(660.),.30),(.47,one(705.),.17),(.03,chain(seed,.6,7),.3)],d),'street',.20,True))
def oar(seed=0): return seq([(0,X.splash_small(seed),.55),(.06,X.lapping_loop(1)[:int(.5*SR)] if len(X.lapping_loop(1))>int(.5*SR) else X.splash_small(1),.5),(.22,X.raft_creak(seed,.4),.35)],.9)
def night(d,seed=0):
    """crickets far away"""
    r=X.rg('nig',seed); n=int(d*SR)+1; u=np.arange(n)/SR; y=np.zeros(n)
    for k in range(5): f=r.uniform(3600,5200); p=r.uniform(0,6); y+=r.uniform(.3,1)*np.sin(2*np.pi*f*u)*np.clip(np.sin(2*np.pi*r.uniform(17,24)*u+p),0,1)**2*np.clip(np.sin(2*np.pi*r.uniform(.7,1.2)*u+p),0,1)**.7
    return y*.35
water=lambda d: tile(X.lapping_loop(1),d)
def chat(d,seed=0): x=X.market_loop(seed,8.0); return tile(x,d)
def pops(n,d,seed=0): r=X.rg('pop',seed); return X.fin(seq([((i/n)*(d-.25)+r.uniform(0,.02),X.guess_pop(i%3,(i*2)%3)*([1.3,.6] if i%2 else [.6,1.3]) if X.guess_pop(0,0).ndim==2 else X.pan(X.guess_pop(i%3,(i*2)%3),.3+.4*(i%2)),r.uniform(.5,1)*(1-.4*i/n)) for i in range(n)],d+.2))
# --- 0-2 a storm of bowls; one place is empty; five spoons
c(2,big_((0,X.gong(1,True,'D3',2.),.7),(0,X.hero_boom(0,'D2'),.8),(.02,X.crowd_cheer(1,1.6),.5),d=2.),'H',0,hush=2); c(5,dishes_in((LAND-6)/30,34,1),'N',-.1,1); c(at(0,.22),X.laugh_big(1,7),'N',.1); c(pc(0,1)+4,X.slurp(1,.4),'S',.5)
c(BOARD,dip(big_((0,X.shovel_slam(1),.7),(0,X.thud_heavy(1),.9),(.02,chain(3,.8,10),.5),d=1.4),.45,-7),'B',.1,1); c(LAND,big_((0,dishes_in(.55,14,5),1.),(0,X.thud_heavy(0),.5),d=1.),'N',0,1); c(LAND+9,X.steam(0,.7,1),'S',.4)
c(SEE,X.crowd_gasp(1),'N',-.2,at=.3); c(SEE+11,X.hm(3,'question'),'N',.2); c(SEE+20,X.gulp(1),'S',-.4); c(POINT-1,X.wrong_honk(1,1),'S',.4); c(POINT+4,X.foot_tok(1,4,.085),'S',.6); c(PUT,big_((0,dish(2,1.25,.8),1.),(0,X.thud_light(1),.6),d=.7),'B',.2,2); c(PUT+5,tip('A5'),'S',.2); c(e(1)+6,X.crowd_cheer(0,.7),'S',-.4,-1)
for k,(f,n) in enumerate(zip(SPOON,('D6','A5','B5','F#5','E5','D6'))): c(f,spoon(k,n),'N',(-.6,-.3,0,.3,.6,0)[k],1)
c(SPOON[1]-3,tasted(1),'S',-.2); c(SPOON[3]+8,X.steam(1,.6,2),'N',.1); c(SPOON[4]+5,tasted(2),'S',.3); c(SPOON[5]+7,X.wing_boing(1,'D4',.5),'N',0); c(e(2)+2,X.egret_squawk(1),'S',.6)
# --- 3-5 out over the city; the stone; three rows of three rows; one swallow
c(s(3)-3,X.gong_soft(1),'N',0); c(OUT-3,X.wing_flap(1,5,9),'S',.5); bed(OUT-4,s(4)-3,wind_(180,800),'air'); c(OUT+6,X.egret_squawk(0),'S',-.6); c(NAME,dip(big_((0,X.gong(1,True,'D3',2.2),.8),(.03,X.finish_chime(1,'D5'),.35),d=2.2),.5,-7),'B',0,1); c(e(3)-2,X.small_gong(1,'A4'),'S',.3)
n=max(4,(e(4)-s(4)-4)//9)
for k in range(n): f=s(4)+1+k*9; c(f,big_((0,tock(k),.9),(.01,X.pat_earth(k%3,1,.1),.35),d=.6),'N' if k%2==0 else 'S',(-.25,.25)[k%2],1 if k==0 else 0)
c(TOLD+4,X.hm(2,'happy'),'S',.4); c(e(4)+1,tip('D6'),'S',-.2)
c(s(5)-1,big_((0,run_army(1.2,2),.8),(0,X.hero_boom(1,'D2'),.8),d=1.5),'B',0); c(ARMY-4,X.crowd_cheer(1,2.0),'N',-.2,1); c(ARMY+14,foot(1),'S',.4); c(at(5,.45),X.crowd_cheer(0,1.4),'S',.4); c(B3-1,pops(16,max(.5,(GULP-B3)/30),2),'N',.1); c(B3+4,X.slide_up(1,max(.4,(GULP-B3-6)/30),'D4','D6'),'S',-.3); c(GULP+2,dip(big_((0,X.gulp(1),1.),(0,X.gulp(3),.7),(.02,X.hero_boom(0,'A1'),.6),d=1.),.5,-6),'H',0,hush=6); c(e(5)-4,X.hm(6,'happy'),'N',.1); c(e(5)+5,X.wobble_board(1,.7,'E3',5.),'S',-.4,-1)
# --- 6-9 the soup shivers; riders; the news; the run; the river; the swimmer
bed(s(6)-3,RIDERS-1,lambda d: boil(d,1),'bed')
for k,f in enumerate(SOUP):
    if f<RIDERS-1: c(f,big_((0,X.hero_boom(k%2,'A1'),.9),(0,X.thud_heavy(k%3),.6),(.02,dish(k,1.1,.9),.35),d=1.),'B' if k else 'N',0,k*.6)
fx(RIDERS-2,gallop((NEWS-RIDERS+4)/30,7,.1,3),'story',.45,3); c(RIDERS+1,neigh(1,1.,1.),'B',-.4); c(RIDERS+9,X.crowd_cheer(1,1.1),'N',.4); c(mid(RIDERS,NEWS,.6),chain(4,.7,10),'S',.2); c(mid(RIDERS,NEWS,.75),neigh(3,.8,1.15),'S',.6)
c(NEWS-4,X.foot_tok(2,7,.075),'N',.5); c(NEWS+6,X.slide_down(1,.5,'E6','A4'),'S',.4); c(ARR+1,dip(big_((0,X.thud_heavy(2),.9),(.05,dishes_in(.5,9,8),.6),(.03,X.crowd_gasp(2),.7),d=1.2),.45,-6),'B',0,1); c(ARR+14,X.crowd_scream(0,.7),'N',.3); c(e(6)-2,X.gulp(4),'S',-.2)
c(s(7)-1,steps(max(.6,(JUMP-s(7))/30),3,11),'N',-.2,2); c(s(7)+8,X.crowd_scream(1,.8),'S',.4); c(at(7,.3),chain(6,.5,7),'S',-.4); c(JUMP,X.wing_boing(2,'A3',.6),'N',.1); c(ABOARD,dip(big_((0,X.logs_bump(1),.8),(0,X.thud_heavy(1),.8),(.04,X.splash_big(1),.6),(.05,dishes_in(.45,8,3),.45),d=1.6),.5,-7),'B',.1,2); c(ABOARD+3,steps(.7,5,11),'N',.15); c(ABOARD+12,X.raft_creak(1,.8),'N',-.3); c(e(7)+1,conch(1,196.,1.2),'N',.5)
bed(s(8)-6,s(10)-4,water,'bed',db=1); c(s(8)-2,big_((0,X.gong(2,True,'D3',2.2),.75),(.02,X.splash_big(0),.5),d=2.2),'B',0)
for k in range(max(2,(s(9)-s(8))//18)): c(s(8)+6+18*k,oar(k%4),'N' if k%2==0 else 'S',(-.6,.6)[k%2])
c(at(8,.45),X.crowd_grumble(1,.9),'S',.3); c(SOUTH+1,X.raft_creak(2,.9),'N',-.4); c(SOUTH+12,X.wing_flap(2,6,9),'S',.6); c(e(8)-3,X.crowd_cheer(0,.9),'S',-.3,-2)
c(s(9)-1,X.splash_big(2),'N',-.2,1); c(s(9)+9,X.moo(3,'huff'),'B',.1); c(POT+2,big_((0,X.ladle_pot(1,'A3',.4),.8),(.05,X.plop(2,'D4'),.5),d=1.2),'N',.1); c(BEHIND+1,X.snort_water(1),'N',.3)
for k in range(max(2,(s(10)-SWIM)//13)): c(SWIM+13*k,X.splash_small(k%4),'N' if k%2==0 else 'S',(-.5,.4)[k%2])
c(e(9)-2,X.moo(1,'calm'),'S',.4); c(e(9)+7,X.gurgle(1,.7),'S',-.3)
# --- 10-13 half; the cry; poor; a whole village
bed(s(10)-5,s(13)-5,night,'air'); bed(s(10)-5,s(13)-5,water,'bed',db=-3); c(s(10)+2,dishes_in(.6,6,4),'S',.3); c(s(10)+10,X.hm(6,'happy'),'S',0); c(VAN0+1,pops(18,max(.6,(LEFT-VAN0)/30),5),'N',0,2); c(HALF+4,dip(big_((0,X.shovel_slam(2),.6),(0,X.thud_heavy(1),.9),(.02,chain(8,.6,7),.4),d=1.2),.4,-7),'B',.1,1); c(LEFT+3,X.crowd_gasp(0),'N',-.3,at=.3); c(LEFT+13,X.hm(7,'question'),'N',.1); c(e(10)+2,sniff(1),'S',0,2)
c(s(11)+1,sniff(2),'S',.1,1); c(COVER-1,sob(1,3,215.,2.8),'N',0,1); c(WEEP-2,dip(sob(3,5,225.,2.6),.5,-3),'H',0,hush=5); c(WEEP+9,X.splash_small(1),'S',-.5); c(WEEP+16,X.splash_small(3),'S',.5); c(e(11)+2,X.crowd_grumble(0,.8),'S',.4,-2); c(e(11)+6,X.egret_squawk(2),'S',-.6)
c(s(12)+4,sniff(3),'S',-.1); c(POOR-1,X.wrong_honk(0,2),'S',.4); c(e(12)-1,sob(5,2,240.,2.9),'N',.1); c(e(12)+7,X.plop(1,'D5'),'N',.3)
bed(s(13)-6,s(14)-3,lambda d: chat(d,1),'bed',db=1); c(s(13)-1,X.tada(1),'N',0,-1); c(s(13)+7,dishes_in(1.0,14,9),'N',-.3); c(at(13,.35),X.laugh_small(1,4),'S',.5); c(VILL+2,tasted(3),'S',-.4); c(VILL+9,X.chew(1,2),'S',.4); c(EAT-1,X.crowd_cheer(1,1.9),'B',0,1); c(EAT+8,spoon(2,'F#5'),'S',.4); c(e(13)-3,X.laugh_big(2,6),'N',-.2); c(e(13)+4,X.moo(2,'bliss'),'S',.5)
# --- 14-16 nobody comes; the son; one bowl
bed(s(14)-3,LOST-4,wind_(220,900),'air',db=3); c(s(14)+3,X.egret_squawk(1),'S',-.5); c(s(14)+12,X.hm(1,'question'),'N',.1); c(NOBODY+1,X.wing_flap(1,4,8),'S',.5); c(NOBODY+12,X.wood_tok(1) if hasattr(X,'wood_tok') else X.hook_tok(1),'S',.2); c(LOST-1,gallop(max(.6,(TURN-LOST)/30),4,0,8),'N',-.2,1); c(LOST+4,puffn(1),'S',.4); c(TURN+2,X.crowd_grumble(1,.8),'N',.2); c(TURN+12,neigh(2,.8,1.2),'N',-.4); c(TURN+18,gallop(.9,5,0,6)*np.linspace(1,.15,len(gallop(.9,5,0,6)))[:,None],'S',.5)
bed(SLEEP-3,s(17)-4,night,'air',db=2); c(SLEEP+1,snore(1),'N',.1,1); c(SLEEP+27,snore(3),'N',.1); c(SLEEP+50,snore(5),'S',.1); c(at(14,.93),X.egret_squawk(0),'S',.5,-2)
bed(s(15)-5,s(16)-3,water,'bed'); c(s(15)-3,X.small_gong(1,'D5'),'N',-.3); c(s(15)+8,oar(2),'S',-.5); c(SON-1,conch(0,220.,1.2),'N',.5); c(GREET+3,X.logs_bump(2),'N',-.2); c(GREET+12,X.raft_creak(3,.8),'S',-.4); c(e(15)-3,X.crowd_cheer(0,1.1),'S',.4)
c(s(16)-3,X.wood_tok(2) if hasattr(X,'wood_tok') else X.foot_tok(2,2,.2),'S',0); c(s(16)+5,tip('D6'),'S',.3); c(BOWL+1,big_((0,dish(1,1.2,.9),1.),(.03,tip('A5'),.4),d=.9),'B',0); bed(s(16)+2,POISON,lambda d: boil(d,4),'bed'); c(e(16)-2,X.hm(2,'happy'),'S',-.2)
# --- 17-19 green; three hundred; one
c(s(17)+3,X.drip(1,'D5'),'N',.2); c(POISON,dip(big_((0,sizz(1.6,1),.9),(0,X.sub_drop(1,1.),.8),(.01,X.gong(0,False,'G#3',2.),.45),d=2.),.45,-7),'H',0,hush=6); c(POISON+10,X.bubbles(1,.9,11),'N',.3); c(e(17)-4,X.crowd_gasp(1),'N',-.4,at=.3); c(e(17)+4,X.hm(4,'flat'),'S',0)
c(s(18)-2,big_((0,X.gong(1,True,'D3',2.),.7),(.02,X.crowd_cheer(1,1.4),.4),d=2.),'B',0); c(s(18)+4,dishes_in(max(1.2,(e(18)-s(18))/30),30,7),'N',.2,1); c(s(18)+10,X.laugh_big(1,8),'N',-.1); c(BEF+3,X.laugh_big(3,6),'S',.3); c(NOTHING,X.wing_boing(3,'D4',.5),'N',.3); c(e(18)-2,X.hm(6,'happy'),'S',-.3)
c(HIT,dip(big_((0,dish(0,1.5,1.),1.),(0,X.thud_heavy(0),.6),(.02,X.splash_small(2),.6),d=1.),.4,-5),'H',-.1,hush=14); c(HIT+8,wobble(1,1.2),'N',-.3,1); c(HIT+6,sizz(1.,3),'S',-.5); c(ONE-2 if ONE-HIT>18 else HIT+20,crownfall(1),'B',.2,1); bed(HIT-2,s(20)-2,night,'air',db=2)
for k in range(5): f=mid(ONE+8,s(20)-4,k/5); f>HIT+24 and c(f,X.drip(k%3,('A4','F#4','E4','D4','B3')[k]) if k%2 else X.steam(k,.35,0)*.7,'S',(-.5,.5)[k%2],-2)
# --- 20-21 another name; and you
c(s(20)-1,X.gong_soft(1),'N',0); c(s(20)+10,X.hm(5,'flat'),'S',.5); 
m=max(4,min(12,(NEWN-DIM-6)//4))
for k in range(m): c(DIM+4*k,X.chopstick_tick(k) if k%2 else tip(('D6','B5','A5','F#5','E5','D5')[k%6]),'S' if k%3 else 'N',(-.5,.5,-.2,.2)[k%4])
c(NEWN+1,dip(big_((0,stampy(1),1.),(0,X.gong(1,True,'D3',2.2),.7),(.02,rock(2,1.3,.4),.6),d=2.2),.45,-7),'H',0,hush=6); c(NEWN+11,X.crowd_gasp(2),'N',.4,at=.3); c(NEWN+20,rocks_in(8,.7,2),'S',-.3); c(e(20)-3,X.gulp(2),'S',.4); c(e(20)+5,X.laugh_small(2,3),'S',.5)
c(s(21)-2,dish(3,1.2,.6),'N',-.1); c(s(21)+9,X.hm(3,'question'),'S',.1)
for k,f in enumerate(POPS): c(f,big_((0,dish(4+k,1.15-.1*k,.8),1.),(0,X.guess_pop(k,k),.6),(.03,tip(('A5','B5','D6')[k]),.4),d=.8),'B' if k==2 else 'N',(-.4,.4,0)[k],1)
c(e(21)+1,tasted(4),'N',.1); c(e(21)+11,X.moo(4,'bliss'),'N',.4); c(e(21)+16,X.wing_flap(3,8,9),'S',-.4); c(NF_-14,seq([(0,X.tada(1),.5),(0,X.hero_boom(1,'D2'),.4),(.02,dish(1,1.3,0),.6)],.5),'N',0)
json.dump([[at(i,a)-1,at(i,a)+9,-6] for i,a in ((0,.2),(0,.6),(0,.9),(1,.4),(1,.85),(2,.3),(2,.8),(3,.4),(3,.8),(4,.5),(5,.2),(5,.5),(5,.9),(6,.3),(6,.7),(6,.9),(7,.4),(7,.8),(8,.4),(8,.8),(9,.3),(9,.7),(10,.4),(10,.7),(11,.6),(12,.6),(13,.4),(13,.9),(14,.3),(14,.7),(14,.9),(15,.6),(16,.5),(17,.4),(17,.85),(18,.5),(19,.5),(20,.4),(20,.8),(21,.6))],open('work/key.json','w'))
finish(mute=M.MUTE,ride=M.RIDE)
