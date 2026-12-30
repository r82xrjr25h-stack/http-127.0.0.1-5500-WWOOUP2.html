# assemble.py OUT.mp4 [DIR EXT W] : frames + captions (pop) + mix -> one file; also a contact sheet with captions
import json,sys,subprocess
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
L=json.load(open('caps/list.json')); N=json.load(open('film/words.json'))['len']; CY=1534; C=[Image.open(f'caps/{i:02d}.png').convert('RGBA') if i<100 else Image.open(f'caps/{i}.png').convert('RGBA') for i in range(len(L))]
D,X,W=(sys.argv[2:5]+['fr','png','1080'][len(sys.argv[2:5]):]); W=int(W); K=W/1080
def one(f):
    im=Image.open(f'{D}/{f:04d}.{X}').convert('RGB')
    for i,c in enumerate(L):
        if c['f0']<=f<c['f1']:
            k=(1+.10*.62**(f-c['f0']))*K; q=C[i]
            if abs(k-1)>.002: q=q.resize((round(1080*k),round(260*k)),Image.LANCZOS)
            im.paste(q,((W-q.width)//2,round(CY*K)-q.height//2),q)
    return im.tobytes(),im.size
if __name__=='__main__':
    H=Image.open(f'{D}/0000.{X}').size[1]; full=W==1080; enc=['-preset','medium','-crf','16','-maxrate','10.8M','-bufsize','21.6M'] if full else ['-preset','veryfast','-crf','23']
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','mix.wav','-map','0:v','-map','1:a','-c:v','libx264',*enc,'-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:a','aac','-b:a','256k','-movflags','+faststart','-shortest',sys.argv[1]],stdin=subprocess.PIPE); th=[]
    with ProcessPoolExecutor(3) as e:
        for a in range(0,N,48):
            for f,(b,s) in zip(range(a,min(N,a+48)),e.map(one,range(a,min(N,a+48)),chunksize=4)):
                p.stdin.write(b)
                if f%12==0: th.append(Image.frombytes('RGB',s,b).resize((180,320),Image.LANCZOS))
    p.stdin.close(); p.wait(); w=12
    for q in range(0,len(th),84):
        t=th[q:q+84]; S=Image.new('RGB',(180*w,320*(-(-len(t)//w))))
        for i,x in enumerate(t): S.paste(x,(180*(i%w),320*(i//w)))
        S.save(f'final_sheet{q//84}.jpg',quality=86)
    print('ok',p.returncode)
