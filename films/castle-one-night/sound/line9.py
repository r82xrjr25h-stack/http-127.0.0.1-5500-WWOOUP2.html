"""line9.py: frames of the spoken lines (work/time.json) and of the picture hits that hang on them (same formulas as film/web/s1..s4.js)"""
import json
_t=json.load(open('work/time.json')); TT,NF_=_t['T'],_t['N']
s=lambda i: TT[i][0][0]
e=lambda i: TT[i][-1][1]
at=lambda i,u: s(i)+(e(i)-s(i))*u
HIT=7; POP=s(1)-2; D1=s(2); BONK=at(3,.80); Z1=at(7,.52); OV=at(13,.28); OP=at(17,.30); J1=at(18,.44); PF=at(19,.26); PL=PF+14; ZM=at(20,.52)
