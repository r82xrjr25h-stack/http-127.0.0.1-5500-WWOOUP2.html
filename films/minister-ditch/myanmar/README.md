# The Minister Who Dug Up Main Street, Burmese version

Same pictures, music and effects as the English film. New: Burmese script, cloned Burmese voice, yellow Burmese captions.

The voice recordings and the voice sample are **not** in this repository, because they are a person's voice. Keep `voice-clone-kit.zip` and the finished MP4 yourself.

1. Build the English film first (see `../README.md`), up to and including `./make.sh render`, then copy these files into its folder (`capfont` becomes `capfont_my`).
2. `python gen_my.py KIT/voice-clone-kit 7` speaks all 21 lines (about 12 minutes). `gen_my.py KIT 23 6,16` makes another take of lines 6 and 16.
3. `python score_my.py KIT/voice-clone-kit vo/*.wav` checks pronunciation and finds when each caption piece is spoken. Very short lines always score badly.
4. Run `audio.py` with the **English** `words.json` in `work/` (the music follows its times), then `build_my.py` (picks the best take of each line, fits it into its window, writes the Burmese `words.json`).
5. `node caps.mjs script_my.txt caps 72` draws the captions, `mix.py work/vo.wav work/music.wav work/sfx.wav work/mix.wav 70` mixes (first set `work/key.json` to `[[689,706,-4],[899,914,-8],[1472,1491,-8],[1881,1895,-9],[1911,1923,-5]]`, the Burmese words that must be heard), `encode_my.sh "Title"` makes the file.

`|` in `script_my.txt` marks where one caption ends. Captions are drawn by Chromium: the subtitle filter in ffmpeg puts Burmese vowels in the wrong place.
Caption font: Masterpiece Daung Round (SIL Open Font License), squeezed to 82 % width.
