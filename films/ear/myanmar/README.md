# The king who got his ears pierced in the enemy's city (Tabinshwehti, Pegu, about 1532) - Burmese film

1080x1920, 30 frames a second, about 57 s, 22 spoken lines, cloned Burmese voice (samples and recordings are not kept here).

| Folder | What is in it |
|---|---|
| `voice/` | the lines with caption pieces, recording, scoring, choosing the best take, timing, caption pictures |
| `web/` | the new and changed files; all other modules are the ones in `../../naungyo/myanmar/web`, `../../castle-one-night/web` and `../../needle-boats` |
| `sound/` | music in five notes (D E F# A B), effects on the picture's hits; the other tools (`score.py`, `sfx5.py`, `mix.py`, `music5.py`, `music6.py`, `alib.py`) are in `../../naungyo/myanmar/sound` |

New modules:

| Module | What it makes |
|---|---|
| `shwe3d.js` | the golden pagoda with its marble platform, lions, small shrines, brick road, city wall, four gates, houses |
| `horse3d.js` | white royal horse and instanced riders, gallop, leap |
| `ear3d.js` | needle, earrings, stool, tray, cane ball, test table, wedges and mallet, conches, silk thread, name boards |
| `ec.js` | cast and staging shared by the scenes |
| `p1.js`-`p6.js` | the 22 shots; `story.js` puts them in order, `time.js` holds the frames of every spoken piece |

New sounds in `sound/audio_my.py`: hoofs on earth and brick, a gallop of n horses, neigh, snort, the needle's bell, mallet on a wedge, conch, cane ball, small brass bells, a marching ring of soldiers, trembling hands.

Order: voice takes -> `score_my.py` -> `lay.py` -> `mktime.py` -> render -> `audio_my.py` -> `mix.py` -> `fcheck.py` -> `encode_v2.sh`.

Two traps met here: name boards are painted once, so the Burmese font has to be loaded before `ear3d.js` runs; and recording the voice needs up to 9 GB of memory, so no pictures are drawn while it runs.

The idea in one picture: the needle in front of an eye that does not blink, and a city full of soldiers behind it. The film goes back to that ring in lines 13-16 and breaks it in line 17.

Facts, uncertain points and inventions are listed in `YOUTUBE-myanmar.txt`.
