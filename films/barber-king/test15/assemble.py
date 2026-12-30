# assemble.py OUT.mp4 : frames + captions (pop) + mix -> one file; also saves a contact sheet with captions
import json,sys,subprocess,numpy as np
from PIL import Image
L=json.load(open('caps/list.json')); N=json.load(open('film/words.json'))['len']; CY=1534
def cap(n): return Image.open(f'caps/{n:02d}.png').convert('RGBA')
C=[cap(i) for i in range(len(L))]
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-i','mix.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','14','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:a','aac','-b:a','256k','-movflags','+faststart','-shortest',sys.argv[1]],stdin=subprocess.PIPE)
th=[]
for f in range(N):
    im=Image.open(f'fr/{f:04d}.png').convert('RGB')
    for i,c in enumerate(L):
        if c['f0']<=f<c['f1']:
            k=1+.10*.62**(f-c['f0']); q=C[i]
            if k>1.002: q=q.resize((round(1080*k),round(260*k)),Image.LANCZOS)
            im.paste(q,((1080-q.width)//2,CY-q.height//2),q)
    p.stdin.write(im.tobytes())
    if f%12==0: th.append(im.resize((180,320),Image.LANCZOS))
p.stdin.close(); p.wait(); w=12; h=-(-len(th)//w); S=Image.new('RGB',(180*w,320*h))
for i,t in enumerate(th): S.paste(t,(180*(i%w),320*(i//w)))
S.save('final_sheet.jpg',quality=88); print('ok',p.returncode)
