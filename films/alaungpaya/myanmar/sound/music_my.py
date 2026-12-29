"""music_my.py: music of the film "The headman who became king" (original).
Idea: one tune of six notes that stands up and does not sit down again. First it is a village tune on pattala and flute, over cicada-thin strings. When Ava falls it lies down in minor. On "I will not give up" one horn alone starts it again; with every village one more player joins; at the coronation the whole band has it. The officers laugh in a waltz that limps. Then it rides, sails, storms, and at the very end one small pattala plays it once more, beside the buffalo; the last note stays open.
"""
from music_tools import *
KT=[('D4',.5),('F#4',.5),('A4',1),('B4',.5),('A4',.5),('F#4',.5),('A4',.5)]          # the headman: stands up, looks round, stays standing
KU=[('D5',.5),('E5',.5),('F#5',.75),('E5',.25),('D5',.5),('B4',.5),('A4',1)]
KM=[('B3',.5),('D4',.5),('F#4',1),('E4',.5),('D4',.5),('B3',1)]                        # the same, lying down
WR=[('B4',.5),('B4',.25),('B4',.25),('D5',.5),('F#5',.5),('E5',.5),('D5',.25),('E5',.25),('B4',1)]
LF=[('F#5',.5),('D5',.25),('D5',.25),('E5',.5),('B4',.25),('B4',.25),('A5',.5),('F#5',.5)]
harp=lambda z,ns=('D4','A4','F#4','B4'),v=58: [add(z.t(k*.5),.4,'harp',ns[k%4],v) for k in range(int(z.n*2))]
bell=lambda f,n,v=74,d=.5: light(F(f),n,v,d)
def snare(z,v=60): [(tek(z.t(k),v),tek(z.t(k+.5),v-18),tek(z.t(k+.75),v-22)) for k in range(z.n)]
def climb(a,b,v0=60,ins=('horn','str'),lo=0):
    """steps up, each louder, a drum on each"""
    n=max(3,round((b-a)/7)); [([add(F(a+(b-a)*k/n),(b-a)/n/30*.95,i,U5[min(13,lo+k)],v0+int(34*k/n)) for i in ins],dagu(F(a+(b-a)*k/n),58+int(34*k/n),50)) for k in range(n)]
def film():
    # 0 a toy village: pattala and flute, one gong when he comes into the picture; 1 the wave: everybody
    dagu(F(1),86,50); bell(2,'D6',62,.3); z=sec(2,WAVE-8,13); q=cut(KT+KU,z.n); line(z.t(0),q,'marim',92,0,z.q,50); line(z.t(0),q,'flute',74,1,z.q,60); [(add(z.t(k),.25,'pizz',('D3','A3')[k%2],78),tek(z.t(k+.5),48)) for k in range(z.n)]; add(F(0),F(WAVE-6),'str','A4',48)
    fat(F(pc(0,2)),'D3',90,.35); add(F(pc(0,2)),1.2,'choir','D4',58); climb(WAVE-26,WAVE-3,66,('horn','tbone'),1)
    crash(F(WAVE+2),'D',110); z=tune(WAVE+4,J2+2,KU+KT,('D','G','A','D'),98,96,wide=True,beat=12)
    # 2-3 three gongs for three letters, then he stands: the tune with crossed arms; the bow
    z=sec(J2+4,NAME[0]-3,8); [add(z.t(k*.5),.2,'pizz',D5[k%14],72) for k in range(z.n*2)]; add(F(J2+4),F(NAME[0]-J2-2),'trem','A4',56)
    [(fat(F(f+5),n,92+4*k,.3),bell(f+6,m,82,.4)) for k,(f,n,m) in enumerate(zip(NAME,('D4','A4','D5'),('A5','D6','F#6')))]; add(F(NAME[2]+8),F(s(3)-NAME[2]-10),'choir','D4',56)
    z=sec(s(3)-2,BOW-3,12); z.n>0 and (line(z.t(0),cut(KT,z.n),'horn',84,0,z.q,60),[add(z.t(k),.22,'pizz',('D3','A3')[k%2],78) for k in range(z.n)]); [fat(F(BOW+4*j),n,82,.2) for j,n in enumerate(('A4','F#4','D4'))]
    # 4 he is measured: a small, very serious waltz step; the bar drops; the sun: a mute trumpet melts
    z=sec(s(4)-8,BAR-3,11); [(add(z.t(k),.22,'pizz',('D3','A3','F#3','A3')[k%4],80),tek(z.t(k+.5),46)) for k in range(z.n)]; line(z.t(0),cut([('F#4',.5),('G4',.5),('A4',.5),('B4',.5)],z.n),'bassn',84,0,z.q,56); [add(F(BAR-8+2*j),.12,'marim',D5[2+j],82) for j in range(4)]; fat(F(BAR),'D4',86,.2); bell(BAR+3,'F#6',74,.3)
    z=sec(BAR+6,WIPE-2,11); z.n>0 and line(z.t(0),cut(KT,z.n),'marim',86,0,z.q,54); [add(F(WIPE+2+5*j),.5,'mute',n,78-3*j) for j,n in enumerate(('B4','A4','G#4'))]; crash(F(PROUD),'D',82); z=sec(PROUD+2,PLATE-6,12); z.n>0 and line(z.t(0),cut(KU,z.n),'horn',86,0,z.q,60)
    # 5 the year drops, minor; drums of Pegu, low brass; 6 a crown rolls, one glock, quieter and quieter, then a hole
    crash(F(PLATE),'Bm',98); add(F(PLATE+2),F(FIRE-PLATE),'trem','B3',70); low(PLATE+8,FIRE-4,('B2','A2','F#2'),80,12); z=ride(FIRE-3,s(6)-14,WR,('Bm','G','Bm','A'),92,11.5)
    add(F(s(6)-12),F(LIE-s(6)+8),'trem','F#3',62); [bell(ROLL+8+j*6,n,76-5*j,.3) for j,n in enumerate(('F#6','D6','B5','A5','F#5')) if ROLL+8+j*6<LIE]; fat(F(LIE),'B2',92,.6); z=sec(LIE+3,J7+6,14); z.n>0 and line(z.t(0),cut(KM,z.n),'clar',78,0,z.q,60)
    # 7 the village gives up: the tune lies down; a mute sob for the white cloth; 8 alone, one horn: stand up; the sword
    z=sec(s(7)-4,WALK-2,15); line(z.t(0),cut(KM,z.n),'oboe',84,0,z.q,60); pad(z.t(0),z.n*z.q,'Bm',56); [add(F(s(7)+10+8*j),.5,'mute',n,74-4*j) for j,n in enumerate(('D5','C#5','B4'))]
    z=sec(WALK,s(8)-3,11); [(dagu(z.t(k),62+4*k,50),add(z.t(k),.3,'tuba','D2',70+3*k)) for k in range(z.n)]; add(F(WALK),F(RAISE-WALK),'trem','A3',58)
    line(F(RAISE-14),[('D4',.5),('F#4',.5),('A4',1.6)],'horn',94,0,.36,60); crash(F(HIT8),'D',112); z=sec(HIT8+5,s(9)-3,12); q=cut(KT+KU,z.n); [line(z.t(0),q,i,v,o,z.q,60) for i,v,o in (('horn',96,0),('str',88,0),('choir',74,0))]; groove(z,0,z.n,88)
    # 9 forty-six villages: a plucked note for each one, the tune in canon, a new player every bar
    [add(F(f),.25,('harp','pizz','marim')[i%3],U5[min(13,2+i//4+(i%3))],62+i//2) for i,f in enumerate(TOWN) if i%2==0]; z=sec(s(9)+4,N46-3,12); line(z.t(0),cut(KU,z.n),'str',84,0,z.q,44); [pad(z.t(2*i),1.95*z.q,c,54+3*i,'choir') for i,c in enumerate(ch(z,'D','G','Bm','A'))]; groove(z,0,z.n,80)
    [fat(F(f),n,82+4*k,.2) for k,(f,n) in enumerate(zip(NUMF,('D4','F#4','A4','B4')))]; crash(F(N46),'D',100); z=tune(N46+2,s(10)-4,KU,('D','A'),92,90,wide=True,beat=12)
    # 10 work: short bows in time with the spades; the buffalo's bath: a clarinet; the fence runs up the scale; 11 the board, a drum roll and a turn
    z=sec(s(10)-1,POP-2,11); line(z.t(0),cut(KT,z.n),'bassn',88,0,z.q,56); [(add(z.t(k),.2,'pizz',('D3','A3')[k%2],86),tek(z.t(k+.5),64),dum(z.t(k),70)) for k in range(z.n)]
    line(F(POP+1),[('A4',.5),('F#4',.5),('D4',1)],'clar',86,0,.30,60); [(add(F(f),.2,'marim',U5[3+k],82+2*k),add(F(f),.2,'trump',U5[1+k],66+2*k)) for k,f in enumerate(FENCE)]; z=sec(FENCE[-1]+4,s(11)-4,12); z.n>0 and (line(z.t(0),cut(KU,z.n),'horn',88,0,z.q,60),groove(z,0,z.n,86))
    z=sec(s(11)-2,TURN-4,12); z.n>0 and ([add(z.t(k*.5),.2,'pizz',('A3','D4')[k%2],78) for k in range(z.n*2)]); [tek(F(TURN-6+1.5*k),46+5*k) for k in range(8)]; crash(F(BOARD+1),'D',102); z=tune(BOARD+3,s(12)-6,KT+KU,('D','G'),92,90,wide=True,beat=12)
    # 12 breath held under the crown; 13 the whole band has it
    add(F(s(12)-4),F(CR-s(12)-2),'trem','A3',66); add(F(s(12)-4),F(CR-s(12)-2),'choir','A3',52); climb(LIFTC,CR-6,64,('horn','str','tbone'),1); crash(F(CR),'D',114); z=tune(CR+3,KNAME-4,KU,('D','G'),96,94,wide=True,beat=12)
    [fat(F(KNAME+5*j),n,94,.3) for j,n in enumerate(('D4','A4','D5'))]; crash(F(KNAME+14),'G',96); z=tune(KNAME+16,s(14)-6,KT,('G','D'),92,88,wide=True,beat=12)
    # 14 the officers: a waltz with a limp, tuba, clarinet, piccolo; the pot: a tin bell; the buffalo holds the last note too long
    z=sec(s(14)-3,POT-4,11); [(add(z.t(k),.22,'tuba',('D2','A1')[k%2],88),add(z.t(k+.5),.16,'pizz',('F#4','E4')[k%2],72)) for k in range(z.n)]; line(z.t(0),cut(LF,z.n),'clar',88,0,z.q,60); line(z.t(0),cut(LF,z.n),'picc',70,0,z.q,60)
    bell(POT+3,'G#5',84,.3); z=sec(POT+5,BLAUGH-3,11); z.n>0 and (line(z.t(0),cut(MJ,z.n),'mute',84,0,z.q,56),snare(z,56)); z=sec(BLAUGH+2,RUNB+4,11); [(add(z.t(k),.22,'tuba',('D2','A1')[k%2],90)) for k in range(z.n)]; line(z.t(0),cut(LF,z.n),'clar',90,0,z.q,60); line(z.t(0),cut(LF,z.n),'trump',74,-1,z.q,60)
    # 15 they come: low brass and drums over the whole width, faster; 16 a held breath, one stroke, silence, then hoofs
    crash(F(s(15)-3),'Bm',102); low(s(15),FISTF-3,('B2','B2','D3','C#3'),88,11.5,84); climb(FISTF,GATE-4,70,('tbone','horn','tuba'),0); add(F(GATE-2),F(SL-GATE-5),'trem','A3',78); [dagu(F(SL-24+4*k),58+7*k,50) for k in range(5)]
    crash(F(SL),'D',118); z=ride(SL+10,GO-3,KU+KT,('D','G','A','D'),96,10.5); fat(F(REAR+3),'D4',94,.4)
    # 17 the ride to Ava, twice as wide; the flags turn: gold; 18 down the river: a barcarole for strings and harp
    z=ride(GO,FLAGS-4,KU+KT,('D','Bm','G','A'),98,10); crash(F(FLAGS+1),'D',114); z=tune(FLAGS+3,s(18)-6,KU,('D','G'),96,94,wide=True,beat=12)
    z=sec(s(18)-3,J19+6,12.5); q=cut(KT+KU,z.n); line(z.t(0),q,'str',88,0,z.q,44); line(z.t(0),q,'oboe',74,0,z.q,64); harp(z,v=66); [(dagu(z.t(k),62,50),add(z.t(k),.3,'pizz',('D3','A3')[k%2],76)) for k in range(z.n)]; [pad(z.t(2*i),1.95*z.q,c,50,'choir') for i,c in enumerate(ch(z,'D','G','A'))]
    # 19 a village by the water, two wooden letters; they turn: gold and a gong each
    z=sec(s(19)-1,LETB[0]-5,12); line(z.t(0),cut(KT,z.n),'marim',90,0,z.q,54); line(z.t(0),cut(KT,z.n),'flute',74,1,z.q,60); [(add(z.t(k),.25,'pizz',('D3','A3')[k%2],78),tek(z.t(k+.5),44)) for k in range(z.n)]
    [(fat(F(f),n,96,.3),bell(f+1,m,86,.5)) for f,n,m in zip(LETB,('A3','D4'),('A5','D6'))]; crash(F(LETB[1]+3),'D',92); z=tune(LETB[1]+6,s(20)-8,KU,('D','A'),92,88,wide=True,beat=12)
    # 20 what does it mean? pizzicato on tiptoe; the word is lifted; slam: gone; and seven notes for seven splashes
    z=sec(s(20)-4,HEAVE-2,11); [(add(z.t(k),.2,'pizz',('B3','F#3')[k%2],82),tek(z.t(k+.5),50)) for k in range(z.n)]; line(z.t(0),cut([('B3',.5),('D4',.5),('C#4',.5),('E4',.5)],z.n),'bassn',86,0,z.q,56); [add(F(HEAVE-4+1.5*j),.12,'pizz',U5[3+j],74+2*j) for j in range(6)]
    crash(F(TH),'D',112); [add(F(TH+16+4*j),.25,'marim',n,86-3*j) for j,n in enumerate(('A5','F#5','D5','B4','A4','F#4','D4'))]; z=tune(TH+18,s(21)-10,KT,('D','G'),90,86,wide=True,beat=12)
    # 21 two captains: a minuet for flute and harpsichord-like pluck; they see him; everything shakes; the spyglass: a held bell
    z=sec(s(21)-4,SEE-4,12); line(z.t(0),cut([('F#5',.5),('G5',.25),('A5',.25),('F#5',.5),('D5',.5),('E5',.5),('A4',.5)],z.n),'flute',84,0,z.q,60); [(add(z.t(k*.5),.2,'harp',('D4','F#4','A4','F#4')[k%4],70),k%2==0 and add(z.t(k*.5),.25,'pizz',('D3','A2')[(k//2)%2],76)) for k in range(z.n*2)]
    fat(F(SEE),'G#3',90,.3); add(F(SEE),.6,'mute','G#4',86); shiver(SHAKE-4,SPYF-2,'A6','G#6',58); add(F(SHAKE-4),F(SPYF-SHAKE),'trem','D4',60); [add(F(SPYF+3*j),.2,'pizz',U5[4+j],78) for j in range(5)]; bell(SPYF+14,'D6',72,.4)
    # 22 the last gate: the ride tune at walking pace, all brass; the flags turn; up through the clouds
    z=sec(J22+6,FLAG2-3,11.5); q=cut(KT+KU,z.n); [line(z.t(0),q,i,v,o,z.q,60) for i,v,o in (('horn',98,0),('tbone',84,-1),('str',86,0))]; [(dagu(z.t(k),82,50),dum(z.t(k+.5),64)) for k in range(z.n)]; groove(z,0,z.n,84)
    crash(F(FLAG2+3),'D',116); z=tune(FLAG2+5,J23+2,KU+KT,('D','G','A','D'),98,96,wide=True,beat=12)
    # 23 the years: nine steps up the pattala, a gong for the eight
    [(add(F(f),.2,'marim',U5[2+k],84+k),add(F(f),.2,'pizz',U5[k],78),tek(F(f),58)) for k,f in enumerate(YEAR)]; fat(F(Y8+2),'D4',94,.4); bell(Y8+3,'D6',84,.5); add(F(Y8+4),F(GIANT-Y8-8),'trem','A3',60)
    # 24 from the small village the whole country: flute alone, then everybody; 25 three kings: three chords, each higher
    crash(F(GIANT+3),'D',98); z=sec(GIANT+6,pc(24,1)-2,13); z.n>0 and line(z.t(0),cut(KT,z.n),'flute',86,1,z.q,60); crash(F(pc(24,1)),'D',112); z=tune(pc(24,1)+2,s(25)-6,KU+KT,('D','G','A','D'),98,94,wide=True,beat=12)
    z=sec(s(25)-3,THREE[0]-4,12); line(z.t(0),cut(KT,z.n),'horn',88,0,z.q,60); [add(z.t(k),.25,'pizz',('D3','A3')[k%2],78) for k in range(z.n)]; harp(z,v=60)
    [(fat(F(f+3),n,94+4*k,.35),add(F(f+3),.7,'trump',m,84+5*k),add(F(f+3),.7,'choir',m,72)) for k,(f,n,m) in enumerate(zip(NUM3,('D3','F#3','A3'),('A4','B4','D5')))]; crash(F(JOY),'D',118); z=tune(JOY+3,J26+2,KU,('G','A','D'),98,96,wide=True,beat=12)
    # 26 today: a guitar-like pluck, a light beat, the village tune as it was at the start; the buffalo; the last note stays open
    z=sec(J26+8,EYES-4,13); q=cut(KT+KU,z.n); line(z.t(0),q,'marim',92,0,z.q,50); line(z.t(0),q,'flute',76,1,z.q,60); [(add(z.t(k*.5),.25,'pizz',('D3','A3','F#3','A3')[k%4],74),tek(z.t(k*.5+.25),40)) for k in range(z.n*2)]; groove(z,0,z.n,64)
    [add(F(EYES+2+2*j),.14,'pizz',U5[5+j],80) for j in range(4)]; add(F(EYES+10),.4,'clar','A4',84); add(F(EYES+17),.6,'clar','D4',82)
    a=EYES+28; z=sec(a,NF_-14,14); z.n>0 and (line(z.t(0),cut(KT,z.n),'marim',84,0,z.q,54),harp(z,v=52)); add(F(a),F(NF_-a-3),'str','A4',48); add(F(a),F(NF_-a-3),'choir','E4',44); [bell(NF_-26+7*j,n,64-4*j,.6) for j,n in enumerate(('A5','D6','E6'))]
MJ=[('D5',.5),('D5',.25),('D5',.25),('F#5',.5),('A5',.5)]
MUTE=[(WAVE-3,WAVE+1),(HIT8-4,HIT8),(CR-5,CR-1),(SL-5,SL),(TH-3,TH),(LIE+6,LIE+9),(EYES-3,EYES+1)]
RIDE=[(0,14,-.2),(WAVE,J2,1.0),(FIRE,s(6)-14,.9),(s(6)-10,s(7)-4,-1.),(s(7),RAISE-6,-1.1),(HIT8,s(9),1.2),(N46-4,s(10)-4,.6),(CR,s(14)-8,1.3),(s(15)-4,GATE,1.),(SL,s(18)-8,1.4),(s(20),HEAVE,-.7),(TH,TH+30,1.),(s(21),SPYF,-.6),(FLAG2,J23,1.3),(YEAR[0],Y8,-.3),(pc(24,1),s(25)-6,1.3),(JOY,J26,1.4),(J26+4,EYES-4,-.8),(EYES+30,NF_-4,-1.1)]
if __name__=='__main__': film(); finish(mute=MUTE,ride=RIDE)
