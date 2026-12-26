"""music_my.py: music of the Burmese "two boats" film. Same idea and players as music6.py (D hijaz, goblet drum, lute, oboe, reed flute): stones in = the scale walks down, stones out = it walks up, the stone floats on the top note. New: all places hang on the Burmese voice (line_my.py)."""
from score import *
from music5 import S,pk,dagu,block
from music6 import UP,DN,A1,A2,B1,B2,dum,tek,riq,zill,groove,lead,comp,crash,pad,fat,light
from line_my import *
def cut(q,beats):
    o=[];b=0
    for n,d in q:
        if b>=beats-.01: break
        o.append((n,min(d,beats-b))); b+=d
    return o
def sec(a,b,beat=15.2): return S(a,b,max(1,round((b-a)/beat)))
ch=lambda z,*c: (list(c)*8)[:max(1,int(z.n//2))]
F=lambda f:f/30
def tune(a,b,q,cs=('D','Ebm','D','Gm'),v=86,g=84,o=0,wide=False,beat=15.2):
    z=sec(a,b,beat); q=cut(q,z.n); lead(z.t(0),q,z.q,v,o); comp(z,0,ch(z,*cs),66); groove(z,0,z.n,g)
    if wide: line(z.t(0),q,'str',80,o,z.q,40); line(z.t(0),q,'horn',70,o-1,z.q,84); [pad(z.t(2*i),1.95*z.q,c,50,'choir') for i,c in enumerate(ch(z,*cs))]
    return z
def film():
    # 0 he falls: the scale runs down; splash = first beat; tune at once; the stones pull it down
    for k,n in enumerate(['D6','C6','Bb5','A5','G5','F#5','Eb5']): pk(F(1+1.6*k),n,78+2*k,.4,.3+.06*k,.7); add(F(1+1.6*k),.1,'flute',n,70)
    crash(F(HIT),'D',100); z=tune(HIT+9,s(1)-3,A1+A2,v=92,g=88); m=max(1,int((s(1)-34)/6.5)); [fat(F(28+6.5*k),DN[4+min(9,k)],70,.2) for k in range(m)]
    # 1 nearly under water: slow, low, then the river comes in; 2 waddle and laughing trombones
    z=sec(s(1),DIP-2,13); [(add(z.t(k),z.q*.8,'bassn',n,80),add(z.t(k),z.q*.8,'tuba',nt(n)-12,70)) for k,n in enumerate(('F#3','Eb3','D3','C3','Bb2')[:z.n])]; add(F(s(1)),F(DIP-s(1)),'trem','D4',50); crash(F(DIP),'Ebm',92); pad(F(DIP),F(s(2)-6-DIP),'Ebm',60,'trem')
    z=tune(s(2)-1,WR-4,A1,v=86,g=82,beat=13); [add(z.t(k*.5+.25),z.q*.2,'tbone',('F#3','G3')[k%2],68,96) for k in range(int(z.n*2))]
    for f,n,m_,l in ((WR,'A4','F#3',.24),(WR+8,'G#4','F3',.3),(WR+18,'F#4','D3',.45)): add(F(f),l,'mute',n,84); add(F(f),l,'bassn',m_,86); add(F(f),l*.8,'tuba',nt(m_)-12,68)
    # 3 the king: pomp; 4 ten steps up, the tip rings, it falls
    z=sec(s(3)-1,s(4)-6,13.5); pom=cut([('D4',.75),('D4',.25),('F#4',.5),('A4',.5),('Bb4',.5),('A4',.5),('F#4',1),('G4',.5),('A4',.5)],z.n); line(z.t(0),pom,'trump',78,0,z.q,50); line(z.t(0),pom,'horn',74,-1,z.q,76); comp(z,0,ch(z,'D','Ebm'),62); groove(z,0,z.n,70,False); light(F(NE+8),'D6',70)
    for k,f in enumerate(POP): light(F(f+5),UP[k],62+3*k,.2); k%2==0 and dum(F(f+5),62+3*k)
    add(F(TOP+9),.9,'glock','D7',62); pk(F(TOP+9),'D6',92,1.4,.5,.8); pad(F(TOP+9),F(FALL-TOP-12),'D',62); pad(F(TOP+9),F(FALL-TOP-12),'D',52,'choir'); add(F(TOP+9),F(FALL-TOP-14),'trump','D5',74)
    for k in range(9): f=FALL+(BANG-FALL)*(k/9)**.6; pk(F(f),DN[min(14,k+1)],70+2*k,.3,.6-.03*k); 
    crash(F(BANG),'D5',100); z=sec(BANG+10,s(5)-2,15); [fat(z.t(k),n,74,.4) for k,n in enumerate(('D3','Eb3','D3')[:z.n])]
    # 5 the strongest men climb by half steps and fall back; 6 lullaby for a buffalo
    z=sec(s(5),LIFT-2,13); groove(z,0,z.n,72,False); [fat(z.t(k),n,70,.3) for k,n in enumerate(('D3','F#3','Eb3')[:z.n])]; n=max(4,int((FAIL-LIFT)/7)); [(add(F(LIFT+7*k),.2,'tuba',nt('D2')+k,70+3*k),add(F(LIFT+7*k),.2,'trem',nt('D4')+k,52+4*k)) for k in range(n)]; roll(F(LIFT+6),F(FAIL),20,64); crash(F(FAIL),'D5',88); add(F(FAIL+8),.4,'bassn','G#2',80); add(F(FAIL+19),.4,'bassn','A2',72)
    a,b=s(6)-2,s(7)-6; z=S(a,b,4); line(z.t(0),[('A5',.75),('F#5',.25),('G5',.5),('Eb5',.5),('D5',1),('F#5',.5),('D5',.5)],'flute',72,0,z.q,48); [add(z.t(k*.5),z.q*.45,'harp',x,50) for k,x in enumerate(('D4','A4','F#4','A4','D4','G4','D4','A4'))]; [pk(z.t(.25+k),('F#5','G5','Eb5','D5')[k],40,.6,.7) for k in range(4)]
    # 7 tiptoe: no, no, no; one blow
    z=sec(s(7)-2,NO-2,12); [(add(z.t(k),.2,'pizz',n,68),block(z.t(k+.5),48)) for k,n in enumerate(('D3','F#3','G#3','A3')[:z.n])]; [add(F(NO+2+5*k),.12,'clar',n,74) for k,n in enumerate(('G5','F#5','G5'))]; pk(F(NO+20),'G#4',52,.4); pk(F(DG-6),'A4',60,.4)
    crash(F(DIG),'D',98); z=tune(DIG+8,pc(8,1)-7,A2+A1,v=86,g=88); [fat(F(DIG+11+9*k),('D4','C4','Bb3','A3','G3','F#3','Eb3')[k%7],74,.2) for k in range(max(1,int((pc(8,1)-21-DIG)/9)))]; add(F(pc(8,1)-4),.25,'trem','Eb4',56)
    # 8 the river: the wide tune; 9 up over the bridge
    crash(F(IN),'D',104); tune(IN+1,s(10)-6,B1+B2+A1,('D','Gm','Cm','D'),90,86,wide=True,beat=16)
    # 10 the proof: two steps down for every stone; 11 lowest D, then under
    z=sec(s(10),s(11)-4,14.5); groove(z,0,z.n,64,False); [add(z.t(k*.5),.35,'marim',n,58) for k,n in enumerate((('D4','A4','F#4','A4','D4','Bb4','G4','Bb4')*2)[:int(z.n*2)])]; [pad(z.t(2*i),1.95*z.q,c,46) for i,c in enumerate(ch(z,'D','Gm'))]; light(F(pc(10,1)-4),'D6',72); light(F(pc(10,2)),'F#6',78); add(F(pc(10,2)),.5,'glock','D7',50)
    a,b=s(11)+4,FIT-2; [fat(F(a+(b-a)*k/6),DN[5+k],80,.25) for k in range(6)]; crash(F(FIT-1),'D5',92); z=sec(FIT+8,s(12)-5,17); [add(z.t(0),z.n*z.q,'str',x,46) for x in ('D3','A3','D4')]; line(z.t(0),cut([('A5',1),('Bb5',.25),('A5',.25),('G5',.5),('F#5',1),('Eb5',.5),('D5',.5)],z.n),'flute',76,0,z.q,60); [add(z.t(k*.5),.6,'harp',x,50) for k,x in enumerate(('D4','A4','D5','A4','G4','F#4','Eb4','D4')[:int(z.n*2)])]
    # 12 THE TRICK: every stone out = one step up over a heartbeat
    x=s(12)-2
    while x<s(13)-6: dum(F(x),56+(x-s(12))*.25); tek(F(x)+.16,36+(x-s(12))*.2,True); riq(F(x)+.24,34); x+=13
    for k,f in enumerate(H): light(F(f),UP[7+k],80+3*k); light(F(f+6),UP[8+k],66,.2); pad(F(f),F(12),('D5','Ebm','D','Gm')[k],46+3*k); add(F(f),.3,'horn',nt(UP[7+k])-12,62)
    # 13 polka of laughter, stops dead; 14 a glissando of the whole scale lifts the buffalo
    z=tune(s(13)-2,e(13)+3,A1+A2,v=88,g=86,beat=13); line(z.t(0),cut(A1,z.n),'xylo',72,1,z.q,84); [add(z.t(k*.5+.25),z.q*.2,'tbone',('F#3','G3')[k%2],70) for k in range(int(z.n*2))]
    [add(F(s(14)-3),F(12),'trem',x,48) for x in ('D3','A3')]
    for k,n in enumerate(['D3','Eb3','F#3','G3','A3','Bb3','C4','D4','Eb4','F#4','G4','A4','C5','D5']): t=F(RISE+2*k); add(t,.16,'str',n,68+2*k); add(t,.16,'horn',n,56+2*k); pk(t,nt(n)+12,58+2*k,.5,.3+.03*k)
    crash(F(RISE),'D5',90); crash(F(RISE+28),'D',84); z=sec(RISE+30,s(15)-2,14); lead(z.t(0),cut(B1,z.n),z.q,84); groove(z,0,z.n,76); pad(z.t(0),z.n*z.q,'D',52,'choir')
    # 15 lighter = higher; 16 the ground lets go, one held breath, home
    z=sec(s(15),s(16)-2,13.5); groove(z,0,z.n,70); [add(z.t(k*.5),.3,'marim',UP[k%15],58+2*k) for k in range(int(z.n*2))]; [light(z.t(k),UP[5+k],74+3*k) for k in range(z.n)]; [pad(z.t(k),z.q,('D','Gm','Cm','A7','D','Gm')[k%6],46+3*k) for k in range(z.n)]
    a,b=s(16)-2,GO-3; [add(F(a),F(b-a),'trem',x,50+4*i) for i,x in enumerate(('A3','C#4','G4'))]; roll(F(a),F(b),28,80); [add(F(a+(b-a)*k/6),F(b-a)/6,'horn',nt('A3')+k,62+4*k) for k in range(6)]
    crash(F(GO),'D',104); light(F(GO),'D6',94,.9); tune(GO+8,s(17)-3,B1+B2,('D','Gm'),90,84,wide=True,beat=15.5)
    # 17 three jaws; then the whole tune, wide open, on the river
    for k,n in enumerate(('A3','F#3','D3')): add(F(s(17)+3+5*k),.25,'pizz',n,80); pk(F(s(17)+3+5*k),n,70,.6,.4)
    z=sec(s(17)+20,RV-3,12); [(add(z.t(k),z.q*.6,'tuba',nt('D2')+k,74),block(z.t(k+.5),50)) for k in range(z.n)]
    crash(F(RV),'D',98); tune(RV+1,s(18)-5,A2+B1,('D','Gm','D'),92,88,wide=True,beat=15.5)
    # 18 the old book: harp, reed flute, one slow drum
    z=sec(s(18)-1,s(19)-8,18); q=cut([('A5',1),('Bb5',.25),('A5',.25),('G5',.5),('F#5',1),('G5',.5),('Eb5',.5),('D5',1.5),('F#5',.5),('A5',1),('G5',.5),('F#5',.5),('D5',2)],z.n); line(z.t(0),q,'flute',78,0,z.q,60); line(z.t(0),q,'str',70,-1,z.q,44); [add(z.t(k*.5),.7,'harp',('D4','A4','F#4','A4','G4','D4','Eb4','C4')[k%8],56) for k in range(int(z.n*2))]; [dum(z.t(k),58) for k in range(z.n)]; [tek(z.t(k+.5),38,True) for k in range(z.n)]; [pad(z.t(2*i),1.95*z.q,c,46,'choir') for i,c in enumerate(ch(z,'D','Gm','Ebm','D'))]
    # 19 clever: bright; lazy: lullaby on a clarinet; 20 and you? the cell, one last time, up to the top
    crash(F(s(19)-3),'D',84); tune(s(19),JMP-5,A1+A2,v=86,g=80,beat=14); crash(F(LAND),'D5',84); z=sec(LAND+3,s(20)-3,15); line(z.t(0),cut([('A4',.75),('F#4',.25),('G4',.5),('Eb4',.5),('D4',1),('F#4',.5),('D4',.5)],z.n),'clar',80,0,z.q,56); [add(z.t(k),.3,'pizz',('D3','A2','G2','A2')[k%4],70) for k in range(z.n)]; [tek(z.t(k+.5),42,True) for k in range(z.n)]
    [pk(F(s(20)+4*k),n,70+3*k,.4,.35+.05*k,.7) for k,n in enumerate(('D5','F#5','A5'))]; a,b=e(20)-2,NF_-14; m=8; [(light(F(a+(b-a)*k/m),UP[6+k],72+3*k,.2),dum(F(a+(b-a)*k/m),60+3*k)) for k in range(m)]; crash(F(b),'D',98); pad(F(b),.42,'D',66); light(F(b),'D6',92,.4)
MUTE=[(HIT-3,HIT-.5),(e(2)+4,s(3)-2),(DIG-6,DIG-1),(e(13)+4,s(14)-4),(GO-3,GO-.5)]
RIDE=[(HIT,s(1),.5),(s(6),s(7),-.6),(IN,s(10)-6,.8),(s(10),s(11),-.5),(RISE,s(15),.6),(GO,s(17),1.),(RV,s(18)-4,1.),(s(18),s(19)-6,-.4),(e(20),NF_,.6)]
if __name__=='__main__': film(); finish(mute=MUTE,ride=RIDE)
