"""music6.py: the music of film 6, "Lighter" (original). D hijaz (D Eb F# G A Bb C), about 118 BPM, clay goblet drum, frame drum with jingles, lute, plucked box, reed flute.
THE IDEA IS THE STORY: rocks in = the scale walks DOWN and gets lower and fatter; rocks out = the same scale walks UP. The stone floats on the top note.
THE CELL (2 beats): D5 Eb5 D5 F#5 Eb5 D5. Cheeky wrong note: G# (nobody in this scale plays it), always answered by A.
Every part is a function of a section S(f0,f1,beats) so it ends on its cut. `python3 music6.py` writes work/music.wav alone. Strings, soft drum and section class come from music5.py."""
from score import *
from music5 import S,pk,dagu,block,mx,ks,hz,cue,CUE,_rn
import score,sys
CH.update({'Ebm':['Eb3','G3','Bb3'],'D5':['D3','A3','D4'],'Dsus':['D3','G3','A3']}); RT.update({'Ebm':'Eb2','D5':'D2','Dsus':'D2','Gm':'G1','Cm':'C2'})
UP=['D4','Eb4','F#4','G4','A4','Bb4','C5','D5','Eb5','F#5','G5','A5','Bb5','C6','D6']; DN=UP[::-1]
A1=[('D5',.5),('Eb5',.25),('D5',.25),('F#5',.5),('Eb5',.25),('D5',.25),('C5',.25),('D5',.25),('Eb5',.5),('D5',.75),('-',.25)]
A2=[('A5',.5),('Bb5',.25),('A5',.25),('G5',.5),('F#5',.25),('G5',.25),('A5',.25),('G5',.25),('F#5',.25),('Eb5',.25),('D5',.75),('-',.25)]
B1=[('D6',.75),('C6',.25),('Bb5',.5),('A5',.5),('Bb5',.25),('A5',.25),('G5',.25),('F#5',.25),('G5',.5),('A5',.5)]
B2=[('G5',.75),('F#5',.25),('Eb5',.5),('G5',.5),('F#5',.25),('G5',.25),('F#5',.25),('Eb5',.25),('D5',1)]
# ---- two drums of our own
def _dum():
    u=np.arange(int(.5*SR))/SR; return np.sin(2*np.pi*(78*u+42*.03*(1-np.exp(-u/.03))))*np.exp(-u/.13)*(1-np.exp(-u/.0015))+.25*bp(_rn.normal(0,1,len(u)),200,900)*np.exp(-u/.012)
def _tek(f=460,t=.035):
    u=np.arange(int(.18*SR))/SR; return (.6*np.sin(2*np.pi*f*u)+.4*np.sin(2*np.pi*f*2.31*u))*np.exp(-u/t)+.8*bp(_rn.normal(0,1,len(u)),1800,7500)*np.exp(-u/.009)
_D,_T,_K=_dum(),_tek(),_tek(620,.022)
def dum(t,v=80): mx(t,_D,.0030*v,.47)
def tek(t,v=60,k=False,pan=.58): mx(t+_rn.normal(0,.002),_K if k else _T,.0011*v,pan)
def riq(t,v=40): drum(t,54,v)
def zill(t,v=40): add(t,.35,'glock','D7',v*.55,84); drum(t,81,v*.8)
def groove(s,b0,beats,v=78,full=True):
    """dum tek . tek dum . tek .  (one bar = 4 beats), small ghost strokes between when full"""
    q=s.q
    for i in range(int(round(beats*4))):
        x=s.t(b0+i/4); k=i%16
        if k in (0,8): dum(x,v+6)
        elif k==9 and full: dum(x+q*.12,v-26)
        elif k in (2,6,12): tek(x,v-6)
        elif full: tek(x,v-46 if k%2 else v-36,True,.40)
        if full and k%4==2: riq(x,v-36)
def lead(t,seq,q,v=84,o=0,ins='oboe',pan=.5,pluck=.85,fl=True):
    """the tune: oboe and lute together, reed flute an octave up on long notes"""
    for n,d in seq:
        if n!='-':
            m=nt(n)+12*o; add(t,d*q*.9,ins,m,v,int(pan*127)); pluck and pk(t,m,v*pluck,min(1.,d*q+.3),pan,.55); pluck and pk(t+.012,m-12,v*pluck*.7,min(.9,d*q+.3),pan,.35); fl and d>=.5 and add(t,d*q*.8,'flute',m+12 if m<82 else m,v-26,76)
        t+=d*q
def comp(s,b0,cs,v=60,beats=2):
    for i,c in enumerate(cs):
        for k in range(beats):
            x=s.t(b0+i*beats+k); q=s.q; r=nt(RT[c])+(12 if nt(RT[c])<33 else 0)+(7 if k%2 else 0); add(x,q*.5,'bass',r,v+22); add(x,q*.4,'pizz',r+12,v+4); [pk(x+q*.5,nt(y)+12,v*.5,.4,.25+.25*j,.4) for j,y in enumerate(CH[c])]
def crash(t,c='D',v=92):
    dagu(t,v+18,50); dum(t,v+10); add(t,.9,'timp',nt(RT[c])+(12 if nt(RT[c])<36 else 0),v); add(t,.6,'tuba',nt(RT[c])+(12 if nt(RT[c])<31 else 0),v-6); [add(t,.42,'tbone',nt(y),v-24) for y in CH[c]]; [pk(t+.004*j,nt(y)+12,v,1.4,.3+.2*j,.7) for j,y in enumerate(CH[c]+[CH[c][0]])]; drum(t,57,v-34)
def pad(t,l,c,v=44,ins='str',o=12): [add(t,l,ins,nt(y)+o,v,40+22*j) for j,y in enumerate(CH[c])]
def fat(t,n,v=84,l=.3):
    """a rock goes in: heavy low note, bassoon and tuba"""
    m=nt(n); add(t,l,'bassn',m-12,v+4); add(t,l,'tuba',m-24,v); add(t,l,'pizz',m,v-14); pk(t,m,v*.8,.7,.5,.4); dum(t,v-6)
def light(t,n,v=80,l=.5):
    """a rock comes out: the same step, high and light"""
    m=nt(n); pk(t,m,v,1.1,.5,.7); add(t,l,'marim',m,v); add(t,l,'flute',m+12 if m<84 else m,v-24); add(t,.3,'glock',m+12,v-40)
def film():
    # 1 the overload: cell, then every rock pulls the scale down; dead stop; the river comes in
    s=S(6,81,5); crash(s.t(0),'D',98); groove(s,0,5,86); lead(s.t(0),A1[:6],s.q,92); comp(s,0,['D','Ebm'],72); add(s.t(4),.3,'bass','D2',90)
    for k,n in enumerate(['D6','C6','Bb5','A5','G5','F#5','Eb5','D5','C5','Bb4','A4','G4']): t=(31+k*4)/30; pk(t,n,84,.5,.35+.02*k,.6); add(t,.12,'pizz',nt(n)-12,76); k%3==0 and add(t,.35,'tuba',('D3','C3','Bb2','A2')[k//3],84)
    # 2 river over the rim (hero), the bank laughs: the tune as a waddle, trombones laugh along
    s=S(89,240,10); crash(s.t(0),'Ebm',100); pad(s.t(0),1.7*s.q,'Ebm',70,'trem'); groove(s,2,7.5,80); lead(s.t(2),A1+A2[:-2],s.q,84); comp(s,2,['D','Ebm','D','Gm'],62)
    [add(s.t(2.25+k*.5),s.q*.2,'tbone',('F#3','G3')[k//2%2],64,96) for k in range(8)]; [zill(s.t(3.5+2*k),40) for k in range(3)]; add(s.t(9),.3,'clar','G#4',70); add(s.t(9.5),.35,'clar','A4',66)
    # 3 "Wrong stone, genius": three notes of a sulking trumpet
    for f,n,m,l in ((242,'A4','F#3',.24),(251,'G#4','F3',.5),(269,'G4','E3',.24),(277,'F#4','D3',.5)): add(f/30,l,'mute',n,84); add(f/30,l,'bassn',m,86); add(f/30,l*.8,'tuba',nt(m)-12,68)
    # 4 the king: pomp with a thin trumpet, ten houses climb ten steps, the tip rings
    s=S(296,456,11); pom=[('D4',.75),('D4',.25),('F#4',.5),('A4',.5),('Bb4',.5),('A4',.5),('F#4',1)]; line(s.t(0),pom,'trump',76,0,s.q,50); line(s.t(0),pom,'horn',72,-1,s.q,76); comp(s,0,['D','Ebm','D'],58); groove(s,0,6,64,False); [add(s.t(b+.5),s.q*.35,'hpsi',x,48) for b in range(5) for x in ('F#5','D5')]
    for i in range(10): t=(384+3.9*i+5)/30; light(t,UP[i],58+3*i,.2)
    add(431/30,.8,'glock','D7',62); pk(431/30,'D6',90,1.4,.5,.8); pad(431/30,.7,'D',58); s2=S(441,456,1); add(441/30,.4,'trump','A4',70); add(447/30,.5,'trump','D5',74); dagu(447/30,74)
    # 5 the lying stone: everything heavy and slow; the strongest men climb by half steps and fall back; the buffalo has a lullaby
    s=S(459,612,10); [fat(s.t(b),n,78,.5) for b,n in ((0,'D3'),(1,'Eb3'))]; [add(s.t(1.8+k*.5),s.q*.45,'tuba',nt('D2')+k,70+4*k) for k in range(6)]; [add(s.t(1.8+k*.5),s.q*.45,'trem',nt('D4')+k,50+5*k) for k in range(6)]; roll(s.t(2),531/30,20,64); crash(531/30,'D5',80); add(538/30,.5,'bassn','G#2',80); add(550/30,.5,'bassn','A2',70)
    line(556/30,[('A5',.75),('F#5',.25),('G5',.5),('Eb5',.5),('D5',1.2)],'flute',66,0,.5,48); [add(556/30+k*.5,.45,'harp',x,46) for k,x in enumerate(('D4','A4','D4','A4'))]; [pk(556/30+.25+k*.5,('F#5','G5','Eb5')[k],36,.6,.7) for k in range(3)]
    # 6 on tiptoe to the shovel; every stroke a step down; one blow lets the river in
    s=S(612,656,3); [(add(s.t(b),.2,'pizz',n,62),block(s.t(b+.5),46)) for b,n in enumerate(('D3','F#3','G#3'))]; pk(s.t(2.5),'A4',46,.4)
    s=S(658,734,5.1); crash(s.t(0),'D',92); groove(s,0,5,84); comp(s,0,['D','Ebm'],66); lead(s.t(0),A2[:9],s.q,82)
    for k,f in enumerate((670,680,690,700,710)): fat(f/30,('D4','C4','Bb3','A3','G3')[k],82,.22); cue(f/30,'dig')
    s=S(741,834,6); crash(s.t(0),'D',100); lead(s.t(0),B1+B2[:4],s.q,88); line(s.t(0),B1+B2[:4],'str',82,0,s.q,40); line(s.t(0),B1+B2[:4],'horn',72,-1,s.q,84); groove(s,0,6,82); comp(s,0,['D','Gm','Cm'],66)
    for k in range(24): pk(s.t(k/4),nt(('D4','F#4','A4','D5','A4','F#4')[k%6] if k<8 else ('D4','G4','Bb4','D5','Bb4','G4')[k%6]),50,.45,(.12,.88)[k%2],.5)
    [pad(s.t(2*i),1.95*s.q,c,50,'choir') for i,c in enumerate(('D','Gm','Cm'))]
    # 7 the second trick: boats arrive like a small parade, rocks pull the scale down, a gong for the Captain and one note too proud
    s=S(836,960,8); lead(s.t(0),A1,s.q,80); comp(s,0,['D','Ebm','D','Ebm'],60); groove(s,0,7.4,74); add(857/30,.3,'horn','D3',76); add(882/30,.3,'horn','A2',80); add(882/30,.3,'tuba','A1',74)
    for k,f in enumerate((893,904,912,920)): fat(f/30,('D4','C4','Bb3','G3')[k],86)
    for i,(n,b) in enumerate((('A4',0),('A4',.12),('D5',.24),('F#5',.42))): add(938/30+b,.12 if i<3 else .5,'trump',n,78); add(938/30+b,.12 if i<3 else .5,'horn',nt(n)-12,70)
    crash(954/30,'D',84); add(969/30,.4,'trump','G#4',74); add(969/30,.4,'tbone','G#3',78); add(980/30-.05,.2,'tbone','A3',64)
    # 8 guesses: tiptoe; gold glitters, the boat hater grumbles, the girl has her own tune; it thins out to a clock
    s=S(986,1112,8.5)
    for i in range(8): a=1 if i<6 else .75; add(s.t(i),.25,'pizz',('D3','A2','D3','Eb3','D3','A2','F#3','A2')[i],72*a); add(s.t(i),.2,'bass',('D2','A1','D2','Eb2','D2','A1','F#2','A1')[i],74*a); pk(s.t(i+.5),('F#5','D5','G#5','A5','Eb5','D5','A5','F#5')[i],38*a,.4,.3+.4*(i%2)); block(s.t(i+.5),46,True); tek(s.t(i+.75),30,True)
    [add(1006/30+k*.05,.6,'harp',n,54+2*k,30+9*k) for k,n in enumerate(('D5','F#5','A5','D6','F#6','A6','D7'))]; [add(1040/30+.18*k,.2,'bassn',n,84) for k,n in enumerate(('Eb3','D3','G#2'))]
    line(1066/30,[('D6',.5),('A5',.25),('Bb5',.25),('A5',.5),('F#5',.5),('G5',.25),('A5',.75)],'flute',70,0,s.q,44); [add(1066/30+k*s.q,.7*s.q,'harp',x,46) for k,x in enumerate(('D4','G4','D4'))]
    # 9 your turn (nothing); the fish: bubbles up, no, no
    [pk((1166+2*k)/30,n,50+5*k,.5,.3+.1*k,.7) for k,n in enumerate(('D5','F#5','A5','D6'))]; [add((1181+7*k)/30,.18,'clar',n,68) for k,n in enumerate(('G5','F#5'))]; pk(1190/30,'D5',60,.8)
    # 10 dawn: reed flute over a held fifth, a squeeze of three low half steps
    s=S(1198,1294,6.4); [add(s.t(0),6.2*s.q,'str',x,38+4*i) for i,x in enumerate(('D3','A3','D4'))]; line(s.t(.2),[('A5',1),('Bb5',.25),('A5',.25),('G5',.5),('F#5',1),('G5',.25),('F#5',.25),('Eb5',.5),('D5',1.6)],'flute',74,0,s.q,60); [add(s.t(.2+z),.7,'harp',x,44) for z,x in ((0,'D4'),(1,'A4'),(2,'D5'),(3,'A4'),(4,'G4'),(5,'F#4'))]
    for f,n in ((1229,'G#2'),(1243,'A2'),(1254,'Bb2')): add(f/30,.35,'bassn',n,78); add(f/30,.35,'tuba',nt(n)-12,60)
    add(1271/30,.6,'timp','D2',70); dagu(1271/30,70)
    # 11 THE TRICK: every rock out = one step up. Under it only a heartbeat, faster and faster, to the "tok"
    x=1298; 
    while x<1421: dum(x/30,48+(x-1298)*.18); tek(x/30+.16,28+(x-1298)*.12,True); x+=15 if x<1400 else 9
    for k,f in enumerate((1309,1341,1360,1379,1400,1409,1418)): light(f/30,UP[7+k],72+2*k); cue(f/30,f'out{k}'); pad(f/30,min(1.,((1341,1360,1379,1400,1409,1418,1424)[k]-f)/30),('D5','Ebm','D','Gm','D5','Gm','Cm')[k],36+3*k)
    crash(1424/30,'D',84); light(1424/30,'D6',92,.9); add(1424/30,.9,'glock','D7',54)
    # 12 "Now he's unpacking!" the sulking trumpet again, and then the whole bank: polka; one player after the other forgets to play
    for f,n,l in ((1441,'A4',.2),(1448,'G#4',.2),(1455,'A4',.18),(1461,'F#4',.45)): add(f/30,l,'mute',n,80); add(f/30,l,'bassn',nt(n)-24,82)
    s=S(1486,1580,6.2); lead(s.t(0),A1[:10]+A2[:6],s.q,86); line(s.t(0),A1[:10],'xylo',70,1,s.q,84); comp(s,0,['D','Ebm'],68); groove(s,0,3.6,82); [add(s.t(k*.5+.25),s.q*.2,'tbone',('F#3','G3')[k%2],66) for k in range(7)]; add(s.t(4),.2,'pizz','D3',62); add(s.t(4.5),.2,'pizz','A2',56); line(s.t(4),[('D3',.5),('A2',.5)],'bassn',62,0,s.q); pk(s.t(5.2),'G#4',40,.5); 
    # 13 the buffalo goes up: silence, then a string glissando made of the whole scale
    [add(1588/30,.65,'trem',x,40) for x in ('D3','A3')]
    for k,n in enumerate(['D3','Eb3','F#3','G3','A3','Bb3','C4','D4','Eb4','F#4','G4','A4','C5','D5']): t=(1609+2*k)/30; add(t,.16,'str',n,66+2*k); add(t,.16,'horn',n,52+2*k); pk(t,nt(n)+12,54+2*k,.5,.3+.03*k)
    crash(1609/30,'D5',82); pad(1637/30,.3,'D',70)
    # 14 the proof: warm and steady. Twice as much: two steps down for every stone; at 1760 it sits on the lowest D. Then the scale turns round
    s=S(1641,1764,8); groove(s,0,7.6,58,False); [add(s.t(b),.4,'marim',nt(n)+12,56) for b in range(8) for n in (('D3','A3') if b%2==0 else ('F#3','A3'))]; [pad(s.t(2*i),1.95*s.q,c,42) for i,c in enumerate(('D','Gm','Cm','D5'))]; light(1648/30,'D5',76); light(1651/30,'D6',70); light(1664/30,'F#5',78); light(1667/30,'F#6',72)
    for f,n in ((1711,'A4'),(1721,'G4'),(1732,'F#4'),(1740,'Eb4'),(1748,'D4')): fat(f/30,n,76,.25)
    crash(1760/30,'D5',84)
    s=S(1776,1883,7); groove(s,0,7,62,True); [add(s.t(b/2),.35,'marim',n,50+b*2) for b,n in enumerate(('D4','A4','F#4','A4','D4','Bb4','G4','Bb4','Eb4','C5','G4','C5','F#4','A4'))]; [pad(s.t(b),l*s.q,c,44+b*3) for b,l,c in ((0,2,'D'),(2,2,'Gm'),(4,2,'Cm'),(6,1,'A7'))]
    for k,f in enumerate((1783,1796,1809,1823,1836,1849,1862,1875)): light(f/30,UP[k+5],72+2*k); add(f/30,.5,'horn',nt(UP[k+5])-12,58+3*k); cue(f/30,f'rise{k}')
    # it hangs: ground lets go, one held breath, home
    crash(1883/30,'D',92); pad(1883/30,.9,'Gm',62); add(1883/30,.9,'horn','G4',74); add(1883/30,.9,'flute','G5',66); [add(1911/30,.95,'choir',x,56) for x in ('D4','G4','A4')]; add(1911/30,.95,'str','G5',60); t=1941/30; crash(t,'D',84); pad(t,.75,'D',66); pad(t,.75,'D',58,'choir'); add(t,.75,'horn','F#4',72); add(t,.75,'flute','F#5',66); add(t,.75,'glock','D6',44)
    # 15 the strongest men: the climbing half steps again, small now; jaws fall
    s=S(1966,2042,5); [add(s.t(k*.5),s.q*.4,'bassn',nt('D3')+k,72) for k in range(3)]; [block(s.t(k+.5),48) for k in range(4)]
    for f,n in ((1974,'A3'),(1980,'F#3'),(1985,'D3')): add(f/30,.25,'pizz',n,72); pk(f/30,n,60,.6,.4+.02*(f-1974))
    [add(s.t(2.2+k*.5),s.q*.45,'tuba',nt('D2')+k,64+2*k) for k in range(3)]; add(2022/30,.3,'mute','G#4',72); add(2030/30,.35,'mute','A4',66)
    # 16 two empty boats: the whole tune, wide open, runs straight back into the first rock
    s=S(2044,2118,5); crash(s.t(0),'D',96); lead(s.t(0),B1+[('D6',.5),('A5',.5)],s.q,88); line(s.t(0),B1+[('D6',.5),('A5',.5)],'str',80,0,s.q,40); groove(s,0,4.6,84); comp(s,0,['D','Gm'],68); pad(s.t(0),1.95*s.q,'D',50,'choir'); pad(s.t(2),1.95*s.q,'Gm',50,'choir'); crash(2091/30,'D',82); roll(2114/30,2133/30,24,70)
    [pk((2116+3*k)/30,n,60+5*k,.4,.3+.1*k) for k,n in enumerate(('A4','Bb4','C5','D5','Eb5','F#5'))]
MUTE=[(81,88.6),(236,241.6),(290,295),(649,657.6),(734,740),(1112,1140),(1290,1297),(1568,1587),(1600,1608.6)]
RIDE=[(89,236,.6),(658,834,.8),(974,1112,-1),(1198,1294,-1.2),(1298,1424,.4),(1486,1560,.8),(1609,1641,1.),(1776,1941,.9),(2044,2134,1.)]
if __name__=='__main__': film(); HER.extend([6,89,658,741,1609]); finish(mute=MUTE,ride=RIDE)
