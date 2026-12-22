# The Umbrella Stand That Faked a Monster

Vertical Short, 69 s, 1080x1920, 30 fps. Loch Ness, December 1933: somebody stamps one stuffed hippo foot along the shore, and the whole country goes looking for a monster.

`umbrella-stand-720p.mp4` is a small copy. The full 1080p file is above GitHub's 100 MB limit, so it is not in the repository.

## Rebuild
```
cp -r ink-world-story-short/engine myfilm && cd myfilm && bash setup.sh
cp ../films/umbrella-stand/web/*.js web/ && cp ../films/umbrella-stand/audio.py .
./make.sh voice ../films/umbrella-stand/vo.mp3 ../films/umbrella-stand/raw.json ../films/umbrella-stand/script.txt
./make.sh render && ./make.sh sound && ./make.sh encode "Stand" && ./make.sh qa "Stand"
```
The voice is already here, so rebuilding costs no voice credits. The lake, the footprints, the hippo-foot stand, the sheep, the monster and the hippo are in the engine: `web/loch.js`. The people are in `web/cast.js`.

## What makes viewers take part
- **Frame 0 is the stamp.** Mud, moonlight, a masked figure and a very strange object.
- **The viewer is the only witness.** The thief turns round, sees the camera and puts a finger to the lips. The last-but-one line pays it back: "and you still saw nothing".
- **A clue in plain sight.** Every print has the same broken second toe. "Something is wrong with them" at 0:18 gives you two seconds to find it. The answer comes at 0:40.
- **The hippo stands in the background** of the museum from its first picture on.
- **A sheep that saw everything** is in nearly every lake shot, and is the only dry one at the end.
- **The real monster looks out of the water** in the last second, behind everybody's back.

## Camera
22 shots, no hard cuts. A half orbit round the thief, a pull-back out of a newspaper picture, a push through a painting to the lake, a flight along the footprints, an arc round the empty cage, a walk along three casts, a push past the museum man to the hippo, a push through a front door, and a pull-back over the water for the last joke.

## True and invented
True: see `YOUTUBE.txt`. The museum's words, as reported by Time: "We are unable to find any significant difference between these impressions and those made by a hippopotamus." The museum's expert is not named in the reports, so he is "a quiet man" here. That all prints came from one and the same foot is in later retellings, not in the museum's sentence.

The hoaxer was never identified, so the film says "somebody" and never points at the hunter or anyone else.

Invented: the night walk, the breakfast timing, the tea, the row of casts, the hopping monster, the hallway, the rain, the sheep, and the paper's name.

## Sources
- https://www.pbs.org/wgbh/nova/article/legend-loch-ness/
- https://time.com/archive/6752412/at-loch-ness/
- https://www.nationalgeographic.com/history/article/loch-ness-monster-legend
- https://inverness-courier.co.uk/news/down-memory-lane-will-conclusive-evidence-ever-be-found-in-298619
- https://www.ebsco.com/research-starters/zoology/loch-ness-monster-cryptozoology
- https://en.wikipedia.org/wiki/M._A._Wetherell
- https://hoaxes.org/nessie.html
- https://www.history.com/articles/loch-ness-monster
- https://www.nature.com/articles/133056b0.pdf
