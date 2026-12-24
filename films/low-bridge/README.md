# He Built a Low Bridge to Lift a River

Vertical Short, 66 s, 1080x1920, 30 fps. Kumamoto, Japan, 1854: the river is far down, the village is far up, and the little minister builds a bridge that ends twenty feet too low. First film with the **realistic look**: ink people in a world of real stone, wood, water and straw.

`low-bridge-720p.mp4` is a small copy. The full 1080p file is above GitHub's 100 MB limit, so it is not in the repository.

## Rebuild
```
cp -r ink-world-story-short/engine myfilm && cd myfilm && bash setup.sh && mkdir -p work
D=../films/low-bridge
cp $D/web/*.js $D/words.js web/
cp $D/sound/*.py . && cp -r ../films/sunken-ship/sound/samples . && mv mix.py meter5.py tools/
ffmpeg -i $D/voice_final.flac -c:a pcm_s16le work/vo.wav && echo 1983 > work/N
python3 -c "t=open('web/words.js').read(); open('work/words.json','w').write(t[t.index('['):t.rindex(']')+1])"
./make.sh render && ./make.sh sound && ./make.sh encode "Bridge" 14.5 && ./make.sh qa "Bridge"
```
Do **not** run `./make.sh voice`: the pictures are timed to `voice_final.flac` and `words.js`. `vo.mp3` and `raw.json` are the untouched recording. Rebuilding costs no credits. The first start computes the stone, wood and straw textures (about a minute) and keeps them in `texcache/`.

| File | What it holds |
|---|---|
| `web/s1.js` ... `s4.js` | the shots: hook to dust, experts to teapot guess, gate to wet dust, teapot proof to the loop |
| `web/valley.js` | land, river with mirror, materials (`MT.*`), lights for every act |
| `web/stonebridge.js` | the bridge: arch, stone pipes, cut-open pipe with water, gate, basin, plugs, jets, spray |
| `web/village.js` | mountains, forest, thatched houses, rice fields in three states |
| `web/props8.js` | teapot (whole and cut), buckets, cauldron, name board, stone tower, stairs, ropes |
| `web/cast8.js`, `base8.js` | Japanese clothes for the series cast, helpers all shots share |
| `sound/audio.py`, `music8.py` | effects by picture frame, music ("Lord Too Low") |

## What makes viewers take part
- **Frame 0:** he hangs in the air with a bucket over his head, one second before the cliff.
- **"Go on, your turn"** after a bath and a slide. The girl holds the answer in her hands: a teapot.
- **The music tells the trick:** the tune falls six steps and climbs five. In every joke the climb is missing. It comes back when the dust gets wet, one note under the start, because the outlet lies a little under the inlet.
- **The buffalo knows first:** it drinks at the outlet before anybody looks up.
- **The last picture is the first:** the bridge throws him up again.

## True, simplified, invented
See `YOUTUBE.txt`.
