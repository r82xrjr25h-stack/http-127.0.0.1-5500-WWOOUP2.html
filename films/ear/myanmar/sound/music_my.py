"""music_my.py: music of the ear-piercing film (original). Same players as music6.py, new tunes: five notes only (D E F# A B, the colour of Burmese court music), pattala = marimba, small tuned gongs, hne = oboe, side drum and clapper.
Idea: the needle is two high bells a step apart that cannot keep still; the young king is a light dancing tune (K). The night ride is the same five notes from B, dark and fast (N). When the army is pierced, K and N sound together."""
from score import *
from music5 import S,pk,dagu,block
from music6 import dum,tek,riq,zill,groove,lead,comp,crash,pad,fat,light
import music6; from line_my import *
U5=['D4','E4','F#4','A4','B4','D5','E5','F#5','A5','B5','D6','E6','F#6','A6']; D5=U5[::-1]
K1=[('A5',.5),('F#5',.25),('A5',.25),('B5',.5),('D6',.5),('A5',.25),('B5',.25),('A5',.25),('F#5',.25),('E5',.5),('F#5',.5)]
K2=[('A5',.5),('F#5',.25),('A5',.25),('B5',.5),('D6',.5),('E6',.25),('D6',.25),('B5',.25),('A5',.25),('D6',.75),('-',.25)]
N1=[('B4',.5),('B4',.25),('D5',.25),('F#5',1),('E5',.5),('D5',.25),('E5',.25),('B4',1)]
N2=[('F#5',.5),('F#5',.25),('A5',.25),('B5',1),('A5',.5),('F#5',.25),('E5',.25),('F#5',1)]
F1=[('D5',.5),('D5',.25),('E5',.25),('F#5',.5),('A5',.5),('B5',.5),('A5',.25),('F#5',.25),('A5',.75),('-',.25)]     # the fanfare of the film before: it belongs to Bayinnaung
F=lambda f:f/30
def cut(q,beats):
    o=[];b=0
    for n,d in q*4:
        if b>=beats-.01: break
        o.append((n,min(d,beats-b))); b+=d
    return o
def sec(a,b,beat=14.5): return S(a,b,max(1,round((b-a)/beat)))
ch=lambda z,*c: (list(c)*12)[:max(1,int(z.n//2))]
def pat(z,q,v=62,o=0):
    t=z.t(0)
    for n,d in q:
        if n!='-':
            for k in range(max(1,round(d/.25))): add(t+k*.25*z.q,.2,'marim',nt(n)+12*o+(0 if k%2==0 else -12),v-(8 if k%2 else 0),40)
        t+=d*z.q
def tune(a,b,q,cs=('D','Bm','D','A'),v=86,g=84,o=0,wide=False,beat=14.5):
    z=sec(a,b,beat); q=cut(q,z.n); lead(z.t(0),q,z.q,v,o); pat(z,q,56); comp(z,0,ch(z,*cs),64); groove(z,0,z.n,g)
    if wide: line(z.t(0),q,'str',80,o,z.q,40); line(z.t(0),q,'horn',72,o-1,z.q,84); line(z.t(0),q,'trump',62,o-1,z.q,56); [pad(z.t(2*i),1.95*z.q,c,50,'choir') for i,c in enumerate(ch(z,*cs))]
    return z
def low(a,b,ns=('B2','B2','D3','C#3'),v=78,beat=13,g=70):
    z=sec(a,b,beat); [(add(z.t(k),z.q*.55,'tuba',nt(ns[k%len(ns)])-12,v),add(z.t(k),z.q*.55,'bassn',ns[k%len(ns)],v-6),add(z.t(k),z.q*.4,'tbone',ns[k%len(ns)],v-16),dagu(z.t(k),v,50)) for k in range(z.n)]; g and groove(z,0,z.n,g,False); return z
def shiver(a,b,hi='A6',lo='F#6',v=52,step=2.6):
    """the needle: two high bells that cannot keep still"""
    n=int((b-a)/step); [(add(F(a+k*step),.16,'glock',hi if k%2 else lo,v+8*(k%4==0)),k%4==0 and add(F(a+k*step),.2,'pizz',nt(lo)-24,46)) for k in range(n)]
def ride(a,b,q,cs=('Bm','Bm','G','A'),v=88,beat=11,brass=True,g=92):
    """hoofs: long-short-short under a big line"""
    z=sec(a,b,beat); m=cut(q,z.n); line(z.t(0),m,'horn',v-6,0,z.q,76); line(z.t(0),m,'str',v-6,0,z.q,42); brass and line(z.t(0),m,'trump',v-20,0,z.q,56); C_=ch(z,*cs); groove(z,0,z.n,g)
    for k in range(z.n):
        c=C_[min(len(C_)-1,k//2)]; r=dict(Bm='B2',G='G2',A='A2',D='D3',Em='E2')[c]
        for u,w in ((0,1),(.5,.72),(.75,.8)): add(z.t(k+u),z.q*.22,'pizz',r,int(74*w),46); add(z.t(k+u),z.q*.2,'marim',nt(r)+12,int(56*w),60)
        dagu(z.t(k),70 if k%2==0 else 56,50)
    return z
def film():
    # 0 a needle and two bells; the camera climbs, the drum counts the enemies; 1 above it all the tune, wide, then nothing: he does not blink; 2 the old hands
    crash(F(2),'D',84); shiver(3,pc(0,2)-2); [pad(F(3),F(pc(0,2)),'D',46)]; z=sec(pc(0,2),R1-4,11.5); [(dagu(z.t(k),58+5*k,50),tek(z.t(k+.5),46+4*k)) for k in range(z.n)]; line(z.t(0),cut([('D4',1),('E4',1),('F#4',1),('A4',1),('B4',1),('D5',1)],z.n),'str',74,0,z.q,44); line(z.t(0),cut([('D4',1),('E4',1),('F#4',1),('A4',1),('B4',1),('D5',1)],z.n),'horn',66,0,z.q,70); roll(F(R1-14),F(R1-2),30,84)
    crash(F(R1),'Bm',102); z=sec(R1+4,R2-3,12); q=cut(K2,z.n); line(z.t(0),q,'trump',84,0,z.q,56); line(z.t(0),q,'str',84,0,z.q,40); [pad(z.t(2*i),1.95*z.q,c,58,'choir') for i,c in enumerate(ch(z,'Bm','G'))]; groove(z,0,z.n,84)
    add(F(R2+3),F(s(2)-R2-8),'str','A5',50); light(F(R2+16),'D6',74,.3)
    shiver(s(2)-1,e(2)-2,'G#6','F#6',56,2.2); z=sec(s(2)-1,s(3)-7,13); [(add(z.t(k),z.q*.4,'bassn',('F#3','D3','E3','B2')[k%4],80),add(z.t(k+.5),z.q*.25,'clar',('A4','B4','G#4','A4')[k%4],70)) for k in range(z.n)]; add(F(G2M+2),.5,'mute','C4',84); add(F(G2M+14),.6,'mute','A3',82)
    # 3 the boy: the dancing tune, the ball on the beat; name; shot
    tune(s(3)-3,NAME+5,K1,v=90,g=84,beat=16); crash(F(NAME+7),'D',98); tune(NAME+10,SHOOT-2,K1+K2,v=90,g=86,beat=13); [light(F(SHOOT+2+3*k),U5[6+k],72+2*k,.2) for k in range(7)]; add(F(SHOOT+26),.3,'tuba','D2',92); add(F(SHOOT+27),.3,'bassn','A2',84)
    # 4 please stay at home: worried reeds; the golden hall in harps; 5 no … and he points
    z=sec(s(4),pc(4,1)-2,12); [(add(z.t(k),z.q*.4,'clar',('A4','G#4','A4','F#4')[k%4],76),add(z.t(k+.5),z.q*.3,'bassn',('F#3','D3')[k%2],72)) for k in range(z.n)]
    z=sec(pc(4,1),s(5)-6,14); q=cut([('F#5',1),('A5',.5),('B5',.5),('D6',1),('B5',.5),('A5',.5),('F#5',1),('E5',1)],z.n); line(z.t(0),q,'flute',78,0,z.q,60); line(z.t(0),q,'str',70,-1,z.q,44); [pad(z.t(2*i),1.95*z.q,c,50,'choir') for i,c in enumerate(ch(z,'D','G','Bm','A'))]; [add(z.t(k*.5),.4,'harp',('D4','A4','F#4','B4')[k%4],56) for k in range(int(z.n*2))]; [tek(z.t(k+.5),40) for k in range(z.n)]
    [(add(F(pc(5,1)+d),.25,'mute',n,84),add(F(pc(5,1)+d),.25,'bassn',m,84)) for d,n,m in ((0,'A4','D3'),(9,'E4','A2'))]; crash(F(GO+2),'D',96); [light(F(GO+5+2*k),U5[2+k],66+3*k,.18) for k in range(max(0,min(11,(FLY-GO-6)//2)))]; roll(F(FLY-6),F(FLY+12),30,88)
    crash(F(FLY+14),'D',104); z=sec(FLY+16,s(6)-6,15); q=cut(K2+K1,z.n); line(z.t(0),q,'str',84,0,z.q,40); line(z.t(0),q,'horn',80,-1,z.q,80); line(z.t(0),q,'oboe',72,0,z.q,60); [pad(z.t(2*i),1.95*z.q,c,58,'choir') for i,c in enumerate(ch(z,'D','G','Bm','A'))]; groove(z,0,z.n,74); [add(z.t(k*.5),.4,'harp',('D4','A4','F#4','B4')[k%4],58) for k in range(int(z.n*2))]
    # 6 a march; five hundred; 7 three taps, held breath between them; 8 ow · and a stone face; the buffalo chews
    z=sec(s(6)-2,DR+3,12); groove(z,0,z.n,86); line(z.t(0),cut([('B3',.75),('B3',.25),('D4',.5),('E4',.5),('F#4',1),('E4',.5),('F#4',.5)],z.n),'horn',82,0,z.q,60); line(z.t(0),cut([('B3',.75),('B3',.25),('D4',.5),('E4',.5),('F#4',1),('E4',.5),('F#4',.5)],z.n),'tbone',72,-1,z.q,76); [dagu(z.t(k),70,50) for k in range(z.n)]; crash(F(DR+7),'Bm',102); z=sec(DR+10,s(7)-3,12); z.n>0 and [(dagu(z.t(k),74,50),tek(z.t(k+.5),56)) for k in range(z.n)]
    z=sec(s(7)-1,TAP[0]-2,12); [(add(z.t(k),.2,'pizz',('B3','F#3')[k%2],66),block(z.t(k+.5),46)) for k in range(z.n)]; add(F(s(7)),F(e(7)-s(7)),'trem','B3',46)
    for k,f in enumerate(TAP): fat(F(f),('B3','D4','E4','F#4')[k%4],84+2*k,.22); dagu(F(f),74,50); light(F(f+5),('F#6','A6','B6','D7')[k%4] if 0 else ('F#6','A6','B5','D6')[k%4],58,.2)
    fat(F(H2),'G#3',90,.3); add(F(H2+3),.5,'mute','G#4',88); add(F(H2+10),.7,'mute','E4',84); z=sec(D1+4,H3-6,11); [(add(z.t(k),z.q*.5,'bassn',nt('F#3')-2*k,80),add(z.t(k),z.q*.4,'clar',nt('D5')-2*k,72)) for k in range(z.n)]
    fat(F(H3),'D4',90,.25); z=sec(H3+6,s(9)-4,12.5); [(add(z.t(k),z.q*.5,'marim',n,76),add(z.t(k),z.q*.4,'pizz',nt(n)-12,70),tek(z.t(k+.5),48)) for k,n in enumerate((('D5','F#5','A5','B5','A5')*3)[:z.n])]
    # 9 fire and harp; for a breath the other film's fanfare; back again
    z=sec(s(9)-2,ON-3,15); [add(z.t(k*.5),.4,'harp',('B3','F#4','D4','A4')[k%4],58) for k in range(int(z.n*2))]; line(z.t(0),cut([('F#5',1),('E5',.5),('D5',.5),('B4',2)],z.n),'oboe',78,0,z.q,60); [pad(z.t(2*i),1.95*z.q,c,50) for i,c in enumerate(ch(z,'Bm','G'))]
    crash(F(ON),'D',106); z=sec(ON+2,OFF-3,15); q=cut(F1,z.n); line(z.t(0),q,'trump',86,0,z.q,56); line(z.t(0),q,'horn',80,-1,z.q,80); line(z.t(0),q,'str',84,0,z.q,40); [pad(z.t(2*i),1.95*z.q,c,58,'choir') for i,c in enumerate(ch(z,'D','G','D','A'))]; groove(z,0,z.n,84); fat(F(OFF),'D3',80,.3); light(F(OFF+10),'A6',74,.3)
    # 10 the night ride; 11 the buffalo rides too, tuba and bassoon out of breath; 12 the sun
    crash(F(s(10)),'Bm',94); ride(s(10)+1,BUF-5,N1+N2,v=92,beat=11.5)
    z=sec(BUF-3,SUN-9,11.5); m=cut(N1+N2,z.n); line(z.t(.12),m,'bassn',90,-1,z.q,56); line(z.t(.2),m,'tuba',76,-3,z.q,60); [(add(z.t(k),.14,'pizz','B2',74),add(z.t(k+.62),.14,'pizz','F#3',66),tek(z.t(k+.62),52),dum(z.t(k),64)) for k in range(z.n)]; [add(z.t(k),.12,'glock','F#6',46) for k in range(0,z.n,2)]
    crash(F(SUN-3),'D',92); z=sec(SUN-1,C0-9,17); q=cut([('D5',1),('F#5',.5),('A5',.5),('B5',1),('A5',1),('D6',1),('B5',.5),('A5',.5),('F#5',1),('E5',1)],z.n); line(z.t(0),q,'flute',84,0,z.q,60); line(z.t(0),q,'str',80,0,z.q,42); line(z.t(0),q,'oboe',66,0,z.q,70); [pad(z.t(2*i),1.95*z.q,c,58,'choir') for i,c in enumerate(ch(z,'D','G','Bm','A'))]; [add(z.t(k*.5),.4,'harp',('D4','A4','F#4','B4')[k%4],60) for k in range(int(z.n*2))]; [dagu(z.t(k),54,50) for k in range(0,z.n,2)]
    # 13 the ring closes: low brass, a drum that runs; 14 far below somebody has time; 15 the bells calm down; 16 ting · ting
    add(F(C0+8),.3,'clar','G#4',80); add(F(C0+15),.4,'clar','D5',78); z=low(C1-3,C3-2,('B2','D3','C#3','E3'),86,11.5,80); [add(z.t(k*.5),z.q*.3,'trem',nt('F#4')+k%2,60) for k in range(z.n*2)]; z=sec(C3-1,RING-1,6); [(dagu(z.t(k),72+4*k,50),dum(z.t(k+.5),64+4*k)) for k in range(z.n)]; crash(F(RING),'Bm',104); add(F(RING+3),F(s(14)-RING-6),'trem','B3',66)
    z=sec(s(14)+2,s(15)-5,16); q=cut([('A5',.75),('F#5',.25),('A5',.5),('B5',.5),('A5',1),('F#5',.5),('E5',.5)],z.n); line(z.t(0),q,'flute',82,0,z.q,60); [add(z.t(k*.5),.4,'harp',('D4','A4','F#4','A4')[k%4],54) for k in range(int(z.n*2))]; shiver(pc(14,1),pc(14,2)-2,'G#6','F#6',46,2.4)
    shiver(s(15)-2,HOLD-1,'G#6','F#6',58,2.2); light(F(HOLD+2),'D6',84,.5); z=sec(HOLD+5,s(16)-6,16); [pad(z.t(2*i),1.95*z.q,c,56,'choir') for i,c in enumerate(ch(z,'G','D','Bm','A'))]; q=cut([('D5',1),('E5',.5),('F#5',.5),('A5',1),('B5',.5),('A5',.5)],z.n); line(z.t(0),q,'str',76,0,z.q,44); line(z.t(0),q,'oboe',74,0,z.q,60); [add(z.t(k*.5),.4,'harp',('D4','A4','F#4','B4')[k%4],56) for k in range(int(z.n*2))]
    add(F(s(16)-4),F(TA-s(16)+2),'trem','A4',50); light(F(TA),'A6',96,.6); add(F(TA),.5,'harp','D5',80); z=sec(TA+8,TB-6,8); [add(z.t(k),z.q*.8,'pizz',U5[2+k%8],62+2*k) for k in range(z.n)]; light(F(TB),'D6',98,.6); light(F(TB+3),'A6',90,.6); add(F(TB),.5,'harp','A5',84); a,b=max(TB+9,e(16)),s(17)-1; m=max(3,int((b-a)/2)); [(light(F(a+(b-a)*k/m),U5[min(13,1+k)],64+3*k,.18),dum(F(a+(b-a)*k/m),58+3*k)) for k in range(m)]
    # 17 both tunes at once, a breath in the air, down again; 18 five open mouths; 19 a music box, then the ground shakes
    crash(F(s(17)),'D',102); z=ride(s(17)+2,LEAP-7,N1+N2,('D','G','Bm','A'),92,11); lead(z.t(0),cut(K1+K2,z.n),z.q,80,0); roll(F(LEAP-14),F(LEAP-5),40,96); pad(F(LEAP-2),F(17),'D',60,'choir'); [light(F(LEAP+2*k),U5[5+k],70,.25) for k in range(7)]
    crash(F(LEAP+20),'D',108); z=ride(LEAP+22,OPEN-9,K2+K1,('D','A'),94,11); z.n>0 and lead(z.t(0),cut(K2+K1,z.n),z.q,86,0)
    z=sec(OPEN,s(19)-7,14); line(z.t(0),cut([('F#4',.75),('E4',.25),('D4',.5),('B3',.5),('D4',1),('E4',.5),('D4',.5)],z.n),'bassn',86,0,z.q,56); [(add(z.t(k),.3,'pizz',('D3','A3')[k%2],70),tek(z.t(k+.5),46)) for k in range(z.n)]; add(F(OPEN+4),.35,'mute','B4',76); add(F(OPEN+12),.6,'mute','G#4',76)
    z=sec(s(19)-3,THUMP[0]-2,13); [add(z.t(k*.5),.3,'glock',n,60) for k,n in enumerate((('A5','F#5','A5','B5','D6','A5')*3)[:z.n*2])]
    for k,f in enumerate(THUMP): fat(F(f),('B2','B2','D3','E3')[k],84+4*k,.4); dagu(F(f),84+4*k,50); add(F(f),.3,'tuba',('B1','B1','D2','E2')[k],88)
    z=sec(THUMP[-1]+5,s(20)-5,12); z.n>0 and [(add(z.t(k),z.q*.9,'horn',U5[1+k],78+3*k),add(z.t(k),z.q*.9,'str',U5[1+k],74+3*k),dagu(z.t(k),76+3*k,50)) for k in range(z.n)]
    # 20 the whole city; 21 and you?
    crash(F(s(20)-2),'D',108); z=tune(s(20)+1,s(21)-5,K1+K2,('D','G','Bm','A'),92,90,wide=True,beat=13.5); crash(F(pc(20,2)),'G',88); crash(F(pc(20,3)),'D',92)
    [pk(F(s(21)+4*k),n,72+3*k,.4,.35+.05*k,.7) for k,n in enumerate(('D5','F#5','A5'))]; shiver(QA,e(21)+2,'G#6','F#6',54,2.4); a,b=e(21)+2,NF_-14; m=max(4,min(9,int((b-a)/3))); [(light(F(a+(b-a)*k/m),U5[3+k],72+3*k,.2),dum(F(a+(b-a)*k/m),60+3*k)) for k in range(m)]; crash(F(b),'D',100); pad(F(b),.42,'D',66); light(F(b),'D6',92,.4)
MUTE=[(R2-2,R2-.5),(GO,GO+1.5),(TA-4,TA-.5),(TB-4,TB-.5),(LEAP-5,LEAP-2.5),(H2-2,H2-.5)]
RIDE=[(0,pc(0,2),.2),(R1,R2,.9),(R2,s(2),-1.),(s(2),s(3),-.6),(s(4),GO,-.5),(FLY,s(6),.8),(s(7),H2,-.7),(ON,OFF,.9),(s(9),ON,-.8),(s(10),SUN-6,1.),(SUN,C0,.3),(s(14),s(16),-1.1),(s(17),OPEN-6,1.2),(OPEN,THUMP[0],-.6),(s(20),s(21),1.1),(e(21),NF_,.7)]
if __name__=='__main__': film(); finish(mute=MUTE,ride=RIDE)
