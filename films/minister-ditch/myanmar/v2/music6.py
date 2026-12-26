"""music5.py: the music of film 5, "The Dig" (original), second Burmese cut. A major pentatonic (A B C# E F#), about 120 BPM, one cheeky wrong note: Bb, a semitone above home, always answered by A.
THE CELL (2 beats = one shovel scoop): dig, dig, TOSS, and it tumbles back:  A4 A4 A5 F#5 E5 C#5.  The low notes go down with every scoop (A, F#, E, C#), the toss stays on A5.
MOTIFS: three problems = F#5 E5 C#5 (the tail of the cell) · number four = Bb, wrong · one hole = F#5 E5 C#5 -> A, home.
Every part is a function of a section S(f0,f1,beats): first frame, last frame, how many beats fit between them, so a section always ends on its cut. Tempo stays 112-128.
Run it alone: writes work/music.wav (whole film), work/music_cues.json (frames the effects should share), and with `sketch` as argument the sketchbook work/sketch/*.wav"""
from score import *
import score,sys
from cutmap import R,NN,inv,at,p,g,e,OWN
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
# ---- the whole film, second Burmese cut: every section hangs on the words of the new script
MUTE=[]; RIDE=[]
def beats(a,b,tempo=15.3,even=1): n=max(1,round((b-a)/tempo/even)*even); return n
def sec(a,b,tempo=15.3,even=1): return S(a,b,beats(a,b,tempo,even))
def steps(t,gap=.36,v=84):
    """one pile: four steps down to the wrong note"""
    [(add(t+i*gap,.32,'tuba',n,v),add(t+i*gap,.32,'bassn',nt(n)+12,v+8),add(t+i*gap,.3,'clar',nt(n)+24,v-24),pk(t+i*gap,nt(n)+24,v-14,.6),dagu(t+i*gap,v-14)) for i,n in enumerate(('F#2','E2','C#2','Bb1'))]
def solved(k,t,v=92):
    """problem k is done: the motif F#5 E5 C#5 grows by one note each time, with a stroke of the whole band on the tick"""
    q=.17; n=('F#5','E5','C#5')[:k]
    for i,x in enumerate(n): u=t-(k-1-i)*q; [add(u,.3,ins,nt(x),v-6) for ins in ('marim','flute','trump')]; pk(u,nt(x),v,.9,.5,.7); add(u,.3,'glock',nt(x)+12,v-30)
    crash(t,('A','D','A5')[k-1],v+2); add(t,.9,'str',nt(n[-1]),v-20); add(t,.9,'horn',nt(n[-1])-12,v-18); cue(t,f'solved{k}')
def film():
    # 1 hook: knock, knock, SLAM on 6, the digging tune until the flood
    fl=at(121); block(1/30,74); block(3.5/30,62,False); s=sec(6,fl-9); crash(s.t(0),'A5',96); q=[];k=0
    for n,d in BAR1+BAR2:
        if k+d>s.n+1e-6: break
        q.append((n,d)); k+=d
    lead(s.t(0),q,s.q,92); comp(s.t(0),['A','F#m','D','E'][:int(s.n//2)],s.q,74); MUTE.append((fl-9,fl-.6))
    # 2 flood, then the whole town screams in minor
    t=fl/30; crash(t,'D',100); [pk(t+k*.07,x,84-4*k,.7,k/12,.7) for k,x in enumerate(('D4','F#4','A4','D5','F#5','A5','D6','A5','F#5','D5'))]; sus(t,'D',(g(2)-fl)/30,74); sus(t,'D',(g(2)-fl)/30,66,'choir')
    s=sec(g(2),g(3)-3); grumble(s,0,s.n,90); RIDE.append((g(2),g(3),.8))
    # 3 the throne: a small court march; the digging gag laughs at it in the bassoon; the fire: four steps down; no roof: one beat of nothing
    a,b=g(3),round(p(3,2))-4; s=sec(a,b); m=[];k=0
    for n,d in BAR1+BAR2:
        if k+d>s.n+1e-6: break
        m.append((n,d)); k+=d
    lead(s.t(0),m,s.q,74,0,'flute',.8,False); comp(s.t(0),['A','F#m','D'][:max(1,int(s.n//2))],s.q,56,'bassn')
    s=sec(b,g(4)-2); [(add(s.t(i*.5),s.q*.4,'bassn',n,92),add(s.t(i*.5),s.q*.3,'xylo',nt(n)+24,70),pk(s.t(i*.5),nt(n)+12,72,.4)) for i,n in enumerate((['A2','A2','A3','F#3','E3','C#3','F#2','F#2','A3','F#3'])[:int(s.n*2)])]
    steps(p(4,0)/30,(p(4,2)-p(4,0))/30/4.2,82); r=at(418,p(4,2)); add(r/30+.1,.7,'cel','A5',66); add(r/30+.1,.6,'glock','E6',44); add(r/30+.35,.7,'cel','F#5',58); MUTE.append((r-8,r-.5))
    # 4 earth far away, wood far away: the same three notes, first low, then high, and their echo gets smaller
    for l,o,ins in ((5,-2,('marim','bassn')),(6,0,('marim','flute'))):
        a,b=g(l),g(l+1); s=sec(a,b); u=p(l)/30; three([u,u+.17,u+.34],o,86,ins=ins); comp(s.t(0),['A','D','A'][:max(1,int(s.n//2))],s.q,50,None,2,True,True,False); u=p(l,2)/30
        for k,v in enumerate((56,42,30)): [add(u+k*.42+j*.11,.3,'flute',nt(n)+(12*o//2 if o else 0),v,(24,104)[k%2]) for j,n in enumerate(('F#5','E5','C#5'))]
        sus(u,'Esus',max(.4,(b-6)/30-u),36)
    # 5 the heap
    steps(p(7,0)/30,(e(7)-p(7,0))/30/4,88); sus(p(7,0)/30,'Bbo',(g(8)-g(7))/30-.15,34,'trem')
    # 6 three problems, one shovel: the band stands up
    B=[at(f,p(8,0)) or p(8,0)+k*5 for k,f in enumerate((608,613,618))]; three([x/30 for x in B],0,94); sh=at(675,p(8,2)) or p(8,2)+6; a=B[2]+8; s=sec(a,sh); [add(s.t(0),s.q*(s.n-.3),'str',x,48) for x in ('A3','E4')]; roll(s.t(max(0,s.n-1)),s.t(s.n-.05),20,58); [pk(s.t(s.n-1+k*.25),n,60+5*k,.5,.5,.7) for k,n in enumerate(('E4','F#4','A4','B4'))]; crash(sh/30,'E',92)
    # 7 earth becomes wall: the machine runs, every landing climbs one step
    a,b=g(9),g(10); s=sec(a,b,13.4,2); machine(s,0,s.n//2,88); [rise(s.t(1.5+i),i,74+2*i) for i in range(s.n-1)]; RIDE.append((a,b,.8))
    # 8 one problem done
    solved(1,p(10,1)/30); a=round(p(10,1))+13; s=sec(a,g(11)); three([],0) if 0 else None; [pk(s.t(k*.5),n,58,.5,.3+.1*k) for k,n in enumerate(('A4','C#5','E5','A5')[:int(s.n*2)])]
    # 9 the riverbank: a held breath, it grows, stops, and the river comes
    hit=at(1251); s=sec(g(11),hit-8); [add(s.t(0),s.q*(s.n-.2),'str',x,42+4*i) for i,x in enumerate(('A2','E3','A3'))]; line(s.t(0),[('A4',.5),('A4',.5),('A5',1),('F#5',.5),('E5',.5),('C#5',.75)],'flute',74,0,(s.t(s.n)-s.t(0))/3.9,64); [add(s.t(k),.3,'pizz','A2',56+4*k) for k in range(int(s.n))]; [pk(s.t(s.n-1.25+k*.25),n,40+6*k,.5,.3+.06*k) for k,n in enumerate(('E3','A3','B3','E4','A4'))]
    MUTE.append((hit-8,hit-.6)); s=sec(hit,g(12)); crash(s.t(0),'D',100); river(s,0,s.n,90); RIDE.append((hit,g(12),1.))
    # 10 the timber swims to the gate: warm, steady, it builds to the second tick
    k2=p(13,1); s=S(g(12),k2,max(4,beats(g(12),k2))); proof(s,0,int(s.n)-1,74,24,[b_ for b_ in (1.5,2.5,3.5,4.5,5.5,6.5) if b_<s.n-1]); solved(2,k2/30,94); RIDE.append((g(12),k2,.8))
    # 11 the heap goes into the ditch: four steps down, a drum roll, home
    hm=at(1889); u=p(14,0)/30; steps(u,(hm/30-u-.45)/4,86); roll(hm/30-.75,hm/30-.12,24,70); MUTE.append((hm-3,hm-.6)); s=sec(hm,g(16)); crash(s.t(0),'A5',98); cue(s.t(0),'home')
    m=[];k=0
    for n,d in BAR1+BAR4+BAR1:
        if k+d>s.n-.9: break
        m.append((n,d)); k+=d
    lead(s.t(.5),m,s.q,84); comp(s.t(.5),['A','F#m','D','A'][:max(1,int((s.n-.5)//2))],s.q,62)
    # 12 three problems (the whole motif), one hole: one plucked note
    u=p(16,0)/30; d=(p(16,1)-p(16,0))/30; three([u+.02,u+d*.33,u+d*.66],0,92); hole(p(16,1)/30+.05,92); MUTE.append((p(16,1)-3,p(16,1)))
    # 13 the emperor, beads and slippers; he looks left, he looks right; he looks down
    a,b=g(17),g(18); s=sec(a,b); m=[];k=0
    for n,d in BAR1+BAR2:
        if k+d>s.n+1e-6: break
        m.append((n,d)); k+=d
    lead(s.t(0),m,s.q,76,0,'flute',.8,False); comp(s.t(0),['A','F#m','D'][:max(1,int(s.n//2))],s.q,54,'bassn'); [add(s.t(b_+.5),s.q*.3,'hpsi',x,46) for b_ in range(int(s.n)) for x in ('E5','C#5')]
    a=g(18); z=p(18,2); add(a/30,(z-a)/30,'trem','E4',42); add(a/30,(z-a)/30,'trem','A4',38); three([z/30-.50,z/30-.27,z/30-.04],0,86,end=(z+9)/30); cue((z+9)/30,'home2')
    # 14 a true story: the tune wide open, the whole town
    a,b=g(19),g(20); s=sec(a,b,15.6); river(s,0,s.n-.5,82,True); RIDE.append((a,b,.6))
    # 15 genius: up in clean thirds; mad: the wrong note spins
    u=p(20,1)/30; [(add(u+k*.07,.5,'glock',n,54),pk(u+k*.07,n,72,.8,.2+.05*k,.7)) for k,n in enumerate(('A4','C#5','E5','A5','C#6','E6'))]; sus(u,'A',(p(20,2)-p(20,1))/30,44); s=sec(g(20),p(20,1)-2); [add(s.t(k),.25,'pizz','A2',60) for k in range(int(np.ceil(s.n)))]
    u=p(20,3)/30; crash(u,'Bbo',84,False); [(add(u+k*.085,.12,'clar',('Bb4','B4','C5','B4')[k%4],66),pk(u+k*.085,('Bb5','A5','E5','Eb5')[k%4],56,.3,(.2,.8)[k%2])) for k in range(int(max(4,(g(21)-p(20,3))/30/.085-3)))]
    # 16 and you? a clock, then nothing: the question belongs to the viewer
    a,b=p(21,0),e(21); n=int((b-a)/8); [block((a+k*8)/30,66-2*k,k%2==0) for k in range(n)]; [add((a+k*16)/30,.25,'pizz',('A2','E3')[k%2],64) for k in range(n//2+1)]; add(p(21,1)/30,.8,'mute','E5',46); MUTE.append((b+2,g(22)))
    # 17 he digs again: the tune is back, and the ground opens into the first frame
    dg=at(2084,NN); s=sec(g(22),dg-6); m=[];k=0
    for n_,d in BAR1:
        if k+d>s.n+1e-6: break
        m.append((n_,d)); k+=d
    lead(s.t(0),m,s.q,82); comp(s.t(0),['A','F#m'][:max(1,int(s.n//2))],s.q,60); x=dg/30; u=np.arange(int(.42*SR))/SR; f=233*2**(-2.1*(u/.42)**1.3); y=np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*np.clip(u/.42,0,1))**.5; mx(x,y,.09,.5); dagu(x,98,48); block((NN-3)/30,50)
    MUTE[:]=[(round(a,2),round(b,2)) for a,b in MUTE]; RIDE[:]=[(round(a),round(b),d) for a,b,d in RIDE]
