# lay_en.py - the English take, a little quicker -> vo.wav, film/words.json (marks for the pictures) and capt.json (caption pieces)
import json,subprocess,soundfile as sf,numpy as np
R=json.load(open('en/a.json')); K=1.08; T0=.10; SR=48000
subprocess.run(['ffmpeg','-v','error','-y','-i','en/a.mp3','-af',f'atempo={K}','-ar',str(SR),'-ac','1','en/fast.wav'],check=True)
y,_=sf.read('en/fast.wav'); s=lambda t:T0+t/K
L={}; [L.setdefault(r['i'],[]).append(r) for r in R]
M=[[0,2,4,6,7,8],[0,1,2,3,4],[0,1],[0,1,2,3,4],[0,1,2,4,6,7],[0,1,2,3],[0,1,2],[0,1,2],[0,1,2,3,5],[0,1,2],[0,1,2],[0,1]]  # which caption piece starts each picture mark
P=[[max(0,round(s(L[i][c]['s'])*30)) for c in m] for i,m in enumerate(M)]
P[5][1]=P[5][0]+28; P[5][2]=P[5][0]+44; P[10][1]=max(P[10][1],P[10][0]+20)
E_=[round(s(L[i][-1]['e'])*30) for i in range(12)]; LEN=E_[11]+102
n=int(LEN/30*SR); o=np.zeros(n); a=int(T0*SR); z=min(len(y),n-a); o[a:a+z]=y[:z]; o*=.7/abs(o).max(); sf.write('vo.wav',o,SR)
json.dump({'pieces':P,'ends':E_,'len':LEN},open('film/words.json','w'))
tx=[[x.strip() for x in l.split('|')] for l in open('caps_en.txt') if l.strip()]
json.dump([dict(i=r['i'],j=r['j'],f0=round(s(r['s'])*30),w=tx[r['i']][r['j']]) for r in R],open('capt.json','w'))
for i,p in enumerate(P): print(i,p,E_[i],[b-a for a,b in zip(p,p[1:])],'gap',(P[i+1][0]-E_[i]) if i<11 else '')
print('LEN',LEN,LEN/30)
