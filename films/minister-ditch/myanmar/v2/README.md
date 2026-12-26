# The Minister Who Dug Up Main Street, Burmese version 2 (easier script)

23 lines, used word for word from the owner's file. New order: walls, roof timber, rubble; the ending says it is a true story and asks "genius or mad?". The last line is the first line again, so the Short loops. 57.4 s.

The voice recordings and the voice sample are **not** here, because they are a person's voice.

What is new against version 1 (`..`): the pictures are cut and timed to the new voice, five new shots (`web/v2shots.js`: earth, heap, town, who, again), patched copies of the English shots (`web/s1.js` to `s4.js`, `cast5.js`), effects and music placed on the new times.

1. Build the workshop of the English film and version 1 first (`../../README.md`, `../README.md`). Copy it, put `web/` of this folder over its web folder and the other files beside the scripts.
2. `python gen_my.py KIT 7`, retakes `gen_my.py KIT 11 1,2,3,8,14,19,20`, then `score_my.py KIT vo/*.wav`.
3. `python lay.py` (best take per line, breaths, caption times), `python cut.py` (which old picture is on screen at which new frame: `web/v2cut.js`).
4. `node caps.mjs script_my.txt caps 72`; `node render.mjs frames 0-1721 v2`.
5. `python audio2.py`, then `mix.py work/vo.wav work/music.wav work/sfx.wav work/mix.wav 57.4 -20.5 -1.5 1.3`.
6. `encode_v2.sh "Title" 17`.

`time.json`, `words.json` and `caps.txt` are the times of the finished film (captions 15_1 and 15_2 were too short apart and are shown joined as 15_m).

Checked: 1,722 frames, 123 MB, no hard cuts, frozen or dark frames, -14.0 LUFS, peak -2.2 dBFS.
