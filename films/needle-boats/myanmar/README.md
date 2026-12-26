# "He Overloaded Two Boats to Lift a Giant Stone" - Burmese film

56.3 s, 1080x1920, 30 frames a second, 1688 frames. The script is the channel owner's own edit (`VO-script-myanmar.txt`); the pictures are re-staged for it with new cameras. The boats have a lotus prow and **no cartoon eyes**.

| Folder | What is in it |
|---|---|
| `voice/` | the 21 lines with caption pieces, recording, scoring, choosing the best take, timing, caption pictures |
| `web/` | only the files that differ from `../web` (the English film): `base_my.js`, `m1.js`-`m4.js` (the shots), `scroll.js` (the Roman book room), `story.js`, `time.js`; `pic.jpg` and `pic_old.jpg` go in `film/work/` |
| `sound/` | music hung on the voice, effects on the picture's hits, mix to -14 LUFS |

Order: voice takes -> `lay.py` -> `mktime.py` -> `mkpic.sh` (last river frame becomes the painting in the book) -> render -> `audio_my.py` -> `mix.py` -> `fcheck.py` -> `encode_v2.sh`. `all.sh` runs the middle part.

`base_my.js` reports `ORDER` in the browser console if a shot's camera or clock times do not rise. A new voice timing can cause that, and the picture then jumps like a hard cut.

The voice samples and recordings are not kept here.
