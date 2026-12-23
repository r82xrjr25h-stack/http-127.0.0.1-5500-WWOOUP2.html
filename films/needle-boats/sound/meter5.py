"""meter5.py: the numbers of GAP.md section D for stems (voice, music, sfx after the mixer's gains) and for the finished mix. dB against the voice = RMS of the voice while it speaks."""
import numpy as np
from scipy.signal import find_peaks,butter,sosfiltfilt,stft
SR=48000
def bpf(x,a,b): return sosfiltfilt(butter(4,[a,b],'band',fs=SR,output='sos'),x,axis=0)
def env(x,w=.04,h=.01):
    p=(x**2).mean(1) if x.ndim==2 else x**2; c=np.concatenate([[0],np.cumsum(p)]); k=int(h*SR); n=int(w*SR); i=np.arange(0,len(p)-n,k); return 10*np.log10((c[i+n]-c[i])/n+1e-12)
def act(x,q=.08): e=10**(env(x,.05,.05)/20); return 20*np.log10(np.sqrt((e[e>q*e.max()]**2).mean()))
THIRD=np.array([200,250,315,400,500,630,800,1000,1250,1600,2000,2500,3150,4000,5000,6300,8000]); IMP=np.array([.0095,.0150,.0289,.0440,.0578,.0653,.0711,.0818,.0844,.0882,.0898,.0868,.0844,.0771,.0527,.0364,.0185])   # band importance, ANSI S3.5
def clear(V,B):
    """speech against everything else, only while the voice speaks: SNR in 1.5-4 kHz and an SII-like index (0-1, 1 = nothing masked)"""
    v=V.mean(1); b=B.mean(1); f,t,Z=stft(v,SR,nperseg=2048); _,_,Y=stft(b,SR,nperseg=2048); P,Q=np.abs(Z)**2,np.abs(Y)**2; e=P.sum(0); on=e>e.max()*10**-3.2; s=0
    for c,i in zip(THIRD,IMP): k=(f>=c*2**(-1/6))&(f<c*2**(1/6)); r=10*np.log10((P[k][:,on].sum(0)+1e-15)/(Q[k][:,on].sum(0)+1e-15)); s+=i*np.clip((r+15)/30,0,1).mean()
    k=(f>=1500)&(f<4000); r=10*np.log10((P[k][:,on].sum(0)+1e-15)/(Q[k][:,on].sum(0)+1e-15)); return r.mean(),np.percentile(r,10),s/IMP.sum()
def report(V,M,S,X=None,name=''):
    rv=act(V); d=len(V)/SR; es=env(S)-rv; pk,_=find_peaks(es,prominence=4,distance=8,height=-40); q=es[pk]; T=V+M+S if X is None else X; r=clear(V,M+S); lo=env(bpf(T,25,85),.06,.01)-rv; lp,_=find_peaks(lo,height=-16,prominence=5,distance=15)
    side=env(S[:,:1],.04)-env(S[:,1:],.04); w=(np.abs(side[pk])>1.2)&(q>-22); lowavg=act(bpf(T,20,60),0)-rv
    print(f"{name:14s} effects: {len(pk)/d:4.2f} peaks/s, median {np.median(q):5.1f}, top quarter {np.percentile(q,75):5.1f}, max {q.max():5.1f}, over -6 dB {100*(es>-6).mean():4.1f}% of the time | first 5 s {sum(pk<500)} | low hits {len(lp)/d:4.2f}/s, 20-60 Hz {lowavg:5.1f} | left/right {w.sum()/d:4.2f}/s | voice over the rest 1.5-4 kHz: mean {r[0]:4.1f}, worst tenth {r[1]:5.1f} dB, clarity {r[2]:.3f}"); return r

def words(V,B,W,n=12):
    """the n words that are hardest to hear: clarity index of each word alone (under .45 = a listener will miss it)"""
    f,t,Z=stft(V.mean(1),SR,nperseg=1024); _,_,Y=stft(B.mean(1),SR,nperseg=1024); P,Q=np.abs(Z)**2,np.abs(Y)**2; o=[]
    for i,w in enumerate(W):
        on=(t>=w['s'])&(t<=w['e']); s=0
        for c,g in zip(THIRD,IMP): k=(f>=c*2**(-1/6)-24)&(f<c*2**(1/6)+24); s+=g*np.clip((10*np.log10((P[k][:,on].sum()+1e-15)/(Q[k][:,on].sum()+1e-15))+15)/30,0,1)
        o.append((s/IMP.sum(),i,w.get('w',w.get('word','?')),round(w['s']*30)))
    o.sort(); print('hardest words:',' '.join(f"{w}[{i}]@{f}={s:.2f}" for s,i,w,f in o[:n]))
