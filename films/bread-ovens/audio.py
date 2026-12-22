#!/usr/bin/env python3
"""audio.py — film "The Bread Ovens That Fooled an Army". One original march in G for a fife, a drum and a kitchen: the army owns it, the spies sneak through it in minor, the enemy boss gets a pompous version with tuba and harpsichord, and at the end it walks away without him. 120 BPM, one beat = 15 frames. Reads work/words.json + work/N."""
from score import *
f=lambda i:w(i)*30; Q=.5; b=lambda n:n*Q; F_=lambda k:k/30
P.update(fid=110,pipe=109,whis=78,acc=21,cali=82,cello=42,block=115,wood=12,gtr=24,mbox=10)
CH.update(Cc=['C3','E3','G3']); 
MA=[('G5',.5),('B5',.25),('A5',.25),('G5',.5),('D5',.5),('E5',.25),('F#5',.25),('G5',.25),('A5',.25),('B5',.5),('D5',.5)]          # the march, 4 beats: a hop, then five notes that rise like dough
MB=[('C6',.5),('B5',.25),('A5',.25),('B5',.5),('G5',.5),('A5',.25),('G5',.25),('F#5',.25),('E5',.25),('D5',1)]
MC=[('C6',.5),('A5',.5),('B5',.5),('G5',.5),('A5',.25),('B5',.25),('C6',.25),('F#5',.25),('G5',1)]
SA=[('G4',.5),('A#4',.25),('A4',.25),('G4',.5),('D4',.5),('D#4',.25),('F4',.25),('G4',.25),('A4',.25),('A#4',.5),('D4',.5)]          # the same steps on tiptoe, minor
SB=[('C5',.5),('A#4',.25),('A4',.25),('A#4',.5),('G4',.5),('A4',.25),('G4',.25),('F#4',.25),('D#4',.25),('D4',1)]
BA=[('C4',.75),('C4',.25),('E4',.5),('G4',.5),('F4',.75),('E4',.25),('D4',.5),('G3',.5)]                                            # the boss: dotted, very sure of itself
BB=[('E4',.75),('E4',.25),('G4',.5),('C5',.5),('B4',.75),('A4',.25),('G4',1)]
def ost(t,n,cs,v=54,ins='pizz',o=12):
    for k in range(n*2): c=CH[cs[(k//4)%len(cs)]]; add(t+k*Q/2,.3,ins,nt(c[[0,2,1,2][k%4]])+o,v+(8 if k%4==0 else 0),46+12*(k%2))
def low(t,n,cs,v=70,ins='bass'):
    for k in range(n): r_=RT[cs[(k//2)%len(cs)]]; add(t+k*Q,.4,ins,nt(r_)+(12 if ins!='bass' and nt(r_)<34 else 0)+(7 if k%2 else 0),v)
def snr(t,n,v=44):                                                                                                                  # a field drum: tap, ruff, tap tap
    for k in range(n): drum(t+k*Q,38,v); [drum(t+(k+q)*Q,38,v-u) for q,u in ((.5,14),(.75,20))]; k%2 or [drum(t+(k-.10+.05*j)*Q,38,v-24) for j in (0,1)]; drum(t+k*Q,36,v-4 if k%2==0 else v-22)
def tip(t,n,v=34): [drum(t+k*Q/2,76 if k%2==0 else 77,v-(6 if k%4 else 0)) for k in range(n*2)]
def march(t,seqs,cs,n,v=84,lead=('picc','whis'),sn=44,o=0):
    x=t
    for s_ in seqs:
        for i,L in enumerate(lead): line(x,s_,L,v-14*i,o,Q,56+24*i)
        x+=sum(d for _,d in s_)*Q
    ost(t,n,cs,50,'gtr',0); low(t,n,cs,74); sn and snr(t,n,sn)
def pomp(t,seqs,n,v=80,cs=('C','G','C','G7')):
    x=t
    for s_ in seqs: line(x,s_,'tbone',v,0,Q,60); line(x,s_,'hpsi',v-14,1,Q,76); x+=sum(d for _,d in s_)*Q
    [(add(t+k*Q,.4,'tuba',nt(RT[cs[(k//2)%len(cs)]])+(7 if k%2 else 0),82),[add(t+(k+.5)*Q,.18,'horn',nt(n_)+12,48) for n_ in CH[cs[(k//2)%len(cs)]]]) for k in range(n)]
# 0-5.2 the charge, full band from the first frame; the brake is a skid down
march(0,[MA],['G','D'],4,92,('picc','fid'),54); line(b(4),[('C6',.25),('B5',.25),('A5',.25),('F#5',.25)],'picc',88,0,Q); low(b(4),1,['D'],78); snr(b(4),1,54); st=F_(f(10)+2)
line(st,[('G5',.12),('E5',.12),('C#5',.12),('A4',.12),('F4',.3)],'fid',80,0,Q); add(st,.5,'tuba','G1',86)
# 6-10 the ovens: big warm chords, the loaves are plucked notes that climb
t=F_(f(12)); ch(t,'G',b(2),'horn',58); ch(t,'G',b(2),'str',50); ch(t+b(2),'C',b(1.9),'horn',60); ch(t+b(2),'C',b(1.9),'str',52); add(t,.8,'timp','G2',74); [add(t+k*Q/2,.25,'marim',nt(['G4','B4','D5','G5','A5','B5','D6','G6'][k]),64+3*k) for k in range(8)]; snr(b(6.1),4,34); low(b(6.1),4,['G','C'],70)
# 10-14.7 two bushes laugh: the sneaky tune, far too fast to be sneaky
t=b(10.1); line(t,SA,'xylo',82,1,Q); line(t,SA,'bassn',74,0,Q); low(t,4,['Gm','D7'],66,'pizz'); tip(t,4,38); line(b(14.1),[('A#4',.2),('A4',.2),('G4',.2)],'xylo',74,1,Q)
# 14.7-19 the joke: only plucks under it, and two notes after "bakery"
low(b(14.7),3,['G'],60,'pizz'); ost(b(14.7),3,['G','D7'],40); line(w(30)+.24,[('B4',.25),('G4',.6)],'bassn',84,0,Q); line(w(30)+.24,[('B4',.25),('G4',.6)],'wood',70,1,Q)
# 19-27.5 the map: a clarinet that wants something
t=b(19); line(t,[('D4',.5),('F#4',.5),('G4',1),('A4',.5),('B4',.5),('A4',1),('G4',.5),('F#4',.5),('E4',.5),('F#4',.5),('G4',1)],'clar',70,0,Q); ost(t,7,['G','Em','C','D7'],40); low(t,7,['G','Em','C','D7'],52,'pizz')
x=w(45)-.02; [add(x+k*.05,.3,'mute',n_,70) for k,n_ in enumerate(['C#5','G4','E4'])]; add(x,.5,'timp','A2',78)
# 27.5-36 boats, guns, and the thing that is far too big: the band stops before it lands
t=b(27.6); ost(t,5,['G','D7'],44); low(t,5,['G','D7'],58,'pizz'); [add(F_(k),.25,'marim',n_,76) for k,n_ in zip((434,439,444,455,459,463),('G4','B4','D5','A4','C5','F#5'))]; line(w(52),[('D4',.35),('E4',.35),('F4',.35),('F#4',.7)],'bassn',76,0,Q)
x=F_(f(56)+4); add(x,1.0,'tuba','G1',92); ch(x,'G',.8,'mute',62); add(x,.9,'timp','G2',84); [add(x+.18+k*.045,.5,'harp',n_,54+2*k) for k,n_ in enumerate(['G3','B3','D4','G4','B4','D5','G5','B5'])]; ch(b(35.2),'G',b(1.2),'str',50)
# 36.5-44.4 the bets: guitar and wood, coins on the beat
t=b(36.6); march(t,[MA,MB[:5]],['G','D','C','D7'],7,66,('clar',),0,-1); snr(t,7,26); line(b(43),[('A4',.25),('B4',.25),('D5',.7)],'whis',66,0,Q)
# 44.5-48 home, running
t=b(44.5); line(t,SA[:9],'xylo',86,1,Q); line(t,SA[:9],'clar',66,0,Q); low(t,3,['Gm','D7'],74); snr(t,3,46)
# 48-51 butter!
line(b(48),[('D5',.2),('D5',.2),('D5',.35),('A#4',.25)],'mute',74,0,Q); low(b(48),3,['Gm'],62,'pizz'); line(w(90)-.02,[('G4',.2),('A4',.2),('A#4',.2),('C#5',.8)],'mute',74,0,Q); line(b(50.3),[('G5',.25),('F5',.25),('D5',.25),('A#4',.25)],'xylo',76,0,Q)
# 51-60 nobody laughs: one low note, a clock, then something grows
line(b(51.3),[('D3',.6),('G2',.6)],'cello',74,0,Q); [add(b(53)+k*Q,.2,'block',nt('D5')-(5 if k%2 else 0),40) for k in range(7)]; line(b(53.4),[('G3',.5),('A#3',.5),('D4',1),('C4',.5),('A#3',.5),('A3',.8)],'cello',66,0,Q); ch(b(55.4),'Gm',b(1.8),'trem',42); ch(b(57.2),'D7',b(1.7),'trem',50); [add(b(57.3)+k*Q/4,.2,'pizz',nt('G3')+k,46+4*k) for k in range(7)]; x=w(106)-.02; ch(x,'Gm',.9,'mute',66); add(x,.9,'tuba','G1',90); add(x,.8,'timp','G2',82)
# 60.3-67.3 the boss locks the city: pompous, exact
pomp(b(60.4),[BA,BB[:4]],6,78); roll(b(63.6),F_(f(120)-8),16,46); x=w(120)-.02; ch(x,'C',.8,'horn',62); add(x,.7,'timp','C3',74)
# 67.5-74 a quiet morning; the tune comes up like the sun and forgets its last note
t=b(67.6); ch(t,'G',b(2.6),'str',44); line(t,[('D5',.5),('G5',.5),('B5',1),('A5',.5),('G5',.5),('E5',1)],'oboe',68,0,Q); ost(t,4,['G','C'],38,'harp'); line(w(129),[('G4',.5),('A4',.5),('A#4',.5)],'clar',62,0,Q); ch(b(72),'Gm',b(2),'trem',40)
# 74.4-81.4 through the glass: a music box plays the march
t=b(74.5); line(t,MA,'mbox',82,0,Q); line(t+b(4),MB[:6],'mbox',82,0,Q); ost(t,7,['G','D','C','G'],36,'harp',0); low(t,7,['G','D','C','G'],44,'pizz')
# 81.4-86 count: nothing but wood and one plucked question
t=b(81.5); tip(t,4,40); [add(t+k*Q,.3,'pizz',n_,64) for k,n_ in enumerate(['G3','A#3','D4','C#4'])]; line(w(153)-.02,[('G4',.3),('D4',.6)],'bassn',76,0,Q)
# 86-88.5 still baking, boss
line(b(86.2),[('D5',.25),('E5',.25),('F#5',.25),('G5',.5)],'mute',74,0,Q); low(b(86.2),2,['G'],62,'pizz'); add(w(156)+.2,.4,'glock','B5',56)
# 88.6-96 a whole city at war: the boss march with everything it has
pomp(b(88.7),[BA,BB[:4]],6,86); snr(b(88.7),6,44); x=w(168)-.02; ch(x,'C',.9,'mute',64); add(x,1.0,'tuba','C2',90); add(x,.8,'timp','C3',84); line(x+.55,[('E4',.25),('D#4',.25),('D4',.25),('C#4',.6)],'bassn',72,0,Q)
# 96-99.5 nobody left: a fife, a long way off
ch(b(96.2),'G',b(3.2),'str',38); line(b(96.5),[('G5',.5),('B5',.25),('A5',.25),('G5',.5),('D5',1.3)],'whis',62,0,Q); add(b(96.2),b(3),'pipe','G3',26)
# 99.6-107 the march itself, going the other way, light on its feet
t=b(99.6); march(t,[MA,MC[:6]],['G','D','C','D7'],7,84,('whis','fid'),44); ch(t,'G',b(2),'str',46); ch(t+b(4),'C',b(2.4),'str',46)
# 107-115.6 why it worked: no jokes. harp and cello, one warm line
t=b(107.2); ost(t,8,['G','Em','C','D'],44,'harp',0); line(t,[('B3',1),('D4',1),('G4',1.5),('F#4',.5),('E4',1),('D4',1),('A3',1),('B3',1)],'cello',68,0,Q); ch(t,'G',b(3.8),'str',34); ch(t+b(4),'C',b(3.8),'str',36); line(w(206),[('D5',.5),('B4',.8)],'clar',58,0,Q)
# 115.7-121 gossip: the same five notes from mouth to mouth, a step higher and a player more each time
RI=[('D4',.25),('E4',.25),('F#4',.25),('G4',.25),('A4',.4)]; low(b(115.7),5,['G','D7'],56,'pizz'); ost(b(115.7),2,['G'],38)
for k,(h,L) in enumerate(zip((f(216)-8,f(216)+3,f(217),f(217)+11),(('clar',),('clar','oboe'),('clar','oboe','whis'),('xylo','oboe','whis')))): [line(F_(h),[(nt(n_)+2*k,d) for n_,d in RI],L_,62+3*k,(1 if L_ in ('whis','xylo') else 0),.36,50+14*j) for j,L_ in enumerate(L)]
# 121-129 the city stands ready, the boss march gets smaller and smaller
pomp(b(121.2),[BA,BB[:2]],5,66); roll(w(230),w(232),14,46); ch(w(232)-.02,'C',.8,'horn',60); add(w(232)-.02,.7,'timp','C3',72); ch(b(127.2),'G7',b(1.8),'trem',42)
# 129 quack. silence. then the last three notes belong to the bread
x=w(239)-.03; line(x,[('A5',.25),('B5',.25),('C6',.25),('F#5',.25),('G5',.9)],'whis',74,0,Q); line(x,[('A5',.25),('B5',.25),('C6',.25),('F#5',.25),('G5',.9)],'mbox',84,0,Q); add(x+.5,.6,'tuba','G1',84); ch(x+.5,'G',.7,'pizz',66); add(x+.5,.5,'timp','G2',68)

# ================ effects
def quack(d=.17,p=250,k=1): t=tt(d); g=p*(1.12-.34*t/d); y=np.tanh(5*np.sin(2*np.pi*np.cumsum(g)/SR)+2*np.sin(4*np.pi*np.cumsum(g)/SR)); return k*(bp(y,850,1700)+.8*bp(y,2100,3300))*np.sin(np.pi*np.minimum(1,t/d))**.45
def quack2(p=250): return np.concatenate([quack(.15,p),np.zeros(int(.05*SR)),quack(.20,p*.92)])
def fire(d):
    x=.5*bp(noise(d),120,700)*(.7+.3*np.sin(2*np.pi*.7*tt(d))); r=np.random.default_rng(4)
    for _ in range(int(d*9)): y=click(.03)*r.uniform(.3,1.4); q=int(r.uniform(0,max(.01,d-.05))*SR); x[q:q+len(y)]+=y[:len(x)-q]
    return x
def feet(d):
    o=np.zeros(int(d*SR)+SR)
    for i in range(int(d*4)): y=step()*(1 if i%2 else .8); q=int(i*.25*SR); o[q:q+len(y)]+=y
    return o[:int(d*SR)]
def birds(d):
    o=.25*wind(d); r=np.random.default_rng(8)
    for _ in range(int(d*2.2)): a=r.uniform(2300,3400); y=.5*slide(.09,a,a*1.25); q=int(r.uniform(0,max(.01,d-.3))*SR); o[q:q+len(y)]+=y; o[q+int(.12*SR):q+int(.12*SR)+len(y)]+=.8*y[:max(0,len(o)-q-int(.12*SR))]
    return o
def whisper(d): t=tt(d); return bp(noise(d),1800,6000)*(.5+.5*np.sin(2*np.pi*7*t))*(.6+.4*np.sin(2*np.pi*2.3*t+1))*np.sin(np.pi*t/d)**.4
def wheels(d): return np.tile(creak(.7,60),int(d/.7)+1)[:int(d*SR)]*.6+.7*feet(d)
def flap(): t=tt(.10); return bp(noise(.10),250,1400)*np.sin(np.pi*t/.10)**2
def clank(): return mixed(metal(.9,240,2),.9*boom(.5,60),.7*wood(.3))
def loaf(): return mixed(fwump(),.35*pop(340))
E1=DUR*30-2; st=f(10)+2; bk=f(45); sl=f(56)+4; qk=f(236)+2; T=f(72)
bed(0,80,feet,'bed',6,.5,-1); bed(92,284,fire,'air',10,.6,2); bed(158,218,lambda d:crowd(d,1),'wash',8,.5,1); bed(526,664,fire,'air',10,.5,1); bed(668,706,feet,'bed',5,.5,1); bed(748,786,lambda d:crowd(d,1),'wash',5,.5,1); bed(1013,1112,birds,'air',10,.4,3); bed(1116,1290,fire,'air',10,.5,2); bed(1332,1440,lambda d:.5*crowd(d,0)+.4*feet(d),'air',9,.5,4); bed(1443,1494,lambda d:wind(d),'air',8,.5,4); bed(1494,1560,wheels,'bed',8,.5,-1); bed(1607,1735,birds,'air',10,.5,1); bed(1738,1814,birds,'air',9,.6,1); bed(1816,1934,lambda d:.5*crowd(d,0)+.3*feet(d),'air',10,.5,3)
fx(5,quack2(255),'story',.7,-1); fx(st,mixed(scrape(.42),.6*step()),'story',.5,-1); fx(st+5,knock(),'light',.4)
fx(f(12)+8,loaf(),'story',.5,1); fx(f(15)-2,mixed(chomp(),.5*quack(.1,280)),'light',.75,2)
fx(bk+1,mixed(boom(.35,90),pop(300)),'story',.7,-1); fx(bk+5,mixed(boom(.3,100),pop(340)),'light',.75)
for k in (434,444): fx(k,mixed(wood(.2),knock()),'light',.35)
for k in (455,463): fx(k,mixed(wood(.2),.4*metal(.3,520,3)),'light',.65)
fx(sl,mixed(boom(.8,48),knock(),.5*crunch(.4)),'hero',.5,-1)
fx(T+4,tink(2100),'light',.4)
fx(f(73)+15,mixed(tink(2900),.5*tink(3500)),'story',.62,-1); fx(f(73)+20,quack(.12,270),'light',.7)
fx(f(85)+3,scrape(.25),'light',.5,1); fx(f(94),mixed(knock(),.6*boom(.3,75)),'story',.5,1)
fx(f(98)+1,pop(230,.2),'light',.5,2); fx(f(104)+4,creak(.55,55),'story',.5,-1)
fx(f(109),mixed(boom(.6,55),wood(.4),.6*creak(.3,80)),'story',.5,1); fx(f(110),clank(),'hero',.5,-1)
fx(f(116)+3,creak(.22,130),'light',.65)
fx(f(117)+5,ratchet(7,.02,1900),'light',.5)
fx(f(129)+4,ratchet(5,.03,2300),'light',.4,1)
fx(f(138)+6,loaf(),'light',.6); fx(f(149)+6,quack(.13,265),'light',.65,1)
fx(f(156)+2,spring_(.4,190,.4,8),'light',.5,2)
fx(f(168),mixed(wood(.3),.6*boom(.3,80)),'story',.45); fx(f(168)+16,mixed(boom(.4,62),.6*step()),'story',.7,-1)
fx(f(176)+4,chomp(),'light',.6,1); fx(f(180)+30,quack(.13,250),'light',.7)
for i in (193,195,206): fx(f(i),mixed(.5*scrape(.12),knock()),'light',.5,1 if i!=206 else 0)
fx(f(211)+2,mixed(tink(2600),.6*tink(3300)),'story',.4,-1)
for k,h in ((0,f(216)-6),(3,f(217)+13)): fx(h,whisper(.34),'light',.3+.14*k,k)
for k in range(2): fx(f(235)-4+9*k,flap(),'light',.75-.08*k)
fx(f(236)-3,mixed(knock(),.4*boom(.25,80)),'story',.5,-1); fx(qk,quack2(235),'story',.5,3); fx(qk+7,mixed(crunch(.4),boom(.3,70)),'light',.5,1); fx(f(239)+28,mixed(knock(),pop(260)),'light',.5,3)
finish(mute=[(st+9,f(12)-1),(f(94)+2,f(95)+8),(sl-9,sl-1),(qk-2,f(239)-2)],ride=[(0,f(10),1.12),(f(18),f(24)+8,0.84),(f(31),f(44),-1.26),(sl-2,f(61),1.12),(f(92),f(105),-1.40),(f(109),f(112),0.84),(f(121),f(132),-1.40),(f(146),f(153),-1.26),(f(158),f(168)+8,1.20),(f(169),f(176),-1.40),(f(177),f(190),0.84),(f(191),f(208),-1.40),(f(224),f(232),0.84),(f(233),f(235),-0.84),(qk-2,qk+12,0.98)])
