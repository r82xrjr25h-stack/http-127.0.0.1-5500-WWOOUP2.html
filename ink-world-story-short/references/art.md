# 06 · Character design and world art (mirror, jar, rail)

**Contents:** 0. The eight rules that matter most · 1. Character anatomy · 2. Face system · 3. Costume rules · 4. World art · 5. Flat layers or real 3D? · 6. Build spec for three.js · 7. Limits of this study


All pixel values are at the native 720×1280. Multiply by 1.5 for a 1080-wide render. Times are seconds in each film.
**M** = measured by script. **C** = read from a gridded native-resolution crop (±.02 HD). **G** = guess or tuning start value.
Units: **HD** = outer head width including ink. **r** = half the width of the white head fill. The white fill is about .92 HD wide.
Copy the construction rules only. Do not reuse the films' people, costumes, sets or plots.

## 0. The eight rules that matter most

1. Characters are flat drawings standing in a real 3D world. Rail 2.2→2.8: the background turns about 90° and the hero stays flat to camera, swapped to another drawing.
2. The head outline is **offset ink**: thin on the left, 2.5 times thicker on the right, 3 times thicker at the bottom. It scales with the character, so it belongs in the sprite and not in a screen-space pass.
3. No line is pure black. Character ink is dark plum, about `#2b1c2b`, and the scene light tints it.
4. One face rig serves everybody. Roles come from one hat, one body colour and one prop.
5. Expressions swap through a 2-frame closed-eye blink. Shock is the exception: it swaps in 1 frame.
6. Mirror and jar draw ink on every object. Rail draws almost none on the world: rock, gravel and metal are textured and lit, and only the people have outlines.
7. Shadows change hue, not just brightness. Ochre in light becomes plum in shade. Gravel in light becomes navy in shade.
8. No film grain in four of five flat patches: high-pass noise is .3–.4 luma levels out of 255, which is codec level. The fifth (jar night sky) has static drawn texture; it does not flicker (.25 between frames).

## 1. Character anatomy

### 1.1 Head and outline (M)

| Character | t | Fill w×h px | h/w |
|---|---|---|---|
| Mirror hero | 0.0 / 9.0 / 26.0 | 226×206 / 318×293 / 234×222 | .91 / .92 / .95 |
| Mirror cigarette man | 4.4 / 26.0 | 177×154 / 238×231 | .87 / .97 |
| Mirror buddy, no hat | 16.0 | 192×177 | .92 |
| Mirror old man, no hat | 6.0 | 193×181 (outer) | .94 |
| Mirror judge | 47.5 | 170×155 | .91 |
| Jar inventor | 0.4 | 249×208, hat cuts the top | .84 |
| Jar emperor | 5.6 / 17.4 | 232×216 / 178×158 | .93 / .89 |
| Jar villager | 28.6 | 94×87.5 | .93 |
| Rail boss | 14.2 / 18.0 | 191×169 / 256×225 | .89 / .88 |
| Rail tea drinker | 27.5 | 136×124.5 | .91 |
| Rail hero | 45.0 | 204×175, hat cuts the top | .86 |

**Head = ellipse, height/width .92** (range .87–.97 without hat-cut rows). It is slightly wider than tall and slightly irregular.

Outline width as a fraction of the fill width (32 head fits, poor fits dropped):

| Side | Mean | Range | At a 220 px head |
|---|---|---|---|
| Left | .025 | .023–.03 | 5–6 px |
| Top (no hat) | .04 | .03–.05 | 9 px |
| Right | .064 | .055–.07, rail up to .10 | 14 px |
| Bottom | .080 | .066–.09, rail .08–.11 | 18 px |

The ratio is close on a small rider (79 px head: L 2.5, R 5, D 6.5 px) and on a close-up (318 px head: L 7.2, R 21, D 26 px).
**Recipe:** fill an ink ellipse grown by .045 w on every side and shifted +.02 w right and +.02 w down. Draw the white ellipse on top.

### 1.2 Body and limbs (C, in HD)

| Character (t) | HD px | Body w | Body h | Leg | Limb | Hand dot | Foot | Hat |
|---|---|---|---|---|---|---|---|---|
| Buddy, mirror 16.0 | 198 | .66 | .85 | 1.20 | .060 | .098 | .20 | straw hat, held |
| Cigarette man, mirror 4.4 | 190 | .54 | .89 | 1.13 | .055 | – | .20 | derby |
| Hero, mirror 38.0 | 157 | .71 | .90 | 1.23 | .064 | – | .23 | brim .61, h .32 |
| Old man, mirror 6.0 | 193 | .77 | .90 | >1.1 | .060 | .122 | – | glasses on forehead |
| Flat-cap man, mirror 6.0 | 192 | .77 | .94 | – | .06 | .12 | – | cap wider than head |
| Lady, mirror 4.4 | 122 | .56 | .91 | 1.15 | – | – | – | bulge 1.15 |
| Guard, jar 6.8 | 139 | .64 | .95 | skirt | – | – | .20 | helmet band 1.15 |
| Guard, jar 42.8 | 222 | .71 | .86 | skirt | .058 | .111 | – | helmet |
| Emperor, jar 17.4 | 194 | .66 | – | robe | – | .10 | none | plank 1.17 |
| Villager, jar 28.6 | 101 | .67 | .91 | robe 1.21 | – | – | – | tall hat h .40 |
| Boss, rail 14.2 | 212 | .88 | .89 | .85–1.06 | .059 | .13 | – | brim 1.16, crown .86, h .39 |
| Boss, rail 45.0 | 165 | .91 | .93 | >1.06 | .061 | .13 | – | same |
| Hero, rail 2.2 | 203 | .60 | .82 | – | .066 | .09 | – | cap .91, h .39 |
| Rich man, rail 11.1 | 102 | .88 | .94 | 1.36 | .062 | .104 | – | crown .77×.69, brim .98 |
| Station man, rail 35.3 | 160 | .95 | .97 | 1.22 | .068 | – | .21 | brim 1.06, crown .88, h .43 |
| Tea drinker, rail 27.5 | 151 | .76 | .92 | crossed | – | – | – | crown .81×.60, brim 1.09 |
| **Mean** | | **.73** | **.91** | **1.2** | **.061** | **.11** | **.21** | brim .6–1.16 |
| **Range** | | .54–.95 | .82–.97 | .85–1.36 | .055–.068 | .09–.13 | .20–.23 | |

- **Total height** is 2.9–3.0 HD without a hat. The head is about one third of the figure.
- **Body** is a capsule with a rounded bottom. Thin people are .55–.71 wide, fat bosses .88–.95 and pear shaped (shoulders .63). There is no neck: the chin outline overlaps the body top.
- **Arms** are .85–1.0 long. Limbs are one even stroke with round caps, **no taper**. They bend as a smooth curve, not at a drawn elbow.
- **Hand** is a solid ink dot, 1.8 limb widths across. **Foot** is an L-shaped continuation of the leg stroke.
- **Far limb** is lighter and purple: `#5c4959` against `#311f2b` for the near limb.
- **Robes** add a second trapezoid under the capsule: .72 wide at the top, .90 at the bottom, 1.21 long. A foot shows below only when walking.
- **Body outline** follows the same offset rule: about .025 left, .06–.08 right and bottom (C).
- **Hat fit:** the hat sits low and hides the top .15–.25 of the head. Its brim curve follows the head curve. It tilts with the head as one unit.

### 1.3 Colour and shading on the figure (M)

| Light | Ink | Head fill |
|---|---|---|
| Day, mirror | `#332831` `#211528` `#291523` | `#fdfbf9` `#e9eef6` |
| Warm hall, jar | `#56454a` `#4d2c27` `#493535` | `#fde3d0` `#f9f4e8` |
| Night, jar | `#1e132c` `#211435` | `#b7b1e9` (blue), `#fdcbdb` (pink) |
| Night, mirror | `#1c1735` | – |
| Canyon, rail | `#382629` `#332b36` `#3c2326` | `#fdf7f7` `#fef7f5` |

- **Head rim:** one soft lavender airbrush along the right and bottom. It starts at .65–.75 r and is strongest at the edge. Example at mirror 9.0: fill `#e9eef6` to rim `#d0cfee`. Rail is pinker: `#e9d6dd`.
- **Warm key light:** a 2 px yellow rim (`#f0e1ad`) on the left side of the head at mirror 0.0.
- **Body:** base colour, lighter band on the left, two darker steps on the right starting near 62 % and 78 % of the width. A white curved streak, .012 HD thick, sits 6 % in from the left edge.
- **Separator on dark sets:** the clerk (mirror 39–43) and judge have a 1–2 px brown-pink contour (~`#8a7068`) outside the ink. The night street crowd (mirror 44–45) has a near-white one.

## 2. Face system

Coordinates are in r from the head centre, x right, y down. One rig is used in all three films (78 faces measured).

### 2.1 Placement

| Feature | Frontal | Three-quarter |
|---|---|---|
| Eye centres | x ±.27–.285, y 0 ±.08 | spacing .38–.48, group shifted +.2 to +.45 towards the facing side |
| Brows | y −.40 relaxed (−.25 to −.55) | the far brow is 10 % narrower |
| Mouth | y +.31 to +.45 | moves with the group |

Head tilt rotates the whole face group and the hat together.

### 2.2 Part library for a canvas drawing function

**Eyes**

| Name | Exact shape |
|---|---|
| Half-lid (default) | Lid: round-capped bar .376×.063, middle raised .025. Pupil: D shape .184 wide hanging from it, .15 below the lid. Sleepy .11, awake .22. Slide pupil ±.05 for gaze. |
| Ring (shock) | Circle Ø .48, stroke .048, white inside, pupil Ø .08. Alert version: pupil Ø .14. In three-quarter view the rings touch. |
| Dot (innocent) | Solid ellipse .20×.28, no lid. |
| Closed bar (blink) | Round-capped bar .36×.07. |
| Closed relaxed | Shallow down-arc .37×.11, stroke .07. |
| Happy arc | ∩ .37×.15, stroke .068. |
| Squint | Two chevrons, `>` and `<`. |
| Wink | One arc plus one half-lid. |

**Brow:** a leaf .35 wide, flat below and convex above, .08 thick, blunt ends .03. Anger thickens it to .13.

**Mouths**

| Name | Exact shape |
|---|---|
| Smirk | Crescent .28×.16, thickest .075 in the lower third, blunt ends, rotated 19–29°. |
| Small smile | Arc .34×.16. |
| Hm | Lens .20×.10, curved down. |
| Flat | Pill .57×.11. |
| Talk | Dark oval .36–.63 × .18–.22. |
| Open U | About .60×.55, dark maroon inside (~`#5f1f35`), pink tongue (~`#f0648a`). |
| Scream | Vertical oval .42×.75. |
| Teeth grin | Crescent .74–.95 × .25–.34, stroke .065, white, 3 vertical dividers. |
| Box grin | .69×.26, two rows, 6–8 teeth. |
| Gritted | Rounded rectangle .42×.31, 4×2 teeth. |
| Wavy | Three-hump line .51–.58 × .18–.33. |
| Tapered frown | Long arc .75×.35 with thin ends and a small lens below. |
| Moustache | White shape .70×.20 with ink outline, mouth under it. |

**Extras**

| Name | Exact shape |
|---|---|
| Sweat drop | Teardrop .22×.30 to .26×.39, pale blue ~`#9fd4ea`, ink outline, white glint. Placed by the brow on the side away from the facing direction. |
| Tears | 2–3 drops thrown from the outer eye corners, or two outlined streams down the cheeks. |
| Blush | Soft pink ellipse under each eye. |
| Freckles / stubble | Dots Ø .04–.05. |
| Steam | Three white blobs from each side of the head. |
| Sleep | Rising Z letters. |
| Night glint | White dot Ø .05, upper left of the pupil. |

### 2.3 Expression recipes with timestamps

| Expression | Eyes | Brows | Mouth and extras | Seen at |
|---|---|---|---|---|
| Smug (default) | half-lid | level, ±4–8° | smirk | mirror 0, 9.3, 26.7; rail 2.0–2.5 |
| Sceptical | half-lid | one brow .10 higher | hm or flat | mirror .67; jar 0, 3.3 |
| Happy | happy arcs | −.45 | small smile | mirror 17.0; rail 27.3 |
| Laugh | happy arcs, head tilt 17–21° | raised | open grin .90×.50 | mirror 4.5, 58.7; jar 6.3, 23.8 |
| Shock | rings, pupil .08 | raised to −.55 | small oval, sweat drop | mirror 23.7, 62.0; jar .67, 4.5; rail 14.2, 33.8 |
| Shock with grin | rings | raised | box grin | mirror 27.0 |
| Scream | rings | raised | vertical oval | mirror 61.8 |
| Anger | half-lid | inner ends down 13–40°, thick .13 | gritted | jar 0–4.5; rail 17.0 |
| Rage | same | same | purple head fill `#a558d0`, steam | rail 17.0–19.5 |
| Sad / worried | half-lid or rings | inner ends up 11–33° | wavy | jar 44.3; rail 37–38 |
| Crying | closed relaxed | inner ends up | open mouth, streams | mirror 40.0 |
| Bored | half-lid, .11 | flat | tapered frown | jar 5.7, 17.3; rail 16.0 |
| Asleep | closed bar | relaxed | hm, Z letters | jar 18.3, 33.2 |
| Dumb grin | dots | short, high | teeth grin | rail 11.2, 45.2 |
| Wink | arc + half-lid | one up | grin | rail 11.5; mirror 63.5; jar 26.5 |
| Pain | squint | inner ends down | gritted | rail 3.4; mirror 35.5, 58.3 |

### 2.4 How a face changes (checked frame by frame)

- **Plain blink, 3 frames** (mirror f7–f10): pupil at 35 % height → closed bar → squashed again → open.
- **Expression change, 4 frames / 133 ms** (mirror f706–710): half closed → closed, *mouth swaps here* → new eye at 40–45 % height → full.
- **Head turn** (jar f141–144): the face group jumps from +.24 to −.14 r during two closed frames. Hair, pin and sweat drop change side at the same moment. Nothing rotates.
- **Shock hit:** direct swap in **1 frame**, no blink (mirror f805→806).
- **Front to back:** 1-frame swap to a plain back drawing (mirror f532→533).
- **Rage fill:** purple rises from the chin in 8 frames with a wavy top edge and small bubbles (rail f516–523).
- **Talking:** the mouth size changes every 2–3 frames. No phoneme matching was seen.

## 3. Costume rules

1. **One hat silhouette + one saturated body colour + one prop = one role.** The role still reads at a 25 px head.
2. **Main characters carry 6–10 small details:** buttons, collar, pocket, chain, stitching, belt buckle.
3. **Detail lines** inside clothes are a darker tone of the local colour. Only the main shapes (collar, bow tie, belt) use plum ink, about .05 HD thick.
4. **Fabric is nearly flat.** Pattern appears on one item only: a check on a vest, stripes on a cap, dots on a tie.
5. **Hats** have 2–3 soft tones, one white curved highlight and a contrasting band.
6. **Status reads through width.** Heroes are .60–.71 wide. Rich or powerful people are .88–.95 with a chain and gold buttons.

Measured body colours: mint `#5ed2c8`, overalls blue `#3271c2`, grey-blue suit `#7583ae`, rust vest `#b95034`, robe blue `#4d6bb3`, teal jacket `#6fd3cd`, mustard vest `#ca9524`, dark red skirt at night `#4e1c30`. Typical S .55–.82, V .63–.82. Neutrals drop to S .33.

### Crowds

| Shot | Head size | Variants | Animation |
|---|---|---|---|
| Grandstand, mirror 18.5–18.9 and 28.5–29.8 | far rows 13–17 px, front row 28–32 px | 10–12 hat and colour combinations | none in the nearer spectators over 13 and 16 consecutive frames; far rows not checked |
| Night street, mirror 44–45 | 24–32 px | 5–6, placed in overlapping pairs | none seen over 30 frames |
| Army, jar 14.5–16 | 8–17 px | 1 soldier, repeated in a grid | none visible at this size |
| Station, rail 35.3 | larger walkers | 4–5 | legs walk |

The same face rig is kept with fewer details. Outlines are about 1 px. Far rows lose contrast and go lavender. **Camera movement supplies the life, not the crowd.**

## 4. World art

### 4.1 The difference in one table

| | Mirror | Jar | Rail |
|---|---|---|---|
| Idea | painted storybook, sunny | storybook with sculpted hero prop | lit 3D diorama, very saturated |
| Ink on world objects | on everything | on everything, fades with distance | almost none; thin cracks and plank gaps only |
| Surfaces | flat colour + drawn grain, boards, siding | stone blocks with line joints, soft gradients | bumpy rock, real pebbles, worn metal |
| Shading | 2 tones, some soft gradients | 2–3 hard cel bands on the jar | continuous light, hard cast shadows |
| Distance | cream haze, blue-lavender lines | strong pale haze | deep blue fog in the canyon |

### 4.2 Ink-line width and fading (M, dark-line width at half depth)

| Film | Object, distance | Width px | Line colour | Contrast (0–255) |
|---|---|---|---|---|
| Mirror 0.0 | table, very near | **5.6** | `#380600` | 101 |
| Mirror 0.0 | piggy bank, very near | 5.0 | `#1d0000` | 182 |
| Mirror 22.5 | barrel table, near | 5.1 | `#231106` | 94 |
| Mirror 14.6 | car, near | 2.7–3.9 | `#1e0c12` | 71–87 |
| Mirror 14.6 | house, middle | 2.1 | `#313439` | 95 |
| Mirror 14.6 | houses, far | 2.0 | `#464268` | 72 |
| Jar 42.8 | wall, near, night | 4.0 | `#0a0a43` | 74 |
| Jar 4.0 | jar body, near | 2.1 | `#3d2915` | 127 |
| Jar 27.6 | gate wall, middle | 1.7 | `#392615` | 161 |
| Jar 15.2 | balustrade, near | 1.8 | `#594548` | 101 |
| Jar 15.2 | castle wall, middle | 1.9 | `#b1afb0` | 47 |
| Jar 15.2 | town, far | 2.5, blurred | `#a09da2` | 56 |
| Jar 15.2 | mountains, farthest | no ink, only tone edges | `#aab8d2` | 39 |
| Rail 29.5 | wagon boards, near | 5.3 (gaps, not ink) | `#261c1d` | 65 |
| Rail 18.0 | cliff cracks, middle | 3.0, sparse | `#7b4733` | 77 |

- **Width falls from about 5 px to 2 px and then stops.** Distance is shown by *colour*: near lines are dark brown, far lines move towards the haze.
- **Mirror fades mildly:** line brightness 18 → 52 → 71 from near to far. **Jar fades strongly:** 75 → 158–176.
- Line colour is a dark version of the local hue: red-brown on wood, navy on night stone.
- Limit: the script also catches texture and shadow gaps. The rail rows are therefore upper limits for "ink". By eye, rail rock and metal have no outline.

### 4.3 Surface style

- **Wood, mirror:** 2–3 close tones, thin wavy grain lines, visible nails, black-brown board gaps.
- **Buildings, mirror:** horizontal siding lines, simple windows, purple shade side.
- **Ground:** one flat colour, soft blotches, a few drawn pebbles, tyre tracks as darker bands.
- **Stone, jar:** big irregular blocks, 1.7–2 px joints, a few blocks lighter or darker, soft dirt gradient.
- **Hero prop, jar 4–10:** real geometry with hard-edged light bands. Gold heads have yellow highlights, brown shade and thin ink.
- **Foliage:** trees are clusters of rounded blobs with an outline, lighter leaf dabs on the lit side. Poplars are stacked blobs. Grass is separate long blades near the camera and flat colour far away.
- **Hills:** flat green with short dark scribble strokes, `#8ec353` lit and `#75a340` shade.
- **Clouds, mirror/jar:** round puffs with a flat base. Lit `#fef2da`, underside `#b5b8f1`. No ink. Rail clouds are soft and realistic.
- **Rock, rail:** colour strata bands, bumpy relief, sparse dark cracks. **Ballast:** individual 3D pebbles.

### 4.4 Shadow and light (M)

| Case | Lit | Shadow | RGB ratio | Edge 10–90 % |
|---|---|---|---|---|
| Mirror 2.0, post on ochre | `#e39b3c` | `#724b49` | .50 .48 1.22 | 7 px |
| Mirror 2.0, second shadow edge | `#dd984e` | `#744e52` | .52 .52 1.05 | 7 px |
| Mirror 22.6, wall in sun | `#f8bc9d` | `#6c312e` | .44 .26 .30 | 12 px |
| Jar 9.5, jar cap | `#a9978e` | `#4a4455` | .44 .45 .60 | 14 px |
| Jar 9.5, jar right rim | `#b7adad` | `#42404d` | .36 .37 .45 | 5 px |
| Jar 4.0, second band | `#8a8893` | `#797583` | .88 .86 .89 | 15 px |
| Rail 1.6, ballast | `#a18486` | `#212a51` | .20 .32 .60 | not measured |

The deepest shadow in mirror 2.0 is indigo, `#211b46`.
Simple formulas that reproduce these pairs:
- **Storybook:** `shadow = 0.42 × lit + (19, 10, 48)`. For grey stone use `+ (3, 5, 25)`.
- **Vivid:** `shadow = 0.20 × lit + (1, 16, 54)`.

Highlights: white curved streaks on glossy props, a pale edge line on stone. Light shafts and dust appear in the betting room (mirror 22). Glow surrounds flames, sun, moon and the engine lamp (core `#fffdff`).

### 4.5 Palettes (M)

**Mirror, day:** sky `#367ff7` → `#61a3ff` → horizon `#eee7e2`; cloud `#fef2da`; ochre ground `#e3a044`; clay track `#c25a22`; hill `#8ec353`; grass `#55943c`; far fields `#afd58d`; haze `#bedce7`; red wood `#dd501b`, shade `#4d1811`.
**Mirror, interior:** boards `#8b5c49`; sunlit wall `#f4af8f`; shaded wall `#3c3241`; blackboard `#121524`; red wallpaper `#68202a`; sun patch `#f9e4a8`; paper floor `#8e7c6a`.
**Mirror, dusk:** sky `#342485` → `#8c38a7` → `#ec5180` → `#ff9566`; grass `#5f702e`.
**Jar, hall:** stone `#6f5437`; jar lit `#ddc198`, shade `#3f3f55`; damask `#62322a`; throne `#965d2f`.
**Jar, day:** sky `#b2d5f6`; haze `#e7e6ee`; wall `#d0cdcc`; carpet `#a2423f`; road `#d9b57b`; balustrade `#e0d4c8`.
**Jar, sunset and dawn:** sky `#ed797d` → `#ffd293` → sun `#fffced`; dark hill `#290e23`; dawn sky `#fdbe7d`; dawn field `#e7bc90`.
**Jar, night:** sky `#1b51c5` → `#286bdd`; hill `#15457f`; stone `#696bab`; floor `#826396`.
**Rail:** cliff orange `#f87929`, red `#fb4323`, in shade `#630f1a`; sand `#d6673b`, bright sand `#fa9d5e`; sky `#2e68cd` → `#72a8ea`; distant mesa `#5c70bb`; abyss `#0f278e`; ballast `#8e6b6c`; shadow `#212a51`; hot metal `#b923b9` at the violet end; station brick `#653635`.

### 4.6 Saturation and value by plane (M, medians)

| Plane | Mirror day | Jar day | Rail day |
|---|---|---|---|
| Near | S .59–.88, V .58–.89 | S .11, V .88 (stone) | S .72, V .84 (sand) |
| Middle | S .59–.69, V .77–.81 | S .02–.14, V .61–.82 | S .84–.86, V .97 (cliff) |
| Far | S .17–.34, V .85–.91 | S .05, V .83 | S .51, V .73 (mesa) |
| Haze | S .05, V .93 | S .03, V .93 | blue, S .49–.89, V .56–.91 |

Whole-film averages (1 frame every 1.5 s):

| | S p10 / p50 / p90 | V p10 / p50 / p90 | Black p1 | White p99 |
|---|---|---|---|---|
| Mirror | .16 / .45 / .70 | .31 / .59 / .89 | 33 | 238 |
| Jar | .19 / .40 / .66 | .32 / .56 / .82 | 35 | 230 |
| Rail | .22 / .54 / .77 | .28 / .62 / .87 | 31 | 229 |

Blacks are lifted to about 33 and whites stop near 230–238. The rail average is .09–.14 more saturated than the others.
**Vignette:** almost none in flat skies (edge within about 0–4 % of the middle at mirror 2.0 and 53.4; about 6–8 % at rail 5.0). Interiors look clearly darker in the corners. Corner brightness averages 72–77 % of the centre, but that also includes composition.

## 5. Flat layers or real 3D?

Method: feature points tracked frame to frame, then compared by region.

| Shot | Result | Meaning |
|---|---|---|
| Jar 8.33–9.00 | back wall and throne move **+115 px**; front carpet moves **−169 px**, front frog **−121 px** | real orbit around the jar. Hard cel edges stay fixed to the world. |
| Mirror 14.0–14.5 | cloud −34 px, hill −62 px, near car **+153 px** vertically | real depth in the street |
| Jar 14.67–15.20 | mountains, town, castle and army all move −119 to −123 px, scale .953–.976; near statue +46 px | the far set moves almost as one card at this distance |
| Jar 42.07–42.57 | moon, hill and tower under 5 px; near wall +27 px and scale 1.14 | background nearly static, near wall is real geometry |
| Jar 46.53–47.07 | palace, tree, jar and grass all scale .975–.980 with .14–.24 px error | works like flat layers under a slow zoom |
| Mirror 16.27–16.80 | fields, crate, grass scale 1.003–1.013; frame 1.017 | near-static set, tiny push-in |
| Rail 2.2→2.8 | background turns from cliff to open track; hero stays flat and gets a new drawing | billboard in a 3D world |

- **Always flat:** people, their hats and hand-held props, crowd members. Evidence: same outline ratio at every size, light side painted in, 1-frame turns.
- **Real 3D:** ground, buildings, cliffs, rails, locomotive, hero props, near walls.
- **Probably cards (G):** clouds, mountains, far town, distant trees.
- **Characters cast shadows** in the 3D world. A stick-figure shadow lies across the ballast at rail 2.8.
- Limit: tracking failed on fast rail shots (1.5–2.5 s and 14 s), so the rail result rests on viewing frames.

## 6. Build spec for three.js

Measured targets are marked M. Values marked G are starting points: render one frame, compare with section 4, then tune.

### 6.1 Shared rules

- Draw characters to a canvas texture at 2× their largest screen size. Bake ink, rim and body shading in. Use an unlit material with a scene tint: day `#ffffff`, hall `#fde3d0`, night `#b7b1e9` (M).
- Exclude characters from the edge pass. Otherwise they get a second, even outline that destroys the offset look.
- Keep billboards facing the camera around the vertical axis. Swap the drawing for turns.
- Cast character shadows with an alpha-tested plane aimed at the light.
- Edge pass: Roberts or Sobel on linear depth, normals and an object-ID buffer. ID edges give the cleanest prop outlines.

### 6.2 Numbers (at 720 wide; ×1.5 for 1080)

| Setting | Storybook (mirror/jar) | Vivid (rail) |
|---|---|---|
| Ink width, nearest props | 5 px (M 5.0–5.6) | 0–1.5 px (G) |
| Ink width, near / middle | 3 px / 2 px (M) | 0–1 px (G) |
| Ink width, far | 1.5–2 px (M) | 0 |
| Ink opacity near / far | 1.0 / .45 (G, from contrast 101 → 47–56) | .35 / 0 (G) |
| Ink colour | local colour × .25, mixed 50 % with `#2b1c2b` (G) | crack lines only, `#7b4733` (M) |
| Far ink colour | moves to haze: `#464268` or `#a09da2` (M) | – |
| Depth threshold | relative step > 1.5 % of distance (G) | > 4 % (G) |
| Normal threshold | angle > 30° (G) | > 60° (G) |
| Texture lines | drawn into the textures: joints, boards, siding | cracks, plank gaps, strata |
| Light steps | 2 main steps + 1 weak step at 88 % (M ratios) | continuous Lambert, bump or normal map |
| Step edge softness | 5–14 px (M), smoothstep width .04–.08 (G) | continuous |
| Shadow colour | `.42 × lit + (19,10,48)` (M fit) | `.20 × lit + (1,16,54)` (M fit) |
| Cast-shadow edge | 7 px (M), PCF soft | 4–8 px (G) |
| Key light | warm `#ffe2b0`, 35–45° high, from the left (G) | warm `#ffd9a0`, 25–35° high (G) |
| Ambient / hemisphere | sky `#b9c4f5`, ground `#c9a27a`, .55 (G) | sky `#4a6fd0`, ground `#a8482a`, .35 (G) |
| Fog colour | `#e7e6ee` jar, `#eee7e2` mirror (M) | `#5c70bb` far, `#0f278e` below (M) |
| Fog amount at far plane | 55–65 % jar, 15–25 % mirror (G, from line fading) | 60–80 % (G), plus height fog in the canyon |
| Bloom | threshold .85, strength .35, radius .5; night flames .7 (G) | threshold .8, strength .5, radius .6 (G) |
| Vignette | 0–4 % outdoors (M), 25–30 % indoors (G) | 6–8 % (M) |
| Grain | 0 (M) | 0 (M) |
| Median saturation target | .40–.45 (M) | .54 (M) |
| 90th-percentile saturation | .66–.70 (M) | .77 (M) |
| Black / white point | 33–35 / 230–238 (M) | 31 / 229 (M) |
| Depth of field | blur the background in close-ups (seen, not measured) | macro shots only (G) |
| Sharpening | light, .2–.3, radius 1 px (G) | same (G) |

### 6.3 Acceptance test for each render

1. Head outline ratio L : R : bottom is 1 : 2.5 : 3.
2. The nearest world line is about 2.5 times wider than the farthest line, and the far line is visibly paler.
3. Shadow on warm ground is plum or navy. If it is only darker brown, the shadow formula is not active.
4. Whole-frame S median falls in .40–.45 (storybook) or .50–.58 (vivid).
5. No pixel area is pure black, apart from captions.
6. At a 25 px head, each role can still be named from hat and colour.

## 7. Limits of this study

- The body and limb table was read from grids, not fitted by script.
- Mouth interior, tongue, sweat and separator colours were read by eye from crops.
- Edge thresholds, fog amounts, bloom, light angles and sharpening are guesses. The films cannot reveal the original settings.
- Rail has phone interface over the first .7 s and the last 1.5 s. No measurement uses those parts.

## Realistic world, fast enough (from film 8)
`films/low-bridge/web/` is the example: `valley.js` (land, water, materials), `stonebridge.js`, `village.js`, `props8.js`.
- **Materials** come from `real.js`: `relief()` bakes colour, bump and roughness of stone, wood, straw or soil once and keeps them in `texcache/`. Use them through `MT.stone()`, `MT.oldwood()`, `MT.plank()`, `MT.soil()` and so on.
- **Only wet or metal things need the expensive standard material.** Dry stone, wood and soil look the same with Lambert and bump, and the picture is drawn in half the time (6 s down to 3 s per frame and process).
- **Cut the land into tiles and the forest into cells** (`REAL.cell`), so the engine skips what the camera does not see.
- **A dark wall is a wrong sun.** Make a second light with the same sky and the sun on the other side (`vDay`, `vWest`) and change it inside a fast pan.
- **Bump that is too strong looks like carpet.** Start at half of what seems right and judge at full size: small previews show grids and jagged lines that are not in the final picture.
- **A cut-open model** (teapot, pipe): clay walls in one warm colour, water flat and bright with a white surface line. The surface stays level when the pot tilts: that is the proof.
- **Mirror and clipping:** after the mirror pass, draw one empty scene without clipping planes (`NOCLIP` in `valley.js`). Without it everything drawn after the water is cut off at the water line: feet, walls, splashes.
- **Spray, steam and dust must erase the lines behind them.** The ink and contact-shadow passes only know the solid world, so they drew the bricks of the wall on top of the water jet: white bricks instead of water. The `Spray` class now writes a negative line strength into alpha, and both passes respect it. Small previews hide this fault; look at one full-size picture of every water shot. `tools/sprayframes.mjs` lists the frames that use spray, so a later fix redraws only those.
- Water jets: 2,000 or more soft particles with one parabola, a head that runs out over one second, mist where they land. Show them from the side and a little below, with dark forest behind.
