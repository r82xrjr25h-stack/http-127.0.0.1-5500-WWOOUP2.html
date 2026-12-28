"""music_my.py: music of the golden-letter film (original).
Idea: the letter has its own tune: it climbs two steps, stops and listens, like somebody who has asked a question. The king plays it large on brass and pattala, the ship carries it over the sea in horns, George plays it on a harpsichord and is bored before the end, the library loses it in a music box that runs down. 'It is Burmese' gives it back whole. At the very end it is asked once more, slowly, and nobody answers: the last note stays open."""
from music_tools import *
L1=[('A4',.5),('D5',.5),('E5',.75),('F#5',.25),('A5',1),('F#5',1)]
L2=[('E5',.5),('F#5',.5),('A5',.75),('B5',.25),('A5',.5),('F#5',.5),('E5',.5),('D5',.5)]
harp=lambda z,ns=('D4','A4','F#4','B4'),v=58: [add(z.t(k*.5),.4,'harp',ns[k%4],v) for k in range(int(z.n*2))]
tickt=lambda z,v=52: [(block(z.t(k),v),block(z.t(k+.5),v-16)) for k in range(z.n)]
bell=lambda f,n,v=74,d=.5: light(F(f),n,v,d)
def hp(z,q,v=84,o=0):
    """George's harpsichord: tune with a small broken bass"""
    line(z.t(0),cut(q,z.n),'hpsi',v,o,z.q,62); [(add(z.t(k),.2,'hpsi',('D3','A3','F#3','A3')[k%4],v-18),add(z.t(k+.5),.16,'hpsi',('F#3','D4','A3','D4')[k%4],v-26)) for k in range(z.n)]
def film():
    # 0 gold and fire: one low string note, small bells for the letters; the face: brass and pattala
    add(F(0),F(FACE+4),'trem','D3',70); add(F(0),F(FACE+4),'trem','A3',58); add(F(0),F(FACE+2),'choir','D4',50); [bell(f,n,62+3*k,.3) for k,(f,n) in enumerate(((3,'D6'),(9,'A5'),(15,'E6'),(21,'F#6'),(26,'A6')))]; crash(F(FACE),'D',98); z=tune(FACE+1,s(1)-7,L1+L2,('D','G'),88,84,wide=True,beat=12)
    # 1 rubies: the pattala runs up while they land; the last one is a bell of its own
    [light(F(f),U5[2+k%11],64+k%12*2,.18) for k,f in enumerate(RUB[::2])]; z=sec(s(1)-4,LASTR-4,12); [(add(z.t(k),.3,'pizz',('D3','A3','B3','A3')[k%4],76),tek(z.t(k+.5),50)) for k in range(z.n)]; fat(F(LASTR),'D4',84,.3); bell(LASTR+3,'A6',88,.6)
    # 2 his name; 3 the golden globe turns, George pops out with a harpsichord flourish
    add(F(s(2)-4),F(8),'trem','A3',66); crash(F(NAME),'D',108); z=tune(NAME+1,s(3)-7,L1+L2,('D','A'),94,92,wide=True,beat=12)
    z=sec(s(3)-3,GEO-3,12); harp(z,v=66); line(z.t(0),cut(L1,z.n),'str',82,0,z.q,46); pad(z.t(0),z.n*z.q,'G',54,'choir'); fat(F(GEO),'A3',84,.25); [add(F(GEO+2+2*k),.16,'hpsi',n,86) for k,n in enumerate(('D5','E5','F#5','A5','D6'))]; z=sec(GEO+13,s(4)-6,11); z.n>0 and hp(z,[('F#5',.5),('A5',.5),('E5',.5),('D5',.5)],78)
    # 4 roll it, push it, close it; 5 trunk to hand: tuba and flute; 6 the long sea
    z=tune(s(4)-2,LID-3,L2+L1,('Bm','G','D','A'),86,84,beat=13); fat(F(LID),'D3',94,.3); bell(LID+4,'D6',80)
    z=sec(s(5)-3,GIVE-4,14); line(z.t(0),cut(L1+L2,z.n),'flute',86,0,z.q,60); [(add(z.t(k),z.q*.5,'tuba',('D2','A2','B2','A2')[k%4],86),add(z.t(k+.5),z.q*.25,'bassn',('F#3','D3','D3','E3')[k%4],70),dum(z.t(k),54)) for k in range(z.n)]; [pad(z.t(2*i),1.95*z.q,c,50) for i,c in enumerate(ch(z,'D','G','Bm','A'))]; crash(F(GIVE),'D',88)
    crash(F(s(6)-1),'Bm',100); z=ride(s(6),STORM+13,L1,('Bm','G'),92,12); add(F(STORM),F(YR[1]-STORM+6),'trem','F#3',72); [dagu(F(STORM+4*k),78,50) for k in range(3)]; crash(F(YR[1]),'D',90); z=sec(YR[1]+2,s(7)-7,13); line(z.t(0),cut(L2+L1,z.n),'horn',86,0,z.q,76); line(z.t(0),cut(L2+L1,z.n),'str',84,0,z.q,44); [pad(z.t(2*i),1.95*z.q,c,56,'choir') for i,c in enumerate(ch(z,'D','G'))]; harp(z); [add(F(YR[2]+1+5*k),.9,'tbell',n,66) for k,n in enumerate(('D4','A4'))]
    # 7 a minuet for one bored king; the plate; the cobweb: a clock and one long note
    z=sec(s(7)-3,FEAST-3,13); hp(z,L1+L2,90); [pad(z.t(2*i),1.95*z.q,c,40) for i,c in enumerate(ch(z,'D','A'))]; [add(F(FEAST+2*k),.16,'hpsi',n,88) for k,n in enumerate(('A5','F#5','D5','B4','A4'))]; z=sec(WEB,s(8)-5,14); tickt(z,60); add(F(WEB),F(s(8)-WEB-6),'str','D5',50); add(F(WEB+12),.5,'mute','G#4',78); add(F(WEB+21),.8,'mute','E4',78)
    # 8 at a gallop; 9 tiptoe in the library, the stamp; 10 silence, then the jaw
    crash(F(s(8)-1),'D',92); z=ride(s(8),s(9)-9,L1+L2,('D','G','Bm','A'),90,11)
    z=sec(s(9)-2,PEN-2,14); [(add(z.t(k),.25,'pizz',('B2','F#3')[k%2],82),block(z.t(k+.5),44)) for k in range(z.n)]; line(z.t(0),cut([('B4',.5),('D5',.5),('F#5',.5),('E5',.5),('D5',.5),('C#5',.5),('B4',1)],z.n),'bassn',88,-1,z.q,56); z=sec(PEN,STAMP-5,12); [(add(z.t(k*.5),.12,'pizz',U5[4+k%6],70),k%2==0 and add(z.t(k*.5),.3,'clar',U5[4+k%6],70)) for k in range(z.n*2)]; fat(F(STAMP),'B2',108,.4); crash(F(STAMP),'Bm',88)
    add(F(s(10)-2),F(JAW-s(10)-4),'trem','G#4',58); add(F(JAW+1),.5,'mute','C5',96); add(F(JAW+9),.5,'mute','G#4',92); add(F(JAW+17),1.,'mute','D4',94); add(F(JAW+1),.4,'tuba','G#2',92); add(F(JAW+17),.7,'tuba','D2',96)
    # 11 the tune alone at sunset; 12 a small bright fanfare for a small bright king
    z=sec(s(11)-4,DOOR-7,17); line(z.t(0),cut(L1+L2,z.n),'oboe',84,0,z.q,60); harp(z,('D4','A4','B4','F#4'),54); [pad(z.t(2*i),1.95*z.q,c,50) for i,c in enumerate(ch(z,'Bm','G','D','A'))]; [add(z.t(2*k),z.q*1.2,'tuba',('B1','G2')[k%2],70) for k in range(z.n//2)]
    crash(F(DOOR+2),'D',98); z=sec(DOOR+4,s(13)-6,12); line(z.t(0),cut(L1+L2,z.n),'trump',80,0,z.q,60); hp(z,L1+L2,76); line(z.t(0),cut(L1+L2,z.n),'picc',66,0,z.q,70); groove(z,0,z.n,78)
    # 13 push, push, push; crumpled; 14 the lights go: a music box that runs down
    for k,f in enumerate(PU[:3]): fat(F(f),('D3','E3','F#3')[k],88+4*k,.3); [add(F(f-6+2*j),.14,'pizz',U5[3+k+j],74) for j in range(3)]
    crash(F(PU[3]),'Bm',90); add(F(PU[3]+3),.5,'mute','G#4',86); add(F(PU[3]+11),.6,'mute','E4',84); z=sec(s(13)-1,PU[0]-7,8); [add(z.t(k),.14,'pizz','D4',70) for k in range(z.n)]
    t=s(14)-5; add(F(t),F(s(15)-t-8),'str','B3',56); add(F(t),F(s(15)-t-8),'str','F#4',46); g=5.
    for n in ('A5','D6','E6','F#6','A6','F#6','E6','D6','B5'):
        if t>s(15)-12: break
        add(F(t),.6,'musicbox',n,80); t+=g; g*=1.12
    # 15 five fanfares, each one step higher; palaces fall down the scale; a lullaby in the safe
    for k,f in enumerate(KINGS): c_=('D','G','A','Bm','D')[k]; fat(F(f),('D4','E4','F#4','A4','B4')[k],86+3*k,.2); add(F(f),.2,'trump',('A4','B4','D5','E5','F#5')[k],88); add(F(f+3),.16,'trump',('D5','E5','F#5','A5','B5')[k],92); dum(F(f),70)
    crash(F(P1),'Bm',98); [dagu(F(f),84,50) for f in PALF]; [(add(F(P1+3+2*k),.3,'marim',D5[k%14],78-k),k%2==0 and add(F(P1+3+2*k),.5,'str',D5[k%14],70-k)) for k in range(12)]
    z=sec(P2-2,CLOSE-5,15); [add(z.t(k*.5),.5,'cel',n,74) for k,n in enumerate((('F#5','A5','D5','E5','F#5','D5','B4','A4')*3)[:z.n*2])]; [pad(z.t(2*i),1.95*z.q,c,46,'choir') for i,c in enumerate(ch(z,'D','G'))]; fat(F(CLOSE),'D2',90,.5)
    # 16 a crack of light, a face
    add(F(OPEN),F(FOUND-OPEN-3),'trem','A4',60); add(F(OPEN),F(FOUND-OPEN-3),'choir','D4',56); [bell(OPEN+3+4*k,U5[3+k],58+4*k,.3) for k in range(7)]; crash(F(FOUND),'D',104); bell(FOUND+4,'A6',84); z=sec(FOUND+3,s(17)-5,12); line(z.t(0),cut(L1,z.n),'horn',84,0,z.q,70); line(z.t(0),cut(L1,z.n),'str',84,0,z.q,46)
    # 17 the magnifier walks; not Indian (stop); Burmese: the whole tune
    z=sec(s(17)-2,NOTIN-3,12); [(add(z.t(k),.25,'pizz',('D3','A3')[k%2],78),add(z.t(k+.5),.2,'marim',U5[4+(3*k)%7],64),block(z.t(k+.5),40)) for k in range(z.n)]; line(z.t(0),cut([('F#4',.5),('A4',.5),('E4',.5),('F#4',.5),('D4',1),('E4',1)],z.n),'clar',84,0,z.q,60); add(F(NOTIN+2),.4,'mute','G#4',84); add(F(NOTIN+10),.5,'mute','D4',84); add(F(NOTIN+18),F(BUR-NOTIN-21),'trem','A4',62)
    crash(F(BUR),'D',112); [fat(F(BUR+4*k),n,92,.3) for k,n in enumerate(('D4','F#4','A4'))]; z=tune(BUR+1,s(18)-5,L1+L2,('D','G'),94,94,wide=True,beat=13)
    # 18 low over shining letters; the dream: brass and harpsichord play it together; five words, five gongs
    z=sec(s(18)-3,DREAM-2,13); harp(z,v=60); pad(z.t(0),z.n*z.q,'G',56,'choir'); line(z.t(0),cut([('B4',1),('D5',1)],z.n),'str',72,0,z.q,46)
    crash(F(SHAKE),'D',96); z=tune(SHAKE+1,s(19)-9,L1+L2,('D','G','Bm','A'),90,90,wide=True,beat=12.5); hp(z,L1+L2,80); [bell(f,n,84,.5) for f,n in zip(WORDS,('D5','E5','F#5','A5','D6'))]
    # 19 seen, 1758: small and close; the trunk; 20 once more, slowly, and the question stays open
    z=sec(s(19)+6,PAT-3,16); line(z.t(0),cut([('A4',.5),('D5',.5),('E5',1),('D5',.5),('B4',.5),('A4',1)],z.n),'oboe',84,0,z.q,60); harp(z,('D4','A4','B4','F#4'),52); [pad(z.t(2*i),1.95*z.q,c,48) for i,c in enumerate(ch(z,'Bm','G','D','A'))]; z=sec(PAT,s(20)-7,15); line(z.t(0),cut([('F#5',.5),('A5',.5),('F#5',.5),('E5',.5),('D5',1)],z.n),'flute',84,0,z.q,60); harp(z,v=54); pad(z.t(0),z.n*z.q,'D',50)
    z=sec(s(20)-3,SEA-2,17); line(z.t(0),cut(L1,z.n),'horn',82,0,z.q,74); line(z.t(0),cut(L1,z.n),'str',84,0,z.q,46); line(z.t(0),cut(L1,z.n),'marim',74,0,z.q,56); [pad(z.t(2*i),1.95*z.q,c,58,'choir') for i,c in enumerate(ch(z,'D','G','Bm','A'))]; harp(z); crash(F(BOARD),'D',84)
    a=SEA; [(add(F(a+k*8),.9,'cel',n,78-3*k),add(F(a+k*8),.8,'harp',n,64)) for k,n in enumerate(('A4','D5','E5','F#5'))]; pad(F(a),F(NF_-a-4),'A',50); add(F(a),F(NF_-a-4),'choir','E4',46); add(F(a),F(NF_-a-4),'str','A3',50); bell(NF_-14,'E6',70,.6)
MUTE=[(GEO-1,GEO+.5),(WEB-6,WEB),(STAMP-3,STAMP-.5),(s(10)-5,s(10)-2),(CLOSE-3,CLOSE-.5),(NOTIN-2,NOTIN+1.5),(BUR-3,BUR-.5)]
RIDE=[(0,FACE,-.4),(FACE,s(1),.6),(NAME,s(3),.9),(s(4),LID,.1),(s(6),s(7)-4,1.),(WEB,s(8)-3,-1.2),(s(8),s(9)-6,.8),(s(9),STAMP,-.6),(s(10),JAW,-.8),(s(11),DOOR-4,-.3),(s(14),s(15)-6,-.9),(P1,P2,.6),(P2,CLOSE,-1.),(OPEN,FOUND,-.4),(FOUND,s(17)-3,.8),(s(17),NOTIN,-.7),(BUR,s(18),1.1),(SHAKE,s(19)-6,1.),(s(19),s(20)-4,-.6),(s(20),SEA,.6),(SEA,NF_,.4)]
if __name__=='__main__': film(); finish(mute=MUTE,ride=RIDE)
