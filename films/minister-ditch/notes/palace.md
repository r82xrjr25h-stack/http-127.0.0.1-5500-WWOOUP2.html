# Palace sets (folder palace/): web/palace.js = pieces, web/sets_palace.js = assembled sets, web/paltest.js = test pictures
Metres. Terrace floor y = 0, yard y = -2. All pure functions of numbers. Cameras are p > l, fov. Every frame: `setCam` first, then the `...At(f)` calls, then `applyLight(name, [x,y,z] centre, size)`.
Lights follow notes/ref/GAP.md part C: warm key behind-left, 28-30 deg high, violet shade. `palRuin` violet dusk, `palRain` the same with the storm cloud, `palGold` sunset.

## 1. RUIN + HEAP: done, looked at full size
- `PSETS.ruin` set group (`B.only(PSETS, 'ruin')`); `THRONE` [0,0,-1.6], `DOOR` [-4.1,0,1.0]
- `throne` gold dragon throne, the lush object of the act. Seat height and size in `SEAT` (palace.js) {y 1.30, w 2.3, z .12}, on a stepped red dais
- `door.open(a, b)` lonely red door, angle of each leaf 0..1.5
- `heap.slump(k)` 0 nothing, 1 at rest: falls in from above behind the throne. `heap.slide(k)` 0 at rest, 1 all in the ditch. `heap.puff('slump'|'slide', k, f)` dust, call after it, same k, f = film frame
- `new Heap(parent, {a, b, h, ditch: {z0, z1, hw 2.75, y0 -3.4, y1 -.5}})` own heap for the street; ditch numbers are local to the parent, it slides along +z. The roof with the two gold dragons rides in front like a sledge and stops in the middle, ridge along the ditch
- `heap.landSlump` / `heap.landSlide` = [{k, s strength, what, p}] landings for the sound
- `ruinAt(f, {ash 0-1, smoke 0|1, rain 0-1, cloud 0-1})` smoke, ash, embers, rain on the throne only; `cloud1.drop(u, [x,y,z], y0)` = the single first drop
- `MUDHILL`, `FOREST` tiny on the horizon

Cameras: throne [.6,1.9,7.4] > [0,3.1,-3], 62 · through the door [-6.6,1.5,6.6] > [-1.4,2.5,-3], 62 (door.open(.9)) · throne close [1.8,1.9,2.6] > [-.1,2.5,-2.2], 60 · rain [-.8,2,6.4] > [0,3.7,-2], 62 · crane start [2,15,9] > [0,3,-40], 62, crane end [3,24,4] > [0,2,-90], 60 (mud hill left, forest right) · slide, heap at the head of the ditch: [6.5,8.5,27] > [0,0,6], 60
Slump landings k: lattice .21, columns .27-.41, big roof slabs .39 .40 .42 .48 .53, last columns .67, ROOF .72, gold dragons .82 and .86 (they wobble to 1)
Slide landings k: ROOF hits the ditch .30, slabs .46 .55 .57 .61 .66, ROOF stops .76, last pieces .85

## 2. palaceFar, the palace at the street end: done, looked at small only (scale .33)
- `far = palaceFar(parent, {at: [0,0,z], wisp})` gate at `at`, facing +z. In the street: `at: [0,0,-46]`. `wisp` = an existing `Wisp` with 4 free places; leave it out for its own
- every frame: `far.set({burnt, rise, glow}).at(f, op)`. `burnt` 1 = rubble mountain with bent roof and two gold dragons, 0 = cleared away; `rise` 0-1 = ramparts beside the gate, then the hall behind it; `glow` ember glow behind the rubble (1 at dusk, .2 by day, else it looks like a pale halo); `op` smoke strength
- the early clue: ramparts of coloured street earth rise k .02-.30, one course about every .025, gold coping .295-.36, the tea house door sits in the left one from k .06
- `far.land` = the hall's landings (section 4)
Cameras (gate at z -46): hook [-3.4,5.6,7.4] > [.1,-1.7,-9], 62: rubble and both dragons whole in the top fifth; from rise .7 on the palace is cut off by the top edge here · down the street [-.6,1.5,-5] > [.4,6,-46], 46: works for every state, finished palace whole
`PSETS.far` + `far` in sets_palace.js is only a stand-in street for tests

## 3. WALL close-up: done, looked at full size
- `PSETS.wall`, light `palGold` centre [0,2,0] size 10. `wallDoor.open(a)` 0 shut .. 1.4: behind the door is more wall (joke). `WDOOR` [-.9,0,.05] middle of the door on the ground, people stand at z .8-2.5
- `newWall(parent, {w, h, seed, hole: [x,w,h]})` the wall alone, face at z 0, foot y 0
Cameras: door [.6,1.5,5.2] > [-.6,1.75,0], 58 · huge wall [-3.2,.7,3.4] > [.2,2.9,0], 72 · door open [1.5,1.6,4.4] > [-1,1.5,0], 50

## 4. rise(k), the hall builds itself: done, finished state looked at full size
- `PSETS.rise`, `hall.rise(k)`, then `hall.puff(k)` dust. Light `palGold` centre [0,3,0] size 24. `new Hall(parent, {far, noDust})` for another one
- `landings(hall.land, f0, f1)` -> [{f, s, what}] film frames for the sound when k runs evenly
Cameras: front [-11,1.8,36] > [0,6.6,0], 50 · low [-5.5,-.9,15.5] > [.6,7.2,0], 74 · high on the roof [-13,17,24] > [0,7,0], 50
Landings k (s = strength): earth courses .045 .07 .095 .12 .145 .17 .195 .22 .245 (s .45 rising to .69) · 13 columns .296-.383, one every .007 (.9) · 16 beams .473-.553 (.75) · brackets .565 (.5) · lower tiles run .605-.735 (.4) · upper storey .695 (.7) · upper tiles run .735-.885 (.4) · RIDGE .90 (1) · GOLD DRAGONS .938 and .958 (1.2) · pearl .97 (.8) · 9 lanterns .96-1, every .005 (.25)

## 5. UNDER, the last picture: done, looked at full size
- `PSETS.under`, light `palUnder` (clean morning) centre [0,0,-4] size 12. y 0 = top of the paving, cut face at z 0
- `FEET` [-1.15,0,-.45] where the two tiny feet stand (not drawn by me), `HERO` [-1.35,-1.35,0] the gold roof dragon right below, about 2/3 of the picture width in the end camera
- `underAt(f, {glint 0-1, tok 0-1})` stars on the gold; `tok` = a knock from above shakes the dragon, sand trickles
Camera path: [-1,1.5,6.2] > [-1,.9,-.4], 52 -> [-1,-.1,5.4] > [-1,-.5,0], 52 -> end [-1.05,-1,4.3] > [-1.05,-1.25,0], 52. Wide [0,-1.2,9.5] > [0,-1,0], 50

## Merge notes
- take web/palace.js and web/sets_palace.js. They need `teaDoor` from ditch.js, `bootSB` from sea.js, `glint` from kit.js. My web/ditch.js is only a copy: the street version wins
- charred wood has one shared glow, set by `emb(f)`. `ruinAt`, `far.at`, `underAt` do it; `heap.puff(mode, k, f)` needs the film frame f as third value
- sky seeds used: 311 312 323 331. Checks: `./look.sh NAME "frames" COLS SCALE paltest`, `./order.sh` (same frames in two orders), `node cost.mjs FRAMES`
- IMPORTANT for holds: at k = 1 the last dust puffs of slump, slide and rise are still in the air and would freeze there. Let k run on to 1.03 (pieces settle by a few cm at most, dust is gone) and hold at 1.03
