"""music_my.py: music of the film "The minister who poured water on the road" (original).
Idea: a tune of five notes (D E F# A B) that stops before its last note and waits, as the minister does; a wood block counts the waiting. In the morning, when the road is ice, the answer comes; from then on nothing has weight. Bamboo flute, plucked zither (harp, pizzicato, banjo), two-string fiddle, blocks, small gongs.
"""
from music_tools import *
Q1=[('A4',.5),('B4',.5),('D5',.75),('B4',.25),('A4',.5),('F#4',.5)]                    # the question
A1=[('E5',.5),('F#5',.5),('A5',.75),('F#5',.25),('E5',.5),('D5',.5)]                   # the answer (comes with the ice)
KM=[('B4',.5),('A4',.5),('F#4',1),('E4',.5),('D4',.5),('B3',1)]
TI=[('D5',.5),('F#5',.25),('E5',.25),('D5',.5),('B4',.5),('A4',.25),('B4',.25),('D5',.5)] # tea house
CL=[('D4',.5),('F#4',.5),('E4',.5),('B3',.5),('D4',1)]
harp=lambda z,ns=('D4','A4','F#4','B4'),v=58: [add(z.t(k*.5),.4,'harp',ns[k%4],v) for k in range(int(z.n*2))]
bell=lambda f,n,v=74,d=.5: light(F(f),n,v,d)
def gliss(f,up=True,v=70,n=12,st=1.1): [add(F(f+st*k),.35,'harp',(U5 if up else D5)[min(13,k+1)],v-2*(n-k if up else k)) for k in range(n)]
def climb(a,b,v0=60,ins=('horn','str'),lo=0):
    n=max(3,round((b-a)/7)); [([add(F(a+(b-a)*k/n),(b-a)/n/30*.95,i,U5[min(13,lo+k)],v0+int(34*k/n)) for i in ins],dagu(F(a+(b-a)*k/n),58+int(34*k/n),50)) for k in range(n)]
def tick(a,b,v=66,beat=9):
    """waiting: tick, tock"""
    for k in range(max(1,int((b-a)/beat))): block(F(a+beat*k),v if k%2==0 else v-14,k%2) if block.__code__.co_argcount>2 else tek(F(a+beat*k),v if k%2==0 else v-16)
def pluck(z,v=78,ns=('D3','A3')): [(add(z.t(k),.25,'pizz',ns[k%len(ns)],v),tek(z.t(k+.5),v-34)) for k in range(z.n)]
def zith(z,q,v=84):
    """the zither: every long note trembles"""
    t=z.t(0)
    for n,d in q: [add(t+j*.125*z.q,.2,'banjo',n,v-10*(j>0)) for j in range(max(1,round(d/.125)) if d>=.75 else 1)]; t+=d*z.q
def film():
    # 0 water flies at us, he walks and pours: flute and zither; 1 the question: bassoon; 2-3 the clock
    gliss(0,True,76,10,.8); crash(F(THR[0]+3),'D',92); z=sec(12,s(1)-4,13); q=cut(Q1+A1[:3],z.n); line(z.t(0),q,'flute',88,0,z.q,60); zith(z,q,72); pluck(z,82); [add(F(t),.3,'harp',n,76) for t,n in zip(THR[1:],('D5','F#5','A5'))]
    z=sec(s(1)-2,s(2)-8,12); line(z.t(0),cut([('D4',.5),('E4',.5),('F#4',.5),('A4',1)],z.n),'bassn',88,0,z.q,56); pluck(z,74); fat(F(e(1)+3),'B3',72,.2)
    z=sec(s(2)-2,pc(2,1)-3,11); z.n>0 and pluck(z,66); tick(pc(2,1)-2,s(3)-4,72); add(F(pc(2,1)+4),F(s(3)-pc(2,1)),'str','A4',44); [add(F(s(3)+2+5*j),.3,'clar',n,82) for j,n in enumerate(('A4','B4','C#5'))]; tick(pc(3,1)+4,J4+8,64)
    # 4 the ride through the gate, fire; the emperor points: gold; 5 the bed in the stairs, one stone is missing
    climb(J4+2,FIRE-2,64,('horn','trem'),2); crash(F(FIRE),'Bm',110); z=ride(FIRE+2,PLAN-3,KM,('Bm','G'),88,10.5); crash(F(PLAN),'D',108); gliss(PLAN,True,80); z=tune(PLAN+3,s(5)-4,A1,('D','G'),92,86,wide=True,beat=12)
    z=sec(s(5)-2,SLAB-4,12); line(z.t(0),cut(Q1,z.n),'vln',86,0,z.q,60); pad(z.t(0),z.n*z.q,'G',54,'choir'); harp(z,v=62); fat(F(SLAB),'D3',98,.4); bell(SLAB+1,'D6',84,.6); add(F(SLAB+4),F(J6-SLAB),'trem','F#4',58)
    # 6 the scales: tuba, a step up for every elephant; 7 the road as far as the eye can see
    z=sec(J6+2,ELE[0]-2,11); z.n>0 and [(add(z.t(k),.24,'tuba',('D2','A1')[k%2],92),add(z.t(k+.5),.16,'pizz','F#4',70)) for k in range(z.n)]
    [(add(F(f),.24,'tuba',('D2','A1','F#1','A1')[k%4],88+k),add(F(f),.2,'bassn',U5[min(13,k)],74+k),k%2==0 and dagu(F(f),70+2*k,50)) for k,f in enumerate(ELE)]; crash(F(N25+4),'D',96)
    gliss(J7,True,72,12,1.4); z=sec(J7+6,J8-2,13); q=cut(A1+Q1,z.n); line(z.t(0),q,'str',90,0,z.q,44); line(z.t(0),q,'flute',78,1,z.q,64); harp(z,v=62); [pad(z.t(2*i),1.95*z.q,c,54,'choir') for i,c in enumerate(ch(z,'D','G','Bm','A'))]; fat(F(N70+2),'A3',92,.3)
    # 8 left, right, left, right, two nights; 9 up goes the stone, crack goes the cart
    z=sec(J8+2,CART-2,11); line(z.t(0),cut(CL,z.n),'clar',86,0,z.q,60); [(add(z.t(k),.22,'pizz',('D3','F#3','A3','F#3')[k%4],80),tek(z.t(k+.5),52)) for k in range(z.n)]; [bell(f+4,n,66,.4) for f,n in zip(NIGHT8,('B5','F#5'))]
    climb(CART,BREAK-4,62,('horn','bassn'),0); shiver(STDN+12,BREAK-3,'A5','G#5',56); crash(F(BREAK),'Bm',116); [add(F(BREAK+8+4*j),.25,'mute',n,84-4*j) for j,n in enumerate(('B4','A4','G#4','G4'))]
    # 10 fifteen hundred on the ropes: a work song, heavy, all low; 11 spades in time, a well for each note
    low(PULL,N15-3,('D2','D2','F2','E2'),92,13,86); crash(F(N15),'Bm',108); z=ride(N15+2,J11-3,KM,('Bm','A'),92,11); z=sec(J11+2,WELLF[0]-3,15); line(z.t(0),cut(Q1,z.n),'marim',90,0,z.q,54); [(add(z.t(k),.22,'pizz',('D3','A3')[k%2],84),dagu(z.t(k),66,50),tek(z.t(k+.5),56)) for k in range(z.n)]
    [(add(F(f),.25,'marim',U5[3+k],86+k),add(F(f),.25,'harp',U5[5+k],74+k)) for k,f in enumerate(WELLF)]
    # 12 up out of the well; two throws; he sits: the clock again
    [add(F(CRANK+3*k),.14,'pizz',U5[k%14],60+2*k) for k in range(max(1,(UP12-CRANK)//3))]; crash(F(T1-2),'D',88); z=sec(T1,SIT-3,12); q=cut(A1[:3]+Q1,z.n); line(z.t(0),q,'flute',90,0,z.q,60); zith(z,q,74); pluck(z,82); fat(F(SIT+2),'D3',74,.2); tick(SIT+5,NIGHT+8,74)
    # 13 night: a fiddle alone, bells fall; colder: trembling
    z=sec(NIGHT+6,COLD-2,16); z.n>0 and (line(z.t(0),cut(KM,z.n),'vln',84,0,z.q,60)); add(F(NIGHT),F(FREEZE-NIGHT),'str','B3',52); add(F(NIGHT),F(FREEZE-NIGHT),'choir','F#4',44); [bell(COLD+6*j,n,66-3*j,.5) for j,n in enumerate(('F#6','D6','B5'))]; shiver(FREEZE-4,DAWN+4,'A6','G#6',60); add(F(FREEZE),F(DAWN-FREEZE+8),'trem','B4',58)
    # 14 dawn: one long note opens; the front of ice comes: everything runs upwards; 15 not a sound; out of the ice: the answer, at last
    add(F(DAWN+6),F(FRONT-DAWN),'str','A3',58); add(F(DAWN+10),F(FRONT-DAWN-4),'horn','D4',62); add(F(DAWN+16),F(FRONT-DAWN-10),'str','F#4',62); [add(F(FRONT+1.3*k),.4,i,U5[min(13,k)],62+2*k) for k in range(int((ARR-FRONT)/1.3)) for i in ('harp','glock')]; climb(FRONT,ARR-2,60,('str','horn'),2)
    crash(F(ARR),'D',110); z=sec(ARR+2,s(15)-4,13); line(z.t(0),cut(A1,z.n),'cel',92,0,z.q,60); line(z.t(0),cut(A1,z.n),'str',84,0,z.q,60); pad(z.t(0),z.n*z.q,'D',58,'choir'); tick(s(15)+2,BURST-5,70); crash(F(BURST),'D',118); z=tune(BURST+3,s(16)-10,A1+Q1,('D','G','A','D'),98,94,wide=True,beat=11.5)
    # 16 down comes the stone; no wheels, thank you; ropes; 17 fifteen hundred: tutti; most of them go home: a third of the band is left
    low(s(16)-6,KICK-3,('D2','A1'),84,12,70); fat(F(KICK),'A4',88,.15); [add(F(KICK+3+3*j),.15,'marim',n,84-4*j) for j,n in enumerate(('A5','F#5','D5','A4'))]; climb(KICK+14,LAND-2,60,('horn',),1); crash(F(LAND),'D',104); z=sec(LAND+4,s(17)-2,11.5); line(z.t(0),cut(Q1,z.n),'horn',92,0,z.q,60); groove(z,0,z.n,88)
    z=tune(s(17),GO17-2,Q1+A1,('D','A'),98,96,wide=True,beat=11.5); [add(F(GO17+2*k),.2,'pizz',D5[k%14],82-2*k) for k in range(8)]; fat(F(P338),'D4',88,.25); bell(P338+1,'A5',80,.4); z=sec(P338+3,s(18)-8,12); line(z.t(0),cut(A1,z.n),'flute',90,0,z.q,60); pluck(z,84); harp(z,v=60)
    # 18 again? on tiptoe; two splashes; 19 the tea house: zither and flute; one foot too far: the galop
    z=sec(s(18)-6,T3-6,11.5); line(z.t(0),cut(CL,z.n),'bassn',88,0,z.q,56); pluck(z,80); [(gliss(t,True,74,7,.9),bell(t+16,n,74,.4)) for t,n in zip((T3,T4),('D6','F#6'))]; z=sec(T3+8,T4-4,12); z.n>0 and (line(z.t(0),cut(Q1,z.n),'marim',86,0,z.q,54),pluck(z,80)); z=sec(T4+6,TEAF-4,12); z.n>0 and (line(z.t(0),cut(A1,z.n),'marim',86,0,z.q,54),pluck(z,80))
    z=sec(TEAF+3,SLIP-3,12); q=cut(TI,z.n); zith(z,q,90); line(z.t(0),q,'flute',78,0,z.q,60); [(add(z.t(k),.25,'pizz',('D3','A3')[k%2],80),tek(z.t(k+.5),46)) for k in range(z.n)]
    [add(F(SLIP+1.2*j),.12,'xylo',D5[j%14],88-j) for j in range(9)]; z=sec(SLIP+12,SITD-3,8.5); q=cut(TI,z.n); line(z.t(0),q,'xylo',88,0,z.q,60); line(z.t(0),q,'picc',72,0,z.q,60); [(add(z.t(k),.16,'tuba',('D2','A1')[k%2],90),tek(z.t(k+.5),66)) for k in range(z.n)]; fat(F(SITD),'D2',100,.3); [add(F(SITD+5+3*j),.14,'marim',n,80-5*j) for j,n in enumerate(('A5','D5','A4'))]
    # 20 it comes: a roll; whoosh: the answer at full width, no weight
    add(F(COME-6),F(PASS-COME+4),'trem','A3',72); climb(COME,PASS-3,66,('horn','str','tbone'),2); crash(F(PASS),'D',120); z=ride(PASS+2,s(21)-3,A1+Q1,('D','G','A','D'),98,10)
    # 21 forty-six: the same tune, very few players; three scholars: celesta; the number shines; 22 four legs: a waltz that falls over
    z=sec(s(21),SCH-4,11.5); q=cut(A1+Q1,z.n); line(z.t(0),q,'flute',92,0,z.q,60); line(z.t(0),q,'marim',82,0,z.q,50); pluck(z,86); fat(F(P46+4),'D4',92,.25); bell(P46+5,'D6',82,.4)
    z=sec(SCH,TAP-4,9); z.n>0 and [add(z.t(k*.5),.2,'cel',('D5','A5','F#5','B5')[k%4],82) for k in range(z.n*2)]; bell(TAP,'A6',88,.7); fat(F(TAP),'D4',92,.35); [add(F(TAP+5+3*j),.2,'cel',n,78) for j,n in enumerate(('F#5','A5','D6'))]
    [add(F(SLIDE+1.4*j),.12,'picc',D5[j%14],84-j) for j in range(7)]; [add(F(FACE+2+2*j),.14,'pizz',U5[5+j],82) for j in range(4)]; add(F(FACE+9),.35,'clar','A4',86)
    z=sec(TRY-2,SPLAT-3,8); [(add(z.t(k),.2,'tuba',('D2','F#2','A1')[k%3],88),add(z.t(k+.5),.12,'bassn',('A3','B3','G#3')[k%3],78)) for k in range(z.n)]; fat(F(SPLAT),'D2',110,.35); [add(F(SPLAT+3+2*j),.12,'mute',n,84-3*j) for j,n in enumerate(('D5','C#5','C5','B4'))]
    z=sec(RUNL+2,FACE2-2,7.5); z.n>0 and (line(z.t(0),cut(TI,z.n),'xylo',86,0,z.q,60),[add(z.t(k),.14,'tuba',('D2','A1')[k%2],88) for k in range(z.n)]); add(F(FACE2+3),.45,'clar','D4',88)
    # 23 the days run; the gate; up the stairs; the hall stands: the whole band
    crash(F(WH+2),'D',100); z=ride(WH+4,GATE-3,A1+Q1,('D','G','A','D'),94,9.5); [(fat(F(f+2),n,86+4*k,.15),bell(f+3,m,78,.3)) for k,(f,n,m) in enumerate(zip(DAYS,('D4','E4','F#4','A4','D5'),('D6','E6','F#6','A6','D6')))]; crash(F(GATE+1),'G',104); climb(GATE+5,INST-2,70,('horn','str','trump'),2); crash(F(INST+1),'A',106)
    crash(F(HALL+7),'D',120); z=tune(HALL+10,SPR-6,A1+Q1,('D','G','A','D'),100,96,wide=True,beat=11.5)
    # 24 spring runs over the land; they stand on brown earth and ask: the bassoon question; 25 a finger; 26 he drinks
    gliss(SPR,True,82,14,1.3); gliss(SPR+12,True,74,12,1.3); add(F(SPR),F(ASK-SPR+8),'str','A4',66); add(F(SPR),F(ASK-SPR+8),'choir','D5',56); z=sec(SPR+4,ASK+4,13); line(z.t(0),cut(A1,z.n),'flute',92,0,z.q,60); harp(z,v=62)
    z=sec(ASK+8,DOWN-2,12); z.n>0 and (line(z.t(0),cut(TI,z.n),'marim',82,0,z.q,54),pluck(z,76)); z=sec(DOWN,SHRUG-2,11); line(z.t(0),cut([('D4',.5),('E4',.5),('F#4',.5)],z.n),'bassn',88,0,z.q,56); [add(F(SHRUG+2+6*j),.3,'bassn',n,86) for j,n in enumerate(('A4','B4','C#5'))]; tick(e(24)-6,s(25)-1,64)
    [add(F(s(25)+6*k),.2,'pizz',U5[k%14],76+2*k) for k in range(max(1,(FACE3-s(25)-2)//6))]; fat(F(POINT+3),'A4',88,.2); [add(F(FACE3+2+2*j),.14,'pizz',U5[5+j],84) for j in range(4)]; add(F(FACE3+10),.3,'clar','A4',86)
    add(F(SLURP),F(UPH-SLURP),'str','D4',46); [add(F(SLURP+4+9*k),.2,'pizz',('D3','A2')[k%2],70) for k in range(max(1,(UPH-SLURP)//9))]; z=sec(UPH,BURP-3,13); q=cut(Q1,z.n); z.n>0 and (line(z.t(0),q,'flute',84,0,z.q,60),zith(z,q,66),pluck(z,70)); [bell(BURP+6+5*j,n,72-4*j,.6) for j,n in enumerate(('A5','D6','F#6'))]; add(F(BURP+6),.8,'harp','D4',74)
MUTE=[(BREAK-3,BREAK),(BURST-4,BURST),(PASS-3,PASS),(SPLAT-2,SPLAT),(HALL+3,HALL+7),(FACE3-3,FACE3+1),(SLIP-2,SLIP),(BREAK+4,BREAK+7)]
RIDE=[(0,14,.3),(s(2)-2,J4+2,-1.0),(FIRE,s(5)-2,1.2),(ELE[0],J7,.4),(J8,CART,-.6),(N15,J11,1.0),(SIT,FRONT,-1.2),(ARR,s(15)-4,.8),(s(15)-2,BURST-4,-1.2),(BURST,s(16)-10,1.3),(s(17),GO17,.9),(s(18)-6,TEAF,-.5),(PASS,s(21)-3,1.4),(SCH,SLIDE,-.6),(WH,GATE,.9),(HALL+7,SPR-6,1.4),(ASK+8,NF_,-.6)]
if __name__=='__main__': film(); finish(mute=MUTE,ride=RIDE)
