# 03 Camera and edit rhythm: mirror, jar, rail

> Study notes. Script, image and data files named below that are not in this skill were working files and are not needed.

**Contents:** The ten rules that matter most · 1. Camera grammar, measured · 2. Average shot length as felt · 3. Lens and depth · 4. Composition in 9:16 · 5. Railroad film against the older study · 6. Menu and template · Limits


Units. Speed = median image displacement in px per frame at 720 px width, pan + zoom + roll together. Zoom = % scale change per frame. 30 fps. Head size D = white ball diameter without outline, in % of frame height.
Source of numbers: the three `cam.json` files, plus my own dense optical flow where the `cam.json` fit was wrong (it locks on the foreground in orbits; 20 % of rail frames, 7 % of mirror, 4 % of jar). Log-correlation between the two: mirror 0.96, jar 0.94, rail 0.75.
"By eye" = read off frames, not computed. "Guess" = not verified.

## The ten rules that matter most

1. **The camera never fully stops, and about half the time it is slow.** Only 2 % of frames move less than 0.1 px/f. 35-53 % move less than 3 px/f.
2. **One fast move every 1.9-3.4 s** (mirror 2.8, jar 3.4, rail 1.9), median length **25-27 frames**, not 8-14.
3. **Fast moves start slow and end slower.** Best fit is `cubic-bezier(.37, 0, .59, 1)`. No overshoot, no expo snap, no linear.
4. **Peak speed 32-36 px/f is normal; 75-115 is the spice** (3-6 times per film); 152 is the maximum found.
5. **A new framing every 1.4-1.6 s**, a new place every 3-5 s.
6. **Place changes are dissolves of 5-11 frames** (a few 12-14), not cuts. One true hard cut in 180 s (jar 3.07 s).
7. **No motion blur on moves inside a room**, even at 50-70 px/f. Blur only in races, long flights and crash zooms.
8. **Wide lens, vertical FOV about 80°**, camera at head height or above, so floors and ceilings show.
9. **Heads sit at y 40-59 %, chins above 67 %**, so the caption at 70.7 % lands on chest, legs or prop.
10. **The mechanism act is cut faster than the story act** in two of three films (one framing every 1.0-1.1 s against 1.7 s). The ending slows down in mirror, not in jar; rail's is missing.

---

## 1. Camera grammar, measured

### 1.1 Classes

| class | rule used in `segment.py` |
|---|---|
| hold | under 0.5 px/f (still drifts a little) |
| slow: push-in, pull-out, creep | 0.5-3 px/f; push/pull when zoom dominates, creep when pan does |
| drift | 3-12 px/f |
| burst | peak ≥ 12 px/f, up to 45 f long |
| travel | same peak, longer than 45 f |
| bump | 1-2 frame spike, sits on top of any class |

### 1.2 Per film (segments of 6 frames or more; p10 / median / p90)

| film | class | count | share of film % | length f | mean px/f | peak px/f | zoom %/f |
|---|---|---|---|---|---|---|---|
| mirror | hold | 14 | 13.6 | 8 / 12 / 43 | 0.3 / 0.4 / 1.0 | 1.1 | 0.05 |
| | push-in | 15 | 23.5 | 10 / 22 / 56 | 0.7 / 1.6 / 2.4 | 3.1 | **0.13 / 0.18 / 0.34** |
| | creep | 6 | 8.6 | 12 / 23 / 47 | 1.3 / 1.7 / 2.3 | 3.0 | 0.12 |
| | drift | 15 | 15.2 | 10 / 19 / 32 | 3.3 / 6.2 / 8.9 | 9.6 | 0.05 / 0.9 / 2.5 |
| | burst | 21 | 28.8 | **18 / 26 / 39** | 9 / 23 / 50 | **15 / 36 / 98** | peak 1.2 / 4.6 / 19 |
| | travel | 2 | 9.8 | 63, 125 | 21, 18 | 46, 36 | peak 6.5, 8.7 |
| jar | hold | 14 | 13.7 | 9 / 14 / 31 | 0.3 / 0.5 / 1.4 | 0.8 | 0.04 |
| | push-in | 14 | 19.1 | 13 / 24 / 46 | 1.1 / 1.3 / 2.0 | 2.7 | **0.21 / 0.29 / 0.36** |
| | pull-out | 6 | 10.1 | 12 / 24 / 61 | 0.8 / 1.6 / 2.0 | 2.8 | 0.15 / 0.29 / 0.34 |
| | creep | 6 | 6.9 | 12 / 19 / 36 | 1.4 / 1.5 / 1.8 | 2.9 | 0.15 |
| | drift | 13 | 24.7 | 16 / 37 / 53 | 3.6 / 5.7 / 6.8 | 7.8 | 0.09 / 0.5 / 1.0 |
| | burst | 18 | 22.2 | **12 / 25 / 34** | 9 / 18 / 57 | **15 / 32 / 94** | peak 1.3 / 4.7 / 15 |
| | travel | 1 | 2.8 | 54 | 8 | 17 | 1.5 |
| rail | hold | 4 | 2.6 | 8 / 8 / 14 | 0.2 / 0.4 / 0.6 | 1.1 | 0.04 |
| | push-in | 13 | 19.9 | 9 / 22 / 34 | 1.0 / 1.5 / 2.3 | 2.8 | **0.18 / 0.27 / 0.44** |
| | pull-out | 1 | 1.3 | 20 | 2.5 | 6.1 | 0.42 |
| | creep | 6 | 8.4 | 7 / 15 / 41 | 1.2 / 1.5 / 2.0 | 4.3 | 0.05 |
| | drift | 13 | 14.8 | 8 / 17 / 24 | 3.5 / 4.4 / 13 | 5.5 | 0.2 / 0.9 / 1.8 |
| | burst | 24 | **42.8** | **11 / 27 / 41** | 12 / 21 / 35 | **20 / 35 / 64** | peak 1.6 / 5.2 / 13 |
| | travel | 2 | 8.4 | 56, 71 | 24, 16 | 77, 26 | peak 4.0, 2.1 |

Whole-film speed distribution:

| film | median px/f | p75 | p90 | p95 | frames >12 px/f | frames >30 |
|---|---|---|---|---|---|---|
| mirror | 3.3 | 14 | 31 | 46 | 28 % | 11 % |
| jar | 2.6 | 7 | 15 | 35 | 13 % | 6 % |
| rail | 5.6 | 20 | 34 | 49 | 37 % | 13 % |

Jar is the calm film, rail the restless one. Rest between two fast moves (end to next start), median: mirror 1.1 s, jar 1.3 s, rail 0.5 s.

### 1.3 Dissolves and other transitions (checked on frame strips)

| film | dissolves: start s (blend frames) | other |
|---|---|---|
| mirror | 3.33 (9), 15.20 (9), 21.93 (10), 27.17 (9), 34.87 (11), 43.03 (11), 46.53 (10), 48.07 (5), 52.57 (8), 57.93 (12); median 9.5 | lens portals 12.27-13.13 and 54.0-54.33 · black circle iris (scope view) in 18.17, 19.67, out 18.93, 20.20, 5-7 f each · hidden cut inside a flight 48.80 · foreground table deleted in one frame while moving, 2.10 |
| jar | 7.40 (6), 13.43 (7), 17.80 (6), 20.37 (9), 22.50 (5), 24.03 (5), 26.83 (6), 29.63 (7), 31.77 (8), 33.03 (7), 37.17 (5), 40.43 (5), 43.57 (5), 45.97 (7), 48.40 (14, through smoke), 55.47 (8), 58.30 (6), 61.40 (14); median 6.5 | **one hard cut 3.07** · 20.37 is a shape match: ball in the mouth → face in a bowl |
| rail | 11.67 (8), 13.57 (9), 21.67 (13, hidden in a whip), 26.20 (8), 28.43 (9), 31.20 (9), 36.03 (9), 47.87 (9); median 9 | smoke wipe 3.73-3.87 · unbroken flight 8.3-10.6 |

- Opacity runs almost linear with soft ends (smoothstep is fine).
- The camera moves at 0.5-3 px/f on **both** sides of a dissolve, so both layers creep while they blend. Exceptions: portals and the whip at rail 21.67.
- **Sync with speech:** 80 % (mirror), 100 % (jar), 85 % (rail) of sentences have a fast move, a drift of 12+ f or a transition starting within 0.35 s of the first word; chance would give 46-52 %. 50 / 79 / 89 % of transitions fall on a sentence start. Median offset: 0.07-0.22 s **after** the first word. Sentence times come from the brief, rounded to 0.1 s.

### 1.4 Easing of the bursts

49 bursts fitted. Best standard curve: smoothstep/quad 22, sine 12, smootherstep 12, linear 2, cubic 1.
Median bezier **(.37, 0, .59, 1)**, middle half of x1 .29-.45 and of x2 .52-.66. Peak speed at 44-50 % of the move. Peak = 1.75 × mean. Width at half peak = about half the length (13-14 f of 26).
A second family starts hard and settles long, peak at 26-29 %: mirror 38.47, mirror 43.23, jar 5.20, jar 6.07, rail 26.30. Use `cubic-bezier(.2, 0, .4, 1)` for it (my fit by eye of peak position).

Speed curves, px/f, one number per frame:

| move | f | curve |
|---|---|---|
| A. mirror 4.97 truck-in, scale ×2.2 | 25 | 3 4 5 7 9 12 14 16 18 20 22 23 **24** 23 23 21 18 16 13 11 8 6 4 3 2 |
| B. mirror 23.57 lateral pan, 723 px | 26 | 5 7 10 15 19 26 31 35 41 46 49 **51** 51 48 46 44 40 36 32 27 23 18 14 9 7 4 |
| C. jar 60.43 push on object, ×1.7 | 21 | 2 3 4 4 10 11 15 15 17 17 18 **19** 19 17 15 12 8 5 2 2 2 |
| D. jar 59.20 mountain → hill, scale −79 % | 31 | 6 14 24 34 45 39 66 75 82 87 89 **90** 89 87 83 79 74 69 63 58 53 47 41 36 31 27 22 19 15 11 7 |
| E. jar 19.70 macro push, ×6.5 | 31 | 6 7 11 12 17 19 24 27 47 51 53 61 **63** 63 60 53 48 40 34 33 25 23 10 8 8 7 6 6 5 5 4 |
| F. rail 24.43 whip, 1518 px | 33 | 7 14 22 31 39 48 55 62 70 75 **87** 84 77 84 68 58 81 80 80 68 65 63 54 49 40 34 28 23 19 15 12 10 7 |
| G. mirror 38.47 fast start, long settle | 39 | 1 2 5 8 11 14 16 17 **20** 18 18 20 18 17 19 13 17 17 15 14 13 13 8 8 7 13 9 6 5 6 4 3 2 3 3 2 2 2 1 |

A-C are the everyday shape. Single-frame dents in D and F are flow noise, not design. Plots: `curve_mirror.png`, `curve_jar.png`, `curve_rail.png`.

### 1.5 Bumps

1-2 frame kick, then the old move goes on. Always on a physical hit: mirror 0.93 (mallet), jar 1.73 (jaw shuts), jar 18.97 (ball lands), jar 46.80 and 47.17 (collapse), rail 44.10 (boss stomps in). Rail 29.5-31.0: a jolt every 3-5 frames while the coach rattles. So 1-4 per film, never as decoration.

### 1.6 Target ranges for a new film (65 s = 1950 f)

| quantity | target | hard limits |
|---|---|---|
| hold share | 5-14 % | ≥ 3, ≤ 15 % |
| slow (push, pull, creep) share | 30-37 % | 28-40 % |
| drift share | 15-25 % | 12-28 % |
| fast (burst + travel) share | 25-40 % | 22-52 % |
| fast moves in the film | 19-33 | one start every 1.9-3.4 s |
| burst length | 18-39 f, median 25-27 | 10-45 f |
| burst peak | median 32-36 px/f | 12-115 (150 once) |
| fast moves with peak over 75 | 3-6 | ≤ 6 |
| push-in rate | 0.18-0.30 %/f | 0.13-0.44 |
| hold | 8-45 f, still 0.04-0.05 %/f zoom | 72 f max (jar 43.57) |
| fully frozen frames (<0.1 px/f) | ≤ 2 % | |
| dissolves | 8-18, 5-10 f each | 14 f for smoke or rubble |
| hard cuts | 0-1 | |
| new framing | every 1.4-1.6 s | longest 6 s, only at the end |

---

## 2. Average shot length as felt

"Framing" = new composition or new place after a move, dissolve or portal. "Scene" = new place or time.

| film | framings | mean s | median | p10-p90 | longest | scenes: changes, mean s, longest |
|---|---|---|---|---|---|---|
| mirror | 41 | 1.56 | 1.17 | 0.67-2.7 | 5.9 (final room) | 13, 4.6, 9.5 |
| jar | 46 | 1.41 | 1.24 | 0.66-2.5 | 3.3 | 19, 3.2, 6.9 |
| rail | 36 | 1.40 | 1.45 | 0.48-2.3 | 4.0 | 9, 5.1, 11.9 |

Per act, seconds per framing (seconds per scene):

| act | mirror | jar | rail |
|---|---|---|---|
| first 10 s | 1.67 (1 scene change) | 1.25 (2) | 1.43 (1) |
| middle | 1.68 (5.9), 10-45.2 | 1.67 (2.95), 10-48.4 | 1.25 (4.1), 10-38.7 |
| mechanism | **1.02** (2.5), 45.2-57.5 | **1.09** (4.9), 48.4-58.2 | 2.37, 38.7-50.6 (gap measuring; clip then ends) |
| ending | **6.6**, one locked room 57.5-64.1 | 1.33 (3.3) | missing |

- Only jar opens faster than its middle (1.25 against 1.67). All three openings change place just 1-2 times by dissolve and spend their energy on fast moves instead: 4 (mirror), 5 (jar), 9 (rail) in 10 s.
- Two valid endings: *stop and stare* (mirror) or *keep flying down to a last image* (jar). Do not mix them.
- Rail holds its measuring shots because the picture changes inside the frame (coin, paper, calendar). When the frame is locked, something in it must change every 1-1.5 s.

---

## 3. Lens and depth

### 3.1 Field of view

Straight edges fitted to a three-axis room model (`fov.py`). Kept only frames with a clear peak and two usable vanishing points.

| film | frames kept | vertical FOV | horizontal FOV |
|---|---|---|---|
| mirror | 5.6: 88°, 22.5: 91°, 36.6: 83°, 38: 79°, 45: 78°, 49.7: 81°, 52: 72°, 59.5: 97° | median **82°** | about 52° |
| rail | 2.8: 81°, 14: 81°, 16: 92°, 16.6: 86°, 19.2: 76°, 20.7: 76°, 22.3: 87°, 23.4: 72°, 28: 103°, 30: 65°, 32: 68°, 35.5: 73°, 37.4: 72°, 48.6: 82° | median **78°** | about 49° |
| jar | not measurable: sets are square to the camera, the fit does not settle | guess 45-65°, flatter look | |

- That equals about a **20-22 mm lens on full frame, held upright**. Expect ±8° per frame.
- Renderer default: vertical FOV **80°**; close-ups 65-70°; big rooms and halls 90-100°.
- Roll is 0 ± 0.4° in all kept frames. No Dutch angles.
- Mirror and rail move like true 3D with parallax (orbits, corners). Jar mostly behaves like layered cards with parallax plus 3D props (guess from flow and frontal sets).

### 3.2 Horizon and camera height

| framing | horizon, % from top | camera height |
|---|---|---|
| mirror rooms and street | 40-52 (5.6: 42, 36.6: 41, 9.0: 48, 26: 52, 59.5: 48) | about 0.8 × character height at 5.6, tilted down 2-10° |
| rail normal | 42-50 | about hat height at 2.8 |
| rail heroic / threat low angle | **64-66** (16.0, 16.6), tilted up 15-18° | about 0.4 × character height |
| rail table and gauge view | 34-37 (22.3, 48.6), tilted down 14-16° | above head |
| jar halls and gates (by hand) | 32-33 (7.0, 43) | about 1.2-1.35 × character height |
| jar crane over crowd (by hand) | 16-18 (15.3) | several characters high |

Default: horizon **42-48 %**, just behind the eyes of a standing character. Low angle once or twice for a threat. High angle for scale and for the lonely hero.

### 3.3 Vanishing lines

- Floorboards, rails, street kerbs, wires and rugs run to a point **behind the hero's head or chest** (mirror 5.6 vanishing point at x 46 %, y 41 %, hero head at x 51 %, y 44 %). It works as an arrow without an arrow.
- One-point rooms for comedy and status; two-point corners (yaw 15-40°) when a move has to travel sideways (mirror 22.5, rail 16, 20.7, 35.5).

### 3.4 Depth of field

| plane | what happens | evidence |
|---|---|---|
| hero plane | always sharp | every frame checked |
| background, MS and wider | mirror, rail: sharp to the horizon. Jar: faintly soft, sigma about 1-2 px | mirror 9.0 and 26.0 shop signs readable; jar 0.3 column edge 3 px |
| background, CU | jar: clearly soft, edge 16-20 px wide (sigma about 6-8) | jar 5.0 columns |
| background, macro insert | jar: very soft, edges 13-31 px (sigma 5-12), bokeh discs 30-70 px | jar 1.4, 20.5, 21.0 |
| near foreground | banner edge 14-18 px (sigma 5.5-7), grass and confetti floor soft | jar 13.8, 17.5; mirror 4.0 floor, 53.0 grass |
| during a rush | jar throws the whole background out of focus and lands sharp | jar 0.8, 2.1, 5.33 |

Rail has almost no depth of field; near objects at rail 11.3 and 40.5 are only a little soft. Engine rule: sigma 0 for MS/WS, 6-8 for CU backgrounds, 8-12 for macro, 6 for anything closer than half the hero's distance.

### 3.5 Motion blur

Sharpness at burst peak against both ends (1.0 = no loss), median: mirror 0.99, rail 1.04, jar 0.83. Content changes also move this number, so I checked crops.

- **None inside rooms:** mirror 23.93 at 49 px/f has crisp chalk numbers; rail 24.8 at 71 px/f has a post edge under 8 px wide.
- **Yes in these cases:** crash zoom mirror 47.2 (0.45); race backgrounds mirror 55.4-56.1, where a hill edge smears over about 70 px at 87 px/f (**about 0.8 of the frame displacement**) while the rider stays sharp; long flights mirror 29.8 (0.16) and jar 59.2 (0.22); rail 9.9-10.6 radial smear; jar 0.7 and 5.2, blur mixed with defocus.
- Drawn speed lines go on top: thin white horizontal lines, 1-2 px thick, 100-200 px long (mirror 55.5); dark radial lines (jar 5.0).
- Engine rule: shutter 0 by default. Shutter 0.8 on the **background only** for race, flight and crash zoom.

### 3.6 Vignette, haze, light

- **No lens vignette.** Flat wall at mirror 0.2 is 106-107 from edge to edge. Corners against the middle of the same row: top 0.98 / 0.93 / 0.87, bottom 0.99 / 0.99 / 1.00.
- What looks like a vignette is painted light: ceiling and floor bands are darker than centre (top 0.74 / 0.80 / 1.01, bottom 0.71 / 0.59 / 0.73 for mirror / jar / rail). Light the middle, do not add a filter.
- Haze by eye: far planes lose contrast and take the sky colour. Rail canyon goes blue, jar mountains peach or pale, mirror hills pale lavender at dusk. Near planes keep black outlines; **far planes have thin or no outlines**.
- Light shafts across the room (mirror 22.5-24.5, 37.8) and sun flare on the jar hill (60-61 s) add depth at almost no cost.

---

## 4. Composition in 9:16

### 4.1 Rules (63 heads in 53 frames)

| class | heads | head D % of height, min / **median** / max | head W % of width, median | centre y %, middle half | hat top %, median |
|---|---|---|---|---|---|
| CU | 7 | 22 / **26** / 28 | 46 | 44-61 | 39 |
| MCU | 12 | 17 / **19** / 24 | 34 | 37-53 | 31 |
| MS, mostly full body | 32 | 11 / **14** / 19 | 25 | 43-52 | 37 |
| WS and groups | 12 | 5.5 / **9** / 14 | 16 | 49-56 | 45 |

- The outline adds about 1 % of width on each side.
- **No settled extreme close-up found.** The largest measured head is 28 % of height, 50 % of width. Faces only get bigger while the camera passes through them (mirror 12.6).
- Chin above y 67 % in 58 of 63 heads. The five others: mirror 26 hero 70, mirror 52 foreground 69, jar 5.0 hero 69, jar 33.5 hero 85, jar 46.4 hero 77.
- **Headroom is big:** top of hat at 26-50 % for full bodies. The top 25-30 % of the frame belongs to sky, arch, ceiling, sign or board.
- Feet of full bodies at 70-98 %, usually 75-91.
- Head without hat ÷ full body height, full-body shots only: mirror 0.32, jar 0.36, rail 0.33 (rail hero 0.31-0.40, boss 0.31-0.34).

### 4.2 Caption safety

Caption centre y 70.5-70.8 %. Keep **y 67-75 %, x 12-88 %** (my margin) free of eyes, mouths, hands doing the action, and readable text. Chest, legs, floor and table fronts are fine there. For a CU, put the chin at 55-66 %.

### 4.3 Where things go

| thing | place |
|---|---|
| single hero | x 35-60 %, rarely dead centre when a prop shares the frame |
| story prop | beside or between characters, y 60-90 %; or it replaces the character as centre (jar) |
| signs, boards, prices | top 10-35 % |
| lower-frame filler | table lower right, crate lower left, animal or object lower right at 80-95 % |
| two-shot | heads at x 20-35 and 65-71 %, tops never level; the person in power is higher or larger |
| near-far two-shot | near head 24 %, far head 18 % (rail 47); near 16, far 12 (rail 45) |
| three-shot | hero in the middle and slightly smaller, between two taller people (mirror 5.6: 11.6 against 12.7) |
| group | depth fan: one large person at the frame edge (mirror 4.0: 12.7 %), row in the middle, hero smallest at the vanishing point (5.5 %) |
| foreground crop | a head or shoulder cut by the frame edge, for spying or mocking (mirror 52, jar 5.8, rail 20.7) |

### 4.4 Measured frames

Class letters: MS full = whole body visible. "cut" = feet out of frame. Rail 28.0 read by eye.

| film s | class | who | head W % | head D % | centre x,y % | chin | hat top | feet |
|---|---|---|---|---|---|---|---|---|
| mirror 0.2 | MS full | hero | 32 | 17.8 | 38, 40 | 48 | 28 | 88 |
| mirror 4.0 | WS group | front man | 23 | 12.7 | 21, 45 | 50 | 36 | 79 |
| mirror 4.0 | WS group | hero (depth 3) | 10 | 5.5 | 50, 50 | 52 | 46 | 60 |
| mirror 5.6 | MS 3-shot | hero | 21 | 11.6 | 51, 44 | 49 | 36 | 75 |
| mirror 5.6 | MS 3-shot | left man | 22 | 12.7 | 20, 39 | 45 | 33 | 75 |
| mirror 7.5 | MCU | hero | 35 | 19.5 | 58, 30 | 38 | 17 | 76 |
| mirror 9.0 | CU | hero | 44 | 24.8 | 55, 44 | 55 | 27 | cut |
| mirror 11.5 | MCU 2-shot | mocker | 34 | 19.0 | 27, 47 | 55 | 35 | 97 |
| mirror 11.5 | MCU 2-shot | hero | 30 | 17.0 | 70, 49 | 57 | 38 | 97 |
| mirror 16.2 | MS full | helper | 26 | 14.4 | 33, 45 | 52 | 39 | 86 |
| mirror 18.0 | MS full | helper | 26 | 14.8 | 51, 53 | 58 | 42 | 91 |
| mirror 21.0 | MS full | helper | 27 | 15.2 | 38, 52 | 59 | 39 | 93 |
| mirror 22.5 | MS group | left man | 25 | 14.1 | 18, 47 | 54 | 40 | 87 |
| mirror 24.3 | MS 2-shot | mocker | 25 | 13.9 | 19, 43 | 49 | 34 | 80 |
| mirror 24.3 | MS 2-shot | hero | 21 | 11.9 | 67, 47 | 52 | 39 | 76 |
| mirror 26.0 | MCU 2-shot | mocker | 34 | 19.2 | 25, 55 | 63 | 42 | cut |
| mirror 26.0 | MCU 2-shot | hero | 32 | 18.2 | 65, 62 | 70 | 50 | cut |
| mirror 35.3 | MCU 2-shot | hero | 35 | 19.5 | 22, 58 | 67 | 45 | cut |
| mirror 38.0 | MS 2-shot | hero | 20 | 11.2 | 33, 47 | 52 | 40 | 79 |
| mirror 38.0 | MS 2-shot | clerk | 25 | 13.9 | 71, 46 | 51 | 37 | cut |
| mirror 42.0 | CU | clerk | 48 | 27.0 | 54, 44 | 53 | 27 | cut |
| mirror 47.6 | MS | judge | 25 | 14.1 | 38, 41 | 47 | 33 | cut |
| mirror 52.0 | CU 2-shot fg | hat lady | 39 | 22.2 | 20, 63 | 69 | 50 | cut |
| mirror 52.0 | MCU 2-shot bg | mocker | 32 | 18.1 | 71, 52 | 59 | 39 | cut |
| mirror 59.5 | WS group | hero | 13 | 7.6 | 48, 55 | 58 | 50 | 71 |
| mirror 59.5 | WS group | mocker | 20 | 11.2 | 67, 54 | 58 | 45 | 81 |
| mirror 63.6 | WS group | mocker | 25 | 13.8 | 81, 49 | 54 | 40 | 88 |
| jar 0.3 | MS | hero | 34 | 19.2 | 33, 54 | 61 | 38 | 100 |
| jar 3.6 | MS | hero | 32 | 18.0 | 34, 51 | 58 | 36 | 96 |
| jar 5.0 | CU | hero | 46 | 25.9 | 53, 59 | 69 | 39 | cut |
| jar 5.8 | MCU | emperor | 40 | 22.3 | 50, 44 | 53 | 26 | cut |
| jar 7.0 | WS group | emperor | 20 | 11.2 | 41, 50 | 54 | 40 | 75 |
| jar 13.8 | MS full | emperor | 29 | 16.5 | 68, 52 | 58 | 39 | 94 |
| jar 17.5 | MS full | emperor | 26 | 14.4 | 56, 52 | 58 | 41 | 90 |
| jar 19.5 | MS full | hero | 24 | 13.5 | 25, 56 | 61 | 47 | 90 |
| jar 21.8 | MCU | emperor | 42 | 23.5 | 50, 44 | 53 | 25 | cut |
| jar 26.0 | MS full | emperor | 32 | 18.0 | 44, 45 | 52 | 31 | 90 |
| jar 28.9 | WS | hero | 11 | 6.2 | 50, 57 | 60 | 52 | 71 |
| jar 32.5 | WS | hero | 12 | 7.0 | 53, 57 | 60 | 51 | 71 |
| jar 33.5 | CU | hero | 50 | 27.9 | 25, 73 | 85 | 51 | cut |
| jar 34.6 | MS | hero | 33 | 18.4 | 38, 46 | 53 | 33 | 84 |
| jar 36.2 | WS | hero | 16 | 8.8 | 52, 40 | 44 | 34 | 66 |
| jar 41.0 | MS full | guard 1 | 24 | 13.5 | 58, 58 | 63 | 49 | 90 |
| jar 43.0 | MS full | guard 1 | 28 | 15.6 | 63, 61 | 66 | 50 | 98 |
| jar 45.4 | MS full | hero | 25 | 14.3 | 46, 49 | 55 | 38 | 87 |
| jar 46.4 | WS | hero | 14 | 8.0 | 38, 75 | 77 | 68 | 94 |
| rail 1.2 | MS | hero | 30 | 16.8 | 43, 45 | 51 | 31 | 70 |
| rail 2.2 | MS full | hero | 27 | 15.2 | 57, 43 | 48 | 32 | 76 |
| rail 2.8 | WS | hero | 19 | 10.9 | 49, 53 | 57 | 44 | 80 |
| rail 11.3 | MS full | rich man | 20 | 11.3 | 62, 57 | 61 | 43 | 91 |
| rail 12.8 | WS group | hero | 16 | 9.1 | 85, 49 | 53 | 41 | 75 |
| rail 14.0 | MS full | boss | 23 | 12.9 | 50, 42 | 47 | 31 | 76 |
| rail 15.0 | CU | boss | 47 | 26.6 | 63, 35 | 46 | 13 | cut |
| rail 16.0 | MS full | boss | 24 | 13.6 | 50, 41 | 46 | 29 | 80 |
| rail 20.7 | MS 2-shot | hero | 24 | 13.7 | 33, 50 | 55 | 40 | 87 |
| rail 23.4 | MCU | rival | 33 | 18.8 | 30, 37 | 44 | 21 | 64 |
| rail 28.0 | MS full | rich man | 23 | 13.0 | 49, 41 | 48 | 28 | 82 |
| rail 30.0 | CU in window | boss | 40 | 22.4 | 55, 58 | 66 | 39 | cut |
| rail 37.4 | MS full | hero | 20 | 11.3 | 31, 44 | 48 | 35 | 64 |
| rail 45.0 | MS 2-shot | hero | 29 | 16.2 | 35, 46 | 52 | 33 | 70 |
| rail 45.0 | MS 2-shot | boss | 22 | 12.4 | 66, 36 | 41 | 26 | 68 |
| rail 47.0 | MCU 2-shot | hero | 43 | 24.1 | 22, 35 | 44 | 17 | 68 |
| rail 47.0 | MCU 2-shot | boss | 31 | 17.7 | 68, 25 | 31 | 10 | 66 |

---

## 5. Railroad film against the older study

`rail.mp4` ends at 50.6 s, so nothing after that could be checked.

| # | old claim | result |
|---|---|---|
| 1 | Hard cuts: 0 | **Right.** But 3.73-3.87 is a smoke wipe that hides a change of place. |
| 2 | Dissolves at 11.6, 13.4, 21.7, 26.2, 28.4, 31.2, 35.9, 47.9 | **Right**, all within 0.17 s. |
| 3 | Dissolves last 8-10 f | **Mostly right:** 8, 9, **13**, 8, 9, 9, 9, 9. |
| 4 | Bursts last 8-14 f | **Wrong.** Median 27 f, p10-p90 11-41. The study measured only the fast core: width at half peak is 13.5 f. |
| 5 | Bursts reach 30-75 px/f | **Partly.** Median peak 35, p10-p90 20-64, maximum 106 (36.2 s). |
| 6 | Between bursts: holds that push 0.2-0.4 %/f | **Right on rate** (0.18 / 0.27 / 0.44), **wrong on share.** Push-ins fill only 20 % of the film; bursts and travel fill 51 %. |
| 7 | Caption centre y 70.7 % | **Right** (70.5-70.8). |
| 8 | Half orbit 1.8-3.1 s | **Right:** 1.73-3.07, 41 f, peak 53. |
| 9 | Push through window at 26.2, "same push" into the coach at 28.4 | **Right idea, different size:** ×5.0 in 38 f, then ×6.7 in 41 f with a side pan of 325 px. |
| 10 | Saturation mean 124, value mean 163 | **Plausible:** 129 and 153 on the shorter clip. The missing pale climax explains the direction. |
| 11 | Head about 40 % of body without hat | **Too high as a general rule.** 0.40 only for the hero at 2.2 s; median 0.33, boss 0.31-0.34, rich man 0.27-0.30. |

**Missed by the old study**
- Four arcs in a row with no rest, 13.7-20.3 s (40, 37, 45, 71 f; peaks 26-37 px/f). The whole boss argument is one moving camera.
- The strongest move of the film: 36.2-37.3, macro insert → sweating hero, −91 % scale, 106 px/f.
- Coach rattle, a jolt every 3-5 f (29.5-31.0), and the stomp bump at 44.10.
- Easing (smoothstep family), and that nothing is ever fully still.
- One framing every 1.4 s.
- The dissolve at 21.7 is hidden inside a 66 px/f whip.
- No motion blur on fast interior moves.
- Low angle for threat: horizon at 64-66 %, camera at 0.4 of body height.

**Consequence for the engine.** The older skill says it "stretched" bursts to 14-22 f to be gentler. The real median is 26 f, so 14-22 is *shorter* than the reference. For a gentler look use 26-34 f and cap the peak at 60 px/f.

---

## 6. Menu and template

Default easing **E1** = `cubic-bezier(.37,0,.59,1)`. **E2** = `cubic-bezier(.2,0,.4,1)` (hits early, settles long). **LIN** = constant rate, eased over 4-6 f at each end.

| # | move | when | start framing | end framing | frames | easing | example |
|---|---|---|---|---|---|---|---|
| 1 | Creep push | default under any line | any | 4-18 % tighter | 20-75, 0.18-0.38 %/f | LIN | mirror 39.77 (74 f), jar 3.07 |
| 2 | Creep pull | loneliness, failure, aftermath | MS | hero smaller, more sky | 24-84, −0.3 to −0.36 %/f | LIN | jar 37.17 (84 f) |
| 3 | Step-in | next thought, same person | MS | MCU | 15-38, 1-2.4 %/f | E1 | mirror 6.57, mirror 45.27 |
| 4 | Truck-in | from "everybody" to "him" | WS group | MS 3-shot, hero centre | 22-28, ×1.7-2.3 | E1 | mirror 4.97 |
| 5 | Pull-out reveal | show who is laughing, or the scale | MCU | group WS | 23-27, −32 to −55 % | E2 or E1 | jar 6.07, mirror 10.33, rail 44.10 |
| 6 | Whip-dolly to insert | "this thing here" | MS | macro of the object | 10-13 as a shock, 22-31 normal, ×2.5-6.5 | E1 | jar 0.67, mirror 47.17, rail 37.87, jar 19.70 |
| 7 | Crane up-and-over | status, size, a look into the next space | macro or MS | high WS | 21-54, peak 17-30 (150 once) | E1 | jar 1.90, jar 13.57, jar 33.47 |
| 8 | Lateral pan | a second person or group answers | group A | 2-shot B, hero included | 26-42, 700-1500 px | E1 | mirror 23.57, mirror 50.40, rail 24.43 |
| 9 | Arc / half orbit | danger behind him; argument; show an object all round | MS front | MS other side, new depth | 40-70, peak 26-53 (slow version 6-9 px/f) | E1 | rail 1.73, rail 16.33, jar 8.10 |
| 10 | Push through an opening | from the world into a private place | outside, window at 20-30 % of width | inside, MS or CU | 38-45, ×3.7-6.7 | E2 | rail 26.30, rail 28.60, mirror 48.50 |
| 11 | Lens portal | "what he sees", "inside it" | object with a round opening | opening fills the frame, 9 f dissolve inside | 22-33, ×5.6-12 | E1 | mirror 12.27, mirror 53.93 |
| 12 | Macro pull-back | insert → the person it hurts | macro | MS or MCU | 27-33, about −90 % | E1 | rail 36.23, jar 20.77 |
| 13 | Follow / flight | effort, distance, time passing | behind or beside the runner | arrives in the next scene | 54-125, peak 17-46 | E1 with a flat top | mirror 29.77, mirror 35.67, jar 13.57 |
| 14 | Mechanism follow | cause → effect inside the machine | part A | part B at the moment of contact | 18-35, peak 24-61; bump on contact | E1 | jar 49.90, 52.43, 54.83 |

Accents, not moves: **bump** (2 f, 1-1.5 % scale or 6-10 px, my values) on a hit; **final hold** (25 f under 0.4 px/f; mirror 63.2, jar 64.07).

How to chain them (advice drawn from the above, not separate measurements):
- After a burst, stay slow for 0.5-1.3 s so the joke or fact can be read.
- Never use the same fast move twice in a row, except 9 (argument) and 14 (mechanism).
- Start the move or dissolve 0.05-0.2 s after the first word of the sentence.
- Move toward the thing the line names.
- Change place on a dissolve during a slow phase. Use 10 or 11 when both places are physically linked.

### Template timeline, 65 s

Original beats only; the column "in" says how the shot begins (D = 6-10 f dissolve). 

| s | f | in | move | end framing |
|---|---|---|---|---|
| **0.0** | | | **1 Hook: odd act + claim** | |
| 0.0-1.2 | 36 | - | 1 creep push | MS full, hero already mid-action; prop between hero and lens |
| 1.2-1.9 | 22 | - | 6 whip-dolly to insert | CU of the odd object (fills 60-80 % of width) |
| 1.9-2.8 | 26 | - | 1 creep push | same insert, one small thing moves |
| 2.8-3.7 | 26 | - | 5 pull-out reveal | WS group: everybody stares or laughs |
| 3.7-4.7 | 30 | D | 1 creep push | new location or time, WS group in a depth fan |
| 4.7-5.5 | 25 | - | 4 truck-in | MS 3-shot, hero in the middle |
| 5.5-6.6 | 34 | - | hold (0.05 %/f) | same, a gesture plays |
| 6.6-7.5 | 26 | - | 3 step-in | MCU hero |
| 7.5-9.0 | 45 | - | 1 creep push | MCU hero says the claim; bump on the key word |
| 9.0-10.0 | 30 | - | 8 lateral pan | MCU 2-shot, mocker enters large on one side |
| **10.0** | | | **2 World and stakes** | |
| 10.0-12.1 | 64 | D | 9 slow arc | WS, object or place seen from two sides |
| 12.1-13.2 | 31 | - | 1 creep push | CU detail of the object |
| 13.2-14.2 | 31 | - | 7 crane up-and-over | high WS, scale of the world |
| 14.2-15.5 | 40 | - | 9 slow arc | same, crowd or machines move |
| 15.5-16.5 | 28 | D | 5 pull-out reveal | MS full, rival or boss in his own set |
| 16.5-18.0 | 46 | - | 1 creep push | MS to MCU rival |
| **18.0** | | | **3 First test, nothing happens, first laugh** | |
| 18.0-19.3 | 40 | D | 1 creep push | MS full, hero with the object |
| 19.3-20.4 | 31 | - | 6 whip-dolly to insert | macro on the working part |
| 20.4-21.0 | 20 | - | hold | macro, the small event |
| 21.0-21.9 | 27 | D match | 12 macro pull-back | new place, starts on a same-shape object, ends on MCU boss |
| 21.9-22.9 | 30 | - | 1 creep push | MCU boss, dead-pan |
| 22.9-23.8 | 26 | - | 8 lateral pan | MCU 2-shot |
| 23.8-25.5 | 50 | - | 1 creep push | joke line, nobody but the mouth moves |
| 25.5-27.0 | 46 | D | 3 step-in (reverse) | MS full, group laughs |
| **27.0** | | | **4 Low point** | |
| 27.0-29.0 | 60 | D | 2 creep pull | WS, hero small, 6-9 % head |
| 29.0-30.6 | 49 | - | 13 follow (slow) | MS full walk |
| 30.6-31.9 | 38 | D | 9 slow arc | WS night or new season |
| 31.9-33.0 | 33 | - | 7 crane (tilt down) | CU of the object, then hero behind it |
| 33.0-34.0 | 30 | - | hold | silence before the turn |
| **34.0** | | | **5 Turn: the sign** | |
| 34.0-34.8 | 24 | D | 3 step-in | CU: the sign happens |
| 34.8-36.7 | 56 | - | 13 follow travel | hero runs or acts, camera leads him |
| 36.7-37.3 | 20 | - | 1 creep push | MS 2-shot at the counter/gate |
| 37.3-38.2 | 26 | - | 4 truck-in | MCU hero, stakes line |
| 38.2-39.0 | 24 | - | hold | reaction |
| **39.0** | | | **6 Second laugh (the wrong joke)** | |
| 39.0-39.8 | 25 | D | 3 step-in | MCU 2-shot, mocker near, hero far |
| 39.8-42.2 | 70 | - | 1 creep push | locked joke shot |
| 42.2-43.1 | 27 | - | 8 lateral pan | recentre on the listener |
| 43.1-45.0 | 58 | - | 1 creep push | MCU listener, no words |
| **45.0** | | | **7 Mechanism** | |
| 45.0-45.7 | 22 | D inside | 11 lens portal | through the object into its inside |
| 45.7-46.9 | 34 | - | 3 step-in | cutaway, whole mechanism |
| 46.9-48.0 | 35 | - | 14 mechanism follow | part A swings |
| 48.0-49.0 | 30 | - | 9 slow arc | A meets B |
| 49.0-50.0 | 29 | - | 14 mechanism follow | A hits B, bump |
| 50.0-50.7 | 20 | - | 1 creep push | B, macro |
| 50.7-51.3 | 18 | - | 14 mechanism follow (tilt) | B drives C |
| 51.3-52.5 | 36 | - | 1 creep push | C, the visible result |
| 52.5-53.7 | 38 | D | 3 step-in | rule stated: one = small |
| 53.7-54.8 | 31 | - | 7 crane / long pan | from the far cause to the object |
| 54.8-56.1 | 40 | - | 9 slow arc | object, all parts act |
| 56.1-57.0 | 27 | - | 5 pull-out reveal | scale of what is coming |
| **57.0** | | | **8 Payoff and last look** | |
| 57.0-59.2 | 66 | D | 1 creep push | WS group, the room still laughs |
| 59.2-60.1 | 26 | - | 4 truck-in | MS group, sound arrives, faces change |
| 60.1-62.0 | 58 | - | 1 creep push | same, one by one they stop |
| 62.0-62.8 | 24 | - | 3 step-in | hero does one small gesture |
| 62.8-65.0 | 66 | - | hold, last 25 f under 0.4 px/f | final tableau, hero centre |

Check against section 1.6: 1950 f; hold 8.9 %, slow 37.0 %, drift 24.5 %, fast 29.5 %; 20 fast moves (one every 3.2 s, the calm end, close to jar); 13 transitions; 55 segments. For a rail-like version turn four of the drifts into move 9 at peak 26-35 px/f.

## Limits

- Field of view for jar, and camera heights, are estimates.
- Horizon values for jar are hand readings.
- The rail film is a screen recording; its phone overlay (0-0.7 s and 49.3-50.6 s) may disturb a few frames, and its last 15 s are missing.
- "Framing" counts depend on my rule (new composition after a move, dissolve or portal); a stricter rule would give fewer, longer shots.
