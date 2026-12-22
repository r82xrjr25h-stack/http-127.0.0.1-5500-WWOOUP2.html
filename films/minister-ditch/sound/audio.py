#!/usr/bin/env python3
"""audio.py: film 5, FIRST DRAFT of the effects, placed on the words (notes/words.md), not on pictures: the frames must be moved when the shots exist. Music: music5.py. Writes work/music.wav, work/sfx.wav, work/ride.json, work/music_cues.json"""
from score import *
import sfx5 as X,music5 as M
M.film(); digs=[f for f,n in M.CUE if n=='dig']; land=[f for f,n in M.CUE if n.startswith('land')]
# 1 hook; the market talks very quietly until the street gets angry
bed(12,106,lambda d:tile(X.market_loop(0),d),'bed',db=-4)
fx(6,X.shovel_slam(0),'hero',.5,hush=5); fx(10,X.rubble_pan(0),'story'); fx(19,X.slab_land(1),'light',.85); fx(29,X.schlonk(2,1),'light',.2); fx(37,X.thud_light(1),'light',.7); fx(45,X.crowd_gasp(0),'story'); fx(58,X.slab_land(2),'light',.15); fx(67,X.schlonk(3,2),'light',.8)
fx(80,X.chew(1,n=1),'light',.55); fx(92,X.moo(1,'huff'),'story',.5); fx(119,dip(X.flood_hit(0),.34,-12),'hero',.5); fx(127,X.egret_squawk(1),'light',.85,-5); fx(144,X.splash_small(1),'light',.2); fx(139,X.wing_boing(1,'A3'),'light',.65); fx(147,X.lens_gulp(0),'light',.5,2)
# 2 screaming, the emperor
bed(150,238,lambda d:X.crowd_grumble(1,d),'bed'); fx(161,X.crowd_scream(0),'story',db=-2); fx(199,X.beads(0),'light',.5); fx(219,X.small_gong(0),'light',.65)
fx(241,X.beads(1),'story',.5); fx(253,X.wing_boing(2,'C#4'),'light',.3); fx(270,X.hm(1,'flat'),'light',.75); fx(286,X.slide_up(0),'light',.5)
# 3 throne, no roof, pile
fx(318,X.steam(0),'light',.25); fx(344,X.raft_creak(1),'light',.7); fx(352,X.heap_slump(1),'story'); fx(394,X.column_thump(0),'light',.5); fx(422,X.rain_crown(0),'story',.5); fx(434,X.umbrella_pop(0),'story',.6); fx(452,X.heap_slump(2),'story',db=1)
# 4 mud, trees, far away
fx(500,X.schlonk(4,0),'story',.25); fx(531,X.log_knock(1),'story',.75); fx(540,X.wing_flap(0),'light',.85); fx(567,X.egret_squawk(2,2),'light',.1,-3); fx(588,X.bird_ask(0),'light',.9,-3)
# 5 three problems, one shovel
for k,f in enumerate((608,618,628)): fx(f,X.plaque_drop(0,k),'story',(.25,.5,.75)[k])
fx(668,X.shovel_ring(1),'story',.5)
# 6 the machine digs, 8 scoops
for i,f in enumerate(digs): fx(f,X.schlonk(i,i//2),'story',.25 if i%2==0 else .75,at=.11)
fx(714,X.door_creak(0,.8),'story',.8); fx(742,X.snip(0),'light',.2); fx(768,X.razor(0),'light',.25,2); fx(792,X.crowd_push(0,1.1),'story'); fx(829,X.ear_flick(0),'light',.6,3)
# 7 number four
fx(885,X.plaque_drop(0,0,True),'story',.6,1.5); fx(899,X.wrong_honk(0),'light',.35); fx(906,X.tada(0),'story',.5); fx(926,X.thud_heavy(1),'light',.5)
# 8 guesses
fx(953,X.guess_pop(0,0),'light',.25); fx(967,X.dungeon_clank(0),'light',.2,2); fx(985,X.guess_pop(1,1),'light',.75); fx(1001,X.bubbles(0),'light',.7); fx(1013,X.snort_water(0),'light',.75); fx(1030,X.guess_pop(2,2),'light',.5); fx(1046,X.reel(0,.8),'story',.35); fx(1073,X.hook_tok(0),'story',.45); fx(1094,X.heads_turn(0),'story')
# 9 the coin: ting ... plink, both inside the silence
fx(1138,X.coin_hole(0,wait=.32),'light',.5,2)
# 10 the dam
fx(1178,X.bird_ask(1),'light',.8); fx(1190,X.mud_suck(0),'story',.4); fx(1204,X.dam_crack(1),'light',.6); fx(1214,X.plank_pull(0,.6),'story',.45); fx(1226,X.trickle(0,.5,True),'light'); fx(1251,dip(X.river_hit(0),.55,-7),'hero',.5)
# 11 the river is a bus
bed(1262,1400,lambda d:tile(X.lapping_loop(1),d),'bed'); fx(1262,X.wave_roar(0,3.6),'wash',db=-2); fx(1281,X.splash_small(3),'light',.2); fx(1295,X.ladle_pot(1),'story',.3); fx(1318,X.snip(2,2),'light',.8); fx(1349,X.set_down(0),'story',.3,at=.24); fx(1364,X.set_down(1,light=True),'story',.75,at=.24)
# 12, 13 soup, laughing, nobody looks
fx(1387,X.slurp(0),'story',.35); fx(1404,X.fish_blub(0),'story',.55); fx(1428,X.laugh_big(0),'story',db=-1.5); fx(1456,X.laugh_small(1),'light',.85); fx(1466,X.laugh_stop(0,(.35,.6,.8,1.05,1.3)),'story')
# 14 the forest is a xylophone and a clock
fx(1517,X.raft_creak(2),'light',.15); fx(1540,X.logs_bump(0),'story',.85); fx(1561,X.crowd_gasp(1),'light',.4); bed(1545,1745,lambda d:tile(X.raft_loop(0),d),'bed'); fx(1562,X.logs_bump(1),'story',.6)
for i in range(7): fx(1583+14.69*i,X.log_tune(0,(0,2,3,4,3,5,4)[i]),'light',.1+.8*(i%2))
for i,f in enumerate(land): fx(f,X.column_thump(i) if i%2==0 else X.slab_land(i),'story' if i>1 else 'light',(.3,.7)[i%2])
fx(1607,X.raft_creak(0),'light',.8); fx(1651,X.logs_bump(2),'story',.4); fx(1700,X.slab_land(4),'story',.2); fx(1733,X.finish_chime(0),'light',.5)
# 15 one hole, one pile
fx(1770,X.drip(2),'light',.35); fx(1812,X.heap_slump(4,1.0),'light',.7)
# 16 three problems, one hole: the finger touches the palace at 1841, it lands on "hole"
_=[fx(f,X.brush_tick(0,k),'light',.3+.2*k,at=.175) for k,f in enumerate((1852,1861,1870))]; fx(1889,X.palace_slide(0),'hero',.5,at=X.palace_land(),hush=0); fx(1906,X.crowd_cheer(0,1.2),'light')
# 17 the emperor
fx(1922,X.beads(3),'story',.35); fx(1938,X.foot_tok(1,2,.3),'light',.4); fx(1971,X.heads_turn(2,3,.2),'light',.2); fx(1983,X.heads_turn(3,3,.2),'light',.8); fx(1991,X.hm(3,'question'),'story',.5); fx(2019,X.foot_tok(0),'story',.5,1); fx(2041,X.moo(2,'calm'),'light',.8); fx(2078,X.wing_boing(5,'A3'),'light',.7); fx(2092,X.thud_light(3),'light',.5)
finish(mute=M.MUTE,ride=M.RIDE); json.dump(M.CUE,open('work/music_cues.json','w'))
