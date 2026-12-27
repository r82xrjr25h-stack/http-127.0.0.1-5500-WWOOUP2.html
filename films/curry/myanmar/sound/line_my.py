"""line_my.py: frames of the spoken lines (work/time.json) and of the picture hits that hang on them (same formulas as film/web/q1.js..q6.js)"""
import json
_t=json.load(open('work/time.json')); TT,NF_=_t['T'],_t['N']
R=lambda x:int(x+.5)
s=lambda i: R(TT[i][0][0])
e=lambda i: R(TT[i][-1][1])
at=lambda i,u: R(s(i)+(e(i)-s(i))*u)
pc=lambda i,j: R(TT[i][j][0])
mid=lambda a,b,u: R(a+(b-a)*u)
# 0-2 the storm of bowls, the board, the empty place, five spoons
BOARD=pc(0,2)+2; LAND=pc(0,3)-2; SEE=s(1)+2; POINT=pc(1,1); PUT=e(1)-6
_1,_2=pc(2,1),pc(2,2); SPOON=[s(2),mid(s(2),_1,.5),_1,mid(_1,_2,.34),mid(_1,_2,.67),_2]
# 3-5 out over the city, the stone, the army and the mouth
OUT=pc(3,1); NAME=pc(3,2); TOLD=pc(4,1); ARMY=pc(5,1); B3=pc(5,2); GULP=pc(5,3)
# 6-9 the soup shivers, the riders, the news; to the raft; on the river; somebody swims
SOUP=[s(6)-4+8*k for k in range(4)]; RIDERS=min(pc(6,1)+18,pc(6,3)-24); NEWS=pc(6,3)+2; ARR=pc(6,4); JUMP=pc(7,1)+2; ABOARD=pc(7,1)+15; SOUTH=pc(8,2); POT=pc(9,1); BEHIND=pc(9,2); SWIM=pc(9,3)
# 10-13 half the bowls go, he weeps, "poor", the village eats
VAN0=pc(10,1)+2; HALF=pc(10,2); LEFT=pc(10,3); COVER=pc(11,1); WEEP=pc(11,2); POOR=pc(12,1); VILL=pc(13,1); EAT=pc(13,2)
# 14-19 nobody comes; the son, the bowl, the poison, the hill, one bowl
NOBODY=pc(14,1); LOST=pc(14,2); TURN=pc(14,3)+2; SLEEP=pc(14,4); SON=pc(15,1); GREET=pc(15,2); BOWL=pc(16,1); POISON=pc(17,1)+2; BEF=pc(18,1); NOTHING=pc(18,2); FALL=s(19)-4; HIT=FALL+12; ONE=pc(19,1)
# 20-21 another name; and you
DIM=pc(20,1); NEWN=pc(20,2); YOU1=pc(21,1); YOU2=pc(21,2); POPS=[YOU1+2,mid(YOU1,YOU2,.55),YOU2-1]
