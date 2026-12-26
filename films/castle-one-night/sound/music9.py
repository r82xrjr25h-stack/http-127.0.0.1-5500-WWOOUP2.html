"""music9.py: the music of "Castle in One Night" (original). Shamisen, koto, bamboo flute, big drum, hand bell, wood clappers; about 120 beats a minute, scale of Japanese work songs in D (D F G A C).
THE IDEA IS THE STORY: the tune climbs, D F G A C D, stone on stone. While the enemies laugh, it is hidden: only its rhythm taps along in the wood clappers, very quietly. When the trees fall it is suddenly there, whole and loud.
All places hang on the spoken lines (line9.py)."""
from score import *
from music5 import S,pk,dagu,block,mx,CUE
from line9 import *
import line9 as L
P.update(shami=106,koto=107,shaku=77,blown=76)
CH.update({'Do':['D3','A3','D4'],'Co':['C3','G3','C4'],'Go':['G2','D3','G3'],'Fj':['F3','A3','C4'],'Dn':['D3','F3','A3'],'Bj':['Bb2','D3','F3'],'Eb':['Eb3','G3','Bb3']}); RT.update({'Do':'D2','Co':'C2','Go':'G1','Fj':'F1','Dn':'D2','Bj':'Bb1','Eb':'Eb2'})
RISE=('D5','F5','G5','A5','C6','D6'); LOW=('D4','F4','G4','A4','C5','D5')
C1=[('D5',.5),('F5',.5),('G5',1),('A5',.5),('G5',.5),('F5',.5),('G5',.5),('C6',1),('A5',.5),('G5',.5),('A5',2)]
C2=[('D6',1),('C6',.5),('A5',.5),('C6',1),('A5',.5),('G5',.5),('A5',.5),('F5',.5),('G5',.5),('F5',.5),('D5',2)]
SLOW=[('A5',1.5),('G5',.5),('F5',1),('G5',1),('D5',2),('F5',1),('G5',1),('A5',2)]
def sham(t,n,v=80,l=.35,p=.42): add(t,l,'shami',n,v,int(p*127)); pk(t,n,v*.62,l+.25,p,.95)
def koto(t,n,v=66,l=.7,p=.62): add(t,l,'koto',n,v,int(p*127)); pk(t+.004,n,v*.35,l+.3,p,.5)
def taiko(t,v=80): dagu(t,v,58); add(t,.4,'taiko','D2',v*.8)
def kane(t,v=46,hi=True): add(t,.10,'agogo','A5' if hi else 'E5',v,82)
def cut(seq,beats):
    o=[];b=0
    for n,d in seq:
        if b>=beats-.01: break
        o.append((n,min(d,beats-b))); b+=d
    return o
def lead(t,seq,q,v=84,o=0,fl=True,sh=True,st=False):
    for n,d in seq:
        if n!='-':
            m=nt(n)+12*o; fl and add(t,d*q*.9,'flute',m,v-4,78); fl and d>=1 and (add(t-.05,.06,'flute',m+2,v-20,78),add(t,d*q*.8,'picc',m+12 if m<82 else m,v-36,70))
            if sh: sham(t,m-12,v,min(.5,d*q)); d>=1 and sham(t+d*q*.5,m-12,v*.6,.2)
            if st: add(t,d*q*.95,'str',m-12,v-16,44); add(t,d*q*.95,'vln',m,v-22,40)
        t+=d*q
def fest(z,b0,beats,v=80,bell=True):
    for i in range(int(beats*2)):
        x=z.t(b0+i*.5+(.05 if i%2 else 0)); k=i%8
        if k in (0,3,4,6): taiko(x,v+(8 if k==0 else -10 if k==3 else 0))
        else: block(x,v-18,k in (1,5))
        if bell: kane(x,v-32+(10 if i%2==0 else 0),i%2==0)
def comp(z,b0,cs,v=62,beats=2):
    for i,c in enumerate(cs):
        for k in range(beats):
            x=z.t(b0+i*beats+k); r=nt(RT[c])+(7 if k%2 else 0); add(x,z.q*.5,'bass',r,v+18); add(x,z.q*.35,'pizz',r+12,v+4); [koto(x+z.q*.5+.01*j,nt(y)+12,v-14,.3,.3+.2*j) for j,y in enumerate(CH[c])]
def crash(t,c='Do',v=92,cym=True):
    dagu(t,v+18,50); add(t,.6,'taiko','A1',v); add(t,.8,'timp',nt(RT[c])+(12 if nt(RT[c])<36 else 0),v-6); add(t,.5,'tuba',nt(RT[c])+(12 if nt(RT[c])<31 else 0),v-10); [add(t,.4,'tbone',nt(y),v-30) for y in CH[c]]; [sham(t+.006*j,nt(y),v-8,.6,.3+.15*j) for j,y in enumerate(CH[c])]; cym and drum(t,49,v-28)
def pad(t,l,c,v=44,ins='str',o=12): [add(t,l,ins,nt(y)+o,v,40+22*j) for j,y in enumerate(CH[c])]
def plopp(t,v=80): add(t,.16,'tbone','Eb3',v); add(t+.17,.3,'tbone','D3',v-4); add(t+.17,.3,'tuba','D2',v-6); sham(t,'Eb4',v-8,.2); sham(t+.17,'D4',v-8,.3)
def run(f0,ns,df,ins=koto,v=64,o=0,dv=0,**k): [ins((f0+df*i)/30,nt(n)+12*o,v+dv*i,**k) for i,n in enumerate(ns)]
def sec(a,b,beat=15): n=max(2,round((b-a)/beat)); return S(a,b,n)                        # whole beats between two frames
def secret(z,v=36):
    """the hidden tune: its rhythm only, in wood"""
    b=0
    for n,d in cut(C1,z.n): block(z.t(b),v+(8 if d>=1 else 0),d>=1); b+=d
def ha(z,v=64,o=0): [add(z.t(k*.5+.25),z.q*.2,'tbone',('A2','Bb2')[k%2],v,96) for k in range(int(z.n*2))]
def film():
    F=lambda f:f/30
    # 0-1 one swing; the wave of trees runs away: rolling drum, tune at once; moon, sunrise, castle
    crash(F(HIT),'Do',100); z=sec(HIT+8,POP-4,14); lead(z.t(0),cut(C1,z.n),z.q,90); comp(z,0,['Do','Go','Fj'][:max(1,int(z.n//2))],68); fest(z,0,z.n,86); [taiko(F(HIT+12+k*3.2),54+3*k) for k in range(8)]
    run(POP-12,RISE+('F6','G6'),1.5,koto,58,-1,3); crash(F(POP),'Fj',92); z=sec(POP,D1-3,14.5); lead(z.t(0),cut(C2,z.n),z.q,90,st=True); pad(z.t(0),z.n*z.q,'Fj',50,'choir'); comp(z,0,['Fj','Do','Go'][:max(1,int(z.n//2))],66); fest(z,0,z.n,84)
    # 2 down to the wall: "a wizard?"
    run(D1+2,('D6','C6','A5','G5','F5','D5','C5','A4'),1.7,sham,72,-1,-3); plopp(F(D1+17),84); add(F(D1+26),(e(2)-D1-22)/30,'trem','D4',50); add(F(D1+26),(e(2)-D1-22)/30,'trem','Eb4',46); [add(F(at(2,.62)+k*5),.14,'bassn',n,72) for k,n in enumerate(('D3','F3','G#3'))]
    # 3 the army marches: the tune low, in horns; bump
    z=sec(s(3),BONK-5,15); line(z.t(0),cut(C1,z.n),'horn',80,-1,z.q,84); line(z.t(0),cut(C1,z.n),'tbone',58,-2,z.q,90); comp(z,0,['Do','Go','Do','Co'][:max(1,int(z.n//2))],64); fest(z,0,z.n-.4,88); crash(F(BONK),'Eb',94); [add(F(BONK+9+3*k),.12,'cel',n,60) for k,n in enumerate(('A5','Eb5','A5','Eb5'))]; plopp(F(BONK+22),72)
    # 4 the feast; 5 the fish on the line
    z=sec(s(4)-2,s(5)-3,13); lead(z.t(0),cut([('A5',.5),('A5',.5),('C6',1),('A5',.5),('G5',.5),('F5',1),('G5',.5),('A5',.5),('D5',1)],z.n),z.q,80); comp(z,0,['Fj','Co','Do'][:max(1,int(z.n//2))],60); ha(z); fest(z,0,z.n,64)
    z=sec(s(5),s(6)-8,14); line(z.t(0),cut([('A4',.5),('C5',.5),('A4',.5),('F4',.5),('G4',1),('Eb4',.5),('D4',1)],z.n),'clar',78,0,z.q,50); [add(z.t(k),.2,'pizz',('D3','A2','G2','A2')[k%4],62) for k in range(z.n)]; [block(z.t(k+.5),40,True) for k in range(z.n)]; [add(z.t(k*.5+.25),.10,'whistle',n,54) for k,n in enumerate(('D6','Eb6','D6','Eb6'))]
    # 6 up the mountain: buffalo steps in the bass, the tune climbs
    z=sec(s(6)-3,s(7)-5,14.5); [(add(z.t(k),z.q*.6,'bassn',n,76),taiko(z.t(k),64)) for k,n in enumerate((('D3','A2','F3','C3','G3','D3','A3','E3'))[:z.n])]; [(koto(z.t(k*.5),n,64+2*k),add(z.t(k*.5),z.q*.45,'shaku',n,62+2*k,54)) for k,n in enumerate((LOW+RISE)[:z.n*2])]; [kane(z.t(k*.5),30,k%2==0) for k in range(z.n*2)]
    # 7 only trees: tiptoe; the lens finds two horns
    z=sec(s(7),L.Z1,13); [add(z.t(k),.25,'pizz',n,66) for k,n in enumerate(('D3','G2','D3','A2')[:z.n])]; secret(z,40); add(F(s(7)+4),.5,'shaku','A4',58); run(L.Z1+6,('D5','Eb5','F5','Eb5','F5','F#5','G5'),2.6,koto,50,0,3); sham(F(L.Z1+28),'D5',78); sham(F(L.Z1+31),'A5',82); add(F(L.Z1+28),.25,'glock','D6',60)
    # 8 days and nights: a clock; the hidden tune taps; 9 they laugh louder
    z=sec(s(8),s(9)-4,10); [(add(z.t(k*.5),.10,'marim',('D5','A4')[k%2],56),koto(z.t(k*.5),('D4','A4','C5','A4','G4','A4','F4','A4')[k%8],54,.4)) for k in range(z.n*2)]; [add(z.t(k*2),z.q*1.8,'str',n,46) for k,n in enumerate(('D4','C4','Bb3','A3')[:max(1,z.n//2)])]; secret(S(s(8),s(9)-4,z.n*.75),44)
    z=sec(s(9)-3,e(9)+4,12); lead(z.t(0),cut([('D6',.5),('D6',.5),('C6',.5),('A5',.5),('C6',.5),('A5',.5),('G5',.5),('F5',.5),('G5',.5),('F5',.5),('D5',1)],z.n),z.q,86); comp(z,0,['Do','Go','Do'][:max(1,int(z.n//2))],64); ha(z,74); fest(z,0,z.n,80)
    # 10 night: one flute; the ground begins to drum; 11 there it is
    add(F(s(10)-8),.8,'shaku','D5',66,50); a,b=s(10)+4,s(11)-6; n=int((b-a)/3); [taiko(F(a+(b-a)*(k/n)**.86),44+46*k/n) for k in range(n)]; add(F(a),(b-a)/30,'trem','D3',52); add(F(a),(b-a)/30,'trem','A3',48); [add(F(a+(b-a)*k/6),(b-a)/190,'horn',x,62+5*k) for k,x in enumerate(('D3','F3','G3','A3','C4','D4'))]
    run(s(11)-10,RISE+('F6','G6'),1.3,koto,62,-1,4); crash(F(s(11)-1),'Do',100); z=sec(s(11)-1,s(12)-6,17); lead(z.t(0),cut(C1,z.n),z.q,92,st=True); line(z.t(0),cut(C1,z.n),'horn',76,-1,z.q,84); pad(z.t(0),z.n*z.q,'Do',60,'choir'); comp(z,0,['Do','Fj','Co'][:max(1,int(z.n//2))],70); fest(z,0,z.n,88)
    # 12 nobody laughs: one bowl, one string; 13 half steps; the hill, far away and huge
    pk(F(s(12)+22),'D3',70,1.4); pk(F(s(12)+36),'Eb3',62,1.6); a,b=s(13)-2,OV+10; [add(F(a+(b-a)*k/6),.16,'pizz',nt('D3')+k,60+3*k) for k in range(6)]; add(F(a),(b-a)/30,'trem','Eb4',50)
    z=sec(OV+12,s(14)-6,16); crash(z.t(0),'Eb',74,False); line(z.t(0),cut([('D5',.5),('F5',.5),('G5',1),('A5',2)],z.n),'horn',72,-1,z.q,84); pad(z.t(0),z.n*z.q,'Dn',48,'choir'); [koto(z.t(k*.5),n,50) for k,n in enumerate(LOW[:z.n*2])]
    # 14 no magic: one finger, one flute, clappers say no; up over the curtain
    [(block(F(s(14)+k*10),58,k%2==0),sham(F(s(14)+k*10),('A4','F4')[k%2],64,.2)) for k in range(4)]; add(F(at(14,.55)),.5,'shaku','A4',66); run(s(15)-26,LOW+RISE[1:],2.4,koto,50,0,2)
    # 15 forty thousand on tiptoe: the whole tune, as quiet as it goes
    z=sec(s(15)-2,s(16)-10,12.5); line(z.t(0),cut(C1+C2,z.n),'pizz',68,-1,z.q,70); line(z.t(0),cut(C1+C2,z.n),'xylo',44,0,z.q,46); [add(z.t(k),.25,'bass',('D2','A1','G1','A1')[k%4],70) for k in range(z.n)]; [block(z.t(k*.5),38+(8 if k%2 else 0),k%2==0) for k in range(z.n*2)]; [kane(z.t(k+.5),24) for k in range(z.n)]
    # 16 eighty days: storey by storey, a fourth higher; the full festival
    z=sec(s(16)-6,s(17)-9,13); lead(z.t(0),cut(C1+C2,z.n),z.q,90); comp(z,0,(['Do','Go','Fj','Co']*2)[:max(1,int(z.n//2))],70); fest(z,0,z.n,90); line(z.t(0),cut(C1+C2,z.n),'horn',66,-1,z.q,84); m=int(z.n*2); [add(z.t(k*.5),.12,'xylo',nt('D5')+(0,3,5,7,10,12,15,17,19,22)[min(9,k//2)],50) for k in range(m)]; roll((s(17)-30)/30,(s(17)-10)/30,24,70)
    # 17 the gate opens: held breath, then a small sad bow, then the general's trumpet
    crash(F(OP),'Do',76); z=sec(OP+4,at(17,.74),17); line(z.t(0),cut([('A4',1),('G4',.5),('F4',.5),('D4',1),('C4',1)],z.n),'oboe',74,0,z.q,54); pad(z.t(0),z.n*z.q,'Dn',46); [koto(z.t(k*.5),n,46) for k,n in enumerate(('D4','A3','F3','A3','D4','A3','C4','G3')[:z.n*2])]; add(F(at(17,.76)),.6,'bassn','D3',66); [add(F(at(17,.84)+4*k),.12 if k<2 else .4,'trump',n,70) for k,n in enumerate(('A4','A4','D5'))]
    # 18 it was real; four hundred years go by on one string line
    z=sec(s(18)-6,s(19)-8,19); line(z.t(0),cut(SLOW,z.n),'str',76,0,z.q,44); line(z.t(0),cut(SLOW,z.n),'shaku',72,-1,z.q,72); pad(z.t(0),z.n*z.q*.5,'Dn',46,'choir'); pad(z.t(z.n*.5),z.n*z.q*.5,'Bj',46,'choir'); [koto(z.t(k*.5),('D3','A3','D4','F4','C4','A3')[k%6],54,.8) for k in range(z.n*2)]; [taiko(z.t(k),52) for k in range(0,z.n,2)]
    # 19 only a legend: sly clarinet; the paper wall
    z=sec(s(19)-2,PF-2,11); [add(z.t(k*.5),.13,'clar',n,74) for k,n in enumerate(('A4','Bb4','A4','F4','Eb4','D4')[:z.n*2])]; [add(F(PF+k*1.7),.10,'flute',nt('D6')-2*k,64) for k in range(8)]; crash(F(PL),'Eb',84); plopp(F(PL+13),78)
    # 20 clever (bright) or a liar (dark)?
    z=sec(s(20)-3,ZM-2,12); lead(z.t(0),cut(C1,z.n),z.q,82); comp(z,0,['Fj','Co'][:max(1,int(z.n//2))],62); fest(z,0,z.n,72); z=sec(ZM,s(21)-6,12); line(z.t(0),cut([('D4',.5),('Eb4',.5),('D4',.5),('Bb3',.5),('A3',1)],z.n),'tbone',78,0,z.q,96); [add(z.t(k),.3,'tuba',n,76) for k,n in enumerate(('D2','Eb2','D2')[:z.n])]; [taiko(z.t(k),76) for k in range(z.n)]
    # 21 and you?  the tune climbs its six steps once more and stands on the top
    [(sham(F(s(21)+k*6),n,70),add(F(s(21)+k*6),.16,'marim',n,66)) for k,n in enumerate(('A4','C5'))]; a=e(21)+4; b=NF_-30; [(koto(F(a+(b-a)*k/6),n,66+3*k),sham(F(a+(b-a)*k/6),nt(n)-12,70+3*k),add(F(a+(b-a)*k/6),.35,'horn',nt(n)-12,72+3*k),taiko(F(a+(b-a)*k/6),60+4*k)) for k,n in enumerate(RISE)]; crash(F(b),'Do',96); pad(F(b),.95,'Do',62,'choir'); pad(F(b),.95,'Do',62); add(F(b),.9,'str','D6',72); kane(F(b),60)
MUTE=[(HIT-7,HIT-.5),(e(9)+4,s(10)-9),(s(12)-5,s(12)+20)]
RIDE=[(HIT,D1,.6),(s(9)-3,e(9),.5),(s(10)-10,s(10)+10,-1.),(s(11)-2,s(12)-6,1.),(s(12)-4,s(13),-1.),(s(16)-6,s(17)-9,.8),(s(18)-6,s(19)-8,.4),(e(21),NF_,.8)]
if __name__=='__main__': film(); finish(mute=MUTE,ride=RIDE)
