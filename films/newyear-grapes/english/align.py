# align.py TAKE.mp3 : English forced alignment of a whole take -> en/<take>.json (start,end of every caption piece) and what a recogniser hears
import sys,re,json,torch,librosa,torchaudio.functional as AF
from transformers import Wav2Vec2ForCTC,Wav2Vec2Processor
N='facebook/wav2vec2-large-960h-lv60-self'; p=Wav2Vec2Processor.from_pretrained(N); m=Wav2Vec2ForCTC.from_pretrained(N).eval(); V=p.tokenizer.get_vocab()
L=[[x.strip() for x in l.split('|')] for l in open('script_en.txt') if l.strip()]
for f in sys.argv[1:]:
    y,_=librosa.load(f,sr=16000)
    with torch.no_grad(): lo=m(p(y,sampling_rate=16000,return_tensors='pt').input_values).logits[0]
    tok=[];own=[]
    for i,l in enumerate(L):
        for j,c in enumerate(l):
            for w in re.sub(r"[^A-Z' ]",' ',c.upper().replace('-',' ')).split(): tok+=[V[a] for a in w]+[V['|']]; own+=[(i,j,w)]*len(w)+[None]
    tok=tok[:-1];own=own[:-1]
    al,sc=AF.forced_align(lo.log_softmax(-1)[None],torch.tensor([tok]),blank=0); sp=AF.merge_tokens(al[0],sc[0].exp(),blank=0); r=len(y)/16000/lo.shape[0]; R=[]
    for i,l in enumerate(L):
        for j,c in enumerate(l):
            z=[s for s,o in zip(sp,own) if o and o[:2]==(i,j)]; R.append(dict(i=i,j=j,w=c,s=round(z[0].start*r,3),e=round(z[-1].end*r,3),q=round(sum(a.score for a in z)/len(z),2)))
    json.dump(R,open(f.rsplit('.',1)[0]+'.json','w')); print(f,'%.1f s'%(len(y)/16000)); print(p.decode(lo.argmax(-1)))
    for a in R: print(a['i'],a['j'],a['s'],a['e'],a['q'],a['w'])
