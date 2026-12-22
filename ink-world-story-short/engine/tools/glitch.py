#!/usr/bin/env python3
"""glitch.py video|framesdir — find blocks that flash for 1-3 frames (bad-pixel squares in the bloom pass, missing textures)."""
import sys,cv2,glob,os,numpy as np
p=sys.argv[1]; F=[]
if os.path.isdir(p):
    for x in sorted(glob.glob(p+'/f*.jpg')): F.append((int(x[-8:-4]),cv2.imread(x,cv2.IMREAD_REDUCED_COLOR_8)))
else:
    c=cv2.VideoCapture(p); i=0
    while True:
        ok,f=c.read()
        if not ok: break
        F.append((i,cv2.resize(f,(135,240),interpolation=cv2.INTER_AREA))); i+=1
hit=[]
for i in range(3,len(F)-3):
    a=F[i][1].astype(np.int16); best=0
    for d in (1,2,3):
        q,r=F[i-d][1].astype(np.int16),F[i+d][1].astype(np.int16)
        m=((np.abs(a-q).max(2)>45)&(np.abs(a-r).max(2)>45)&(np.abs(q-r).max(2)<22)).astype(np.uint8)
        m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((7,7),np.uint8)); n,_,s,_=cv2.connectedComponentsWithStats(m)
        for k in range(1,n):
            x,y,w,h,ar=s[k]
            if ar>.86*w*h and .7<w/h<1.4:
                z=F[i][1][y+1:y+h-1,x+1:x+w-1].reshape(-1,3).astype(float)
                if z.std(0).max()<7 and z.mean(0).min()>165 and np.ptp(z.mean(0))<16: best=max(best,ar)
    if best>60: hit.append((F[i][0],int(best)))
print('square flashes:',hit)
