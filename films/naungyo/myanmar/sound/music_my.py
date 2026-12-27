"""music_my.py: music of the Bayinnaung film (original). Same players as music6.py, new tunes: five notes only (D E F# A B, the colour of Burmese court music), pattala = marimba, small tuned gongs, hne = oboe, side drum and clapper.
Idea: the first tune is a cheeky victory fanfare over an army that has not fought yet; the same fanfare comes back in line 18, slow, wide and true."""
from score import *
from music5 import S,pk,dagu,block
from music6 import dum,tek,riq,zill,groove,lead,comp,crash,pad,fat,light
import music6; from line_my import *
U5=['D4','E4','F#4','A4','B4','D5','E5','F#5','A5','B5','D6','E6','F#6','A6']; D5=U5[::-1]
F1=[('D5',.5),('D5',.25),('E5',.25),('F#5',.5),('A5',.5),('B5',.5),('A5',.25),('F#5',.25),('A5',.75),('-',.25)]
F2=[('B5',.5),('D6',.25),('B5',.25),('A5',.5),('F#5',.5),('E5',.25),('F#5',.25),('E5',.25),('D5',.25),('E5',.75),('-',.25)]
G1=[('A5',.75),('B5',.25),('D6',.5),('B5',.5),('A5',.25),('F#5',.25),('E5',.25),('F#5',.25),('A5',.5),('D5',.5)]
G2=[('D5',.5),('F#5',.25),('E5',.25),('D5',.5),('B4',.5),('A4',.25),('B4',.25),('D5',.25),('E5',.25),('D5',1)]
F=lambda f:f/30
def cut(q,beats):
    o=[];b=0
    for n,d in q*3:
        if b>=beats-.01: break
        o.append((n,min(d,beats-b))); b+=d
    return o
def sec(a,b,beat=14.5): return S(a,b,max(1,round((b-a)/beat)))
ch=lambda z,*c: (list(c)*12)[:max(1,int(z.n//2))]
def pat(z,q,v=62,o=0):
    """pattala: the tune in running half notes, both hands an octave apart"""
    t=z.t(0)
    for n,d in q:
        if n!='-':
            for k in range(max(1,round(d/.25))): add(t+k*.25*z.q,.2,'marim',nt(n)+12*o+(0 if k%2==0 else -12),v-(8 if k%2 else 0),40)
        t+=d*z.q
def tune(a,b,q,cs=('D','Bm','D','A'),v=86,g=84,o=0,wide=False,beat=14.5):
    z=sec(a,b,beat); q=cut(q,z.n); lead(z.t(0),q,z.q,v,o); pat(z,q,56); comp(z,0,ch(z,*cs),64); groove(z,0,z.n,g)
    if wide: line(z.t(0),q,'str',80,o,z.q,40); line(z.t(0),q,'horn',72,o-1,z.q,84); line(z.t(0),q,'trump',62,o-1,z.q,56); [pad(z.t(2*i),1.95*z.q,c,50,'choir') for i,c in enumerate(ch(z,*cs))]
    return z
def low(a,b,ns=('D3','D3','F3','E3'),v=78,beat=13,g=70):
    """the big army: heavy feet, minor third"""
    z=sec(a,b,beat); [(add(z.t(k),z.q*.55,'tuba',nt(ns[k%len(ns)])-12,v),add(z.t(k),z.q*.55,'bassn',ns[k%len(ns)],v-6),add(z.t(k),z.q*.4,'tbone',ns[k%len(ns)],v-16),dagu(z.t(k),v,50)) for k in range(z.n)]; g and groove(z,0,z.n,g,False); return z
def film():
    # 0 the seal comes down on the first word: fanfare at once; 1 the other bank: low brass, a shaky trill
    [pk(F(1+2*k),n,72+4*k,.4,.35+.08*k,.7) for k,n in enumerate(('A5','F#5','E5','D5')) if 1+2*k<HIT-1]; crash(F(HIT),'D',102); tune(HIT+7,THROW-2,F1+F2,v=94,g=88,beat=13.5)
    z=sec(THROW,s(1)-2,10); [light(z.t(k),n,74,.2) for k,n in enumerate(('A5','B5','D6','E6')[:z.n])]
    low(s(1),s(2)-5); add(F(pc(1,1)),F(s(2)-8-pc(1,1)),'trem','D4',54); add(F(pc(1,1)),F(s(2)-8-pc(1,1)),'trem','F4',50); add(F(e(1)),.3,'clar','G#4',72); add(F(e(1)+6),.35,'clar','A4',70)
    # 2 the officers: waddle, then three wrong notes; 3 his name, pomp
    z=tune(s(2)-1,EYE-3,F1,v=82,g=74,beat=13)
    for f,n,m_,l in ((EYE,'A4','F#3',.24),(EYE+8,'G#4','F3',.28)): add(F(f),l,'mute',n,84); add(F(f),l,'bassn',m_,86); add(F(f),l*.8,'tuba',nt(m_)-12,68)
    z=sec(pc(2,2)-1,s(3)-4,11); [(add(z.t(k),.2,'pizz',n,72),block(z.t(k+.5),48)) for k,n in enumerate((('D4','F4')*6)[:z.n])]
    z=sec(s(3)-1,PLN-3,13.5); q=cut([('D4',.75),('D4',.25),('F#4',.5),('A4',.5),('B4',.5),('A4',.5),('D5',1)],z.n); line(z.t(0),q,'trump',80,0,z.q,50); line(z.t(0),q,'horn',76,-1,z.q,76); comp(z,0,ch(z,'D','G'),62); groove(z,0,z.n,76); crash(F(PLN),'D',94); z=sec(PLN+7,s(4)-2,13); z.n>0 and pat(z,cut(G2,z.n),62)
    # 4 one small tune, then eight blocks fall in, each a step lower
    z=sec(s(4),POP[0]-3,12.5); pat(z,cut(F1,z.n),66,1); [(tek(z.t(k),50),add(z.t(k),.2,'pizz',('D4','A3')[k%2],66)) for k in range(z.n)]
    for k,f in enumerate(POP): fat(F(f),('D4','B3','A3','F#3','E3','D3','B2','A2')[k],76+2*k,.22); dagu(F(f),70+4*k,50)
    # 5 elephants in step; the guns; 6 the palace: gongs, harp, choir
    low(s(5),SHOT-7,('D3','F3','E3','C3'),84,12.5,76); crash(F(SHOT),'Dm',96); low(SHOT+9,s(6)-9,('F3','E3'),74,12.5,60)
    z=sec(s(6)-6,s(7)-5,16); crash(F(s(6)-6),'D',82); q=cut([('D5',1),('E5',.5),('F#5',.5),('A5',1),('B5',.5),('A5',.5),('F#5',1),('E5',1),('D5',1)],z.n); line(z.t(0),q,'flute',78,0,z.q,60); line(z.t(0),q,'str',72,-1,z.q,44); [pad(z.t(2*i),1.95*z.q,c,54,'choir') for i,c in enumerate(ch(z,'D','G','Bm','A'))]; [add(z.t(k*.5),.4,'harp',('D4','A4','F#4','B4')[k%4],56) for k in range(int(z.n*2))]; [dagu(z.t(k),58,50) for k in range(0,z.n,2)]
    # 7 he writes, the seal, the fanfare again (cheeky, high)
    z=sec(s(7)-2,STAMP-3,12); [(add(z.t(k),.2,'pizz',n,70),block(z.t(k+.5),50)) for k,n in enumerate((('D4','F#4','A4','B4')*3)[:z.n])]; crash(F(STAMP),'D',92); z=tune(STAMP+7,s(8)-3,F1+F2,v=86,g=80,beat=13.5)
    # 8 fear: half steps down, tremolo; 9 the fire: lullaby on the flute, calm
    z=sec(s(8),s(9)-5,13); [(add(z.t(k),z.q*.7,'bassn',nt('D3')-k%6,80),add(z.t(k),z.q*.7,'tuba',nt('D2')-k%6,72)) for k in range(z.n)]; add(F(DARK),F(s(9)-8-DARK),'trem','D4',62); add(F(DARK),F(s(9)-8-DARK),'trem','G#4',58); pad(F(DARK),F(s(9)-8-DARK),'Bdim',56); dagu(F(pc(8,2)),84,50); dagu(F(pc(8,3)),88,50)
    z=sec(s(9)-2,s(10)-4,17); q=cut([('A5',1),('B5',.5),('A5',.5),('F#5',1),('E5',.5),('D5',.5),('E5',1),('F#5',.5),('A5',.5),('D5',1)],z.n); line(z.t(0),q,'flute',80,0,z.q,60); line(z.t(0),q,'str',72,-1,z.q,44); [pad(z.t(2*i),1.95*z.q,c,48) for i,c in enumerate(ch(z,'D','G','D','A'))]; [add(z.t(k*.5),.4,'harp',('D4','A4','F#4','A4')[k%4],54) for k in range(int(z.n*2))]; light(F(PAT),'D6',80,.5)
    # 10 the ghosts: glockenspiel and clarinet tiptoe, a shrug
    z=sec(s(10)-1,GR-4,12); [(add(z.t(k*.5),.2,'glock',n,62),add(z.t(k*.5),.2,'pizz',nt(n)-24,64)) for k,n in enumerate((('D6','F6','A5','G#5')*4)[:z.n*2])]; crash(F(GR),'Bdim',78)
    z=sec(GR+8,s(11)-5,12.5); line(z.t(0),cut([('A4',.5),('F#4',.5),('E4',.5),('F#4',.5),('D4',1)],z.n),'clar',82,0,z.q,56); [(tek(z.t(k),46),add(z.t(k),.2,'pizz',('D4','A3')[k%2],64)) for k in range(z.n)]
    # 11 over the river, wide; 12 the buffalo: the same tune half asleep
    crash(F(s(11)-2),'D',96); tune(s(11)-1,WADE-3,G1+G2,('D','G','Bm','A'),90,86,wide=True)
    z=sec(WADE-1,s(13)-7,16); line(z.t(0),cut([('F#4',.75),('E4',.25),('D4',.5),('B3',.5),('D4',1),('E4',.5),('D4',.5)],z.n),'bassn',82,0,z.q,56); line(z.t(0),cut(G1,z.n),'flute',66,0,z.q,70); [(add(z.t(k),.4,'harp',('D3','A3')[k%2],64),add(z.t(k+.5),.3,'marim','F#4',50)) for k in range(z.n)]
    # 13 the order: roll and one word; 14 five rafts, five steps down; 15 the empty river, then a turn of the head
    z=sec(s(13)-1,ORDER-9,12.5); groove(z,0,z.n,78); line(z.t(0),cut([('D4',.75),('D4',.25),('A4',1),('B4',.5),('A4',.5)],z.n),'horn',80,0,z.q,60); [pad(z.t(2*i),1.95*z.q,c,50) for i,c in enumerate(ch(z,'D','Bm'))]; roll(F(ORDER-9),F(ORDER-1),30,84); crash(F(ORDER),'Bm',98); add(F(ORDER+4),F(BRK[0]-ORDER-8),'trem','B3',62); add(F(ORDER+4),F(BRK[0]-ORDER-8),'trem','F4',58)
    for k,f in enumerate(BRK): crash(F(f),'D5' if k%2 else 'Bm',84 if k else 100); fat(F(f),('B3','A3','F#3','E3','D3')[k],84,.3)
    a,b=BRK[-1]+9,s(15)-3; b-a>12 and add(F(a),F(b-a),'trem','D4',50)
    z=sec(s(15),TURN-2,17); [pad(z.t(2*i),1.95*z.q,c,54) for i,c in enumerate(ch(z,'Bm','Em'))]; line(z.t(0),cut([('F#5',1),('E5',.5),('D5',.5),('B4',2)],z.n),'oboe',80,0,z.q,60); dum(z.t(0),60)
    z=sec(TURN,s(16)-2,12.5); [(dagu(z.t(k),64+5*k,50),dum(z.t(k+.5),56+4*k)) for k in range(z.n)]; [add(z.t(k),z.q*.9,'horn',U5[min(9,k)],66+4*k) for k in range(z.n)]; [add(z.t(k),z.q*.9,'str',U5[min(9,k)],62+4*k) for k in range(z.n)]
    # 16 the charge: everything runs; 17 the hit, the wide tune; the buffalo walks through
    crash(F(s(16)),'D',98); z=tune(s(16)+1,HITF-9,F1+F2,('D','D','G','A'),92,96,beat=11.5); [dagu(z.t(k),74+3*k,50) for k in range(z.n)]; [add(z.t(k*.5),z.q*.3,'tbone',('D3','A3')[k%2],68) for k in range(z.n*2)]
    crash(F(HITF),'D',108); tune(HITF+7,COW-2,G1+G2,('D','G','Bm','A'),92,92,wide=True,beat=12.5); z=sec(COW,s(18)-6,14); z.n>0 and (line(z.t(0),cut([('F#4',.75),('E4',.25),('D4',.5),('B3',.5),('D4',1)],z.n),'bassn',84,0,z.q,56),[(add(z.t(k),.3,'pizz',('D3','A3')[k%2],70),tek(z.t(k+.5),46)) for k in range(z.n)])
    # 18 the same fanfare, slow and true; 19 gongs and court; the plate; 20 the cell, up to the top
    crash(F(s(18)-3),'D',90); z=sec(s(18)-1,s(19)-7,17); q=cut(F1+F2,z.n); line(z.t(0),q,'trump',84,0,z.q,56); line(z.t(0),q,'horn',80,-1,z.q,80); line(z.t(0),q,'str',84,0,z.q,40); [pad(z.t(2*i),1.95*z.q,c,58,'choir') for i,c in enumerate(ch(z,'D','G','D','A'))]; groove(z,0,z.n,86); pat(z,q,60)
    z=sec(s(19)-4,DROP-10,15); crash(F(s(19)-4),'D',86); q=cut([('D5',1),('F#5',.5),('A5',.5),('B5',1),('A5',.5),('F#5',.5),('E5',1),('A5',1)],z.n); line(z.t(0),q,'oboe',82,0,z.q,60); line(z.t(0),q,'str',76,-1,z.q,44); [pad(z.t(2*i),1.95*z.q,c,54,'choir') for i,c in enumerate(ch(z,'D','G','Bm','A'))]; comp(z,0,ch(z,'D','G','Bm','A'),58); pat(z,q,54); roll(F(DROP-16),F(DROP-1),28,86)
    crash(F(DROP),'D',108); tune(DROP+6,s(20)-4,G1+G2,('D','G'),92,88,wide=True,beat=13.5)
    [pk(F(s(20)+4*k),n,72+3*k,.4,.35+.05*k,.7) for k,n in enumerate(('D5','F#5','A5'))]; z=sec(s(20)+12,e(20)-1,11); z.n>0 and [(add(z.t(k),.2,'pizz',('D4','A3')[k%2],66),tek(z.t(k),46)) for k in range(z.n)]; a,b=e(20),NF_-14; m=max(4,min(9,int((b-a)/3))); [(light(F(a+(b-a)*k/m),U5[3+k],72+3*k,.2),dum(F(a+(b-a)*k/m),60+3*k)) for k in range(m)]; crash(F(b),'D',100); pad(F(b),.42,'D',66); light(F(b),'D6',92,.4)
MUTE=[(HIT-3,HIT-.5),(EYE-3,EYE-.5),(ORDER-1.5,ORDER-.5),(HITF-6,HITF-.5)]
RIDE=[(HIT,s(1),.6),(s(9),s(10),-.6),(s(11),s(12),.7),(s(12),s(13),-.4),(BRK[0],s(15),.5),(s(15),TURN,-.6),(s(16),s(18)-4,1.),(DROP,s(20),.9),(e(20),NF_,.6)]
if __name__=='__main__': film(); finish(mute=MUTE,ride=RIDE)
