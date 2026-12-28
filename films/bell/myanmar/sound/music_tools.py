"""music_tools.py: players shared by the Burmese films (five notes D E F# A B: pattala = marimba, small tuned gongs, hne = oboe, side drum and clapper)"""
from score import *
from music5 import S,pk,dagu,block
from music6 import dum,tek,riq,zill,groove,lead,comp,crash,pad,fat,light
import music6; from line_my import *
U5=['D4','E4','F#4','A4','B4','D5','E5','F#5','A5','B5','D6','E6','F#6','A6']; D5=U5[::-1]
F=lambda f:f/30
def cut(q,beats):
    o=[];b=0
    for n,d in q*4:
        if b>=beats-.01: break
        o.append((n,min(d,beats-b))); b+=d
    return o
def sec(a,b,beat=14.5): return S(a,b,max(1,round((b-a)/beat)))
ch=lambda z,*c: (list(c)*12)[:max(1,int(z.n//2))]
def pat(z,q,v=62,o=0):
    t=z.t(0)
    for n,d in q:
        if n!='-':
            for k in range(max(1,round(d/.25))): add(t+k*.25*z.q,.2,'marim',nt(n)+12*o+(0 if k%2==0 else -12),v-(8 if k%2 else 0),40)
        t+=d*z.q
def tune(a,b,q,cs=('D','Bm','D','A'),v=86,g=84,o=0,wide=False,beat=14.5):
    z=sec(a,b,beat); q=cut(q,z.n); lead(z.t(0),q,z.q,v,o); pat(z,q,56); comp(z,0,ch(z,*cs),64); groove(z,0,z.n,g)
    if wide: line(z.t(0),q,'str',80,o,z.q,40); line(z.t(0),q,'horn',72,o-1,z.q,84); line(z.t(0),q,'trump',62,o-1,z.q,56); [pad(z.t(2*i),1.95*z.q,c,50,'choir') for i,c in enumerate(ch(z,*cs))]
    return z
def low(a,b,ns=('B2','B2','D3','C#3'),v=78,beat=13,g=70):
    z=sec(a,b,beat); [(add(z.t(k),z.q*.55,'tuba',nt(ns[k%len(ns)])-12,v),add(z.t(k),z.q*.55,'bassn',ns[k%len(ns)],v-6),add(z.t(k),z.q*.4,'tbone',ns[k%len(ns)],v-16),dagu(z.t(k),v,50)) for k in range(z.n)]; g and groove(z,0,z.n,g,False); return z
def shiver(a,b,hi='A6',lo='F#6',v=52,step=2.6):
    """the needle: two high bells that cannot keep still"""
    n=int((b-a)/step); [(add(F(a+k*step),.16,'glock',hi if k%2 else lo,v+8*(k%4==0)),k%4==0 and add(F(a+k*step),.2,'pizz',nt(lo)-24,46)) for k in range(n)]
def ride(a,b,q,cs=('Bm','Bm','G','A'),v=88,beat=11,brass=True,g=92):
    """hoofs: long-short-short under a big line"""
    z=sec(a,b,beat); m=cut(q,z.n); line(z.t(0),m,'horn',v-6,0,z.q,76); line(z.t(0),m,'str',v-6,0,z.q,42); brass and line(z.t(0),m,'trump',v-20,0,z.q,56); C_=ch(z,*cs); groove(z,0,z.n,g)
    for k in range(z.n):
        c=C_[min(len(C_)-1,k//2)]; r=dict(Bm='B2',G='G2',A='A2',D='D3',Em='E2')[c]
        for u,w in ((0,1),(.5,.72),(.75,.8)): add(z.t(k+u),z.q*.22,'pizz',r,int(74*w),46); add(z.t(k+u),z.q*.2,'marim',nt(r)+12,int(56*w),60)
        dagu(z.t(k),70 if k%2==0 else 56,50)
    return z
