# sound.py - effects made from the story frames in film/words.json, mixed under vo.wav -> mix.wav (-14 LUFS, peak <= -1 dBTP)
import json,numpy as np,soundfile as sf,subprocess,re
from scipy.signal import butter,sosfilt,resample_poly
SR=48000; J=json.load(open('film/words.json')); W=J['pieces']; w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w16=W; END=J['ends']; LEN=J['len']; N=int(LEN/30*SR); rng=np.random.default_rng(5)
CA=w6[0]-4; SW=w6[3]-6; RUN0=w8[0]-6; RUN1=w8[3]+5; DIG0=w8[4]-6; DIG1=w9[0]-2; FILL=w10[1]+12; VIL=w14[0]-2   # same numbers as film.js
db=lambda d:10**(d/20); T=lambda f:f/30
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,c,o=2): return sosfilt(butter(o,c,'low',fs=SR,output='sos'),x)
def hp(x,c,o=2): return sosfilt(butter(o,c,'high',fs=SR,output='sos'),x)
def smp(n):
    y,sr=sf.read(f'smp/{n}.wav'); y=y.mean(1) if y.ndim>1 else y; y=resample_poly(y,SR//100,sr//100) if sr!=SR else y; return y/np.abs(y).max()
def rms(x):
    w=int(.05*SR); e=np.sqrt(np.convolve(x*x,np.ones(w)/w,'same')); return np.sqrt(np.mean(x[e>e.max()*.1]**2))+1e-9
V=.158 # voice level, -16 dBFS RMS
vo,_=sf.read('vo.wav'); vo=np.pad(vo,(0,max(0,N-len(vo))))[:N]; vo=vo*V/rms(vo)
bus=np.zeros((N,2))
def put(x,t,level,pan=0.,norm=True):
    """level in dB against the voice (loudest 50 ms for short sounds)"""
    if norm: w=int(.05*SR); e=np.sqrt(np.convolve(x*x,np.ones(w)/w,'same')).max() if len(x)>w else np.sqrt(np.mean(x*x)); x=x/(e+1e-9)*V*db(level)
    i=int(t*SR); 
    if i<0: x=x[-i:]; i=0
    n=min(len(x),N-i)
    if n>0: bus[i:i+n,0]+=x[:n]*np.sqrt((1-pan)/2)*1.414; bus[i:i+n,1]+=x[:n]*np.sqrt((1+pan)/2)*1.414
tt=lambda d:np.arange(int(d*SR))/SR
def env(d,a=.004,r=None): t=tt(d); return np.minimum(1,t/a)*np.exp(-t/(r or d/4))
def deep(d=.5,f0=90,f1=57): t=tt(d); f=f1+(f0-f1)*np.exp(-t/.07); return np.sin(2*np.pi*np.cumsum(f)/SR)*env(d,.003,.16)+.18*lp(rng.normal(size=len(t)),500)*env(d,.002,.03)
def thump(f=58): t=tt(.16); return np.sin(2*np.pi*(f+18*np.exp(-t/.02))*t)*env(.16,.006,.045)
def heart(f0,f1,bpm0,bpm1,l0,l1):
    t=T(f0)
    while t<T(f1): u=(t-T(f0))/max(.01,T(f1)-T(f0)); l=l0+(l1-l0)*u; put(thump(61),t,l); put(thump(55),t+.13,l-3); t+=60/(bpm0+(bpm1-bpm0)*u)
def ring(d=.7): t=tt(d); return sum(a*np.sin(2*np.pi*f*t+p)*np.exp(-t/r) for f,a,p,r in ((2093,1,0,.22),(3136,.7,1,.17),(4186,.5,2,.12),(5920,.18,.5,.06)))*np.minimum(1,t/.002)
def tick(f=3400): t=tt(.03); return (np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*1.48*t+1)+.5*rng.normal(size=len(t)))*np.exp(-t/.006)
def rattle(f0,f1,l0,l1,rate=11.5,pan=0):
    t=T(f0)
    while t<T(f1): u=(t-T(f0))/(T(f1)-T(f0)); put(tick(3100+500*rng.random()),t,l0+(l1-l0)*u-3*rng.random(),pan); t+=1/rate*(.9+.2*rng.random())
def scrape(d=.32): x=bp(rng.normal(size=int(d*SR)),2600,7800); t=tt(d); return x*np.sin(np.pi*t/d)**1.3*(1+.5*np.sin(2*np.pi*46*t))
def whisk(f0,f1,rate,l,pan=0):
    t=T(f0)
    while t<T(f1): d=.13; x=bp(rng.normal(size=int(d*SR)),900,3600)*np.sin(np.pi*tt(d)/d)**1.6; put(x,t,l-2*rng.random(),pan); t+=.5/rate
def step(l,t,pan=0): d=.12; x=lp(rng.normal(size=int(d*SR)),900)*env(d,.002,.022)+.35*bp(rng.normal(size=int(d*SR)),1800,6000)*env(d,.004,.03); x[:len(thump(80))][:int(.1*SR)]+=1.2*(np.sin(2*np.pi*82*tt(.1))*env(.1,.003,.025)); put(x,t,l,pan)
def clang(d=1.1): t=tt(d); return sum(a*np.sin(2*np.pi*f*t+i)*np.exp(-t/r) for i,(f,a,r) in enumerate(((212,1,.30),(347,.8,.26),(561,.7,.2),(913,.6,.16),(1490,.45,.1),(2310,.3,.07),(3720,.2,.04))))*np.minimum(1,t/.001)+.8*lp(rng.normal(size=len(t)),2500)*np.exp(-t/.03)
def bed(f0,f1,x,level,fi=.25,fo=.25):
    n=int(T(f1-f0)*SR); y=np.tile(x,n//len(x)+1)[:n].copy(); y*=V*db(level)/rms(y); a=int(fi*SR); b=int(fo*SR); y[:a]*=np.linspace(0,1,a); y[-b:]*=np.linspace(1,0,b); put(y,T(f0),0,norm=False)
def pop(f=520,d=.07): t=tt(d); return np.sin(2*np.pi*(f*t+f*9*t*t))*np.minimum(1,t/.003)*np.exp(-t/.018)
def pops(f0,f1,rate,l,pan=.4,lo=420,hi=1100):
    t=T(f0)
    while t<T(f1): put(pop(lo+(hi-lo)*rng.random()),t,l-5*rng.random(),pan*(2*rng.random()-1)); t+=1/rate*(.4+1.2*rng.random())
def fizz(d): x=hp(rng.normal(size=int(d*SR)),3800)*(rng.random(int(d*SR))<.02); return lp(x,11000)
def splat(d=.16): t=tt(d); return lp(rng.normal(size=len(t)),1500)*np.exp(-t/.03)+.8*np.sin(2*np.pi*(240-500*t)*t)*np.exp(-t/.03)
def puff(d=.22): t=tt(d); return lp(rng.normal(size=len(t)),620)*np.minimum(1,t/.006)*np.exp(-t/.05)+.7*np.sin(2*np.pi*74*t)*np.exp(-t/.05)
def psst(d=.9,n=5):
    y=np.zeros(int(d*SR)); t=0
    for k in range(n): dd=.07+.08*rng.random(); x=bp(rng.normal(size=int(dd*SR)),2300+1500*rng.random(),7500)*np.sin(np.pi*tt(dd)/dd)**.8; a=int(t*SR); y[a:a+len(x)]+=x[:max(0,len(y)-a)]; t+=dd+.03+.05*rng.random()
    return y
def buzz(f0,f1,l0,l1,p0,p1,hz=182):
    d=T(f1-f0); t=tt(d); u=t/d; f=hz*(1+.05*np.sin(2*np.pi*5.3*t)+.03*np.sin(2*np.pi*13*t)); ph=np.cumsum(f)/SR; x=2*(ph%1)-1; x=bp(x,240,3600)*(1+.25*np.sin(2*np.pi*31*t)); g=10**((l0+(l1-l0)*u)/20)*np.minimum(1,np.minimum(t/.06,(d-t)/.05)); x=x/rms(x)*V*g; n=len(x); a=int(T(f0)*SR); m=min(n,N-a); p=p0+(p1-p0)*u; bus[a:a+m,0]+=(x*np.sqrt((1-p)/2)*1.414)[:m]; bus[a:a+m,1]+=(x*np.sqrt((1+p)/2)*1.414)[:m]
def gulp(): t=tt(.2); return np.sin(2*np.pi*np.cumsum(330*np.exp(-t/.07)+95)/SR)*np.sin(np.pi*np.minimum(1,t/.2))**.7+.3*splat(.2)
def wood(d=.12): t=tt(d); return (np.sin(2*np.pi*410*t)+.6*np.sin(2*np.pi*730*t+1))*np.exp(-t/.018)+.4*lp(rng.normal(size=len(t)),2600)*np.exp(-t/.008)

def boom(d=1.5,f=52): t=tt(d); return (np.sin(2*np.pi*(f*t+14*np.exp(-t/.05)*t))*np.exp(-t/.16)+.55*lp(rng.normal(size=len(t)),240)*np.exp(-t/.34))*np.minimum(1,t/.006)
def crackle(d=1.1): n=int(d*SR); x=np.zeros(n); k=(rng.random(170)**1.5*n*.95).astype(int); x[k]=rng.random(170)*(1-k/n); return bp(x,1500,9000)
def bell(d=3.2,f=208): t=tt(d); return sum(a*np.sin(2*np.pi*f*m*t+p)*np.exp(-t/r) for m,a,p,r in ((.5,.55,0,1.7),(1,1,1,1.25),(1.19,.6,2,.8),(1.5,.4,.3,.65),(2,.55,.7,.5),(2.51,.3,1.2,.3),(3.01,.2,.2,.2)))*np.minimum(1,t/.003)
def clink(f=2900,d=.35): t=tt(d); return sum(a*np.sin(2*np.pi*f*m*t+m)*np.exp(-t/r) for m,a,r in ((1,1,.07),(1.62,.6,.05),(2.31,.35,.03)))
def munch(d=.13): t=tt(d); return bp(rng.normal(size=len(t)),500,2600)*np.exp(-t/.022)+.7*splat(d)
def cloth(d=.34): t=tt(d); return bp(rng.normal(size=len(t)),350,2100)*np.sin(np.pi*t/d)**1.6*(1+.5*np.sin(2*np.pi*23*t))
def boing(d=.45,f=190): t=tt(d); return np.sin(2*np.pi*np.cumsum(f*(1+.32*np.exp(-t/.16)*np.sin(2*np.pi*13*t)))/SR)*np.exp(-t/.13)*np.minimum(1,t/.004)
def squeak(f0=700,f1=1150,d=.10): t=tt(d); f=f0+(f1-f0)*np.sin(np.pi*t/d); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/d)
def stretch(d=.5): t=tt(d); f=130+330*(t/d)**1.6; x=np.sin(2*np.pi*np.cumsum(f*(1+.03*np.sin(2*np.pi*37*t)))/SR); return x*np.sin(np.pi*np.minimum(1,t/d))**.5*(1+.4*np.sin(2*np.pi*37*t))
def under(f,l0=-6):   # into / out of the juice
    x=lp(rng.normal(size=int(.5*SR)),520)*np.sin(np.pi*tt(.5)/.5)**1.4; put(x,T(f)-.26,l0-6); put(gulp(),T(f-1),l0+1); pops(f-6,f+20,24.,l0-4,.6,260,820)
def fw(f,l=-9,pan=0,cr=1):
    put(boom(1.5,44+16*rng.random()),T(f),l,pan)
    if cr: put(crackle(),T(f+9),l-9,pan)

def bray(d=1.0,hee=.42,f=300):
    """a donkey: a squeaky breath in, a rough breath out"""
    t=tt(d); u=t/d; inn=u<hee; f0=np.where(inn,f*(1.9+.5*np.sin(np.pi*u/hee)),f*(.95-.25*(u-hee)/(1-hee))); ph=np.cumsum(f0*(1+.02*np.sin(2*np.pi*27*t)))/SR; x=2*(ph%1)-1; x=bp(x,500,2600)+.8*bp(x,250,900)
    g=np.where(inn,np.sin(np.pi*np.clip(u/hee,0,1))**.7*.6,np.sin(np.pi*np.clip((u-hee)/(1-hee),0,1))**.5); return x*g*(1+.35*np.sin(2*np.pi*33*t))+.25*bp(rng.normal(size=len(t)),900,4000)*g
def chirp(f=3200): t=tt(.09); return np.sin(2*np.pi*(f*t+2600*np.sin(2*np.pi*11*t)/(2*np.pi*11)))*np.sin(np.pi*t/.09)
def rumble(d): t=tt(d); return lp(rng.normal(size=len(t)),170)*(1+.7*np.sin(2*np.pi*(5+2*np.sin(3*t))*t))+.5*np.sin(2*np.pi*np.cumsum(70+26*np.sin(2*np.pi*1.7*t))/SR)
def breath(d=.6): t=tt(d); return bp(rng.normal(size=len(t)),700,3200)*np.sin(np.pi*t/d)**1.5
def whistle(d,f0,f1): t=tt(d); f=f0+(f1-f0)*(t/d); return (np.sin(2*np.pi*np.cumsum(f*(1+.012*np.sin(2*np.pi*6*t)))/SR)+.06*bp(rng.normal(size=len(t)),1500,5000))*np.sin(np.pi*t/d)**.6
def dirt(d=.3): t=tt(d); return bp(rng.normal(size=len(t)),220,2400)*np.minimum(1,t/.01)*np.exp(-t/.07)+.5*puff(d)
def rustle(d): t=tt(d); return bp(rng.normal(size=len(t)),1800,8500)*(.5+.5*np.abs(np.sin(2*np.pi*1.3*t+2*np.sin(2*np.pi*.37*t))))
# ---- air: the hall with its fires; night at home; morning in the wood; the wind on the mound; the village
fire=lp(rng.normal(size=5*SR),260)+.35*bp((rng.random(5*SR)<.0006)*rng.normal(size=5*SR)*40,900,7000); wind=lp(smp('wind'),900); cr=hp(smp('cricket'),2500); walla=bp(smp('crowd'),260,2700); yell=bp(smp('crowd_yell'),260,5200)
bed(0,CA+1,fire,-21,.03,.2); bed(CA-2,RUN0+8,cr,-20,.3,.4); bed(RUN0+4,w9[2]-2,wind,-22,.4,.3); bed(w9[2]-6,FILL+4,lp(wind,240),-20,.2,.2); bed(FILL,w12[0]-2,wind,-21,.3,.3)
t=T(RUN0+22)
while t<T(w11[0]):
    if not (T(w9[2]-4)<t<T(FILL)):
        for k in range(rng.integers(2,5)): put(chirp(2900+900*rng.random()),t+.11*k,-22-4*rng.random(),.7*(2*rng.random()-1))
    t+=.9+1.2*rng.random()
bed(w12[0]-8,w12[1]+6,wind,-13,.35,.4); bed(w12[1]-4,w14[0]-14,wind,-18,.4,.3); bed(w14[0]-20,END[14]+4,wind,-11,.35,.8)
bed(w12[0]-4,w12[2]+10,rustle(4.),-17,.3,.5); bed(w14[0]-16,w14[1]+2,rustle(3.),-15,.3,.4)
bed(VIL+4,END[16]+10,walla,-18,.5,.06); bed(VIL+12,w15[0]+14,yell[:int(5*SR)],-14,.4,.5)
# ---- 0 the secret is about to come out
put(smp('gasp'),T(1),-9); heart(8,w0[4]-10,104,128,-11,-7)
for f,p in ((w0[1]-2,-.4),(w0[2]-1,0),(w0[4]-3,.3)): put(squeak(900,1300,.07),T(f),-15,p)
chop=w0[5]+3; put(cloth(.26),T(w0[4]-9),-11,.4); put(splat(.18),T(chop-1),-4,.15); put(wood(.16),T(chop),-3,.15); put(deep(.5,90,50),T(chop),-2)
for k in range(9): put(pop(380+320*rng.random(),.06),T(chop+7+2.2*k+rng.random()),-13-k*.8,.5*(2*rng.random()-1))
# ---- 1 the hair nobody cuts
put(cloth(.4),T(w1[1]),-13); put(cloth(.3),T(w1[2]-4),-11)
for k in range(4): put(chirp(3600+200*k),T(w1[2]+2+4*k),-17,.2)
for k in range(3): put(squeak(620,760,.08),T(w1[2]+4+5*k),-16,.1*(-1)**k)
put(wood(.1),T(w1[4]),-13); put(stretch(.4),T(w1[4]+4),-17)
# ---- 2 today he is called
k=0
while w2[0]-2+7*k<w2[1]+14: step(-9-k*.3,T(w2[0]-2+7*k),.5-.08*k); k+=1
for k in range(2): put(pop(560+80*k,.08),T(w2[1]-1+8*k),-10,-.1)
put(clink(3100,.2),T(w2[1]+16),-13,.3); put(clink(3500,.2),T(w2[1]+19),-14,.3); put(pop(820,.08),T(w2[2]-2),-10,.3); put(gulp(),T(w2[2]+8),-9,.3)
# ---- 3 forget it
put(wood(.14),T(w3[0]-3),-10); step(-10,T(w3[0]-6),.3); step(-10,T(w3[0]+1),.3); put(pop(700,.08),T(w3[1]-2),-7)
for k in range(3): put(squeak(560,820,.13),T(w3[2]+7*k),-14,.2*(-1)**k)
put(cloth(.2),T(w3[3]-3),-11,.3); put(deep(.35,90,58),T(w3[3]+1),-7)
for k in range(4): put(pop(900-110*k,.06),T(w3[4]+2.5*k),-12,.1*k)
put(scrape(.34),T(w3[5]),-6); put(deep(.6,88,46),T(w3[5]+9),0); put(gulp(),T(w3[5]+15),-6,.4)
# ---- 4 the crown comes off
put(wood(.16),T(w4[0]-14),-6,.3); put(wood(.16),T(w4[0]-4),-7,.3); put(squeak(300,420,.16),T(w4[0]-1),-15,.3)
put(ring(.9),T(w4[1]-2),-10); put(stretch(.42),T(w4[1]),-13); put(clink(2300,.3),T(w4[1]+12),-11,.3); heart(w4[1]+14,w4[3]-4,100,112,-11,-8)
put(pop(430,.1),T(w4[3]-1),-1,.2); put(boing(.6,210),T(w4[3]),-4,.2); put(smp('gasp'),T(w4[3]+4),-7,.3)
for k in range(5): put(tick(2100+200*k),T(w4[3]+9+3*k),-15,.2*(-1)**k)
# ---- 5 the ears
put(cloth(.16),T(w5[1]-6),-9); put(boing(.7,150),T(w5[1]-2),1,-.1); put(boing(.6,178),T(w5[1]+1),-2,.1); put(deep(.5,92,50),T(w5[1]-1),-1)
for a in (2,9,16): put(squeak(480,760,.08),T(w5[2]+a),-10,.2*(-1)**a); put(pop(620,.06),T(w5[2]+a+2),-13)
put(bray(.95),T(END[5]-1),-7); under(CA,-4)
# ---- 6 no food, no sleep
put(clink(1900,.25),T(w6[1]-1),-10,.1); put(clink(2150,.2),T(w6[1]+6),-13,.1); put(boing(.35,260),T(w6[2]-1),-9); put(scrape(.25),T(w6[2]+2),-15); put(wood(.2),T(w6[2]+9),-10)
put(cloth(.4),T(SW+2),-9,-.2); put(squeak(260,330,.2),T(SW+5),-13,-.2); put(pop(520,.09),T(w6[3]+5),-6,.3); put(puff(.25),T(w6[3]+12),-10,.3)
for k in range(3): put(cloth(.22),T(w6[3]+14+13*k),-15,-.2)
# ---- 7 it burns
bed(w7[0]-4,RUN0,rumble(4.),-9,.8,.1); bed(w7[1],RUN0+2,fizz(4.),-18,.5,.1); heart(w7[0]+2,RUN0-4,96,138,-10,-5)
for k in range(6): put(pop(260+60*k,.1),T(w7[1]+6*k),-9+k*.5,.2*(-1)**k)
# ---- 8 out, and down
put(deep(.5,94,50),T(RUN0),-1); put(cloth(.3),T(RUN0),-7); f=RUN0+9; k=0
while f<RUN1: step(-8-(3 if f>RUN0+30 else 0),T(f),.25*(-1)**k); f+=5.07; k+=1
put(wood(.22),T(RUN0+20),-3,.3); put(dirt(.3),T(RUN1),-7); f=DIG0+5; k=0
while f<DIG1+2: put(scrape(.16),T(f-3),-9,.1); put(dirt(.34),T(f+1),-3,-.1); put(dirt(.2),T(f+8),-11,-.5); f+=12; k+=1
# ---- 9 tell it to the ground
put(puff(.2),T(DIG1+4),-7); put(breath(.7),T(w9[1]-10),-12)
for a,b in ((w9[2]-3,w9[3]-2),(w9[3]+2,w9[4]-1)): put(psst(T(b-a),5),T(a),-15)
for k in range(9): put(pop(900-62*k,.09),T(w9[2]+4+8*k),-14,.25*(-1)**k)
bed(w9[2]-2,END[9]+8,rumble(3.),-19,.3,.5); put(ring(1.1),T(w9[5]),-15); put(breath(1.0),T(END[9]+3),-6); put(pop(760,.09),T(END[9]+20),-12)
# ---- 10 nothing happened
for f in (w10[0]+4,w10[0]+14,FILL-5): put(dirt(.45),T(f),-4,.1); put(deep(.3,80,52),T(f+1),-8)
k=1
while FILL+9.24*k<w10[2]-5: put(thump(84),T(FILL+9.24*k),-3); put(dirt(.14),T(FILL+9.24*k),-9); k+=1
put(whistle(.20,1500,1720),T(w10[2]-3),-14,.1); put(whistle(.34,1720,1420),T(w10[2]+5),-14,.1); k=0
while w10[3]+7*k<w11[0]-4: step(-11-k,T(w10[3]+7*k),.1+.08*k); k+=1
# ---- 11 days fly; something grows
for k,f in enumerate(np.arange(w11[0]+2,w11[3]-4,7.)): put(tick(2100 if k%2 else 2600),T(f),-15,.3*(-1)**k)
for b,n in ((w11[1]+10,10),(w11[2]-4,10)): bed(b,b+14,cr,-19,.15,.2)
for base,ks in ((w11[2]-2,(2,6,12,15,19,22,25)),(w11[3]-3,(0,5,9))):
    for q,a in enumerate(ks): put(pop(430+70*q,.09),T(base+a+2),-5-(base<w11[3]-4)*2,.5*(2*rng.random()-1)); put(stretch(.3),T(base+a),-17)
put(boing(.4,240),T(w11[3]+2),-10)
# ---- 12 the wind finds them
for k in range(3): put(pop(640+120*k,.09),T(w12[1]+1+4*k),-5,(-.4,0,.4)[k])
for k in range(3): put(breath(.4),T(w12[2]-2+6*k),-13,.3*(-1)**k)
# ---- 13 they say it: the same words, in three small voices
def reed_voice(f0,f1,ratio,level,pan,delay=0):
    a=int(T(f0)*SR); b=min(N,int(T(f1)*SR)); sf.write('_r.wav',vo[a:b],SR); subprocess.run(['ffmpeg','-v','error','-y','-i','_r.wav','-af',f'asetrate={int(SR*ratio)},aresample={SR},atempo={1/ratio:.5f}','_r2.wav'],check=True); x,_=sf.read('_r2.wav'); x=hp(x,260); put(x*db(level),T(f0)+delay,0,pan,norm=False)
reed_voice(w13[0]-1,END[13]+2,1.32,-8,-.5,.012); reed_voice(w13[0]-1,END[13]+2,1.58,-10,.5,.024); reed_voice(w13[2]-1,w13[3]-1,1.45,-5,-.35,.0); reed_voice(w13[3]-1,END[13]+2,1.45,-5,.35,.0)
reed_voice(w13[3]-1,END[13]+2,1.32,-13,.0,.42); reed_voice(w13[3]-1,END[13]+2,1.32,-19,.0,.80)
for f,p in ((w13[2]-4,-.3),(w13[3]-4,.3)): put(boing(.35,230),T(f),-10,p)
# ---- 14 the whole village
for k in range(7): put(squeak(700+70*k,1100+70*k,.08),T(VIL+7+2*k),-12,.6*(2*rng.random()-1))
put(bray(1.1,.45,320),T(w14[1]-2),-6,.4); put(smp('gasp'),T(VIL+8),-8,-.3); k=0
while w14[0]+4+6*k<w15[0]+2: step(-11,T(w14[0]+4+6*k),-.6+.06*k); k+=1
# ---- 15 push one down, two come up
A1=w15[1]-3; A2=w15[2]+2; A3=w15[3]+3
put(pop(520,.09),T(w15[0]+7),-4,-.3)
for A,p in ((A1,-.3),(A2,.3)): put(cloth(.16),T(A),-10,p); put(dirt(.26),T(A+7),-3,p); put(deep(.3,92,58),T(A+7),-3,p); put(squeak(900,500,.12),T(A+6),-9,p); put(pop(600,.09),T(A+9+(p>0)*-4),-3,-p); put(boing(.35,240),T(A+10),-9,-p)
for k in range(5): put(pop(470+90*k,.09),T(A3+2*k),-4,(-.5,.5,-.3,.3,0)[k])
put(smp('gasp'),T(A3+1),-8)
for k in range(8): put(squeak(760+160*(k%3),1180+160*(k%3),.09),T(A3+10+5*k+rng.random()*2),-13,.5*(2*rng.random()-1))
# ---- 16 could you? and a hand on the shoulder
put(pop(700,.09),T(w16[0]-3),-8); put(cloth(.16),T(w16[1]-3),-12); put(ring(.6),T(w16[2]),-17); tap=END[16]+13
for k,f in enumerate(np.arange(w16[1],END[16]+7,9.)): put(thump(70),T(f),-13+k*1.1,.25); put(puff(.14),T(f),-17+k*1.1,.25)
put(boing(.3,170),T(END[16]+7),-13,.25)
for k in range(6): put(pop(700-60*k,.06),T(END[16]+20+1.4*k),-9-k*.6,.5*(-1)**k)
for a in (0,7): put(wood(.07),T(tap+a),-3,.1); put(pop(420,.07),T(tap+a),-7,.1)
put(smp('gasp'),T(END[16]+23),-5); put(squeak(900,1400,.1),T(END[16]+25),-10); heart(END[16]+34,LEN-6,118,126,-9,-7); bed(END[16]+12,LEN,cr,-23,.3,.1)
x=hp(rng.normal(size=int(.75*SR)),2400); put(lp(x,7500)*np.sin(np.pi*tt(.75)/.75)**.7,T(END[16]+47),-9,.2); put(squeak(480,760,.08),T(END[16]+44),-15,.3)
# the effects step back a little whenever someone is speaking
e=np.sqrt(np.convolve(vo*vo,np.ones(int(.06*SR))/int(.06*SR),'same')); g=np.clip(e/(V*.35),0,1); g=sosfilt(butter(1,6,'low',fs=SR,output='sos'),g); bus*=(1-(1-db(-4.5))*np.clip(g,0,1))[:,None]
# ---- mix
m=np.stack([vo,vo],1)+bus; m[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None]; sf.write('mix0.wav',m*.5,SR)
def meas(f): o=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; o=o[o.rfind('Summary'):]; return float(re.search(r'I:\s+(-?[\d.]+)',o)[1]),float(re.search(r'Peak:\s+(-?[\d.]+)',o)[1]),float(re.search(r'LRA:\s+(-?[\d.]+)',o)[1])
g=0.
for _ in range(4):
    I=meas('mix0.wav')[0]; subprocess.run(['ffmpeg','-v','error','-y','-i','mix0.wav','-af',f'volume={-14-I+g}dB,alimiter=limit={db(-2.4)}:attack=2:release=60:level=0','-ar','48000','mix.wav'],check=True); L=meas('mix.wav'); g+=-14-L[0]
print('LUFS, true peak, range',L); fx=np.sqrt(np.mean(bus**2)); print('effects vs voice rms dB',round(20*np.log10(fx/V),1))
