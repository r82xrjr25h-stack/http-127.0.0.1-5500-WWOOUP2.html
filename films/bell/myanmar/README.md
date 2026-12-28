# The bell that came up on bamboo (King Singu's bell, Shwedagon, 1825-26) - Burmese film

1080x1920, 30 frames a second, 24 spoken lines (the owner's own edit of the script, word for word), cloned Burmese voice (samples and recordings are not kept here).

What the owner asked for: people drawn as before (white faces, thick ink lines), animals as natural 3D, evening light, one unbroken camera, and above all **clear action**: everybody does one thing at a time that can be read without sound, most of all in the salvage scene.

| Folder | What is in it |
|---|---|
| `voice/` | the lines with caption pieces, recording, scoring, choosing the best take, timing, caption pictures |
| `web/` | the new and changed files; all other modules are the ones in `../../letter/myanmar/web`, `../../curry/myanmar/web`, `../../ear/myanmar/web`, `../../naungyo/myanmar/web`, `../../castle-one-night/web` and `../../needle-boats` |
| `sound/` | music and effects on the picture's hits; the other tools (`sfx5.py`, `mix.py`, `music5.py`, `music6.py`, `alib.py`) are in `../../naungyo/myanmar/sound` |

New modules:

| Module | What it makes |
|---|---|
| `bell3d.js` | the bell (inscription, crown, garland), bamboo poles with hollow ends, the ropes, the net, the crown of poles that turns into a floating star |
| `shwe3d.js` | the Shwedagon platform: great pagoda, bell hall with tiered roof, stairs, small pagodas |
| `river.js` | the river from below: sand and mud, weeds, stones, shafts of light, bubbles, fish, an old catfish, the surface seen from under water |
| `sea4.js` | the harbour above it, in the same metres, so that one camera can go through the surface |
| `bl.js` | stage shared by all shots; `acting()` = pose to pose (wind-up, fast move, overshoot, held pose that breathes) |
| `dive.js` | divers: swim, catch a pole, be dragged up by it, pull it down, wind the rope, brace the feet and heave; `again()` is the endless work cycle of the helpers |
| `cast12.js` | the actors of this film |
| `r1.js`-`r5.js` | the shots; `story.js` puts them in order, `time.js` holds the frames of every spoken piece; `s4.js` is the pattern for previewing one part alone |

The salvage, step by step (lines 16-21): three splashes seen above and below the water at once; the first pole drags its diver up again; pull it down; wind; two heaves; thumb up; the next poles, faster and faster; the little minister ties the pole and themself and shoots upwards; a boat crew hauls in rhythm; the water boils; the star of bamboo lies down flat and the bell stands in the middle of it; the same people hoist it under its beam with two pulls.

Transitions: `sink` and `rise` in `web/film.js` (water line runs through the picture), otherwise the same `wave`, `dive`, `back` as in the letter film.

New sounds in `sound/audio_my.py`: `bronze()` (a Burmese bell struck with a wooden pole; hum, prime, tierce, quint, with slow beating), `uw()` (anything heard through water), `boo()` (hollow bamboo), `pull()` and `ho()` (rope and heave), `boilr()` (water that boils up). `score.py finish(under=[...])` dulls the music while the camera is under water.

Version 2, line 18 ("the buffalo ..."): the camera comes out of the water in the pause before the line, so that the word falls on the buffalo's face. He turns to us, blinks, the eyes pop, the tip of the nose blows up in three pumps, he holds it while the line ends, and sneezes in the pause; the minister shoots out of the water. `Buffalo.at` in `web/wild3d.js` has two options for it: `swell` (0..1.4, nose tip and nostrils grow, darker inside, pinker outside) and `wide` (0..1.4, the eyes pop out); at 0 the animal is the natural one. Sounds: `pump()`, `eyes()`, `tremble()`, `inhale()`, `achoo()` in `sound/audio_my.py`. Rule learnt: a joke needs its face above y = 1237 (captions), large, on the word itself, and nothing else moving until the punch line.

Order: voice takes -> `score_my.py` -> `lay.py` -> `mktime.py` -> `ov.sh` (overview with captions) -> render -> `audio_my.py` -> `mix.py` -> `fcheck.py` -> `encode_v2.sh`.

Traps met here: weeds in front of the lens hide everybody (low plants only inside the view); foam patches must stay small or the river looks like sand; dust under water must not cover the bell; a buffalo needs a bank high enough that head and back are in the air; actors near the edge of a tall picture need the look point between them and the bell.

Facts, uncertain points and inventions are listed in `YOUTUBE-myanmar.txt`.
