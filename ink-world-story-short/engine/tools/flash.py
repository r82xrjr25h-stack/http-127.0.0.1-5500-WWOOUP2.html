#!/usr/bin/env python3
"""flash.py framesdir [first last] — anything (any colour, any shape) that shows for ONE frame only: the picture differs from both neighbours, the neighbours agree."""
import sys,cv2,glob,numpy as np
p=sys.argv[1]; a0=int(sys.argv[2]) if len(sys.argv)>2 else 0; a1=int(sys.argv[3]) if len(sys.argv)>3 else 10**9
fs=[x for x in sorted(glob.glob(p+'/f*.jpg')) if a0<=int(x[-8:-4])<=a1]; W=[]; out=[]
for x in fs:
    W.append((int(x[-8:-4]),cv2.imread(x,cv2.IMREAD_REDUCED_COLOR_4).astype(np.int16)))
    if len(W)<3: continue
    (f0,q),(f,m),(f2,r)=W[-3:]
    g=((np.abs(m-q).max(2)>42)&(np.abs(m-r).max(2)>42)&(np.abs(q-r).max(2)<26)).astype(np.uint8)
    g=cv2.morphologyEx(g,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); n,_,s,c=cv2.connectedComponentsWithStats(g)
    if n>1:
        k=1+int(np.argmax(s[1:,4]))
        if s[k,4]>180: out.append((f,int(s[k,4]),int(c[k][0]*4),int(c[k][1]*4)))
    W=W[-2:]
# fast thin things (ropes, rain, wheels) are flagged many frames in a row; a real flash stands alone
F=[o[0] for o in out]; out=[o for o in out if not any(0<abs(o[0]-g)<=2 for g in F)]
for o in out: print('frame %d  area %d  at x %d y %d'%o)
print(len(out),'one-frame flashes')
