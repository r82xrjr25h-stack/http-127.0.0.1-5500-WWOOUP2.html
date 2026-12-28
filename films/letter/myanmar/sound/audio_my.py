#!/usr/bin/env python3
"""audio_my.py: effects of the golden-letter film on the picture hits. c(frame, sound, size, left/right -1..1, dB, at=second inside the sound that lands on the frame): S light, N story, B story +1.5, H hero. Helpers: fx_tools.py. Music: music_my.py."""
from fx_tools import *
import music_my as M
M.film()
# ---- new for this film: a glowing pen on gold, rubies, ship, storm, safe, telephone
def goldpen(d,seed=0):
    """a red-hot steel point cuts letters into gold: small sweet scratches with a hiss under them"""
    r=X.rg('gpn',seed); n=int(d*SR)+1; u=np.arange(n)/SR; g=np.clip(np.sin(2*np.pi*3.1*u+.7*np.sin(2*np.pi*.9*u)),0,1)**.5; y=.35*bp(r.standard_normal(n),3200,9500)*(.25+.75*g)+.5*bp(r.standard_normal(n),1100,2600)*g*(.6+.4*np.sin(2*np.pi*46*u))
    for k in r.integers(0,max(1,n-1200),int(d*22)): m=1100; y[k:k+m]+=r.uniform(.3,1.1)*bp(r.standard_normal(m),2500,9000)*np.exp(-np.arange(m)/r.uniform(30,150))
    return X.fin(X.room(X.pan(y,.45),'room',.12,True))
def ruby(seed=0,n='D6'): return seq([(0,ting(seed,X.nf(n)*(2 if X.nf(n)<1500 else 1),.5),.8),(0,X.chopstick_tick(seed),.7)],.55)
def rain_(d):
    r=X.rg('rai',2); n=int(d*SR)+1; return .5*bp(r.standard_normal(n),900,7000)*(.85+.15*np.sin(2*np.pi*.8*np.arange(n)/SR))+.3*bp(r.standard_normal(n),200,900)
def thud_far(seed=0,d=1.8):
    """thunder over water"""
    r=X.rg('thf',seed); u=X.T(d); y=X.lp(r.standard_normal(len(u)),170)*5*(1-np.exp(-u/.02))*np.exp(-u/.5)*(1+.5*np.sin(2*np.pi*3.1*u+1))+.5*bp(r.standard_normal(len(u)),500,3000)*np.exp(-u/.05); return X.fin(X.room(X.pan(y,.5),'street',.35,True))
def sails(seed=0,d=.9):
    """canvas fills with wind"""
    r=X.rg('sai',seed); u=X.T(d); y=bp(r.standard_normal(len(u)),110,1400)*np.sin(np.pi*np.clip(u/d,0,1))**.7*(.6+.4*np.sin(2*np.pi*(13-6*u/d)*u)); y[:900]+=1.4*bp(r.standard_normal(900),200,2400)*np.exp(-np.arange(900)/160); return X.fin(X.room(X.pan(y,.5),'street',.18,True))
def bolt(seed=0,big=1.):
    """a steel door falls shut: heavy low blow, ringing plate, bolts"""
    r=X.rg('blt',seed); u=X.T(1.8); y=1.4*np.sin(2*np.pi*(48*u+60*.03*(1-np.exp(-u/.03))))*np.exp(-u/.22)*big+sum(a*np.sin(2*np.pi*f*u+r.uniform(0,6))*np.exp(-u/v) for f,a,v in ((131,.6,.5),(207,.45,.42),(318,.35,.3),(497,.25,.2),(811,.16,.12)))+.6*bp(r.standard_normal(len(u)),200,3000)*np.exp(-u/.02); y*=1-np.exp(-u/.0006); return X.fin(X.room(seq([(0,X.pan(y,.5),1.),(.16,X.hook_tok(1),.5),(.27,X.hook_tok(2),.45),(.36,X.hook_tok(3),.4)],1.9),'street',.28,True))
def hinge(seed=0,d=.9):
    """the safe opens after a hundred years: wheel ticks, then a long steel groan"""
    r=X.rg('hng',seed); u=X.T(d); f=X.osc(X.pts(d,[(0,170),(.35,235),(.6,205),(1,300)])); y=np.tanh(2.2*f)*(.5+.5*np.sin(2*np.pi*31*u))*np.sin(np.pi*u/d)**.6; y=bp(y,240,3000)+.12*bp(r.standard_normal(len(u)),900,4000)*np.sin(np.pi*u/d); return X.fin(X.room(X.pan(y,.5),'street',.32,True))
def ratch(n=8,dt=.045,seed=0): return seq([(i*dt,X.hook_tok(seed+i%4),.6+.4*(i%2)) for i in range(n)],n*dt+.3)
def phone_(seed=0):
    """a message was read, long ago: two soft glass notes, the second one lower"""
    u=X.T(.5); one=lambda f:X.pan(sum(a*np.sin(2*np.pi*f*q*u)*np.exp(-u/v) for q,a,v in ((1,1.,.13),(2.01,.35,.06),(3.02,.15,.03)))*(1-np.exp(-u/.002)),.5); return X.fin(X.room(seq([(0,one(1318.5),.9),(.13,one(880.),1.)],.75),'room',.18,True))
def oldletter(seed=0,d=.5):
    """thin gold sheet bends and crinkles"""
    r=X.rg('old',seed); it=[]
    for k in range(int(d*34)): u=X.T(.06); f=r.uniform(1500,5200); it.append((r.uniform(0,d-.07),X.pan(sum(a*np.sin(2*np.pi*f*q*u+r.uniform(0,6))*np.exp(-u/v) for q,a,v in ((1,.7,.012),(1.7,.5,.008),(2.9,.3,.005)))+.4*bp(r.standard_normal(len(u)),1200,7000)*np.exp(-u/.006),r.uniform(.35,.65)),r.uniform(.3,1)))
    return X.fin(X.room(seq(it,d+.1),'room',.14,True))
def night(d,seed=0):
    r=X.rg('nig',seed); n=int(d*SR)+1; u=np.arange(n)/SR; y=np.zeros(n)
    for k in range(5): f=r.uniform(3600,5200); p=r.uniform(0,6); y+=r.uniform(.3,1)*np.sin(2*np.pi*f*u)*np.clip(np.sin(2*np.pi*r.uniform(17,24)*u+p),0,1)**2*np.clip(np.sin(2*np.pi*r.uniform(.7,1.2)*u+p),0,1)**.7
    return y*.35
water=lambda d: tile(X.lapping_loop(1),d); ship_=lambda k=0: X.raft_creak(k,.9)
def clock(n=4,dt=.32): return seq([(i*dt,X.chopstick_tick(i%2),1. if i%2==0 else .7) for i in range(n)],n*dt+.2)
# --- 0-3 the pen; the rubies; the name; the globe
c(1,dip(big_((0,X.hero_boom(0,'D2'),.7),(0,goldpen(1.5,1),1.),(.02,X.steam(0,.8,1),.35),d=1.7),.9,-5),'H',0); c(6,X.steam(1,.7,1),'S',-.3); c(FACE,big_((0,X.gong(1,True,'D3',2.),.75),(.02,X.finish_chime(1,'D5'),.35),d=2.),'B',0); c(FACE+3,goldpen(.8,4),'N',.2); c(at(0,.93),X.hm(6,'happy'),'S',-.2)
for k,f in enumerate(RUB): c(f,ruby(k,('D6','A5','B5','F#5','E5','D5')[k%6]),'N' if k%4==0 else 'S',-.7+1.4*k/22,-1.5 if k%2 else 0)
c(pc(1,1)+4,X.beads(1,.5,20),'S',.1); c(LASTR-8,X.slide_up(1,.24,'A4','D6'),'S',.4); c(LASTR,big_((0,ruby(3,'D6'),1.),(0,X.thud_light(1),.5),(.03,X.finish_chime(1,'D5'),.5),d=1.),'B',.3); c(e(1)+3,X.tada(1),'S',.4,-2)
c(NAME,dip(big_((0,X.gong(2,True,'D3',2.3),.9),(0,X.shovel_slam(1),.55),(.02,chain(3,.8,10),.45),d=2.3),.5,-6),'H',0,hush=4); c(NAME+9,ele(1,.8),'N',.6); c(at(2,.75),X.crowd_cheer(1,1.2),'N',-.3)
c(s(3)-3,scrape(1,.8),'S',.1); c(s(3)+3,X.gong_soft(1),'N',0); c(s(3)+12,X.raft_creak(2,.9),'S',-.3); c(GEO,big_((0,X.wing_boing(1,'D4',.5),.9),(0,X.guess_pop(1,1),1.),(.04,X.hm(5,'flat'),.6),d=.9),'B',.2,1); c(e(3)-6,X.hm(3,'question'),'S',.3); c(e(3)+3,tip('A5'),'S',.2)
# --- 4-6 into the tusk; the trunk; three years
c(s(4)-2,oldletter(1,.9),'N',-.2,1); c(s(4)+10,X.crowd_push(1,.6,2) if 0 else X.hm(4,'question'),'S',-.4); c(ROLL+2,big_((0,tock(1),.7),(.02,oldletter(2,.3),.8),d=.7),'N',.1); c(ROLL+11,X.beads(2,.4,14),'S',.2); c(LID,dip(big_((0,tock(2),1.),(0,X.thud_heavy(1),.7),(.02,X.small_gong(1,'D5'),.4),d=1.1),.4,-5),'B',.1,1); c(LID+7,X.crowd_cheer(0,.7),'S',-.3,-1)
bed(316,s(6)+6,water,'bed',db=1,fade=22); c(s(5)-2,X.egret_squawk(1),'S',.5); c(s(5)+3,foot(1),'S',-.3); c(s(5)+14,foot(2),'S',-.1); c(TIE-3,X.stretch(1,.25,True),'S',.2); c(TIE,X.guess_pop(2,2),'N',.1); c(TIE+8,ele(3,.55,1.15),'N',.1); c(GIVE,big_((0,X.logs_bump(1),.6),(0,X.finish_chime(1,'D5'),.5),(.05,X.hm(2,'happy'),.6),d=1.2),'N',.5,1); c(GIVE+6,X.crowd_cheer(1,.8),'S',-.3)
bed(s(6)-14,530,water,'bed',db=3,fade=20); bed(s(6)-10,STORM+8,wind_(180,800),'air',db=2,fade=16); bed(STORM-3,YR[1]+8,rain_,'bed',db=3); c(424,big_((0,sails(1),1.),(.05,ship_(1),.6),d=1.3),'N',.4); c(s(6)+5,X.splash_big(1),'N',0)
for k,f in enumerate(YR): c(f,big_((0,X.small_gong(k,('D5','F#5','A5')[k]),.8),(0,X.thud_light(k%2),.6),d=.9),'N',0,k*.5)
c(STORM+2,thud_far(1),'B',-.3,2); c(STORM+9,X.splash_big(2),'N',.4,1); c(YR[1]+6,ship_(3),'S',-.3); c(YR[1]+12,X.egret_squawk(0),'S',.6); c(FOG+4,X.small_gong(0,'D4',1.6),'N',.3); c(FOG+13,X.egret_squawk(2),'S',-.5); c(s(7)-11,conch(1,147.,1.),'S',.2)
# --- 7-10 George; the coach; the label; the jaw
bed(506,614,fire_,'bed',fade=18); c(63,X.raft_creak(3,.6),'S',0); c(172,steps(.9,3,10),'S',.3); c(s(7)+3,ting(1,2100.,.5),'S',.1); c(s(7)+9,X.hm(3,'question'),'N',0); c(s(7)+20,X.hm(1,'question'),'S',-.2); c(FEAST-3,X.steam(1,.6,2),'S',-.4); c(FEAST+1,big_((0,X.ladle_pot(1,'A4',.4),.8),(.03,X.hm(6,'happy'),.8),d=.9),'N',-.2,1); c(FEAST+9,X.chew(1,2),'N',-.1,1); c(WEB+4,X.stretch(2,.3,False),'S',.4); c(WEB+2,clock(4,.32),'S',.3,1); c(e(7)+3,X.bird_ask(1),'S',.4); c(e(7)+7,X.gulp(1),'S',-.1)
fx(603,gallop(68/30,2,1.,3),'story',.5,2); bed(594,676,lambda d: tile(X.cart_loop(1),d),'bed',db=1,fade=16); c(s(8)+4,neigh(1,.9,1.),'N',-.3); c(s(8)+14,chain(4,.8,12),'S',.2); c(COACH2+9,puffn(1),'S',.4); c(COACH2+16,X.snip(1,2,.2),'S',-.2); c(e(8)-6,neigh(3,.6,1.15),'S',.5); c(e(8)+2,chain(6,.6,8),'S',.3)
c(LIBR-6,X.door_creak(1,.8),'S',-.3); c(720,X.thud_light(1),'S',0); c(LIBR+6,clock(5,.34),'S',.4); c(LIBR+15,X.hm(1,'question'),'N',0); c(PEN+1,goldpen(.8,7)*.8,'N',.1); c(PEN+14,X.hm(2,'happy'),'S',.1); c(STAMP,dip(big_((0,stampy(1),1.),(0,X.gong(0,True,'B2',1.5),.4),d=1.6),.4,-7),'H',.1,hush=7); c(STAMP+9,X.beads(1,.3,10),'S',.5); c(e(9)+4,tip('A5'),'S',-.1)
c(s(10)+2,X.hm(4,'flat'),'N',-.1); c(s(10)+9,X.ear_flick(1),'S',.6); c(JAW,dip(big_((0,X.slide_down(1,.35,'E6','A4'),.6),(.22,X.thud_heavy(1),1.),(.24,X.shovel_slam(1),.7),(.27,X.crowd_gasp(1),.6),d=1.4),.6,-6),'B',0,2); c(JAW+13,X.wrong_honk(1,2),'S',.4); c(JAW+17,ele(5,.5,.8),'S',.7)
# --- 11-14 the harbour; the young king; push; dark
bed(812,DOOR+5,water,'bed',db=2,fade=20); bed(s(11)+18,s(11)+44,night,'air',db=1); c(s(11)+3,X.egret_squawk(1),'S',.5); c(s(11)+9,ele(2,.9,.9),'N',-.4); c(PORT+4,X.wing_flap(1,5,8),'S',-.3); c(WAITF+2,X.hm(3,'question'),'S',.3); c(WAITF+13,X.steam(1,.9,1),'S',-.4); c(WAITF+22,X.egret_squawk(0),'S',.5); c(e(11)-2,foot(3),'S',-.3,-1)
c(DOOR,dip(big_((0,X.shovel_slam(2),.7),(0,X.thud_heavy(2),.8),(.02,X.tada(1),.7),d=1.4),.5,-5),'B',0,1); c(903,X.door_creak(2,.8),'S',0); c(DOOR+7,steps(.8,2,8),'N',0); c(976,steps(.8,3,9),'N',.1); c(DOOR+15,X.crowd_cheer(0,.8),'S',.5,-2)
for k in range(4): c(HOP+k*8,X.foot_tok(k,1,.1) if k%2 else X.guess_pop(k%3,k),'S',(-.2,.2)[k%2])
c(PEEK+1,X.hm(6,'happy'),'N',.1); c(e(12)+2,X.laugh_small(1,3),'S',.3)
for k,f in enumerate(PU[:3]): c(f,big_((0,oldletter(3+k,.4),1.),(0,(X.thud_light(k%2),X.thud_heavy(0),X.thud_heavy(1))[k],.7),(.02,X.wrong_honk(k,1),.25),d=.8),'N',.1,k); c(f+7,X.hm((1,3,7)[k],'question'),'S',(-.3,-.1,.4)[k])
c(PU[3],dip(big_((0,oldletter(9,.7),1.),(0,X.thud_heavy(2),.8),(.05,X.slide_down(2,.4,'D6','A4'),.4),d=1.1),.5,-5),'B',.1,2); c(PU[3]+10,X.crowd_gasp(2),'S',.4,at=.3); c(e(13)+3,X.gulp(3),'S',-.2)
c(s(14)-1,steps(.7,4,7)*np.linspace(1,.25,len(steps(.7,4,7)))[:,None],'S',-.3); c(DARK-4,X.door_creak(2,.8),'S',0); c(DARK+4,big_((0,X.thud_heavy(0),.8),(.02,X.hero_boom(0,'A1'),.5),d=1.),'N',0); c(DARK+9,X.steam(2,.6,2),'S',.2); bed(DARK-10,s(15)+8,night,'air',db=-1,fade=16); c(e(14)+4,clock(3,.36),'S',.4)
# --- 15 five kings, three palaces, one sleeper
for k,f in enumerate(KINGS): c(f,big_((0,X.guess_pop(k%3,k),1.),(0,X.thud_light(k%2),.6),(.02,chain(k+2,.4,6),.45),d=.7),'B' if k==0 else 'N',(0,-.3,.3,-.2,.2)[k],k*.5)
bed(P1-9,P2+14,wind_(180,900),'air',db=2,fade=14); c(P1-3,X.door_creak(0,.7),'S',0,-1)
for k,f in enumerate(PALF): c(f,big_((0,X.roof_tiles(k,9,.05,False),.7),(0,X.heap_slump(k,.9),1.),(.02,X.thud_heavy(k),.8),d=1.3),'B' if k==0 else 'N',(-.5,.5,0)[k],1)
c(P1+20,X.moo(1,'calm'),'S',.5); c(P2+1,X.dungeon_clank(1),'S',-.3); c(P2+10,tip('D6'),'S',0)
for k,f in enumerate((P3-4,P3+22,P4+10)): c(f,snore(1+2*k)*.8,'N',.1)
c(CLOSE-14,hinge(3,.5),'S',-.2); c(CLOSE-3,dip(bolt(1),.5,-4),'H',0,hush=6)
# --- 16-17 light; a face; not Indian; Burmese
c(OPEN-3,ratch(6,.05,1),'N',0); c(OPEN+4,hinge(1,.95),'N',.2,1); c(HE,steps(.5,6,8),'S',.4); c(HE+10,X.hm(3,'question'),'S',.2); c(FOUND,dip(big_((0,X.gong(1,True,'D3',2.),.7),(0,X.finish_chime(1,'D5'),.7),(.03,X.crowd_gasp(0),.5),d=2.),.5,-6),'B',0,2); c(FOUND+12,X.laugh_small(2,3),'N',.1); c(e(16)+4,X.crowd_cheer(0,.8),'S',0,-2)
c(s(17)+2,ting(2,1900.,.5),'S',-.4); c(s(17)+10,X.hm(1,'question'),'N',0); c(HUNT+1,X.beads(3,.4,12),'S',.2); c(HUNT+9,X.hm(4,'question'),'S',.3); c(NOTIN+4,big_((0,X.wrong_honk(1,2),.8),(.12,X.wing_boing(2,'A3',.5),.7),d=.9),'N',.3); c(NOTIN+12,X.wing_flap(2,4,9),'S',.6)
for k in range(3): c(BUR-3+4*k,big_((0,ruby(k,('D6','F#5','A5')[k]),.8),(0,X.thud_heavy(k),.7),(.02,X.gong(k,k==2,'D3',2.),.5),d=1.8),'B' if k<2 else 'H',(-.4,0,.4)[k],k,**({'hush':3} if k==2 else {}))
c(BUR+14,X.crowd_cheer(1,1.4),'N',.1); c(BUR+18,X.laugh_big(1,5),'S',-.2)
# --- 18 the dream of the letter
c(s(18)-2,ting(3,2350.,1.2),'S',-.3); c(s(18)+10,X.beads(1,.7,24),'S',.3); c(DREAM,X.bubbles(1,.5,11),'S',0); bed(DREAM-9,s(19)+10,water,'bed',fade=18); c(DREAM-9,X.finish_chime(2,'D5'),'S',0,-1); c(1535,X.slide_down(1,.6,'A5','D5'),'S',.3,-6); c(1536,X.beads(4,.6,18),'S',.3,-4); c(1547,X.hm(4,'question'),'S',.3); c(SHAKE,dip(big_((0,X.thud_heavy(1),.7),(0,X.pat_earth(1,1,.1),.8),(.02,X.finish_chime(2,'D5'),.6),d=1.3),.4,-4),'B',0,1); c(SHAKE+5,X.crowd_cheer(1,1.6),'N',-.2,1)
for k,f in enumerate(WORDS): c(f+7,big_((0,X.small_gong(k,('D5','E5','F#5','A5','D6')[k],.8),.9),(0,X.guess_pop(k%3,k),.6),d=.9),'N',-.6+.3*k)
c(e(18)+2,ele(4,.8,1.05),'N',-.6,-2); c(e(18)+5,X.egret_squawk(1),'S',.4)
# --- 19 seen 1758; the trunk; 20 two hundred and fifty years
bed(s(19)-9,NF_-6,water,'bed',db=2,fade=18); c(1650,X.thud_light(2),'S',-.4); c(PHONE+1,phone_(1),'N',0,2); c(PHONE+12,X.hm(5,'flat'),'S',0); c(pc(19,1)+2,phone_(1)*.6,'S',.1); c(BACK+3,X.steam(1,.8,1),'S',0); c(BACK+11,foot(2),'S',-.5)
for k in range(3): c(PAT+6+12*k,big_((0,X.pat_earth(k,1,.1),.9),(0,X.guess_pop(k,k),.35),d=.5),'N',-.2,-k)
c(PAT+15,X.hm(6,'happy'),'N',.1); c(e(19)+3,ele(1,.5,1.2),'S',-.5)
c(s(20)-2,big_((0,X.gong_soft(1),.8),d=2.),'N',0); c(s(20)+4,X.egret_squawk(0),'S',.1); c(BOARD,dip(big_((0,X.shovel_slam(1),.6),(0,X.thud_heavy(1),.8),(.02,chain(5,.9,9),.5),d=1.4),.4,-6),'B',.1,1); c(BOARD+15,X.raft_creak(1,.9),'S',-.4); c(B20:=pc(20,2)+4,X.ear_flick(2),'S',-.3); c(e(20)+2,snore(3)*.7,'S',.4,-1)
bed(SEA,NF_-4,wind_(180,700),'air',db=1); c(SEA+12,X.egret_squawk(2),'S',.5,-1); c(SEA+24,ele(2,.9,.85)*.7,'S',-.3); c(SEA+34,X.wing_flap(1,3,8),'S',.3)
json.dump([[at(i,a)-1,at(i,a)+9,-6] for i,a in ((0,.3),(0,.85),(1,.3),(1,.6),(2,.7),(3,.5),(3,.85),(4,.2),(4,.7),(4,.95),(5,.2),(5,.5),(5,.9),(6,.3),(6,.65),(7,.3),(7,.9),(8,.3),(8,.6),(9,.3),(9,.65),(9,.95),(10,.3),(10,.8),(11,.2),(11,.7),(12,.3),(12,.6),(13,.3),(13,.8),(14,.7),(15,.1),(15,.35),(15,.6),(15,.8),(16,.4),(16,.9),(17,.2),(17,.6),(17,.95),(18,.3),(18,.55),(18,.85),(19,.4),(19,.9),(20,.2),(20,.55),(20,.9))],open('work/key.json','w'))
finish(mute=M.MUTE,ride=M.RIDE)
