# mixcheck.py KIT final16.wav : what the recogniser hears in the finished mix, line by line, against the script (spellings folded)
import sys,json,re,torch,soundfile as sf
from transformers import Wav2Vec2ForCTC,AutoProcessor
src=open('norm.py').read(); exec(src[src.index('def n('):src.index('R=[]')])
torch.set_num_threads(4); d=sys.argv[1]+'/mms'; p=AutoProcessor.from_pretrained(d,target_lang='mya'); m=Wav2Vec2ForCTC.from_pretrained(d,target_lang='mya',ignore_mismatched_sizes=True)
y,r=sf.read(sys.argv[2]); W=json.load(open('film/words.json')); L=[re.sub(r'[\s။၊!|]','',l) for l in open('script_my.txt') if l.strip()]; T=0
for i,(q,e) in enumerate(zip(W['pieces'],W['ends'])):
    s=q[0] if not isinstance(q[0],(list,dict)) else (q[0]['f'] if isinstance(q[0],dict) else q[0][0]); z=y[int((s-4)/30*r):int((e+4)/30*r)]
    with torch.no_grad(): h=p.decode(m(**p(z,sampling_rate=16000,return_tensors='pt')).logits[0].argmax(-1))
    a,b=n(L[i]),n(re.sub(r'\s','',h)); c=ed(a,b)/len(a); T+=c; print(i,round(c,2),h if c>.25 else '')
print('mean',round(T/len(L),3))
