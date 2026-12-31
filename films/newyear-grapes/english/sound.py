# sound.py - effects made from the story frames in film/words.json, mixed under vo.wav -> mix.wav (-14 LUFS, peak <= -1 dBTP)
import json,numpy as np,soundfile as sf,subprocess,re
from scipy.signal import butter,sosfilt,resample_poly
SR=48000; J=json.load(open('film/words.json')); W=J['pieces']; w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11=W; END=J['ends']; LEN=J['len']; N=int(LEN/30*SR); rng=np.random.default_rng(5)
CA=w4[0]-5; CB=w5[1]-3; Z0=w2[0]+1; Z1=w5[3]+1; BUMP=w6[1]+17   # same numbers as film.js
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
# ---- air: the square, time standing still, the vineyard, the square again
walla=bp(smp('crowd'),260,2700); yell=bp(smp('crowd_yell'),260,5200); wind=lp(smp('wind'),900); cr=hp(smp('cricket'),2500)
bed(0,Z0+6,walla,-15,.03,.22); bed(Z1-1,LEN,walla,-16,.3,.1)
pad=lp(rng.normal(size=4*SR),190); bed(Z0+2,CA+2,pad,-22,.3,.1); bed(CB-2,Z1+3,pad,-22,.1,.1)
for a,b in ((Z0+12,CA-10),(CB+12,Z1-4)):
    for k,f in enumerate(np.arange(a,b,22.)): put(tick(2100 if k%2 else 2600),T(f),-19,.25*(-1)**k)      # the clock, alone
bed(CA-2,CB+3,wind,-17,.12,.12); bed(CA-2,CB+3,cr,-20,.2,.15)
# ---- fireworks, a little after they open
for f,p in ((3,.4),(20,-.5),(w0[2]-6,.4),(w0[5]+2,-.4)): fw(f+4,-12,p)
for f,p in ((w1[0]-4,-.5),(w1[0]+9,.5),(w1[1]+3,0),(w1[2]+4,.4),(w1[3]+8,-.5),(w2[0]-13,.4),(w2[0]-17,-.4)): fw(f+3,-10,p)
for f,p,l in ((Z1+1,.4,-4),(Z1+7,-.4,-6),(w6[1],.4,-13),(w7[0]+4,-.4,-14),(w9[0]+4,.4,-11),(w9[2]-2,-.4,-10),(w10[1],.4,-13),(w10[2]+4,-.4,-11),(w11[0]+4,.4,-13),(w11[1]+6,-.4,-12),(END[11]+26,-.3,-5),(END[11]+40,.4,-8),(END[11]+52,-.5,-8),(END[11]+60,.3,-9)): fw(f+3,l,p)
# ---- 0 midnight: the bell, the cloth, the grapes
for f in (2,44,88,132): put(bell(),T(f),-12,.1)
put(cloth(),T(w0[1]-6),-9,-.1); put(cloth(.28),T(w0[1]+4),-11,.1); step(-10,T(w0[1]-1),-.1); step(-11,T(w0[1]+6),.1); put(puff(.2),T(w0[1]+13),-7)
put(ring(.7),T(w0[2]+2),-12,.1); put(clink(1900,.2),T(w0[2]+3),-18)
k=0
while w0[3]+1+7*k<w0[4]-1: put(munch(),T(w0[3]+1+7*k),-6-k%2,.1*(-1)**k); k+=1
put(gulp(),T(w0[4]-1),-5); 
for k in range(5): put(pop(620+140*k,.08),T(w0[5]-3+3*k),-12,.25*(-1)**k)
put(ring(1.),T(w0[5]),-14)
# ---- 1 the whole square
bed(w1[0]-8,w2[0]-2,yell[:int(6*SR)],-13,.4,.5)
for k in range(7): put(munch(.1),T(w1[2]-4+9*k),-12,.5*(-1)**k)
for f,p in ((w1[2]+3,.4),(w1[3]+6,.3),(w1[4]+2,-.4)): put(tick(1900),T(f),-10,p); put(tick(1300),T(f+2),-12,p); put(squeak(1250,1500,.07),T(f+5),-15,p)
# ---- 2 stop
put(deep(.8,92,44),T(Z0+1),0); put(ring(1.8),T(Z0+3),-15); put(cloth(.3),T(w2[0]),-13); put(puff(.16),T(w2[0]+9),-10); put(pop(500,.09),T(w2[1]-1),-12,.2)
# ---- 3 the fruit speaks for itself
put(pop(820,.09),T(w3[0]+1),-3,.1); put(pop(1050,.08),T(w3[0]+4),-6,.2); put(boing(.3,300),T(w3[0]+5),-14); put(wood(.07),T(w3[1]+3),-13); put(squeak(600,900,.09),T(w3[2]+1),-13,-.1)
for k in range(5): put(pop(640+130*k,.08),T(w3[3]+3*k),-10,.3*(-1)**k)
for k in range(4): put(squeak(760,1080,.12),T(w3[4]+2+6.5*k),-10,.15*(-1)**k)
for k in range(7): put(pop(900-70*k,.06),T(w3[4]+14+1.3*k),-8-k*.6,.5*(-1)**k)
put(deep(.4,80,50),T(w3[4]+15),-4)
# ---- 4 into the grape; 1909
under(CA,-3); put(ring(.8),T(CA+15),-15,-.3); step(-13,T(w4[1]-2),-.3); step(-14,T(w4[1]+4),.3)
put(wood(.16),T(w4[2]-7),-8); pops(w4[2]-8,w4[3]-4,24.,-9,.6,240,640); put(deep(.7,84,46),T(w4[2]-3),-2); put(wood(.14),T(w4[2]+8),-10,.4); put(wood(.12),T(w4[2]+19),-12,-.4)
put(smp('gasp'),T(w4[2]-1),-8,.2); put(deep(.4,82,54),T(w4[3]-2),-4); heart(w4[3]+4,w4[4]-6,96,112,-10,-6)
put(ring(1.1),T(w4[4]),-7,.15); put(pop(760,.1),T(w4[4]-3),-8,.15); put(psst(1.0,6),T(w4[5]+8),-10,-.1)
# ---- 5 out again: the salesman
put(cloth(.2),T(w5[0]-4),-13); put(pop(560,.08),T(w5[0]),-10,.1); under(CB,-3); put(pop(700,.09),T(CB+14),-6); put(ring(.6),T(w5[2]+8),-9,.15)
put(deep(.7,96,46),T(w5[3]),1); put(smp('gasp'),T(w5[3]+1),-5,-.1); bed(Z1,w6[1],yell[int(2*SR):int(7*SR)],-12,.08,.7)
# ---- 6 under the table: bump
put(cloth(),T(w6[1]-1),-9); put(puff(.16),T(w6[1]+5),-11); put(wood(.2),T(BUMP),1); put(deep(.5,88,50),T(BUMP),-1)
for k in range(12): put(clink(2100+1700*rng.random(),.3),T(BUMP+2+1.7*k+rng.random()),-9-k*.9,.6*(2*rng.random()-1))
put(cloth(.25),T(w6[2]-1),-13); 
for k in range(3): put(cloth(.12),T(w6[2]+4+7*k),-17,.1)
# ---- 7 a heart goes under the cloth
f=w7[0]-3; k=0
while f<w7[1]+3: put(ring(.5),T(f),-15+.3*k,.6-.12*k); put(pop(900+60*k,.05),T(f+2),-17); f+=5; k+=1
put(cloth(),T(w7[1]-2),-11)
for k in range(4): put(squeak(1500,1750,.06),T(w7[1]+3+8*k),-19,.1); step(-16,T(w7[1]+4+7*k),.1)
put(deep(.6,94,50),T(w7[2]),1); put(smp('gasp'),T(w7[2]+1),-6,.3); put(ring(1.),T(w7[2]+4),-15); heart(w7[2]+8,w8[0]+6,112,96,-7,-9)
# ---- 8 talk to a person, not to the fruit
for k in range(3): put(cloth(.1),T(w8[0]+2+6*k),-17,.4)
put(puff(.1),T(w8[1]),-11,.4); put(pop(820,.09),T(w8[3]+1),-5,-.1); put(pop(1050,.07),T(w8[3]+4),-9,-.1)
for k in range(4): put(squeak(760,1080,.12),T(w8[4]+1+6.5*k),-9,.15*(-1)**k)
put(deep(.4,80,50),T(w8[4]+4),-5); put(cloth(.12),T(w8[4]+3),-12,.4)
# ---- 9 one thing is sure
put(cloth(),T(w9[0]-5),-11); step(-10,T(w9[0]+4),-.1); step(-10,T(w9[0]+11),.1); put(pop(700,.09),T(w9[1]),-8,.1); put(ring(1.1),T(w9[1]+4),-8,.15)
# ---- 10 twelve at once
put(clink(1700,.25),T(w10[0]),-11); 
for k in range(12): put(pop(420+45*k,.07),T(w10[1]-3+1.35*k),-6-.2*(k%3),.15*(-1)**k)
put(gulp(),T(w10[2]-5),-2); put(stretch(.36),T(w10[2]-2),-5); put(boing(.6,150),T(w10[2]+5),-3); put(deep(.5,88,50),T(w10[2]+4),-1)
for k in range(4): put(thump(96),T(w10[2]+13+10*k),-8,.15*(-1)**k)
# ---- 11 love, not sure
put(cloth(),T(w11[0]-7),-11,.3); step(-11,T(w11[0]+1),.3); step(-11,T(w11[0]+6),.3); put(pop(620,.09),T(w11[1]-1),-7); put(boing(.35,260),T(w11[1]),-13)
put(squeak(500,820,.4),T(w11[1]+8),-13,.05); put(ring(1.3),T(END[11]+14),-12)
for k in range(6): put(pop(640+110*k,.08),T(END[11]+15+3*k),-11,.3*(-1)**k)
bed(END[11]+24,LEN,yell[:int(5*SR)],-11,.5,.5); put(bell(),T(END[11]+30),-10,.1)
# ---- mix
dk=np.zeros(N)
for a_,b_,d_ in ((w5[3]+1,END[5]+3,7),(w11[1]+1,END[11]+3,8),(w1[4]-2,END[1],5),(w4[2]-1,w4[2]+22,5)): dk[int(T(a_)*SR):int(T(b_)*SR)]=d_   # effects step back under these words
dk=lp(dk,9); bus*=10**(-dk/20)[:,None]
m=np.stack([vo,vo],1)+bus; m[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None]; sf.write('mix0.wav',m*.5,SR)
def meas(f): o=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; o=o[o.rfind('Summary'):]; return float(re.search(r'I:\s+(-?[\d.]+)',o)[1]),float(re.search(r'Peak:\s+(-?[\d.]+)',o)[1]),float(re.search(r'LRA:\s+(-?[\d.]+)',o)[1])
g=0.
for _ in range(4):
    I=meas('mix0.wav')[0]; subprocess.run(['ffmpeg','-v','error','-y','-i','mix0.wav','-af',f'volume={-14-I+g}dB,alimiter=limit={db(-2.4)}:attack=2:release=60:level=0','-ar','48000','mix.wav'],check=True); L=meas('mix.wav'); g+=-14-L[0]
print('LUFS, true peak, range',L); fx=np.sqrt(np.mean(bus**2)); print('effects vs voice rms dB',round(20*np.log10(fx/V),1))
