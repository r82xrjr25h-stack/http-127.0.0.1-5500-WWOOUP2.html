#!/usr/bin/env python3
"""audio.py — original score (soundfont) + synthesised SFX, cued from word frames. Writes work/music.wav work/sfx.wav"""
import json,numpy as np,tinysoundfont as T,wave,sys
from scipy.signal import butter,sosfilt
import os,importlib.util
def _sf():
    # General MIDI soundfont: $SF2, the system one, or the 6 MB one that ships inside the pretty_midi package
    c=[os.environ.get('SF2',''),'/usr/share/sounds/sf2/TimGM6mb.sf2','/usr/share/sounds/sf2/FluidR3_GM.sf2']; q=importlib.util.find_spec('pretty_midi')
    if q: c.append(os.path.join(os.path.dirname(q.origin),'TimGM6mb.sf2'))
    for p in c:
        if p and os.path.exists(p): return p
    sys.exit('no soundfont: pip install pretty_midi --no-deps, or set SF2=/path/file.sf2')
SF=_sf()
SR=48000; NF=int(open('work/N').read()); DUR=NF/30; N=int(DUR*SR)+SR
W=json.load(open('work/words.json')); w=lambda i:W[i]['s']
BPM=120; B=60/BPM; BAR=4*B; rng=np.random.default_rng(4)
P=dict(pizz=45,clar=71,bassn=70,glock=9,marim=12,bass=32,str=48,trem=44,timp=47,harp=46,horn=60,tuba=58,flute=73,xylo=13,cel=8,choir=52,trump=56,staccato=49,picc=72,accord=21,hpsi=6,oboe=68,vln=40,mute=59,vib=11,musicbox=10,organ=19,tbone=57,tbell=14,banjo=105,whistle=78,sax=66,sitar=104)
n2=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)
def nt(s):
    if not isinstance(s,str): return s
    k=n2[s[0]]; i=1
    while s[i] in '#b': k+=1 if s[i]=='#' else -1; i+=1
    return k+12*(int(s[i:])+1)
E=[] # (time, dur, prog, note, vel, pan)
def add(t,d,ins,note,v,pan=64): E.append((t,d,P[ins],nt(note) if isinstance(note,str) else note,v,pan))
DR=[]
def drum(t,n,v): DR.append((t,n,v))
CH=dict(C=['C3','E3','G3'],G=['B2','D3','G3'],F=['C3','F3','A3'],Am=['C3','E3','A3'],Dm=['D3','F3','A3'],Em=['B2','E3','G3'],E7=['B2','D3','G#3'],A7=['C#3','E3','G3'],Ab=['C3','Eb3','Ab3'],Fm=['C3','F3','Ab3'],G7=['B2','F3','G3'],Cm=['C3','Eb3','G3'],Bb=['D3','F3','Bb3'],Gm=['D3','G3','Bb3'],D7=['C3','F#3','A3'],Bdim=['B2','D3','F3'])
RT=dict(C='C2',G='G1',F='F1',Am='A1',Dm='D2',Em='E2',E7='E2',A7='A1',Ab='Ab1',Fm='F1',G7='G1',Cm='C2',Bb='Bb1',Gm='G1',D7='D2',Bdim='B1')
def oom(bar,ch,v=70,ins='pizz',b='bass',half=False):
    for k in range(4):
        c=ch if isinstance(ch,str) else ch[k//2]; t=bar*BAR+k*B
        if k%2==0: add(t,.3,b,nt(RT[c])+(7 if k==2 and isinstance(ch,str) else 0),v+14)
        for j,x in enumerate(CH[c]): add(t+B/2,.16,ins,nt(x)+12,v-6,50+j*14)
        if k%2: 
            for j,x in enumerate(CH[c]): add(t,.14,ins,nt(x)+12,v-14,50+j*14)
def mel(bar,seq,ins,v=80,oct=0,pan=70):
    t=bar*BAR
    for n,d in seq:
        if n!='-': add(t,d*B*.92,ins,nt(n)+12*oct,v,pan)
        t+=d*B
def soft(bar,ch,v=52,ins='str',bars=1,o=12):
    for x in CH[ch]: add(bar*BAR,BAR*bars*.98,ins,nt(x)+o,v,64)
# ---- flight theme (D major, soaring) : D A B A | F# E D
CH.update(D=['D3','F#3','A3'],A=['C#3','E3','A3'],Bm=['D3','F#3','B3'],Gx=['B2','D3','G3'],Bmb=['C#3','F#3','Bb3'],F7=['Eb3','F3','A3'],Eb=['Bb2','Eb3','G3'],Dm7=['C3','F3','A3'],Asus=['D3','E3','A3'],Gm6=['E3','G3','Bb3']);RT.update(D='D2',A='A1',Bm='B1',Gx='G1',Bmb='F#1',F7='F1',Eb='Eb2',Dm7='D2',Asus='A1',Gm6='G1')
def harp(bar,ch,v=56,n=16,o=12,beats=4,ins='harp'):
    c=CH[ch]; up=[0,1,2,3,4,5,4,3]
    for k in range(n): q=up[k%8]; add(bar*BAR+k*beats*B/n,.5,ins,nt(c[q%3])+o+12*(q//3),v+(6 if k%4==0 else 0),40+6*q)
def fly(bar,v=86,a='D',b='Gx',c='A',tail=True):
    mel(bar,[('A4',.75),('D5',.25),('F#5',1),('E5',.5),('D5',.5),('A5',1)],'horn',v,-1);mel(bar,[('A4',.75),('D5',.25),('F#5',1),('E5',.5),('D5',.5),('A5',1)],'str',v+2)
    if tail: mel(bar+1,[('B5',.75),('A5',.25),('G5',.5),('F#5',.5),('E5',1),('A5',1)],'str',v+2);mel(bar+1,[('B5',.75),('A5',.25),('G5',.5),('F#5',.5),('E5',1),('A5',1)],'horn',v,-1)

F=lambda f:f/30
w2=lambda i:w(i)/BAR
def ch(t,c,l,ins='str',v=56,o=12): # chord at seconds t, length l
    for x in CH[c]: add(t,l*.98,ins,nt(x)+o,v)
def vamp(t,cs,v=72,q=B,low='bass',top='pizz',swing=.5,n=2): # oom-pah, n beats per chord, seconds
    for i,c in enumerate(cs):
        for k in range(n):
            x=t+(i*n+k)*q; add(x,q*.5,low,nt(RT[c])+(7 if k%2 else 0),v+12)
            for j,y in enumerate(CH[c]): add(x+q*swing,q*.28,top,nt(y)+12,v-6,44+14*j)
def line(t,seq,ins,v=82,o=0,q=B,pan=70):
    for n,d in seq:
        if n!='-': add(t,d*q*.9,ins,nt(n)+12*o,v,pan)
        t+=d*q

CH.update(Gm7=['D3','F3','Bb3'],C7=['Bb2','E3','G3'],Edim=['E3','G3','Bb3']);RT.update(Gm7='G1',C7='C2',Edim='E2')
def waltz(t,cs,q,v=72,low='tuba',top='accord'):
    for i,c in enumerate(cs):
        x=t+i*3*q; add(x,q*.8,low,nt(RT[c])+(12 if nt(RT[c])<31 else 0),v+12)
        for k in (1,2):
            for j,y in enumerate(CH[c]): add(x+k*q,q*.45,top,nt(y)+12,v-8,44+14*j)
def galop(t,cs,q,v=70,top='banjo'):
    for i,c in enumerate(cs):
        for k in range(2):
            x=t+(i*2+k)*q; add(x,q*.4,'bass',nt(RT[c])+(7 if k else 0),v+14); drum(x,36,42); drum(x+q/2,38,34); drum(x+q*.75,42,26)
            for j in range(4): add(x+j*q/4,q*.22,top,nt(CH[c][[0,2,1,2][j]])+12,v-2+6*(j==0),48)
def roll(t0,t1,a=30,b=90):
    n=max(3,int((t1-t0)/.06)); [drum(t0+(t1-t0)*k/n,38,a+(b-a)*k/n) for k in range(n)]
def hit(t,c,v=96,low=True):
    drum(t,49,v); add(t,.9,'timp',nt(RT[c])+(12 if nt(RT[c])<34 else 0),v+8); [add(t,.55,'tbone',nt(y),v-6) for y in CH[c]]; [add(t,.5,'trump',nt(y)+12,v-12) for y in CH[c]]; add(t,.7,'tuba',nt(RT[c])+(12 if nt(RT[c])<31 else 0),v)
# the accordion tune (hero) F major, 3/4 ; the swagger (rival) D major
TUNE=[('A4',1),('C5',.5),('F5',1.5),('E5',.5),('D5',.5),('C5',2),('D5',1),('C5',.5),('A4',1.5),('G4',3)]
SWAG=[('D4',.5),('F#4',.5),('A4',.75),('B4',.25),('A4',.5),('F#4',.5),('D4',1),('E4',.5),('G4',.5),('B4',.75),('C#5',.25),('D5',1.5)]
def render(ev,dr):
    out=np.zeros((N,2),np.float32)
    progs=sorted({e[2] for e in ev})
    for pg in progs:
        s=T.Synth(samplerate=SR,gain=-6); f=s.sfload(SF); s.program_select(0,f,0,pg)
        L=[]
        for t,d,q,n,v,pan in ev:
            if q==pg: j=rng.normal(0,.006); L+=[(max(0,t+j),1,n,int(np.clip(v+rng.normal(0,3),1,127)),pan),(max(0,t+j)+d,0,n,0,pan)]
        L.sort(key=lambda x:(x[0],x[1])); cur=0; buf=[]
        for tt,on,n,v,pan in L:
            k=int(tt*SR)
            if k>cur: buf.append(np.frombuffer(bytes(s.generate(k-cur)),np.float32).reshape(-1,2).copy()); cur=k
            if on: s.noteon(0,n,v)
            else: s.noteoff(0,n)
        if cur<N: buf.append(np.frombuffer(bytes(s.generate(N-cur)),np.float32).reshape(-1,2).copy())
        x=np.concatenate(buf)[:N]; pn=np.mean([e[5] for e in ev if e[2]==pg])/127; out[:len(x)]+=x*np.array([np.cos(pn*np.pi/2),np.sin(pn*np.pi/2)])*1.3
    s=T.Synth(samplerate=SR,gain=-6); f=s.sfload(SF); s.program_select(9,f,128,0); cur=0; buf=[]
    for tt,n,v in sorted(dr):
        k=int(tt*SR)
        if k>cur: buf.append(np.frombuffer(bytes(s.generate(k-cur)),np.float32).reshape(-1,2).copy()); cur=k
        s.noteon(9,n,v)
    buf.append(np.frombuffer(bytes(s.generate(max(1,N-cur))),np.float32).reshape(-1,2).copy()); x=np.concatenate(buf)[:N]; out[:len(x)]+=x*.8
    return out
def verb(x,amt=.18,t=1.3):
    n=int(t*SR); ir=rng.normal(0,1,(n,2))*np.exp(-np.linspace(0,6.5,n))[:,None]; ir=sosfilt(butter(2,[250,6000],'band',fs=SR,output='sos'),ir,axis=0); ir/=np.sqrt((ir**2).sum(0))
    from scipy.signal import fftconvolve
    return x+amt*np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in (0,1)],1)

# ---------------- SFX
S=np.zeros((N,2),np.float32)
def put(t,x,g=1,pan=.5):
    k=int(t*SR); 
    if k<0: x=x[-k:];k=0
    e=min(N,k+len(x)); 
    if e<=k: return
    S[k:e,0]+=x[:e-k]*g*np.cos(pan*np.pi/2)*1.2; S[k:e,1]+=x[:e-k]*g*np.sin(pan*np.pi/2)*1.2
tt=lambda d:np.arange(int(d*SR))/SR
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def noise(d): return rng.normal(0,1,int(d*SR))
def boom(d=.9,f=52): t=tt(d); return np.sin(2*np.pi*(f*t+26*(1-np.exp(-t*18))/18*3))*np.exp(-t*5.5)+.35*bp(noise(d),80,400)*np.exp(-t*16)
def metal(d=1.6,f=310,br=1): t=tt(d); return sum(a*np.sin(2*np.pi*f*r*t+i)*np.exp(-t*(1.8+i*1.4*br)) for i,(r,a) in enumerate([(1,.6),(2.02,.4),(2.76,.45),(4.1,.3),(5.43,.28),(7.2,.16)]))*(1-np.exp(-t*900))
def ding(f=1568,d=.9): t=tt(d); return (np.sin(2*np.pi*f*t)+.35*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*8))*np.exp(-t*5.5)
def pop(f=420,d=.12): t=tt(d); return np.sin(2*np.pi*(f*t+900*t*t))*np.exp(-t*34)
def click(d=.04): return bp(noise(d),1500,7000)*np.exp(-tt(d)*110)
def step(): return (bp(noise(.07),180,900)*np.exp(-tt(.07)*60))*1.6
def hiss(d=.6): t=tt(d); return bp(noise(d),2500,9000)*np.minimum(1,t*30)*np.exp(-t*4.5)
def squeak(d=.26,f0=700,f1=1150): t=tt(d); ph=2*np.pi*np.cumsum(np.linspace(f0,f1,len(t))+50*np.sin(2*np.pi*23*t))/SR; return bp(np.tanh(2.2*np.sin(ph)),400,5000)*np.sin(np.pi*t/d)**.6
def thunder(d=3.2): t=tt(d); x=sosfilt(butter(2,150,'low',fs=SR,output='sos'),noise(d))*5; env=(1-np.exp(-t*25))*np.exp(-t*1.4)*(1+.6*np.sin(2*np.pi*3.1*t+1)*np.exp(-t)); return x*env+.5*bp(noise(d),300,2200)*np.exp(-t*9)
def creak(d=.9,f=95): t=tt(d); r=np.cumsum(f*(1+.35*np.sin(2*np.pi*1.3*t)+.1*rng.normal(0,1,len(t)).cumsum()/np.sqrt(len(t))))/SR; saw=2*(r%1)-1; return bp(saw,200,1700)*np.sin(np.pi*t/d)
def glass(d=.9):
    o=np.zeros(int(d*SR))
    for _ in range(26): k=int(rng.uniform(0,d*.55)*SR); f=rng.uniform(2200,7800); t=tt(.25); y=np.sin(2*np.pi*f*t)*np.exp(-t*rng.uniform(16,40))*rng.uniform(.1,.5); o[k:k+len(y)]+=y[:len(o)-k]
    return o+.5*bp(noise(d),3000,10000)*np.exp(-tt(d)*22)
def loop(t0,t1,f,g,fade=.35):
    d=t1-t0; x=f(d); e=np.minimum(1,np.minimum(tt(d),d-tt(d))/fade); put(t0,x*e,g)
def crowd(d,hi=0): # many babbling formant voices
    o=np.zeros(int(d*SR)); t=tt(d)
    for i in range(14): f=rng.uniform(130,340)*(1.25 if hi else 1); v=np.sin(2*np.pi*np.cumsum(f*(1+.06*np.sin(2*np.pi*rng.uniform(3,6)*t+i)))/SR); o+=bp(np.tanh(4*v),500+rng.uniform(0,500),1400+rng.uniform(0,1300))*(.5+.5*np.sin(2*np.pi*rng.uniform(3,7)*t+i))**2
    return o/6
F=lambda f:f/30
def spring_(d=.7,f=170,a=.5,r=9): t=tt(d); return np.sin(2*np.pi*np.cumsum(f*(1+a*np.exp(-t*4)*np.sin(2*np.pi*r*t)))/SR)*np.exp(-t*5)*(1-np.exp(-t*400))
def honk(d=.2,f=390):
    t=tt(d); p=2*np.pi*np.cumsum(f*(1+.10*np.sin(np.pi*t/d)))/SR; x=np.tanh(3*np.sin(p))+.4*np.sin(2*p); return (bp(x,700,1500)+.5*bp(x,2000,3200))*np.sin(np.pi*np.minimum(1,t/d))**.45
def cluck(hi=0): return np.concatenate([honk(.055,430)*.8,np.zeros(int(.035*SR)),honk(.055,450)*.8,np.zeros(int(.035*SR)),honk(.17 if hi else .06,760 if hi else 470)])
def slurp(d=.34):
    x=noise(d); t=tt(d); a=bp(x,700,1500); b=bp(x,1500,2900); m=t/d; return (a*(1-m)+b*m)*(.55+.45*np.sin(2*np.pi*34*t))*np.sin(np.pi*m)**.6
def airpump(): t=tt(.2); return bp(noise(.2),500,2400)*np.sin(np.pi*t/.2)**1.2
def prop(d,f=62): t=tt(d); return bp(np.tanh(3*np.sin(2*np.pi*f*t)+1.5*np.sin(2*np.pi*f*1.51*t+1)),60,900)*(.75+.25*np.sin(2*np.pi*13*t))
def wind(d,a=200,b=900): t=tt(d); return bp(noise(d),a,b)*(.6+.4*np.sin(2*np.pi*.6*t+1))
def scratch(d=.12): t=tt(d); return bp(noise(d),2800,6500)*np.sin(np.pi*t/d)*(.5+.5*np.sin(2*np.pi*40*t))
def fwump(): t=tt(.35); return np.sin(2*np.pi*(150*t-120*t*t))*np.exp(-t*13)+.6*bp(noise(.35),200,900)*np.exp(-t*14)
def gulp(): t=tt(.16); return np.sin(2*np.pi*np.cumsum(np.linspace(420,120,len(t)))/SR)*np.sin(np.pi*t/.16)**.7

def scrape(d=.35,up=0): t=tt(d); x=bp(noise(d),2600,9000)*(.75+.25*np.sin(2*np.pi*70*t)); r=np.sin(2*np.pi*np.cumsum(np.linspace(3100,3900 if up else 3500,len(t)))/SR)*.16; return (x+r)*np.sin(np.pi*t/d)**.55
def jingle(n=14,d=.35):
    o=np.zeros(int((d+.4)*SR))
    for _ in range(n): k=int(rng.uniform(0,d)*SR); f=rng.uniform(2600,6200); t=tt(.32); y=(np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.51*t))*np.exp(-t*rng.uniform(16,34))*rng.uniform(.2,.7); o[k:k+len(y)]+=y[:len(o)-k]
    return o
def sizzle(d=.8): t=tt(d); return bp(noise(d),3500,11000)*np.exp(-t*5)*(.6+.4*rng.random(len(t)))+.4*np.sin(2*np.pi*(180*t-90*t*t))*np.exp(-t*14)
def snore(d=1.0): t=tt(d); f=62+14*np.sin(np.pi*t/d); return bp(np.tanh(4*np.sin(2*np.pi*np.cumsum(f)/SR))*(.6+.4*np.sin(2*np.pi*26*t)),120,900)*np.sin(np.pi*t/d)
def yawn(d=.8): t=tt(d); f=np.interp(t/d,[0,.35,1],[190,330,150]); return bp(np.tanh(2.5*np.sin(2*np.pi*np.cumsum(f)/SR)),350,1500)*np.sin(np.pi*t/d)**.8
def ratchet(n=10,dt=.012,f=2600): 
    o=np.zeros(int((n*dt+.06)*SR))
    for k in range(n): y=bp(noise(.03),f,f*2.6)*np.exp(-tt(.03)*160); j=int(k*dt*SR); o[j:j+len(y)]+=y[:len(o)-j]
    return o
def bell(f=520,d=2.2): t=tt(d); return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*q) for r,a,q in ((.5,.5,1.3),(1,.6,1.8),(1.19,.35,2.4),(1.5,.3,2.8),(2,.35,3.4),(2.74,.2,5)))
def slide(d=.5,a=900,b=240): t=tt(d); return np.sin(2*np.pi*np.cumsum(np.linspace(a,b,len(t)))/SR)*np.sin(np.pi*t/d)**.5

def crunch(d=.5): t=tt(d); return bp(noise(d)*(rng.random(len(t))>.55),300,3800)*np.exp(-t*8)+.5*metal(d,430,3)
def engine(d,f0=58,f1=120): t=tt(d); f=np.linspace(f0,f1,len(t)); p=2*np.pi*np.cumsum(f)/SR; return bp(np.tanh(3*np.sin(p)+1.4*np.sin(p*1.5+1)+.6*np.sin(p*.5)),70,900)*(.8+.2*np.sin(p*.25))
def chomp(): return np.concatenate([bp(noise(.05),900,3800)*np.exp(-tt(.05)*70)*1.6+pop(260,.05)*.8,np.zeros(int(.05*SR)),bp(noise(.05),600,2600)*np.exp(-tt(.05)*80)])
def tink(f=2900): return ding(f,.5)
def wood(d=.5):
    o=np.zeros(int((d+.2)*SR))
    for _ in range(16): k=int(rng.uniform(0,d)**1.3*SR); y=bp(noise(.06),rng.uniform(300,700),rng.uniform(1200,2600))*np.exp(-tt(.06)*70)*rng.uniform(.4,1.2); o[k:k+len(y)]+=y[:len(o)-k]
    return o
def zap(d=.5): t=tt(d); return bp(noise(d),200,2600)*(.5+.5*np.sign(np.sin(2*np.pi*31*t)))*np.sin(np.pi*t/d)
def squeeze(d=.3,f=220): t=tt(d); return bp(np.tanh(2*sum(np.sin(2*np.pi*f*r*(1+.02*np.sin(np.pi*t/d))*t) for r in (1,1.26,1.5))),300,3000)*np.sin(np.pi*t/d)**.5
def bubble(d,r=11):
    o=np.zeros(int(d*SR))
    for k in range(int(d*r)): j=int(rng.uniform(0,d-.08)*SR); y=pop(rng.uniform(500,1100),.06)*rng.uniform(.3,1); o[j:j+len(y)]+=y[:len(o)-j]
    return o
def wr(p,x):
    x=x[:int(DUR*SR)]; x=np.clip(x/ max(1e-6,np.abs(x).max())*.9,-1,1); f=wave.open(p,'wb'); f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR);f.writeframes((x*32767).astype('<i2').tobytes())
def finish():
    global S
    music=verb(render(E,DR),.22); s=S/np.abs(S).max(); s=np.tanh(2.6*s)/np.tanh(2.6); wr('work/music.wav',music); wr('work/sfx.wav',s); print('ok',len(E),'notes')
P.update(piano=0,hpiano=3,upr=1,bari=67,alto=65,recorder=74,pan=75,eh=69,guit=24,mand=25,syn=62,agogo=113,steel=114,taiko=116,xylo2=13,tub=14)
def up(a,k): 
    for j in range(a,len(E)): e=E[j]; E[j]=(e[0],e[1],e[2],e[3]+k,e[4],e[5])
def swing(t,cs,q,v=70,top='mute',walk=True):
    for i,c in enumerate(cs):
        for k in range(2):
            x=t+(i*2+k)*q; add(x,q*.85,'bass',nt(RT[c])+([0,7] if i%2==0 else [4,9])[k],v+16); drum(x,51,40); drum(x+q*.66,51,28); drum(x,36,38) if k==0 else drum(x,38,42); [add(x+q*.66,q*.18,top,nt(y)+12,v-4,44+14*j) for j,y in enumerate(CH[c])]
def sw(t,seq,ins,v,o,q): line(t,seq,ins,v,o,q)
