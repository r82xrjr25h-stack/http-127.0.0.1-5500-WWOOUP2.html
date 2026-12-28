"""line_my.py: frames of the spoken lines (work/time.json) and of the picture hits that hang on them (same formulas as film/web/r1.js..r5.js)"""
import json
_t=json.load(open('work/time.json')); TT,NF_=_t['T'],_t['N']
R=lambda x:int(x+.5)
s=lambda i: R(TT[i][0][0])
e=lambda i: R(TT[i][-1][1])
at=lambda i,u: R(s(i)+(e(i)-s(i))*u)
pc=lambda i,j: R(TT[i][j][0])
mid=lambda a,b,u: R(a+(b-a)*u)
# 0-1 down under water, the number, the divers; 2-3 the hall, the name; 4 the scale
DOWN=16; W23=[pc(0,1)-2,pc(0,1)+3]; DIVE=[s(1)-18,s(1)-6,s(1)+2]; HALL=s(2)-9; GIFT=pc(2,2); NAMEF=[pc(3,1)-9+3*i for i in range(4)]; SCALE=s(4)-9; LAND=[s(4)+9+k*8 for k in (2,0,4,1,3)]; TIPF=pc(4,1)
# 5-9 the tag, down the hill, on the ship, over she goes, the bed, one try, thrown away
TAGF=pc(5,2)+3; CAL=pc(5,3); SLIDE=s(6)-10; ROLLS=[pc(6,1)+6*i for i in range(4)]; LOAD=pc(6,2); SHIPS=s(7); TILT=pc(7,1); SINK=pc(7,2); HITB=e(7)+5; LIFT=pc(8,1); SNAP=pc(8,2); UP9=s(9); THROW=pc(9,1)
# 10-13 the boat, the promise, the laugh, the hand, the cloth
BOAT=s(10); POP=pc(11,1); FLY=pc(11,3); HOME=pc(11,4)+12; LAUGH=pc(12,1); HAND=pc(12,2); RAFT=s(13)-16; CLOTH=pc(13,2)
# 14-17 into the pole, the child, the divers
POLE=s(14)-9; KNOCK=pc(14,1); AIR=pc(14,3); KID=s(15)-9; WETF=pc(15,3); JUMP=[pc(16,1)-11,pc(16,1)-4,pc(16,1)+3]; YANK=pc(16,2)+3; STANDF=pc(16,3)-9; KNOT=[pc(16,3)+9,pc(16,3)+27]; THUMB=pc(16,3)+47; UPT=s(17)-13; FOREST=s(17); CROWD=pc(17,1)
# 18-20 the buffalo, the boil, the pull, the bell
BUFF=s(18)-12; PUMP=[s(18)-2,s(18)+6,s(18)+15]; SNZ=e(18)+2; BOIL=s(19)+4; PULL=s(19)+12; RISE=s(20); OUTF=pc(20,2); TOPF=e(20)
# 21-23 the hoist, today, the question
BACKF=s(21)-9; HOIST=[s(21)+4,s(21)+23]; LOCK=s(21)+30; GARL=pc(21,1); TODAY=pc(22,2); HIT1=pc(22,3)+5; ASK=s(23); HIT2=e(23)+12
WET=[(DOWN,s(2)-3),(SINK+4,s(9)+6),(pc(16,1)+2,s(18)-12)]   # ears under water
