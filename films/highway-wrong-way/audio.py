#!/usr/bin/env python3
"""audio.py — film "The Highway Built the Wrong Way Round". One original tune: a marimba street loop in G at 100 BPM (one beat = 18 frames), re-dressed for every part of the story. Reads work/words.json + work/N."""
from score import *
f=lambda i:w(i)*30; Q=.6; b=lambda n:n*Q
CH.update(G=['G3','B3','D4'],C=['G3','C4','E4'],D=['F#3','A3','D4'],Em=['G3','B3','E4'],Am=['A3','C4','E4'],B7=['F#3','A3','D#4'],Bm=['F#3','B3','D4']); RT.update(G='G1',C='C2',D='D2',Em='E2',Am='A1',B7='B1',Bm='B1')
RIFF=[('D5',.5),('B4',.25),('D5',.25),('E5',.5),('D5',.5),('B4',.5),('G4',.5),('A4',1)]           # the street tune, 4 beats
RIF2=[('D5',.5),('B4',.25),('D5',.25),('G5',.5),('E5',.5),('D5',.5),('A4',.5),('G4',1)]
def ost(t,n,ch,v=54,ins='marim'):                                                                 # rolling eighths under everything
    for k in range(n*2): c=CH[ch[(k//4)%len(ch)]]; add(t+k*Q/2,.28,ins,nt(c[[0,2,1,2][k%4]])+12,v+(8 if k%4==0 else 0),50+8*(k%2))
def kit(t,n,v=40,hat=26):
    for k in range(n): drum(t+k*Q,36 if k%2==0 else 38,v if k%2==0 else v-6); drum(t+(k+.5)*Q,42,hat)
# 0-8 hook: full loop from the first frame
ost(0,8,['G','G','C','D'],58); vamp(0,['G','C','G','D'],66,Q,'bass','pizz',.5,2); line(0,RIFF,'marim',92,0,Q); line(0,RIFF,'xylo',50,0,Q); line(b(4),RIF2,'marim',92,0,Q); kit(0,8)
# 8-15 the jam laughs, first heckler: mute brass joins, then three sad notes on "sideways"
ost(b(8),6,['G','C','D'],54); vamp(b(8),['G','C','D'],66,Q,'bass','pizz',.5,2); line(b(8),[('B4',.5),('B4',.5),('A4',.5),('G4',.5),('B4',.5),('B4',.5),('D5',1)],'mute',66,0,Q); kit(b(8),5)
line(w(30)-.02,[('D3',.35),('C#3',.35),('C3',1.1)],'bassn',90,0,Q)
# 15-29 the plan and the ordinary way: thin, plucked, clarinet on top
ost(b(15),8,['C','G','Am','D'],50,'pizz'); line(b(15),[('E4',1),('G4',.5),('A4',.5),('B4',1),('A4',1),('C5',1),('B4',.5),('A4',.5),('F#4',1),('D4',1)],'clar',66,0,Q); [add(b(15+2*k),.5,'bass',n_,72) for k,n_ in enumerate(['C2','G1','A1','D2'])]
ost(b(23),6,['Em','Am','B7'],52,'pizz'); [add(b(23+2*k),.5,'bass',n_,76) for k,n_ in enumerate(['E2','A1','B1'])]; line(b(23),[('B3',1),('G3',1),('A3',.5),('C4',.5),('E4',1),('D#4',1),('B3',1)],'bassn',72,0,Q)
# 29-39 his way: loop opens up, flute doubles; heckler two gets the brass back
ost(b(29),7,['G','C','D','G'],56); vamp(b(29),['G','C','D'],64,Q,'bass','pizz',.5,2); line(b(29),RIFF,'marim',88,0,Q); line(b(29),RIFF,'flute',58,0,Q); line(b(33),[('D5',.5),('B4',.5),('G4',.5),('A4',.5),('B4',1)],'flute',62,0,Q); kit(b(29),6,36)
ost(b(36),3,['D','G'],54); line(b(36),[('B4',.5),('A4',.5),('G4',.5),('D4',.5),('G4',1)],'mute',68,0,Q); [add(b(36+k),.4,'tuba',n_,74) for k,n_ in enumerate(['G1','D2','G1'])]; kit(b(36),3,38)
# 39-45 the test: tiptoe, stops when the block will not come down
ost(b(39),5,['Em','B7','Em'],50,'pizz'); line(b(39),[('E3',.5),('G3',.5),('B3',.5),('A3',.5),('G3',.5),('B3',.5),('E4',1)],'bassn',74,0,Q); [add(w(96)+k*.07,.5,'harp',n_,56) for k,n_ in enumerate(['E4','G4','B4','E5','G5','B5'])]; line(w(101),[('D#4',.5),('D4',.5),('C#4',.5),('C4',1)],'clar',72,0,Q)
# 45-55 the weather vane and the promise: slow, one clarinet, then strings only
ost(b(45),4,['Am','D'],44); line(b(45),[('C5',1),('B4',.5),('A4',.5),('F#4',1),('A4',1)],'clar',66,0,Q); add(b(45),2.2,'str','A2',46); line(w(112),[('E5',.3),('E5',.3),('B4',.7)],'xylo',58,0,Q)
ch(b(49),'Em',b(2),'str',50); ch(b(51),'C',b(2),'str',50); ch(b(53),'B7',b(2),'str',54); [add(b(49+k),.8,'harp',n_,54) for k,n_ in enumerate(['E4','G4','B4','C5','B4','A4'])]
# 55-73 the night: low loop in E minor that keeps adding a layer until the horns
ost(b(55),18,['Em','Em','C','B7'],46); [add(b(55+k),.5,'bass',['E2','E2','E2','B1','C2','C2','B1','B1'][k%8],70+k) for k in range(18)]
line(b(59),[('E4',.5),('F#4',.5),('G4',1),('B4',.5),('A4',.5),('G4',.5),('F#4',.5)],'vib',62,0,Q); line(b(62),[('G4',.5),('G4',.5),('F#4',.5),('E4',.5),('B3',1)],'mute',62,0,Q)
[drum(b(55+k),36,34+k) for k in range(18)]; [drum(b(63+k/2),42,24+k) for k in range(20)]
[add(b(65)+k*Q/2,.3,'pizz',nt('E4')+k%2*7+(k//4),50+k*2) for k in range(16)]; line(b(67),[('E4',1),('F4',1),('F#4',1),('G4',1),('G#4',1),('A4',1),('A#4',.4)],'trem',64,0,Q); line(b(67),[('B3',1),('C4',1),('C#4',1),('D4',1),('D#4',1),('E4',1),('F4',.4)],'trem',60,0,Q); roll(b(70),f(171)/30-.05,24,70)
# 77.6-83 one push: harp up, then the street tune in full dress
[add(w(179)+k*.075,.6,'harp',n_,60) for k,n_ in enumerate(['D4','G4','A4','B4','D5','G5','A5','B5','D6'])]
t=b(79.5); ost(t,4,['G','C'],58); vamp(t,['G','C'],72,Q,'bass','pizz',.5,2); line(t,RIF2,'horn',84,-1,Q); line(t,RIF2,'flute',74,0,Q); line(t,RIF2,'marim',88,0,Q); ch(t,'G',b(2),'str',58); ch(t+b(2),'C',b(1.7),'str',60); kit(t,4,48,30)
# 83-91 the garage years before: swung, banjo and clarinet, stops for the bump
ost(b(83.5),4,['C','G'],46,'banjo'); [add(b(83.5+k),.4,'bass',n_,74) for k,n_ in enumerate(['C2','G1','G1','D2'])]; line(b(83.5),[('E4',.66),('G4',.34),('A4',.66),('G4',.34),('E4',.66),('D4',.34),('B3',1)],'clar',74,0,Q)
[add(w(205)+.05+k*.085,.3,'xylo',nt(['G4','A4','B4','D5','E5','G5'][k%6])+12*(k//6),62) for k in range(14)]
# 91-100 inside the pillar: bells and strings, the wonder part; "floating" gets the choir
ost(b(91),9,['C','G','Am','D','Em'],46,'vib'); [add(b(91+2*k),1.15,'str',n_,50) for k,n_ in enumerate(['C3','G2','A2','D3'])]; line(b(93),[('E5',1),('D5',.5),('B4',.5),('C5',1),('A4',1),('B4',1)],'cel',70,0,Q); ch(w(230),'Em',b(1.9),'choir',58); [add(w(231)+k*.06,.8,'harp',n_,58) for k,n_ in enumerate(['E4','G4','B4','E5','G5','B5','E6'])]
# 100-110 sunrise: the tune comes home, then only a bassoon for the traffic jam
ost(b(100),7,['G','C','G','D'],54); vamp(b(100),['G','C','G'],64,Q,'bass','pizz',.5,2); line(b(100),RIFF,'flute',70,0,Q); line(b(100),RIFF,'marim',84,0,Q); ch(b(100),'G',b(2),'str',50); ch(b(102),'C',b(2),'str',52); kit(b(100),6,38)
line(b(106),[('D4',.5),('B3',.5),('A3',.5),('G3',.5),('-',.4)],'bassn',84,0,Q); line(w(248),[('D5',.5),('B4',.5),('G4',.9)],'marim',84,0,Q); add(w(248),.4,'bass','D2',78); add(w(249)+.28,.9,'bass','G1',86)

# ================ effects
def traffic(d): x=lp(noise(d),240)*2.4*(.8+.2*np.sin(2*np.pi*.35*tt(d)))+.12*engine(d,46,48)[:len(tt(d))]; return x
def crick(d): t=tt(d); return np.sin(2*np.pi*4100*t)*(np.sin(2*np.pi*17*t)>.2)*(np.sin(2*np.pi*.9*t)>-.1)+.25*traffic(d)/2
def car(d=.3,p=392): return mixed(honk(d,p),.8*honk(d,p*1.26))                                      # two-tone car horn
def hjam(d):
    o=np.zeros(int(d*SR)+SR); P_=[392,330,466,294,415,349,523,370,440]
    for i in range(len(P_)):
        k=i*.05+.02*(i%3)
        while k<d: y=car(.24+.04*(i%3),P_[i])*(.55+.45*(i%2)); q=int(k*SR); o[q:q+len(y)]+=y[:len(o)-q]; k+=17/30
    return o[:int(d*SR)]
def groan(d,a=34): return lp(creak(d,a),420)*1.4+.7*lp(noise(d),110)*4
def birds(d):
    o=np.zeros(int(d*SR)+SR)
    for k,p in ((.1,2600),(.32,3000),(.46,2800),(1.25,2500),(1.4,2900),(2.1,3100),(2.24,2700)):
        if k<d: y=slide(.09,p,p*1.25); q=int(k*SR); o[q:q+len(y)]+=y
    return o[:int(d*SR)]
E1=DUR*30-2
bed(0,264,traffic,'air'); bed(404,884,traffic,'air'); bed(992,1318,crick,'air'); bed(1800,E1,traffic,'air')
fx(f(5),boom(.35,62),'light',.5,1); fx(f(9),car(.22,392),'light',.7)
fx(f(16)+2,car(.16,466),'story',.35); fx(f(16)+9,car(.34,349),'story',.4)
bed(f(22)+4,264,lambda d:crowd(d,1),'wash',7,.6,-1); fx(f(24)-3,mixed(click(.05)*2,knock()),'light',.65); fx(f(30)+5,slide(.42,760,300),'story',.5,-2)
fx(f(37)-4,pulley(.6),'light',.5); fx(f(39)-1,knock(),'story',.5,-1)
fx(f(45)+5,mixed(*[np.concatenate([np.zeros(int(k*7/30*SR)),pop(300+90*k)]) for k in range(3)]),'light',.5,1)
fx(f(52)-4,pulley(.8),'light',.5); fx(f(57)+2,mixed(boom(.5,58),wood(.4)),'story',.5,1)
for k,(a,q) in enumerate(((0,430),(13,520),(28,410))): fx(f(58)+5+a,metal(.45,q,2),'tick',.3+.2*k,1)
bed(f(61)-2,f(61)+26,lambda d:crowd(d,1),'wash',4,.6,-3)
bed(f(68)-4,f(74)+4,lambda d:bubble(d,30)+.5*bp(noise(d),200,1400),'bed',6,.45,2); fx(f(75)+3,wood(.4),'light',.6,2)
fx(f(82)-3,car(.18,587),'light',.65,1); fx(f(85),spring_(.6,190),'light',.6,1); bed(f(89)-2,706,lambda d:crowd(d,1),'wash',4,.5)

fx(f(96)-3,slide(.55,190,430),'story',.5,-1); fx(f(97),shimmer(),'light',.5); fx(f(101)-1,squeeze(.26,170),'light',.5,2)
fx(f(103)+6,squeak(.4,560,820),'light',.6); fx(f(112)+4,cluck(1),'story',.6)
fx(f(125)+1,knock(),'story',.5,1)
fx(f(129),click(),'tick',.6,2); fx(f(131)-1,bell(440,1.8),'story',.6,-1)
fx(f(133)+2,mixed(metal(.5,520,2),knock()),'story',.45); 
for k in range(2): fx(1074+17.5*k,airpump(),'tick',.6,1)
bed(f(141)+1,f(144)+12,lambda d:bubble(d,16),'bed',5,.45,3)
bed(f(151)+2,1188,lambda d:crowd(d,1),'wash',4,.6)
fx(f(153)+2,ratchet(16,.03,2100),'light',.55)
bed(f(158)+2,f(171)-3,hjam,'wash',3,.5,3)
fx(f(175)-2,mixed(groan(1.3),boom(1.0,40)),'hero',.5,-2); fx(f(178),shimmer((1047,1319,1568,2093)),'light',.5)
bed(f(182)+4,f(190)+1,groan,'wash',5,.5,2); bed(f(186),f(190)+4,lambda d:crowd(d,0),'wash',6,.5,-2); fx(f(190)+2,mixed(boom(1.1,44),.5*metal(1.6,180)),'hero',.5)
fx(f(199)-1,ratchet(7,.05,1700),'light',.55);
fx(f(205),mixed(boom(.35,88),squeak(.2,500,700)),'story',.6,1); bed(f(205)+4,1640,lambda d:squeak(d,420,900)*.7+.5*bp(noise(d),500,2200),'light',5,.5)
fx(f(215)+2,metal(1.0,290),'story',.45,-1); fx(f(217)+1,metal(1.0,360),'story',.55,-1); fx(f(220)-2,boom(.6,52),'light',.5,2); bed(f(222)-4,f(226),lambda d:bubble(d,18),'bed',6,.5,3); fx(f(231),shimmer(),'story',.5,-2)
bed(1802,1880,birds,'bed',2,.6,-2)
fx(f(243)+14,car(.6,311),'story',.6,-3); fx(f(249)+15,car(.3,349),'light',.7)
finish(mute=[(f(171)-2,f(179)-1)])
