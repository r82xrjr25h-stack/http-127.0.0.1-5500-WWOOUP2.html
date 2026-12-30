# sound.py - effects made from the story frames in film/words.json, mixed under vo.wav -> mix.wav (-14 LUFS, peak <= -1 dBTP)
import json,numpy as np,soundfile as sf,subprocess,re
from scipy.signal import butter,sosfilt,resample_poly
SR=48000; J=json.load(open('film/words.json')); (a1,a2,a3,a4,a5),(b1,b2,b3,b4,b5,b6,b7,b8),(c1,c2,c3,c4,c5)=J['pieces'][:3]; W=J['pieces']; END=J['ends']; LEN=J['len']; N=int(LEN/30*SR); rng=np.random.default_rng(5)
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
TH=W[3][0]; J2=W[10][0]-9; PA=END[14]+6; P1=max(PA+24,W[15][1]-6); PE=END[15]+4; PB=PE+36; L0=W[5][0]-14; L3=W[7][4]+2   # places, as in part2.js
hall=pink(4*SR)+.25*bp(rng.normal(size=4*SR),300,900); bed(0,JN+3,hall,-20,.02,.2)
wind=lp(smp('wind'),900); bed(JN-3,L0+20,wind,-17,.2,.8)
cr=hp(smp('cricket'),2500); bed(JN-3,TH+60,cr,-22,.3,1.2)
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
rattle(c3,s0+6,-17,-19,9,.2); whisk(s1-10,TH+10,2.1,-15,-.3); put(ring(1.),T(s1+9),-17,-.3)
# ======== second half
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
w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w16,w17,w18,w19,w20=W[3:]
# 4 the picture
put(wood(),T(w3[0]+11),-9,-.3); put(ring(.6),T(w3[1]+3),-14,.1); put(deep(.4,84,58),T(w3[1]+3),-4); put(ring(.8),T(w3[4]),-13,.1)
# 5 razor - no - brush
put(ring(.9),T(w4[1]+5),-10,0); put(deep(.35,78,56),T(w4[3]+2),-4)
for k in range(4): put(tick(2300),T(w4[3]+6+k*6),-19,-.2)
put(wood(),T(w4[4]+7),-7,.2); put(tick(1700),T(w4[4]+7),-14,.2)
# 6 the bowl rattles, 7 and is still
calm=w6[4]-1; whisk(w5[0],calm-2,3.0,-17,.1); rattle(w5[0]-6,w5[3]-2,-15,-9,11.5,.15); rattle(w5[3]-2,w6[0],-8,-10,12.5,.15); rattle(w6[0],calm-1,-13,-19,10.,.1); heart(w5[0]+6,calm-1,92,120,-9,-3)
put(splat(),T(w5[1]+5),-10,-.1); put(splat(),T(w5[3]+5),-7,-.3); pops(w6[1],calm-2,3.,-20)
put(ring(1.6),T(calm+4),-19,0)
nw=lp(smp('wind'),500); bed(L0,L3,nw,-21,.8,1.); bed(L0+30,w7[3],cr,-17,1.,.9); 
# 8 a night of whisking; foam grows, day comes
whisk(w7[0]-6,w7[4]-2,3.6,-15,.15); pops(w7[0]-10,w7[4]+6,13.,-15,.6,300,900); put(fizz(T(w7[4]+30-w7[0])),T(w7[0]),-24)
day=lp(smp('wind'),900); bed(w7[3],J2+4,day,-18,.9,.1)
put(puff(),T(w7[4]+7),-9,-.2)
# 9 out he comes; the whisper
up=w8[0]-2; put(puff(.3),T(up+1),-3); put(deep(.4,90,58),T(up+1),-3); pops(up,up+16,30.,-13,.6); put(puff(),T(up+15),-10,-.2)
for k in range(6): put(bp(rng.normal(size=int(.1*SR)),900,3000)*np.sin(np.pi*tt(.1)/.1),T(w8[2]+k*6),-18,-.2)
put(psst(1.0,6),T(END[8]+3),-11,-.35)
# 10 white with fear
put(deep(.45,86,55),T(w9[1]+3),0); heart(w9[1]+8,J2-3,88,126,-7,-1); rattle(w9[3],J2-4,-19,-13,9,.2); pops(J2-14,J2-1,22.,-13)
# 11 palace
bed(J2-2,PA+16,hall,-19,.1,.5); pops(J2+1,J2+14,16.,-15); put(deep(.4,84,56),T(w10[1]+2),-2); put(ring(.7),T(w10[2]+1),-13,.1); put(wood(.05),T(w10[2]+8),-16); put(tick(1500),T(w10[3]+4),-15,-.2)
whisk(J2+10,w11[0]+4,2.1,-18,.35); 
# 12 a place is ready
sh_=lambda f,l,p:put(bp(rng.normal(size=int(.16*SR)),500,4200)*np.sin(np.pi*tt(.16)/.16)**1.4,T(f),l,p)
for k in range(4): sh_(w11[2]-2+3*k,-13,-.3+.2*k)
put(puff(),T(w11[2]+9),-4); 
for k in range(3): put(puff(.14),T(w11[3]+3+9*k),-12,-.1)
# 13 calm whisking
whisk(w12[0]-6,w12[4]+2,2.1,-13,.2); pops(w12[0],w12[4],4.,-19); put(splat(),T(w12[4]+9),-8); pops(w12[4]+10,w12[4]+24,14.,-15)
# 14 razor, fly
put(ring(1.),T(w13[0]+7),-9,.1); heart(w13[1]+4,w14[1]+4,84,112,-8,-3); q=w13[3]; buzz(q-14,q-1,-22,-11,.8,.1); buzz(q-1,q+17,-11,-12,.1,-.05,176); buzz(q+17,w13[5]+3,-12,-19,-.05,-.2,196); put(pop(700),T(q-1),-9); put(tick(2600),T(w13[5]+3),-12,-.2)
# 15 not a tremble: the heart stops dead
put(ring(1.4),T(w14[2]+2),-20); fo=w14[4]+10; put(pop(600),T(w14[2]),-14,-.2); buzz(fo,fo+22,-14,-27,-.2,-.9,188)
# 16 into the blade
put(ring(1.8),T(PA+1),-8,0); put(deep(.6,74,44),T(PA+10),-3); bed(PA+8,PE+20,day,-17,.5,.5); put(psst(1.4,8),T(PA+20),-15,-.3); put(deep(.35,82,56),T(w15[3]),-4); put(deep(.35,82,56),T(w15[5]+4),-5)
for k in range(3): put(tick(2300),T(w15[6]+4+k*6),-18,-.4)
put(ring(1.2),T(PE+8),-12,0)
# 17 the king sees it
bed(PE+8,LEN,hall,-20,.5,.1); put(deep(.5,88,52),T(w16[3]+2),0); heart(w16[1],w16[5]-2,86,108,-9,-3); put(ring(.7),T(w16[3]+3),-14,.1); put(gulp(),T(w16[5]+1),-2)
# 18 whose hand trembles; silence, then
heart(w16[5]+16,w17[3]+8,108,122,-5,-3); rattle(w17[0],w17[3]+8,-19,-14,10,-.3); put(deep(.6,96,50),T(w17[4]),2); rattle(w17[4],w18[0]+4,-6,-9,13,-.1); rattle(w18[0]+4,w18[3],-14,-20,11,-.3)
# 19 the law
put(smp('gasp'),T(w18[1]-8),-9,-.3); put(deep(.45,84,54),T(w18[3]+2),0); heart(w18[3]+8,w19[1]-6,96,112,-9,-5)
# 20 he laughs, the gate goes up
for k in range(9): put(tick(1900+300*(k%3)),T(w19[1]-1+k*6.5),-15,.05); 
put(puff(),T(w19[1]+2),-6); put(splat(),T(w19[1]+4),-10); pops(w19[1],w19[1]+20,12.,-16); G0=w19[2]+3
for k in range(10): put(tick(1300+110*k),T(G0)+.30*(k/10)**.8,-11,-.1)
put(clang(.9),T(G0+9),-7,-.1); put(deep(.5,92,54),T(G0+9),-1)
yell=bp(smp('crowd_yell'),260,5200); k0=G0+8; k1=w20[1]+10; bed(k0,k1,yell[:int(T(k1-k0)*SR)+SR],-13,.25,1.3)
t=T(w19[3]-6)
while t<T(w20[0]+22): step(-14-4*rng.random(),t,.5*(2*rng.random()-1)); t+=.075+.05*rng.random()
# 21 open air; then the hands begin again
bed(w20[0]-20,LEN,wind,-16,1.2,.1); x=lp(bp(rng.normal(size=int(.8*SR)),350,1900),1700)*np.sin(np.pi*tt(.8)/.8)**1.5; put(x,T(w20[1]-2),-12); put(ring(1.),T(w20[2]),-19)
rattle(w20[2]+6,w20[3],-19,-13,10,.1); rattle(w20[3],w20[4],-11,-7,12,.1); rattle(w20[4],END[20]+8,-6,-16,14,.1); whisk(w20[4]-2,END[20]+6,6.5,-11,.1); pops(w20[4]-2,END[20]+10,26.,-11,.7,300,900); put(puff(.3),T(END[20]+6),-3)
put(pop(780,.09),T(LEN-22),-6,.2); put(pop(520,.08),T(END[20]+30),-12,-.3)
# ---- mix
m=np.stack([vo,vo],1)+bus; m[-int(.25*SR):]*=np.linspace(1,0,int(.25*SR))[:,None]; sf.write('mix0.wav',m*.5,SR)
def meas(f): o=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; o=o[o.rfind('Summary'):]; return float(re.search(r'I:\s+(-?[\d.]+)',o)[1]),float(re.search(r'Peak:\s+(-?[\d.]+)',o)[1]),float(re.search(r'LRA:\s+(-?[\d.]+)',o)[1])
g=0.
for _ in range(4):
    I=meas('mix0.wav')[0]; subprocess.run(['ffmpeg','-v','error','-y','-i','mix0.wav','-af',f'volume={-14-I+g}dB,alimiter=limit={db(-2.4)}:attack=2:release=60:level=0','-ar','48000','mix.wav'],check=True); L=meas('mix.wav'); g+=-14-L[0]
print('LUFS, true peak, range',L); fx=np.sqrt(np.mean(bus**2)); print('effects vs voice rms dB',round(20*np.log10(fx/V),1))
