# Main street (street/web/sets_street.js + ditch.js): FINAL
Copy both files into your web/ folder. `import { street, stall, chair, door, dam, HOME, LAND, palaceAnchor, palaceStub } from './sets_street.js'`, `import { slabs, clods, splash, foamAt, steam, teaDoor } from './ditch.js'`.
Every frame: `hideAll(); hideFx(); street.set({...}); ...rafts/slabs...; applyLight(...)`. Pure: 26 test frames drawn in two orders are pixel-identical.

## Coordinates
Path metre s runs along the ditch, u across. s = z from -38 (gate end) to 9, then a quarter bend round (5,9), then to +x at z = 14; dam at s 26.4 = [14.55, 0, 14]; 28 = nothing dug. Ditch |u| < 3, 3.4 m deep, water at y -.75. Buffalo pillar [1.1, 0, -5], radius 1.24 (stand at y 0). Landing before the gate z < -38; gate z -46: hide `palaceStub`, put the real one into `palaceAnchor`. River x > 16.7.

## street.set({ ... }) (all optional)
dig 28..-38 | water 0..1 | front s (water reaches back to here; -38..-45 = tongue on the landing) | wave 0/1, H 1.9 (tumbling head at front, crest above the street) | chop 0..1, foam 0..1 | dam 0..1 (0-.28 board slides out and swings, .16+ trickle and spouts, .55-1 burst) | bus 28..-46 (wave metre that carries stall + chair, -46 = both stand on the landing) | fill 0..1 | done 0..1 | steam 0 = off | f frame number.
Order in the film: dig 28 -> -38; dam 0 -> 1; from dam .6: water 1, wave 1, front 26 -> -39.5 (about -.29 per frame), bus = front; then front to -45 and back to -38, wave 0, bus -46; later fill, then done.
`street.yAt(x,z)` ground under a foot; `street.waterAt(x,z)` water height or null.

## Movers (after street.set, each frame)
street.rafts([[s,u,yaw,kind]]) 0 bare 1 twigs 2 flat (22 each) | street.barges([[s,u,yaw,kind]]) 0 stone 1 tiles 2 timber (6 each) | street.carts([[x,z,ry,scale,y?]]) 12 | street.baskets(same) 30. Pass the pillar at u -1.5.
slabs / clods(f, f0, [x,y,z], n, { dir, sp, g, life, floor, seed, size, near }) | splash(f, f0, pos, size) | foamAt([[x,y,z,size]]) | steam(f, pos).

## Lights
stNoon stDusk stWarm stDawn stGold stSunset stClean; + 'R' camera looks to +z (river), + 'E' camera looks to +x (dam). stNoonR lights from the camera side on purpose (warm fronts, no backlight). applyLight(name, focus, size): size 26 shows stair steps in shadow edges close up, use 12-16 for close shots.

## Best cameras (p, l, fov)
Ditch from above [-3.4,5.6,7.4] [.1,-1.7,-9] 62 stNoon | ditch floor [-.95,-3.05,1.2] [-.1,-1.25,-2.4] 72 stNoon | wave over the buffalo [-.3,1.35,-10.2] [.2,.55,0] 62 stNoonR front 3 | rafts at water level [-1.2,.1,-9] [1.2,.5,10] 58 stGoldR | riding a raft [-1.4,1.5,4.6] [-.6,.7,-12] 62 stGold, raft at s 1.2 | bend [-3.6,2.2,1.5] [8,-.4,13.6] 60 stGoldR | dam [6.2,-1.4,13.2] [14.4,-1.1,14.1] 58 stDawnE | bus arrives [0,2,-49.5] [0,1,-40] 62 stGoldR | laughing skeleton [-1.3,-1.6,-8.6] [1.9,-1.9,-15.6] 62 stWarm | river with waiting rafts [9,7,9] [30,0,18] 60 stGoldE
Frame numbers of all test views: street/web/sttest.js.
