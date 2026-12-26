#!/usr/bin/env python3
"""audio2.py: effects of the second Burmese cut. The effect list of the English film (audio.py) is read as it is; every cue moves to the new frame(s) that show its old picture. New shots get their own cues below."""
import re,json,bisect,numpy as np
from score import *
import score,sfx5 as X,music6 as M
from cutmap import R,NN,src,inv,p,g,e
M.film()
used=[0,0]
def c(f,x,z='S',lr=0,db=0,**k):
    q=inv(f); used[0]+=1; used[1]+=bool(q)
    for n in q: now(n,x,z,lr,db,**k)
def now(n,x,z='S',lr=0,db=0,**k): score.fx(n,x,dict(S='light',N='story',B='story',H='hero')[z],.5+.5*lr,db+(0 if z=='H' else -.3)+1.3*(z=='B'),**k)
def bed(a,b,make,cls='air',**k):
    for r,(n0,n1) in zip(R,[(r[1],s) for r,s in zip(R,[q[1] for q in R[1:]]+[NN])]):
        if r[0] in M.OWN: continue
        F=[n for n in range(n0,n1) if a<=src(r,n)<b]
        if len(F)>12: score.bed(F[0],F[-1],make,cls,**k)
def fx(f,x,cls,pan,db=0,**k):
    for n in inv(f): score.fx(n,x,cls,pan,db,**k)
T_=open('audio.py').read().split('\n'); a=[i for i,l in enumerate(T_) if l.startswith('def sh(')][0]; b=[i for i,l in enumerate(T_) if l.startswith('json.dump([[')][0]
ns=dict(globals()); exec('\n'.join(l for l in T_[a:b]),ns)
# --- new shots -----------------------------------------------------------------------------------------------
h=g(7); now(h+3,X.roof_tiles(1,8,.06),'N',.4,-2); now(h+8,X.foot_tok(1,2,.2),'S',.2); now(h+30,X.hm(5,'question'),'N',.1,1); now(h+44,X.raft_creak(1),'S',.4)
s0=g(9); ln=g(10)-s0; k=0
for t in np.arange(.0,ln-6,13):                                     # every scoop: blade, throw; the earth lands on the wall a second later, left and right in turn
    now(s0+t+7,X.shovel_dig(k%3 if k%3!=1 else 0,toss=True) if k%2==0 else X.schlonk(k%6,k%3),'N',-.15 if k%2 else .15,1,at=.05 if k%2==0 else .11); t2=s0+t+31
    if t2<g(10)+2: now(t2,X.slab_land(k%5),'S',(-.7,.7)[k%2],1)
    k+=1
now(s0+12,X.crowd_gasp(0),'S',-.5,-1); now(s0+ln*.55,X.moo(1,'huff'),'S',.6,-1)
w0,w1=g(19),g(20); score.bed(w0,w1,lambda d:tile(X.market_loop(0),d),'bed',db=-1); now(w0+8,X.finish_chime(1),'N',0,-2); now(w0+14,X.foot_tok(0,4,.17),'S',-.4); now(w0+34,X.wing_flap(0,3),'S',.5); now(w0+48,X.laugh_small(0,2),'S',.6); now(w0+72,X.beads(2),'S',-.5); now(w0+92,X.moo(2,'bliss'),'S',-.6,-1); now(w0+112,X.gong_soft(0),'N',0,-2)
q0=g(20); now(p(20,1)-1,X.finish_chime(0),'N',-.5,2); now(p(20,1)+8,X.wing_boing(2,'C#4'),'S',-.3); now(p(20,1)+16,X.tada(0),'S',-.4); now(p(20,3)-1,X.wing_boing(1,'A3'),'N',.5,2); now(p(20,3)+7,X.wobble_board(1,.5),'N',.4,1); now(p(20,3)+15,X.laugh_small(3,2),'S',.2,1)
now(p(16,1)-2,X.wing_slap(3),'S',-.3); now(p(16,1)+3,X.hm(7,'flat'),'S',.2)
a0=g(22); now(a0+12,X.wing_boing(2,'C#4'),'N',.2); now(a0+13,X.shovel_ring(1),'N',.3); now(a0+16,X.crowd_gasp(0),'S',-.4,-1)
for k,f in enumerate((1938,1943,1948)):
    for n in inv(f): now(n,X.plaque_drop(1,k),'S',(.6,0,-.6)[k],1)
json.dump([[int(p(i,j))-1,int(p(i,j))+9,-8] for i,j in ((8,3),(10,1),(13,1),(16,1),(18,2),(20,1),(20,3),(22,2),(3,3),(14,2),(11,2),(1,1),(9,1))],open('work/key.json','w'))
print('old cues used',used); finish(mute=M.MUTE,ride=M.RIDE); json.dump(M.CUE,open('work/music_cues.json','w'))
