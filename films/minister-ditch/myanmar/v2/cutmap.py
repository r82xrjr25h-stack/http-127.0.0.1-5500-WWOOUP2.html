"""cutmap.py: new frame <-> source frame, the same curve as film/web/v2.js"""
import json,numpy as np
D=json.load(open('work/cut.json')); T=json.load(open('work/time.json'))['T']; R=D['R']; NN=D['N']; p=lambda i,j=0:T[i][j][0]; e=lambda i:T[i][-1][1]; g=lambda i:round(p(i)-3)
OWN=('again','heap','earth','town','who')
def src(r,x):
    K=r[2]; n=len(K)-1; d=lambda j:(K[j+1][1]-K[j][1])/max(.01,K[j+1][0]-K[j][0])
    def m(j):
        if j<=0: return d(0)
        if j>=n: return d(n-1)
        a,b=d(j-1),d(j); return 0 if a*b<=0 else 2*a*b/(a+b)
    if x<=K[0][0]: return K[0][1]+(x-K[0][0])*d(0)
    if x>=K[n][0]: return K[n][1]+(x-K[n][0])*d(n-1)
    i=0
    while x>K[i+1][0]: i+=1
    h=K[i+1][0]-K[i][0]; t=(x-K[i][0])/h; u=1-t; return K[i][1]*(1+2*t)*u*u+m(i)*h*t*u*u+K[i+1][1]*t*t*(3-2*t)-m(i+1)*h*t*t*u
A=[]
for r,s in zip(R,[q[1] for q in R[1:]]+[NN]): A.append((r,r[1],s,[src(r,n) for n in range(r[1],s+1)]))
def inv(f):
    """all new frames at which the old picture f is on the screen"""
    o=[]
    for r,a,b,S in A:
        if r[0] in OWN: continue
        for k in range(len(S)-1):
            if S[k]<=f<S[k+1]: o.append(a+k+(f-S[k])/(S[k+1]-S[k])); break
    return o
def at(f,near=None):
    o=inv(f); return (min(o,key=lambda n:abs(n-near)) if near is not None else o[0]) if o else None
