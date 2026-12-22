# GAP: what the next film must change to beat mirror, jar and rail
Measured on the finished files; "ours" = The Bread Ovens. Pictures next to this file: `cmp_1_hook.jpg`, `cmp_2_characters.jpg` (row 3 = the recipe below, drawn), `cmp_3_wide_close_light.jpg`, `cmp_4_new_hook_plan.jpg`.

## The 15 changes, biggest effect first
1. **Break something at 0.20 s and again at 3.98 s.** The shovel hits on "dug", the river hits on "flooded"; ours changed nothing for 2.8 s.
2. **6 framings or more in the first 5 s, none held over 1.0 s.** References 4-5, ours 2.
3. **Camera low and diagonal.** 30 % of the keys under 1 m (ours 1 %), 40 % turned more than 20 deg off the street axis (ours 94 % within 15 deg), fov 65-80 wide and 50 close.
4. **Three positions nobody used:** up from the ditch floor to a ring of faces, lens on the water line (y -.70), orbit round the buffalo while the street changes.
5. **Effects louder first, then more.** Median peak from -17 to -9 dB against the voice, 4 hero hits at 0 to +1, then 1.5-1.8 attacks per second (ours .67).
6. **Bass and width.** 20-60 Hz up 6 dB, .5 low hits/s (ours .19), 1.2 left/right hits/s (ours .51), .3 s of near silence before each hero hit.
7. **Much darker middle.** Median luma 138 to 105-112, area under luma 60 from 13 % to 22-28 %, one new light state per act.
8. **Long violet shadows toward the lens.** Shade = .25 x lit + (14,13,67); that is .38-.44 of the lit luma, ours was .62-.66 (jar is softer than the other two).
9. **Heavy-side outline.** 2.5 % of the head width on the left, 7.6 % right, 8.4 % below; ours is a 5 % compass circle.
10. **Head with volume.** Flat to .75 r, then 14-28 levels darker on the right and bottom only (ours 5-8), warm rim on the left.
11. **Body = one cylinder.** Light strip, flat, dark last quarter at x.60-.75; black ink only on the silhouette, no weave.
12. **Face of five marks.** Two black brows, two eyes, one mouth; no nose, no lavender blots, hair drawn over the outline.
13. **Hands do a job.** Every speaker touches a thing and leans 10-25 deg; ours stand frontal and dance on the spot.
14. **One star per picture.** Edge density .141 to .09 or less, at most 3 readable heads in frame 0, no black ink on background things, background blur 9-12 px in close-ups.
15. **Let things star.** One lush glossy object per act at 45 % of the width or more, 15-25 % of the seconds without a face (ours 7 %), heads of .40 W or more in 10-15 % of the seconds (ours 6 %).

## A. Characters: drawing recipe
Numbers in [ ] are `char2d.js` canvas units; r = half the white width [97]. Measured gaps are in points 9-13.
| part | recipe |
|---|---|
| head outline | ink ellipse centre [5,5] rx [107] ry [101], white ellipse centre [0,0] rx [97] ry [90] on top; edge uneven by 1 %, two slow waves |
| head volume | radial gradient centre [-16,-16] radius [128]: 0-.66 #eaeef7, .74 #dadcf1, .86 #d5d2ef, 1 #cfc9ec. Warm people #fbe1d4 > #ebcdc8 > #e6c2c3 |
| head gloss | no white dot on white heads. Arc at .90 r from 165 to 230 deg (left to upper left), width [5], #f0e1ad alpha .9. Hats and coloured heads: same arc, white, alpha .8, width [4] |
| body | horizontal gradient in the cloth colour: 0-.10 x1.13, .14-.58 x1.0, .75-1 x.60-.75, dark side toward violet. Proposed: crimson #d8323a > #961e3e, gold #f2b632 > #a8661f |
| lines inside the body | cloth colour x.55, width [2-3] |
| face | brows in INK; eyes at ±.28 r; blush only when somebody blushes |
| arms | one unbroken stroke [12], round caps, hand dot 21 across, far arm lighter (#5c4959 against #311f2b); sleeve only as a short cuff at the shoulder, no gaps at elbow or wrist |

Bug to avoid: our head outline runs **through** the wig curls (1.4, 13, 37, 55 s). Draw hair and hat after it.

## D. Sound: density and level
dB against the voice of the same film. "Attacks" = one automatic test on all four films; it also catches music hits, so compare only.
| | mirror | jar | rail | ours | next film |
|---|---|---|---|---|---|
| attacks per second | 1.72 | 1.91 | 1.45 | **.67** | 1.5-1.8 |
| attacks in the first 5 s | 14 | 15 | 4 (from 1.0 s) | 6 | 12-15 |
| longest hole without an attack, s | 2.6 | 2.5 | 2.5 | **6.4** | 2.5 |
| low hits 25-85 Hz above -16 dB, per s | .80 | .62 | .32 | **.19** | .5 or more |
| average level 20-60 Hz | -23 | -23 | -28 | -30 | -24 |
| left/right hits per s | 1.15 | 1.53 | 1.17 | **.51** | 1.2 or more |

**Our effects are not too few, they are too quiet.** Our effects track has 112 peaks (1.67/s), but the median peak is at -17 dB and only 1 % of the time is above -6.
- Levels: hero 0 to +1 (4 per film, was max 2) · story -5 to -6 (was -8) · light and tick -10 to -11 (was -13/-14) · beds -13 to -14. Median peak -9, top quarter above -6.
- Tails: hero .8-1.5 s with a 40-60 Hz body · story .3-.6 s · tick .06-.12 s. Take 3 dB out of the effects at 3-8 kHz (ours is 4-5 dB sharper there).
- .3-.4 s of near silence before each hero hit, music down 4 dB for .5 s after it. Always on the contact frame.

**The 25 effects** (H hero, S story, L light; seconds from the recorded voice): 1 shovel slam H .20 · 2 slabs past the lens S .3 · 3 crowd gasp S 1.5 · 4 chewing stops, one dry moo S 3.0 · 5 flood H 3.98 · 6 lens gulp L 4.85 · 7 hat-wing twang L, every turn · 8 ladle clang S 8, 37.6, 46 · 9 one drop, umbrella pop S 12 · 10 heap slumps S 15 · 11 plaques drop S, three rising notes 20, a wrong fourth 29.5 · 12 shovel "schlonk" S, 3 pitches, 8 times · 13 tea-house door creaks onto nothing S 23.5 · 14 scissors snip, stop L 25 · 15 eight men strain, one ear flick L 27 · 16 dungeon clank, bath bubble L 32, 34 · 17 reel ticks, hook "tok" on dry mud S 35.5 · 18 coin ping L 38.5 · 19 plank out of the dam: suck, crack, .4 s nothing S 41 · 20 river H 42 · 21 stall and chair set down, small ding L 45.5 · 22 slurp, fish flop S 46.8 · 23 log knocks as a tuned xylophone S 52 · 24 raft groan and bump S 54.5 · 25 old palace slides into the hole H 62.5, then a solid "tok tok" under the emperor's foot 67.3. Bead clack = the emperor's motif. With repeats: about 100 events.

## C. Light recipe
| luma | 5 / 50 / 95 % | area under 60 | one second in ten has a median below | edge density 0-3 s |
|---|---|---|---|---|
| mirror · jar · rail | 43/110/217 · 48/110/194 · 37/99/186 | 22 · 19 · 29 % | 54 · 71 · 48 | .077 · .064 · .089 |
| **ours** | 43/**138**/225 | **13 %** | **108** | **.141** |

Warm key from behind the people, on the left, 25-30 deg high, so shadows run toward the lens and to the right; display-value formula in point 8, hard edge near, soft far. Dark comes from shadow areas, not from ink. One soft light source per act (embers, sun behind the gate, lantern): additive disc #ffd27a, alpha .5 to 0 over 2-3 times its size. States: hook hard noon · burnt palace violet dusk · digging warm afternoon · riverbank blue dawn · forest gold morning · refill sunset · close clean morning. Blur at 1080 wide: background sigma 9-12 px in close-ups, near foreground 9.

## Hook, 0-5 s, on the recorded words (`film/web/words.js`; fov vertical; projected in `cmp_4`)
| s | words | camera p > l, fov | picture | question |
|---|---|---|---|---|
| 0.00 | He | [-.95,-3.05,1.2] > [-.1,-1.25,-2.4], 72 | ditch floor; minister in the air at (-.85,-1.2), head .30 W, against the sky, shovel up; right behind, the buffalo on its pillar | who is that, and why is there a buffalo? |
| 0.20 | dug | same, l.y -1.75, 3 frames shake | **HERO 1** blade bites beside the lens, slabs fly past it, one covers it for 2 frames | |
| 1.00 | the emperor's | [-1.9,.3,4.4] > [.1,-1.2,-4], 68 | climbs over the edge | |
| 1.75 | street | [-3.4,5.6,7.4] > [.1,-1.7,-9], 62 | high diagonal: the whole main street is a trench to the burnt palace, rim full of people | who allows this? |
| 2.74-3.25 | buffalo | [-.7,1.05,-.75] > [1.0,1.1,-5], 50 | dives and **stops dead**; horns .82 W; music out, it chews, blinks at us | why not the buffalo? |
| 3.60 | and then he | [-2.5,1.5,-6.6] > [.9,1.0,-4.2], 58 | orbits behind its horns (this is the film's one whip) | |
| 3.98 | flooded | [0,1.7,-9.4] > [.75,.8,0], 60 | **HERO 2** a wall of water (z +6, 1.9 m high) behind the buffalo, which goes on chewing | he did what? |
| 4.55 | it. | [-.3,1.35,-10.2] > [.2,.55,0], 62 | we fly backwards; minister surfs the shovel, head .29 W; customer sails past in the chair | |
| 4.85 | | [-.3,1.0,-12.4] > [-.15,1.45,0], 62 | head .44 W, water swallows the lens; it clears on shot 2, the ring of faces | |

Two changes to DIRECTION.md: the high look on "street" (from the floor nobody can see that it *is* a street), and an orbit instead of a swing (the buffalo stays the fixed star). Keep the left rim (x -3 to -4, z -3 to -10) empty of people: the orbit passes there. Start the wave at 3.3 s behind the buffalo, heard before it is seen.
**Theirs:** mirror = a crime about to happen, smash at .93 · jar = hand in a dragon's mouth, crash zoom at .7 · rail = the man saws, the train comes, sweeps past at 3.3 · ours = a dancing general, no danger, no question.

## B. Camera, measured
| | mirror | jar | rail | ours |
|---|---|---|---|---|
| seconds seen from below waist height | 2 % | - | 38 % | 0 % |
| seconds inside or through an object | 5 % | 20 % | - | 4 % |
| fast motion (over 12 px/frame at 720) in 0-5 s | 21 % | 25 % | 49 % | 15 % |

They use, we never do: rail-level macro with huge pebbles, a thing's top as foreground (jar lid, counter), shots through bars, 90 deg orbit, flight over an abyss. Head size is **not** our problem (median .26 W, theirs .14-.25).

## Limits
Head sizes and angle classes were read by eye at 1 frame per second (±1.5 % of the width). Outline and shading: about 4 heads per side. Shadows: 3 patches per side. Rail has a phone overlay in its first .8 s. Faces per second: not measured. Glow, light states, fov, "proposed" colours and all targets are judgement, not measurement. The hook was checked as a block projection, not as a render.
