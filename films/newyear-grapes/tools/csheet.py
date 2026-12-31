# csheet.py DIR OUT COLS W f1,f2|a:b:s : tiles of scanned frames with captions on
import sys,json
from PIL import Image,ImageDraw
D,O,C,W,L=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]; F=list(range(*[int(x) for x in L.split(':')])) if ':' in L else [int(x) for x in L.split(',')]
cap=json.load(open('caps/list.json')); H=W*16//9; S=Image.new('RGB',(W*C,H*(-(-len(F)//C))))
for n,f in enumerate(F):
    im=Image.open(f'{D}/{f:04d}.jpg').resize((W,H),Image.LANCZOS)
    for i,c in enumerate(cap):
        if c['f0']<=f<c['f1']: q=Image.open(f'caps/{i:02d}.png').resize((W,W*260//1080),Image.LANCZOS); im.paste(q,(0,round(1534*W/1080)-q.height//2),q)
    ImageDraw.Draw(im).text((3,2),str(f),fill='white',stroke_width=2,stroke_fill='black'); S.paste(im,(n%C*W,n//C*H))
S.save(O,quality=88)
