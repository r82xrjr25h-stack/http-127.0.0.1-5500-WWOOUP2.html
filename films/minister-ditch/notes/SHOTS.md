# How the shots are split (wave 2)
One film, four shot files, one shared file. Every builder works in a copy of the engine and edits ONLY their own shot file.
- web/base5.js   shared by all: w(i)/we(i) (first/last frame of word i), lp (lips), street(f, state), palace helpers, small actors (tears, drops, flying things), sky(). Owner: director. Need something new? Put it in your own file.
- web/s1.js  shots 1-4   hook, everybody screaming, "Wrong way!", the throne without a roof          (exports ROWS1)
- web/s2.js  shots 5-9   mud and trees, one shovel, tea house/barber/buffalo, Minister of Holes, guesses (exports ROWS2)
- web/s3.js  shots 10-16 your turn, coin, riverbank, river as a bus, soup, nobody looks, forest         (exports ROWS3)
- web/s4.js  shots 17-21 roof, walls, hole and pile, one hole, the emperor on his old palace           (exports ROWS4)
- web/story.js  only joins the rows: export N, RUNS, renderFrame = film([...ROWS1, ...ROWS2, ...ROWS3, ...ROWS4]).
HANDOVER frames: the last camera of one shot and the first of the next must have the same position, aim and lens, or be hidden by something passing close to the lens. Agree through notes/handover.md: every builder writes the camera (p, l, fov) and the street state at the first and last frame of their part.

## Rules for a shot
1. One joke, one picture, one place to look. The joke lands ON its word, never before it.
2. Faces big: in talking shots a head is 22-34 % of the picture width; in the widest shots at least 9 %.
3. The camera has a reason to move (follow, reveal, look up, look down) and settles before the joke lands. No hard cuts. Shake only on the hero hits.
4. Something close to the lens, something in the middle, something far away.
5. Nobody freezes: breath, blink, sway, hats and wings lag behind.
6. The caption band 66-75 % of the height stays free of faces and jokes.
7. Buffalo: same spot in every street shot, never moves its feet.
8. Look at contact sheets with the captions burned in, then fix, at least three rounds.
9. For every sound the picture needs, write a line in notes/cues_N.md: frame, what, how strong (1 small, 2 normal, 3 hero).

# UPDATE 13:15, real files (this part wins over the text above)
**Your folder** `ditch/shotN/` (N = 1..4), page server port in `PORT` (starts by itself). You edit ONLY `shotN/web/sN.js` and `notes/{cues_N,shot_N}.md`. Everything else in `shotN/web` is a link to the shared files in `film/web`: read, never write. Missing a feature in a shared file? Build it in your own file, or say so in notes/shot_N.md.
**Look**: `cd shotN && ./look.sh NAME "f1,f2,f3" COLS SCALE` -> `work/NAME/s.jpg` (captions are burned in; CAP=0 leaves them out; single pictures `work/NAME/f0123.jpg`). SCALE .33 for sheets, .6 for judging faces. About 3 s a frame plus 6 s start: at most 12 frames a call, one call at a time, 4 cores are shared by 6 people. The picture is a pure function of the frame number.
**base5.js** gives: `N, w(i), we(i)` first / last frame of word i (numbers in words.md) · `lp(f, a, b)` mouth for a speaker who says words a..b · `street(f, {dig, water, front, wave, H, fill, done, chop, foam, dam, bus}, {burnt, rise})` = the street with the palace behind the gate · `palace(f, 'ruin'|'slide'|'rise'|'wall'|'under')` then the helpers in `Y` (sets_palace.js: door, heap, heap2, throne, hall, wallDoor, ruinAt, underAt, cloud1 ...) · `shoot(f, keys|{p,l,fov}, 'stNoon'..., {dx, at, size, cam:{dof, shake...}})` = camera + sun + light, returns the camera; call it after street()/palace() and before people · `buf(f, {...})` the buffalo on its spot (all options in char.md) · `P(name, f, [x,y,z], {...})` people: mini noo emp barb cust tea kid dg1 dg2 nb1..nb12 (an actor can stand only once in a picture) · `C5` (buffalo, bird, plaque, thought) · `X` street module (stall, chair, door, HOME, LAND, dam, street.rafts/barges/carts/baskets/yAt/waterAt) · `D` ditch.js (slabs, clods, splash, foamAt, teaDoor, path, inv) · `Y`, `Q` palace. act.js has walker, walkOn, laugh, osc, hopAt, kick, punch, reach (touchL/touchR put a hand exactly on a world point).
**Rows**: `export const ROWSn = [{ at: w(16), draw: (f) => {...}, tr: 'dis', n: 10 }, ...]`. film.js blends into each row (read its head comment; types dis, cut, bubble, portal, smoke). Better than a blend: end one row and begin the next with the same camera, or let something fill the lens. film.js plays 18 unpainted frames before each picture so hats and sleeves trail: whatever you switch on must be set on EVERY frame of the row (also visible = false).
**Story state, so that all four parts fit** (dig, water / far {burnt, rise}): hook -38 dry -> wave, {1, .08} · shots 2-3 like the hook, dry · shots 4-6 palace 'ruin' · shot 7 dig 28 -> -38 while it plays, {1, 0 -> .05} · shots 8-11 -38 dry, {1, .05 -> .12} · 12 dam, {1, .14} · 13 flood, front 26 -> -38, {1, .2} · 14-16 water 1, front -38, {1, .36} (walls finished, nobody noticed) · 17 {1, .5 -> .75} · 18 'wall' · 19 {1, .9} · 20 fill 0 -> 1, then done 0 -> 1, {1 -> 0, .94} · 21 fill 1, done 1, {0, 1}, then 'under'.
**Fixed handover pictures** (last frame of the earlier part = first frame of the later part):
- f484 (s1 -> s2): palace 'ruin', camera p [1.4,2.6,8.6] l [0,3.6,-6] fov 62, emperor on the throne under his umbrella, heap fully slumped behind him.
- f1082 (s2 -> s3): street dry, light stWarm, camera p [.4,1.0,-8.0] l [3.9,1.15,-9.8] fov 56. noo (3.9,0,-9.2) with ladle, kid sits on the edge (3.35,0,-9.9) with the rod over the ditch, tea (4.1,0,-10.7), barb (4.6,0,-10.0), nb1 (4.9,0,-9.1), nb4 (5.0,0,-11.3).
- f1583 (s3 -> s4): light stGold, camera p [-.6,-.2,-2.0] l [.5,.7,10] fov 60 at water level, first raft (kind 1, the bird on a twig) at s = 6.0, u = .3, coming at .11 m per frame, the next at s 12.5, 19, 25.5.
Notes and change wishes for a neighbour: `notes/handover.md`.
**Look rules from GAP.md, measured on the reference films:** 30 % of camera keys under 1 m, 40 % more than 20 degrees off the street axis, fov 65-80 wide, 50 close; one star per picture; one lush glossy thing per act at 45 % of the width; heads >= 40 % of the width now and then; key light from behind left, violet shadows toward the lens, never a muddy picture; every 2-3 s a new thing to see.
**Traps**: turn faces with `ex`, not with face; camera before buffalo and people; no flying thing may cover a face on its joke word; nobody freezes; no hard cuts; shake only on hero hits; no letters or signs with text.
**cues_N.md**: one line per sound: `frame | effect name from sound.md | left/right -1..1 | S small, N normal, B big, H hero | what is seen`. Exact contact frames. 1.5 to 1.8 sounds a second, 12-15 in the first five seconds.

**13:20, sets are final.** street.md and palace.md are rewritten: read them again. New: hold palace moves at k = 1.03 (at 1 the dust freezes); `heap.puff(mode, k, f)` needs f; `far.glow` 1 at dusk, .2 by day; UNDER camera path in palace.md; tea_well etc. are sound only. Light size 12-16 in close shots (26 shows stair steps in the shadow edges).
