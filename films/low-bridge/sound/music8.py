"""music8.py: the music of film 8, "Lord Too Low" (original). A village-festival tune in D (D F G A C, the scale of Japanese work songs), about 120 beats a minute: shamisen, koto, bamboo flute, big drum, hand bell, wood clappers.
THE IDEA IS THE STORY: the tune falls six steps, D C A G F D, like water down the first slope, and must climb again. Every time somebody laughs, the climb is missing: it plops on the bottom (E flat, the wrong note, then D).
The climb comes back at the proof, D F G A C: it arrives one step UNDER the note it fell from, because the outlet lies six feet under the inlet. `python3 music8.py` writes work/music.wav alone."""
from score import *
from music5 import S,pk,dagu,block,mx,ks,hz,cue,CUE,_rn
import score,sys
P.update(shami=106,koto=107,shaku=77,blown=76)
CH.update({'Do':['D3','A3','D4'],'Co':['C3','G3','C4'],'Go':['G2','D3','G3'],'Fj':['F3','A3','C4'],'Dn':['D3','F3','A3'],'Bj':['Bb2','D3','F3'],'Eb':['Eb3','G3','Bb3']}); RT.update({'Do':'D2','Co':'C2','Go':'G1','Fj':'F1','Dn':'D2','Bj':'Bb1','Eb':'Eb2'})
FALL=('D6','C6','A5','G5','F5','D5'); RISE=('D5','F5','G5','A5','C6')
A1=[('D6',.5),('C6',.5),('A5',1),('G5',.5),('A5',.5),('G5',.5),('F5',.5),('D5',1),('F5',.5),('G5',.5),('A5',1),('-',1)]
A2=[('D6',.5),('C6',.5),('A5',1),('C6',.5),('A5',.5),('G5',.5),('F5',.5),('G5',.5),('F5',.5),('Eb5',.5),('D5',1.5),('-',1)]
B1=[('A5',1.5),('C6',.5),('D6',1),('C6',.5),('A5',.5),('G5',1.5),('A5',.5),('F5',1),('D5',1)]
def sham(t,n,v=80,l=.35,p=.42): add(t,l,'shami',n,v,int(p*127)); pk(t,n,v*.62,l+.25,p,.95)
def koto(t,n,v=66,l=.7,p=.62): add(t,l,'koto',n,v,int(p*127)); pk(t+.004,n,v*.35,l+.3,p,.5)
def taiko(t,v=80): dagu(t,v,58); add(t,.4,'taiko','D2',v*.8)
def kane(t,v=46,hi=True): add(t,.10,'agogo','A5' if hi else 'E5',v,82)
def lead(t,seq,q,v=84,o=0,fl=True,sh=True,st=False):
    """the tune: bamboo flute high, shamisen under it with a grace note from above on the long ones"""
    for n,d in seq:
        if n!='-':
            m=nt(n)+12*o; fl and add(t,d*q*.9,'flute',m,v-4,78); fl and d>=1 and (add(t-.05,.06,'flute',m+2,v-20,78),add(t,d*q*.8,'picc',m+12 if m<82 else m,v-34,70))
            if sh: sham(t,m-12,v,min(.5,d*q)); d>=1 and sham(t+d*q*.5,m-12,v*.6,.2)
            if st: add(t,d*q*.95,'str',m-12,v-16,44); add(t,d*q*.95,'vln',m,v-22,40)
        t+=d*q
def fest(s,b0,beats,v=80,bell=True):
    """DON - DON doko DON ka: big drum, rim, hand bell"""
    for i in range(int(round(beats*2))):
        x=s.t(b0+i*.5+(.06 if i%2 else 0)); k=i%8
        if k in (0,2,3,6): taiko(x,v+(8 if k==0 else -10 if k==3 else 0))
        else: block(x,v-18,k in (1,5))
        if bell: kane(x,v-32+(10 if i%2==0 else 0),i%2==0)
def comp(s,b0,cs,v=62,beats=2):
    for i,c in enumerate(cs):
        for k in range(beats):
            x=s.t(b0+i*beats+k); r=nt(RT[c])+(7 if k%2 else 0); add(x,s.q*.5,'bass',r,v+18); add(x,s.q*.35,'pizz',r+12,v+4); [koto(x+s.q*.5+.01*j,nt(y)+12,v-14,.3,.3+.2*j) for j,y in enumerate(CH[c])]
def crash(t,c='Do',v=92,cym=True):
    dagu(t,v+18,50); add(t,.6,'taiko','A1',v); add(t,.8,'timp',nt(RT[c])+(12 if nt(RT[c])<36 else 0),v-6); add(t,.5,'tuba',nt(RT[c])+(12 if nt(RT[c])<31 else 0),v-10); [add(t,.4,'tbone',nt(y),v-30) for y in CH[c]]; [sham(t+.006*j,nt(y),v-8,.6,.3+.15*j) for j,y in enumerate(CH[c])]; cym and drum(t,49,v-28)
def pad(t,l,c,v=44,ins='str',o=12): [add(t,l,ins,nt(y)+o,v,40+22*j) for j,y in enumerate(CH[c])]
def plopp(t,v=80):
    """the climb is missing: E flat, then D on the bottom"""
    add(t,.16,'tbone','Eb3',v); add(t+.17,.3,'tbone','D3',v-4); add(t+.17,.3,'tuba','D2',v-6); sham(t,'Eb4',v-8,.2); sham(t+.17,'D4',v-8,.3)
def run(f0,ns,df,ins=koto,v=64,o=0,dv=0,**k): [ins((f0+df*i)/30,nt(n)+12*o,v+dv*i,**k) for i,n in enumerate(ns)]
def film():
    # 1 hook: slam, the tune tumbles; bucket on the head = stop; again, and it ends too low
    s=S(6,62,4); crash(.2,'Do',98); lead(s.t(0),A1[:7],s.q,92); comp(s,0,['Do','Go'],70); fest(s,0,3.6,88); 
    s=S(78,124,3.1); lead(s.t(0),A1[7:11],s.q,88); comp(s,0,['Fj'],66); fest(s,0,2,82); plopp(105/30,86); taiko(111/30,84); pk(118/30,'D3',60,.8)
    # 2 laughing: trombones and shamisen giggle; he throws the water up: harp up, nothing, splash
    s=S(126,186,4); lead(s.t(0),A2[:10],s.q,84); comp(s,0,['Do','Go'],62); fest(s,0,3.8,78); [add(s.t(k*.5+.25),s.q*.2,'tbone',('A2','Bb2')[k%2],66,96) for k in range(7)]
    run(192,('D4','F4','G4','A4','C5','D5','F5','G5','A5','C6','D6'),1,koto,56,0,2); crash(216/30,'Go',74); run(219,('A5','G5','D5'),3,koto,54)
    # 3 "Did you tell the water?": the flute asks, one low answer
    [add(f/30,l,'shaku',n,80,54) for f,n,l in ((230,'A4',.12),(236,'A4',.12),(241,'C5',.2),(252,'D5',.4))]; [add(f/30,l,'bassn',n,74) for f,n,l in ((230,'D3',.12),(241,'G2',.2),(252,'D3',.35))]; plopp(260/30,60)
    # 4 river down there: the six steps fall and fall; village up here: a ladder
    run(284,FALL,4.4,koto,72); run(284,FALL,4.4,sham,58,-1); run(310,FALL,2.6,koto,52,-1); pad(312/30,.8,'Do',50); add(312/30,.8,'shaku','D4',66); [add((338+5*k)/30,.3,'marim',n,62+2*k) for k,n in enumerate(('D4','F4','G4','A4','C5','D5','F5'))]; run(338,('D4','F4','G4','A4','C5','D5','F5'),5,sham,60); crash(373/30,'Fj',70,False)
    # 5 rice: wide and golden; 6 dust: two dry sticks, a wheezing flute, POOF
    s=S(386,434,3.3); lead(s.t(0),B1[:5],s.q,84,st=True); pad(s.t(0),1.9*s.q,'Do',50,'choir'); pad(s.t(2),1.3*s.q,'Fj',50,'choir'); comp(s,0,['Do'],60); fest(s,0,3,66)
    [block(f/30,54-2*k,k%2==0) for k,f in enumerate((438,444,447,453,459))]; add(441/30,.5,'blown','A4',60); add(463/30,.2,'tuba','D2',84); crash(463/30,'Go',66,False); add(471/30,.3,'bassn','Eb3',62)
    # 7 experts: stiff steps; everything points up; one stone, one note higher (each a fourth); it falls down
    s=S(485,512,1.8); [add(s.t(k*.5),.18,'bassn',n,74) for k,n in enumerate(('D3','A2','D3','A2'))]; [add(s.t(k*.5+.25),.12,'oboe',n,64) for k,n in enumerate(('F4','G4','F4'))]
    run(508,('D4','G4','C5','F5','A5','D6'),3,koto,66,0,3); pad(527/30,.4,'Fj',62,'choir')
    [(sham((534+5*k)/30,n,62+3*k),block((534+5*k)/30,58,k%2==0),add((534+5*k)/30,.18,'marim',n,58+3*k)) for k,n in enumerate(('D4','E4','F4','G4','A4','Bb4','C5','C#5','D5'))]; add(566/30,.4,'trem','Eb5',56)
    run(585,('D6','C6','Bb5','A5','G5','F5','Eb5','D5','C5','A4','F4','D4'),1.7,sham,82,-1,-2); crash(605/30,'Eb',84); add(609/30,.25,'mute','Eb4',66)
    # 8 the little minister builds: the tune gets its drums, stone by stone; and it stops short
    s=S(616,674,4); lead(s.t(0),A1[:7],s.q,88); comp(s,0,['Do','Go'],66); fest(s,0,3.8,86); line(s.t(0),A1[:7],'horn',64,-1,s.q,84); crash(674/30,'Do',84); run(678,('D5','F5','G5'),3,koto,66); plopp(691/30,82)
    # 9 the buffalo: a drone, two lazy notes
    dagu(719/30,104,48); add(720/30,1.0,'organ','D2',44); add(720/30,1.0,'organ','A2',40); line(722/30,[('G4',.6),('D4',.4),('Eb4',.16),('D4',.4)],'bassn',72,0,.5,48); [add((740+4*k)/30,.1,'pizz',n,54) for k,n in enumerate(('A4','A4','D4'))]
    # 10 stone pipes: at a run; 11 pine needle soup: a witches' kettle; one taste
    s=S(758,808,3.6); lead(s.t(0),A1[:5]+[('C6',.6)],s.q,88); comp(s,0,['Do','Fj'][:2],66); fest(s,0,3.4,88); [add(s.t(k*.25),.08,'xylo',nt('D5')+[0,3,5,7,10,12][k%6],46) for k in range(13)]
    [add(810/30,1.1,'trem',x,50) for x in ('D3','Eb3','A3')]; [koto((811+5*k)/30,n,56) for k,n in enumerate(('D4','Eb4','G4','A4','Bb4','A4','G4'))]; add(818/30,.5,'shaku','Eb5',62); crash(839/30,'Eb',62,False); [pk((846+3*k)/30,n,56,.5) for k,n in enumerate(('A5','D6'))]
    # 12 Lord Too Low: a lordly fanfare, the sign, BONK
    for f,n,l in ((856,'D4',.1),(860,'G4',.1),(864,'A4',.1),(868,'D5',.45)): add(f/30,l,'trump',n,76); add(f/30,l,'horn',nt(n)-12,72); sham(f/30,n,74)
    crash(868/30,'Do',78); [taiko((879+2*k)/30,58+5*k) for k in range(4)]; crash(889/30,'Go',90); plopp(897/30,78)
    # 13 guesses: tiptoe; a bubble bath; a slide; the girl hums the WHOLE tune, down and up: she knows
    s=S(906,1016,7)
    for i in range(7): add(s.t(i),.25,'pizz',('D3','A2','D3','G2','D3','F3','A2')[i],68); add(s.t(i),.2,'bass',('D2','A1','D2','G1','D2','F2','A1')[i],70); block(s.t(i+.5),44,i%2==0); sham(s.t(i+.5),('A4','G4','F4','G4','A4','C5','A4')[i],38,.2,.3+.4*(i%2))
    [add((921+3*k)/30,.4,'cel',n,56) for k,n in enumerate(('D6','F6','A6'))]; [add((950+1.6*k)/30,.10,'flute',nt('D6')-k,66) for k in range(12)]
    [add((972+3.6*k)/30,.14 if k<10 else .5,'whistle',n,70) for k,n in enumerate(FALL+RISE)]; [block(f/30,46-4*k) for k,f in enumerate((1022,1031,1040))]
    # 14 "Will it take the stairs?": step, step, step, down the stairs with everybody
    [(add((1050+4*k)/30,.14,'clar',n,72),add((1050+4*k)/30,.14,'pizz',nt(n)-12,66)) for k,n in enumerate(('D4','F4','G4','A4'))]; [add((1067+2*k)/30,.10,'tbone',nt('A3')-k,72) for k in range(7)]; 
    # 15 the hot morning: one flute; the gate: half steps; the water is in: down the slope at a run
    add(1084/30,.9,'shaku','D5',72,50); add(1111/30,.4,'shaku','A4',66,50); [koto((1086+12*k)/30,n,54,1.) for k,n in enumerate(('D3','A3','D4'))]; pad(1084/30,1.2,'Do',38)
    [(add((1126+4*k)/30,.13,'bassn',nt('D3')+k,76+2*k),add((1126+4*k)/30,.13,'trem',nt('D4')+k,58+4*k)) for k in range(4)]; crash(1156/30,'Do',96); run(1160,FALL+FALL,2.2,koto,76); [taiko((1160+7*k)/30,72) for k in range(4)]
    s=S(1187,1219,2.6); [(koto(s.t(k*.25),n,78-2*k),sham(s.t(k*.25),nt(n)-12,72-2*k)) for k,n in enumerate(('D6','C6','A5','G5','F5','D5','C5','A4','G4','F4'))]; fest(s,0,2.4,76,False)
    [pk(f/30,n,58-7*k,1.) for k,(f,n) in enumerate(((1222,'D4'),(1232,'C4'),(1243,'A3'),(1255,'F3')))]; add(1274/30,.5,'pizz','D2',52); add(1280/30,.3,'pizz','Eb3',40)
    # 16 "Your bridge drank it!"; the whole valley laughs; one after another drops out while we climb the pipes
    [add(f/30,l,'mute',n,80) for f,n,l in ((1288,'D5',.16),(1293,'D5',.16),(1305,'C5',.2),(1318,'Eb5',.12),(1322,'D5',.2))]; [add(f/30,.2,'bassn',n,76) for f,n in ((1288,'D3'),(1305,'A2'),(1318,'D3'))]
    s=S(1328,1390,4.2); crash(1328/30,'Do',84); lead(s.t(0),A2[:11],s.q,86); comp(s,0,['Do','Go'],64); fest(s,0,4,82); [add(s.t(k*.5+.25),s.q*.2,'tbone',('A2','Bb2')[k%2],66) for k in range(8)]
    [sham((1390+7*k)/30,n,58-5*k) for k,n in enumerate(('D4','A3','D4','A3'))]; add(1396/30,.8,'str','D4',40)
    # 17 the dust gets wet: the missing climb, one drop, one note, and it arrives
    for k,(f,n) in enumerate(zip((1425,1434,1443,1451,1468),RISE)): add(f/30,.7,'glock',n,54+3*k); koto(f/30,n,62+3*k,.9); add(f/30,.6 if k<4 else 1.,'shaku',nt(n)-12,60+4*k,56); pad(f/30,.35 if k<4 else .7,('Do','Fj','Go','Dn','Co')[k],42+4*k)
    crash(1468/30,'Co',62,False)
    # 18 it's a teapot: warm marimba; the pot falls, the spout climbs, both hands of the same tune
    s=S(1487,1597,7.2); [add(s.t(k*.5),.3,'marim',n,58) for k,n in enumerate(('D3','A3','D4','A3','F3','C4','F4','C4','G3','D4','C4','G3','D3','A3'))]; [add(s.t(k),.3,'bass',n,68) for k,n in enumerate(('D2','A1','F2','C2','G1','C2','D2'))]; [block(s.t(k+.5),42,k%2==0) for k in range(7)]
    run(1510,FALL,3.4,koto,68); run(1541,RISE,5.4,koto,70); [add((1541+5.4*k)/30,.3,'flute',n,68+2*k) for k,n in enumerate(RISE)]; [add((1571+4*k)/30,.35,'glock',n,52) for k,n in enumerate(('C6','G6','C7'))]; run(1584,('A5','D6'),4,sham,60,-1)
    # 19 his pot is a stream: the same tune in stone: horns fall, the valley, strings climb; six feet: two notes, one step apart
    s=S(1600,1706,7); crash(1600/30,'Do',82); fest(s,0,6.6,72); comp(s,0,['Do','Go','Fj'],60); [(add(s.t(k*.5),s.q*.48,'horn',nt(n)-12,74),add(s.t(k*.5),s.q*.48,'str',n,66),koto(s.t(k*.5),n,66)) for k,n in enumerate(FALL)]
    [(add(s.t(3+k*.5),s.q*.48,'str',n,68+3*k),add(s.t(3+k*.5),s.q*.48,'vln',n,60+3*k),add(s.t(3+k*.5),s.q*.48,'horn',nt(n)-12,70+3*k),koto(s.t(3+k*.5),n,66+2*k)) for k,n in enumerate(RISE[:4])]; crash(1668/30,'Co',78); pad(1668/30,1.0,'Co',56,'choir'); add(1668/30,1.,'str','C6',74); [(sham(f/30,n,80),add(f/30,.3,'glock',n,54)) for f,n in ((1676,'D6'),(1688,'C6'))]
    # 20 mud: it sticks on E flat; two plugs; a breath; the bridge spits
    [(add(f/30,.2,'bassn',n,76),add(f/30,.18,'tuba',nt(n)-12,70)) for f,n in ((1713,'D3'),(1724,'Eb3'),(1731,'Eb3'),(1736,'Eb3'))]; [(add((1750+3.4*k)/30,.10,'trem',nt('D4')+k,60+5*k),taiko((1750+3.4*k)/30,56+6*k)) for k in range(4)]; sham(1762/30,'D5',86); sham(1768/30,'G5',90)
    s=S(1786,1824,2.6); crash(1786/30,'Do',100); lead(s.t(0),A1[:6],s.q,94,st=True); fest(s,0,2.5,94); comp(s,0,['Do'],72); pad(s.t(0),2.3*s.q,'Do',62,'choir'); line(s.t(0),A1[:6],'trump',74,-1,s.q,84)
    # 21 a hundred and seventy years later: evening, the tune slow and whole
    s=S(1824,1912,6); line(s.t(0),B1[:8],'str',78,0,s.q,44); line(s.t(0),B1[:8],'shaku',72,-1,s.q,72); [pad(s.t(b),1.9*s.q,c,46,'choir') for b,c in ((0,'Do'),(2,'Go'),(4,'Fj'))]; [koto(s.t(k*.5),n,54,.8) for k,n in enumerate(('D3','A3','D4','A3','G3','D4','G4','D4','F3','C4','F4','A4'))]; [add(s.t(b),.5,'bass',n,66) for b,n in ((0,'D2'),(2,'G1'),(4,'F1'))]; [taiko(s.t(b),58) for b in range(6)]
    # 22 and up again: festival, crouch, launch, drum roll straight into frame 0
    s=S(1912,1983,4.8); lead(s.t(0),A1[:5],s.q,90); comp(s,0,['Do'],68); fest(s,0,3,86); crash(1957/30,'Co',80); [(koto((1959+2*k)/30,n,66+2*k),sham((1959+2*k)/30,nt(n)-12,62+2*k)) for k,n in enumerate(('D5','F5','G5','A5','C6','D6','F6','G6','A6','C7'))]; roll(1960/30,1983/30,26,78)
MUTE=[(63.2,76.5),(206,215),(465,470),(579,583.5),(1005,1021),(1143,1155),(1258,1273),(1770,1785.5)]
RIDE=[(6,124,.7),(125,190,.6),(616,690,.6),(758,808,.6),(1022,1046,-1),(1084,1124,-1),(1221,1286,-1.3),(1328,1390,.8),(1598,1706,.8),(1786,1824,1.),(1824,1912,.6),(1912,1983,.6)]
if __name__=='__main__': film(); HER.extend([6,605,1156,1786]); finish(mute=MUTE,ride=RIDE)
