# 01 — mirror.mp4, frame forensics

> Study notes. Script, image and data files named below that are not in this skill were working files and are not needed.

**Contents:** 0. The numbers that matter · 1. Shot list · 2. Transitions · 3. Sets · 4. How the hidden trick is told in picture · 5. Ten craft ideas to imitate as grammar · 6. Uncertain


Source: 720x1280, 30 fps, 1922 frames (f0–f1921), 64.07 s. **Time = f / 30.** `f` equals the index in cam.json.
Method: every 4th frame viewed as contact sheets, every location change stepped at 30 fps, dissolve lengths fitted as "share of incoming image" per frame, camera values summed from cam.json.
Conventions: "px" is at 720 px width. Percent of height counts from the top. "Ø %W" is head diameter as % of frame width. Zoom factors (×) are products of the per-frame z in cam.json; during fly-throughs they are optical-flow estimates, so treat anything above ×3 as an order of magnitude. **(guess)** marks what I could not verify.

## 0. The numbers that matter

| Measure | Value |
|---|---|
| Real hard cuts | **1** in 64 s (f1463→1464, 48.80 s), disguised as a move through a window |
| Dissolves | 12 incl. one nested in a portal and one "pose dissolve"; 7–14 frames, all eased (S-curve), 50 % point near the middle |
| Eyepiece bubbles | 2 in, 2 out, 5–7 frames each |
| Portals through an object | 2 (hand mirror 12.3–13.2, telescope lens 53.9–54.3) |
| Moves inside one set that replace a cut | 6 (1.3, 23.6, 31.0, 36.5, 38.6, 50.4 s) |
| Camera moving fast (>7 px-equiv/frame) | about 46 % of frames; the other 54 % is a slow push, never a dead lock-off |
| Hold push-in | 0.07–0.27 %/frame typical (= 2–8 %/s); final shot 0.11 %/frame for 179 frames = ×1.40 |
| Normal re-frame | 12–24 frames, ease in and out, peak 1.6–6 %/frame or 15–50 px/frame |
| Longest hold / longest unbroken chain | 179 f (58.1–64.07 s) / 147 f (53.2–58.07 s) |
| Time of day | blue noon → warm afternoon → sunset → night, one direction only |

Captions: centre y ≈ 70.5 % of height, 1–3 words, white, thick black outline, no animation. They stay fixed while the world moves. No important action sits in the band y 66–75 %.

## 1. Shot list

"in / out" = how the camera arrives and leaves. Head positions: centre as % of height.

| # | Time (frames) | Location, framing | Camera | Characters: body, hands, face (word) | Life, props, gag, light |
|---|---|---|---|---|---|
| 1 | 0.00–1.23 (0–37) | Racetrack rail. Medium, slightly low camera. Hero left third: hat top 28 %, head 40 %, Ø 33 %W | Hold z 0.27 %/f (×1.11) with one **3.1 % punch on f28** (impact) | Hero: half-lid eyes, smirk, one hand on hip, mallet raised to 23 %. Blink f8–12 ("his"). f16 brow tilts, mouth shrinks ("life"). **Arm frozen for 27 frames.** f27 mallet snaps upright, f28 it is already on the pig: a 1–2 frame swing on "savings". Smirk stays; blink f36 | Pink piggy bank on red table, front right. f28: whole pig covered in black crack lines for one frame. f29–44: pink shards, silver and copper coins, cream dust. Big cream cloud frames the head. Sun from right |
| 2 | 1.27–2.97 (38–89) | Same exterior, whip to the rail | Truck right **−686 px in 52 f**, peak −46 px/f at f48, ×3.85 | Hero leaves frame left, still smirking | Camera chases the flying shards past the table corner; pack of bay horses thunders by behind the fence; brown dust fills frame, clears f72–88. Long violet fence shadows |
| 3 | 2.97–3.33 (89–100) | Rail, medium close on horse nine | Hold z 0.15 | Dapple-grey horse stands, head down, eating the daisies of the fence garland. Jockey (brown cap, patched coat, frown) reads a newspaper ("slowest horse in the race") | **Headline: HORSE LOSES RACE TO OWN MILK CART** — the punchline of 41 s, readable at 3 s. Pack is gone, he has not moved |
| 4 | 3.60–5.07 (108–151) | Betting room, **wide**, eye level, 7 characters | In: dissolve. Hold z 0.15. Dark foreground bar slides off the bottom by f124 | Bowler front left (43 %, Ø 22 %W); woman front right; old man, capped man at mid depth; kid on ladder at 28 %; **hero tiny in the centre** (49 %, Ø 10 %W), eyes closed, smiling. All start half-lidded. f128–130 bowler's face opens to arc-eyed laugh; **"laughing" f132: hat pops off**, turns in the air f136–149, lands f152. Laughter spreads: old man covers mouth f140–148, woman f138, capped man, kid | Floor deep in torn tickets. Odds board fills the back wall and frames the window. BETS OPEN sign. Green hill in the window, exactly behind the hero's head |
| 5 | 5.07–5.67 (152–170) | Same set | Push ×2.11 in 19 f, peak 6 %/f at f161 | Bowler and woman slide out left/right; bowler's arm still points in | Faces go from laughing to deadpan during the push, all flat by f164 |
| 6 | 5.70–6.57 (171–197) | Medium three-shot (hero 42 %, Ø 24 %W; sides 37 / 34 %) | Hold z 0.27 | Old man and capped man each peel off a banknote and let it fly f172–208 ("he hasn't bet"). Hero does nothing; blink f196 ("bet") | Negative action: everyone but the hero spends |
| 7 | 6.60–7.80 (198–234) | Medium close | Push ×1.31 in 12 f, then hold z 0.14 | "dollar." f220–232: both turn their backs and leave; hero alone (30 %, Ø 36 %W), arm resting along the sill | Bills flutter to the floor |
| 8 | 7.83–10.47 (235–314) | **Close** on hero (43 %, Ø 46 %W) | Settle: picture +204 px down in 18 f, then hold 62 f z 0.07 | Blink f272, then one-brow smirk ("smiling"). f296 hand dips below frame ("because"), f300 brass disc appears ("he has"), f301–305 raised beside the head back-first, blink f301. **f306 it turns to show the glass, exactly on "a mirror."** | Sunny street, soft clouds behind. Everything else is still, so the hand reads |
| 9 | 10.50–12.27 (315–368) | Two-shot at the window (46 / 48 %, Ø 37 / 32 %W) | Pull-back ×0.71 in 14 f (peak −4.1 %/f), hold z 0.12 | **The pull-back reveals the bowler already sitting there.** Talks around the toothpick "Wait, what's a mirror going to do?", palm up; round O mouth f360 ("going"). Hero looks sideways, smirks | BETS OPEN sign directly above the asker. Mirror stays up between the two heads |
| 10 | 12.30–13.00 (369–389) | Macro into the hand mirror | Exponential push ×11, **peak 19.3 %/f at f382**, picture +420 px down | Both heads slide off left and right | Glass shows sky, a green hill crest and a row of coloured jockey caps |
| 11 | 13.00–15.17 (390–455) | Main street, high wide | In: portal. Crane from car height to above the roofs in ~60 f; a parallax move (global z only −0.09 %/f) | Tiny pedestrians, one apparently walking a dog (guess, `h3.jpg`) | Cars; MILK RUN DAIRY wagon; boarded-up saloon THE GILDED SP R; birds leave the wire f424–428 and fly *below* the camera. Telegraph line runs up the hill. **The race is only caps and a dust trail sliding along the crest.** |
| 12 | 15.53–17.47 (466–524) | Hill, medium, eye level (buddy 46 %, Ø 27 %W) | In: dissolve. Hold z 0.11; 39 px drift f509–515 | Ring eyes, happy; waves the straw hat at arm's length f466–498, puts it on f500 ("the"). Arc-eye laugh f512 ("biggest"), open mouth f518, pats frame ("mirror") | Huge gilt bar mirror on an easel, **torn plaster still nailed to its top, "THE GILDED SPUR" on the glass** = stolen from the dead saloon. Slate hangs beside it. Sun from left, long shadow right |
| 13 | 17.50–18.17 (525–545) | Same hill, medium | Camera trucks **left** (picture +204 px in 14 f, peak 21 px/f), ×1.17, slight orbit | Buddy spins, back of head to us f533–543, bends to telescope | **White glint crosses the glass f532–533** (plants the flash). Telegraph pole now stands behind them |
| 14 | 18.17–19.10 (545–573) | Telescope POV | Bubble in / out. Inside: pan −5 to −7 px/f | Favourite (bay, red/white cap) passes the bullseye post ~f562–564 | JUDGES stand, crowd, striped awning. Black surround |
| 15 | 19.10–19.67 (573–590) | Hill, medium | Hold z 0.15 | Buddy bored: half-lids, mouth down. Chalks **tally 1** f580–584 | |
| 16 | 19.67–20.37 (590–611) | POV again | Bubble in / out | Same favourite wins again f600–602 ("wins") | Repetition shown with the same shot, 25 % shorter (21 f against 28 f) |
| 17 | 20.37–21.90 (611–657) | Hill | Pull-back ×0.76, −175 px in 23 f | **Tally 2** f616–620; pulls tarp over the mirror f626–636 ("stays"); slides down to sit f644–648 on **"dark."**; stare | Tarp reads FURLONG FEED & SEED. The hidden tool is literally switched off |
| 18 | 22.27–23.57 (668–707) | Betting room, barrel table, medium, low camera (48 / 44 %) | In: dissolve. Hold z 0.14 | Old man doubles over laughing f692–696; capped man and woman laugh; bowler lays chips | **RACE 5** on board; slate WILL HE BET? YES / NO with odds (digits unsure). Warm shaft from the window |
| 19 | 23.60–25.40 (708–762) | Same room, walk to the window | Truck right **−714 px in 24 f**, peak −50 px/f; settle; push ×1.37 in 20 f | Bowler ring eyes f712 ("whether"), walks over. Hero with mirror at ear and a pretzel in the other hand | Sun patch on planks |
| 20 | 25.43–27.17 (763–815) | Two-shot (54 / 61 %, Ø 36 / 35 %W) | Hold 62 f z 0.02: almost still | "Hey, mirror man" f745–772; bowler **takes the mirror f764–768**, preens with hand behind head f776–800, "Maybe try wiping it" (mouth widest f787 "try"), hands it back f802–805. Hero blinks f796–797, then f806 ring eyes and **bared teeth into the mirror** | The mocker uses the tool as a vanity mirror, so it looks harmless |
| 21 | 27.53–31.00 (826–929) | Racetrack, low tracking, favourite at y ≈ 54 % | In: dissolve. ty −147 in 17 f; tracking −134 px; hold z 0.36 | Favourite gallops; jockey turns and waves f896–908 ("waving"). Mother in a fruit hat cries into a handkerchief f912–932 ("mom.") | Banner THAT'S MY BOY! ♥; several hundred heads in the stand; HILLSIDE DOWNS sign |
| 22 | 31.00–33.80 (930–1014) | Same track, turn round and fly back | One 120-frame move (f895–1014), ×11, peak 8.2 %/f at f966 | Favourite exits right f956; pack and its dust pass on the left f956–978; only dirt until horse nine becomes readable as a tiny shape ~f990 | **The distance itself is the joke**: 2.8 s of travel, about 0.4 s of it with no horse at all. Destination (poplars, sign) is in view from f974, so the eye is led |
| 23 | 33.80–34.87 (1014–1046) | Parking lot, medium wide | Hold **z 0.03**: the stillest second of the video | Horse nine stands; jockey still reads; parking officer (blue cap, moustache) writes at its head | Sign PARKING 10¢ →, cars, officer's yellow ticket pad |
| 24 | 35.30–36.03 (1059–1081) | Window two-shot (59 / 56 % → 55 %) | In: dissolve. Pull-back ×0.70 in 16 f | Hero closed-eye smile, **cash brick on lap**, mirror edge-on in hand. f1064 ("flashes") starburst on the hill; gold band across the hero's eyes; beam bounces off the hand mirror f1069; bowler ">‹" f1070–1078, toothpick drops, ring eyes f1079 | The only frame-white highlight so far. Bowler had been smug and laughing until f1068 |
| 25 | 36.03–37.70 (1081–1131) | Room, medium wide | Truck right **−832 px in 60 f**, peak −43 px/f, ×0.41 | Hero stands and walks through sun haze with the brick; bowler left behind with ring eyes; kid on ladder ring eyes f1104–1116 | Faces and wood bleach in the light, then drop into dark mahogany |
| 26 | 37.70–38.57 (1132–1157) | Counter two-shot (hero 46 %, Ø 22; clerk 44 %, Ø 27 %W) | Hold z 0.50 | Brick lands f1128 ("he has"), clerk ring eyes + open mouth f1132–1156. Hero adds **one more** bundle f1135–1141 ("on horse"), blinks f1156 | Sign NO CREDIT · NO CRYING. Hot light left, dark right |
| 27 | 38.57–42.43 (1157–1273) | Clerk alone, medium close (41–45 %, Ø 37 → 50 %W) | Re-frame −211 px, ×1.70 in 21 f; hold 96 f z 0.16 | Sweat drop f1160 ("The guy"). Hand rakes money f1176–1192. **f1200 "feels": tears burst**, wipes eyes *with a dollar bill* f1204–1220 ("bad"). **f1222 stops dead ("taking")**, tucks bill in visor. f1237 dot eyes, cheerful "Pal." | Two opposite emotions, switch in 2 frames |
| 28 | 42.47–43.37 (1274–1301) | Counter → bottle | Diagonal −163 / −162 px in 14 f, puts the bottle at frame centre | Clerk keeps talking ("lost a race") | Milk bottle MILK RUN DAIRY |
| 29 | 43.37–46.40 (1301–1392) | Main street, race day, wide → close | In: match dissolve on the bottle. Pull-back ×0.59 in 13 f (peak −6.2 %/f); hold z 0.38; push ×2.09 in 30 f | Cart crosses the line first; **the horse sits on its haunches and is dragged backwards**, dust. End on its deadpan face, daisy stem in mouth | DAIRY DAY, FINISH banner; the *bottle* wears the 1st-place rosette |
| 30 | 46.87–47.17 (1406–1415) | Racetrack finish, side | In: dissolve. No hold, camera starts at once | Horses mid-gallop at the line | "You see, back then" = switch to explanation |
| 31 | 47.17–48.03 (1415–1441) | Fly into JUDGES box (judge 41 %, Ø 27 %W) | Peak ~25 %/f at f1420 | Judge taps the key, stern | White spark at the key f1424 / 1430 / 1436 (three taps), climbs the wire f1438–1439 |
| 32 | 48.23–48.77 (1447–1463) | Dusk street, high wide | In: 7-f dissolve inside a tilt. Slow backward drift | Empty except small figures | **Spark on the hilltop, runs down the poles towards us** f1445–1462 ("until [the] winner") |
| 33 | 48.80–50.40 (1464–1512) | Window → room → telegraph desk, close | Match cut, whip left (peak +163 px/f at f1470), push | **Nobody at the desk**: empty stool | Spark along ceiling and down the wire f1470–1476; sparks at the sounder f1504 ("a wire") |
| 34 | 50.43–52.47 (1513–1574) | Room, foreground close + depth (woman 60 %, Ø 46 %W) | Pan right **−1119 px in 40 f**, peak −46 px/f; hold z 0.07 | Woman smirks and winks f1540, blinks f1556; slate RACE 8 in her hand. Bowler talks f1556–1564, arms folded | Odds of MILK RUN now **1000-1** (100-1 at 3.6 s). BETS OPEN in the window |
| 35 | 52.87–54.33 (1586–1630) | Sunset hill, very wide → macro | In: dissolve. Skim over blurred grass, push into the lens, peak 28.9 %/f at f1626 | Buddy at the telescope with a sandwich and picnic basket | Mirror seen from behind, uncovered |
| 36 | 54.33–55.20 (1630–1656) | Track, parking end, close → side | Quarter orbit f1630–1642 | Horse nine, jockey still reading. **"nine" f1640: jockey ring eyes, open mouth.** Red-pink cracks at the hooves f1645, rears f1648 ("come") | Yellow PARKING ticket stuck on the bridle; it flies off in the dust burst f1652–1660 |
| 37 | 55.20–57.90 (1656–1737) | Track, chase | Continuous; swings behind the horse f1670–1678, then beside it | Passes the pack; favourite's jockey shocked f1700–1716; nose ahead at the JUDGES stand f1708–1724 ("a nose.") | Background motion-blurred, characters sharp; white speed lines; foreground rails streak |
| 38 | 58.33–64.07 (1750–1921) | Betting room, night, **wide, one hold** (kid 14 %; bowler 51 %, Ø 20 %W; hero 53 → 56 %, Ø 11 → 16 %W) | In: dissolve. z 0.11 %/f for 179 f | See the beat table below | Blue-violet light, lit windows outside, WINNER box empty |

**Beat table of the final hold**

| Frame | Word | Event |
|---|---|---|
| 1744–1796 | still laughing / the wire | everybody laughs; bowler ">‹" with clenched teeth, hero eyes closed |
| 1808 | clicking | kid turns to the board and starts chalking; N complete ~f1816 |
| 1812 | clicking | **hero opens half-lid eyes, first to know** |
| 1820–1826 | and by | old man: smile → flat → open mouth |
| 1828 | the time | woman: ring eyes |
| 1834 | the time | capped man: ring eyes; I complete |
| 1838 | it | **bowler, last**: laugh → flat line |
| 1846–1848 | spells | second N; bowler ring eyes, gaping |
| 1848–1858 | out | toothpick slides from lip and falls |
| 1857 | **nine.** | cash bundles drop from the ceiling on the hero, ~35 f; ladder rolls off right with the kid |
| 1896–1921 | nobody's laughing anymore | pile up to the hero's chest; side-eye f1904–1910; closed-eye smile f1915; everyone else frozen. Ends on f1921 with no fade |

## 2. Transitions

### 2a. The six flagged breaks

| cam.json | Exact frames | What it is |
|---|---|---|
| 18.23 s | f545–551 | **Eyepiece bubble in.** A disc appears at the telescope eyepiece (x ≈ 62 %, y ≈ 55 %) and grows: diameter as share of frame width .15 / .30 / .53 / .77 / .99 / 1.13 / 1.18. Thin gold rim. The scene behind stays put and dims: 80 % brightness f547, 34 % f548, 12 % f549. Full state: circle y 170–1029 px (859 px high), centre y 47 %, black outside |
| 19.00 s | f568–573 | **Bubble out**, same path reversed: 1.15 / 1.0 / .77 / .48 / .23 / gone. Hill brightness returns f570–572 |
| 19.73 s | f590–595 | Bubble in again, 1 frame quicker: .12 / .32 / .63 / .94 / 1.15 / 1.19 |
| 20.23 s | f607–611 | Bubble out in 5 frames: 1.0 / .82 / .51 / .23 / gone |
| 48.10 s | f1441–1447 | **7-frame dissolve hidden in a tilt-up** of ~47 px/frame, judges' box → dusk street, 50 % at f1442 |
| 48.80 s | f1463→1464 | **The only hard cut. One-frame match cut** as the camera backs through the window plane: same street, pole and clouds in the same layout, but the grade jumps from sunset to bright day and a green window frame is suddenly in front. A whip pan left starts at once (+22 → +163 px/f, f1464–1475) and hides the grade jump |

It is not a telescope "zoom" and not an iris wipe over a cut: the bubble is a scaled picture-in-picture layer over a live scene.

### 2b. All others, in order

| Frames (time) | Type | Detail |
|---|---|---|
| 37–90 (1.23–3.0) | Whip + dust wipe, same set | 52 f truck; dust hides the arrival of horse nine |
| 100–109 (3.33–3.63) | Dissolve 10 f, 50 % f104 | track → betting room |
| 369–397 (12.3–13.2) | **Portal: hand mirror** | push accelerates to 19 %/f; the reflection already shows the next set; an 11-f dissolve (f386–396, 50 % f388) is nested inside while the brass ring keeps growing off screen |
| 455–466 (15.17–15.53) | Dissolve 12 f, 50 % f460 | street → hill; hill shape and greens overlap |
| 657–668 (21.9–22.27) | Dissolve 12 f, 50 % f662 | covered mirror → barrel table |
| 708–731 | Truck in set, no cut | camera follows the bowler from table to bench |
| 815–826 (27.17–27.53) | Dissolve 12 f, 50 % f821 | the hill in the window lands near the hill behind the grandstand |
| 930–1014 | Fly along the track, no cut | front-runner → last horse |
| 1046–1059 (34.87–35.3) | Dissolve 14 f, 50 % f1053 | parking lot → window |
| 1081–1088 (36.03–36.27) | **Pose dissolve 8 f** | background continuous, camera already moving; only the hero cross-fades from sitting to rising. A time skip without leaving the shot |
| 1095–1131 / 1157–1177 | Trucks in set | bench → counter → clerk alone |
| 1288–1301 (42.93–43.37) | **Match dissolve 14 f**, 50 % f1295 | bottle on counter → bottle on crate, same size and place; 14-f move before it centres the bottle, 13-f pull-back after it reveals the new set |
| 1393–1406 (46.43–46.87) | Dissolve 14 f, 50 % f1400 | sitting horse → racing horses |
| 1414–1424 (47.13–47.47) | Fly-over, ~10 f | over rail and through the pack into the box |
| 1513–1552 | Pan in set | exposure lifts into hazy window bloom f1526–1535 |
| 1574–1586 (52.47–52.87) | Dissolve 13 f, 50 % f1581 | room → magenta hill |
| 1617–1630 (53.9–54.33) | **Portal: telescope lens** 14 f | tripod vanishes f1617 as the camera passes; ring 62 %W outer, 48 %W glass at f1624; reflection turns into the live track in 2 f (1621–1622); ring gone f1630 |
| 1630–1684 | Orbit + lateral motion blur | blur on background only |
| 1737–1750 (57.9–58.33) | Dissolve 14 f, 50 % f1743 | sunset track → night room |

Rule I read from this: **dissolve = new place or time. Fly-through, whip or truck = same place or cause and effect. Portal = "look through the story object". Bubble = "what this character sees".** Camera motion never stops for a transition; the outgoing push runs on under the dissolve.

## 3. Sets

Hex values: k-means (8 clusters, caption band excluded) plus 9–11 px point medians from colour-correct frames.

| Set (time) | Depth: foreground / hero plane / background | Light | Palette |
|---|---|---|---|
| **A Track rail, day** (0–3.3) | red table, pig / hero, white fence / dirt track, tree line, cumulus, blue sky | sun right, long violet fence shadows | `#347DF4` sky, `#FDF1D9` cloud, `#D55127` table and dirt, `#FF7791` pig, `#82EFBF` body, `#B29AD4` shadow |
| **B Betting room, noon** (3.6–12.3) | heads of bowler and woman, ticket litter / window bench with blue-white cushion / odds board around a big window, street, hill | cool room, bright window centre | `#1D243C` board, `#42221A` wainscot, `#A7745B` planks, `#284644` window frame, `#ACDDFE` sky, `#415191` cushion |
| **C Main street, noon** (13–15.2) | roof edge, wire with birds, lamp / street, cars, wagon / hill with caps, poles | high sun, left row shaded, right row lit | `#82C0F9`, `#D0C858` hill light, `#52AC5C` hill shade, `#C78C43` street, `#407196` shop blue, `#453C52` shadow |
| **D Hill, day** (15.5–21.9) | tall grass, daisies, crate / buddy, mirror, telescope / patchwork fields, haze bank, sky | sun left, long soft shadow right | `#6EB5F2`, `#DCE9F5` haze, `#ADCB8A` fields, `#5BA255` grass, `#A28340` path, `#BB8F25` gilt |
| **E Telescope POV** (18.3, 19.8) | lawn / track, bullseye post / stand, awning | flat, bright | `#0F0B14` surround, `#428924`, `#BD4D29`, `#DA1325`, `#2F4353`, `#F0DDC7` |
| **F Barrel table, race 5** (22.3–24) | table edge / 4 gamblers / board, wall | warm shaft, dark corners | `#FFCB5A` lit wood, `#763917` barrel, `#30091B` wall shade, `#E19A7B` wall lit, `#353846` board, `#FFF8D1` sunlit paper |
| **G Grandstand** (27.5–31) | dirt, rail / favourite / banner, crowd, awning, hill | sun high right | `#4088F7`, `#CD5921` dirt, `#954B35` bay horse, `#FDEBCE` wall, `#334853` stand shade, `#2E7148` sign |
| **H Parking end** (33.8–34.9) | garlanded fence / horse nine, officer / cars, poplars, fields | same day, softer | `#C0663B`, `#437954`, `#539F56`, `#D7BC89` field, `#95AFD1` hills, `#4A575E` cars |
| **I Window at the flash** (35.3–36) | bench / two-shot / white-hot street | light from *behind*, beam to face | `#FFFFFF` flash, `#EFF2FF` sky, `#FCE1AF` gold on face, `#81717B`, `#422B2E`, `#515E4A` cash |
| **J Counter** (37–42.9) | green baize, cash, bottle / clerk / mahogany, dark red wall | hot floor left, dark right, desk lamp | `#183030` baize, `#611421` wall, `#301014` dark, `#7765B5` shirt, `#55D389` visor, `#FFF8B0` sun |
| **K Dairy Day street** (43.4–46.4) | crate with bottle / cart and horse / crowd, banner, brick shops | clear noon | `#6FAFF7`, `#C56033` brick, `#89674B` ground, `#272755` cart, `#FAF3C4` cream, `#972A29` wheel |
| **L Judges' box** (47.5–48) | cream rail / judge, key / lilac wall, red post | flat front light | `#3F4564`, `#AE8EAD`, `#9D0A23`, `#EFD7A4`, `#1F6F64` waistcoat, `#41CD84` visor |
| **M Street, dusk** (48.2–48.8) | wires / long street / hill, orange-edged clouds | sun low behind right, left row violet | `#4C66A1`, `#7885AE`, `#F7B165` cloud, `#4C313F` street, `#D19446` lit front, `#2B1E35` |
| **N Telegraph desk** (49.3–50.4) | stools / desk, brass sounder / crimson paper, window | warm window left | `#57101E` paper, `#8D162D`, `#6D3B23` wainscot, `#F0A93B` desk top, `#BE721E` brass, `#260F10` |
| **O Hazy room, race 8** (51–52.5) | woman with slate / barrel, bowler / board, window | low sun through dust, lifted blacks | `#FDA947`, `#935730`, `#655B5B` board, `#FF6E87` hat, `#33827E` dress, `#FAF8F4` heads |
| **P Hill, sunset** (52.9–54.3) | blurred grass and flowers / buddy silhouette / vertical gradient | sun below horizon | `#5A2E94` → `#AE41A0` → `#F65A79` → `#FF8E65` sky, `#5D6C34` grass, `#653830` |
| **Q Track, sunset** (54.3–57.9) | rails, dust / horses / poplars, stand, pink clouds | low, backlit, long shadows | `#B49FD6`, `#EBAEC3`, `#FDC5A0`, `#C94E1B` dirt, `#547532`, `#F5587E` energy cracks |
| **R Betting room, night** (58.1–64) | barrel edge / group / board, window with lit town | blue ambient, few yellow windows | `#2E2945`, `#384067`, `#5F5471`, `#916BDF` dusk sky, `#CABEF3` head tint, `#8CAF89` cash |

**Same room, four grades** (B noon, F/O gold haze, J mahogany, R night) and same street, three (C, K, M). Few builds, much variety. White heads take the room tint: `#E6EBF6` noon, `#FDFBFD` haze, `#CABEF3` night.

**Inked** (near-black, about 4–5 % of head Ø around heads, thinner on the rest): characters, hats, furniture edges, frames, fences, buildings, planks, cars, crates, grass clumps near camera, coins, bills. Horses: thin contour over a painterly body. **Not inked:** clouds, sky, far hills and fields, dirt texture, dust, light shafts, glow. The ink stops where depth starts.
Characters: flat white heads, lavender rim shade lower right, black stick limbs, far leg lighter violet. Seven expressions carry everything: half-lid, blink line, arc eyes, dot eyes, ring eyes, ">‹", tears.

**In-world text** (exact; [ ] = hidden or unsure)

| Where | String | Job |
|---|---|---|
| Newspaper 3.0 | HORSE LOSES RACE TO OWN MILK CART | early plant of the 41 s joke |
| Odds board | RACE 5 / 8, RESULTS, WINNER; 1 HIGH HAT 1-5; 2 BEE'S KNEES 4-1; 3 WHOOPEE 6-1; 4 APPLESAUCE 8-1; 5 TIN LIZZIE 10-1; 6 HOTSY TOTSY 15-1; 7 BALONEY 20-1; 8 [partly hidden] 40-1; 9 MILK RUN 100-1 → 1000-1 | race counter, 1920s slang names, rising stakes, answer box |
| Hanging sign | BETS OPEN | states the loophole 47 s before the narrator does |
| Saloon / mirror | THE GILDED SP[U]R, GS / THE GILDED SPUR | says where the mirror came from, never spoken |
| Tarp, crate | FURLONG FEED & SEED; PRUITT | texture |
| Slate 22–24 | WILL HE BET? YES [90-1] NO [1-90] | the regulars bet on the hero |
| Banner 30.5 | THAT'S MY BOY! ♥ | sight gag for "mom" |
| Sign 34 / ticket 54.6 | PARKING 10¢ → / PARKING | gag and its callback |
| Counter | [N]O CREDIT · NO CRYI[NG] (edges covered) | contradicted by the crying clerk |
| Track / cart / bottle | HILLSIDE DOWNS; JUDGES; FINISH; DAIRY DAY; MILK RUN DAIRY; FRESH EVERY MORNING | place and brand chain |
| Street | WESTERN UNION; TELEGRAPH OFFICE; SNIP'S BARBER SHOP; [FURL]ONG MERCANTILE; FURLONG SAVINGS BANK; HOTEL FURLONG; BIJOU; 1899 | plants the wire; period |
| Room / jockey | NOT RESPONSIBLE FOR ERRORS IN WEIGHTS AND JOCKEYS; THE DAILY FURLONG; ONE DOLLAR | dry humour |
| WINNER box 61.9 | N – I – N – E | the ending, spelled |

## 4. How the hidden trick is told in picture

The gap: the viewer knows there *is* a trick at 10 s, sees all its parts by 18 s, and gets the missing rule (results arrive late) only at 45–52 s, after the bet is made.

| Phase | Time | Picture |
|---|---|---|
| Pose the question | 3.6–7.8 | Hero is the smallest figure but dead centre, framed by window and hill. Others throw money, he does not |
| Show the tool, not the use | 9.9–12.3 | Mirror appears on its word. A character asks the viewer's question aloud; the answer is a smirk |
| Lay the geography | 12.3–18.2 | Mirror → street → hill → track in one line. **Caps over the crest: from town you cannot see the race, from the hill you can.** Wire and poles in the same frame |
| Show the rule of the game | 18.2–21.9 | Favourite wins twice, two tallies, mirror covered: "no signal" is a visible state |
| Disguise it | 24.4–27.1 | Mocker borrows the tool to preen; hero checks his teeth |
| Load the underdog | 27.5–34.9 | Distance flown in one take, then parked |
| Trigger | 35.4–35.7 | Glint → hero's gold eyes → blinds the mocker. One beam connects all three |
| Act first, explain later | 36–38.5 | He bets before we know why |
| Comic delay | 38.6–46.4 | Clerk's pity and the milk-cart story push doubt to its maximum |
| Give the missing rule | 46.8–52.3 | The spark is drawn as a thing that travels: key → wire → hill → street → ceiling → **empty desk**. Then BETS OPEN and 1000-1 |
| Replay with knowledge | 52.4–57.7 | What the buddy saw, through his lens |
| Pay off | 58–64 | Room learns it letter by letter, viewer is ahead of them |

Note: from 35.4 s the hero acts on knowledge the viewer lacks; from 52.4 s the viewer knows more than the room. **The gap flips sides**, and that is what makes the last six seconds work without narration.
Time order: the sunset race at 54 s is an earlier or parallel moment to the flash at 35 s, which is graded as bright day. The grade follows the emotional arc, not strict clock time (my reading).

**Objects that return**

| Object | Plant → return |
|---|---|
| Hand mirror | 10.0 reveal → 12.3 portal → 25.5 vanity → 35.5 relay |
| Big mirror | 15.5 → glint 17.7 → covered 20.9 → flash 35.5 → back view 52.9 |
| Wire | 13–15 street → 17.9 pole → spark 47.5–49.2 → clicking 60.3 |
| Milk cart | headline 3.0 → wagon 13–15 → bottle 37.5–43 → race 43–46 |
| Savings | pig 0.9 → brick 35.3 → avalanche 61.9 |
| Daisies | eaten 3.0 → stem in mouth 46 → garland 54.6 |
| Parking | officer 34 → ticket on bridle 54.6 → blown off 55 |
| Odds | 100-1 at 3.6 → 1000-1 at 51.5 |
| WINNER box | empty 3.6 → NINE 61.9 |
| Mocker's hat and toothpick | pops off laughing 4.5 → toothpick drops at flash 35.8 → falls for good 61.7 |
| Room laughing | 4.4 → 23.2 → 58.1 → frozen 62 |

## 5. Ten craft ideas to imitate as grammar

1. **Open on an irreversible act with a frozen wind-up:** hold the raised arm 27 frames, swing in 1–2, show one frame of cracks, then burst, on the stake word (0.0–1.3 s).
2. **Travel through the story object:** push exponentially into the key prop, whose surface already shows the next place, and hide a dissolve inside while its rim leaves the frame (12.3–13.2, 53.9–54.3 s).
3. **Print the later punchline on a prop early:** put readable text on screen for half a second long before the narrator needs it (3.0 s headline, paid at 41–46 s).
4. **Let a mocker misuse the secret tool:** the borrower gives it an innocent explanation in the middle of the story (25.5–27.1 s).
5. **Show repetition as bubble + tally:** a 5–7 frame eyepiece bubble in and out, one chalk mark, the same again but shorter (18.2–20.7 s).
6. **Turn a number into travel time:** fly the whole gap without a cut, then stop almost completely on the joke (31.0–34.9 s, hold at 0.03 %/f).
7. **Draw the invisible mechanism as one moving light:** follow a spark from cause to effect through every place it passes, and end on an empty chair (47.4–50.4 s).
8. **Cut on a prop at the same size and place:** centre the object, dissolve 14 frames onto its twin in the new set, pull back 13 frames to reveal it (42.5–43.7 s).
9. **Skip time without leaving the shot:** cross-fade only the character's pose for 8 frames while the camera is already moving (36.0–36.3 s).
10. **End on one slow wide where faces fall one at a time:** hero knows first, loudest mocker last, a word spelled letter by letter as the clock, money on the final word, no fade (58.1–64.07 s).

## 6. Uncertain
- Odds digits on the WILL HE BET? slate, plate 8's name and the newspaper masthead at 3 s are not legible enough to quote.
- f1060–1070: the edge-on disc between the two heads reads as the hero's hand mirror; the overlap with the bowler's raised finger is ambiguous.
- That the plaster-crowned mirror was torn from the closed saloon is inferred from matching names; the narrator never says it.
- Transitions and shots marked ×11 are flow estimates.
