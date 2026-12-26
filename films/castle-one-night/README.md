# Castle in One Night (Burmese, about 57 s, 1080x1920, 30 fps)

Ishigakiyama Ichiya Castle, Japan 1590. Drawn storybook look, like the minister's ditch. Hero: the little general in the gold sun helmet; running gag: the buffalo.

The voice recordings and the voice sample are **not** in this repository, because they are a person's voice.

- `VO-script-myanmar.txt` the 22 spoken lines. `sound/script_my.txt` the same with `|` where a caption ends.
- `web/` all pictures (three.js, `renderFrame(f)` depends only on the frame number). Shots: `s1.js` (hook, siege), `s2.js` (mountain, trees, days), `s3.js` (the night, silence, builders), `s4.js` (eighty days, gate, ruin, paper wall, question). Sets: `land.js`, `forest.js`, `keep.js`, `odawara.js`; people `cast9.js`; props `props9.js`; shared parts `base9.js`.
- `web/time.js` start and end of each line. Every shot, effect and note hangs on these times: a new voice needs only a new `time.js` and `work/time.json`.
- `sound/` voice (`gen_my.py`, `score_my.py`, `lay.py`), music (`music9.py`), effects (`audio9.py`), mix (`mix.py`), captions (`caps.mjs`), encode.

Order: `gen_my.py`, `score_my.py`, `lay.py`, `time.js`, `node render.mjs frames "0-N" story` (three processes), `audio9.py`, `mix.py work/vo.wav work/music.wav work/sfx.wav work/mix.wav SECONDS -20.5 -1.5 1.3`, `caps.mjs script_my.txt caps 72`, `encode_v2.sh "Title" 17`.

Sound effect recordings (`samples/`) and the caption font come from `../minister-ditch`. `tools/` holds the page server, the renderer and the preview.

Facts, legend and inventions are listed in `YOUTUBE-myanmar.txt`.
