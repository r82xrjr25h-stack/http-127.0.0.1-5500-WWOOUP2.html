import subprocess,numpy as np
from PIL import Image
N=int(open('work/N').read()); p=subprocess.run(['ffmpeg','-v','error','-framerate','30','-i','film/frames/f%04d.jpg','-vf','scale=90:160','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout; A=np.frombuffer(p,np.uint8).reshape(-1,160,90,3).astype(float); print(A.shape); d=np.abs(np.diff(A,axis=0)).mean((1,2,3)); m=A.mean((1,2,3))
print('dark',[i for i in range(N) if m[i]<70]); print('frozen',[i+1 for i in range(N-1) if d[i]<.25]); k=[i for i in range(2,N-3) if d[i]>28 and d[i]>2.2*max(d[i-1],d[i+1])]; print('jumps',[(i+1,round(d[i])) for i in k])
fl=[i for i in range(1,N-1) if np.abs(A[i]-A[i-1]).mean()>12 and np.abs(A[i]-A[i+1]).mean()>12 and np.abs(A[i+1]-A[i-1]).mean()<.5*np.abs(A[i]-A[i-1]).mean()]; print('flash',fl)
for n in range(-(-N//564)):
    L=list(range(n*564,min(N,(n+1)*564),8)); o=Image.new('RGB',(15*168,-(-len(L)//15)*298))
    for i,f in enumerate(L):
        im=Image.open(f'film/frames/f{f:04d}.jpg').convert('RGB'); c=Image.open('caps/'+open('work/caps.txt').read().split('\n')[f]+'.png'); im.paste(c,(0,1237),c); o.paste(im.resize((168,298)),(i%15*168,i//15*298))
    o.save(f'work/sheet{n}.jpg',quality=88)
