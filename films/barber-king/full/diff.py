# diff.py DIR EXT N : frame-to-frame change, finds jumps and dead frames
import sys,numpy as np
from PIL import Image
from concurrent.futures import ProcessPoolExecutor as P
D,X,N=sys.argv[1],sys.argv[2],int(sys.argv[3]); A=int(sys.argv[4]) if len(sys.argv)>4 else 0
def g(f): return np.asarray(Image.open(f'{D}/{f:04d}.{X}').convert('L').resize((180,320),Image.BILINEAR)).astype(np.float32)
if __name__=='__main__':
    with P(4) as e: F=list(e.map(g,range(A,N),chunksize=16))
    d=np.array([0]+[np.abs(F[i]-F[i-1]).mean() for i in range(1,len(F))]); J=[]
    for i in range(2,len(d)-1):
        m=np.median(d[max(1,i-4):i+5])
        if d[i]>1.7*m+1.2: J.append((i+A,round(float(d[i]),1),round(float(m),1)))
    print('jumps (frame, change, usual)',J); print('dead frames',[i+A for i in range(1,len(d)) if d[i]<.03]); print('mean change',round(float(d.mean()),2),'biggest',sorted([(round(float(v),1),i+A) for i,v in enumerate(d)])[-8:])
