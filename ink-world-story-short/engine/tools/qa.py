#!/usr/bin/env python3
"""qa.py final.mp4 : size, length, loudness, hard cuts (one-frame jump without blur or dissolve), black/duplicate frames"""
import sys,cv2,numpy as np,subprocess,re,os
p=sys.argv[1]; c=cv2.VideoCapture(p); fps=c.get(5); prev=None; D=[];H=[];L=[]
while True:
    ok,f=c.read()
    if not ok: break
    s=cv2.resize(f,(135,240)); h=cv2.calcHist([cv2.cvtColor(s,cv2.COLOR_BGR2HSV)],[0,1],None,[24,16],[0,180,0,256]); cv2.normalize(h,h); g=cv2.cvtColor(s,cv2.COLOR_BGR2GRAY); L.append(g.mean())
    if prev is not None: D.append(float(np.mean(cv2.absdiff(prev[0],g)))); H.append(float(cv2.compareHist(prev[1],h,cv2.HISTCMP_CORREL)))
    prev=(g,h)
D=np.array(D);H=np.array(H); cuts=[i+1 for i in range(2,len(D)-2) if H[i]<.6 and D[i]>3*max(D[i-1],D[i+1],1)]
a=subprocess.run(["ffmpeg","-hide_banner","-i",p,"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr
print(f"{len(D)+1} frames {fps} fps {int(c.get(3))}x{int(c.get(4))} {os.path.getsize(p)/1e6:.1f} MB"); print('hard cuts',cuts,'| frozen frames',int((D<.02).sum()),'| dark frames',int((np.array(L)<12).sum())); print(re.findall(r"I:\s+-?[\d.]+ LUFS|LRA:\s+[\d.]+ LU|Peak:\s+-?[\d.]+ dBFS",a)[-3:])
