# The golden letter nobody answered (Alaungpaya, 1756) - Burmese film

1080x1920, 30 frames a second, about 59 seconds (1759 pictures), 21 spoken lines, cloned Burmese voice (samples and recordings are not kept here).

The look the owner asked for: people drawn as before (white faces, thick ink lines), **animals as natural 3D**, a richer world, a gentle camera from many angles, clear movement.

| Folder | What is in it |
|---|---|
| `voice/` | the lines with caption pieces, recording, scoring, choosing the best take, timing, caption pictures |
| `web/` | the new and changed files; all other modules are the ones in `../../curry/myanmar/web`, `../../ear/myanmar/web`, `../../naungyo/myanmar/web`, `../../castle-one-night/web` and `../../needle-boats` |
| `bake/` | builds the animal bodies (`node elephant.mjs`, `node quad.mjs`) and writes the `.bin` meshes that `wild3d.js` reads |
| `sound/` | music in five notes (D E F# A B), effects on the picture's hits; the other tools (`score.py`, `sfx5.py`, `mix.py`, `music5.py`, `music6.py`, `alib.py`) are in `../../naungyo/myanmar/sound` |

New modules:

| Module | What it makes |
|---|---|
| `wild3d.js` | elephant with one smooth skin, working trunk, ears and tail; horses with tack; buffalo; gulls that fly and rest |
| `prop4.js` | the letter itself (gold sheet that rolls, bends, crumples, glows, takes 24 rubies one by one), the tusk with lid, cushion, table |
| `sea4.js` | Rangoon harbour, a three-masted ship, open sea with evening, night, storm, dawn and fog |
| `euro.js` | a room in London, the long library, the road and coach, the strong room with a turning steel door, the reading room of 2006 |
| `world4.js`, `cast11.js` | the golden audience hall; the actors of this film |
| `let.js` | cast and staging shared by the shots: golden globe, coach, year boards, gold letters in the air, cobwebs, telephone |
| `pal.js` | three small palaces that sink into gold dust |
| `q1.js`-`q6.js` | the shots; `story.js` puts them in order, `time.js` holds the frames of every spoken piece; `s1.js` is the pattern for previewing one of them alone |

New sounds in `sound/audio_my.py`: a glowing pen on gold, rubies, rain and thunder over water, sails, a steel door that opens and shuts, thin gold crinkling, the telephone's "seen".

Order: voice takes -> `score_my.py` -> `lay.py` -> `mktime.py` -> `ov.sh` (overview of the whole film with captions) -> render -> `audio_my.py` -> `mix.py` -> `fcheck.py` -> `encode_v2.sh`.

Traps met here: a drawn actor seen from the far side needs `yaw: PI` (the coachman sat backwards at first); a camera inside a cupboard must not pass a shelf; window light and the letter's fine texture are shared settings, so every shot sets them itself; at most two previews next to the voice recording (memory).

The idea in one picture: an elephant on a jetty, waiting for an answer. The letter goes round half the world and comes to rest in a safe; the elephant is still there at the end.

## Version 2: one journey

The owner said of version 1 that the scenes changed as if by hard cuts and one could not sink into the story. Version 2 keeps voice, captions, music and length, and rebuilds the camera:

- **Inside a place there is only one take.** Golden hall (lines 1-5), library with the young king (13-15), reading room (18-19), jetty at the end (19-21): one list of camera keys each (`KH`, `KL`, `K17`, `KJ`); people walk, stand up, fade or turn into gold dust in front of the running camera.
- **From place to place the camera goes through a thing of the story.** Two places share the same four camera keys around one object, so the object stands still in the picture while the world around it changes:

| Line | Through what |
|---|---|
| hall -> harbour | the tusk box, first on the cushion, then in the trunk |
| harbour -> open sea | the ship; the sails unfold meanwhile |
| sea -> London | the window of the king's house, with a real view into his room |
| London -> road | the fire in the fireplace becomes the flame in the coach's lamp |
| road -> library | the open door, with a real view inside |
| library -> hall | the red ring of the stamp |
| hall -> harbour | the face of the elephant |
| harbour -> library | the low sun, which becomes the opening doors |
| dark library -> five kings | straight backwards |
| hall -> three palaces | backwards out of a palace gate |
| palaces -> safe | the cloud of gold dust |
| safe, outside -> inside | the wheel on the steel door |
| safe -> reading room | the scholar's face |
| reading room -> dream | a glowing letter |

Tools for it: `matchK`, `winKeys`, `elK`, `proj`, `roomPic` in `web/let.js`; the transitions `wave`, `dive`, `back` in `web/engine.js` (table row: `a` = first frame of the change, `c`, `r` may be functions of the frame). `room-london.jpg` and `room-library.jpg` are drawn by `web/sp.js` with the camera of the join and lie on the glass and in the doorway. `lo.sh` and `losheet.py` draw every third picture small, to judge the flow before the long render. In the sound every place fades in under the last one (`fade=` in `sound/audio_my.py`).

Lesson: check with the whole row of pictures, not with single good frames. A camera that flies past a quill, a wall of flat light in a doorway or a person cut off at the edge only show there.

Inside one take two lines still overlap for 6-9 pictures. Whatever is in view there (head nod, turn, hop, hand, pen, things on a desk) must be driven by the same function in both lines (`quill`, `glee`, `danZ`, `stuff`), or heads look double for a moment. The server must know the type of `.jpg` files, because the two room pictures are loaded as textures.

Facts, uncertain points and inventions are listed in `YOUTUBE-myanmar.txt`.
