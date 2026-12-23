# He Overloaded Two Boats to Lift a Giant Stone

Vertical Short, 71 s, 1080x1920, 30 fps. Egypt, 3rd century BC: the king wants a stone needle taller than ten houses, and the strongest men cannot lift one end. His little minister fills two boats with the wrong rocks. Second film of the "Wrong way with water" series.

`needle-boats-720p.mp4` is a small copy. The full 1080p file is close to or above GitHub's 100 MB limit, so it is not in the repository.

## Rebuild
```
cp -r ink-world-story-short/engine myfilm && cd myfilm && bash setup.sh && mkdir -p work
D=../films/needle-boats
cp $D/web/*.js $D/words.js web/
cp $D/sound/*.py . && cp -r $D/sound/samples . && mv mix.py meter5.py tools/
ffmpeg -i $D/voice_final.flac -c:a pcm_s16le work/vo.wav
python3 -c "t=open('web/words.js').read(); open('work/words.json','w').write(t[t.index('['):t.rindex(']')+1])"
./make.sh render && ./make.sh sound && ./make.sh encode "Boats" && ./make.sh qa "Boats"
```
Do **not** run `./make.sh voice`: `voice_final.flac` and `words.js` hold pauses put in by hand, and the pictures are timed to them. `vo.mp3` and `raw.json` are the untouched recording. Rebuilding costs no credits.

| File | What it holds |
|---|---|
| `web/s1.js` ... `s4.js` | the shots: hook and king, ditch and loading, guesses and unloading, how it works and the river |
| `web/nile.js` | Nile bank, city by the sea, cut-away; needle, two boats with faces, rocks, throne, ship; seven lights |
| `web/cast6.js` | Egyptian clothes for the minister, king, three strongest men, twelve villagers, the girl |
| `web/base6.js` | helpers all shots share |
| `sound/audio.py`, `music6.py` | effects by picture frame, music ("Lighter") |

## What makes viewers take part
- **Frame 0:** he hangs in the air with a rock on his head, the boat looks up at him in fear. The splash comes after six frames, the river comes over the edge at three seconds.
- **The boats have faces.** They sink up to their eyes, squeeze their eyes shut under the needle and grin when they lift it.
- **"Go on, your turn"** at 0:37 after two silly guesses; the fish says no.
- **The buffalo goes up behind a laughing crowd** and only the viewer sees it.
- **The music tells the trick:** every rock into a boat takes the scale one step down, every rock out takes it one step up.
- **The last picture is almost the first one**, and a huge ship waits on the horizon: that is the next film.

## True, simplified, invented
See `YOUTUBE.txt`. The method is told by Pliny the Elder, more than 300 years later. The cut-away shows few big rocks; Pliny speaks of blocks of one foot. The rocks in our boats equal two needles, as he says.
