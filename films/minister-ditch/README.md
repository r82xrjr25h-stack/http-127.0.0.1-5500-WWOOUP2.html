# The Minister Who Dug Up Main Street

Vertical Short, 70 s, 1080x1920, 30 fps. Kaifeng, China, 1015: the emperor's palace has burned down, and his minister answers by digging up the busiest street in town. Everybody is furious, until one hole solves three problems.

`minister-ditch-720p.mp4` is a small copy. The full 1080p file is above GitHub's 100 MB limit, so it is not in the repository.

## Rebuild
```
cp -r ink-world-story-short/engine myfilm && cd myfilm && bash setup.sh
cp ../films/minister-ditch/web/*.js web/
cp ../films/minister-ditch/sound/*.py . && cp -r ../films/minister-ditch/sound/samples . && mv mix.py tools/mix.py
./make.sh voice ../films/minister-ditch/vo.mp3 ../films/minister-ditch/raw.json ../films/minister-ditch/script.txt
./make.sh render && ./make.sh sound && ./make.sh encode "Ditch" && ./make.sh qa "Ditch"
```
`web/words.js` and `vo.mp3` already hold the three pauses that `tools/pause.py` put in, so keep that `words.js`. The voice and the 16 recordings are here too: rebuilding costs no credits.

| File | What it holds |
|---|---|
| `web/s1.js` ... `s4.js` | the 21 shots |
| `web/ditch.js`, `sets_street.js` | street, ditch, dam, wave, rafts, slabs |
| `web/palace.js`, `sets_palace.js` | ruin, sliding heap, new palace, view under the street |
| `web/cast5.js` | 13 people, the buffalo, the egret |
| `sound/` | effects, music ("The Dig"), the score by frame number, the mixer |
| `notes/` | shot list, directors' notes, sound cues, measurements of the reference videos |

## What makes viewers take part
- **Frame 0 is a man in mid-air with a shovel**, grinning. The shovel hits after six frames.
- **"Go on, your turn" at 0:36.** The whole crowd turns to the viewer, a ladle points at the lens and three guesses blink: a dungeon, a buffalo bath, a question mark.
- **Three boards** on the wall: walls, roof, rubble. They get their ticks one by one, and the last two words of the riddle are "one hole".
- **The buffalo never moves.** The street is dug up around it, the river goes over it, the palace slides past it. It chews.
- **The hat wings** slap everybody who stands too close.
- **The last picture is almost the first one**, so the loop is hard to notice.

## True, simplified, invented
See `YOUTUBE.txt`. The story of the one ditch and its three uses is told by one writer, Shen Kuo, about seventy years later. The furious neighbours, the buffalo, the guesses and the emperor's visit are ours.
