import sys
from PIL import Image,ImageDraw
D,X,W,C,out=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]; L=[]
for a in sys.argv[6].split(','):
    if ':' in a: s,e,k=map(int,a.split(':')); L+=list(range(s,e+1,k))
    else: L.append(int(a))
H=W*16//9; S=Image.new('RGB',(W*C,H*(-(-len(L)//C)))); d=ImageDraw.Draw(S)
for i,f in enumerate(L): S.paste(Image.open(f'{D}/{f:04d}.{X}').convert('RGB').resize((W,H)),(W*(i%C),H*(i//C))); d.text((W*(i%C)+3,H*(i//C)+2),str(f),fill='white',stroke_width=2,stroke_fill='black')
S.save(out,quality=88)
