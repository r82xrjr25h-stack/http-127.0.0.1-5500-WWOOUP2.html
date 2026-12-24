# Playful mode: louder jokes, stronger pictures, more sound

Use this when the film should feel more playful, bigger or louder than the default. The numbers come from measuring the three reference films against our fourth film and then building the fifth (`films/minister-ditch/`). It beats the references where they are weak: number of ideas per second, faces, viewer's part, loop.

## Contents
1 Hook · 2 Camera · 3 People · 4 Light · 5 Sound · 6 Team work · 7 Files

## 1. Hook (first 5 s)
- Frame 0: the star in mid-air, face to us, joyful, tool raised, against plain sky; one witness who does not care behind.
- **Break something at 0.2 s and again at about 4 s.** Those are two of the four hero hits of the film.
- 6 framings or more in 5 s, none longer than 1 s, one of them a dead stop: everything goes quiet and the witness blinks at us.
- One thrown object links the framings: the slab that flies up at 0.2 s falls through the high view and lands beside the witness on the witness's word.
- If the subject is a place (a street, a river), show the *whole* place once from high up. From inside nobody can see what it is.
- The last frame of the film copies frame 0 as closely as possible (same pose, same camera): the loop hides itself.

## 2. Camera
- 30 % of the keys under 1 m, 40 % more than 20 degrees off the axis of the street, field of view 65-80 wide and about 50 for faces.
- Three positions that always work: up from the bottom of a hole to a ring of faces, lens on the water line, orbit round something that does not move while everything around it changes.
- **Repeat a camera on purpose.** Orbit the buffalo while the street is dug up, and again, same path, while it is filled. The viewer sees the change without a word.
- No still camera under a line of more than 1 s: glide sideways past a row of faces, or creep in. A picture that rests for 2 s looks finished to the viewer.
- Cover the lens to change places: foam, a flying slab, a straw hat. Cheaper and funnier than a dissolve, and two of the same person never overlap.
- Do not follow somebody from behind for more than about a second. Let them look back over the shoulder.

## 3. People
- One star per picture, at most 3 readable heads in frame 0. Heads of .40 of the width or more in 10-15 % of the seconds.
- Give the lead a **body part that acts by itself**: the minister's hat has long wings that slap whoever stands too close. Three times, each time one note higher.
- A crowd laughs one after another, each with a different laugh, and stops one after another.
- The politest gesture for the rudest act: he bows, then carries your door away. The owner knocks on it later, in the new wall, and he opens it from inside.
- Jokes that cost no words: live fish in the soup that looks at us, a chair with a half-shaved customer that sails past, a girl who casts her rod into a dry hole and has a fat fish at the end.
- Three problems = three boards on strings that fall in on three notes. Every solution ticks one, always with the same sound. A fourth board with the wrong note is a joke by itself.

## 4. Light
Median luma 105-112 (not brighter), one new light per act, long violet shadows toward the lens. The darkest act must not be the longest. Close shots: shadow box `size` 9-16, otherwise shadow edges show steps.

## 5. Sound
| | target |
|---|---|
| effects, median against the voice | -9 dB; hero hits 0 to +1 dB, four or five per film |
| attacks | 1.5-2.3 per second, 12-15 in the first 5 s, longest hole 2.5 s |
| low hits under 85 Hz | .5 per second |
| clear left or right | 1.2 per second |
| before each hero hit | .3-.4 s of almost nothing, music out too |
| voice clarity (`tools/mix.py` prints it) | .70 or more, no key word under .60 |
- Use real recordings for crowds, water, animals and collapse (ElevenLabs sound effects, about 40 credits each), and synthetic layers for bass, bite and tuning. `sfx5.py` does both; without the recordings it falls back to synthesis.
- Put effects on **picture contact frames**, taken from a cue list each shot builder writes (`frame | effect | where | loud`), never on word frames.
- If a hit lands on a word that matters, keep its bass and its crack and cut a hole into its debris at 1-4 kHz for 10 frames. If a hit can come 2 frames later, move the picture.
- Running gags need the same sound every time (door: creak, tok-tok), or the same sound rising (hat wings: A, C#, E).
- Clap track, coin gong, whistle: one of each per film. The joke is the silence after it.

## 6. Team work with several agents
Works well for a 70 s film: one person each for cast, set A, set B, sound, then four shot directors (hook, comedy, spectacle, payoff) with their own folder and page server on their own port. Shared web files are symlinks and read-only; each director owns one `sN.js` that exports `ROWSN`.
- Fix the **handover pictures** first: camera, light, places, state of the set at each border frame.
- Fix a table with the state of the story (water level, how much is built, who has a beard).
- Each director writes `cues_N.md` and `shot_N.md` early, and says what is weak.
- Never judge stills only. `draft.sh FROM TO NAME` makes a small moving film and sheets with one cell per 4 frames: boring camera, faces under captions and jumps show up at once.
- At most two render processes per person on 4 cores.

### Lessons from film 6
- *(Out of use since film 8, see `series.md` section 7.)* Give the machine a face. Now the people around it react instead.
- **Let the music be the mechanism.** One scale, down for loading and up for unloading. The viewer feels the lift before the narrator says it.
- **Check the path of the camera, not only its stops.** A flight from one good framing to another went through a person: one frame of a giant cheek reads as a hard cut. Put a key on the free side and let people slide past.
- **After a hit, look at the mouth.** The handle of the shovel lay across the laugh at the strongest moment. Lower the hand, keep the face free.
- Under 170 effects for 71 s was better than 230: write all, then list the frames to leave out in `OUT`.

### Lessons from film 7
- **Look at every 4th to 6th frame of a pan.** The stops were good, but between them the camera saw an empty quay or a wall. Bring the two people closer together, or put a face on the way.
- **Give a long flight one stop with a face.** From the ship to the buffalo the camera now meets a scared bread ship.
- **Check the word index at the start of each shot.** Two shots began one sentence too early because the number of the word was wrong; stills looked fine, only the moving draft showed it.
- **A list or a map needs its hero in front.** The price list alone was dull; with the minister running away from it, it is a joke.
- **People who change place inside a shot must walk there.** An `if (f < 532)` with two positions made two men jump in one picture. `lint` reports it as "body jumps", `qa` as a "square flash": look at every such frame before the full render.
- **Foam and smoke must not cover the winner.** Move the burst behind the character and leave the face free.
- `shake` tables end at a fixed length: a time after the end gives "non-finite" and stops the render. `|| 0` at the end.

### Lessons from film 8
- **Climb to the worried face.** Eight seconds of a wobbling tower from below were dull; now the camera climbs it, meets the mason on top, and falls back when it breaks.
- **Captions sit at 70 % of the height.** Tilt the camera down a little so faces stay above 60 %, above all in views from below.
- **An explanation needs a moving camera too.** Teapot: wide, orbit left, close to the spout while the water climbs, back to the laughing faces.
- **Light effects by 1 dB and leave 50 of 196 out** brought the clarity from .70 to .72 without making the film quieter.
- **Every sixth frame of the whole film on three sheets** takes five minutes and finds more than any single picture.

## 7. Files of this mode
| file | gives |
|---|---|
| `web/cast5.js` | 13 people, buffalo, egret, props in the hand, poses (`dig`, `hang`, `knock`, `push`, `bow`, `popOpen`), plaques, thought clouds, `recolor()` for crowds. API: `films/minister-ditch/notes/char.md` |
| `web/ditch.js`, `web/sets_street.js` | old Chinese main street: digging it up, dam, flood wave, rafts, new wall. `notes/street.md` |
| `web/palace.js`, `web/sets_palace.js` | burnt palace, throne, heap that slides, new palace, view under the paving. `notes/palace.md` |
| `web/base5.js` | example of a small base file that all shot files import |
| `web/nile.js`, `web/cast6.js`, `web/base6.js` | Egypt: river bank, ditch, city by the sea, cut-away with water and earth, stone needle, two boats with faces and rocks, seven lights; the series cast in Egyptian clothes; shared shot helpers. Examples: `films/needle-boats/web/s1.js` to `s4.js` |
| `music6.py`, `audio6_example.py` | goblet drum, lute and flute in a Middle Eastern scale; granite rocks, hull bumps, scrapes, big plops |
| `web/ostia.js`, `web/cast7.js`, `web/base7.js` | Rome: harbor, giant ship, grain ships, mud towers, storm cloud, volcano, sea floor, lighthouse; Roman clothes. Examples: `films/sunken-ship/web/s1.js` to `s4.js` |
| `music7.py`, `audio7_example.py` | sea-song with accordion, fiddle, whistle, banjo, tuba; thunder, clinks, flame, coins |
| `web/valley.js`, `web/stonebridge.js`, `web/village.js`, `web/props8.js`, `web/cast8.js`, `web/base8.js` | Japan: river valley, stone bridge with pipes and jets, thatched village, rice fields, teapot, buckets, cauldron; Japanese clothes. Realistic materials. Examples: `films/low-bridge/web/s1.js` to `s4.js` |
| `music8.py`, `audio8_example.py` | village festival with shamisen, koto, bamboo flute, big drum; bucket, stone blocks, gate, water in a pipe, jets |
| `sfx5.py`, `music5.py` | 104 effects, theme "The Dig". `notes/sound.md` lists every name |
| `look.sh`, `draft.sh`, `mux.sh` | contact sheet with captions, moving draft, draft with new sound |

`film.js` plays 18 frames unseen before each frame, so wings, sleeves and beads trail behind. Anything a row switches by hand must be set on every frame of that row; `lag: 0` turns it off.
