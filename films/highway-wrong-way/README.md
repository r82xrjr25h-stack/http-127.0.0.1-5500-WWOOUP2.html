# The Highway Built the Wrong Way Round

Vertical Short, 66 s, 1080x1920, 30 fps. Jakarta, 1988: a 400-ton bridge arm is poured along the road, then turned across it on a film of oil.

`highway-wrong-way-720p.mp4` is a small copy. The full 1080p file is 122 MB, above GitHub's 100 MB limit, so it is not in the repository.

## Rebuild
```
cp -r ink-world-story-short/engine myfilm && cd myfilm && bash setup.sh
cp ../films/highway-wrong-way/web/*.js web/ && cp ../films/highway-wrong-way/audio.py .
./make.sh voice ../films/highway-wrong-way/vo.mp3 ../films/highway-wrong-way/raw.json ../films/highway-wrong-way/script.txt
./make.sh render && ./make.sh sound && ./make.sh encode "Highway" && ./make.sh qa "Highway"
```
The voice is already here, so rebuilding costs no voice credits.

## True and invented
True, according to the sources: the arm was cast along the road and turned; the idea came from a car on a jack over an oily garage floor; the first test block lifted but would not come down; he promised to resign if the arm did not turn; the trial was at night in July 1988; two plates with pressurised oil between them carry the turn.

Invented for the joke: the laughing drivers and everything they say, the weather-vane nickname, the honking, the engineer pushing the arm alone, and one night deciding everything.

Sources give the arm as 440 to 488 tons. The script says "four hundred ton".

## Sources
- https://en.wikipedia.org/wiki/Sosrobahu
- https://en.wikipedia.org/wiki/Tjokorda_Raka_Sukawati
- https://properti.kompas.com/read/2017/12/13/161200221/teknologi-sosrobahu-lahir-setelah-penemunya-utak-atik-mercy?page=all
- https://www.thejakartapost.com/news/2014/12/11/man-1000-shoulders
- https://www.gridoto.com/amp/221815776/sosrobahu-teknologi-jalan-layang-terinspirasi-dongrak-mobil?page=all
- https://civil-eng.binus.ac.id/2021/04/20/sosrobahu-technique/
