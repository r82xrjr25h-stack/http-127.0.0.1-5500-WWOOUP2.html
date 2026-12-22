# char.md: the cast (folder ditch/char, port 8801)

Merge: copy from char/web to film/web: char2d.js act.js film.js kit.js cast.js cast5.js (chartest.js before.js optional). At the time of writing the film, street and palace folders still hold the untouched originals of these files, so a plain copy loses nothing.
Never edit web/char2d.js by hand: it is built from dev/*.js with `cd web && python3 ../dev/patch1.py`.

    import { P } from './act.js'; import { addCast, withHist } from './act.js'; import { LOOK } from './cast.js'; import * as C5 from './cast5.js';
    addCast(Object.fromEntries(C5.CAST5.map(k => [k, LOOK[k]])));          // once, at the top
    P('mini', f, [x, y, z], { ex: [[0, 'delight']], armL: [..], armR: [..], propR: 'shovel', optR: { aim: -1.2, len: 760 } });

Watch out
- the face goes in through `ex: [[0, 'ring']]`. `face:` is ignored by P (it always was).
- set the camera BEFORE buffalo() / bird(): they read its position to choose the view.
- film.js now plays 18 frames before every frame, dry (withHist), so wings, beads, sleeves and hair trail. A row can switch it off with `lag: 0`. Any mesh a row switches on by hand must also be set (true or false) on every frame of that row.
- arms: [x, y] in units from the shoulder, y up is negative, 1 unit = 3.5 mm. aim: radians, 0 = right, -1.57 = up.

## People (top of the head without hat, metres)
| name | who | m | own options |
|---|---|---|---|
| mini | the minister, star | 1.08 | wing (rad, extra flap), wingYaw, medal 0..1 (4th plaque on his chest), noHat |
| noo | noodle seller | 1.64 | - |
| emp | emperor | 1.80 | part 0..1 beads pushed aside, beads (rad, extra swing) |
| barb | barber | 1.74 | - |
| cust | customer under the cape | 1.44 | beard 1 .. .5 (exactly half) .. 0, or shaved 0..1 (half to clean); foam 0..1; chair 1; legs 0; swingLegs; legLen |
| tea | tea house owner | 1.25 | - |
| kid | girl with the rod | 1.01 | sit: mode 'sit', seat 70 |
| dg1 dg2 | diggers, barrel and bean pole | 1.46 1.85 | - |
| nb1..nb4 | porter with load, granny with basket, thin scholar, wide fishmonger | | LOOK.x = C5.recolor('nb1', '#cloth', '#trim') = same outline, other person |

All people: st (squash and stretch, feet stay), sq, hold (other hand holds the long tool n units further up), face extras by expression.
New expressions: delight joy doubt jaw seethe puff frozen effort dizzy teary innocent scheme wink roar howl.

## Things in the hand (propL / propR + optL / optR)
shovel len 520 (760 = twice his height), grip, dirt 0..1, flip · ladle len, soup 1 · chops open, noodle 1 · soup fish 0..1 (live fish looks out), blink, look, steam 0 · scissors open 0..1 · cutter (big razor) open (rad)
teapot pour 0..1, len, flip, rattle, steam 0 · rod len, line, bend 0..1, twitch 0..1, float 0, fish 1 (fat fish on the hook) · fatfish flop, dx (use over: 1, hold: 20) · umbrella open 0..1 · plan unroll 0..1 · paddle icon '?' 'coin' 'well' 'bathtub'
every prop: aim (rad), over 1 = drawn in front of the head

## Poses: spread into P
C5.dig(f, f0, 26, { side, k, len }) digging, C5.digThrow(f, f0, 26) = frames since the last throw, -1 before the first (start the flying earth from it) · C5.hang(f, { side, kick, pot }) hangs from the teapot, spout tip 1.62 m above the feet · C5.knock(f, f0, n, side) hits on f0, f0+7, ... · C5.partBeads(f, f0, f1) · C5.push(f, phase, side) · C5.bow(f, f0, hold) · C5.popOpen(f, f0) for umbrella open

## Animals
C5.buffalo(f, [x, y, z], { yaw, k, waterY, wet, bliss, atUs, look, horn, ear, chew, blink, towel, bird }) pos = its feet. It turns by itself while the camera circles. k 1 = horns about 2.7 m, back about 1.4 m.
 ear 1 = the one ear flick · horn 0..1 = politely lowers one horn · atUs 1 = looks at the lens · bliss 1 = eyes shut, blushing · waterY = world height of the water (best: .72*k above its feet; higher water lifts the head) · bird 0 = no egret, or an object with egret options
C5.bird(f, [x, y, z], { look, peck, blink, fly, flap, k }) egret alone, feet on pos
C5.BUF(g, o), C5.EGRET(g, o) = the bare drawings for a Spr

## Plaques and thoughts
C5.plaque(f, [x, y, z], { kind: 'wall' | 'roof' | 'pile' | 'mini', tick 0..1, swing, turn (3.14 = back), k }) · C5.thought(f, [x, y, z], { kind: 'dungeon' | 'bath' | 'coin' | '?', bub 0 = without the cloud, k, op })
bare drawings: PLQ DUNGEON BATH COIN QUEST tickD FATFISH chairD miniFace. The same kind twice in one picture needs a different id: 'a' / 'b' (also for buffalo and bird).

## Pictures (char/work)
line.jpg everybody · tiny.jpg 25 px · mini.jpg miniturn.jpg · acts.jpg the special poses · ex1.jpg expressions · props.jpg plq.jpg th.jpg · buf_a.jpg · before_after.jpg old drawing above, new below · full/ frames at full size · c3 c4 3D
