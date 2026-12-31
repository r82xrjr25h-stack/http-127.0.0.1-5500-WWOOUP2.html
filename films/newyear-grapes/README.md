# Twelve Grapes (Burmese, about 40 s, 1080x1920, 30 fps)

Title: စပျစ်သီး ၁၂ လုံး စားရင် ရည်းစား ရမယ်ဆိုတာ တကယ်လား

New Year's Eve in a Spanish square. Somebody eats twelve grapes under a table to find love; one of the grapes has an opinion about that. One camera journey: through the grape into a vineyard in 1909, out of a grape back into the square.

**Not in this repository:** the voice sample and recordings (a person's voice), the finished MP4, and `three-source-kit.zip` / `STYLE.md` (the kit this is built on).

| File | What it holds |
|---|---|
| `src/film.js` | every shot: poses, camera path, the two dives through the juice, all timed from `words.json` |
| `src/set_plaza.js` | square with houses, clock tower, light tree, tables with cloths that lift, fireworks, confetti |
| `src/set_vina.js` | vineyard before sunset, mountain of crates, the vine at the front |
| `src/props3.js` | the grape with a face, bowl, lantern, phone, hearts, juice lens |
| `kit_patch.json` | our changes to the kit files (new people and clothes, balloon belly, party hat, two lights); `tools/apply_patch.py FILM/src kit_patch.json` puts them into fresh kit copies |
| `words.json` | start frame of every caption piece; pictures, captions and sound all hang on it |
| `script_my.txt`, `caps_my.txt` | the spoken lines (spelled for the voice) and the captions |
| `tools/` | voice, scoring, layout, checks, render, captions, sound, assembly |

Order: `vo.sh`, `score_my.py`, `norm.py`, `picks.json`, `lay.py`, `node serve.mjs film 8803`, `sheet.mjs` / `scanall.sh` + `diff.py` + `camck.mjs` (checks), `render.sh`, `caps2.mjs`, `sound.py`, `assemble.py OUT.mp4`.

## True, simplified, invented
- The film tells the popular story that growers around Alicante pushed the custom in 1909 to sell a large harvest. Madrid newspapers already mention eating grapes at New Year in the 1880s and 1890s, so 1909 made it widespread rather than starting it.
- Eating them under the table is a recent social-media habit, not an old Spanish one.
- The growers' faces, the whispering and everything the grape does are ours.
