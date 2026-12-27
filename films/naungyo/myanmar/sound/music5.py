"""music5.py: the music of film 5, "The Dig" (original). A major pentatonic (A B C# E F#), about 120 BPM, one cheeky wrong note: Bb, a semitone above home, always answered by A.
THE CELL (2 beats = one shovel scoop): dig, dig, TOSS, and it tumbles back:  A4 A4 A5 F#5 E5 C#5.  The low notes go down with every scoop (A, F#, E, C#), the toss stays on A5.
MOTIFS: three problems = F#5 E5 C#5 (the tail of the cell) · number four = Bb, wrong · one hole = F#5 E5 C#5 -> A, home.
Every part is a function of a section S(f0,f1,beats): first frame, last frame, how many beats fit between them, so a section always ends on its cut. Tempo stays 112-128.
Run it alone: writes work/music.wav (whole film), work/music_cues.json (frames the effects should share), and with `sketch` as argument the sketchbook work/sketch/*.wav"""
from score import *
import score,sys
CH.update({'F#m':['C#3','F#3','A3'],'E':['B2','E3','G#3'],'Esus':['B2','E3','A3'],'A5':['A2','E3','A3'],'Am':['C3','E3','A3'],'Bbo':['D3','F3','Bb3']}); RT.update({'F#m':'F#1','E':'E1','Esus':'E1','A5':'A1','Bbo':'Bb1'})
BAR1=[('A4',.25),('A4',.25),('A5',.5),('F#5',.25),('E5',.25),('C#5',.5),('F#4',.25),('F#4',.25),('A5',.5),('F#5',.25),('E5',.25),('B4',.5)]
BAR2=[('E4',.25),('E4',.25),('A5',.5),('B5',.25),('A5',.25),('F#5',.5),('E5',.5),('Bb4',.5),('A4',.5),('-',.5)]
BAR4=[('E4',.25),('E4',.25),('A5',.5),('C#6',.25),('B5',.25),('A5',.5),('F#5',.5),('E5',.5),('A5',.5),('-',.5)]
MIDA=[('C#6',.75),('B5',.25),('A5',.5),('F#5',.5),('B5',.75),('A5',.25),('F#5',.5),('E5',.5)]; MIDB=[('A5',.75),('F#5',.25),('E5',.5),('C#5',.5),('E5',.25),('F#5',.25),('E5',.25),('C#5',.25),('B4',1)]
ENDE=[('E4',.25),('E4',.25),('A5',.5),('-',.5),('Bb5',.5),('-',.25),('Bb4',.25),('Bb4',.25),('A4',1),('-',.25)]
THEME=BAR1+BAR2+BAR1+BAR4+MIDA+MIDB+BAR1+ENDE; HARM=['A','F#m','D','E']+['A','F#m','D','A']+['D','Bm','A','Esus']+['A','F#m','D','A']           # one chord per 2 beats
MINOR={'C#':'C','F#':'F','B':'Bb'}                                                                                                                 # the grumbling street
CUE=[]
def cue(t,name): CUE.append((round(t*30,1),name))
class S:
    def __init__(s,f0,f1,beats): s.a=f0/30; s.q=(f1-f0)/30/beats; s.n=beats
    def t(s,b): return s.a+b*s.q
    def at(s,f): return (f/30-s.a)/s.q                                                          # beat of a frame
# ---- three instruments of our own: plucked string (pipa / zheng), big soft drum, rosewood
_rn=np.random.default_rng(55)
def mx(t,x,g=.1,pan=.5):
    k=int(max(0,t)*SR); e=min(N,k+len(x))
    if e>k: MX[k:e]+=g*x[:e-k,None]*[np.cos(pan*np.pi/2)*1.414,np.sin(pan*np.pi/2)*1.414]
def hz(n): return 440*2**((nt(n)-69)/12)
_KS={}
def ks(n,d=1.2,br=.5,damp=1.):
    """Karplus-Strong string: the shape of a plucked string (pulled at 1/7 of its length) plus a little noise runs round a delay line of one period"""
    key=(nt(n),round(d,1),br,damp)
    if key in _KS: return _KS[key]
    f=hz(n); P=SR/f; b=.10*(1.35-br)*min(1,500/f); D=int(P-1); s=P-D-1; g=10**(-3*P/SR/(damp*np.interp(f,[80,300,900,1800],[2.2,1.9,1.7,1.4]))); n_=int(d*SR); m=int(P); x=np.zeros(n_); u=_rn.uniform(-1,1,m); u=sosfilt(butter(1,min(9000,1500+f*6*br),'low',fs=SR,output='sos'),u); j=max(1,int(P*.14)); u[j:]-=.8*u[:-j].copy(); tr=np.interp(np.arange(m),[0,.14*m,m],[0,1,-0.0]); tr-=tr.mean(); x[:m]=u/np.abs(u).max()*.55+tr*np.interp(f,[150,900],[.9,1.5])
    a=np.zeros(D+4); a[0]=1; h=np.convolve([1-s,s],[b,1-2*b,b]); a[D:D+4]-=g*h; y=lfilter([1],a,x); y+=.5*sosfilt(butter(1,[190,520],'band',fs=SR,output='sos'),y); y*=np.minimum(1,np.arange(n_)[::-1]/(.03*SR)); y=sosfilt(butter(2,60,'high',fs=SR,output='sos'),y); y/=np.abs(y).max(); _KS[key]=y; return y
def pk(t,n,v=70,d=.9,pan=.5,br=.5): mx(t+_rn.normal(0,.003),ks(n,d,br),.0019*v,pan)
def dagu(t,v=80,f=56):
    """big soft drum: 56 Hz skin that falls from 95 Hz, felt beater; gives the 20-60 Hz the last film did not have"""
    u=np.arange(int(.75*SR))/SR; y=np.sin(2*np.pi*(f*u+f*.7*.035*(1-np.exp(-u/.035))))*np.exp(-u/.17)*(1-np.exp(-u/.0025)); y=np.tanh(1.8*y)+.30*np.sin(2*np.pi*f*2.6*u)*np.exp(-u/.06)+.30*bp(_rn.normal(0,1,len(u)),180,900)*np.exp(-u/.025); mx(t,y,.0027*v,.5)
def block(t,v=60,hi=True): drum(t,76 if hi else 77,v)
def wood5(t,n,v=70,pan=.5,d=.35): add(t,d,'marim',n,v,int(pan*127))
# ---- building stones
def lead(t,seq,q,v=84,o=0,ins='flute',pluck=.8,top=True,pan=.5):
    """the tune: flute, a plucked string in unison that gives every note a front, piccolo an octave above on strong notes"""
    for n,d in seq:
        if n!='-':
            m=nt(n)+12*o; add(t,d*q*.92,ins,m,v,int(pan*127)); pluck and pk(t,m,v*pluck,min(1.,d*q+.35),pan,.6); top and d>=.5 and add(t,d*q*.8,'picc',m+12 if m<82 else m,v-30,76)
        t+=d*q
def comp(t,cs,q,v=60,low='pizz',beats=2,deep=True,blocks=True,mid=True):
    """under the tune: root on the beat, fifth on the next, plucked chord on the 'and', wood blocks answer"""
    for i,c in enumerate(cs):
        for k in range(beats):
            x=t+(i*beats+k)*q; r=nt(RT[c])+(12 if nt(RT[c])<33 else 0)+(7 if k%2 else 0); add(x,q*.5,'bass',r,v+20); low and add(x,q*.4,low,r+12,v+6); deep and k%2==0 and dagu(x,v+4)
            if mid: [pk(x+q*.5,nt(y)+12,v*.55,.45,.25+.25*j,.4) for j,y in enumerate(CH[c])]
            if blocks: block(x+q*.5,v-14,k%2==0); k%2 and block(x+q*.75,v-26)
def sus(t,c,l,v=50,ins='str',o=12): [add(t,l,ins,nt(x)+o,v,44+20*j) for j,x in enumerate(CH[c])]
def crash(t,c,v=92,cym=True):
    """tutti stroke: drum, timpani, low brass, plucked chord; cym adds the cymbal"""
    dagu(t,v+18,50); add(t,1.,'timp',nt(RT[c])+(12 if nt(RT[c])<36 else 0),v); add(t,.6,'tuba',nt(RT[c])+(12 if nt(RT[c])<31 else 0),v-4); [add(t,.45,'tbone',nt(y),v-22) for y in CH[c]]; [pk(t+.004*j,nt(y)+12,v,1.6,.3+.2*j,.7) for j,y in enumerate(CH[c]+[CH[c][0]])]; cym and drum(t,49,v-18)
def three(ts,o=0,v=86,end=None,wrong=None,ins=('marim','flute')):
    """three problems: F#5 E5 C#5 at the three times ts; end = time of the A (one hole); wrong = time of the Bb (number four)"""
    for t,n in zip(ts,('F#5','E5','C#5')): [add(t,.3,i,nt(n)+12*o,v-8*k) for k,i in enumerate(ins)]; pk(t,nt(n)+12*o,v,.9,.5,.7); add(t,.25,'glock',nt(n)+12*o+12,v-34)
    if wrong: add(wrong,.55,'bassn','Bb2',v+16); add(wrong,.55,'tuba','Bb1',v+6); add(wrong,.5,'mute','Bb4',v-4); add(wrong,.5,'clar','B4',v-14); dagu(wrong,v)
    if end: crash(end,'A5',v+6,False); add(end,1.4,'flute',nt('A4')+12*o,v); add(end,1.6,'str','A4',v-18); add(end,1.6,'str','C#5',v-20)
def low5(s): i=1+(s[1] in '#b'); return MINOR.get(s[:i],s[:i])+s[i:]
# ---- the variations
def main(s,b0=0,bars=8,lead_=dict(),v=84):
    """the theme as it is: up to 8 bars (A, A with a high end, B, A with the joke)"""
    k=0.; q=s.q; seq=[]; L=bars*4
    for n,d in THEME:
        if k>=L-1e-6: break
        seq.append((n,d)); k+=d
    lead(s.t(b0),seq,q,v,**lead_); comp(s.t(b0),HARM[:int(L/2)],q,v-24)
def grumble(s,b0=0,beats=6,v=88):
    """the angry street: the cell in minor, two octaves lower, bassoon and tuba stamp it, muted trumpet complains on the off-beat, strings shiver"""
    q=s.q; seq=[]; k=0
    for n,d in (BAR1+BAR2)*2:
        if k>=beats-1e-6: break
        seq.append((n,d)); k+=d
    t=s.t(b0)
    for n,d in seq:
        if n!='-': m=nt(low5(n))-24; add(t,d*q*.8,'bassn',m,v+8,54); add(t,d*q*.6,'pizz',m+12,v-18,74); d>=.5 and add(t,d*q*.5,'clar',m+12,v-20)
        t+=d*q
    for i in range(int(beats)):
        x=s.t(b0+i); dagu(x,v-20 if i%2 else v-4); add(x,q*.4,'tuba',('A1','E2')[i%2],v-6); add(x+q*.5,q*.22,'mute',('C5','B4','C5','Bb4')[i%4],v-10,96); add(x+q*.5,q*.22,'mute',('Eb5','D5','Eb5','D5')[i%4],v-14,30); pk(x+q*.25,('A4','C5')[i%2],v*.6,.4,.3+.4*(i%2)); pk(x+q*.75,('Eb5','D5')[i%2],v*.6,.4,.3+.4*(i%2)); block(x+q*.5,46,i%2==0)
    for c,a,l in (('Am',0,min(4,beats)),('Bbo',4,beats-4)): l>0 and [add(s.t(b0+a),l*q*.98,'trem',nt(y)+12,44) for y in CH[c]]
def machine(s,b0=0,cells=4,v=86):
    """the digging machine: one cell per scoop. The shovel plays on beats 0 and 1 of every cell (cues 'dig'), the tune's low notes go one step deeper each time, the toss stays on A5; marimba and blocks run like a clockwork"""
    q=s.q
    for i in range(cells):
        x=s.t(b0+2*i); lo=('A4','F#4','E4','C#4','B3','A3')[i%6]; c=('A','F#m','E','F#m','Bm','A')[i%6]; seq=[(lo,.25),(lo,.25),('A5',.5),('F#5',.25),('E5',.25),('C#5' if i%2==0 else 'B4',.5)]; lead(x,seq,q,v,0,'flute',.9,True,.5)
        for k in range(8): wood5(x+k*q/4,nt(CH[c][(0,2,1,2,0,1,2,1)[k]])+12,v-(20 if k%2 else 10),.35+.3*(k%2))
        for k in (0,1): cue(x+k*q,'dig'); dagu(x+k*q,v-2); add(x+k*q,q*.5,'bassn',nt(lo)-24+(0 if k==0 else 7),v+4); add(x+k*q,q*.5,'bass',nt(lo)-24,v+16); block(x+(k+.5)*q,58,k==0); block(x+(k+.75)*q,44,False)
        cue(x+.5*q,'toss')
def hole(t,v=88,answer=None):
    """the empty hole: one plucked note, it falls half a tone while it dies, and nothing else"""
    y=ks('A3',2.2,.5,1.2); u=np.arange(len(y))/SR; p=np.cumsum(2**(-np.clip((u-.12)/.7,0,1)/12)); z=np.interp(p,np.arange(len(y)),y); mx(t,z,.0021*v,.5); cue(t,'pluck')
    if answer: pk(answer,'E6',34,.8,.62,.8)
def river(s,b0=0,beats=8,v=88,drums=True,wide=True):
    """the river: the B part of the tune, full and wide: strings and horns in octaves, running plucked water in sixteenths left and right, choir under it, big drum on every second beat"""
    q=s.q; seq=[]; k=0
    for n,d in (MIDA+MIDB+BAR1+BAR4)*2:
        if k>=beats-1e-6: break
        d=min(d,beats-k); seq.append((n,d)); k+=d
    lead(s.t(b0),seq,q,v,0,'flute',.7); line(s.t(b0),seq,'str',v-2,0,q,40); line(s.t(b0),seq,'str',v-6,-1,q,88); line(s.t(b0),seq,'horn',v-12,-1,q,64); H=['D','Bm','A','Esus','A','F#m','D','E']
    for i in range(int(np.ceil(beats/2))):
        c=H[i%8]; x=s.t(b0+2*i); l=min(2,beats-2*i)*q; [add(x,l,'choir',nt(y)+12,v-30,30+34*j) for j,y in enumerate(CH[c])]; add(x,l*.9,'tuba',nt(RT[c])+(12 if nt(RT[c])<31 else 0),v-14); r=[nt(y)+12*o for o in (1,2) for y in CH[c]]
        for k in range(int(l/q*4+.01)): u=(0,1,2,3,4,5,4,2)[k%8]; pk(x+k*q/4,r[u],v*(.62 if k%4==0 else .45),.5,(.12,.88)[k%2] if wide else .5,.55)
        for k in range(int(round(l/q))): add(x+k*q,q*.5,'bass',nt(RT[c])+(12 if nt(RT[c])<33 else 0)+(7 if k else 0),v+12); drums and dagu(x+k*q,v+(4 if k==0 else -12)); drums and (drum(x+(k+.5)*q,42,40),drum(x+k*q,70,34))
def proof(s,b0=0,beats=16,v=70,grow=22,lands=None):
    """it works: warm and steady, the tune at half speed in the horns, an eighth-note clockwork, one more layer every four beats; lands = beats on which something big settles: each landing plays the next step of the scale (cues 'land0', 'land1'...)"""
    q=s.q; H=['A','A','F#m','F#m','D','D','E','E']; slow=[('A3',1),('A4',1),('F#4',.5),('E4',.5),('C#4',1),('F#3',1),('A4',1),('F#4',.5),('E4',.5),('B3',1),('E4',1),('A4',1),('B4',.5),('A4',.5),('F#4',1),('E4',1),('C#5',.5),('B4',.5),('A4',2)]; k=0; seq=[]
    for n,d in slow*2:
        if k>=beats-1e-6: break
        d=min(d,beats-k); seq.append((n,d)); k+=d
    line(s.t(b0),seq,'horn',v+8,0,q,60); hi=lambda z0:[(n,d) for (n,d),z in zip(seq,np.cumsum([0]+[d for _,d in seq])) if z>=z0]; line(s.t(b0+4),hi(4),'str',v+8,1,q,72); line(s.t(b0+4),hi(4),'flute',v+12,1,q,52); line(s.t(b0+8),hi(8),'picc',v+8,1,q,80) if beats>8 else None; [pk(s.t(b0+z),nt(n)+12,v+6,1.,.5,.7) for (n,d),z in zip(seq,np.cumsum([0]+[d for _,d in seq]))]
    for i in range(int(beats)):
        g=grow*i/beats; c=H[(i//2)%8] if beats>8 else H[(i*2//2)%8]; x=s.t(b0+i); add(x,q*.6,'bass',nt(RT[c])+(12 if nt(RT[c])<33 else 0)+(7 if i%2 else 0),v+10+g); dagu(x,v-14+g) if i%2==0 or i>=8 else None
        for k in (0,1): [wood5(x+k*q/2,nt(y)+24,v-2+g*.7-8*k,.3+.2*j) for j,y in enumerate(CH[c]) if (j+k)%2==0]
        i>=4 and block(x+q*.5,36+g,True); i>=8 and [pk(x+j*q/4,nt(CH[c][j%3])+24,v*.62+g*.8,.4,.15+.23*j) for j in range(4)]
        if i%4==0: [add(x,q*3.95,'str',nt(y)+12,v-24+g) for y in CH[c]]; i>=8 and [add(x,q*3.95,'choir',nt(y)+12,v-26+g,30+34*j) for j,y in enumerate(CH[c])]
    for j,b in enumerate(lands or []): rise(s.t(b),j,v+6+j*2)
SCALE=('A3','B3','C#4','E4','F#4','A4','B4','C#5','E5','F#5','A5')
def rise(t,k,v=80):
    """palace rises: landing number k plays step k of the climbing scale: marimba, plucked string, timpani, big drum"""
    n=SCALE[k%len(SCALE)]; add(t,.5,'marim',n,v+10); add(t,.5,'marim',nt(n)+12,v-6); pk(t,nt(n),v+8,1.1,.5,.7); add(t,.6,'timp','A2' if k%2==0 else 'E2',v); dagu(t,v+4); cue(t,f'land{k}')
def joke(t,q,v=84,drop=True):
    """the last joke: three notes, proud ... and a trapdoor: the wrong Bb, then the bottom falls out"""
    three([t,t+q*.5,t+q],0,v); 
    if drop:
        x=t+2*q; add(x,.35,'mute','Bb4',v-6); pk(x,'Bb4',v,.6); u=np.arange(int(.42*SR))/SR; f=233*2**(-2.1*(u/.42)**1.3); y=np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*np.clip(u/.42,0,1))**.5; mx(x+q*.45,y+.35*np.sin(4*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*u/.42)**.5,.09,.5); dagu(x+q*.45+.42,v+16,48); add(x+q*.45+.42,.5,'tuba','A1',v); cue(x+q*.45+.42,'trapdoor')
# ---- the whole film
def film():
    """first full track against notes/words.md (30 fps, N 2100)"""
    # 1 hook 6-82: knock, knock, SLAM on 6 (hero 1), two scoops and a half, stops dead on "buffalo" (blink = silence)
    block(1/30,74); block(3.5/30,62,False); s=S(6,82,5); crash(s.t(0),'A5',96); lead(s.t(0),BAR1+[('E4',.25),('E4',.25),('A5',.5)],s.q,92); comp(s.t(0),['A','F#m'],s.q,74); add(s.t(4),.3,'bass','E2',94); add(s.t(4),.3,'tuba','E2',80); dagu(s.t(4),92); [pk(s.t(4),x,70,.5) for x in ('B3','E4','G#4')]
    # 2 flood 121 (hero 2), then the street screams in minor from 148, "Palaces go up!" is a climb into the next shot
    s=S(121,309,13); crash(s.t(0),'D',100); [pk(s.t(k*.125),x,84-4*k,.7,k/12,.7) for k,x in enumerate(('D4','F#4','A4','D5','F#5','A5','D6','A5','F#5','D5','A4','F#4'))]; sus(s.t(0),'D',1.8*s.q,74); sus(s.t(0),'D',1.8*s.q,66,'choir'); grumble(s,2,6,90)
    [(add(s.t(b),.3,'mute',x,74),add(s.t(b),.35,'bassn',y,96),dagu(s.t(b),80)) for b,x,y in ((8,'Eb5','Eb3'),(9.9,'C5','A2'))]; [(pk(s.t(11+k*.25),n,60+4*k,.5,.3+.05*k,.7),add(s.t(11+k*.25),.12,'pizz',n,64+4*k)) for k,n in enumerate(('A3','B3','C#4','E4','F#4','A4','B4','C#5'))]
    # 3 the throne: a small court march, tune light on top; "no roof" = one beat of nothing; the pile goes down to the Bb
    s=S(309,484,11.5); lead(s.t(0),BAR1+BAR2[:6],s.q,72,0,'flute',.8,False); comp(s.t(0),['A','F#m','D'],s.q,56,'bassn'); [add(s.t(b),s.q*.4,'hpsi',nt(x)+12,50) for b in (.5,1.5,2.5,3.5) for x in ('E4','C#4')]
    k0=s.at(418); add(s.t(k0+.5),.5,'cel','A5',62); add(s.t(k0+.5),.5,'glock','E6',40); [(add(s.t(8+i*.75),s.q*.7,'tuba',n,86-3*i),add(s.t(8+i*.75),s.q*.7,'bassn',nt(n)+12,86-3*i),dagu(s.t(8+i*.75),76-4*i)) for i,n in enumerate(('F#2','E2','C#2','Bb1'))]; sus(s.t(8),'D',2.6*s.q,36,'trem')
    # 4 mud below, trees above, both far away: the same three notes, each time further off
    s=S(484,598,7.5); b=s.at(501); three([s.t(b),s.t(b+.33),s.t(b+.66)],-2,84,ins=('marim','bassn')); b=s.at(532); three([s.t(b),s.t(b+.33),s.t(b+.66)],0,76); comp(s.t(0),['A','D'],s.q,50,None,2,True,True,False)
    for i,(f,v) in enumerate(((568,54),(579,38),(590,26))): b=s.at(f); [add(s.t(b+j*.22),.3,'flute',n,v,24+80*(i%2)) for j,n in enumerate(('F#5','E5','C#5'))]
    sus(s.t(4),'Esus',3.2*s.q,34)
    # 5 three problems (608, 613, 618), one shovel: the band stands up
    s=S(598,692,6); add(s.t(0),s.q*.5,'pizz','A3',74); three([608/30,613/30,618/30],0,92); cue(608/30,'problem1'); cue(613/30,'problem2'); cue(618/30,'problem3'); add(s.t(3),2.8*s.q,'str','E4',50); add(s.t(3),2.8*s.q,'str','A3',50); [pk(s.t(3.9+k*.25),n,60+5*k,.5,.5,.7) for k,n in enumerate(('E4','F#4','A4','B4'))]; crash(s.t(5),'E',84,False); roll(s.t(5.25),s.t(5.95),20,58)
    # 6 the digging machine, four scoops; then nobody can move the buffalo: the machine strains and stops
    # beat = 15 frames from the first bite (692): door off 722, beard 767; eight people push 788-814 (climb), the street sinks at 818 (Bb, A), then a gap
    s=S(692,842,10); machine(s,0,3,88); [add(s.t(6.4),1.6*s.q,'trem',x,56) for x in ('B3','E4','Bb4')]; [add(s.t(6.4+k*.33),s.q*.3,'bassn',nt('E2')+k,76+3*k) for k in range(5)]; roll(s.t(6.4),s.t(8),14,50); add(s.t(8.4),.3,'bassn','Bb2',88); add(s.t(8.4),.3,'tuba','Bb1',76); add(s.t(8.75),.25,'bassn','A2',80)
    # 7 four problems: the three notes in a hurry, number four is the wrong one (885), pompous fanfare for the Minister of Holes that slips on its last step
    s=S(832,944,7); three([834/30,838/30,842/30],0,84); cue(846/30,'board4'); three([],0,92,wrong=885/30); cue(885/30,'problem4'); b=s.at(906); q=.23
    for i,(n,l) in enumerate((('A4',.7),('A4',.3),('C#5',.5),('E5',.5),('A5',.9))): t=906/30+q*sum((.7,.3,.5,.5,.9)[:i]); add(t,q*l*.9,'trump',n,80); add(t,q*l*.9,'horn',nt(n)-12,74); add(t,q*l*.9,'tbone',nt(n)-12,66)
    crash(906/30,'A5',80,False); t=906/30+q*2.9; add(t,.32,'tbone','Bb3',84); add(t,.32,'tuba','Bb1',84); add(t+.02,.3,'trump','Bb4',60); dagu(t,84)
    # 8 guesses: tip-toe in minor; dungeon = gong and monks, buffalo bath = bubbles, the little girl = her own small tune in major; it thins out to a clock and stops at 1108
    s=S(944,1108,11); 
    for i in range(int(s.n)):
        a=1 if i<8 else .7; m=('A2','E2','A2','C3','D3','A2','E3','A2','E2','A2')[i%10]; add(s.t(i),.25,'pizz',m,74*a); add(s.t(i),.2,'bass',m,78*a); i<9 and pk(s.t(i+.5),('C5','E5','C5','D5','F5','A4','C#5','E5','B4')[i],40*a,.4,.3+.4*(i%2)); block(s.t(i+.5),44 if i<9 else 60,True); i>=8 and block(s.t(i),62,False)
    t=967/30; [add(t,1.0,'choir',x,60) for x in ('A2','E3','A3','C4')]; dagu(t,90,50); add(t,1.,'bassn','A1',70)
    t=1001/30; [add(t+k*.055,.5,'harp',n,54+3*k,30+9*k) for k,n in enumerate(('A4','C#5','E5','F#5','A5','C#6','E6','F#6'))]
    line(1036/30,[('C#5',.5),('E5',.25),('F#5',.25),('A5',.75),('F#5',.25),('E5',.5),('C#5',.75)],'flute',74,0,s.q,40); [add(1036/30+k*s.q,.8*s.q,'harp',x,44) for k,x in enumerate(('A3','D4','A3'))]
    # 9 the coin: one note, nothing more
    hole(1150/30,90)
    # 10 the riverbank: a low held breath, the cell at half speed in one flute, grows, and stops .35 s before the river (hero 3)
    s=S(1168,1251,5.5); [add(s.t(0),4.6*s.q,'str',x,40+4*i) for i,x in enumerate(('A2','E3','A3'))]; line(s.t(.25),[('A4',.5),('A4',.5),('A5',1),('F#5',.5),('E5',.5),('C#5',.75)],'flute',72,0,s.q,64); [add(s.t(2.5),2.2*s.q,'choir',x,46) for x in ('E3','A3','B3')]; [pk(s.t(3+k*.25),n,34+5*k,.5,.3+.06*k) for k,n in enumerate(('E3','A3','B3','E4','A4','B4'))]; [add(s.t(.0+k),.3,'pizz','A2',52) for k in range(4)]
    # 11 the river as a bus: B part, wide open; a little stop bell where the things are set down
    s=S(1251,1384,9); crash(s.t(0),'D',100); river(s,0,8,90); crash(s.t(8),'A5',74,False); add(s.t(8),.5*s.q,'str','A4',70)
    # 12 "Who ordered the soup?" two polite plucks, then silence to 1423
    pk(1388/30,'E4',60,.5); pk(1398/30,'A4',60,.4)
    # 13 everybody laughs: the tune as a polka, trombone laughs along, then one player after the other stops
    s=S(1423,1511,6); lead(s.t(0),BAR1[:12],s.q,86,0,'flute',.9); line(s.t(0),BAR1,'xylo',70,1,s.q,84); comp(s.t(0),['A','F#m'],s.q,66,'tuba'); [add(s.t(k*.5+.25),s.q*.2,'tbone',('E3','F#3')[k%2],62) for k in range(8)]
    line(s.t(4),[('E4',.25),('E4',.25),('A5',.5),('B5',.25)],'xylo',60,1,s.q,84); line(s.t(4),[('E3',.25),('E3',.25),('A3',.25),('A2',.25)],'bassn',74,0,s.q,54); add(s.t(5),.2,'bassn','E2',58); 
    # 14 the forest 1511-1746: something big under the floor, swells to 1562, then it is warm, steady, and builds: every two beats something lands and the scale climbs one step
    s=S(1511,1746,16); [add(s.t(0),3.4*s.q,'trem',x,40+6*i) for i,x in enumerate(('A2','E3'))]; [add(s.t(0),3.4*s.q,'choir',x,44) for x in ('A2','E3')]; [dagu(s.t(k),44+12*k) for k in range(4)]; add(s.t(1),2.4*s.q,'horn','E3',56); add(s.t(1.2),.9*s.q,'bassn','A2',64)
    b=s.at(1562); crash(s.t(3.5),'A',90); proof(s,3.5,12,70,24,[5.5,7.5,9.5,11.5,13.5]); [add(s.t(15.5),.3,i,x,84) for i,x in (('str','A4'),('horn','A3'),('timp','A2'))]; dagu(s.t(15.5),96)
    # 15 one hole (one plucked note), one pile (four steps down to the wrong note)
    s=S(1746,1852,7); hole(1783/30,84); cue(1783/30,'one hole'); sus(s.t(0),'A5',1.6*s.q,34); [(add(1809/30+i*.36,.32,'tuba',n,84),add(1809/30+i*.36,.32,'bassn',nt(n)+12,92),add(1809/30+i*.36,.3,'clar',nt(n)+24,60),pk(1809/30+i*.36,nt(n)+24,70,.6),dagu(1809/30+i*.36,70)) for i,n in enumerate(('F#2','E2','C#2','Bb1'))]
    # 16 three problems (1852, 1856, 1860: the boards), nothing ... one hole: home (1889)
    three([1852/30,1856/30,1860/30],0,90,end=1889/30); cue(1889/30,'home')
    # 17 the emperor, beads and slippers; he looks left, he looks right; home on "palace" (2039); three notes and a trapdoor into frame 0
    s=S(1902,2039,9); lead(s.t(0),BAR1,s.q,76,0,'flute',.8,False); comp(s.t(0),['A','F#m'],s.q,54,'bassn'); [add(s.t(b+.5),s.q*.3,'hpsi',x,46) for b in range(4) for x in ('E5','C#5')]
    for i,f in enumerate((1969,1976)): line(f/30,[('F#5',.25),('E5',.25)],'flute',62,0,s.q,(16,112)[i]); add(f/30,.25,'pizz','E3',62)
    add(1995/30,1.4,'trem','E4',40); add(1995/30,1.4,'trem','A4',36); three([2016/30,2023/30,2031/30],0,86,end=2039/30); cue(2039/30,'home2')
    joke(2045/30,.36,80); block(2097/30,50)
MUTE=[(82,121),(1108,1149),(1160,1168),(1408,1423),(1504,1511),(1868,1888.6)]                                              # blink, your turn, before the dam, the soup, nobody looks, one ... hole
RIDE=[(148,300,.8),(692,832,.8),(944,1108,-1),(1168,1251,-1.2),(1251,1384,1.),(1583,1746,.8)]
def sketch():
    """the sketchbook: every variation alone, from second .3"""
    import os; os.makedirs('work/sketch',exist_ok=True); Q=15
    parts=dict(theme=lambda:main(S(9,9+32*Q,32),0,8),grumble=lambda:grumble(S(9,9+16*Q,16),0,8),machine=lambda:machine(S(9,9+16*Q,16),0,6),hole=lambda:hole(.3,90,1.9),river=lambda:(crash(.3,'D',100),river(S(9,9+16*Q,16),0,16)),proof=lambda:proof(S(9,9+16*Q,16),0,16,70,24,[2,4,6,8,10,12,14]),rise=lambda:[rise(.3+.5*k,k,76+2*k) for k in range(11)],joke=lambda:joke(.3,.5),motifs=lambda:(three([.3,.8,1.3]),three([2.3,2.8,3.3],wrong=3.8),three([5.3,5.8,6.3],end=7.3)))
    for k,f in parts.items():
        E.clear(); DR.clear(); MX[:]=0; f(); m=verb(render(E,DR),.2) if E or DR else np.zeros((N,2)); m=m/max(1e-9,np.abs(m).max())+verb(MX,.16); end=int((max([e[0]+e[1] for e in E]+[np.nonzero(np.abs(MX).max(1)>1e-3)[0].max()/SR if MX.any() else 0])+1)*SR); m=m[:end]; wrf(f'work/sketch/{k}.wav',m/np.abs(m).max()*.8); print(k,round(end/SR,1),'s',len(E),'notes')
if __name__=='__main__':
    if 'sketch' in sys.argv: sketch()
    else: film(); HUSH.extend([(1,6,'hero'),(110,121,'hero'),(1240,1251,'hero')]); HER.extend([6,121,1251,1889]); finish(mute=MUTE,ride=RIDE); json.dump(CUE,open('work/music_cues.json','w')); print(len(CUE),'cues')
