# The Barber Who Knew the King's Secret (Burmese, 60 s, 1080x1920, 30 fps)

Title: ဘုရင့်လျှို့ဝှက်ချက်ကို သိသွားတဲ့ ဆံသဆရာ

A barber sees that the king has donkey ears and may tell nobody. He tells a hole in the ground; reeds grow there and say it to the wind. One camera journey: along the king's hair to the throne, into his ear, out into the barber's night, through the wood, down the hole, under the earth, and with the wind into the village.

**Not in this repository:** the voice sample and recordings (a person's voice), the finished MP4, and `three-source-kit.zip` / `STYLE.md` (the kit this is built on).

| File | What it holds |
|---|---|
| `src/film.js` | every shot: poses, camera paths, the ear, the earth over the lens, day and night, the wind, all timed from `words.json` |
| `src/set_mega.js` | the painted hall: columns, wall tiles, pebble floor, throne, fire bowls, the river of hair |
| `src/set_vale.js` | the barber's room, the wood, the hole and the mound, the village square |
| `src/props4.js` | donkey ears, crown, popping eyes, shears, axe, spade, soup, donkey, talking reeds, the hot secret |
| `kit_patch.json` | our changes to the kit files; `tools/apply_patch.py FILM/src kit_patch.json` puts them into fresh kit copies |
| `words.json` | start frame of every caption piece; pictures, captions and sound all hang on it |
| `script_my.txt`, `caps_my.txt` | the spoken lines and the captions |
| `tools/` | voice, scoring, layout, checks, render, captions, sound, assembly |

Order: `vo.sh`, `score_my.py`, `picks.json`, `lay.py`, `node serve.mjs film 8805`, `sheet.mjs` / `scanall.sh` + `diff.py` + `camck.mjs` (checks), `render.sh`, `caps2.mjs`, `sound.py`, `linelev.py`, `assemble.py OUT.mp4`.

## Where the story comes from
An old tale: in Ovid's telling the king is Midas of Phrygia, and his barber whispers into a hole where reeds grow. The same tale is told in other countries about other kings. The hall borrows pebble floors and painted tiles from finds at Gordion; the melon, the donkey at the window, the reeds in the square and the ending are ours.
