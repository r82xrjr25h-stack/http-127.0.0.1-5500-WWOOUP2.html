# The barber and the king, full film (Burmese)

100 seconds, 3002 frames, 30 fps, 1080x1920, 21 sentences. A king jails every barber whose hand shakes. The next barber always shakes, so an old teacher trains them with soap foam only, and whispers one sentence. We hear it when the blade is already at the king's neck: "the neck under the blade is not yours". Now it is the king's hand that shakes, and the king's own law that would jail the king.

**Not in this repository:** the voice sample, the voice recordings and the finished MP4 (a person's voice), and `three-source-kit.zip` / `STYLE.md` (the kit this is built on).

| Part | File |
|---|---|
| First 14 s (hall, village) and the camera of the whole film | `src/film.js` |
| Sentences 4 to 21: training, night to dawn, palace, fly, blade, ending | `src/part2.js` |
| Foam mountain, foam on the lens, bubbles, fly, looking glass, picture, mirror in the blade | `src/props2.js` |
| Changes to the kit (mixed light, turning sky, pale face, outlines on instances) | `patch_kit.py` |

1. Set up `film/` as in `../test15/README.md`, then run `python patch_kit.py` once and copy `src/*` over `film/src/`.
2. Voice: `gen_my.py` and `score_my.py` from `films/minister-ditch/myanmar/`. The chosen takes (line and seed) are in `picks.json`. `lay.py` writes `vo.wav` and `film/words.json`; every action, camera move and sound is timed from that file.
3. `node serve.mjs film 8803`, then `node sheet.mjs OUT.jpg 200 9 560:920:14` for a contact sheet.
4. `node camcheck3.mjs 0 9999` lists turns over 95 degrees a second and heads that come close to the lens. `node scan.mjs scan 0 3002` draws every frame small and `python diff.py scan jpg 3002` finds jumps and dead frames. `python intact.py fr 3` checks that every full-size frame is whole.
5. `./render.sh` draws the full-size frames four parts at a time (about 40 minutes on 4 cores). Do not make voice at the same time: together they need more than 16 GB.
6. `node caps.mjs`, `python sound.py`, `python assemble.py OUT.mp4`. `sound.py` needs `smp/` as in the test, plus `crowd_yell` from the same CC0 library. `python mixcheck.py KIT final16.wav` (the film's sound at 16 kHz, mono) compares what the Burmese recogniser hears in the finished mix with the script.

The changes of place are hidden: a plank wall (hall to village), foam that closes over the lens (village to palace), and the razor, which shows the whisper scene as a mirror until it fills the screen.
