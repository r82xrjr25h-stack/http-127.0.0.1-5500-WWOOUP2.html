"""line_my.py: frames of the spoken lines (work/time.json) and of the picture hits that hang on them (same formulas as film/web/n1.js..n5.js)"""
import json
_t=json.load(open('work/time.json')); TT,NF_=_t['T'],_t['N']
R=lambda x:int(x+.5)
s=lambda i: R(TT[i][0][0])
e=lambda i: R(TT[i][-1][1])
at=lambda i,u: R(s(i)+(e(i)-s(i))*u)
pc=lambda i,j: R(TT[i][j][0])
mix_=lambda a,b,u: a+(b-a)*u
HIT=max(10,s(0)+9); UP=pc(0,2)-4; THROW=pc(0,3)+8; EYE=pc(2,1); PLN=pc(3,2)+7
POP=[R(pc(4,2)+3+i*max(3,(e(4)-pc(4,2)-6)/8.5)) for i in range(8)]; SHOT=pc(5,1)+15; KING=pc(6,1); STAMP=pc(7,1)+2; RD=pc(7,2)-4
DARK=pc(8,1); SMILE=pc(9,1); PAT=pc(9,3)+7; GR=pc(10,1)+8; WADE=s(12); ORDER=pc(13,2)+4
BRK=[s(14)+2+k*max(4,R((pc(14,2)-s(14)-6)/5)) for k in range(5)]; TURN=pc(15,2); GO3=pc(16,1); RUN=pc(16,3); HITF=s(17)+1; SPLIT=pc(17,1); COW=pc(17,2)
DOWN=pc(18,1)-2; PAL=s(19); DROP=pc(19,2)+8
