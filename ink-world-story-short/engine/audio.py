#!/usr/bin/env python3
"""audio.py — demo film "The Box That Fished Gold Out of the Sea" (opening). Reads work/words.json + work/N, writes work/music.wav + work/sfx.wav. Copy and rewrite for every film."""
from score import *
f=lambda i:w(i)*30                                             # frame of word i
Q=60/92; b=lambda n:n*Q                                        # one loop, one tempo: 92 BPM, C minor (Cm Ab Fm G)
RIFF=[('C4',.5),('Eb4',.5),('D4',.25),('C4',.25),('G3',.5),('Ab3',.5),('C4',.5),('B3',1)]; PROG=['Cm','Ab','Fm','G7']
# full loop from frame 0: plucked bass and strings, bassoon riff
vamp(0,PROG*3,68,Q,'bass','pizz',.5,2); [line(b(4*k),RIFF,'bassn',84,0,Q) for k in (0,1)]
# the pier laughs: brass and xylophone join on the word
t=round(w(17)/Q)*Q; line(t,RIFF,'xylo',62,1,Q); line(t,RIFF,'mute',56,0,Q); [drum(t+k*Q,36,40) or drum(t+(k+.5)*Q,38,26) for k in range(6)]
line(w(29)-.02,[('Eb3',.3),('D3',.3),('C3',.9)],'tuba',88,0,Q)  # the boot gets three sad notes
# he explains: thin, bass and harp only; under water the same loop, celesta on top
t0=round(w(30)/Q)*Q; [add(t0+k*Q/2,.4,'harp',nt(['C4','Eb4','G4','C5','Ab3','C4','Eb4','Ab4'][k%8]),50) for k in range(8)]
t1=round(w(43)/Q)*Q; line(t1,[('G5',.5),('Eb5',.5),('C5',.5),('D5',.5),('Eb5',1),('C5',1)],'cel',84,0,Q); line(t1,[('C3',2),('G2',2)],'str',58,0,Q)
# ---- effects: every contact lands on its frame
bed(0,336,lap,'air'); bed(334,DUR*30-3,deep,'bed')
fx(3,pulley(.9),'light',.6)
fx(f(7)-4,splash_(1.0),'story',.6); fx(f(8)+9,splash_(.8,.8),'wash',.6)
fx(98,mixed(*[np.concatenate([np.zeros(int(a*SR)),drip(1100+q)]) for a,q in ((0,0),(.32,180),(.75,60))]),'tick',.65,-6)
fx(f(13)-7,knock(),'light',.6,2); fx(f(13),shimmer(),'story',.6)                             # MOTIF: knock of the lid + gold shimmer
bed(f(17)+1,f(21)+2,lambda d:crowd(d,1),'wash',5,.4,-1); fx(f(19)-2,gull(),'air',.8)
fx(f(21)+34,splash_(.5,.5),'light',.62); fx(f(29)-1,squeeze(.16,150),'light',.6,2); fx(f(29)+1,boom(.3,70),'light',.6,2)
fx(f(33),knock(),'light',.45,-3); fx(f(39),shimmer((1568,1976,2349)),'light',.5,3)
fx(f(43)-3,splash_(1.1,1.2),'story',.5,1); fx(f(43)+4,bubble(.9,26),'wash',.5)
for k,d in ((f(46),0),(f(49),1),(f(49)+14,2)): fx(k,gulp(),'story',.5,d-1)
fx(f(49)+12,bubble(.7,14),'light',.5,2)
finish(under=(f(43)-1,DUR*30+30))
