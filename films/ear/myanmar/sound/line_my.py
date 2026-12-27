"""line_my.py: frames of the spoken lines (work/time.json) and of the picture hits that hang on them (same formulas as film/web/p1.js..p6.js)"""
import json
_t=json.load(open('work/time.json')); TT,NF_=_t['T'],_t['N']
R=lambda x:int(x+.5)
s=lambda i: R(TT[i][0][0])
e=lambda i: R(TT[i][-1][1])
at=lambda i,u: R(s(i)+(e(i)-s(i))*u)
pc=lambda i,j: R(TT[i][j][0])
R1=pc(1,1); R2=pc(1,2); G2M=pc(2,2)
NAME=pc(3,1)+5; SHOOT=pc(3,2)+8; T0=s(3)-4; KICK=[f for f in (T0-6,T0+10,T0+26,T0+42,T0+58) if f<SHOOT-10]
GO=pc(5,2)+2; FLY=pc(5,3)-6; FALL=[GO+17+4*k for k in range(4)]
DR=pc(6,2)+2; _w1,_w2=pc(7,1),pc(7,2); TAP=[f for f in (_w1+3,R((_w1+3+_w2+4)/2),_w2+4,_w2+16) if f<e(7)+6]; H2=s(8)+1; D1=pc(8,1); H3=pc(8,2)+1; D3=pc(8,3)
ON=pc(9,2)-2; OFF=pc(9,3)+4
NA=pc(10,1); NB=pc(10,2); BUF=s(11); BB=pc(11,2); SUN=s(12); DA=pc(12,1); DB=pc(12,2)
C0=s(13); C1=pc(13,1); C2=pc(13,2); C3=pc(13,3); RING=C3+8; HOLD=s(15)+12; LV=pc(15,2); LV3=pc(15,3); TA=s(16)+8; TB=pc(16,2)+8
HIT=pc(17,1)+6; LEAP=pc(17,2)+10; OPEN=s(18); BUF2=pc(18,1); THUMB=pc(18,2); THUMP=[pc(19,1)-8+10*k for k in range(4)]; ELE=pc(19,2); FLAG=s(20)+4; QA=pc(21,1)
