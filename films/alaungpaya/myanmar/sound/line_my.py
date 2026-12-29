"""line_my.py: frames of the spoken lines (work/time.json) and of the picture hits that hang on them (same formulas as film/web/a1.js..a6.js)"""
import json
_t=json.load(open('work/time.json')); TT,NF_=_t['T'],_t['N']
R=lambda x:int(x+.5)
s=lambda i: R(TT[i][0][0])
e=lambda i: R(TT[i][-1][1])
at=lambda i,u: R(s(i)+(e(i)-s(i))*u)
pc=lambda i,j: R(TT[i][j][0])
mid=lambda a,b,u: R(a+(b-a)*u)
# 0-4 the giant and the village, the wave of gold, the dive, the name, the board, the measuring stick
WAVE=pc(1,1)-4; J2=s(2)-17; NAME=[pc(2,1)-2+6*i for i in range(3)]; BOW=pc(3,1); BAR=pc(4,1)+2; WIPE=pc(4,2)-2; PROUD=pc(4,3)
# 5-8 Ava, the crown rolls, the white cloth, the sword
PLATE=s(5)+9; FIRE=pc(5,1); ARMY=pc(5,1)-26; ROLL=s(6)-8; LIE=pc(6,1)+6; J7=s(7)-12; WALK=pc(7,2)-8; RAISE=pc(8,1)-16; HIT8=pc(8,1)+8
# 9-13 forty-six lights, the ditch, the fence, the board turns, the crown
TOWN=[R(s(9)+6+(i/45)*(pc(9,2)+2-s(9))) for i in range(46)]; NUMF=[s(9)+24,pc(9,1)+6,pc(9,1)+15,pc(9,2)-8]; N46=pc(9,2); DIGF=s(10)+8; HATF=s(10)+28; POP=pc(10,1)+7; FENCE=[pc(10,2)-2+2*k for k in range(9)]; TURN=pc(11,1)-3; BOARD=pc(11,1)+5
LIFTC=pc(12,1)-8; CR=pc(12,2)+5; KNAME=s(13)+1
# 14-17 laughing officers, the big army, one stroke, the ride
HOWL=pc(14,1)-4; POT=pc(14,2)-3; BLAUGH=pc(14,3); RUNB=s(15)-22; FISTF=pc(15,1)+4; MOUNT=s(16)-6; GATE=s(16)-8; SL=pc(16,1)+7; REAR=pc(16,2)+1; GO=s(17)-6; FLAGS=pc(17,2)
# 18-22 the river, the letters, the word cut in two, the spyglass, Pegu
J18=s(18)-3; J19=s(19)-14; LETA=[s(19)-2+5*i for i in range(2)]; LETB=[pc(19,2)+4+6*i for i in range(2)]; FOES=pc(20,1)-8; HEAVE=pc(20,2)-3; TH=pc(20,2)+4; SEE=pc(21,2); SHAKE=pc(21,3); SPYF=s(22)-24; J22=s(22)-12; FLAG2=pc(22,2)-2
# 23-26 the years, the giant, the three, today
J23=s(23)-20; YEAR=[R(s(23)-16+4.4*i) for i in range(5)]; Y8=s(23)+6; GIANT=s(24)-8; THREE=[pc(25,2)-8,pc(25,2)+4]; NUM3=[pc(25,2)-2+12*i for i in range(3)]; JOY=pc(25,3); J26=s(26)-17; BTURN=pc(26,2)-8; EYES=pc(26,3)
