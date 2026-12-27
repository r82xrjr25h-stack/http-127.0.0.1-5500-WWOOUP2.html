# The commander who reported victory before the battle (Naungyo, 1538) - Burmese film

1080x1920, 30 frames a second, about 57 s, 21 spoken lines, cloned Burmese voice (samples and recordings are not kept here).

| Folder | What is in it |
|---|---|
| `voice/` | the lines with caption pieces, recording, scoring, choosing the best take, timing, caption pictures |
| `web/` | only the new and changed files; all other modules are the ones in `../../castle-one-night/web` and `../../needle-boats` |
| `sound/` | music in five notes (D E F# A B) with pattala, small gongs and hne; effects on the picture's hits; mix to -14 LUFS |

The picture is a modelled 3D evening world, drawn blade by blade in `web/`:

| Module | What it makes |
|---|---|
| `pbr.js` | physical materials (gold, lacquer, silk, steel, skin), what the gold reflects, skin that stays warm in the shade |
| `land3d.js` | deep green grass, flowers, trees, forest hills, clouds, the river with the sun's path on it |
| `palace3d.js` | six-tier palace, lion throne, lamps, golden lions, ponds, side halls |
| `man3d.js`, `army3d.js` | the speaking characters; the two armies as instanced men with legs |
| `beasts3d.js` | white royal elephant with a touch of gold, grey war elephants, buffalo, egrets |
| `props3d.js` | tents, woven flags, letter, seal, drum, swords, spears, guns, rafts, name boards |
| `vfx3d.js` | dust, sparks, gun smoke, splashes, splinters, fire, golden rays, ghost mist, fireflies |
| `burma.js`, `base10.js`, `n1.js`-`n5.js` | light for every mood, the sets, the shots |
| `engine.js`, `film.js`, `act.js` | changed copies: battle-dust transition, 3D cast |

About 3 seconds a frame with three workers on four cores (1728 frames).

Order: voice takes -> `score_my.py` -> `lay.py` -> `mktime.py` -> render -> `audio_my.py` -> `mix.py` -> `fcheck.py` -> `encode_v2.sh`.

The idea in one picture: the letter "we have won" fills the lens in the first shot with the enemy camp still standing behind it, and again in line 18, when the same camp flies red flags.

Facts, uncertain points and inventions are listed in `YOUTUBE-myanmar.txt`.
