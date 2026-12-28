"""music_my.py: music of the bell film (original).
Idea: one tune that sinks and one that climbs, and they are the same notes. When the bell goes down, five notes step down; when the bamboo lifts it, the same five step up again. The English have a small proud march with drum and piccolo that slides off the ship with them. The divers have a work song: every pull on the rope is a beat. Under water the whole band is heard through the water. The last note is left open, like the question."""
from music_tools import *
DN=[('B4',.5),('A4',.5),('F#4',.5),('E4',.5),('D4',1),('A3',1)]                       # sinking
UPT_=[('D4',.5),('E4',.5),('F#4',.5),('A4',.5),('B4',.75),('A4',.25),('D5',1)]          # climbing
UP2=[('D5',.5),('E5',.5),('F#5',.75),('E5',.25),('D5',.5),('B4',.5),('A4',1)]
MARCH=[('D5',.5),('D5',.25),('D5',.25),('F#5',.5),('A5',.5),('F#5',.5),('D5',.5),('E5',.5),('F#5',.25),('E5',.25)]
WORK=[('A4',.5),('B4',.5),('A4',1),('F#4',.5),('E4',.5),('D4',1)]
harp=lambda z,ns=('D4','A4','F#4','B4'),v=58: [add(z.t(k*.5),.4,'harp',ns[k%4],v) for k in range(int(z.n*2))]
bell=lambda f,n,v=74,d=.5: light(F(f),n,v,d)
def snare(z,v=60): [(tek(z.t(k),v),tek(z.t(k+.5),v-18),tek(z.t(k+.75),v-22)) for k in range(z.n)]
def film():
    # 0-1 evening air, one drum, then down: the tune sinks; the number in two gongs; "with bamboo": it turns and climbs for the first time, too small, cheeky, on the pattala
    add(F(0),F(DOWN+6),'str','A4',58); add(F(0),F(DOWN+4),'choir','D4',52); bell(2,'D6',66,.3); bell(7,'A5',62,.3); dagu(F(DOWN),92,50); add(F(DOWN),F(s(1)-DOWN-4),'trem','D3',62); add(F(DOWN),F(s(1)-DOWN-2),'choir','A3',52)
    z=sec(DOWN+4,s(1)-6,14); line(z.t(0),cut(DN,z.n),'horn',84,0,z.q,60); line(z.t(0),cut(DN,z.n),'str',80,-1,z.q,48); harp(z,('D4','B4','A4','F#4'),56); [fat(F(f),n,88,.3) for f,n in zip(W23,('D3','A3'))]
    z=sec(s(1)-3,HALL-1,12); [(add(z.t(k),.25,'pizz',('D3','A3','B3','A3')[k%4],80),tek(z.t(k+.5),50)) for k in range(z.n)]; line(z.t(0),cut(UPT_,z.n),'marim',92,0,z.q,50); line(z.t(0),cut(UPT_,z.n),'flute',74,1,z.q,60)
    # 2-3 gold: brass, pattala, choir; the king gives; four gongs for four letters
    crash(F(HALL+5),'D',104); z=tune(HALL+6,s(3)-6,UP2+UPT_,('D','G'),92,88,wide=True,beat=12.5); crash(F(GIFT),'G',74)
    add(F(s(3)-3),F(SCALE-s(3)+1),'trem','A3',62); [(fat(F(f),n,88+4*k,.25),bell(f+1,m,80,.4)) for k,(f,n,m) in enumerate(zip(NAMEF,('D4','F#4','A4','D5'),('A5','D6','E6','F#6')))]
    # 4 five elephants: tuba steps up with each one, then everybody holds the breath, the beam tips
    for k,f in enumerate(sorted(LAND)): fat(F(f),('D3','E3','F#3','A3','B3')[k],90+3*k,.25); add(F(f),.35,'tuba',('D2','E2','F#2','A2','B2')[k],96); [add(F(f+2+2*j),.12,'pizz',U5[4+k+j],72) for j in range(3)]
    z=sec(sorted(LAND)[-1]+8,s(5)-8,12); z.n>0 and (line(z.t(0),cut(UP2,z.n),'horn',84,0,z.q,60),groove(z,0,z.n,80))
    # 5 the march, stiff and small; the tag; Calcutta; 6 down the hill it runs faster and faster; on board
    z=sec(s(5)-3,TAGF-4,13); snare(z,64); line(z.t(0),cut(MARCH,z.n),'picc',82,0,z.q,50); line(z.t(0),cut(MARCH,z.n),'trump',70,-1,z.q,50); [add(z.t(k),.25,'bassn',('D3','A2')[k%2],82) for k in range(z.n)]
    fat(F(TAGF),'D3',98,.3); add(F(TAGF),.4,'mute','G#4',80); z=sec(TAGF+8,SLIDE-2,12); snare(z,68); line(z.t(0),cut(MARCH,z.n),'trump',84,0,z.q,50); line(z.t(0),cut(MARCH,z.n),'picc',84,0,z.q,60); comp(z,0,ch(z,'D','G'),70); groove(z,0,z.n,80)
    t=SLIDE; g=11.; k=0
    while t<LOAD-6: add(F(t),.2,'pizz',D5[k%14],82); add(F(t),.2,'marim',D5[k%14],74); k%2==0 and dum(F(t),66); add(F(t),.3,'tuba',('D2','A2')[k%2],80); t+=g; g=max(4.2,g*.88); k+=1
    crash(F(LOAD),'D',94); z=tune(LOAD+2,SHIPS-4,MARCH,('D','A'),92,90,wide=True,beat=12)
    # 7 the march leans over, slides down the scale and goes under; 8 up, up ... no; 9 silence and a sulky bassoon
    z=sec(SHIPS-2,TILT-2,14); line(z.t(0),cut(MARCH,z.n),'picc',84,0,z.q,60); snare(z,58); add(F(TILT-3),F(SINK-TILT+8),'trem','G#3',74)
    [(add(F(TILT+2*j),.3,'trump',D5[j%14],84-j),add(F(TILT+2*j),.3,'marim',D5[j%14],80-j)) for j in range(max(4,(SINK-TILT)//2+2))]; crash(F(SINK+1),'Bm',104); z=sec(SINK+6,HITB-1,14); z.n>0 and (line(z.t(0),cut(DN,z.n),'horn',90,0,z.q,70),line(z.t(0),cut(DN,z.n),'str',84,-1,z.q,50)); fat(F(HITB),'D2',104,.5)
    add(F(LIFT-6),F(SNAP-LIFT+4),'trem','A3',70); n=max(2,(SNAP-LIFT)//5); [add(F(LIFT+5*j),.2,'pizz',U5[2+j],84) for j in range(n)]; add(F(SNAP+1),.5,'mute','C5',94); add(F(SNAP+8),.5,'mute','G#4',90); add(F(SNAP+7),.5,'tuba','D2',94)
    z=sec(s(9)-1,THROW-3,15); line(z.t(0),cut([('F#4',.5),('E4',.5),('D4',.5),('B3',.5)],z.n),'bassn',86,-1,z.q,60); fat(F(THROW+1),'G#3',86,.25); [add(F(THROW+12+6*j),.45,'mute',m,86-4*j) for j,m in enumerate(('D5','B4','G#4','E4'))]
    # 10-11 a small boat with a small tune: flute, harp; the promise in gold; the bell flies home
    z=sec(BOAT-4,POP-6,13); line(z.t(0),cut(UPT_+WORK,z.n),'flute',88,0,z.q,60); harp(z,v=60); [(add(z.t(k),.3,'pizz',('D3','A3')[k%2],74),tek(z.t(k+.5),42)) for k in range(z.n)]
    crash(F(POP),'D',88); z=sec(POP+1,s(12)-5,13); line(z.t(0),cut(UPT_+UP2,z.n),'oboe',84,0,z.q,60); line(z.t(0),cut(UPT_+UP2,z.n),'str',80,0,z.q,44); [pad(z.t(2*i),1.95*z.q,c,52,'choir') for i,c in enumerate(ch(z,'D','G','A'))]; harp(z,v=54); [bell(FLY+2+4*j,U5[5+j],62+3*j,.3) for j in range(8)]; fat(F(HOME),'D4',88,.4); bell(HOME,'D6',90,.6)
    # 12 the march laughs, and shakes hands with the flute; 13 sneaking under a cloth; ta-daa: a bundle of poles, one dry knock
    z=sec(s(12)-3,HAND-5,11); snare(z,60); line(z.t(0),cut(MARCH,z.n),'trump',86,0,z.q,46); line(z.t(0),cut(MARCH,z.n),'clar',84,0,z.q,60); [add(z.t(k),.22,'tuba',('D2','A1')[k%2],86) for k in range(z.n)]; [fat(F(HAND+2+7*j),('D4','A3')[j%2],80,.2) for j in range(2)]
    z=sec(s(13)-6,CLOTH-9,12); [(add(z.t(k),.22,'pizz',('B2','F#3','A3','F#3')[k%4],80),tek(z.t(k+.5),46)) for k in range(z.n)]; line(z.t(0),cut([('B3',.5),('D4',.5),('E4',.5),('F#4',.5)],z.n),'bassn',84,0,z.q,56); [add(F(CLOTH-9+j),.09,'pizz',U5[3+j],72+2*j) for j in range(7)]
    crash(F(CLOTH-1),'D',100); [add(F(CLOTH+12+4*j),.3,'marim',n,84) for j,n in enumerate(('A5','F#5','D5'))]; add(F(CLOTH+26),.4,'mute','G#4',70)
    # 14 inside the pole: one long hollow note, bells far away; air
    add(F(POLE+4),F(KID-POLE-2),'choir','A4',62); add(F(POLE+4),F(KID-POLE-2),'trem','D4',50); add(F(KNOCK),F(AIR-KNOCK),'flute','E4',72); z=sec(KNOCK+2,AIR-3,13); [add(z.t(k*.5),.4,'cel',('D5','A5','F#5','B5')[k%4],62) for k in range(z.n*2)]; [bell(AIR+3*j,U5[6+j],66+2*j,.3) for j in range(7)]; add(F(AIR),F(KID-AIR),'str','F#4',62)
    # 15 one child on one pole: a tiny waltz step on the pattala, a gulp, and on it goes
    z=sec(KID+3,WETF-3,12); line(z.t(0),cut(UP2,z.n),'marim',90,0,z.q,56); line(z.t(0),cut(UP2,z.n),'picc',62,0,z.q,60); [(add(z.t(k),.22,'pizz',('D3','A3')[k%2],78),tek(z.t(k+.5),46)) for k in range(z.n)]; [add(F(WETF+2*j),.2,'marim',D5[j+3],82-3*j) for j in range(5)]
    # 16 in they jump, one, two, three; the pole pulls back; then the work song, every pull a beat
    [(dagu(F(f),88+4*j,(30,70,50)[j]),fat(F(f),('D3','F#3','A3')[j],86+3*j,.2)) for j,f in enumerate(JUMP)]; z=sec(JUMP[2]+3,YANK-4,12); z.n>0 and line(z.t(0),cut(DN,z.n),'horn',84,0,z.q,60); [add(F(YANK+2*j),.2,'marim',U5[2+j],86) for j in range(5)]; add(F(YANK),.6,'mute','G#4',84)
    for j,f in enumerate(KNOT): fat(F(f),('D3','E3')[j],96+6*j,.3); add(F(f),.55,'horn',('A3','B3')[j],98); add(F(f),.5,'tbone',('D3','E3')[j],94); add(F(f-7),.2,'horn',('F#3','A3')[j],80); dagu(F(f),96,50)
    [bell(THUMB-2+3*j,n,80,.4) for j,n in enumerate(('A5','D6','F#6'))]; [add(F(UPT+1.5*j),.14,'pizz',U5[j%14],82) for j in range(12)]
    # 17 hundreds: the tune climbs in canon, the forest grows
    crash(F(FOREST),'D',100); z=tune(FOREST+1,s(18)-10,UPT_+WORK+UP2,('D','G','Bm','A'),94,94,wide=True,beat=12); line(z.t(1),cut(UPT_+UP2,z.n-1),'flute',80,1,z.q,60)
    # 18 a buffalo and a clarinet, no hurry; 19 the drum under the water, rising
    z=sec(s(18)-6,s(19)-6,18); line(z.t(0),cut([('D4',1),('F#4',.5),('E4',.5),('D4',1),('B3',1)],z.n),'clar',84,-1,z.q,60); [add(z.t(k),.3,'pizz',('D2','A2')[k%2],70) for k in range(z.n)]; pad(z.t(0),z.n*z.q,'D',44)
    add(F(s(19)-2),F(RISE-s(19)-4),'trem','A3',66); t=BOIL; g=9.
    while t<RISE-8: dagu(F(t),60+(t-BOIL)*.4,50); add(F(t),.3,'tuba','D2',70+(t-BOIL)*.3); t+=g; g=max(3.,g*.93)
    # 20 the same five notes, now upward, everything we have; three gongs when it is out
    crash(F(RISE),'D',96); z=sec(RISE+1,TOPF+2,13); q=cut(UPT_+[('F#5',1)],z.n); [line(z.t(0),q,i,v,o,z.q,60) for i,v,o in (('horn',98,0),('str',94,0),('trump',86,0),('tbone',84,-1),('choir',74,0))]; groove(z,0,z.n,96); [pad(z.t(2*i),1.95*z.q,c,66,'choir') for i,c in enumerate(ch(z,'G','A','D'))]
    crash(F(OUTF+4),'D',112); z=tune(TOPF+2,BACKF+2,UP2,('D','G'),98,96,wide=True,beat=12); [bell(TOPF+4*j,n,86,.5) for j,n in enumerate(('A5','D6','F#6','A6'))]
    # 21 on the hill: two pulls and it hangs; gold
    [(fat(F(f),('D3','A3')[j],98,.3),add(F(f),.5,'horn',('F#4','A4')[j],94)) for j,f in enumerate(HOIST)]; crash(F(LOCK),'D',104); z=tune(LOCK+1,s(22)-5,UPT_+UP2,('D','G','A','D'),92,88,wide=True,beat=12.5)
    # 22 the years go by: harp and celesta; today; a real stroke of the bell
    z=sec(s(22)-3,TODAY-3,14); harp(z,v=66); line(z.t(0),cut(UPT_,z.n),'oboe',84,0,z.q,60); [add(z.t(k*.5),.4,'cel',U5[5+(3*k)%7],62) for k in range(z.n*2)]; [pad(z.t(2*i),1.95*z.q,c,54,'choir') for i,c in enumerate(ch(z,'Bm','G','A'))]
    add(F(TODAY),F(HIT1-TODAY-4),'trem','A3',58); [bell(TODAY+4*j,U5[6+j],62+3*j,.3) for j in range(4)]; add(F(HIT1+3),F(ASK-HIT1+6),'choir','D4',58); add(F(HIT1+3),F(ASK-HIT1+6),'str','A4',56)
    # 23 and you? two bars of the climbing tune, the last step is missing; the bell answers
    z=sec(ASK-1,e(23)+2,14); line(z.t(0),cut([('D4',.5),('E4',.5),('F#4',.5),('A4',.5)],z.n),'marim',88,0,z.q,56); line(z.t(0),cut([('D4',.5),('E4',.5),('F#4',.5),('A4',.5)],z.n),'flute',74,1,z.q,60); [add(z.t(k),.25,'pizz',('D3','A3')[k%2],74) for k in range(z.n)]
    a=HIT2+5; add(F(a),F(NF_-a-3),'choir','E4',50); add(F(a),F(NF_-a-3),'str','A3',52); [add(F(a+3+7*j),.9,'cel',n,74-4*j) for j,n in enumerate(('A4','D5','E5','B5'))]
MUTE=[(SNAP-1,SNAP+.5),(THROW-3,THROW),(CLOTH-2.5,CLOTH-1),(HIT1-3,HIT1+1),(HIT2-6,HIT2+2),(THUMB-5,THUMB-2)]
RIDE=[(0,DOWN,-.3),(HALL+5,s(3)-4,.8),(SLIDE,LOAD-4,.5),(TILT,SINK+4,1.),(s(9),BOAT-4,-1.),(POP,HOME+4,.4),(POLE+6,KID-2,-1.),(KNOT[0]-8,THUMB-6,.7),(FOREST,s(18)-10,1.2),(s(18)-4,s(19)-4,-.9),(RISE,BACKF,1.4),(LOCK,s(22)-6,.8),(TODAY,HIT1-4,-.6),(ASK,HIT2-6,-.8)]
if __name__=='__main__': film(); finish(under=WET,mute=MUTE,ride=RIDE)
