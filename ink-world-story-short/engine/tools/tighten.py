# tighten.py in.mp3 out.wav keep_sec tempo : shorten every pause to keep_sec, speed up, tail pad 0.9 s
import sys,subprocess,re,numpy as np,wave
src,out,keep,tempo=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4])
raw=subprocess.run(["ffmpeg","-v","error","-i",src,"-ac","1","-ar","48000","-f","f32le","-"],capture_output=True).stdout
a=np.frombuffer(raw,np.float32).copy(); sr=48000
log=subprocess.run(["ffmpeg","-hide_banner","-i",src,"-af","silencedetect=n=-36dB:d=0.18","-f","null","-"],capture_output=True,text=True).stderr
st=[float(x) for x in re.findall(r"silence_start: (-?[\d.]+)",log)]; en=[float(x) for x in re.findall(r"silence_end: ([\d.]+)",log)]
segs=[];p=0.0
for s,e in zip(st,en):
    s=max(0,s); d=e-s
    if d<=keep: continue
    if s<=0.02: segs.append((p,0.0)); p=e-0.03; continue
    segs.append((p,s+keep*0.6)); p=e-keep*0.4
segs.append((p,min(len(a)/sr,p+999)))
fade=int(.006*sr); o=[]
for s,e in segs:
    x=a[int(s*sr):int(e*sr)].copy()
    if len(x)<2*fade: continue
    x[:fade]*=np.linspace(0,1,fade); x[-fade:]*=np.linspace(1,0,fade); o.append(x)
y=np.concatenate(o); 
p=subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar","48000","-ac","1","-i","-","-af",f"atempo={tempo},highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2,alimiter=limit=0.9,apad=pad_dur=0.9","-ar","48000",out],input=y.astype(np.float32).tobytes())
w=wave.open(out); print("duration",w.getnframes()/w.getframerate())
