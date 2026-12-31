"""score_my.py KIT vo/NN_sS.wav ... : trims silence, scores pronunciation with the Burmese checker, finds when each caption piece is spoken -> vo/NN_sS.json"""
import sys,re,json,os,torch,librosa,numpy as np,torchaudio.functional as AF
from transformers import Wav2Vec2ForCTC,AutoProcessor
torch.set_num_threads(int(os.environ.get('TH','4'))); d=sys.argv[1]+'/mms'; p=AutoProcessor.from_pretrained(d,target_lang='mya'); m=Wav2Vec2ForCTC.from_pretrained(d,target_lang='mya',ignore_mismatched_sizes=True).eval()
n=lambda s:re.sub(r'[\s။၊!|]','',s); L=[l.strip() for l in open('script_my.txt') if l.strip()]; W=json.load(open('windows.json')); V=p.tokenizer.get_vocab(); V=V.get('mya',V)
def ed(a,b):
    D=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        P=D; D=[i]
        for j,y in enumerate(b,1): D.append(min(P[j]+1,D[j-1]+1,P[j-1]+(x!=y)))
    return D[-1]
for f in sys.argv[2:]:
    i=int(os.path.basename(f)[:2]); y,_=librosa.load(f,sr=16000); e=np.sqrt(np.convolve(y**2,np.ones(320)/320,'same')); k=np.where(e>e.max()*.03)[0]; a,b=max(0,k[0]-400)/16000,min(len(y),k[-1]+1300)/16000
    with torch.no_grad(): lo=m(**p(y,sampling_rate=16000,return_tensors='pt')).logits[0]
    h=p.decode(lo.argmax(-1)); l=n(L[i]); cer=ed(n(h),l)/len(l)
    tok=[];own=[]
    for q,c in enumerate(L[i].split('|')):
        for ch in n(c):
            if ch in V: tok.append(V[ch]);own.append(q)
    al,sc=AF.forced_align(lo.log_softmax(-1)[None],torch.tensor([tok]),blank=p.tokenizer.pad_token_id); sp=AF.merge_tokens(al[0],sc[0].exp(),blank=p.tokenizer.pad_token_id); r=len(y)/16000/lo.shape[0]
    pcs=[]
    for q,c in enumerate(L[i].split('|')):
        z=[s for s,o in zip(sp,own) if o==q]; pcs.append(dict(w=c.strip(),s=round(z[0].start*r-a,3),e=round(z[-1].end*r-a,3)))
    win=W[i][1]-W[i][0]; json.dump(dict(a=a,b=b,cer=cer,pcs=pcs),open(f[:-4]+'.json','w'),ensure_ascii=False)
    gap=max([0]+[y2['s']-x['e'] for x,y2 in zip(pcs,pcs[1:])]); print('%s cer %.2f dur %.2f window %.2f ratio %.2f gap %.2f%s'%(os.path.basename(f)[:-4],cer,b-a,win,(b-a)/(win-.06),gap,('\n   '+l+'\n   '+n(h)) if cer>.12 else ''),flush=True)
