# The commander who reported victory before the battle (Naungyo, 1538) - Burmese film

1080x1920, 30 frames a second, about 57 s, 21 spoken lines, cloned Burmese voice (samples and recordings are not kept here).

| Folder | What is in it |
|---|---|
| `voice/` | the lines with caption pieces, recording, scoring, choosing the best take, timing, caption pictures |
| `web/` | only the new files: `burma.js` (river, two camps, palace, rafts, letter, white royal elephant), `cast10.js` (Burmese costumes, men with legs and a paso to the shin), `base10.js`, the shots `n1.js`-`n5.js`, `story.js`, `time.js`. All other modules are the ones in `../../castle-one-night/web` and `../../needle-boats` |
| `sound/` | music in five notes (D E F# A B) with pattala, small gongs and hne; effects on the picture's hits; mix to -14 LUFS |

Order: voice takes -> `score_my.py` -> `lay.py` -> `mktime.py` -> render -> `audio_my.py` -> `mix.py` -> `fcheck.py` -> `encode_v2.sh`.

The idea in one picture: the letter "we have won" fills the lens in the first shot with the enemy camp still standing behind it, and again in line 18, when the same camp flies red flags.

Facts, uncertain points and inventions are listed in `YOUTUBE-myanmar.txt`.
