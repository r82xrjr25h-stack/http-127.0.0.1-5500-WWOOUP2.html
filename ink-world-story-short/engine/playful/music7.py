"""music7.py: the music of film 7, "Admiral of the Bottom" (original). A jig in G major with a lowered seventh (F natural), about 116 beats a minute, three notes to a beat: accordion, fiddle, tin whistle, banjo, tuba, frame drum. Seafarers' music, unlike film 6 (hijaz, clay drum).
THE IDEA IS THE STORY: every tower is one note, G B D. They go down with the ship and lie on the bottom; every wave of music breaks on them; then every floor of the lighthouse puts the same three notes on top, G B D G, until the fire is the high G. The tune sinks with the ship: every line of the song a step lower, slower, until only the buffalo's drone is left.
Cheeky wrong note: C# (nobody else plays it), always answered by D. `python3 music7.py` writes work/music.wav alone."""
from score import *
from music5 import S,pk,dagu,block,mx,ks,hz,cue,CUE,_rn
from music6 import dum,tek,riq,zill
import score,sys
CH.update({'G5':['G3','D4','G4'],'Fd':['C3','F3','A3'],'Dsus':['D3','G3','A3'],'Gmi':['D3','G3','Bb3'],'Ebx':['Bb2','Eb3','G3']}); RT.update({'G5':'G1','Fd':'F1','Dsus':'D2','Gmi':'G1','Ebx':'Eb2'})
e=1/3
# the tune, in eighths (three to a beat); 12 eighths = 4 beats
A1=[('D5',1),('B4',1),('G4',1),('A4',1),('B4',1),('C5',1),('D5',2),('G5',1),('D5',3)]
A2=[('E5',1),('F5',1),('G5',1),('D5',2),('B4',1),('C5',1),('B4',1),('A4',1),('G4',3)]
B1=[('G5',2),('F#5',1),('E5',2),('D5',1),('E5',1),('F#5',1),('G5',1),('A5',3)]
B2=[('B5',2),('A5',1),('G5',2),('E5',1),('D5',1),('E5',1),('F#5',1),('G5',3)]
def J(seq): return [(n,d*e) for n,d in seq]
def lead(t,seq,q,v=84,o=0,ins='accord',top=True,fid=True):
    """the tune: accordion, a plucked string in front of every note, fiddle an octave up, whistle on long notes"""
    for n,d in seq:
        if n!='-':
            m=nt(n)+12*o; add(t,d*q*.92,ins,m,v,58); pk(t,m,v*.8,min(1.,d*q+.25),.42,.6); fid and add(t+.008,d*q*.85,'vln',m,v-22,84); top and add(t,d*q*.8,'picc',m+12 if m<84 else m,v-34,74)
        t+=d*q
def oomp(s,b0,cs,v=62,beats=2,ban=True):
    """tuba on the beat, accordion chord and banjo on the third eighth"""
    for i,c in enumerate(cs):
        for k in range(beats):
            x=s.t(b0+i*beats+k); q=s.q; r=nt(RT[c])+(12 if nt(RT[c])<33 else 0)+(7 if k%2 else 0); add(x,q*.45,'tuba',r-12 if r>43 else r,v+14); add(x,q*.45,'bass',r,v+18)
            for h in (e,2*e): [add(x+h*q,q*.22,'accord',nt(y)+12,v-18+6*(h>.5),50+12*j) for j,y in enumerate(CH[c])]
            if ban: [pk(x+h*q,nt(CH[c][(h_+k)%3])+12,v*.62,.3,.72,.8) for h_,h in enumerate((0,e,2*e))]
def jig(s,b0,beats,v=76,full=True):
    """frame drum: DUM . tek  Dum tek tek"""
    for i in range(int(round(beats*3))):
        x=s.t(b0+i*e); k=i%6
        if k in (0,3): dum(x,v+(8 if k==0 else -4))
        elif k in (2,5): tek(x,v-8)
        elif full: tek(x,v-30,True,.40)
        if full and k==3: drum(x,39,v-22)
def crash(t,c='G',v=92):
    dagu(t,v+18,50); dum(t,v+10); add(t,.9,'timp',nt(RT[c])+(12 if nt(RT[c])<36 else 0),v); add(t,.6,'tuba',nt(RT[c])+(12 if nt(RT[c])<31 else 0),v-6); [add(t,.42,'tbone',nt(y),v-24) for y in CH[c]]; [pk(t+.004*j,nt(y)+12,v,1.4,.3+.2*j,.7) for j,y in enumerate(CH[c]+[CH[c][0]])]; drum(t,49,v-26)
def pad(t,l,c,v=44,ins='str',o=12): [add(t,l,ins,nt(y)+o,v,40+22*j) for j,y in enumerate(CH[c])]
def tower(t,n,v=88,l=.55,low=True):
    """one tower, one note: brass, plucked string, drum"""
    m=nt(n); add(t,l,'tbone',m,v); add(t,l,'horn',m,v-4); low and add(t,l,'tuba',m-24 if m>50 else m-12,v); pk(t,m,v,1.2,.5,.6); dagu(t,v)
def low3(t,l,v=44,n=3):
    """the three towers down on the bottom: G B D, deep strings and organ"""
    for j,x in enumerate(('G2','B2','D3')[:n]): add(t,l,'str',x,v,40+22*j); add(t,l,'organ',x,v-16,64)
def step(t,n,v=80,l=.4):
    m=nt(n); pk(t,m,v,1.0,.5,.7); add(t,l,'marim',m,v); add(t,l,'whistle' if False else 'flute',m+12 if m<82 else m,v-22); add(t,.3,'glock',m+12,v-38)
def film():
    # 1 hook: splash, the tune jumps in; the view from above; he throws the plug away; everybody brakes: the tune trips
    s=S(6,86,5.2); crash(s.t(0),'G',98); jig(s,0,5,86); lead(s.t(0),J(A1+[('E5',1),('F5',1),('G5',1)]),s.q,92); oomp(s,0,['G','C'],70); add(s.t(4),.4,'tuba','D2',86); [add((80+k)/30,.12,'pizz',n,70) for k,n in enumerate(('B4','G4'))]
    s=S(88,117,1.9); crash(88/30,'C',74); [add(s.t(k*e),.16,'accord',nt(n),82) for k,n in enumerate(('E5','D5','C5','B4','A4'))]; [add(s.t(k*e),.16,'pizz',nt(n)-12,74) for k,n in enumerate(('E5','D5','C5','B4','A4'))]; [add(f/30,.2,'tbone',n,72) for f,n in ((96,'F3'),(101,'E3'),(104,'C#3'),(106,'D3'))]
    # 2 the sailors laugh: waddle, trombones laugh along; then nothing at all in the dry hold, a drip and one plucked note
    s=S(133,193,4); jig(s,0,4,80); lead(s.t(0),J(A2),s.q,84); oomp(s,0,['C','G'],64); [add(s.t(k*.5+e),s.q*.2,'tbone',('D3','E3')[k%2],70,96) for k in range(7)]; [zill(s.t(.5+k),40) for k in range(4)]
    for k,n in enumerate(('G3','D3','C#3','D3')): add((199+11*k)/30,.22,'pizz',n,66-4*k); pk((199+11*k)/30,nt(n)+12,44,.5)
    # 3 "Wrong way!": a sulking trumpet; and up goes the toy ship; the pail
    for f,n,m,l in ((240,'D5','B3',.2),(248,'C#5','A3',.42),(266,'D5','B2',.2),(274,'F5','G2',.2),(282,'G5','G2',.3)): add(f/30,l,'mute',n,84); add(f/30,l,'bassn',m,84); add(f/30,l*.8,'tuba',nt(m)-12,64)
    # 4 bread by sea: the B part, wide and sunny; "no safe harbour": it loses its way in half steps
    s=S(302,367,4.2); crash(302/30,'G',80); lead(s.t(0),J(B1),s.q,86); line(s.t(0),J(B1),'str',74,0,s.q,40); oomp(s,0,['G','C'],64); jig(s,0,4,76); pad(s.t(0),1.9*s.q,'G',46,'choir'); pad(s.t(2),1.9*s.q,'C',46,'choir')
    [add((369+5*k)/30,.17,'clar',nt('A5')-k,70-3*k,40+12*(k%3)) for k in range(6)]; [add((369+10*k)/30,.25,'bassn',nt('D3')-k,64) for k in range(3)]
    # 5 the storm eats the bread: low strings, one mouthful (stop), the fish swells in three notes
    s=S(402,441,2.6); [add(s.t(0),1.25,'trem',x,60) for x in ('G2','Bb2','Eb3')]; roll(s.t(.2),420/30,24,78); [add(s.t(k*.42),.16,'tbone',n,82) for k,n in enumerate(('G2','Bb2','C#3','D3','F3','G3'))]; crash(427/30,'Ebx',82)
    s=S(446,483,2.4); [add(s.t(k*e),.2,'harp',n,58+k) for k,n in enumerate(('G4','B4','D5','E5','G5','B5'))]; [(add(f/30,l,'tuba',n,80),add(f/30,l,'bassn',nt(n)+12,78),pk(f/30,nt(n)+24,60,.4)) for f,n,l in ((456,'G2',.15),(462,'B2',.15),(470,'D3',.42))]
    # 6 the price list: harpsichord and bassoon count the coins, the scale unrolls and never ends; trumpet: he does not want one
    s=S(483,529,4); [add(s.t(k*.5),.18,'hpsi',n,66) for k,n in enumerate(('G5','D5','B4','D5','F5','C5','A4','C5'))]; [add(s.t(k),.22,'bassn',n,72) for k,n in enumerate(('G3','D3','F3','D3'))]
    for k in range(24): add((490+1.3*k)/30,.09,'xylo',nt('G6')-[0,2,4,5,7,9,10][k%7]-12*(k//7),50+(k%7==0)*12); k%4==0 and add((490+1.3*k)/30,.2,'glock',('G6','D7','B6')[k//4%3],42)
    crash(529/30,'D',78); [(add((553+5.5*k)/30,.15,'trump',n,70),add((553+5.5*k)/30,.15,'tbone',nt(n)-12,66)) for k,n in enumerate(('B4','C5','B4','C5'))]; add(576/30,.16,'tuba','C#2',74); add(541/30,.35,'horn','D4',62)
    # 7 the most famous ship: on tiptoe, then a choir; the needle: slow swell and the tune in full sail
    s=S(583,622,3); [(add(s.t(k),.2,'pizz',n,66),pk(s.t(k+2*e),nt(n)+12,42,.4),block(s.t(k+e),40)) for k,n in enumerate(('G3','B2','C#3'))]; pad(622/30,.95,'G',66,'choir'); pad(622/30,.95,'G',58); add(622/30,.9,'horn','D4',70); crash(638/30,'C',70); [add((638+4*k)/30,.16,'glock',n,52) for k,n in enumerate(('E6','G6','C7'))]
    s=S(655,724,4.2); lead(s.t(0),J(B2),s.q,86); line(s.t(0),J(B2),'horn',74,-1,s.q,84); line(s.t(0),J(B2),'str',74,0,s.q,40); oomp(s,0,['G','D'],64); jig(s,0,4,78); pad(s.t(0),1.9*s.q,'G',48,'choir'); pad(s.t(2),1.9*s.q,'D',48,'choir')
    # 8 the buffalo: a drone, two lazy notes; then the building song: three towers, three notes
    [add(733/30,.85,'organ',x,40) for x in ('G2','D3')]; line(735/30,[('G4',.7),('D4',.5),('C#4',.16),('D4',.34)],'bassn',70,0,.5,48)
    s=S(759,786,1.9); jig(s,0,1.8,78); lead(s.t(0),J(A1[:6]),s.q,82); oomp(s,0,['G'],62)
    for f,n in ((788,'G3'),(797,'B3'),(812,'D4')): tower(f/30,n,92,.4); cue(f/30,'tower'+n)
    [add((813+2*k)/30,.13,'str',n,60+3*k) for k,n in enumerate(('D4','E4','F#4','G4','A4','B4','C5'))]; crash(823/30,'G5',72); [add(823/30,.35,'horn',x,66) for x in ('G3','B3','D4')]
    # 9 Admiral of the Bottom: fanfare, plaque, bonk, one note too proud
    for f,n,l in ((838,'D4',.1),(842,'G4',.1),(845,'B4',.1),(849,'D5',.42)): add(f/30,l,'trump',n,78); add(f/30,l,'horn',nt(n)-12,72)
    crash(849/30,'G',84); add(868/30,.4,'tbone','C#3',82); add(868/30,.4,'trump','C#4',70); add(878/30,.12,'tbone','D3',64)
    # 10 guesses: pizzicato tiptoe; castle trumpet, fish hotel bell, the girl's own whistle; it thins out to a clock
    s=S(884,1005,8)
    for i in range(8): a=1 if i<6 else .7; add(s.t(i),.25,'pizz',('G3','D3','G3','E3','C3','G3','D3','D3')[i],70*a); add(s.t(i),.2,'bass',('G2','D2','G2','E2','C2','G2','D2','D2')[i],72*a); pk(s.t(i+2*e),('B5','D5','C#5','D5','E5','G5','F#5','A5')[i],38*a,.4,.3+.4*(i%2)); block(s.t(i+2*e),44,True)
    [add((901+3*k)/30,.12 if k<2 else .35,'trump',n,64) for k,n in enumerate(('G4','G4','D5'))]; [add((943+4*k)/30,.5,'glock',n,56) for k,n in enumerate(('G6','C#7','D7'))]
    line(968/30,J([('D6',1),('B5',1),('G5',1),('A5',1),('B5',1),('C6',1),('D6',3)]),'flute',72,0,s.q,44)
    # 11 "Down!": question up, answer straight down
    [add((1046+4*k)/30,.12,'clar',n,66) for k,n in enumerate(('D4','F4','G4','A4'))]; crash(1076/30,'G',78); [add((1078+2*k)/30,.10,'tbone',nt('G3')-k,74) for k in range(6)]
    # 12 calm morning: accordion alone, held strings, harp; the plug: half steps up, then nothing
    s=S(1095,1132,2.4); [add(s.t(0),2.2*s.q,'str',x,40) for x in ('G3','D4','B4')]; line(s.t(.1),J([('D5',3),('B4',2),('C5',1),('D5',2)]),'accord',64,0,s.q,58); [add(s.t(z),.7,'harp',x,46) for z,x in ((0,'G3'),(.66,'D4'),(1.33,'B4'),(2,'G4'))]
    for k,f in enumerate((1134,1138,1142,1146)): add(f/30,.13,'bassn',nt('D3')+k,76+2*k); add(f/30,.13,'trem',nt('D4')+k,56+4*k)
    [add((1177+k)/30,.07,'harp',nt('G4')+[0,2,4,5,7,9,11,12][k%8]+12*(k//8),60+2*k) for k in range(10)]
    # 13 DOWN GOES THE SHIP: the tune sinks. Same four bars a third lower and slower each time, fewer players each time; then the three towers alone on the bottom, and the buffalo's drone
    s=S(1186,1226,3); lead(s.t(0),J(A1[:8]),s.q,84); oomp(s,0,['G'],62); jig(s,0,2.8,72)
    s=S(1226,1258,2); line(s.t(0),J(A1[:6]),'accord',76,0,s.q*.98); line(s.t(0),J(A1[:6]),'bassn',68,-1,s.q); [add(s.t(k),.3,'tuba',n,70) for k,n in enumerate(('E2','C2'))]
    for f,n in ((1229,'E4'),(1236,'D4'),(1243,'C4'),(1250,'B3'),(1256,'A3'),(1262,'G3')): add(f/30,.3,'str',n,62); pk(f/30,n,60,.7)
    low3(1264/30,2.1,46); line(1282/30,[('G4',.8),('D4',.9)],'bassn',64,0,.5,48); [add((1320+7*k)/30,.10,'pizz',n,42) for k,n in enumerate(('G3','C#4','D4'))]
    # 14 "Your boat's a bit low!": the sulking trumpet; the whole harbour laughs; and one after the other forgets to play
    for f,n,l in ((1345,'D5',.16),(1350,'B4',.16),(1361,'C#5',.16),(1367,'D4',.4)): add(f/30,l,'mute',n,80); add(f/30,l,'bassn',nt(n)-24,80)
    s=S(1382,1454,4.6); lead(s.t(0),J(A1+A2[:3]),s.q,86); oomp(s,0,['G','C'],66); jig(s,0,3.4,82); [add(s.t(k*.5+e),s.q*.2,'tbone',('D3','E3')[k%2],66) for k in range(7)]; add(s.t(4),.25,'tuba','G1',56)
    # 15 it stopped sinking: the three notes arrive, one chord, quiet and sure: nobody hears it but us
    for f,n in ((1465,'G2'),(1468,'B2'),(1471,'D3')): add(f/30,1.0,'horn',n,62); add(f/30,1.0,'str',n,56)
    [pk((1476+3*k)/30,n,50,.8,.3+.1*k,.7) for k,n in enumerate(('G4','B4','D5','G5'))]; pad(1476/30,.75,'G5',44)
    # 16 the storm: strings gallop on G Bb C# (wrong on purpose), brass climbs; the hit; then the three towers are still there
    s=S(1502,1548,3.6); [add(s.t(k*e),.12,'trem',('G3','Bb3','C#4')[k%3],56+3*k,30+20*(k%3)) for k in range(11)]; [add(s.t(k*e),.12,'str',nt(('G3','Bb3','C#4')[k%3])-12,58+3*k) for k in range(11)]; [dum(s.t(k*.5),62+4*k) for k in range(7)]; [add(s.t(k*.6),.3,'tbone',n,66+4*k) for k,n in enumerate(('G2','Bb2','C#3','E3','G3','Bb3'))]; roll(s.t(1.5),1547/30,20,84)
    crash(1558/30,'Gmi',100); [add(1562/30,.75,'trem',x,56) for x in ('G3','Bb3','C#4')]; [add((1584+3*k)/30,.10,'str',nt('G5')-2*k,64-4*k) for k in range(5)]
    for f,n in ((1590,'G2'),(1594,'B2'),(1598,'D3')): add(f/30,.55,'horn',n,70); pk(f/30,nt(n)+12,56,.8)
    pk(1604/30,'G6',56,.5); add(1604/30,.3,'glock','G6',40)
    # 17 the proof: marimba, warm and steady; volcano sneezes; the stone climbs the scale from the bottom to the surface
    s=S(1614,1672,5); [add(s.t(k*.5),.3,'marim',n,56) for k,n in enumerate(('G3','D4','B3','D4','C4','E4','G3','E4','A3','D4'))]; jig(s,0,4.6,56,False); [pad(s.t(b),l*s.q,c,42) for b,l,c in ((0,2,'G'),(2,1.6,'C'))]; [add((1638+3*k)/30,.09,'clar',nt('A4')+2*k,56+5*k) for k in range(3)]; crash(1649/30,'C',84)
    s=S(1673,1735,5.4); jig(s,0,4.9,60,False); [add(s.t(k*.5),.3,'marim',n,56) for k,n in enumerate(('G3','D4','B3','D4'))]
    for k,n in enumerate(('G3','A3','B3','C4','D4','E4','F#4','G4','A4','B4','C5','D5')): t=(1692+2.4*k)/30; step(t,n,62+2*k,.3); add(t,.2,'horn',n if k<8 else nt(n)-12,56+2*k)
    crash(1720/30,'G',86); pad(1720/30,.45,'G',62)
    # 18 not a wreck: two sulking steps, a breath, and the island: everything opens
    add(1740/30,.2,'mute','D5',74); add(1748/30,.4,'mute','C#5',74); add(1748/30,.4,'bassn','A2',72); [add((1757+2*k)/30,.1,'harp',n,50+3*k) for k,n in enumerate(('D4','G4','A4','B4','D5','E5'))]
    s=S(1772,1809,2.4); crash(1772/30,'G',96); lead(s.t(0),J(B1[:7]),s.q,88); line(s.t(0),J(B1[:7]),'str',82,0,s.q,40); pad(s.t(0),2.1*s.q,'G',56,'choir'); oomp(s,0,['G'],66); jig(s,0,2.3,82)
    # 19 the lighthouse: every floor one tower note higher on the same chord, the fire is the high G
    for f,n in ((1809,'G3'),(1826,'B3'),(1838,'D4'),(1850,'G4')): tower(f/30,n,92,.5); add(f/30,.45,'trump',nt(n)+12,70); cue(f/30,'floor'+n)
    for a,b,L in ((1809,1826,('G3',)),(1826,1838,('G3','B3')),(1838,1850,('G3','B3','D4')),(1850,1868,('G3','B3','D4','G4'))): [add(a/30,(b-a)/30,'str',nt(x)+12,56) for x in L]; [pk((a+(b-a)*k/6)/30,nt(L[k%len(L)])+24,44,.3,.2+.1*k) for k in range(6)]
    crash(1870/30,'G',90); pad(1870/30,.85,'G',62,'choir'); [add((1870+2*k)/30,.7,'glock',n,52) for k,n in enumerate(('G6','B6','D7'))]; add(1870/30,.8,'horn','G4',74); add(1870/30,.8,'flute','G5',70)
    # 20 every night the ships come home: the tune as a slow night song in full strings, then only bell and accordion for the one that sank
    s=S(1896,1985,5); W1=[('D5',3),('B4',2),('G4',1),('A4',2),('B4',1),('C5',3),('D5',2),('G5',1)]; line(s.t(0),J(W1),'str',80,0,s.q,44); line(s.t(0),J(W1),'accord',66,0,s.q,70); line(s.t(0),J(W1),'horn',62,-1,s.q,84); [pad(s.t(b),l*s.q,c,46,'choir') for b,l,c in ((0,2,'G'),(2,1,'D'),(3,2,'C'))]; [add(s.t(k*e),.5,'harp',n,48) for k,n in enumerate(('G3','D4','G4','B4','G4','D4','D3','A3','F#4','C3','G3','E4','C4','G4','E4'))]; [add(s.t(b),.5*s.q,'tuba',n,64) for b,n in ((0,'G1'),(1,'D2'),(2,'D2'),(3,'C2'),(4,'C2'))]; [dum(s.t(b),56) for b in range(5)]
    low3(1987/30,.95,50); line(1991/30,[('D5',.55),('B4',.42)],'musicbox',72,0,.5,60); line(1991/30,[('D5',.55),('B4',.42)],'accord',52,0,.5); [add((2000+3*k)/30,.8,'glock',n,46) for k,n in enumerate(('G5','B5','D6','G6'))]
    # 21 and the buffalo has a towel: two bars of the jig run straight back into the splash
    s=S(2016,2046,2); lead(s.t(0),J(A2[-7:-1]),s.q,86); oomp(s,0,['C'],66); jig(s,0,2,80); add(2028/30,.18,'tuba','C#2',70); roll(2034/30,2046/30,24,74)
MUTE=[(82,87.6),(117,131.5),(193,198),(291,301),(441,445),(577,582),(757,758.6),(1005,1044),(1150,1176),(1455,1464),(1548,1557.6),(1606,1613.5),(1766,1771.6)]
RIDE=[(6,133,.8),(133,193,.6),(655,724,.6),(1005,1044,-1),(1095,1132,-1.2),(1264,1344,-1.2),(1382,1454,.9),(1502,1600,1.),(1772,1895,1.),(1896,1985,.6),(1987,2014,-1)]
if __name__=='__main__': film(); HER.extend([6,427,849,1558,1772]); finish(mute=MUTE,ride=RIDE)
