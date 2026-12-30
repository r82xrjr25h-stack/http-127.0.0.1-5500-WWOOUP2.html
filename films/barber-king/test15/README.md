# The barber and the king, 15 s test (Burmese)

A royal barber's hand shakes, the king points at the cage; tomorrow it is the village barber's turn. 428 frames, 30 fps, 1080x1920, one camera journey. The hall and the village join behind a plank wall that is the same in both places.

**Not in this repository:** the voice sample, the voice recordings and the finished MP4 (a person's voice), and `three-source-kit.zip` / `STYLE.md` (the kit this is built on). Keep those yourself.

1. Unpack the kit as `film/`. Copy `src/*` and `dev/*` over it. Put `looks_add.js` into `film/src/cast.js` just before `export const CROWD`, and `props_add.js` at its end. Copy the caption font (`films/minister-ditch/myanmar/capfont/DaungRound.ttf`) to `film/font.ttf`. Install `three@0.170` next to it.
2. Voice: `gen_my.py` and `score_my.py` from `films/minister-ditch/myanmar/`, seed 7 for all three lines. `norm.py` compares takes after folding Burmese spellings that sound the same. `lay.py vo/00_s7 vo/01_s7 vo/02_s7` writes `vo.wav` and `film/words.json`; every action and camera move is timed from that file.
3. `node serve.mjs film 8801`, then `node sheet.mjs OUT.jpg 232 7 0:427:12` for a contact sheet.
4. `node cap.mjs fr 0 107` (and the other ranges side by side) draws the frames, about 1.5 a second on 4 cores.
5. `node caps.mjs`, `python sound.py`, `python assemble.py OUT.mp4`. `sound.py` needs `smp/`: crowd, cricket and wind from the doodle-world-story sound library (CC0), gasp from `ink-world-story-short/engine/playful/samples/`.
