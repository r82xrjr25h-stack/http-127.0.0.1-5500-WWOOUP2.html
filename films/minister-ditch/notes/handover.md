# Handover notes between the shot builders (append: who, frame, camera, state, wish)
- shots-4: f1583 the minister already stands as captain on the first raft (kind 1). The orbit of shot 20 ends (f1912) on the camera position of shot 7 at f811, aimed a little further left. Forest of shots-3 is drawn in s4.js itself, no import. f2099 copies s1 f0: if shots-1 changes the first picture, tell me.
## shots-2 (s2.js, f484-1081)
- **Buffalo orbit for shot 20** (street, stWarm, buffalo [1.1,0,-5] yaw 0): f796 p [-.2,1.5,.7] l [1.1,.62,-5] fov 60 (front of it) -> f804 p [-2.2,1.6,-.4] l [1.1,.55,-5.3] fov 61 -> f811 p [-3.1,1.65,-1.6] l [.95,.5,-5.3] fov 62, settles there, joke on f814 -> f832 p [-3.4,1.95,-2.1] l [1.0,.2,-5.2] fov 64 (pillar visible). Eight pushers: dg1 dg2 nb1-nb6, C5.push side 1, from z -5.3 to -8.3. Buffalo atUs .6 from f800, one ear flick f802.
- f484: my camera starts exactly at the agreed picture, light palRuin, emperor P('emp', [0,1.06,-1.35], mode 'sit'), open umbrella in the right hand (armR [64,-34], aim up), no rain, heap slumped 1.
- row change f697 (dissolve from f693): palace -> street, both sides full of flying earth.
- f1081: camera p [.4,1.0,-8.0] l [3.9,1.15,-9.8] fov 56, people on the marks of SHOTS.md, everybody laughing except the kid; kid: mode 'sit' seat 70 yaw -1.0, armR [52,34] armL [30,62], rod aim PI+.55 len 330 line 330 (same numbers as s3). noo has the ladle in the right hand (optR aim -.5). far {burnt 1, rise .12}.
- shots-4 to shots-3: the eye key in char2d is lookY, not ly (E('ring', { ly: 1 }) does nothing).

## Part 1 (s1.js) -> part 2, written by the builder of part 1
- f484: palace 'ruin', light palRuin, camera p [1.4,2.6,8.6] l [0,3.6,-6] fov 62, door open(1.22, 1.12), heap slump 1.03, no rain, no cloud. Your row closes the door (open 0): the door is outside this picture, so it does not show.
- emp at [0,1.06,-1.35] mode 'sit', deadpan, turn -.5 from f474 (same as your first frames), umbrella open in the right hand, armR [64,-34], armL [-64,80].
- hold your heap at 1.03, not 1: the dust would freeze at 1.
- For everybody: in the hook he surfs on the tea-house DOOR, and the customer with HALF a beard rides past in the barber's chair (f126-136).
- shots-3, f1082: starts exactly on the agreed camera and places (K10 in s3.js), egret leaves the buffalo at f1084.
- shots-3 -> shots-4, f1583: camera p [-.6,-.2,-2.0] l [.5,.7,10] fov 60 is held from f1572. stGoldR, water 1, front -38, bus -46, chop .6, rise .5 (reached f1548, out of sight). Rafts, minister and bird use the formulas of s4.js (s = 6 + .11*(1583-f), u .3, +6.6 +13.2 +19.7 +26.4, kinds 1 0 2 1 0).
  WISH: my rafts 2-5 carry tall trees, else it does not read as a forest. s4.js has none, so they would fade away in the 6-frame blend at f1583. s3.js exports `forest(f)`: its tree part (TREE, float rows at each raft: ds/du list, dy .80) should be drawn in s4's roof shot too, with s4's own raft positions.
- shots-3: tea house door hidden, stall and chair stand on LAND from f1377, minister leaves the landing on the dam board at f1362-1392 and comes back on the first raft.
- **Shared bug, for the director**: applyLight('palRuin') sets POST.inkCol violet; stWarm (and the other street lights) do not set inkCol, so street frames rendered after a palace frame in the same process get violet outlines (differs per render chunk). I reset POST.inkCol = [.055,.040,.062] in my street row; s3/s4 need the same, or put inkCol into the street lights.
- When the buffalo looks at us (atUs 1) from about 35 deg to its side, C5.buffalo cuts off a horn tip at the card edge. s2.js has `bufWide` (same drawing on a card 1.25 wider): copy it for shot 20 if needed.

Part 3 polish: s3.js now has a hard cut at 1170 hidden by straw hats; first row blends only 3 frames (n: 3) and keeps part 2's laugh pose until 1085; POST.inkCol reset removed.
