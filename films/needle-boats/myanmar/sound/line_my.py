"""line_my.py: frames of the spoken lines (work/time.json) and of the picture hits that hang on them (same formulas as film/web/m1.js..m4.js)"""
import json
_t=json.load(open('work/time.json')); TT,NF_=_t['T'],_t['N']
R=lambda x:int(x+.5)
s=lambda i: R(TT[i][0][0])
e=lambda i: R(TT[i][-1][1])
at=lambda i,u: R(s(i)+(e(i)-s(i))*u)
pc=lambda i,j: R(TT[i][j][0])
mix_=lambda a,b,u: a+(b-a)*u
HIT=13; DIP=pc(1,1)+4; WR=pc(2,1); NE=pc(3,1); TOP=pc(4,1); FALL=pc(4,2); BANG=R(mix_(pc(4,2),pc(4,3),.72)); POP=[R(s(4)+2+i*(TOP-s(4)+4)/10) for i in range(10)]
LIFT=pc(5,1); FAIL=pc(5,2)+6; ZZ=pc(6,2); NO=pc(7,1); DG=pc(7,2); DIG=pc(7,3)-1; IN=pc(8,1)+5
FIT=pc(11,2); UND=pc(11,3); H=[pc(12,1)+2,pc(12,2)+4,pc(12,3)-2,pc(12,3)+15]; RISE=s(14)+12; GO=pc(16,2)+2; RV=pc(17,2); BK=pc(18,3); PEN=pc(18,4); JMP=pc(19,2); LAND=pc(19,2)+12; YOU=pc(20,1)
