import sys,glob
from PIL import Image,ImageDraw
d,out,cols=sys.argv[1],sys.argv[2],int(sys.argv[3]); w=int(sys.argv[4]) if len(sys.argv)>4 else 400
F=sorted(glob.glob(d+'/f*.jpg')); 
if len(sys.argv)>5: a,b=map(int,sys.argv[5].split('-')); F=[x for x in F if a<=int(x[-8:-4])<=b]
h=w*16//9; R=(len(F)+cols-1)//cols; o=Image.new('RGB',(cols*w,R*h))
for i,x in enumerate(F):
    m=Image.open(x).resize((w,h),Image.LANCZOS); ImageDraw.Draw(m).text((6,4),x[-8:-4],fill='yellow'); o.paste(m,(i%cols*w,i//cols*h))
o.save(out,quality=88)
