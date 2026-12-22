#!/usr/bin/env python3
"""mix.py voice.wav music.wav sfx.wav out.wav seconds [music_db=-19] : voice in front, music at a fixed level under it (the references do not duck), effects already class-levelled by score.py.
Master: -14 LUFS, true peak under -2 dBTP. Prints the four numbers to compare with references/sound.md."""
import sys,os,json,subprocess,re,numpy as np
v,m,s,out,dur=sys.argv[1:6]; dur=float(dur); md=float(sys.argv[6]) if len(sys.argv)>6 else -19; SR=48000
def rd(p): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","2","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
n=int(dur*SR); fit=lambda x:np.pad(x,((0,max(0,n-len(x))),(0,0)))[:n]; V,M,S=map(fit,map(rd,(v,m,s)))
def act(x,q): k=int(.05*SR); e=np.sqrt((x[:len(x)//k*k].mean(1).reshape(-1,k)**2).mean(1)); return np.sqrt((e[e>q*e.max()]**2).mean())
rv=act(V,.08); V*=.1/rv; M*=.1/act(M,.02)*10**(md/20)               # voice RMS = -20 dBFS = the reference inside sfx.wav
S=np.where(np.abs(S)>.35,np.sign(S)*(.35+.45*np.tanh((np.abs(S)-.35)/.45)),S)   # only true hero hits touch this
x=V+M+S
if os.path.exists('work/ride.json'):                                # level ride written by score.finish(ride=...), eased over .4 s
    G=np.zeros(n+1); 
    for a,b,d in json.load(open('work/ride.json')): G[int(a/30*SR):int(b/30*SR)]=d
    r=int(.4*SR); C=np.concatenate([[0],np.cumsum(np.pad(G[:n],(r//2,r-r//2),'edge'))]); x=x*10**(((C[r:]-C[:-r])[:n]/r)/20)[:,None]
f=int(.12*SR); x[-f:]*=np.linspace(1,0,f)[:,None]
def ff(g,o=None):
    af=f"volume={g}dB,alimiter=limit=0.70:attack=4:release=60:level=0"; a=["ffmpeg","-hide_banner","-y","-f","f32le","-ar",str(SR),"-ac","2","-i","-","-af",af+("" if o else ",ebur128=peak=true")]+(["-ar","48000","-c:a","pcm_s24le",o] if o else ["-f","null","-"]); return subprocess.run(a,input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode(errors='ignore')
g=5.0
for _ in range(5): g+=-14.0-float(re.findall(r"I:\s+(-?[\d.]+) LUFS",ff(g))[-1])
ff(g,out); r=subprocess.run(["ffmpeg","-hide_banner","-i",out,"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr
print(re.findall(r"I:\s+-?[\d.]+ LUFS|LRA:\s+[\d.]+ LU|Peak:\s+-?[\d.]+ dBFS",r)[-3:], "target: -14 LUFS, LRA 2-3.5, peak under -2")
