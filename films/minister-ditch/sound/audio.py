#!/usr/bin/env python3
"""audio.py: film 5, effects on the picture frames of notes/cues_1..4.md. c(frame, sound, size, left/right -1..1, dB, at): S light, N story, B story +1.5, H hero. Left out on purpose: see OUT. Music: music5.py. Then: tools/mix.py work/vo.wav work/music.wav work/sfx.wav work/mix.wav 70"""
from score import *
import sfx5 as X,music5 as M
OUT='60 131 501 534 575 1036 1086-1094 1121 1290 1350 1496 1570 1577 1652 1664 1666 1733 1903 1904(thud) 1984 2004; 1147 gong became the coin'
M.film()
def c(f,x,z='S',lr=0,db=0,**k): fx(f,x,dict(S='light',N='story',B='story',H='hero')[z],.5+.5*lr,db+(0 if z=='H' else -.3)+1.3*(z=='B'),**k)
def sh(x,d,f=.05): x=x[:int(d*SR)].copy(); n=int(f*SR); x[:480]=(x[:480].T*np.linspace(0,1,480)).T if abs(x[0]).max()>.01 else x[:480]; x[-n:]=(x[-n:].T*np.linspace(1,0,n)).T; return x                         # cut short with a soft end
c(0,sh(X.ground_collapse(1,.9)[int(.333*SR):],.15,.11),'N',0,8,hush=0)                                            # the last fall runs over the loop seam
# --- 1-4 (cues_1): street, flood, faces, throne without a roof
bed(12,80,lambda d:tile(X.market_loop(0),d),'bed',db=-4)
c(6,dip(X.shovel_slam(0),.5,-5),'H',-.1,hush=5); c(9,X.rubble_pan(0,left=False),'N',.4,-1); c(24,X.schlonk(0,0),'N',-.3,at=.11); c(36,X.schlonk(1,1),'N',-.3,at=.11); c(48,X.schlonk(2,2),'S',-.4,2,at=.11)
c(82,X.slab_land(1),'B',-.3); c(83,X.wing_flap(0,3),'S',.3,-3); c(92,X.ear_flick(0),'S',.3); c(99,X.chew(1,2,2.6),'S',.2,2); c(109,X.crowd_gasp(0),'N',-.4,at=.32)
c(121,dip(X.flood_hit(0),.28,-14),'H',.1); c(126,dip(X.wing_boing(1,'A3'),.2,-9),'N',.3,-2); c(140,X.lens_gulp(0),'N',0); c(147,X.crowd_scream(0,1.0),'B',0); c(158,X.snip(0,2),'S',-.7); c(172,X.crowd_scream(1,1.1),'N',.4,-2.5)
c(184,X.wing_slap(0),'N',.3); c(198,X.laugh_small(0,2),'S',-.3); c(219,X.tada(0),'N',.1,-2); c(241,X.ladle_pot(0),'N',-.2,-1); c(256,X.crowd_grumble(0,1.2),'S',0); c(294,X.ladle_pot(1,'E5',1),'B',-.2,-1); c(300,X.hm(1,'question'),'S',.4)
c(311,X.schlonk(3,2),'S',.3,1,at=.11); c(316,X.slab_crack(0),'N',.4,-2); c(319,X.slab_land(2),'N',-.2); c(338,X.door_creak(3,.5),'N',.4,-2); c(352,X.hook_tok(0),'S',.5); c(362,X.beads(0),'S',.4); c(393,X.gong_soft(0),'N',0,-2)
c(418,X.rain_crown(0),'B',0); c(424,X.umbrella_pop(0),'N',.3); c(436,X.roof_tiles(0,6,.07,False),'S',-.4); c(442,X.column_thump(0),'N',.5); c(452,X.heap_slump(0),'B',.1); c(459,X.small_gong(0,'E5'),'S',-.5); c(464,X.small_gong(1,'A5'),'S',.6); c(472,X.raft_creak(1),'S',.3,-2)
# --- 5-9 (cues_2): chalk palace, boards, the machine, number four, guesses
c(486,X.chopstick_tick(0),'S',-.5); c(515,X.roof_tiles(1,8,.06),'N',0,-2); c(528,X.hm(2,'happy'),'S',.2); c(533,X.rain_crown(1),'B',0); c(540,X.umbrella_pop(1),'N',.2)
c(562,X.wing_flap(1,4),'N',-.3,-1); c(566,X.egret_squawk(1),'S',-.3); c(585,X.bird_ask(0),'N',.1,-2); c(594,X.slide_down(0,.55),'N',0,-3)
for k,(f,lr) in enumerate(((608,-.5),(613,-.1),(618,.4))): c(f,X.plaque_drop(0,k),'N',lr,1)
c(644,X.hm(3,'happy'),'S',-.2); c(652,X.stretch(0,.75),'S',-.3); c(675,X.shovel_ring(1),'B',.5); c(682,X.wing_slap(1),'S',-.6,1); c(688,dip(X.wing_slap(2),.05,-9,.03),'N',.6); c(692,X.shovel_dig(1,toss=True),'B',.4,1)
c(700,X.door_creak(7,.4),'N',-.5,-3); c(709,X.door_knock(7),'S',-.4,1); c(722,X.cork(0),'B',-.4); c(724,X.wing_boing(2,'C#4'),'S',.3,1); c(733,X.hm(4,'question'),'S',-.7)
c(752,X.razor(0,.3,False),'S',.3); c(764,X.thud_heavy(0),'N',-.3); c(768,X.razor(1),'B',.3); c(777,X.gulp(0),'S',.2,1); c(788,X.crowd_push(1,.87),'N',0,-3); c(802,X.ear_flick(1),'N',.4,-2); c(814,X.moo(1,'huff'),'N',.3)
c(818,X.ground_collapse(0,.8),'B',0); c(836,X.crowd_grumble(1,1.6),'S',0,2); c(846,X.plaque_drop(0,0,True),'B',.6,1); c(885,X.slide_up(0,.4),'S',-.5); c(908,X.wobble_board(0,.35),'N',0,-2); c(918,X.tada(1),'N',0,-1); c(935,X.wing_slap(3),'N',-.6); c(939,X.wing_slap(4),'N',.6); c(949,X.schlonk(5,1),'S',.4,2,at=.11)
c(967,X.dungeon_clank(0),'N',.4); c(985,X.chew(3,1),'S',.2,1); c(1001,X.bubbles(0,.8),'N',.3); c(1012,X.moo(2,'bliss'),'N',-.1,-3); c(1052,X.log_knock(0),'S',-.3); c(1062,X.reel(0,.3),'S',-.4); c(1072,X.hook_tok(1),'N',-.6)
c(1080,dip(X.laugh_big(1),.5,-8),'N',.2,-2)
# --- 10-16 (cues_3): your turn, coin, dawn, the river is a bus, nobody looks
c(1085,X.heads_turn(1,7,.42),'S',0,1); c(1101,X.ladle_pot(2,'E5'),'N',.4,-1); c(1116,X.drip(0),'S',.4); c(1130,X.hm(5,'question'),'S',-.4); c(1145,X.guess_pop(0,1),'N',-.6); c(1149,X.coin_hole(0,.3),'S',-.4,1); c(1156,X.mud_suck(0),'S',.4)
c(1168,X.umbrella_pop(2),'N',-.1,at=.115); c(1170,X.slide_down(2,.32,'A5','A4'),'S',.3); c(1181,X.hm(6,'happy'),'S',-.3,-1); c(1195,X.plank_pull(0,14/30),'N',.4,-2); c(1213,X.trickle(0,.8,True),'S',.4); c(1229,X.bird_ask(1),'S',-.7,-2); c(1232,X.beads(1,.2,6),'S',0,-5)
c(1251,dip(X.river_hit(0),.38,-9),'H',0); c(1254,X.wobble_board(1,.5),'S',.6,2); c(1261,X.lens_gulp(1),'B',0); c(1266,X.wave_roar(0,3.33,.34),'N',0,-4); c(1279,X.moo(0,'bliss'),'N',-.5,-2); c(1285,X.splash_big(1),'N',.4,-1); c(1303,X.wing_boing(3,'E4',.7),'S',-.4,2); c(1312,X.splash_big(2),'N',-.5,-2)
c(1322,X.snip(1,2),'S',-.5); c(1339,X.snip(2,2),'S',.5); bed(1340,1408,lambda d:tile(X.lapping_loop(1),d),'bed'); c(1366,X.splash_small(0),'N',.4); c(1377,X.set_down(0),'N',-.4,at=.24); c(1382,X.set_down(1,light=True),'S',.6,at=.24); c(1391,X.slurp(0),'S',-.3); c(1399,X.fish_blub(0),'N',.3); c(1412,X.chopstick_tick(2),'S',.4,1)
c(1424,X.laugh_big(0),'B',0,-1); c(1438,sh(X.laugh_small(1,1),.5,.2),'N',.3); c(1452,sh(X.laugh_small(3,1),.5,.2),'N',-.4,-1); c(1468,sh(X.laugh_small(5,2),.5,.2),'N',.4,-1); c(1478,X.hm(6,'question'),'S',.1); c(1499,X.roof_tiles(2,4,.04),'S',-.7,-2); c(1508,X.finish_chime(0),'S',-.6,-9); c(1486,X.laugh_stop(0,(.4,.67,.93,1.2,1.47)),'S',.1)
c(1530,X.raft_creak(2),'S',-.4); bed(1541,1632,lambda d:tile(X.raft_loop(0),d),'bed',db=1); c(1549,X.log_tune(0,0),'N',-.4); c(1562,X.logs_bump(0),'N',.2); c(1577,X.log_tune(2,4),'S',-.5)
# --- 17-21 (cues_4): roof, walls, one hole, the emperor
c(1594,X.plaque_drop(1,0),'S',-.5,2); c(1597,X.splash_small(1),'N',.5,-3); c(1608,X.moo(4,'huff'),'S',.6); c(1617,X.splash_big(3),'N',.4,-4); c(1629,X.roof_tiles(3,7,.05),'S',-.3,1); c(1651,dip(X.logs_bump(3),.1,-7),'N',.3); c(1654,X.brush_tick(0,0),'S',-.5,1,at=.175); c(1672,X.heads_turn(2,6,.4),'N',0,-3)
c(1688,X.plaque_drop(1,1),'S',-.5,2); c(1719,X.door_knock(7),'N',-.3); c(1728,X.door_creak(7,.4),'N',-.4,-3); c(1734,X.brush_tick(0,1),'N',-.5,-1,at=.175); 
c(1784,X.drip(2,'A4'),'S',.2,1); c(1795,X.foot_tok(1,6,.17),'S',-.5); c(1827,X.plaque_drop(1,2),'N',-.6); c(1856,X.plaque_drop(2,1),'S',0,2); c(1860,X.plaque_drop(2,2),'S',.6,2); c(1875,X.hammer_tap(0),'S',-.3,2)
L=X.palace_land(.1,.427); p=X.palace_slide(0,.1,.427,7); z=int((L-.03)*SR); p[:z]=0; p[z:z+240]*=np.linspace(0,1,240)[:,None]                      # the landing alone
u=X.T(.31); y=X.hit(X.pulses(X.rg('one',1),38+130*(u/.31)**1.6,.06),.0003); k=[X.reson(y,[q*g for q in (315,690,1180,1850,2900)],(9,12,13,13,10),(.9,1,1,.6,.35)) for g in (.9,1.35)]; w=(u/.31)**1.5; y=(k[0]*(1-w)+k[1]*w)*(.25+.75*w)*np.minimum(1,(.31-u)/.012); c(1878,X.fin(X.room(y,'street',.10)),'N',-.1,-1)     # one beam, rising, then nothing for a frame
fx(1889,dip(p,L+.09,-5,.1),'hero',.5,at=L,hush=0); c(1892,X.brush_tick(0,3),'B',-.6,-1,at=.175)
c(1897,X.slide_up(2,.22),'S',-.2,-1); c(1902,dip(X.thud_heavy(2),.12,-9,.08),'B',0,-1); c(1905,sh(X.egret_squawk(2),.22),'S',.4,-4); c(1910,X.slab_land(3),'S',-.5,1); c(1914,X.foot_tok(2,2,.2),'S',-.4,-2); c(1920,X.slab_land(4),'S',.4); c(1922,X.chew(5,2),'S',.3,1); c(1930,X.finish_chime(1),'S',0,1)
bed(1932,2036,lambda d:tile(X.market_loop(1),d),'bed',db=-4); c(1948,X.beads(2),'N',.2,-1); c(1954,X.plop(0,'E4'),'S',-.7); c(1968,X.hm(7,'flat'),'S',-.6,-1); c(1977,X.hm(8,'question'),'S',.6,-1); c(2033,X.lens_gulp(2),'N',0,-3); c(2041,X.finish_chime(2),'N',0,-3)
c(2062,X.foot_tok(0,2,7/30),'N',0); c(2075,sh(X.crowd_gasp(1)[int(.12*SR):],.3),'N',-.5,1); c(2076,X.slide_down(1,.25),'N',.4,-1); c(2084,X.shovel_slam(1),'H',.35,.5,hush=0); c(2090,X.slab_crack(3,True),'B',.1,2); c(2090,X.ground_collapse(1,.9),'B',0,2)
json.dump([[1502,1511,-9],[688,696,-4],[1890,1903,-10],[1190,1197,-8],[924,941,-8]],open('work/key.json','w'))                                    # words that must be heard: them, tea, hole, he, Holes
finish(mute=M.MUTE,ride=M.RIDE+[(2076,2100,2)]); json.dump(M.CUE,open('work/music_cues.json','w'))
