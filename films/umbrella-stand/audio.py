#!/usr/bin/env python3
"""audio.py — film "The Umbrella Stand That Faked a Monster". One original tune in D: it tiptoes at night, reels in the newsroom, hops with the monster. 120 BPM, one beat = 15 frames; the hopping part starts exactly on the word "hopping". Reads work/words.json + work/N."""
from score import *
f=lambda i:w(i)*30; Q=.5; b=lambda n:n*Q; F_=lambda k:k/30
P.update(fid=110,pipe=109,whis=78,acc=21,cali=82,cello=42,block=115,wood=12,upr=0,gtr=24)
CH.update(D=['F#3','A3','D4'],Dm=['F3','A3','D4'],G=['G3','B3','D4'],C=['E3','G3','C4'],A=['E3','A3','C#4'],Gm=['G3','A#3','D4'],Bm=['F#3','B3','D4'],Em=['G3','B3','E4'],A7=['G3','A3','C#4']); RT.update(D='D2',Dm='D2',G='G1',C='C2',A='A1',Gm='G1',Bm='B1',Em='E2',A7='A1')
SNK=[('D4',.5),('-',.25),('A3',.25),('D4',.25),('E4',.25),('F4',.5),('G#4',.5),('A4',.5),('F4',.5),('D4',.5)]          # on tiptoe, 4 beats
SN2=[('A4',.5),('-',.25),('G#4',.25),('A4',.25),('F4',.25),('D4',.5),('E4',.5),('C#4',.5),('D4',1)]
REL=[('D5',.5),('A4',.25),('D5',.25),('F#5',.5),('D5',.25),('F#5',.25),('G5',.25),('F#5',.25),('E5',.5),('C5',.5),('E5',.5)]  # the same steps, running
RE2=[('D5',.5),('A4',.25),('D5',.25),('F#5',.5),('A5',.5),('G5',.25),('E5',.25),('C5',.25),('E5',.25),('D5',1)]
RE3=[('A5',.5),('F#5',.25),('A5',.25),('G5',.5),('E5',.25),('G5',.25),('F#5',.25),('E5',.25),('D5',.25),('E5',.25),('A4',1)]
HOP=[('D5',.14),('F#5',.36),('-',.5),('E5',.14),('G5',.36),('-',.5),('F#5',.14),('A5',.36),('-',.5),('G5',.25),('E5',.25),('C5',.5)]
HO2=[('D5',.14),('F#5',.36),('-',.5),('E5',.14),('G5',.36),('-',.5),('A5',.25),('G5',.25),('F#5',.25),('E5',.25),('D5',.6),('-',.4)]
def ost(t,n,cs,v=54,ins='pizz',o=12):
    for k in range(n*2): c=CH[cs[(k//4)%len(cs)]]; add(t+k*Q/2,.3,ins,nt(c[[0,2,1,2][k%4]])+o,v+(8 if k%4==0 else 0),46+12*(k%2))
def low(t,n,cs,v=70,ins='bass'):
    for k in range(n): r_=RT[cs[(k//2)%len(cs)]]; add(t+k*Q,.4,ins,nt(r_)+(12 if ins!='bass' and nt(r_)<34 else 0)+(7 if k%2 else 0),v)
def bod(t,n,v=44): [(drum(t+k*Q,41,v),drum(t+(k+.5)*Q,45,v-14),drum(t+(k+.75)*Q,45,v-20)) for k in range(n)]                # a frame-drum trot
def tip(t,n,v=34): [drum(t+k*Q/2,76 if k%2==0 else 77,v-(6 if k%4 else 0)) for k in range(n*2)]
def reel(t,seqs,cs,n,v=84,lead=('fid','whis'),bodv=48):
    x=t
    for s_ in seqs:
        for i,L in enumerate(lead): line(x,s_,L,v-16*i,0,Q,58+22*i)
        x+=sum(d for _,d in s_)*Q
    ost(t,n,cs,50,'gtr',0); low(t,n,cs,74); bod(t,n,bodv)
# 0-11 the night: the tune is on tiptoe before the first word
low(0,8,['Dm','Dm','A','Dm'],64,'pizz'); line(0,SNK,'bassn',84,0,Q); line(0,SNK,'wood',72,1,Q); line(b(4),SN2[:7],'bassn',80,0,Q); line(b(4),SN2[:7],'wood',68,1,Q); tip(0,7)
[add(w(3)+k*.05,.5,'harp',n_,56+3*k) for k,n_ in enumerate(['D5','F5','A5','D6'])]; ch(b(6.6),'Dm',b(2),'trem',44)
line(w(18),[('A4',.5),('G#4',.5),('A4',1.2)],'cel',56,1,Q)
# 11-17 breakfast, sunny; the headline is a chord
t=b(11); ost(t,4,['D','G'],50,'harp'); line(t,[('A4',.5),('D5',.5),('F#5',.75),('E5',.25),('D5',.5),('B4',.5),('A4',1)],'oboe',74,0,Q); low(t,4,['D','G'],58,'pizz'); ch(w(28)-.14,'Bm',.5,'trem',64); ch(w(28)+.16,'A7',.9,'mute',66); add(w(28)-.14,1.2,'timp','A2',70)
# 17-22.5 the newsroom: the reel at the typewriter
t=b(17); reel(t,[REL],['D','C'],4,80,('fid','clar'),42); [drum(t+k*Q/4,77,26+(8 if k%4==0 else 0)) for k in range(16)]
line(w(36)-.05,[('A4',.25),('A4',.25),('D5',.5),('F#5',1)],'mute',80,0,Q); ch(w(37),'D',.8,'str',52); ch(b(21.8),'G',b(1.6),'str',44); line(b(21.6),[('D4',.25),('G4',.25),('B4',.25),('D5',.25),('G5',1)],'harp',60,0,Q)
# 23-29.3 the lake: a pipe holds one note, the fiddle finds the giant, a shy clarinet hides it
add(b(23),b(2.2),'pipe','D3',40); line(b(23.4),[('D5',.5),('F#5',.5),('E5',1)],'fid',70,0,Q)
t=w(46)-.03; [add(t,b(2.4),'tuba',n_,84) for n_ in ('D2',)]; ch(t,'D',b(2.3),'mute',60); line(t,[('D4',.5),('F#4',.5),('A4',.5),('D5',1)],'horn',84,0,Q); bod(t,3,52); line(w(50)-.02,[('F#5',.25),('E5',.25),('D5',.5),('-',.25),('A4',.5)],'clar',56,0,Q)
# 29.4-35 one, two, three, four toes, then the walk down into the water
for k,n_ in enumerate(['D5','E5','F#5','A5']): add(w(51)+(2+6*k)/30,.6,'cel',n_,78); add(w(51)+(2+6*k)/30,.3,'pizz',nt(n_)-12,70)
line(b(31),[('D4',.5),('C4',.5),('B3',.5),('A3',.5),('G3',.5),('F#3',.5),('E3',.5),('D3',1)],'pizz',74,0,Q); line(b(31),[('D4',.5),('C4',.5),('B3',.5),('A3',.5),('G3',.5),('F#3',.5),('E3',.5),('D3',1)],'bassn',66,0,Q); tip(b(31),3)
# 35-41 look closely: a question that is not answered
ost(b(35),5,['Dm','Gm'],42); line(b(35.2),[('A4',.5),('F4',.5),('G#4',1),('A4',.5),('F4',.5),('G#4',1.4)],'cel',62,1,Q); ch(b(37.6),'A7',b(2.8),'trem',44); [add(b(40+k*.5),.2,'block','A4',56) for k in range(2)]
# 41-46.5 everybody runs past; 45.4 the stamp
reel(b(40.9),[REL],['D','C'],4,88,('fid','picc'),52); roll(b(44.2),w(80)-.12,20,54); [add(w(80)-.02,.7,'mute',n_,76) for n_ in ('D4','F#4','A4')]; add(w(80)-.02,.8,'timp','D2',86)
# 46.5-50.4 the camp: the whole band, wet but happy
reel(b(46.5),[RE2],['D','G'],4,90,('fid','acc'),54); ch(b(46.5),'D',b(2),'str',46); ch(b(48.5),'G',b(1.8),'str',46)
# 50.4-54.7 the circus, a wheezy little march that finds nothing in the cage
t=b(50.5); [ (add(t+k*Q,.35,'tuba',['D2','A2'][k%2],80),[add(t+(k+.5)*Q,.2,'acc',n_,60) for n_ in ('F#4','A4','D5')]) for k in range(3)]; line(t,[('A4',.25),('B4',.25),('A4',.25),('G#4',.25),('A4',.5),('D5',.5),('F#5',.5),('D5',.5)],'cali',66,0,Q); line(w(96)-.02,[('A4',.35),('G4',.35),('F4',.35),('D4',.7)],'bassn',78,0,Q)
# 54.8-65 the quiet man: clock, cello, a little clarinet
t=b(54.8); [add(t+k*Q,.2,'block',nt('D5')-(5 if k%2 else 0),38) for k in range(20)]; line(t,[('D4',1),('F4',1),('A4',1.5),('G4',.5),('F4',1),('E4',1),('D4',2)],'cello',64,0,Q); ost(b(58.8),6,['Dm','Gm','A'],38); line(b(59),[('A4',.5),('F4',.5),('E4',.5),('D4',.5),('E4',1),('A3',1)],'clar',58,0,Q); line(w(112),[('D4',.5),('A3',.5),('D4',1)],'cello',72,0,Q)
# 65-68 "to measure its shoes?"
line(w(116),[('D4',.35),('F#4',.35),('-',.2),('A4',.35),('G4',.35),('F#4',.35),('E4',.35),('D4',.7)],'bassn',78,0,Q); low(b(65),3,['D'],62,'pizz')
# 68-72 something is coming down: rising steps, a landing
[add(b(68.3)+k*Q/4,.2,'pizz',nt('D4')+k,48+4*k) for k in range(7)]; add(w(125)-.02,1.0,'timp','D2',88); [add(w(125)-.02,.6,'mute',n_,64) for n_ in ('D4','G#4')]; line(w(128),[('D5',.25),('F#5',.25),('A5',.5)],'harp',58,0,Q)
# 72.5-78 the proof: one clean note per toe, a low one for the heel, a harp for the tea
for k,n_ in enumerate(['D5','E5','F#5','A5']): add(F_(f(130)-1+6*k),.7,'cel',n_,80)
ch(b(72.4),'Dm',b(3),'str',38); add(w(136),1.0,'cello','D3',72); add(w(136),.6,'pizz','D3',74); [add(b(72.4)+k*Q,.2,'block','D5',36) for k in range(4)]; [add(w(139)+k*.06,.8,'harp',n_,52) for k,n_ in enumerate(['A3','D4','F#4','A4','D5','F#5'])]; line(w(141),[('F#4',.5),('D4',.8)],'clar',56,0,Q)
# 78-84 three casts, and the same three notes every time
[add(w(144)+k*.2,.4,'pizz',n_,62) for k,n_ in enumerate(['D4','F4','A4'])]
for i in (149,151,153):
    for ins,v,o in (('mute',70,0),('dulc' if 'dulc' in P else 'marim',74,0),('pizz',72,-12)): add(w(i)-.02,.22,ins,nt('A4')+o,v); add(w(i)+.12,.22,ins,nt('A4')+o,v); add(w(i+1)-.02,.5,ins,nt('D4')+o,v+4)
# 84.3-94.8 hopping: every landing is a beat
line(w(155)-.02,[('D5',.25),('E5',.25),('F#5',.25)],'fid',80,0,Q); t=F_(f(157)-1)
def hopb(t,n,v):
    for k in range(n): add(t+k*Q,.3,'tuba',['D2','A2','G2','A2'][k%4],v); drum(t+k*Q,41,58); drum(t+(k+.5)*Q,39,34); [add(t+(k+.5)*Q,.2,'acc',n_,54) for n_ in CH[['D','D','G','A'][k%4]]]
line(t,HOP,'fid',88,0,Q); line(t,HOP,'whis',70,0,Q); hopb(t,3,80); t2=t+2*2*Q-.0; ch(t+3*Q,'G',b(.9),'str',50); line(t+4*Q,HOP,'fid',92,0,Q); line(t+4*Q,HOP,'picc',64,0,Q); line(t+8*Q,HO2[:9],'fid',92,0,Q); line(t+8*Q,HO2[:9],'picc',64,0,Q); hopb(t+4*Q,6,86); ch(t+4*Q,'D',b(2),'str',50); ch(t+6*Q,'G',b(2),'str',50); ch(t+8*Q,'D',b(1.6),'str',52)
# 95-101 the quiet man again, then the answer: a very wide, very calm chord
t=b(95); [add(t+k*Q,.2,'block',nt('D5')-(5 if k%2 else 0),38) for k in range(6)]; line(t+.1,[('D4',.75),('F4',.75),('A4',1),('G4',.5),('E4',.5)],'cello',68,0,Q); x=w(183)-.04; add(x,1.1,'tuba','D2',92); ch(x,'D',1.0,'mute',58); ch(x,'D',1.1,'choir',52); add(x,.8,'timp','D2',80)
# 101-105.6 the hills: a pipe tune that loses its hippo
t=b(101.3); add(t,b(2.0),'pipe','D3',38); line(t,[('D5',.25),('E5',.25),('F#5',.25),('A5',.25),('F#5',.25),('E5',.25),('D5',.5)],'whis',72,0,Q); bod(t,2,44); line(F_(f(187)+3),[('A4',.2),('F4',.2),('D4',.5)],'pizz',72,0,Q)
# 105.6-114 the hallway: a small minuet on the harpsichord
t=b(105.6); line(t,[('D5',.5),('A4',.25),('B4',.25),('C#5',.5),('D5',.5),('E5',.5),('F#5',.5),('D5',.5),('A4',.5),('G5',.5),('F#5',.25),('E5',.25),('D5',.5)],'hpsi',72,0,Q); ost(t,6,['D','A','Bm','G'],46,'hpsi',0); low(t,6,['D','A','Bm','G'],54,'pizz'); add(w(202)-.02,1.4,'cello','D3',74); add(w(204)-.02,1.0,'tuba','D2',86); add(w(204)-.02,.8,'pizz','D3',76); ch(w(203),'Dm',.9,'trem',46)
# 114-122 the tiptoe tune comes back and now you know what it is carrying
t=b(114.2); low(t,7,['Dm','Dm','A','Dm'],66,'pizz'); line(t,SNK,'bassn',86,0,Q); line(t,SNK,'wood',74,1,Q); line(t+4*Q,SN2[:6],'bassn',84,0,Q); line(t+4*Q,SN2[:6],'wood',72,1,Q); tip(t,6); line(w(221)-.02,[('C#5',.25),('D5',.6)],'wood',70,0,Q)
# 122-127.5 who? a held breath, and a finger on the lips
ch(b(122.1),'Dm',b(1.9),'trem',42); line(w(224),[('A4',.35),('C5',.35),('D#5',.7)],'fid',62,0,Q); add(w(226)-.04,.5,'pizz','D4',66); line(w(229),[('A4',.5),('G#4',.5),('A4',1)],'cel',60,1,Q); add(w(231)-.02,.5,'pizz','D3',62)
# 127.6-138 thousands of wet people: the reel, slow and proud, then three small notes for the stand
t=b(127.6); line(t,[('D5',1),('A4',.5),('D5',.5),('F#5',1),('D5',.5),('F#5',.5),('G5',.5),('F#5',.5),('E5',1)],'acc',70,0,Q); line(t,[('D5',1),('A4',.5),('D5',.5),('F#5',1),('D5',.5),('F#5',.5),('G5',.5),('F#5',.5),('E5',1)],'fid',78,0,Q); add(t,b(6),'pipe','D3',34); low(t,6,['D','Bm','G'],70); bod(t,6,46); ch(t,'D',b(2),'str',46); ch(t+2*Q,'Bm',b(2),'str',46); ch(t+4*Q,'G',b(2.2),'str',48)
line(w(247)-.02,[('A4',.25),('B4',.25),('C5',.25),('C#5',.25)],'pizz',76,0,Q); x=w(248)-.02; ch(x,'D',.9,'mute',62); add(x,1.0,'tuba','D2',90); add(x,.7,'pizz','D3',80); line(x+.62,[('F#5',.25),('D5',.25),('A5',.7)],'wood',70,0,Q)

# ================ effects
def mud(big=1): t=tt(.42); return big*(np.sin(2*np.pi*(105*t-75*t*t))*np.exp(-t*13)+.9*bp(noise(.42),160,950)*np.exp(-t*15))+.55*bp(noise(.42),700,2600)*np.exp(-((t-.10)/.05)**2)+.35*np.sin(2*np.pi*(260*t+520*t*t))*np.exp(-((t-.22)/.06)**2)  # a heavy foot in wet ground, and the ground giving it back
def rain(d): return bp(noise(d),1800,7500)*.5+.25*bp(noise(d),500,1600)
def night(d): t=tt(d); return .55*lap(d)+.05*np.sin(2*np.pi*3900*t)*(np.sin(2*np.pi*17*t)>.2)*(np.sin(2*np.pi*.8*t)>.1)
def lapb(d): return .7*lap(d)+.10*wind(d)
def types(d):
    o=np.zeros(int(d*SR)+SR); k=0.0; i=0
    while k<d: y=click(.03)*(.6+.4*((i*7)%5)/4); q=int(k*SR); o[q:q+len(y)]+=y; k+=.075+.05*((i*3)%4)/4+(.22 if i%11==10 else 0); i+=1
    return o[:int(d*SR)]
def clock(d):
    o=np.zeros(int(d*SR)+SR)
    for i in range(int(d*2)): y=wood(.12)*(.8 if i%2 else 1); q=int(i*.5*SR); o[q:q+len(y)]+=y
    return o[:int(d*SR)]
def baa(d=.42,p=300): t=tt(d); g=p*(1+.05*np.sign(np.sin(2*np.pi*9*t)))*(1-.12*t/d); return bp(np.tanh(3*np.sin(2*np.pi*np.cumsum(g)/SR)),420,2300)*np.sin(np.pi*t/d)**.6*(.75+.25*np.sin(2*np.pi*9*t))
def pops(): return mixed(fwump(),.7*pop(300))                                                       # an umbrella springs open: air, no whoosh
def boing(p=150): return spring_(.45,p,.5,8)
def tone(p,d=.5): return ding(p,d)
E1=DUR*30-2; hp0=f(157)-1
bed(0,166,night,'air'); bed(166,255,lambda d:.4*crowd(d,0)+.15*bp(noise(d),300,1600),'air'); bed(258,326,types,'air',8,.3,4); bed(345,650,lapb,'air'); bed(655,697,types,'air',6,.3,3); bed(699,818,rain,'bed',9,.5,-1); bed(976,1022,rain,'air',8,.5,3); bed(823,972,clock,'air',8,.3,2); bed(1424,1508,clock,'air',8,.3,2); bed(1520,1562,lapb,'air'); bed(1590,1710,clock,'air',10,.7,3); bed(1760,1908,night,'air'); bed(1914,E1,rain,'bed',10,.5,-1)
fx(0,mud(1.2),'story',.5,3); fx(f(3),pops(),'story',.6,1); fx(24,mud(),'light',.45,3); fx(f(11),mixed(mud(1.3),.6*splash_(.6,.6)),'hero',.5,-1.5)
fx(f(28)-6,crowd(.55,1),'story',.5,-1)
fx(f(33)-1,knock(),'story',.45,-1); fx(f(37)+3,tone(2093,.6),'light',.65)
fx(f(42)+4,baa(),'light',.75,1); fx(f(48)-6,boom(.6,58),'story',.5,-2)
fx(f(58)-1,splash_(.9,1),'story',.5)
fx(f(67)+3,baa(.36,270),'light',.7,1); bed(f(70)-6,f(74)-4,lambda d:crowd(d,1),'wash',7,.5,-1)
fx(f(80)-1,mixed(knock(),.8*boom(.35,80)),'hero',.5,-1)
bed(f(89)-2,f(93),lambda d:pulley(d) if d<.2 else np.tile(pulley(.5),int(d/.5)+1)[:int(d*SR)],'light',6,.4,-1); fx(f(96)+3,creak(.5,120),'story',.55,-2); fx(f(97)+9,drip(1000),'tick',.5,2)
fx(f(116)+1,bubble(.35,20),'light',.5); fx(f(122)+4,creak(.4,80),'light',.5)
fx(f(125)-1,mixed(boom(.5,60),wood(.5),.6*knock()),'story',.5,3)
fx(f(136)-1,knock(),'light',.55,1); fx(f(141)-2,slurp(.34),'light',.4,2)
for i in (149,151,153): fx(f(i)-1,mixed(wood(.3),.5*tone(1760,.5)),'story',.5,-1)
for k in range(2): fx(hp0+15*k,boing(150+12*k),'light',.35+.15*k,1)
for k in (1,3,5): fx(hp0+45+15*k,mixed(mud(.8),.7*boing(120)),'story' if k in (1,3) else 'light',.45,-1.5 if k in (1,3) else 0)
fx(f(166)+16,baa(.4,285),'light',.3,1); fx(f(183)-1,mixed(boom(.6,52),.5*snore(.8)),'story',.5,1)
fx(f(187)+3,mixed(pop(240,.2),fwump()),'story',.5,1); fx(f(187)+16,baa(.34,300),'light',.3)
fx(f(199)-1,mixed(wood(.2),knock()),'light',.4,2)
for i in (212,215,218): fx(f(i)-1,mud(),'light' if i!=215 else 'story',.5,2 if i!=215 else -1)
fx(f(221)-1,mixed(splash_(.8,.9),.5*mud()),'story',.5,1)
fx(f(226)-3,pops(),'story',.5,-1); fx(f(231)+9,baa(.3,260),'light',.35)
fx(f(247)-3,pops(),'story',.35,-1); fx(f(248)+15,bubble(.4,18),'light',.65,1)
finish(mute=[(f(19)+4,f(20)-3),(f(116)-8,f(116)-1)],ride=[(0,f(16),0.48),(f(18),f(20)-6,-0.96),(f(46)-2,f(49),0.80),(f(62),f(69),-1.12),(f(70)-4,f(97),0.72),(f(99),f(115),-1.20),(f(123),f(125)-3,-0.96),(f(129),f(141),-1.20),(f(155),f(170),0.96),(f(173),f(182),-1.12),(f(222)+4,f(231),-1.12),(f(235),f(248)+14,0.80)])
