# He Sank the Greatest Ship to Save the Rest

Vertical Short, 68 s, 1080x1920, 30 fps. Near Rome, about 42 AD: the bread comes by sea and there is no safe harbor. The little minister puts three towers of mud on the most famous ship in the world and pulls the plug. Third film of the "Wrong way with water" series.

`sunken-ship-720p.mp4` is a small copy. The full 1080p file is above GitHub's 100 MB limit, so it is not in the repository.

## Rebuild
```
cp -r ink-world-story-short/engine myfilm && cd myfilm && bash setup.sh && mkdir -p work
D=../films/sunken-ship
cp $D/web/*.js $D/words.js web/
cp $D/sound/*.py . && cp -r $D/sound/samples . && mv mix.py meter5.py tools/
ffmpeg -i $D/voice_final.flac -c:a pcm_s16le work/vo.wav
python3 -c "t=open('web/words.js').read(); open('work/words.json','w').write(t[t.index('['):t.rindex(']')+1])"
./make.sh render && ./make.sh sound && ./make.sh encode "Ship" 14.5 && ./make.sh qa "Ship"
```
Do **not** run `./make.sh voice`: the pictures are timed to `voice_final.flac` and `words.js`. `vo.mp3` and `raw.json` are the untouched recording. Rebuilding costs no credits.

| File | What it holds |
|---|---|
| `web/s1.js` ... `s4.js` | the shots: hook and bread ships, storm to guesses, plug and laughing sailors, night storm to lighthouse |
| `web/ostia.js` | harbor town, giant ship with a face, grain ships, mud towers, storm cloud, sea floor, volcano, island, lighthouse, lights for every act |
| `web/cast7.js` | Roman clothes: minister with two over-long laurel leaves, emperor, experts, sailors, girl with towel |
| `web/base7.js` | helpers all shots share |
| `sound/audio.py`, `music7.py` | effects by picture frame, music ("Admiral of the Bottom") |

## What makes viewers take part
- **Every big thing has a face:** the ship, the bread ships, the storm cloud, the volcano.
- **"Go on, your turn"** after a castle and a fish hotel; the girl with the towel is the only one who has understood something.
- **The buffalo stays on board** and ends up standing on the sea.
- **The music tells the trick:** three towers are three notes, the tune sinks with the ship, and the floors of the lighthouse stack the same three notes again.
- **The last word is the verb of the first sentence**, and foam over the lens leads back to frame 0.

## True, simplified, invented
See `YOUTUBE.txt`. Pliny, Suetonius and Cassius Dio tell of the ship, the harbor and the lighthouse; the plug, the laughter and the storm on the same night are ours.
