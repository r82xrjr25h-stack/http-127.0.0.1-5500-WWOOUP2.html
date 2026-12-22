#!/usr/bin/env python3
"""audio.py — film "The Judge Who Whipped a Ball of Silk". One original tune: a plucked courtyard trot in D (five-note scale) at 120 BPM, one beat = 15 frames, so every cut can sit on a beat. Reads work/words.json + work/N."""
from score import *
f=lambda i:w(i)*30; Q=.5; b=lambda n:n*Q
P.update(koto=107,shami=106,dulc=15,shak=77,block=115)
CH.update(D=['F#3','A3','D4'],G=['G3','B3','D4'],A=['E3','A3','C#4'],Bm=['F#3','B3','D4'],Em=['G3','B3','E4'],F7=['F#3','A#3','C#4']); RT.update(D='D2',G='G1',A='A1',Bm='B1',Em='E2',F7='F#1')
RIF=[('D5',.5),('F#5',.25),('E5',.25),('D5',.5),('B4',.5),('A4',.5),('B4',.25),('D5',.25),('E5',1)]       # the trot, 4 beats
RI2=[('F#5',.5),('E5',.5),('D5',.25),('B4',.25),('A4',.5),('B4',.5),('A4',.5),('D5',1)]
RI3=[('A4',.25),('B4',.25),('D5',.5),('B4',.5),('D5',.5),('E5',.5),('F#5',.5),('A5',1)]
def ost(t,n,cs,v=54,ins='koto'):                                                                          # plucked eighths under everything
    for k in range(n*2): c=CH[cs[(k//4)%len(cs)]]; add(t+k*Q/2,.3,ins,nt(c[[0,2,1,2][k%4]])+12,v+(8 if k%4==0 else 0),48+10*(k%2))
def low(t,n,cs,v=70,ins='pizz'):
    for k in range(n): r_=RT[cs[(k//2)%len(cs)]]; add(t+k*Q,.4,ins,nt(r_)+(12 if ins=='pizz' else 0)+(7 if k%2 else 0),v)
def tok(t,n,v=44,hat=22):                                                                                  # small drum and wood blocks
    for k in range(n): drum(t+k*Q,41 if k%2==0 else 76,v if k%2==0 else v-4); drum(t+(k+.5)*Q,77,hat+8); drum(t+(k+.75)*Q,77,hat) if k%4==3 else None
# 0-6.5 hook: the tune is running before the first word
ost(0,7,['D','D','G','A'],58); low(0,6,['D','G','A'],74); line(0,RIF,'dulc',88,0,Q); line(0,RIF,'koto',74,0,Q); line(b(4),RI2[:5],'dulc',86,0,Q); tok(0,6)
[add(w(10)-.02+k*.075,.3,'koto',n_,60+3*k) for k,n_ in enumerate(['A4','B4','D5','E5'])]
# (78-118: a stop bar: whip, then everybody listens)
# 8-10 one low plucked question, 10-13 the whole courtyard laughs
line(w(17),[('D4',.5),('F#4',.5),('A4',.5),('-',.2)],'pizz',70,0,Q)
t=b(10.2); ost(t,3,['D','G'],56); low(t,3,['D','G'],72); line(t,RI3[:5],'picc',62,0,Q); line(t,RI3[:5],'dulc',84,0,Q); tok(t,3,48)
# 13-16.5 the proud judge, the flat answer
line(b(13),[('F#4',.5),('E4',.25),('D4',.25),('B3',.5),('A3',.5)],'bassn',74,0,Q); low(b(13),2,['D'],66)
line(w(28)-.02,[('A3',.3),('G#3',.3),('G3',.9)],'bassn',84,0,Q)
# 17-23 tug of war: call and answer, two instruments pull at one tune
ost(b(17),6,['G','D','A'],54,'shami'); low(b(17),6,['G','D','A'],74); tok(b(17),6,46)
line(b(17),[('D5',.5),('E5',.5)],'dulc',86,0,Q); line(b(18),[('B4',.5),('A4',.5)],'clar',72,0,Q); line(b(19),[('F#5',.5),('E5',.5)],'dulc',88,0,Q); line(b(20),[('D5',.5),('B4',.5)],'clar',74,0,Q); line(b(21),[('E5',.25),('F#5',.25),('E5',.25),('D5',.25)],'dulc',88,0,Q); line(b(22),[('B4',.25),('D5',.25),('E5',.5)],'clar',76,0,Q)
# 23-30 two stalls: needles high and thin, sugar low and round; the "lying" note
ost(b(23),3,['Bm','G'],48); [add(w(44)+k*.07,.4,'glock',n_,54) for k,n_ in enumerate(['F#5','B5','D6'])]; line(b(23),[('B4',.5),('D5',.5),('F#5',.5),('E5',.5)],'dulc',76,0,Q)
ost(b(26),2,['G'],48,'pizz'); line(b(26),[('B3',.5),('D4',.5),('B3',.5),('G3',.5)],'bassn',74,0,Q); ch(w(49)-.05,'F7',.55,'trem',60); line(w(53),[('C#5',.3),('A#4',.5)],'clar',70,0,Q)
# 30-31.3 "go on, pick one": a game-show tick, no answer
[add(b(29.75)+k*Q/2,.15,'block',nt('A4')+(5 if k%2 else 0),70) for k in range(5)]; line(w(57),[('A4',.25),('D5',.25)],'dulc',80,0,Q)
# 31.5-37 the crying contest: two sad fiddles, the second one twice as sad
ost(b(31.5),6,['Bm','Em','F7'],44,'pizz'); low(b(31.5),5,['Bm','Em','F7'],62); line(w(59),[('D5',.6),('C#5',.4),('B4',1)],'vln',66,0,Q); line(w(64),[('F#5',.6),('E5',.4),('D5',.4),('C#5',.4),('D5',.35),('C#5',.35),('B4',.7)],'vln',84,0,Q); line(w(64),[('D5',.6),('C#5',.4),('B4',.4),('A#4',.4),('B4',.35),('A#4',.35),('F#4',.7)],'clar',68,0,Q)
# 38-41 the ball takes the stand: a pompous little court fanfare
line(w(70),[('A4',.25),('A4',.25),('D5',.75)],'mute',74,0,Q); ch(w(73)-.05,'D',.9,'str',58); line(w(73),[('F#4',.5),('E4',.25),('D4',.25),('A4',1)],'bassn',76,0,Q); low(b(39),3,['D','A'],70,'bass'); [drum(w(75)-.24+k*.08,76,46+6*k) for k in range(4)]
# 41-47.8 two whips: short tune, stop, tune, fluff
ost(b(41),1,['D'],52); line(w(80),[('D4',.5),('F#4',.5)],'pizz',64,0,Q); line(w(82)+.05,[('A#3',1.2)],'bassn',62,0,Q)
[add(b(44)+k*Q/2,.2,'pizz',nt('F#3')+k,56+4*k) for k in range(3)]; line(w(89)-.12,[('A5',.25),('F#5',.25),('D5',.25),('B4',.25),('A4',.6)],'glock',50,0,Q); low(b(47),1,['D'],62)
# 48-54 the mugshot: dry office waltz of brush strokes
ost(b(48),5,['Em','A','D'],46,'shami'); low(b(48),5,['Em','A','D'],62); line(b(48),[('E4',.5),('G4',.5),('B4',.5),('A4',.5)],'clar',66,0,Q); [add(w(i)-.01,.5,'dulc',n_,84) for i in (96,98) for n_ in ('A4','E5')]
# 54-57 the lawyer joke, 57-62 noon, the whole town
line(b(54),[('D4',.5),('F#4',.5),('A4',.5),('B4',.5)],'bassn',74,0,Q); low(b(54),2,['D'],64)
t=b(56.3); [add(t+k*.07,.5,'koto',n_,58+2*k) for k,n_ in enumerate(['D4','F#4','A4','B4','D5','E5','F#5','A5'])]
t=b(57.6); ost(t,4,['D','G','A'],58); low(t,4,['D','G','A'],76); line(t,RIF,'dulc',90,0,Q); line(t,RIF,'picc',58,0,Q); line(t,RIF,'koto',74,0,Q); ch(t,'D',b(2),'str',50); ch(t+b(2),'A',b(1.6),'str',52); tok(t,4,50)
# 62-66 stare-down: one low string and a wood block, then the ball wins
[add(b(62+k),.25,'block',nt('D4'),74-8*(k%2)) for k in range(3)]; add(b(62),1.7,'str','D2',58); add(b(62.5),1.2,'trem','A3',52); line(w(122)-.02,[('D5',.25),('B4',.25),('A4',.25),('F#4',.25),('D4',.5)],'dulc',82,0,Q)
# 66-75 the idea: slow plucks climb, the cloth opens on a harp, then quiet steps
ost(b(66),3,['Bm','G'],44); line(b(66),[('F#4',1),('B4',.5),('D5',.5),('E5',1)],'shak',62,0,Q); [add(w(131)-.12+k*.05,.9,'harp',n_,54) for k,n_ in enumerate(['A3','D4','E4','F#4','A4','B4','D5','E5','F#5','A5'])]; ch(w(132),'D',b(2.6),'str',46)
ost(b(71.3),6,['G','Em','F7'],46,'pizz'); low(b(71.3),6,['G','Em','F7'],62); line(w(134),[('D5',.5),('B4',.5),('A4',.5),('B4',.5),('E4',1)],'clar',62,0,Q)
# 76-83 fluff comes down, and then the first specks: three bare high notes, no band
line(w(146),[('A5',.25),('F#5',.25),('D5',.25),('F#5',.25),('B4',.5)],'glock',46,0,Q); ch(w(151),'Em',b(1.2),'trem',46)
[add(w(i),1.1,'cel',n_,70) for i,n_ in ((152,'F#5'),(153,'A#5'),(154,'C#6'))]; add(w(152),2.0,'str','F#3',42)
# 83-86.5 everybody on the floor
t=b(82.8); ost(t,3,['D','G'],58); low(t,3,['D','G'],76); line(t,RI3[:6],'picc',62,0,Q); line(t,RI3[:6],'dulc',88,0,Q); tok(t,3,50); line(w(164)-.02,[('A3',.5),('F#3',.5),('D3',.7)],'bassn',80,0,Q); add(w(166),.4,'pizz','D3',66); add(w(167),.4,'pizz','A2',66)
# 90-98 he bends down: the loop thins out to a heartbeat, iron rings
ost(b(90),4,['Bm','Em'],42,'pizz'); [add(b(90+k),.3,'bass','B1',66-4*(k%2)) for k in range(6)]; line(b(91),[('B4',1),('D5',.5),('C#5',.5),('F#4',1)],'shak',52,0,Q); ch(b(94),'F7',b(2.2),'trem',52); [add(w(182)-.02,2.0,'dulc',n_,92) for n_ in ('B3','F#4','B4','D5')]; ch(w(182),'Bm',b(1.4),'str',58)
# 98-107.5 inside the silk: runs for the needles, bells for the iron, a round waltz step for the sugar
ost(b(98),7,['Bm','G','D','A'],50); low(b(98),7,['Bm','G','D','A'],66); [add(w(i)+k*.045,.35,'harp',nt(n_)+12*(j==2),58) for j,i in enumerate((184,186,189)) for k,n_ in enumerate(['B4','A4','F#4','D4'])]
line(w(192),[('F#5',.5),('E5',.5),('D5',.5),('F#5',.5)],'cel',68,0,Q); ch(w(195)-.05,'G',b(1.4),'choir',50); line(w(197),[('G3',.5),('B3',.5),('D4',.5),('B3',.5)],'bassn',78,0,Q); [add(w(200)+k*.06,.4,'glock',n_,52) for k,n_ in enumerate(['E6','D6','B5','A5','F#5','E5'])]
# 108-117 the ants: a marching band one inch tall
ost(b(107.7),9,['D','G','A','D'],46,'pizz'); [drum(b(107.7+k/2),77,36+(8 if k%2==0 else 0)) for k in range(18)]; line(b(108),[('D5',.5),('D5',.25),('E5',.25),('F#5',.5),('D5',.5)],'picc',56,0,Q); line(b(110.2),[('B4',.5),('B4',.25),('D5',.25),('E5',.5),('B4',.5)],'picc',58,0,Q); [add(b(108+k),.35,'tuba',n_,58) for k,n_ in enumerate(['D2','A2','G2','D2','A2','E2','D2','A2','D2'])]; line(w(217)-.05,[('F#5',.25),('E5',.25),('D5',.5)],'clar',66,0,Q)
# 117-121 the hat: drum roll, landing
low(b(117),2,['G','A'],66); line(b(117),[('B4',.5),('A4',.5),('F#4',.5),('E4',.5)],'bassn',70,0,Q); roll(b(118.4),w(228)-.12,24,62); [add(w(228)-.10+k*.0,.7,'mute',n_,66) for k,n_ in enumerate(['F#4','A4','D5'])]
# 121-127 evening: the trot at half speed
ost(b(121.2),6,['G','D','Em','A'],46); line(b(121.2),[('D5',1),('F#5',.5),('E5',.5),('D5',1),('B4',1),('A4',1),('B4',1)],'shak',66,0,Q); ch(b(121.2),'G',b(2),'str',44); ch(b(123.2),'D',b(2),'str',44); ch(b(125.2),'A',b(1.6),'str',46)
# 127-end the dust has the last word, then the chicken
line(w(240)-.02,[('D5',.25),('F#5',.25),('E5',.25),('D5',.25),('B4',.25),('A4',.25),('D5',.6)],'dulc',88,0,Q); line(w(240)-.02,[('D4',.25),('F#4',.25),('E4',.25),('D4',.25),('B3',.25),('A3',.25),('D4',.6)],'koto',76,0,Q); low(w(240)-.02,2,['A'],72); add(w(243)+.02,.9,'bass','D2',80)
line((f(243)+13)/30,[('A3',.3),('D4',.3),('-',.6),('G#3',.7)],'bassn',74,0,Q)

# ================ effects
def crack(big=1): t=tt(.30); a=bp(noise(.30),1200,9000)*np.exp(-t*85)*(1-np.exp(-t*2500))*2.4; q=bp(noise(.30),300,1500)*np.exp(-t*38)*.9; return a+big*(q+.8*np.sin(2*np.pi*(120*t-60*t*t))*np.exp(-t*22))   # whip end: a dry snap and a small body
def thud(): return mixed(fwump(),.6*boom(.3,80))                                                      # the silk gives way
def birds(d):
    o=np.zeros(int(d*SR)+SR)
    for k,p in ((.2,2500),(.34,2900),(1.5,2700),(1.62,3100),(1.75,2800),(3.1,2400),(3.3,3000)):
        if k<d: y=slide(.08,p,p*1.2); q=int(k*SR); o[q:q+len(y)]+=y
    return o[:int(d*SR)]+.10*bp(noise(d),300,1800)
def market(d): return .5*crowd(d,0)+.12*bp(noise(d),200,1600)
def patter(d,r=19):                                                                                   # very many very small feet
    o=np.zeros(int(d*SR)+SR); k=0.0; i=0
    while k<d: y=click(.02)*(.5+.5*((i*7)%5)/4); q=int(k*SR); o[q:q+len(y)]+=y; k+=1/r*(.8+.4*((i*3)%4)/4); i+=1
    return o[:int(d*SR)]
def sob(p=520): return np.concatenate([squeak(.18,p,p*1.35),np.zeros(int(.05*SR)),squeak(.12,p*1.1,p*.9),np.zeros(int(.04*SR)),squeak(.12,p*1.05,p*.85)])
def grains(n=9,dt=.045,p=3300): 
    o=np.zeros(int((n*dt+.5)*SR))
    for i in range(n): y=tink(p+220*((i*5)%4))*(1-.06*i); q=int(i*dt*(1+.2*((i*3)%3))*SR); o[q:q+len(y)]+=y[:len(o)-q]
    return o
E1=DUR*30-2
bed(0,246,birds,'air'); bed(246,466,market,'air'); bed(614,722,birds,'air'); bed(852,1240,birds,'air'); bed(1346,1456,birds,'air'); bed(1610,1750,market,'air'); bed(1810,E1,birds,'air')
fx(0,mixed(crack(),.6*np.pad(thud(),(0,0))),'story',.55,3)
fx(f(12),mixed(crack(1.3),.7*thud()),'hero',.55,-.5)
bed(f(20)+10,f(26)-2,lambda d:crowd(d,1),'wash',5,.5,1)
for i,p in ((31,190),(38,170)): fx(f(i)+4,squeeze(.28,p),'light',.35+.3*(i==36))
fx(f(44)+1,tink(3300),'tick',.35,2); fx(f(47)+1,chomp(),'light',.6)
fx(f(54)+5,pop(520),'light',.3); fx(f(57)+3,pop(520),'light',.3)
fx(f(61),sob(560),'story',.3,-2); fx(f(65)+6,sob(700),'story',.7); bed(f(66)-2,f(68),lambda d:bubble(d,34)+.4*bp(noise(d),500,4000),'wash',5,.6)
fx(f(70)-1,mixed(knock(),.6*knock()),'story',.5,1); fx(f(73)-2,mixed(thud(),wood(.3)),'story',.5)
fx(f(79),crack(.8),'story',.55,2)
fx(f(86),mixed(crack(),thud()),'story',.55,3); fx(f(89),mixed(pop(300),.4*fwump()),'light',.4)
bed(f(93),f(96)-1,lambda d:scratch(d)*.8+.3*bp(noise(d),900,3000),'light',4,.6); fx(f(96),mixed(click(.05),ding(1760,.4)),'story',.4,-1); bed(f(97)-1,f(98)-1,lambda d:scratch(d)*.8+.3*bp(noise(d),900,3000),'light',3,.6); fx(f(98)+1,mixed(click(.05),ding(1760,.4)),'story',.6,-1)
bed(f(104)+6,f(116)-6,lambda d:crowd(d,1),'wash',7,.5,1); fx(f(104)+13,mixed(wood(.35),creak(.3,90)),'story',.5,-2); fx(f(107)-2,bell(392,1.8),'story',.5,-2)
fx(f(122)+1,boom(.4,60),'light',.5)
fx(f(127)-3,ding(1175,.8),'story',.4,-2); fx(f(132)-3,shimmer((1175,1480,1760,2349)),'light',.5)
fx(f(143)+5,mixed(crack(1.3),.8*thud()),'hero',.55,-.5)
fx(f(152),tink(3000),'story',.45,-2); fx(f(153),tink(3500),'story',.55,-2); fx(f(154)-3,grains(10),'light',.5,1)
bed(f(155)-10,f(163)-4,lambda d:crowd(d,1),'wash',6,.5,3)
fx(f(163)-2,np.concatenate([squeak(.14,900,1100),np.zeros(5000),squeak(.14,900,1190),np.zeros(5000),squeak(.14,900,1280)]),'tick',.6)
fx(f(166)+4,ding(2093,.6),'light',.5)
fx(f(182)+1,mixed(metal(.9,620,2),grains(7,.03,2700)),'story',.65)
for j,i in enumerate((184,186,189)): fx(f(i)+1,mixed(metal(.4,1250+170*j,3),.5*pop(260)),'light',.5+.12*(j-1),2)
fx(f(195)+2,shimmer((1568,1976,2349,3136)),'light',.5); fx(f(197)+2,squeeze(.3,140),'light',.4); fx(f(201)+1,grains(8,.04,2300),'light',.5)
bed(1614,1748,patter,'bed',6,.45,2); fx(f(212)+6,squeak(.3,640,980),'story',.6,-2)
fx(f(226)-5,spring_(.5,260),'light',.5); fx(f(228)-2,mixed(fwump(),.6*wood(.3)),'story',.5,1)
bed(f(239)+6,f(241)+10,lambda d:patter(d,34)+.25*bp(noise(d),3000,8000)*.4,'light',4,.5)
fx(f(243)+15,mixed(pop(380),.5*wood(.2)),'light',.55); fx(f(243)+24,cluck(1),'story',.55,-1); fx(f(243)+42,gulp(),'light',.55)
finish(mute=[(f(12)-1,f(17)-2),(f(82)+14,f(82)+22)],ride=[(0,f(16),.7),(f(20),f(27)-6,1),(f(64),f(68)-4,1),(f(104),f(118),1),(f(123),f(132)-4,-1.3),(f(152)-4,f(155)-14,-1.5),(f(155),f(167)+10,1),(f(170),f(180),-1.5),(f(231),f(239),-1.3)])
