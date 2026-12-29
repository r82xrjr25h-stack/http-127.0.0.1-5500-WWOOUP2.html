# The headman who became king (Alaungpaya, 1752) - Burmese film

1080x1920, 30 frames a second, 27 spoken lines (the owner's own script, word for word), cloned Burmese voice (samples and recordings are not kept here).

What the owner asked for: people drawn as before (white faces, thick ink lines; the hero himself has the sunburnt face of the script), animals as natural 3D, evening colours, real grass, one unbroken camera, clear acting, effects where they help.

| Folder | What is in it |
|---|---|
| `voice/` | the lines with caption pieces, recording, scoring, choosing the best take, timing, caption pictures (`script_caps.txt` shows 1752 in figures, the voice reads it in words) |
| `web/` | the new and changed files; all other modules are the ones in `../../bell/myanmar/web`, `../../letter/myanmar/web`, `../../curry/myanmar/web`, `../../ear/myanmar/web`, `../../naungyo/myanmar/web`, `../../castle-one-night/web` and `../../needle-boats` |
| `sound/` | music and effects on the picture's hits; the other tools (`sfx5.py`, `mix.py`, `music5.py`, `music6.py`, `alib.py`) are in `../../naungyo/myanmar/sound` |

New modules:

| Module | What it makes |
|---|---|
| `village6.js` | Moksobo: round village of about 300 houses, gate with turning board, ditch that is really dug, palisade that grows, 46 villages on the plain, the road to Ava with its walls and golden gate |
| `map6.js` | relief map of Burma (heights from open terrain tiles), rivers, cities, the gold that spreads from one point, clouds, `way()` along the Irrawaddy |
| `prop6.js` | crown, village on a round piece of land, measuring bamboo, cooking pot, war boats, number plates, mopeds, lamps, shops |
| `al.js` | stage shared by all shots; crowds are collected and drawn once per picture, people who look away from the lens are drawn from behind |
| `cast13.js` | the actors of this film |
| `a1.js`-`a6.js` | the shots; `story.js` puts them in order, `time.js` holds the frames of every spoken piece; `a1t.js` previews any part |

The buffalo is in every scene: on the toy village, carrying the minister, sulking, bathing in the new ditch, laughing louder than the officers, swimming behind the war boats, calm between two shaking captains, and still in the same place in front of today's Shwebo.

Map data: Terrain Tiles (Mapzen/AWS), SRTM; Natural Earth. History checked in: en.wikipedia.org (Alaungpaya, Konbaung-Hanthawaddy War, Shwebo, Hsinbyushin); see the notes in `YOUTUBE-myanmar.txt`.
