# The Bread Ovens That Fooled an Army

Vertical Short, 67 s, 1080x1920, 30 fps. New Jersey, August 1781: a general stops his hungry army and bakes bread, two spies cry with laughter, and a whole city hides from a bakery.

`bread-ovens-720p.mp4` is a small copy. The full 1080p file is above GitHub's 100 MB limit, so it is not in the repository.

## Rebuild
```
cp -r ink-world-story-short/engine myfilm && cd myfilm && bash setup.sh
cp ../films/bread-ovens/web/*.js web/ && cp ../films/bread-ovens/audio.py .
./make.sh voice ../films/bread-ovens/vo.mp3 ../films/bread-ovens/raw.json ../films/bread-ovens/script.txt
./make.sh render && ./make.sh sound && ./make.sh encode "Bread" && ./make.sh qa "Bread"
```
The voice is already here, so rebuilding costs no voice credits. The ovens, loaves, smoke, crowds of soldiers, gate, lock, cannons, boat wagons and the duck are in the engine: `web/bread.js`. The people are in `web/cast.js`.

## What makes viewers take part
- **Frame 0 is the charge.** A general with a rolling pin, soldiers with napkins and forks, a sign that says NEW YORK, and a duck running off with the bread.
- **A bet at 0:21.** Two hats, NEW YORK and VIRGINIA. A soldier holds a hat out to the camera. Only the duck bets on Virginia.
- **A thing to count at 0:41.** "Now count the soldiers": the only one in uniform is the duck.
- **The duck is in every camp scene** and gets a little fatter each time. It rides with the army, walks the route on the map, and ends the film on top of the enemy's gate.
- **The spies are bushes** that nobody ever mentions.

## Camera
15 shots, no hard cuts. A run backwards in front of the charge that swings round into the giant ovens, a glide down to the bushes, a dive through a toy oven on the map and out of the real one, one fast turn with the spies through the gate, a crane from the lock to the cannons, a push into a spyglass, a pull-back out of it, a flight over an oven to the empty field.

## True and invented
See `YOUTUBE.txt`. Two points to keep in mind if somebody asks:
- The ovens were one deception of several. The film shows only this one.
- Bakers and guards stayed at the ovens after the army left on 29-30 August, so "nobody left to eat the bread" is a simplification.

## Sources
- https://allthingsliberty.com/2017/09/french-bread-connection/
- https://www.army.mil/article/296233/deception_and_the_battle_of_yorktown
- https://founders.archives.gov/documents/Washington/01-03-02-0007-0004-0013
- https://founders.archives.gov/documents/Washington/99-01-02-06727
- https://revolutionarywarnewjersey.com/new_jersey_revolutionary_war_sites/towns/chatham_nj_revolutionary_war_sites.htm
- https://americanrevolution.org/t1781.php
- https://home.nps.gov/york/learn/historyculture/history-of-the-siege.htm
- https://morristourism.org/directory/continental-army-bake-ovens-site/
