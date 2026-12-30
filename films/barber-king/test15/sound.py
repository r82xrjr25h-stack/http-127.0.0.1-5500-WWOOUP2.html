# sound.py - effects made from the story frames in film/words.json, mixed under vo.wav -> mix.wav (-14 LUFS, peak <= -1 dBTP)
import json,numpy as np,soundfile as sf,subprocess,re
from scipy.signal import butter,sosfilt,resample_poly
SR=48000; J=json.load(open('film/words.json')); (a1,a2,a3,a4,a5),(b1,b2,b3,b4,b5,b6,b7,b8),(c1,c2,c3,c4,c5)=J['pieces']; END=J['ends']; LEN=J['len']; N=int(LEN/30*SR); rng=np.random.default_rng(5)
wake=a3+5; pt=a4-14; gf=a5+2; JN=END[0]+13; r0=c1+3; r1=c2+6; s0=c4-7; s1=c5+19   # same numbers as film.js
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
# ---- air of the two places
pink=lambda n:lp(rng.normal(size=n),320,1)
hall=pink(4*SR)+.25*bp(rng.normal(size=4*SR),300,900); bed(0,JN+3,hall,-20,.02,.2)
wind=lp(smp('wind'),900); bed(JN-3,LEN,wind,-17,.2,.05)
cr=hp(smp('cricket'),2500); bed(JN-3,LEN,cr,-22,.3,.05)
walla=bp(smp('crowd'),250,2600); bed(JN-2,c2-1,walla,-20,.3,.12)          # the village chats, then stops dead when the hero sees them
# ---- hall
put(scrape(),T(a2-14),-14,.15); put(scrape(.36),T(a2+14),-13,.15)
rattle(a3-1,pt-1,-13,-8,pan=.2); heart(a3,gf-1,92,112,-7,-2)
put(deep(.45,84,58),T(pt),0); put(ring(),T(pt+3),-15,.3)
t=T(gf)                                                                   # the gate runs down its rails
for k in range(9): put(tick(1500+90*k),t+.166*(k/9)**.6,-12+k*.5,-.1)
put(deep(.6,96,50),T(gf+5),1); put(clang(),T(gf+5),-8); put(clang(.5),T(gf+8.5),-17)
rattle(gf+14,JN-6,-17,-20,9)                                             # shaking hands on the bars
# ---- village
whisk(JN+2,b3+2,3.2,-17,.0); put(deep(.4,80,58),T(b2+1),-2); put(ring(.9),T(b6+2),-10,.2)
put(deep(.4,84,56),T(b4),-5)
rattle(b6+9,b7,-15,-10,pan=.2); rattle(b7,c1+3,-9,-8,pan=.2); heart(b6+6,c1+4,96,118,-7,-1)
put(smp('gasp'),T(b7+3),-5,-.4); put(deep(.4,86,56),T(b7+1),-1)
def ez(u,e=.2): v=1/(1-e); return v*u*u/(2*e) if u<e else 1-v*(1-u)**2/(2*e) if u>1-e else v*(u-e/2)
cl=lambda u:max(0,min(1,u))
def steps(fa,fb,L,l0):
    last=None
    for f in np.arange(fa-1,fb+1,.1):
        q=int(np.floor(ez(cl((f-fa)/(fb-fa)))*L*.58/.60*2+.5))
        if last is not None and q!=last: step(l0,T(f),.25*(-1)**q)
        last=q
P2=(.46,4.10); P3=(-1.95,-.02); M=(-1.40,2.35); bz=[((1-u)**2*P2[0]+2*u*(1-u)*M[0]+u*u*P3[0],(1-u)**2*P2[1]+2*u*(1-u)*M[1]+u*u*P3[1]) for u in np.linspace(0,1,60)]
steps(r0,r1,float(np.hypot(2.14-P2[0],3.02-P2[1])),-9); steps(s0,s1,float(sum(np.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(bz,bz[1:]))),-9)
put(deep(.5,88,54),T(c2+3),0); heart(c3-2,s1-3,100,124,-5,-2)            # stops dead when he reaches the calm teacher
rattle(c3,s0+6,-17,-19,9,.2); whisk(s1-10,LEN,2.1,-15,-.3); put(ring(1.),T(s1+9),-17,-.3)
# ---- mix
m=np.stack([vo,vo],1)+bus; m[-int(.12*SR):]*=np.linspace(1,0,int(.12*SR))[:,None]; sf.write('mix0.wav',m*.5,SR)
def meas(f): o=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; o=o[o.rfind('Summary'):]; return float(re.search(r'I:\s+(-?[\d.]+)',o)[1]),float(re.search(r'Peak:\s+(-?[\d.]+)',o)[1]),float(re.search(r'LRA:\s+(-?[\d.]+)',o)[1])
g=0.
for _ in range(4):
    I=meas('mix0.wav')[0]; subprocess.run(['ffmpeg','-v','error','-y','-i','mix0.wav','-af',f'volume={-14-I+g}dB,alimiter=limit={db(-1.6)}:attack=2:release=60:level=0','-ar','48000','mix.wav'],check=True); L=meas('mix.wav'); g+=-14-L[0]
print('LUFS, true peak, range',L); fx=np.sqrt(np.mean(bus**2)); print('effects vs voice rms dB',round(20*np.log10(fx/V),1))
