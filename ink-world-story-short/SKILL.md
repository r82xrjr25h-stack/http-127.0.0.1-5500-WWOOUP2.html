---
name: ink-world-story-short
description: Make a finished 60-70 second vertical cartoon story Short (1080x1920) where ink-outlined, white-headed cut-out characters act inside a deep 3D storybook world, told by one dry narrator with 1-3 word captions. Covers topic choice, fact check, script with linter, three.js render engine, camera, acting, music, effects, mix and QA. Use it whenever the user wants a Short, Reel or TikTok like "How a Mirror Rigged a Horse Race", "The Ancient Jar That Warned an Empire" or the railroad-gap film, says "ink world", "storybook 3D style", "this cartoon style", "clever trick story", "everyone laughed but he was right", asks for topic ideas or a script for such a channel, or wants one scene, character or set in that look, even if they do not name the skill.
---

# Ink World Story Short

One person does one odd thing, everybody laughs three times, and the last word turns the laugh round. The picture is flat ink people inside a real 3D world, and the camera never fully stops.

The style was measured on three films (Mirror, Jar, Rail). Copy the **grammar**: pace, camera, ink, light, captions, story mechanics. Never copy their characters, sets, sentences, plots or tunes. That keeps the channel original, which matters for monetisation and for the viewer.

## 0. What to read when
| Doing | Read |
|---|---|
| **any new film: recurring hero, buffalo, title pattern** | `references/series.md` first |
| choosing a topic | `references/topics.md` |
| writing or fixing a script | `references/story.md` §1 formulas, §7 linter; example: `references/example-script-gold-box.txt` |
| planning shots | `references/camera.md` §6 (14 moves, 65 s timeline) |
| designing people or sets | `references/art.md` §1-3 people, §4-6 world |
| music, effects, mix | `references/sound.md` §4-5 |
| **"more playful", "more sound effects", "better than the references", or work with several agents** | `references/playful.md` |
| "how did they do that?" | `references/film-mirror.md`, `film-jar.md`, `film-railroad.md` |

Do not load them all. Each step below names the one it needs.

## 1. Standing rules of the channel owner
- 1080x1920, 30 fps, one MP4 of 100-150 MB for a full film. Master -14 LUFS.
- No hard cuts between places: dissolve, portal or a travelling camera. At most one whip. Very little shake.
- No whoosh and no paper-flip sounds, although the references use both.
- **Realistic things, ink people, always lively** (`references/series.md` section 7): not childish, no faces on objects, real materials and light, best quality. Applies to every film without being asked again.
- Nobody freezes: every person on screen breathes, blinks and shifts weight.
- Close-ups a little wider than feels natural. Nothing cut at the frame edge by accident.
- Voice: "Hal - Your Animated Social Media Buddy" (ElevenLabs, eleven_v4). Generate **once per film**, after the script is final: every generation costs credits.
- Facts are checked, and what is invented is listed in the video description.
- Open choice, ask once per channel: the owner's older advice wants a hero name and a closing question to camera. None of the three references has either. Default: follow the references.

## 2. Workflow
1. **Topic.** Offer 3-5, using the six tests in `topics.md`. Search for existing Shorts in plain words *and* in the story's own language. Two sources for the core fact.
2. **Script.** Write it in the lint format, one sentence per line: `BEAT | N or D | text`. Run `python3 scripts/lint_script.py script.txt` until no hard rule fails. Show it to the user before spending voice credits.
3. **Voice.** One generation. Save the audio and the word times that come back with it. If only the audio comes back, do not pay again: `tools/align.py voice.mp3 script.txt raw.json` finds the word times on this machine.
4. **Project.** Copy `engine/` to a new folder and work there. Run `bash setup.sh`, then `./make.sh voice in.mp3 raw.json script.txt`.
5. **Shots.** Fill the shot table (§5). Build sets and props, then one `draw()` per shot in `web/story.js`.
6. **Look.** `./make.sh look "10,48,98"` until frames pass §7. Look at real frames; code that runs is not a picture that works.
7. **Lint** with `./make.sh lint`. Then `./make.sh draft`: the whole film small in about 3 minutes, as pages of every 8th frame. (`./draft6.sh` draws every 6th frame of the whole film on two or three sheets.) Read them like a comic: is somebody in every picture, does each move arrive at the thing the sentence names? Fix here, not after the big render. Then **render** with `./make.sh render` (about 1.2-1.7 s per frame in each of 3 processes on 4 CPU cores without a graphics card, so roughly 13-20 minutes for a 65 s film; resumable, run it in the background).
8. **Sound.** Write `audio.py` from `score.py`, then `./make.sh sound`.
9. **Encode and check.** `./make.sh encode "Title"`, `./make.sh qa "Title"`, then watch a contact sheet of the *finished* file next to the numbers in §7.

## 3. Story in one page
210-250 words, 16-24 sentences, 3.4-3.8 words per second.

| beat | share of words | job |
|---|---|---|
| HOOK | 0-8 % | He + past verb + object + one odd detail. 8-20 words. No reason, no name, no year |
| CHORUS, WORLD | 5-28 % | who laughs, what they are proud of, where we are. One "You see," |
| LOW, second laugh | 28-52 % | it seems to fail; nickname or public loss |
| **TURN "Then ..."** | **starts 50-55 %** | one small physical change |
| COUNT | 6-10 % | two or three steps, same framing |
| JAB 2, third laugh | **ends 70-73 %** | the mocker sees the proof and reads it wrongly |
| BLOW and MECH | 71-93 % | explain → prove, or prove → explain. No jokes here |
| CLOSE | last 6-9 % | one slower sentence; the crowd's own word comes back, turned round, last |

Three formulas with slots are in `story.md` §1: **Head Start** (he knew earlier than they did), **Laughed-Out Alarm** (the warning was right), **Ugly Fix** (nature punishes what looks perfect). Pick one by its topic test.

The narrator never raises his voice, never says "said", never explains the joke and never asks for a like. The film stops on the last word.

### Playful people
A film is playful when the people do something nobody asked for. Give each lead one body habit and one thing that moves by itself, then let the habit fail once.
- **One silhouette joke each:** a moustache wider than the hat, a scarf up to the eyes, tufts of hair like clouds. It must read at 25 pixels.
- **A witness who never speaks.** An animal that stands in nearly every shot of one place, chews, looks at the wrong thing and once looks at us. It costs nothing in the script and pays at the end.
- **Let someone notice the camera.** A thief who sees the viewer and puts a finger to the lips makes the viewer a part of the story in one second. Pay it back near the end.
- **Show what a person imagines** as a pale drawing behind them, and let it obey the words ("and shy!": it hides behind the speaker).
- **A wrong idea gets its own scene**, played completely straight and on the beat: if the paper believes in a hopping monster, everybody hops.
- **Give the witness a small life of its own.** The duck in the fourth film steals bread, gets fatter in every scene, places the only correct bet and wins the last shot. Nobody ever mentions it. One change per scene is enough.
- **Costumes that fool nobody.** Two spies dressed as bushes in every scene, taken completely seriously by everybody.
- **Same words, same picture, same notes.** When a line repeats ("same foot, same foot"), repeat the framing and the music exactly.

### The first frame and the viewer's part
Most viewers decide in the first second, often with the sound off. So the opening is a picture problem before it is a sentence problem.
- **Frame 0 is the odd act at its peak**, not the moment before it. The whip has landed, the silk is squashed, fluff is in the air, the star is on screen. No establishing shot, no person walking in.
- The picture alone must raise the question. Test it: look at frame 0 without text and ask "what is going on here?".
- The second beat arrives before 3 s and is the opposite of the first (a hit, then dead silence while everybody listens).
- **Give the viewer something to do, two or three times:** a choice with a visible cursor ("Go on, pick one."), a clue hidden in plain sight 1-2 s before the choice, a scoreboard, a small forfeit for the wrong choice, a last picture that opens the next story. Each one costs under 2 s and must belong to the plot.
- Never pay with a plea. No "comment below", no "like". The choice itself makes people answer; put the question in the pinned comment.
- Jokes stop during the proof. The play comes back when the answer is out.

## 4. Look in one page
- **People are flat drawings, the world is solid.** White round heads, black stick limbs, dark plum ink. One hat + one saturated body colour + one prop = one role that still reads at 25 pixels.
- **Faces change through a blink:** half closed → closed (mouth swaps here) → open, 4 frames. A shock is the exception: 1 frame, no blink.
- **Ink:** thick and dark near the lens, thin and coloured far away, gone in the distance. Glowing things carry no ink.
- **Shadows are violet or indigo, never grey or black.** One warm light, one cool shadow.
- **Every shot has three depths:** something soft near the lens, the person, a deep background.
- **Light tells the story.** Each act has its own time of day and moves in one direction.
- Two looks share the engine. *Storybook* (Mirror, Jar): warm stone and wood, median saturation .40-.45. *Vivid* (Rail): harder sun, .50-.58.
- No lens vignette. Captions: white heavy Franklin, black outline, centre at 70.7 % of the height, 1-3 words. Keep heads above 67 % and nothing important between 66 and 75 %.

## 5. Camera in one page
- A slow push (.18-.30 % per frame) is the default under any line. A dead stop is a statement: save it.
- A fast move every 2-3.4 s, about **27 frames**, ease `e1`, no overshoot. After it stay slow for .5-1.3 s so the line can be read.
- New framing every 1.4-1.6 s, new place every 3-5 s on a 6-10 frame dissolve, started .05-.2 s after the first word.
- Move toward the thing the sentence names. Never the same fast move twice in a row.
- Vertical field of view 60-80 degrees, roll 0, horizon at 42-48 %.
- Once or twice per film go **through** the story object (`tr: 'portal'`). It is the signature move.

**One flowing line.** Plan the moves as a chain, not shot by shot: where one move ends, the next begins. Mix orbit, pull-back, push through, flight and side walk, and put a slow drift between them. Good links from the third film: out of a printed picture into the place where it is read; through a painting on the wall to the real lake; along footprints into the water; past a person to the thing standing behind them all the time; out over the water to show what is behind everybody's back.
- Following somebody who hops or walks in steps: let the camera follow the **average** of their path over about 19 frames, never the person. Otherwise the picture hops too.
- When the camera orbits, move the person a little the same way, so the face stays in the picture.
- A wide pull-back at the end needs its foreground objects low and closed until the camera has passed them.

Shot table, one row per framing, before any code:
`word # | words | set | framing | move (number from camera.md §6) | who does what on which word | sound`

## 6. The engine
```
engine/  make.sh        every step, see its first lines        audio.py  example score: rewrite per film
  web/story.js  example film: sets once at load, then one draw(f) per shot, then the film([...]) table
  web/act.js    P() pose, walker(), laugh(), reach(), kick(), punch()     web/film.js  transitions
  web/cast.js   LOOK.* people, HATS.*                 web/char2d.js  bodies, faces, expressions
  web/sb.js     storybook sets and materials          web/sea.js     water, pier, boats, sea floor, kelp
  web/city.js   tropical road and traffic jam: cars, vans, three-wheelers, buses, motorbikes, palms, wires,
                flyover deck, T pillar with an arm that turns, pump with dial, street clock
  web/court.js  old China: tiled roofs, hall with painted beams, red walls, lanterns, market stalls, pagoda, bamboo;
                Silk ball, Whip + lash(), Fluff, Iron specks, Cloth (falls and lies), Ants on a path, hen, 3D judge's hat
  web/loch.js   Scottish lake by night, dawn, day, rain: shore, footprints, castle, tents; hippo-foot umbrella stand, umbrellas,
                plaster casts, circus cage; sheep, monster and hippo as drawings (Spr);
                mudAt() throws wet mud from a stamping foot
  web/bread.js  army camp, 1781: house-size brick ovens (also half built), loaves, bread pyramids and walls, Fly (things thrown
                through the air), Smoke columns, Troop (hundreds of soldiers with five moods in one call), tents, boat wagons,
                cannons that aim, palisade, gate, giant padlock, signposts, waving flags; duck as a drawing (DUCK)
  web/cast5.js  13 people of old China with moving hat wings, beads and sleeves, buffalo, egret, props in the hand, thought clouds, plaques
  web/ditch.js  sets_street.js  old main street that gets dug up: ditch, dam, flood wave, rafts, new wall, paving that closes
  web/palace.js sets_palace.js  burnt palace, throne, sliding heap, new palace, view under the paving
  web/gallery.js  test scenes of every set piece      web/engine.js  light, ink, blur, camera
  score.py      fx(frame, sound, class), bed(), finish()     tools/  vo, lint, mix, captions, encode, qa, pause
  look.sh, draft.sh, mux.sh   contact sheet with captions; small moving film of any range + sheets; same film with a new sound
  playful/      louder sound kit: sfx5.py (104 effects), recordings, music5.py, score.py, mix.py, example audio.py.
                Use it with: cp -r playful/* . && mv mix.py meter5.py tools/
```
Everything is a pure function of the frame number, so any frame can be drawn alone and by any process.

**Hang every beat on a word.** `w(i)` is the frame on which word *i* starts. Never type a frame number for a beat: when the voice changes, the film must still fit.

```js
const dawn = { at: at.morn, n: 10, draw: (f) => {
  only('pier');                                             // 1 which set
  setCam(camAt([{ f: 40, p: [0,1,5], l: [.7,.3,2.8], fov: 60 }, { f: 70, p: [.2,3,6], l: [.2,2.4,2], fov: 60, e: 'e1' }], f)); // 2 camera FIRST
  P('hero', f, [-.4, Y, 1.4], { ex: [[0,'smug'],[52,'grin']], touchR: [.1, 2.5, 1.9] });    // 3 then people
  applyLight('sbDawn', [0,0,0], 16);                        // 4 light last
} };
```

**Traps that cost time**
- `setCam()` must come before any `P()` or `reach()`. They read the camera; posed first, a person turns their back or the hand misses the object on random frames.
- `touchL/touchR` are world points: put the object's handle there and the hand lands exactly. When a hand lets go, start the new arm angle from `reach()`, or it jumps.
- Small bright things (gold, sparks, lamps) turn muddy under ink. Use `glowM()`.
- A new prop: build it from `sb.js` materials so it gets painted grain, then look at it at half size.
- If the crowd hides behind a prop, raise and widen the camera before moving people.
- `qa` lists one-frame flashes. A fast object can trigger a false alarm: look at the frame and its two neighbours before you change anything.
- Something large lying on the floor near the lens (a person rolling with laughter) covers the captions when the camera comes in: let them roll out of the picture during the move.
- Dark spikes round a soft thing make it read as an insect. Draw fluff as a bundle of pale strands with one thin outline.
- Words built from small pieces: put all pieces at almost the same angle. Random angles blur the letters.
- A missing import does not stop the page server, it makes `look` hang. Read the log in the output folder first.
- One sky per shot: call `sunBehind()` with one fixed camera key for the whole shot. If the angle switches on a word, the clouds jump and no tool reports it.
- Loudness range under 2: use `finish(ride=[(f0, f1, dB)])`, laughs up 1 dB, suspense down 1.5 dB.
- Copy `gallery.js` idioms for castle, cottage, hall and street instead of starting from nothing.

- Someone leaning out of a car or house window: `bust: 1` (no legs), waist just inside the wall, a strong `lean`. If the frame cuts across the face, move them 10 cm further out.
- People behind a table with something held in front of them: stand them 40-50 cm higher. Nobody sees the feet, and the face stays clear.
- Round puffs are dust. Never use them for mud or water: they read as cannon balls. Heavy things need small clods on arcs (`mudAt`), dry dust needs soft discs without ink (`dustAt`), and anything that flies must stop growing before it reaches the lens. Rain and floating dust in the engine already do.
- Look at four frames at **full size** in the first five minutes of the render, one of each weather. Small previews hide ugly particles, and a label half covered by a plank.
- `skypop` also finds people who jump: a person whose place switches on a word (`x = f > t ? a : b`) needs a way to get there. Let them duck out of the picture and pop up again.
- With `touchL/touchR` the engine steps a person toward the object. Anything they carry (a bag, a bundle on the back) must hang on `A.name.root.position`, not on the place you asked for.
- Put an object *on* somebody's back in front of the body when we see the back, and behind the body when we see the face.
- An umbrella or shield in front of a face fills the whole picture sooner than you think: under a third of the width, close to the face.
- Flat decals on a curled paper disappear at the edges. Give the decal the same curl.
- When people dance or hop in the picture, start the music of that part exactly on the frame of the first landing and hop once per beat.
- A pose that switches with `cond ? {touchL} : {armL}` makes the hand jump. Compute `reach()` in every frame and `lerp` between the two angles.
- An arrow or halo over a head is seen edge-on at eye level. Tilt it about 30 degrees and keep it one head above the hat.
- `ramp(x, a, b)` needs a < b. For a value that runs backwards write `clamp((a - x) / (a - b))`; the wrong order gives 0 without an error.
- A pull-back that starts close and ends wide flies through whoever stands in between. Give the move an upward `arc`, and let the people pop up from below just after the lens has passed.
- People "at" a table: keep them at least 40 cm in front of its edge, or the table top cuts through the flat figure.
- Looking the other way (camera toward +z) turns the scene dark. Keep a second copy of each light with `dir` z negative, or a side light when the shot turns round.
- A view through a spyglass is a ring fixed to the camera. Its material must write 0 into alpha (`CustomBlending`, `blendSrcAlpha: ZeroFactor`), otherwise the ink lines of the scene shine through the black.
- Signs and captions share the picture: a sign at 66-75 % of the height mixes with the spoken word ("NEW YORK place VIRGINIA"). Look at every shot with written words once *with captions burned in*, before the big render.
- A word on a map or sign must not touch a face: keep it on the other side of the frame for the whole move, not only in the first frame.
- A crowd (`Troop`) turns edge-on during a dissolve when it is placed before `setCam()`: two scenes with two cameras are drawn in turn. End every `draw()` with `faceTroops()`. After the big render, look at 4 frames in the middle of every dissolve.
- A crowd hidden behind a wall must show heads and shoulders. Hats alone read as a row of stones.
- The last two seconds need one more small event after the last word starts (a loaf falls on the boss's hat), or the film ends on a still picture.
- **Judge motion on a moving draft, not on stills.** `./draft.sh 0 480 a` shows in a minute what no single picture shows: a camera that rests for two seconds, a face that lives behind the captions, two copies of one person in a dissolve.
- `keyv()` and `track()` count in frames. A track with steps under 1 (0 to 1 progress) jumps from key to key instead of gliding: multiply times and position by 1000. Whenever a pose changes with `cond ? poseA : poseB`, look at every frame around the switch: tools in the hand snap there.
- Never mux a draft while the mixer writes the sound file: copy the file first (`mux.sh` does).
- A dark line along the edge of the picture was the ink pass looking outside the frame. Fixed in `engine.js`. Outline colour is now reset by every light, so scenes can be drawn in any order.
- The payoff shot needs faces in it. A huge object turning alone looks small: put two people with their backs to us in the foreground, then let them turn round.

**Finished films to copy from**, all in the repository, each with `story.js` for the shots, `sets.js` for building all sets once and `audio.py` for a full score:
- `films/highway-wrong-way/` (17 shots, 66 s): modern city, night, machines.
- `films/silk-judge/` (14 shots, 66 s): old China, hook on frame 0, viewer game, hidden clue, robes and hats.
- `films/umbrella-stand/` (22 shots, 69 s): Scotland 1933, six new people, silent witness, linked camera moves, newsroom, museum, hallway.
- `films/bread-ovens/` (15 shots, 67 s): army camp and walled city 1781, big crowds, table map with toys, spyglass view, betting game, march with three characters (army, spies, boss).

- `films/minister-ditch/` (21 shots, 70 s): Kaifeng 1015, the playful mode at full strength: hook with two big hits, wave, rafts, three problems on boards, picture-timed sound, hidden loop.
- `films/needle-boats/` (71 s): Egypt, second film of the series: boats with faces, water that rises, a cut-away that proves the trick, music whose scale goes down with every rock in and up with every rock out.
- `films/sunken-ship/` (68 s): Rome, third film of the series: ship, storm cloud and volcano with faces, a sinking ship filmed three times in one framing, lighthouse at night, sea-song whose notes are the towers.
- `films/low-bridge/` (66 s): Japan 1854, first film with the **realistic look** and the example to start from: river valley with mirror water, stone bridge with pipes that can be cut open, jets, thatched village, teapot as explanation, music whose missing climb arrives with the water

**A new character:** add a `LOOK` entry with one hat, one body colour, 6-10 small details for a lead and 2-3 for a crowd. View it at MS and at 25 px.

## 7. Acceptance numbers
Measure, then look. A film that hits the numbers and bores you has failed.

| check | target |
|---|---|
| script linter | 0 hard fails |
| acting linter | 0 findings, except people the camera deliberately leaves behind |
| median saturation | storybook .40-.45, vivid .50-.58 (single shots .35-.60) |
| time share of the camera | hold 5-14 %, slow 30-37 %, drift 15-25 %, fast 25-40 % |
| hard cuts | 0-1 |
| effects | .55-.85 per second over a full film, at most 2 hero hits, story sound heard 4+ times |
| music under voice | -19 dB, no ducking, one loop and tempo, three or more layer changes on sentence starts |
| master | -14 LUFS +-.3, true peak under -2, loudness range 2-3.5 |
| end | film stops .5-.9 s after the last word |

## 8. Deliver
Send the MP4 with: title, two alternatives, a description that says what is dramatised and lists the sources, and the sources themselves. If you delivered only a scene or a test, say so.
