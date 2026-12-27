# The king who had to have 300 curries (Narathihapate, Pagan, 13th century) - Burmese film

1080x1920, 30 frames a second, about 59 seconds (1775 pictures), 22 spoken lines, cloned Burmese voice (samples and recordings are not kept here).

The look the owner asked for: **characters drawn as before (white faces, thick ink lines), everything else a true 3D world** with 3D materials, light and effects.

| Folder | What is in it |
|---|---|
| `voice/` | the lines with caption pieces, recording, scoring, choosing the best take, timing, caption pictures |
| `web/` | the new and changed files; all other modules are the ones in `../../ear/myanmar/web`, `../../naungyo/myanmar/web`, `../../castle-one-night/web` and `../../needle-boats` |
| `sound/` | music in five notes (D E F# A B), effects on the picture's hits; the other tools (`score.py`, `sfx5.py`, `mix.py`, `music5.py`, `music6.py`, `alib.py`) are in `../../naungyo/myanmar/sound` |

New modules:

| Module | What it makes |
|---|---|
| `act.js`, `cast10.js`, `crowd2d.js` | the drawn actors as flat pictures that stand in the 3D world, take its light and throw real shadows; crowds of up to 700 drawn people with 24 poses |
| `pagan3d.js` | Pagan: brick, white and gold temples, the open golden dining hall, the royal raft with five roofs and lamps, the carved stone (letters appear, go out, change), the jetty |
| `food3d.js` | 300 bowls of eight kinds of curry on a stepped round table, trays, pots, ladles |
| `cur.js` | cast and staging shared by the scenes: storm of bowls, boards, cavalry, staff |
| `q1.js`-`q6.js` | the shots; `story.js` puts them in order, `time.js` holds the frames of every spoken piece |

New sounds in `sound/audio_my.py`: lacquer bowls one by one and by the dozen, spoons, boiling soup, sobs, sniffs, poison that hisses, a bowl rolling to rest, a crown on boards, oars, crickets.

Order: voice takes -> `score_my.py` -> `lay.py` -> `mktime.py` -> render -> `audio_my.py` -> `mix.py` -> `fcheck.py` -> `encode_v2.sh`.

Traps met here: the stone's letters are one shared setting, so every picture has to start from the same value or parallel render workers differ; a drawn actor seen from the far side needs `yaw: PI`; recording the voice needs up to 9 GB of memory, so only one preview at a time next to it.

The idea in one picture: a small king on a hill of 300 bowls with one empty place. The film empties the hill (150), then leaves one bowl.

Facts, uncertain points and inventions are listed in `YOUTUBE-myanmar.txt`.
