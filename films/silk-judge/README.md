# The Judge Who Whipped a Ball of Silk

Vertical Short, 66 s, 1080x1920, 30 fps. Shanyin, China, about 480 AD: two sellers claim one ball of silk, so the judge puts the silk on trial.

`silk-judge-720p.mp4` is a small copy. The full 1080p file is above GitHub's 100 MB limit, so it is not in the repository.

## Rebuild
```
cp -r ink-world-story-short/engine myfilm && cd myfilm && bash setup.sh
cp ../films/silk-judge/web/*.js web/ && cp ../films/silk-judge/audio.py .
./make.sh voice ../films/silk-judge/vo.mp3 ../films/silk-judge/raw.json ../films/silk-judge/script.txt
./make.sh render && ./make.sh sound && ./make.sh encode "Silk" && ./make.sh qa "Silk"
```
The voice is already here, so rebuilding costs no voice credits. The old-China sets, robes and props are in the engine: `web/court.js`, `web/cast.js`.

## What makes viewers take part
- **Frame 0 is the whip landing.** No set-up picture comes first.
- **"Go on, pick one"** at 0:15: a game cursor jumps between the two sellers.
- **A hidden clue** at 0:13: ants already walk along the sugar counter. The answer comes at 0:54.
- **A scoreboard**, BALL 2 : 0 JUDGE, at noon.
- **A forfeit**: if you picked sugar, the judge's hat lands on the camera.
- **A last picture that sets up the next case**: a worried chicken with a NEXT sign.

## True and invented
True, according to the records: Fu Yan was magistrate of Shanyin. A needle seller and a sugar seller, both old women, disputed a ball of silk. He tied it to a post, whipped it, looked closely, saw iron filings and fined the sugar seller. Two farmers and a chicken were another case of his.

Our reading: the records do not say why iron proves it. That needles leave iron behind, and that sugar would have left sugar, is an inference.

Invented for the joke: the laughing courtyard and all lines, the crying contest, the mugshot, the lawyer, more than one whipping, the white cloth, the ants, the hat, the lodestone, the scoreboard, the SILENCE sign and TOLD YA.

## Sources
- Nan Shi, chapter 70: https://zh.wikisource.org/zh-hans/%E5%8D%97%E5%8F%B2/%E5%8D%B770
- Book of Southern Qi, chapter 53: https://zh.wikisource.org/zh-hans/%E5%8D%97%E9%BD%8A%E6%9B%B8_(%E5%9B%9B%E5%BA%AB%E5%85%A8%E6%9B%B8%E6%9C%AC)/%E5%8D%B753
- https://zh.wikipedia.org/zh-hans/%E5%82%85%E7%90%B0
- https://www.guoxuemeng.com/guoxue/3412.html
- https://m.thepaper.cn/newsDetail_forward_8729691
