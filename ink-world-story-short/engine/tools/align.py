#!/usr/bin/env python3
"""align.py VOICE.mp3 SCRIPT.txt OUT_raw.json ["hippo's=HH IH P OW Z" ...]
Word times for a voice file that came without them, made on this machine: no upload, no credits. Needs: pip install pocketsphinx, ffmpeg.
SCRIPT.txt is the lint format (BEAT | N | text) or plain text. Names the dictionary does not know are listed: give their sounds as extra arguments."""
import re,json,sys,subprocess,numpy as np
from pocketsphinx import Decoder
vo,script,out,*extra=sys.argv[1:]; T=[]
for l in open(script):
    l=l.strip()
    if l and l[0]!='#': T+=l.split('|')[-1].split()
norm=lambda w:re.sub(r"[^a-z']","",w.lower().replace('’',"'")); T=[t for t in T if norm(t)]; W=[norm(t) for t in T]
d=Decoder(samprate=16000,bestpath=False,beam=1e-80,wbeam=1e-60,pbeam=1e-80)
for e in extra: a,b=e.split('='); d.add_word(a,b,True)
miss=sorted({w for w in W if d.lookup_word(w) is None})
if miss: sys.exit('not in the dictionary, add their sounds: '+', '.join(miss))
pcm=subprocess.run(['ffmpeg','-v','error','-i',vo,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True,check=True).stdout
d.set_align_text(' '.join(W)); d.start_utt(); d.process_raw(pcm,full_utt=True); d.end_utt()
S=[(re.sub(r'\(\d+\)','',s.word),s.start_frame/100,(s.end_frame+1)/100) for s in (d.seg() or [])]; S=[s for s in S if s[0][0] not in '<[']
if [s[0] for s in S]!=W: sys.exit(f'only {len(S)} of {len(W)} words found: the text and the voice differ')
json.dump([dict(text=t,type='word',start=round(s[1],3),end=round(s[2],3)) for t,s in zip(T,S)],open(out,'w'))
a=np.frombuffer(pcm,np.int16).astype(float); rms=lambda s,t:np.sqrt(np.mean(a[int(s*16000):int(t*16000)]**2)+1); g=[(p[2],q[1]) for p,q in zip(S,S[1:]) if q[1]-p[2]>.12]
print(len(W),'words, last ends',S[-1][2],'s; loudness in pauses',round(np.median([rms(x+.03,y-.03) for x,y in g])) if g else '-','against',round(np.median([rms(s[1],s[2]) for s in S])),'in words (pauses must be far lower)')
