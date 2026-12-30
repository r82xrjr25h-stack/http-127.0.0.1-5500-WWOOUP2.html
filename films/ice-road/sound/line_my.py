"""line_my.py: frames of the spoken lines (work/time.json) and of the picture hits that hang on them (same formulas as film/web/c1.js..c6.js)"""
import json
_t=json.load(open('work/time.json')); TT,NF_=_t['T'],_t['N']
R=lambda x:int(x+.5)
s=lambda i: R(TT[i][0][0])
e=lambda i: R(TT[i][-1][1])
at=lambda i,u: R(s(i)+(e(i)-s(i))*u)
pc=lambda i,j: R(TT[i][j][0])
mid=lambda a,b,u: R(a+(b-a)*u)
# 0-5 water on the road, the question, he waits; the burning palace, the plan, the slab
THR=[3,pc(0,1)+4,pc(0,3)-2,pc(0,3)+20]; J4=e(3)+1; FIRE=pc(4,1)-6; PLAN=pc(4,2)+1; SLAB=pc(5,2)+1
# 6-11 the scales, the road, two nights, the cart, 1,500 people, the wells
J6=s(6)-7; ELE=[mid(pc(6,1)+2,e(6)-4,k/11) for k in range(12)]; N25=pc(6,2)-4; J7=s(7)-4; LINE7=pc(7,1)-6; N70=pc(7,3)-6; J8=s(8)-6; WALKF=s(8); NIGHT8=[pc(8,1),pc(8,2)]; CART=s(9)-8; STDN=pc(9,1)-5; BREAK=pc(9,2); PULL=s(10)+6; N15=pc(10,3)-10; J11=e(10)+12; DIG=[s(11)+8+15*k for k in range(3)]; WELLF=[pc(11,2)-1+int(5.5*k) for k in range(7)]
# 12-15 the bucket, two throws, he sits, the night, the front of ice, out of the ice
CRANK=s(12)+4; UP12=pc(12,1); T1=pc(12,1)+6; T2=T1+15; SIT=pc(12,3)-3; NIGHT=e(12)+4; COLD=pc(13,1); FREEZE=pc(13,2); DAWN=s(14)-4; FRONT=pc(14,1)-3; ARR=pc(14,2)+7; BURST=pc(15,1)-2
# 16-20 the sledge, 1,500 to 338, water on the ice, the tea house, the stone flies past
KICK=pc(16,1)+5; LAND=pc(16,2)+12; ROPE=pc(16,3)-4; P15=s(17)+12; GO17=pc(17,1); P338=pc(17,1)+17; T3=pc(18,1)-1; T4=pc(18,2)+8; TEAF=s(19)-6; SLIP=pc(19,2); FLY=pc(19,3); SITD=e(19)-4; COME=s(20)-10; PASS=pc(20,2)-3
# 21-23 forty-six, three scholars, the buffalo, the days, the gate, the stairs, the hall
P46=s(21)+18; SCH=pc(21,2); TAP=pc(21,3)+2; SLIDE=s(22)-6; FACE=s(22)+2; TRY=pc(22,1)+6; SPLAT=pc(22,2)+1; RUNL=pc(22,2)+8; FACE2=pc(22,3)+1; WH=s(23)-6; DAYS=[s(23)-2,s(23)+6,s(23)+13,s(23)+20,pc(23,1)-1]; GATE=pc(23,1)+1; FLYS=pc(23,2)+6; INST=pc(23,3)-4; HALL=pc(23,3)-3
# 24-26 spring, the question, the finger, the buffalo
SPR=s(24)-3; ASK=pc(24,1)-4; DOWN=pc(24,2); SHRUG=pc(24,3); LOOKB=pc(25,1); POINT=pc(25,2)-3; FACE3=s(26)-2; SLURP=pc(26,1)+8; UPH=e(26)+8; BURP=NF_-24
