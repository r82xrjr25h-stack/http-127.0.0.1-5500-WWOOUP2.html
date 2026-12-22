# 02 – jar.mp4, frame forensics

> Study notes. Script, image and data files named below that are not in this skill were working files and are not needed.

**Contents:** 0. The film in ten numbers · 1. Shot list · 2. Transitions · 3. Set inventory · 4. Mechanism, 48.0–60.3 s · 5. Night and dread, 32–48 s · 6. The 10 craft ideas to imitate (grammar only) · 7. Limits of this report


720x1280, 30 fps, 1945 decoded frames, 64.83 s. Every frame was extracted; transitions were stepped frame by frame, everything else every 2–3 frames.

**Frame numbers.** `f` = my extracted file number (`research/jar/f/NNNN.jpg`). Time = f/30. The cam.json index is f−1, so other reports that use cam.json index/30 read one frame (0.03 s) earlier.
**Camera numbers.** px are at 720 px width, per frame. Positive ty = picture moves down (camera tilts or cranes up). "x3.55" = accumulated zoom over the move.
**Marks.** (eye) = judged by eye. (guess) = interpretation. Everything else was measured.

## 0. The film in ten numbers

| Fact | Value |
|---|---|
| Hard cuts | **1** (f92→93, 3.10 s) |
| Dissolves | 16: thirteen at 6–8 f, two at 8–9 f, one long at 16 f. Plus 1 smoke wipe and 1 fog dissolve |
| Continuous camera flights used instead of a cut | 11, each 11–35 f, ease-in-out, peaks up to 213 px/f or 33 % zoom/f |
| Distinct locations | 14 sets plus 3 macros |
| Camera state by share of frames | dead still 17 %, slow drift (under 4 px/f and 1 %/f) 46 %, medium 30 %, fast (over 20 px/f or 5 %/f) 6.6 % |
| Longest takes without a dissolve or cut | Jar inside 48.7–55.5 s (6.8 s) and jar orbit 7.60–13.43 s (5.8 s). No person in either: the object holds the screen |
| Impact punches (1-frame zoom pop) | 4 clear: 1.77, 19.00, 46.83, 47.20 s. 1 weak: 36.07 s |
| Camera shake | 1 only: 39.03–39.87 s, ±3 px |
| Head position | centre usually 42–60 % of height; caption line at about 70 % |
| Caption changes | about 170 (automatic count), one every ~11 f |

**Impact punch recipe (measured, use it).** One frame of zoom-in, then a decaying return: f1405 is +5.8 %, then −1.3, −1.1, −0.95, −0.8, −0.65, −0.5, −0.4, −0.3 …, back to base in about 10 f. Small hits use +3.4 % (f53 jaw clamp, f570 ball lands), big hits +5–6 % (f1405 tower lands, f1416 start of the crash push). Every punch is within 0.07 s of a percussive onset in aud.json.

## 1. Shot list

Look: 3D sets with painted textures and thin ink lines. Characters are flat billboards: white potato head, stick arms, thick outline. "Head" = head top to chin in % of frame height; w = head width in % of frame width.

| Time (frames) | Place | Framing | Camera | Character: body, hands, face, and the word | Life, props, gag | Light |
|---|---|---|---|---|---|---|
| **0.00–0.70** (0–21) | Throne hall | Medium-full, eye level. Inventor left third, jar right, frog bottom right. Head 43–62 % (bun from 38 %), w 35 % | Creep x1.06 over 20 f | Arm already out, ball held in dragon's mouth. Half-lidded smug side-eye. Blink f10, second blink f13–14, eyes pop to big ring eyes f15 on "bronze" | Brazier flames, tiny guard's halberd, curtain, rose window. Starts mid-action: no establishing shot | Violet ambient, warm brazier from left behind |
| 0.70–1.03 (21–31) | same | → macro | Crash push x3.55 in 11 f, peak 25 %/f at f26, pan 59 px/f at f27. Background already defocused | Inventor slides out left, arm stays | Head goes past at frame edge | same |
| **1.03–1.93** (31–58) | Dragon macro | Dragon fills 5–80 % of height | Near hold x1.05. **Punch +3.4 % at f53** | Black stick hand lets go and withdraws f41–43 on "a dragon's". Jaw clamps f53→54 on "mouth" | Star glint on tooth f54–58, runs to the eye | Gold key, blurred candelabra |
| 1.93–2.67 (58–80) | same | → over the lid | Crane up about 1190 px, left about 530 px, x≈0.2, 23 f | none | Jar shoulder and lid wipe through frame | same |
| **2.67–3.07** (80–92) | Throne seen over jar lid | Long. Lid defocused, bottom 40 %. Three heads 45–55 %, w 15 % | Dead hold, 11 f | Emperor frowns, left guard moustache frown, right guard smirk. "and told the emperor" | The listener is seen from behind the threat | Warm red niche |
| **3.10–4.67** (93–140) | Hall, inventor | Medium. Head 40–58 % | After the hard cut, creep x1.17 over 47 f | "if": half-lid, finger up. "this ever": hand drops, points at dragon. Blink f109, ring eyes f111. "falls": half-lid, mouth wide f121–123. "out": angry brows and ring eyes. "run.": sweat drop | **Ghost ball**: translucent tan disc drops from jaw to frog f121–130 (9 f) as the arm sweeps down, stays in the frog as a dot. The rule is drawn inside the shot | violet/grey |
| 4.67–5.23 (140–157) | same | Closer, head 40–59 % | Whip-truck 152/126 px in 11 f, peak 36 px/f. Hold 5 f | Flips to face the other way, arm flung back, sweat drop now on the other side | Radial white speed lines f143–155 | Slightly yellower |
| 5.23–5.77 (157–173) | hall → throne | flight | Over the inventor's head, past jar and dragon: x2.9, 615 px down, peak 213 px/f and 33.5 %/f at f160, 16 f | none | Dragon and jar rush past as foreground | cools then warms |
| **5.77–7.40** (173–222) | Throne | Medium close: head 33–54 % (hat from 25 %), w 42 %. Guards cropped at both edges | Hold 10 f, pull x0.53 over 23 f (peak −5.5 % at f191), hold 16 f | Deadpan, blinks f174–175, f178. "burst": eyes shut, cheeks puff f182, laughs f184. Pull-back reveals left guard already crying with laughter, right guard bulging ring eyes and red cheeks f186–193, cracks f194 on "out". Emperor doubles over f193–199. Tears | Reaction ladder: one holds, one cracks, one already gone | Warm red, sat 127 |
| **7.60–13.43** (228–403) | Jar orbit | Starts low and close, rises to high 3/4 by ~10.0, ends on frog mouth | Orbit f228–310 (299 px side, roll 21° in the tracker), ease f310–328, near-hold 10.3–11.0, push x1.13 at 11.0–11.5, tilt down from dragon to frog 12.2–13.2, peak 20 px/f, settle | No people | Each phrase gets its object: "eight dragons", "bronze jar", "ball", "open mouth" | Darkest hall, val 97. Warm key top left, thin white rim right |
| **13.57–15.0** (407–450) | Balcony, day | Emperor medium-full at x 68 %, head 39–55 %, w 31 % → he sinks to the bottom edge (head centre 90 %, w 18 %) | Crane up and back x0.73 in 45 f, peak 20 px/f | Closed-eye smug smile, arm sweeps out f430–445 on "biggest army" | Army in blocks, red runner, flags. Blurred banner and urn left, gargoyle right | Cool noon, val 182 |
| 15.0–15.9 | same | Extreme wide | Dead hold 15 f | Tiny at bottom | Flags wave | same |
| **15.9–17.8** (477–534) | same | Same path back to the start framing | x1.31 over 50 f | Half-lid deadpan, "a jar." with hand raised | – | same |
| **18.03–19.60** (541–588) | Hall, "Weeks later" | Medium-wide. Head 56–68 % asleep, 49–62 % standing, w 23 % | Creep x1.05. **Punch +3.4 % at f570** | Asleep sitting. Ball lands: jolts awake f570–572, ring eyes f572, stands, grid-teeth grimace on "but nothing" | Time signs: stubble, cobweb dragon→shoulder, pigeon nesting on the bun, dusty sunbeam. Tooth sparkle f556, ball out f558–560, lands f569, white impact dashes f570–576. Bird leaves f572–584. Courtier walks in f556–568 and stares. Guard peeks round jar. Feather sinks from f586 | Cool, one sunbeam |
| 19.60–20.37 (588–611) | same | → frog mouth | Push x5.35 in 24 f, peak 13.5 %/f and 57 px/f at f604 | Face turns sly half-lid f598–601 as it leaves left | Ball sits copper in the frog | – |
| **20.57–20.83** (617–625) | Wine macro | Bowl fills width | Creep x1.07 | Deadpan emperor reflected pink in wine | Fly lands f618–623, makes **no ripple** (the caption says "Not even a ripple") | Deep purple |
| 20.83–22.5 (625–675) | Throne | Head 34–51 %, w 45 % | Pull x0.09, peak −16.5 % at f634, then long ease. Hold with creep x1.08 | Goblet in hand, blink f655–657, hat tilts up on "Now" | Bokeh dust | Purple → cream-red |
| **22.70–24.03** (681–721) | Feast table | Medium-wide. Heads 39–49 %, w 20 % | Slow pull x0.91, side drift 50 px | Green-hat courtier holds a laugh (ring eyes, sweat), cracks f685. Left courtier rocks f695, **falls backwards off the bench f699–709** on "even harder", keeps laughing lying down | Goose, candle, goblets. Tiny emperor laughing far behind. Dragon head slides in left | Candle, warm |
| **24.20–26.83** (726–805) | Throne | Emperor full figure, head centre 42–44 %, w 25→33 % | Push x1.32 over 44 f, dead hold 34 f | Laughing with tears. Laugh stops dead f736–739 on "called", side-eye f745, leans forward f748–751, mouth flaps per word, raises goblet and winks f790–796 on "toy" | The hold is the punchline: only the face moves | Red, sat 147 (highest of the hall) |
| **27.03–28.0** (811–840) | City gate | Frontal, symmetrical wide. Inventor head ~57 %, w 12 % | Pull x0.80 over 24 f, hold 7 f | Two guards in the arch toss the inventor: up f812, apex f821, lands f831 in a dust puff, sits glum | Two bystanders ring-eyed. Cat on crate, hen, poster board, stall awning | Soft day, val 178 |
| 28.0–29.63 (842–888) | same | same | Push x1.20 over 46 f, near constant 0.4 %/f | Bystanders laugh from f837–841 on "out of". Right one grows, head 54 % | Jar on cart rolls out behind from f831. Doors shut f867–873 on "and all" | same |
| **29.87–31.73** (896–952) | Sunset hill | Profile silhouette. Inventor small right, head 48 %, w 7 % | Crane: picture sinks 275 px in 54 f, roll 4.4°, x0.93 | Hauls rope, leans, stops, leans | Tilted cart with jar, giant sun and god rays, birds. Bottom 35 % near-black: clean caption zone | Backlit, +68 warm |
| **32.00–33.03** (960–991) | Dusk camp | Wide. Head 53–60 %, w 14 % | Creep x1.08 | Sits by fire with plate, glances aside, blink on "alone" | Spare robe on a line, cauldron, tent, vegetable bed, watering can, swing, windmill: months told by props | +86 warm, warmest |
| **33.27–37.17** (998–1115) | Night camp | Close, head 62–86 %, w 52 % → full figure, head centre 39 %, w 17 % | See section 5 | See section 5 | See section 5 | −88 warm, bluest |
| **37.40–39.03** (1122–1171) | Portcullis, from inside | Wooden bars across full frame. Inventor far, head 57 %, w 6 % → slams into bars, head 47–63 %, w 38 % | Slow widen x0.82 over 53 f, side drift −81 px | Runs up the path with lantern f1119–1160, teeth grimace on "screaming". Hits the bars f1161–1170 | Sleeping pig, puddle, thatched village, moon, zigzag path | Blue with two torches |
| **39.03–40.43** (1171–1213) | same | same | **Shake**: whole frame ±3 px sideways, period 5.3 f (5.7 Hz), f1171–1196, then hold x0.97 | One eye hidden by a bar, sweat drop, hands on bars. Mouth opens on "everyone", again on "get out." | The bars rattle with the frame | same |
| **40.60–41.0** (1218–1230) | Wall walk, from above | Medium. Near guard head 52–62 %, w 26–30 % | Hold | Dot eyes, mouth flaps, "Hey, it's" | Parapet, lit door | Moon blue-violet |
| **41.0–43.57** (1230–1307) | same | → second guard, w 20→30 %, head to 62 % | Dolly past the first guard x1.58 in 32 f, then creep x1.08 | First guard's arm shoots up f1232–1240 on "the toy". Second: smirk, side-eye, mouth open on "frogs" and "hungry", closed-eye grin f1298 after "again?" | One shot, two speakers, no cut | same |
| **43.77–45.97** (1313–1379) | Night road | Head 42–55 %, w 23→27 % | Almost still, x0.96 over 65 f | Walks at camera, lantern swings, one head bounce about every 18–20 f, 1–2 % of height (rough). Wavy frown, eyes close f1368 on "the hill." | Two tiny guards still laughing on the battlement (62 % and 82 % x, 27 % y) | Blue, pink lantern |
| **46.23–47.20** (1387–1416) | Morning camp from behind | Inventor lower left, head 71–77 %, w 15 % | Still. **Punch +5.8 % at f1405** | Turns to us: ring eyes f1385, blink, grid teeth f1394–96. Turns back f1398 | Castle already half ruined. Last tower tips f1398–1404 (6 f), lands f1405 on "the palace", dust column f1406–1412, dust wave over the fields, birds f1418+ | Peach backlight, val 183 |
| 47.20–48.0 (1416–1440) | → Rubble | Long | **Punch +5 % at f1416**, crash push x2.07 and 461 px down in 12 f, peak 97 px/f at f1423. Hold | Leaves frame at the bottom | Stone chunks hang in slow motion | Brightest, val 230 |
| **48.0–60.3** | Mechanism | see section 4 | | | | |
| **60.3–61.5** (1810–1846) | Morning camp, jar | Jar full height, four dragons in view | Push x1.76 in 27 f, peak 4.9 %/f | No people | First single ball f1808–1816, all others f1824–1838. Dust puffs at jar base from f1838, cracks shoot towards camera f1841–1848 | +65 |
| **61.5–62.3** (1846–1868) | Cobbled street, ruined town | Low wide | Long dissolve, then ground sinks away | none | Glowing crack zigzags to the ruin | +61 |
| **62.3–64.83** (1868–1945) | Cut-away earth | Town at 25–40 % height, strata below | x0.87 over 53 f, settles, **dead hold last 20 f** | none | Glow climbs the crack to the ruin by f1870. Cellar with amphorae, well shaft, geode, fossil lizard in the strata. Glow pulses | +56, saturated strata |

**Faces.** The face set is small: half-lid, ring eyes, closed arc, dot eyes; flat, grid teeth, wavy frown, open flap. Swaps are 1–3 f, no slow morphs. A blink usually hides the swap to a bigger expression (f13–14 → f15; f109 → f111).

## 2. Transitions

| # | Frames (time) | Type, exact |
|---|---|---|
| 1 | f21–31 (0.70–1.03) | In-set crash push, 11 f, x3.55. Subject sharp, background defocused |
| 2 | f58–80 (1.93–2.67) | Crane over the jar, 23 f |
| 3 | **f92→93 (3.10)** | **Only hard cut.** Back to the first angle, on "if" |
| 4 | f140–151 (4.67–5.03) | Whip-truck inside the shot, 11 f, speed lines |
| 5 | f157–173 (5.23–5.77) | Fly-through hall → throne, 16 f |
| 6 | f183–206 (6.10–6.87) | Reveal pull-back, 23 f |
| 7 | f222–228 (7.40–7.60) | Dissolve 7 f, 50 % at f225: throne → jar |
| 8 | f404–411 (13.47–13.70) | Dissolve 8 f, 50 % f407: frog → balcony |
| 9 | f534–541 (17.80–18.03) | Dissolve 8 f, 50 % f537: balcony → hall, weeks later |
| 10 | f588–611 (19.60–20.37) | Push into the frog's mouth, 24 f |
| 11 | f611–617 (20.37–20.57) | **Match dissolve** 7 f while the push still runs, 50 % f613: ball in round mouth → face in round bowl |
| 12 | f625–660 (20.83–22.0) | Pull-out from macro, ~26 f fast plus ease tail |
| 13 | f675–680 (22.50–22.67) | Dissolve 6 f, 50 % ~f677: throne → feast |
| 14 | f721–726 (24.03–24.20) | Dissolve 6 f, 50 % f723: feast → throne. Emperor laughs on both sides |
| 15 | f805–811 (26.83–27.03) | Dissolve 7 f, 50 % ~f807: throne → gate |
| 16 | f889–896 (29.63–29.87) | Dissolve 8 f, 50 % f892: gate → sunset hill |
| 17 | f952–960 (31.73–32.00) | Dissolve 8–9 f, 50 % f956: hill → camp, sun to sun |
| 18 | f991–998 (33.03–33.27) | **Match dissolve** 8 f, 50 % f994: sun (40 %, 16 %) → moon (40 %, 12 %) |
| 19 | f1115–1122 (37.17–37.40) | Dissolve 8 f, 50 % f1118: camp → portcullis |
| 20 | f1213–1218 (40.43–40.60) | Dissolve 6 f, 50 % f1215: portcullis → wall walk |
| 21 | f1230–1262 (41.0–42.07) | Dolly past guard 1 to guard 2, 32 f |
| 22 | f1307–1313 (43.57–43.77) | Dissolve 7 f, 50 % f1310: wall → road |
| 23 | f1379–1387 (45.97–46.23) | Dissolve 8–9 f, 50 % ~f1382: night → gold morning |
| 24 | f1416–1428 (47.20–47.60) | Punch + crash push to the ruin, 12 f |
| 25 | f1440–1470 (48.0–49.0) | **Smoke wipe**: tilt-up/push accelerates (22→35 px/f, 1.2→2.3 %/f) into the smoke column. Smoke fills frame f1456–58, interior 50 % at f1460, veil gone ~f1470 |
| 26 | f1645–1671 (54.83–55.70) | Tilt up the rod, tan fog f1660–66, **match dissolve** f1666–71: round porthole lands on the dragon's snout |
| 27 | f1749–1755 (58.30–58.50) | Dissolve 6–7 f, 50 % ~f1751: jar → mountain, jaw tip lands on the peak |
| 28 | f1777–1810 (59.23–60.33) | One unbroken fly-back mountain → jar, 33 f, x0.21, about −1130/−880 px |
| 29 | f1846–1861 (61.53–62.03) | Long dissolve 16 f, 50 % f1853: cracks in grass → glowing crack in cobbles |
| 30 | f1857–1870 (61.90–62.33) | Street sinks and the cut-away face rises from the bottom edge: 0 % at f1857, about 25 % of height f1860, 37 % f1862, 45 % f1864, settled by f1870 |

### The ten pan bursts, stepped at 30 fps

| cam.json time | What it is |
|---|---|
| **0.77** | f21 starts, f25–26 zoom peak 25 %/f, f27 pan peak 59 px/f, f31 stop. Inventor slides out left, dragon head stays sharp. Candelabra and curtain turn to soft discs. No streaks |
| **1.93** | f58 slow lift, f62–70 fast (peak ~153 px/f at f66), dragon spines leave at the bottom, grey jar wall fills the lower half, then the lid. From f71 drift left and pull, f80 stop with the throne sharp and the lid soft |
| **4.73** | f140 start, f145 peak 36 px/f, f147 zoom −4.7 %, f151 stop. Body flips to face the other way during the move. Speed lines hide the swap |
| **5.27** | f157 start, f160 peak 213 px/f with +33.5 %. f159–166 the frame is uniformly soft (heads are round blobs, not streaks): it reads as a **focus pull** more than directional motion blur. f167–173 ease in, sharp on the emperor |
| **19.97** | f588 slow, f600–607 above 10 %/f, f604 peak 13.5 % and 57 px/f. Fully sharp. The frog's mouth stays on the path, inventor exits left |
| **20.9** | f625 start, f634 peak −16.5 % with 69 px/f. Robe and seat are defocused with bokeh, bowl sharp, then focus travels to the face. f651–660 long ease |
| **47.3** | f1416 punch, f1418–1426 push, f1423 peak 16 % and 97 px/f. Sharp on every frame. Camp drops out at the bottom, birds cross |
| **48.43** | f1440 → f1458 accelerating tilt into smoke. No deceleration: the fastest frame is the one hidden by smoke. The new set starts already pushing |
| **54.93** | f1645 start, f1650 near rod leaves at the bottom, f1651 bob gone, f1654 peak 59 px/f, light shafts fade f1649–53, f1660 fog, f1671 dragon. Sharp |
| **59.3** | f1777 start, f1788 peak 86 px/f, f1794 zoom peak −8.3 %, f1810 stop. Fields, trees and castle pass as layers. Sharp |

**Blur rule.** Only the hall flights and the wine macro are soft (defocus). Every other fast move was sharp on the peak frames I opened (f602, f1423, f1586, f1653, f1786). A renderer does not need motion blur for this look; ease-in-out matters more.

**Do not copy.** f1169→1170: lantern and its pink light vanish in one frame. f1257→58 and f1263→64: pink light on the wall pops off in two steps. These are render errors.

## 3. Set inventory

Palettes: k-means on each scene with the caption band removed, most common first.

| Set | Depth layers, near → far | Light direction | Palette | Ink |
|---|---|---|---|---|
| **Throne hall** | Carpet and frog / inventor, jar / brazier, candelabra, columns / steps, throne niche, curtain / rose window, stone arches | Cool violet ambient; fire from left behind; cool rim right | #5E5364 #28263F #4A3A44 #7E747D #A49999 #845945. Accents: robe #5880C3, sash #E0AB4F, curtain #B26667 | Characters thick; furniture medium; stone joints thin |
| **Throne niche** | Carpet steps / emperor, guards / throne / red patterned wall, side curtains | Frontal warm, edges fall off | #6D3729 #451D18 #2B2A44 #A24F3C #A28A7C #F7E6DC. Robe #2A1E40, sash #D72C2D | Gold carving has fine lines |
| **Jar orbit** | Frogs / dragons / jar body / dark hall | Warm key top left on jar, thin white rim right | #424050 #1E1B32 #3A2E35 #614A3A #AA9578 #E2C38D | Thin on jar, dragons have fine scale lines |
| **Balcony** | Blurred banner and urn left, gargoyle right / emperor, balustrade / army blocks, red runner / walls / sky | High frontal noon, haze left | #D7E2F6 #C4BCB9 #95C3F2 #71595E #6C293F #32223E | Balustrade medium; army thin to none; sky none |
| **Wine macro** | Bowl / robe / seat buttons, both soft | Warm spark on bowl rim | #23203B #443845 #655964 #9D7177 #431015 #884436 | Bowl only |
| **Feast** | Bench, table corner / courtiers / column, banners / throne far | Candle on table, brazier left | #423544 #625150 #947056 #643B29 #BA9C76 #F6E2AE | People thick, far emperor thin |
| **City gate** | Cart ruts / bystanders, stalls, hen / arch, towers / street and houses through arch / sky | Soft day from upper right | #C7B09B #AE8C5F #E2D2BC #999698 #504146 #A12E31. Sky #6795CC, grass #7A8849 | Stone joints thin, everything lined except sky |
| **Sunset hill** | Black hill edge / cart, inventor / clouds / sun | Behind the subject | #2C0E28 #FFC798 #FAA28E #EA7982 #FFF5C6 #5A2838 | Silhouette replaces ink; pink rim right |
| **Dusk camp** | Grass / fire, props / tent, laundry, windmill / fields / castle / sun | Sun behind, top left; fire below | #94633A #56482E #D58460 #F5A37D #BC6C70 #FEDBAE | Props and trees thick, castle faint |
| **Night camp** | Daisies, branch with swing / inventor, jar, frogs / fields / lit castle / moon | Moon upper centre-left; blue ambient, pink-violet fill | #1E4BB8 #4A4C90 #21366D #616CD4 #252144 #E6CFF5. Jar #5968C8/#2C306C | Dragons and frogs get heavier dark lines here |
| **Portcullis** | Bars / stone arch, torches / inventor / village, pig, puddle / hill path / moon | Two torches at the sides, moon behind | #423D64 #5C5786 #6A4953 #916F7C #5874D8 #DAB4D1. Torch #FFE0B1 | Bars medium with rivets; wall joints bold |
| **Wall walk** | Parapet / guards / tower door / night land | Moon, warm door behind | #66548F #2B5CCA #313D74 #866CA5 #331839 #A08CD4. Door #FED679 | Thick on people, thin on stone |
| **Night road** | Pebbles / inventor / road / lit gate, battlement guards | Moon plus lantern in hand | #4B4884 #605FA2 #352D60 #8177B8 #183A9D #E6BCD8 | Far wall thin |
| **Morning camp / ruin** | Grass / inventor, tent, jar / fields / wall, ruin / smoke, mountain / sun | Sun behind, left | #F3BE8C #C9A26F #988E50 #986A5B #74763D #FDE5B7. Rubble #F6BB8E #E7A578 #A36574 | Trees thick, smoke none, ruin thin |
| **Jar inside** | Near rod / bob / other rods / plank wall / portholes | 8 shafts from portholes, warm glow under the bob | #8F7163 #464252 #A9826A #6B5550 #D09F78 #F6DD95 | Thin dark line plus yellow edge light on every moving part |
| **Mountain** | Trees / fields / two peaks / clouds | Sun low right (eye) | #F9B084 #F09A72 #C79293 #D8A395 #A57C98 | Peaks thin, sky none |
| **Cut-away earth** | Strata wall / street / town, ruin / sun, smoke | Sun behind left, glow from the crack | #EEAA92 #D28B94 #421348 #AD5D54 #FFD8B4 #5E3A7A. Strata: violet #654799, red #BF4737, teal #587F8B, cream #E1B291 | Strata edges thin, houses medium |

**Outline widths (eye, at 720 px):** characters 8–12 px dark brown-black in medium shots; limbs one thick stroke; props 3–6 px; set edges and joints 1–3 px. No line on sky, sun, cloud, smoke, dust, bokeh. Blurred foreground objects lose their lines.

### Light arc

| Time | Scene | Brightness (val) | Warmth (R−B) | Saturation |
|---|---|---|---|---|
| 0–3.1 | Hall | 140 | +34 | 83 |
| 3.1–5.3 | Hall, warning | 119 | +4 | 70 |
| 5.5–7.4 | Throne, laughter | 124 | +40 | 127 |
| 7.6–13.4 | Jar | **97** | +18 | 89 |
| 13.7–17.8 | Balcony noon | 182 | −4 | 59 |
| 18.0–20.3 | Hall, weeks later | 117 | +5 | 77 |
| 20.6–22.5 | Wine, throne | 123 | +56 | 137 |
| 22.7–24.0 | Feast | 117 | +39 | 96 |
| 24.2–26.8 | Throne | 113 | +53 | 147 |
| 27.0–29.6 | Gate, day | 178 | +48 | 86 |
| 29.9–31.7 | Sunset | 177 | +68 | 123 |
| 32.0–33.0 | Dusk | 172 | **+86** | 132 |
| **33.3–37.1** | **Night** | 153 | **−88** | **159** |
| 37.4–40.4 | Portcullis | 127 | −25 | 107 |
| 40.6–43.5 | Wall | 157 | −70 | 138 |
| 43.8–45.9 | Road | 152 | −60 | 132 |
| 46.2–47.3 | Morning | 183 | +75 | 108 |
| 47.6–48.4 | Rubble | **230** | **+99** | 110 |
| 48.8–55.0 | Jar inside | 136 | +46 | 92 |
| 55.1–55.3 | Upper wall | 88 | −3 | 50 |
| 55.7–58.3 | Dragon outside | 156 | +65 | 110 |
| 58.5–59.2 | Mountain | 226 | +91 | 104 |
| 60.0–61.3 | Camp | 158 | +65 | 111 |
| 61.5–62.0 | Crack | 189 | +61 | 98 |
| 62.3–64.8 | Cut-away | 183 | +56 | 120 |

Three blocks: **palace mockery** (dark, red and violet, broken once by the noon balcony, 0–27 s) → **one outdoor day-to-night fall** (27–46 s) → **golden morning for truth and explanation** (46–65 s). Night is bright (val 153), only blue: faces never go dark. Disaster is shown in the prettiest light of the film.

## 4. Mechanism, 48.0–60.3 s

12.3 s, 19 % of the film. It comes **after** the disaster, so the question "how did it know?" is already open.

**How the inside is shown.** No cut-away outline and no x-ray. The camera flies into the smoke of the ruin and comes out inside the jar as if it were a room: plank walls, floor, rivets, eight round windows. The windows are the dragon necks.

**Colour code, one colour per job:**

| Part | Colour |
|---|---|
| The thing that moves first (bob) | copper-orange #EE8F3B / #D48C3E, bands #E1A951–#F9CA7A |
| The thing that gets pushed (8 sleeves) | lemon brass #FAD967 / #F7B84F |
| Contact points (ball tips, elbows) | darker copper balls |
| Passive links (shaft, rods) | near-black iron |
| Everything that does not matter (wall, floor) | taupe #A47C69, navy shadow #383F52, low saturation |
| The exits (portholes) | cream-white #FEF8D4, brightest spots |

**Steps:**

| Step | Frames | Length | Words | Picture and camera |
|---|---|---|---|---|
| A Reveal | f1460–1498 | 38 f | "Inside the jar hung a heavy" | High oblique view down, bob centred. Push x1.29 for 18 f, hold 16 f |
| B Orbit | f1499–1533 | 34 f | "pendulum with a rod" | View rises to near top-down and rolls about −74° (peak −5.2°/f at f1516), x0.81. All 8 rods appear as a clock face: count without a number |
| C Second turn | f1543–1573 | 30 f, after a 12 f hold | "pointing at each dragon," | Roll −22° in 17 f, hold with x1.07. The turn itself "points" rod after rod |
| D Dive | f1573–1601 | 28 f | "The slightest nudge" | Drops from top view to beside the bob. One rod tip faces the bob with a **visible gap** |
| (still) | f1601–1610 | 9 f | "and the" | Hold. Small spider with white eyes hangs on a thread in front of the bob |
| E Push | f1610–1643 | 33 f | "pendulum swung into a rod." | Spider zips up f1614–1618: shows the first tremor. Bob drifts right, **contact about f1615–1620** (eye), copper tip pressed down and out f1620–1642. Camera pans with it, 10 px/f at most |
| F Follow | f1643–1660 | 17 f | "The rod" | Elbow of the next rod kinks f1641–1650, camera climbs its iron rod to the porthole, x1.74. Sat 92→50, shafts go out: everything but the rod and the white disc is removed |
| G Match | f1660–1671 | 11 f | "snapped" | Fog, disc → dragon snout |
| H Outside | f1671–1748 | 77 f | "the dragon's jaw open and the ball dropped." | Hold 27 f, tilt down 291 px in 40 f with x0.72, hold 11 f. Ball slips f1717–1722, free fall f1723–1732, in the frog f1733 on "dropped." |
| I Meaning | f1755–1810 | 55 f | "One ball meant a nudge from far away." | Rockslide on a distant peak starts f1769, then the 33 f fly-back to the jar |
| J Scale-up | f1808–1838 | 30 f | "All eight meant the" | One ball f1808–1816, then push and the rest f1824–1838 |

**Rhythm:** 30–38 f per step while explaining, 11–17 f per step once the chain is moving. One idea per caption chunk.

**Fall curve (H, measured at 640 px height):** y per frame 227, 238, 248, 266, 286, 311, 342, 378, 416, 468. Steps 11, 10, 18, 20, 25, 31, 36, 38, 52: pure acceleration, no ease-out, 38 % of frame height in 9 f, includes some camera tilt.

**Why it reads with sound off:**
1. The gap between tip and bob is shown still for 9 f before it closes.
2. Only one thing moves at a time; the camera leaves each part exactly when the next one starts.
3. The camera travels along the force: bob → rod → up → window → snout → ball → frog. Nothing is skipped by a cut.
4. The hottest colour is always the active part.
5. The spider moves before the bob does.

**Cheats worth knowing.** The rod that is pushed (near, right) is not the rod the camera follows (the one behind). Nobody sees it because both are the same colours and the camera never stops. The jaw is already open on arrival at f1671 and only sinks a little ~f1692–1699 (uncertain): the word "snapped" and the fog sell the opening. Budget: one interior set, about 5 animated parts.

## 5. Night and dread, 32–48 s

| Beat | Time | Picture |
|---|---|---|
| 0 Comfort | 32.0–33.0 | Warm camp, fire, plate, laundry. Nothing threatens |
| 1 Colour flip | 33.03–33.27 | Sun becomes moon in the same place. Warmth +86 → −88 in 8 f |
| 2 Quiet | 33.27–33.8 | Sleeping face very large and very low (62–86 %, w 52 %), three fading Z letters. A dragon with its ball hangs beside the ear. 14 f nearly still |
| 3 Ball 1 | 33.9–34.4 | Jaw drops f1016–1018, ball leaves f1020, lands f1029–31 (≈10 f) on "a ball dropped" |
| 4 One eye | 34.57 | One eye slits open, f1037. Nothing else moves |
| 5 Ball 2 | 34.8–35.1 | Out f1044, lands ~f1052 on "another", from the other side |
| 6 Fear ladder | 35.0–35.6 | Sweat drop f1050 → sits up, one ring eye f1055 → both ring eyes f1060 → wavy frown f1068. One step every 5–8 f |
| 7 All | 35.5–36.1 | Remaining visible dragons drop in unison f1066–1082 on "all eight" |
| 8 Release | 36.07–36.4 | Weak punch (~2 %) f1082. Leaps up f1083, hair spikes, grid teeth, dust ring runs out on the ground, black birds burst from the tree. Lands f1088–91 |
| 9 Freeze | 36.4–37.17 | Near-dead hold of 22 f on "once." |
| 10 Bars | 37.4–40.4 | Bars cross the face. ±3 px shake while holding the bars |
| 11 Mockery from above | 40.6–43.5 | Camera is above, with the guards |
| 12 Lonely walk | 43.8–45.9 | Camera still for 65 f. Laughing guards remain as dots |
| 13 Wrong calm | 46.2–46.8 | Gold morning, face turns to us, turns away. Only then the tower falls |

**Techniques**
- **The pull-back is the counter.** x0.33 over 80 f in uneven steps (−13, −24, −15, −14.5, −28, −6 % per 0.5 s). Each step brings in the next dragon before it drops. The sleeper shrinks from w 52 % to 17 %.
- **Danger is shown by witnesses:** balls, dust, birds. The camera itself does not shake at 36 s. The quake is never shown at night, so the morning is a reveal.
- **Head rises in frame** 74 → 52 → 42 → 39 % while shrinking.
- **Interval shrinks:** ball 1 to ball 2 is 24 f, ball 2 to the group about 22 f, then all the rest inside 16 f.
- **Height equals power:** inventor below (behind bars), guards above, ruin at the inventor's eye line in the morning.
- After the scare the film goes slower, not faster: 37.4–46.2 s has no move above 10 px/f.

## 6. The 10 craft ideas to imitate (grammar only)

1. **One world, one cut (0.7–7.4 s):** link the first four pictures by 11–23 f camera flights through a single set and spend the only hard cut on the first word of the rule ("if", 3.10).
2. **Ghost-object diagram (4.03–4.5 s):** when a character explains a rule, let a translucent copy of the object act it out inside the same shot in about 9 frames.
3. **Reaction ladder in a pull-back (5.8–6.9 s):** hold a deadpan face for 10 f, crack it on the key word, and let a x0.5 pull-back reveal one person already gone and one still fighting it.
4. **Person → scale → person on one path (13.6–17.8 s):** crane out until the boaster sits at the bottom edge under what they own, hold 15 f, and return on the same path for the dry line.
5. **Time told by the body (18.0–19.6 s):** replace a time card with three props grown on the character (stubble, web, nest) and break them all with one small impact.
6. **Shape-match dissolve that carries the joke (20.4–20.9 s):** push into a round thing, dissolve 7 f into another round thing at the same spot while the push still runs, and prove "nothing happened" with a tiny creature that leaves no trace.
7. **Colour flip on a match (33.03–33.27 s):** keep sun and moon at the same screen position and swing warmth from +86 to −88 in 8 frames to announce dread without a sound or a title.
8. **Pull-back as counter (33.8–36.5 s):** widen in uneven steps, add one signal and one step of fear per beat, release everything at once, then freeze for 22 f.
9. **Consequence first, then fly into the machine (47.2–55.7 s):** go through the smoke of the disaster into the mechanism, give each job one colour, show the gap still for 9 f, and let the camera itself travel along the chain of cause.
10. **End on one unbroken scale move and a still (59.2–64.8 s):** show distance with a single 33 f fly-back, show "underneath" by sinking the ground into a cut-away, and hold dead still for the last 20 f.

**Cheap extras:** 1-frame punch with 10 f decay on impacts (1.77, 19.00, 46.83, 47.20); one gag creature per place (pigeon, fly, cat and hen, pig, spider); mockers still laughing as dots behind the sad walk (43.8–45.9); a bar across one eye (39.0–40.4); a blink before every big face change.

## 7. Limits of this report

- Orbit angle around the jar (7.6–10 s) was not solved; only screen shift is known.
- Outline widths, contact frame of the pendulum and jaw movement in step H are by eye.
- The walk bounce on the road is rough: the tracked point was an eye, which also moves on the face.
- cam.json fails on some soft or smoky frames (f68, f164–166, f1459–60, f1656). Those values were not used as motion; totals that cross them (transitions 2, 5, 25, 26) are approximate.
- Clock times of day are read from the light.

