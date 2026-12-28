# losheet.py OUT COLS SCALE A-B[:STEP] : sheet of the rough pass, frame numbers printed
import sys,glob,os
from PIL import Image,ImageDraw
o,c,s,r=sys.argv[1:]; c=int(c); s=float(s); st=3
if ':' in r: r,st=r.split(':'); st=int(st)
a,b=map(int,r.split('-')); L=[f for f in range(a,b+1,st) if os.path.exists(f'film/work/lo/f{f:04d}.jpg')]
w,h=int(1080*s),int(1920*s); O=Image.new('RGB',(c*(w+2),-(-len(L)//c)*(h+2)))
for i,f in enumerate(L):
    im=Image.open(f'film/work/lo/f{f:04d}.jpg').convert('RGB').resize((w,h)); ImageDraw.Draw(im).text((3,2),str(f),fill='white',stroke_width=1,stroke_fill='black'); O.paste(im,(i%c*(w+2),i//c*(h+2)))
O.save(o,quality=86); print(len(L),O.size)
