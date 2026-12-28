"""line_my.py: frames of the spoken lines (work/time.json) and of the picture hits that hang on them (same formulas as film/web/q1.js..q6.js)"""
import json
_t=json.load(open('work/time.json')); TT,NF_=_t['T'],_t['N']
R=lambda x:int(x+.5)
s=lambda i: R(TT[i][0][0])
e=lambda i: R(TT[i][-1][1])
at=lambda i,u: R(s(i)+(e(i)-s(i))*u)
pc=lambda i,j: R(TT[i][j][0])
mid=lambda a,b,u: R(a+(b-a)*u)
# 0-3 the glowing pen, 24 rubies, the king's name, the golden globe
FACE=30; RUB=[s(1)-6+2*i for i in range(12)]+[R(pc(1,1)+12+1.9*i) for i in range(11)]; LASTR=pc(1,2)+4; NAME=pc(2,1)+2; GEO=pc(3,1)+8
# 4-6 into the tusk, trunk to hand, three years in one sweep
ROLL=pc(4,1); LID=e(4)-2; TIE=pc(5,1)+12; GIVE=pc(5,2)+22; _D6=s(7)-4-s(6); YR=[s(6)+2,R(s(6)+_D6*.40),R(s(6)+_D6*.74)]; STORM=R(s(6)+_D6*.26); FOG=R(s(6)+_D6*.72)
# 7-10 the magnifier, the feast, the cobweb; the coach; the label; the jaw
FEAST=pc(7,1); WEB=pc(7,2); COACH2=pc(8,1); LIBR=s(9); PEN=pc(9,1); STAMP=pc(9,2)+1; JAW=pc(10,1)
# 11-14 waiting; the young king; four pushes; dark
PORT=pc(11,1); WAITF=pc(11,2); DOOR=s(12)-4; HOP=pc(12,1); PEEK=pc(12,2); PU=[s(13)+8,pc(13,1)-6,pc(13,1)+8,pc(13,2)+2]; DARK=pc(14,1)
# 15-17 five kings, three palaces, the safe; 2006; Burmese
P1,P2,P3,P4=[pc(15,k) for k in (1,2,3,4)]; _ST=(P1-s(15)+2)/5; KINGS=[R(s(15)-2+j*_ST) for j in range(5)]; PALF=[P1-1,P1+5,P1+12]; CLOSE=s(16)-5; OPEN=s(16)+2; HE=s(16)+12; FOUND=pc(16,1); HUNT=pc(17,1); NOTIN=pc(17,2); BUR=pc(17,3)
# 18-20 the kings shake hands; seen 1758; 250 years
SHINE=s(18); DREAM=pc(18,1); SHAKE=DREAM+7; WORDS=[pc(18,2)-5+4*i for i in range(5)]; PHONE=s(19); BACK=pc(19,2); PAT=pc(19,3)-6; KING=s(20); BOARD=pc(20,1)+2; SEA=e(20)+4
