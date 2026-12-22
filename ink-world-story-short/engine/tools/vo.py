#!/usr/bin/env python3
"""vo.py in.mp3 words_raw.json script.txt out.wav out_words.json [keep=0.15] [tempo=1.17]
Shortens every pause to `keep` seconds, speeds the voice up, and moves the word times along with it.
words_raw.json = the "words" list ElevenLabs returns with the generation ([{"text","start","end"}...]): exact times, no paid transcription.
Words keep the SCRIPT's spelling. script.txt = the lint format (BEAT | N | text) or plain text."""
import sys,json,re,subprocess,wave,numpy as np
src,wj,sc,out,oj=sys.argv[1:6]; keep=float(sys.argv[6]) if len(sys.argv)>6 else .15; tempo=float(sys.argv[7]) if len(sys.argv)>7 else 1.17; SR=48000
raw=[w for w in json.load(open(wj)) if w.get('type','word')=='word']; W=[(w['text'],w['start'],w['end']) for w in raw]
T=[l for l in open(sc).read().splitlines() if l.strip() and not l.startswith('#')]; S=' '.join(l.split('|')[-1].strip() for l in T).split()
if len(S)<len(W): sys.exit(f"script has {len(S)} words, voice has {len(W)}")
if len(S)>len(W): print(f"note: voice covers the first {len(W)} of {len(S)} script words")
S=S[:len(W)]; key=lambda t:re.sub(r'[^a-z0-9]','',t.lower())
for i,(a,b) in enumerate(zip(S,W)):
    if key(a)!=key(b[0]): sys.exit(f"word {i}: script '{a}' but voice '{b[0]}'")
a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",src,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32).copy()
k=int(.01*SR); e=np.sqrt((a[:len(a)//k*k].reshape(-1,k)**2).mean(1)); quiet=e<10**(-38/20)
segs=[];p=0;i=0;n=len(quiet)
while i<n:
    if not quiet[i]: i+=1; continue
    j=i
    while j<n and quiet[j]: j+=1
    if (j-i)*.01>keep:
        s0,s1=i*.01,j*.01
        if i==0: p=max(0,s1-.03)
        elif j>=n: segs.append((p,s0+.08)); p=None; break
        else: segs.append((p,s0+keep*.6)); p=s1-keep*.4
    i=j
if p is not None: segs.append((p,len(a)/SR))
f=int(.006*SR); o=[]
for s,t in segs:
    x=a[int(s*SR):int(t*SR)].copy(); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); o.append(x)
def mp(t):
    c=0.
    for s,q in segs:
        if t<s: return c/tempo
        if t<=q: return (c+t-s)/tempo
        c+=q-s
    return c/tempo
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-af",f"atempo={tempo},highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2,alimiter=limit=0.9,apad=pad_dur=0.9","-ar",str(SR),"-c:a","pcm_s16le",out],input=np.concatenate(o).tobytes(),check=True)
R=[dict(w=s.strip('"'),s=round(mp(b[1]),3),e=round(max(mp(b[2]),mp(b[1])+.06),3)) for s,b in zip(S,W)]; json.dump(R,open(oj,'w'))
d=R[-1]['e']-R[0]['s']; print(f"{len(R)} words, voice ends {R[-1]['e']:.2f}s, {len(R)/d:.2f} words/s")
print(' '.join(f"{r['w']}@{round(r['s']*30)}" for r in R))
