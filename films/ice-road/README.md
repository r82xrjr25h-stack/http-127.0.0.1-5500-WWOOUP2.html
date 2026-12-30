# The minister who poured water on the road (Beijing, 1557) - Burmese film

1080x1920, 30 frames a second, 27 spoken lines, cloned Burmese voice (samples and recordings are not kept here). The script is `VO-script-myanmar.txt`, what is recorded and what is worked out is in `FACTS.md`, the text for YouTube in `YOUTUBE-myanmar.txt`.

What the owner asked for: only Chinese things in the picture (palace, gate, tea house, clothes, stone lions; nothing from Burma), Burmese voice and lettering, people drawn (white faces, thick ink lines), animals as natural 3D, evening colours, one unbroken camera, clear acting. The old text does not say "ice"; the owner does not want that in the voice, so the YouTube text says it.

| Folder | What is in it |
|---|---|
| `voice/` | the lines with caption pieces, recording, scoring, choosing the best take, timing, caption pictures (`script_caps.txt` shows numbers in figures, the voice reads them in words) |
| `web/` | the new and changed files; all other modules are the ones in the `web` folders of `../alaungpaya/myanmar`, `../bell/myanmar`, `../letter/myanmar`, `../curry/myanmar`, `../ear/myanmar`, `../naungyo/myanmar`, `../castle-one-night` and `../needle-boats` |
| `sound/` | music and effects on the picture's hits; the other tools (`sfx5.py`, `mix.py`, `music5.py`, `music6.py`, `alib.py`) are in `../naungyo/myanmar/sound` |

New modules:

| Module | What it makes |
|---|---|
| `ice7.js` | the whole world in one piece: quarry, 600 m of road that turns to ice, village with tea house and wells, city wall with gate, palace square with stairs, burned hall, plan of light and new hall; snow that melts behind a moving front, reflections in water and ice |
| `ic.js` | stage shared by all shots: camera keys, minister, buffalo, elephants, number plates |
| `chin7.js` | Chinese building parts, bucket, crank, cart, sledge, carved slab, signs |
| `water7.js` | thrown water as one skin of liquid, drops, frost on the lens, breath, snowfall |
| `crowd7.js` | up to 1,500 drawn people on the ropes in one picture |
| `cast14.js` | the actors of this film |
| `c1.js`-`c6.js` | the shots (lines 0-5, 6-11, 12-15, 16-20, 21-23, 24-26); `story.js` puts them in order, `time.js` holds the frames of every spoken piece |
| `dev.mjs`, `devm.js`, `q.sh` | quick preview: one open page that draws any frames of any part |

`web/fonts-tc/` holds Noto Serif TC for the Chinese signs (SIL Open Font License, see `LICENSE`).

The buffalo is in every scene: with the water cart, freezing beside the minister, slipping on the ice, riding on the stone, and at the end drinking the last of the road.
