# Sound for film 5
Use: `import sfx5 as X; fx(frame, X.plop(1), 'story', pan=.3)`. First argument = seed: another seed is another take. All sounds are 48 kHz, peak .95, mono or stereo, start and end at zero.
Nobody has listened to them yet: "should sound like" is the plan, the numbers and pictures (`sound/work/qa/sheet_*.png`, waveform + spectrogram) are the proof there is.
No whoosh, no paper.


## 1. The kit (`sound/sfx5.py`, 104 effects)

Numbers = longest of three seeds: length / centre of the spectrum / energy under 150 Hz / energy 2-5 kHz / loss on a phone speaker (everything under 300 Hz gone).


### DIG

- **shovel_slam**: HERO 1, the first sound of the film: RECORDED blade into stone ('TCHUNK', two layers 3 semitones apart) on my deep 'BOOM' (45-60 Hz body, 1.2 s); the blade rings on, recorded crumbs fall. Contact at 0 · 1.43 s / 855 Hz / 67 % / 9 % / -5.4 dB
- **schlonk** `(k=0)`: one scoop of wet street: 'sch-LONK': blade in (short gravel), the mud holds on and lets go with a hollow pop on a note. k=0,1,2: A, F#, E going down with the hole; eight in a row make the digging rhythm. The pop comes .11 s after the start · 0.73 s / 764 Hz / 4 % / 5 % / -3.0 dB
- **mud_suck**: something is pulled out of mud: 'schlllup-POK', the pitch climbs while the hole closes · 0.92 s / 768 Hz / 2 % / 2 % / -0.9 dB
- **rubble_pan** `(d=0.6, left=True)`: broken paving slabs tumble past the lens from one side to the other: three hollow 'tok-dok-tak' and gravel. Only stones knocking, no air, no whoosh. left=True: left to right · 0.81 s / 1074 Hz / 1 % / 7 % / -0.6 dB
- **shovel_dig** `(hard=0.5, toss=False)`: shovel into gravel, RECORDED: steel bite, then a scoop of stones, 3 bites x 4 scoops x 5 pitches; the old soil push and blade modes under it. toss=True adds the earth pattering down .4 s later · 0.50 s / 3677 Hz / 0 % / 32 % / -0.3 dB
- **shovel_ring** `(note='E5')`: the blade hits a stone: a bright 'tank' with a hand-damped metal ring, two close partials beat · 0.92 s / 1084 Hz / 0 % / 8 % / -0.2 dB
- **thud_light**: a clod of earth lands: soft 'pf-tup', a few crumbs roll away · 0.50 s / 435 Hz / 74 % / 7 % / -6.5 dB
- **thud_heavy**: a barrow-load of earth lands: deep push, wide body, crumbling tail. Overtones at 150-500 Hz so that a phone plays it too · 0.84 s / 480 Hz / 64 % / 6 % / -5.9 dB
- **slab_crack** `(big=False)`: a paving stone splits: 'krk-KRAK', four fractures within 80 ms on dry stone partials, then chips · 0.69 s / 1563 Hz / 4 % / 18 % / -0.7 dB
- **slab_land**: a paving slab falls flat: stone 'dopp', rocks once on its edge, grit · 0.55 s / 790 Hz / 16 % / 6 % / -2.2 dB
- **cart_loop** `(d=3.2, rev=0.8)`: wooden cart that needs oil: 'eee-uh ... eee-uh' once per turn, planks rumble, a clack per stone. Seamless loop of d seconds · 3.20 s / 480 Hz / 10 % / 1 % / -2.2 dB
- **ground_collapse** `(d=2.4)`: the street caves in: a crack, a growing rumble with rocks inside it, big lumps landing, sand running at the end · 2.44 s / 691 Hz / 24 % / 4 % / -4.2 dB
- **pat_earth** `(n=3, dt=0.16)`: the shovel pats the ground flat round the buffalo: 'pat pat pat', satisfied · 0.81 s / 545 Hz / 63 % / 6 % / -5.2 dB
- **heap_slump** `(d=1.5)`: the burnt palace sags into the picture: 'krrk ... flump', charred beams knock, broken tiles clatter down, soot settles · 1.62 s / 779 Hz / 34 % / 7 % / -2.6 dB
- **palace_slide** `(pause=0.3, d=1.5, n=15)`: THE comic hit. One finger: 'tip'. Nothing for `pause` s. A tiny 'crk'. Then the whole old palace goes, RECORDED roof tiles and beams that come faster and faster, my xylophone roof running DOWN the scale under them, a tumbling wash that grows, and the landing 'WHUMMP' (hero boom + falling earth + recorded last pieces), one late tile: 'tink'. The landing is palace_land(pause,d) seconds after the start (1.59 s with the defaults) · 3.20 s / 976 Hz / 30 % / 8 % / -2.3 dB

### WATER

- **flood_hit** `(d=2.2)`: HERO 2: a wall of water hits: 'WHUMM-PSHHH'. RECORDED wave (its second slap .4 s later stays in), my deep slap at 0 (42-60 Hz), splash edge and big bubbles inside, drops rain down at the end · 2.31 s / 786 Hz / 31 % / 5 % / -4.8 dB
- **river_hit** `(d=2.8)`: HERO 3: the dam gives way: RECORDED snap, then the whole river (burst + wave, 4 semitones lower than flood_hit), three planks fly, my boom and sub under it; it comes nearer for .5 s · 2.91 s / 655 Hz / 54 % / 4 % / -5.1 dB
- **lens_gulp**: water swallows the lens: 'GLOOMP', everything goes dull in .15 s, one very big bubble and five small ones climb · 1.08 s / 584 Hz / 0 % / 3 % / -2.1 dB
- **drip** `(note=None, hole=True)`: one drop: 'plink', a tiny tick and then a bubble whose pitch rises; a smaller second bubble · 0.54 s / 1185 Hz / 0 % / 2 % / -0.0 dB
- **plop** `(note='E4')`: a stone into deep water: hollow 'blop', a large air bubble that slides up a fifth, small drops after it · 0.74 s / 572 Hz / 0 % / 2 % / -1.2 dB
- **splash_small**: somebody steps into it: short 'plish' · 0.60 s / 1496 Hz / 0 % / 10 % / -1.3 dB
- **splash_big**: a person falls in: slap, deep hollow under it, drops rain back · 1.27 s / 1241 Hz / 20 % / 6 % / -1.5 dB
- **splash_huge**: a barrow or a tree falls in: heavy 'ka-woosh of water' with a real low end and a long rain · 2.31 s / 1024 Hz / 30 % / 4 % / -2.1 dB
- **wave_roar** `(d=4.6, peak=0.55, left=0.25, right=0.8)`: the flood comes round the corner and passes: far rumble first, then the top opens, loud foam at `peak`, then it runs away boiling. RECORDED water (its own fade flattened, a new one drawn), my bubbles in it; it is no whoosh · 4.62 s / 697 Hz / 31 % / 4 % / -3.6 dB
- **lapping_loop** `(d=6.0)`: canal at rest: soft irregular laps against the wall, a hollow 'glup' now and then. Seamless loop · 6.00 s / 734 Hz / 0 % / 4 % / -1.0 dB
- **gurgle** `(d=1.1)`: the last water goes down a drain: 'glug-lug-lug', big round bubbles in pulses that get faster · 1.64 s / 487 Hz / 0 % / 0 % / -0.6 dB
- **bubbles** `(d=1.2, rate=13)`: the buffalo blows bubbles, blissful: separate round pops, 280-900 Hz, each one rises · 1.70 s / 476 Hz / 0 % / 0 % / -0.7 dB
- **plank_pull** `(d=0.75)`: he pulls the last plank out of the dam as if he opened a door for a guest: wet wood slides 'eeeerrk' upwards, 'pok' it is out (at d), a polite latch 'k-tk' · 1.29 s / 787 Hz / 2 % / 5 % / -1.1 dB
- **trickle** `(d=1.3, grow=False)`: the river sends a polite scout: thin clear 'tititi-blip', single drops you could count. grow=True: it gets fuller towards the end, ready for the burst · 1.73 s / 1354 Hz / 0 % / 7 % / -0.0 dB
- **dam_crack**: the dam gives way: RECORDED ticks that come faster, then one thick snap (.52 s) with my low knock and stone crack under it; water begins to dribble · 1.65 s / 812 Hz / 36 % / 8 % / -4.5 dB
- **dam_burst** `(d=3.0)`: hero sound: the earth wall bursts, RECORDED: snap at 0, a wall of water with lumps of earth in it, more lumps after 1.1 s; under it my boom, over it splash and foam (the recording has no top) · 2.75 s / 786 Hz / 30 % / 4 % / -3.9 dB
- **set_down** `(bell=True, light=False)`: the river puts the stall down like a bus at its stop: water sighs 'pshh', wood settles 'dunk-tk' softly at .24 s, small bell 'ding-ding'. light=True for the barber's chair: smaller, one higher bell · 1.45 s / 951 Hz / 5 % / 6 % / -1.8 dB
- **fish_blub** `(flap=True)`: a live fish looks out of the soup: 'blub ... blub?', the second one ends higher; then the tail slaps the broth once, 'plit' · 0.87 s / 653 Hz / 0 % / 2 % / -0.5 dB
- **float_twitch**: the girl's float in the dry mud moves by itself: 'plip', one small round dot, twice as quick as a drip, and a hair of fishing line · 0.36 s / 815 Hz / 0 % / 0 % / -0.0 dB
- **rain_crown** `(note='E6')`: one single raindrop hits the emperor's crown: 'tnk', tiny tin ring and a wet dot · 0.53 s / 1806 Hz / 0 % / 32 % / -0.0 dB

### WOOD

- **log_knock** `(note='A3')`: a hollow log is hit: round 'tock' with air in it · 0.41 s / 625 Hz / 2 % / 1 % / -3.4 dB
- **log_tune** `(k=0)`: the floating forest is a xylophone: log number k sounds on the k-th step of the scale (A3 B C# E F# A4 ...), rosewood 'bonk' with water under it · 0.68 s / 620 Hz / 0 % / 1 % / -5.2 dB
- **door_creak** `(d=1.0)`: the tea-house door swings open onto nothing: 'iiirrr-eeeEEK', slow then fast, stops dead, and .25 s later the latch swings alone: 'tik' · 1.65 s / 1184 Hz / 2 % / 11 % / -0.3 dB
- **foot_tok** `(n=2, dt=0.24)`: the emperor stamps twice on the new ground: 'tok tok', dead solid, wood on stone, no hollow under it: the proof · 0.57 s / 867 Hz / 15 % / 2 % / -3.7 dB
- **logs_bump** `(wet=True)`: two floating logs meet, RECORDED knocks (11 to choose from): 'tok-tonk'; my tuned logs (E3-A3, a fourth) under them, a small slosh · 0.69 s / 662 Hz / 2 % / 4 % / -2.4 dB
- **raft_creak** `(d=0.95)`: raft of logs and rope under load: dry slow creak that bends up and gives in ('krrreeeek-uh') · 1.12 s / 1038 Hz / 4 % / 16 % / -0.9 dB
- **raft_loop** `(d=5.0)`: the forest floats by: RECORDED rafts (knocks, ropes, water along the bark), louder knocks squeezed, my slow creaks between. Seamless loop, stereo · 5.00 s / 911 Hz / 4 % / 10 % / -1.4 dB
- **hammer_tap** `(k=0, note=None)`: wooden mallet on a wooden peg: dry 'tok'. k=0,1,2... the peg goes in, the pitch climbs the scale · 0.34 s / 866 Hz / 2 % / 2 % / -1.6 dB
- **column_thump** `(note='A1')`: a red column lands on its stone foot: floor-shaking 'dommm', wood body, a stone clack on top, dust · 0.84 s / 577 Hz / 46 % / 3 % / -5.0 dB
- **beam_click** `(note='E5')`: tenon slides into mortise and locks: tiny rub, 'tk-TOCK' · 0.38 s / 1125 Hz / 2 % / 6 % / -0.7 dB
- **roof_tiles** `(n=9, dt=0.075, up=True, start=0, octave=4, rush=0.985)`: roof tiles run up the roof like a xylophone: clay clacks on the A pentatonic scale, left to right. dt = seconds between tiles, last one rings · 0.94 s / 1227 Hz / 1 % / 16 % / -0.1 dB
- **finish_chime** `(root='A4')`: the building is finished: four small bells roll up A-C#-E-A over a warm wooden chord; soft sparkle above 6 kHz · 2.39 s / 881 Hz / 0 % / 1 % / -0.1 dB
- **plaque_drop** `(k=0, wrong=False)`: a wooden problem plaque falls into its cords: 'TOCK', the cords twang, it swings back and forth and creaks ('eek . uk . k'). k=0,1,2: F#, E, C#, the three-problems motif. wrong=True (number four): Bb, a semitone off, a duller board, it hits its neighbour · 1.26 s / 1088 Hz / 1 % / 5 % / -0.4 dB
- **door_knock** `(n=2, dt=0.19)`: the tea man knocks on his own door in the palace wall: 'tok-tok', a real hollow door, polite · 0.51 s / 503 Hz / 4 % / 1 % / -4.1 dB
- **heads_turn** `(n=7, d=0.42)`: all heads turn to us: a run of tiny wooden ticks from both sides that ends together: 'tk-k-tk-k-TK' (last one at d) · 0.75 s / 1410 Hz / 0 % / 21 % / -0.0 dB

### PEOPLE

- **crowd_gasp** `(n=9)`: a street full of people breathes IN, RECORDED: 'hhhAAH!', swells for .3 s and stops dead; my cartoon gasp under it for the edge · 0.89 s / 896 Hz / 0 % / 7 % / -0.8 dB
- **laugh_small** `(n=3)`: two or three neighbours snicker behind their hands, RECORDED, 5 cuts, own pitch and place each time · 1.31 s / 522 Hz / 2 % / 6 % / -3.8 dB
- **laugh_big** `(n=13)`: the whole street laughs, RECORDED: starts at once (cut into the full roar), single laughs of the same crowd stand in front left and right, three of my 'ha-ha' voices sharpen the rhythm · 2.65 s / 1112 Hz / 0 % / 8 % / -0.2 dB
- **laugh_stop** `(stops=(1.0, 1.35, 1.65, 1.95, 2.5), uh=True)`: the laughter dies one voice at a time, RECORDED: single laughs of the crowd, each neighbour stops at an own second (stops=...), the last one goes on alone, giggles once more, notices it, and says my small 'uh?' · 3.17 s / 886 Hz / 1 % / 8 % / -1.3 dB
- **crowd_grumble** `(d=2.2, n=9)`: angry street: the RECORDED yell, 8 semitones down, dull and in slow waves, my 'rhubarb rhubarb' in it gives the syllables; no word to understand · 2.40 s / 515 Hz / 1 % / 1 % / -0.5 dB
- **crowd_scream** `(d=1.5, n=12)`: the whole street screams at him, RECORDED, cartoon cut: 'WAAAAH!' at full level after 20 ms, two groups left and right, a third too high, the end falls down; two shaky voices of mine on top keep it funny · 1.56 s / 1027 Hz / 0 % / 9 % / -0.0 dB
- **crowd_push** `(d=1.25, n=5)`: eight men push the buffalo, RECORDED: 'hhhnnnNNNG...', pressure climbs for d seconds, then all let go: 'pfaah'. My strained voices under it carry the rise in pitch · 1.98 s / 1067 Hz / 1 % / 11 % / -0.4 dB
- **crowd_cheer** `(d=1.9, n=15, claps=True)`: hooray: 'yeeaAAH' and 'woo-hoo' jump up a fifth and hold, some claps inside · 2.09 s / 738 Hz / 0 % / 9 % / -0.8 dB
- **market_loop** `(d=8.0)`: RECORDED street market: voices, steps, bowls, no word stands out. For a very quiet bed under the street until everybody is angry. Seamless loop, stereo; without the recording: soft talking of nine neighbours · 8.00 s / 725 Hz / 2 % / 3 % / -0.8 dB
- **hm** `(mood='question')`: one closed-mouth 'hm?' (question: dips and jumps up), 'hm.' (flat: sceptical) or 'hmm!' (happy: up and bright) · 0.64 s / 334 Hz / 10 % / 0 % / -3.7 dB
- **steam** `(d=0.85, puffs=2)`: head boils over: 'pf-pf-TSSSS' with a small kettle whistle inside that climbs and gives up · 0.97 s / 3037 Hz / 0 % / 13 % / -0.0 dB
- **gulp**: somebody swallows: 'glp' · 0.36 s / 317 Hz / 0 % / 0 % / -5.6 dB

### ANIMALS

- **moo:calm**: water buffalo, a RECORDED cow taken down to buffalo size. calm: 'mmmoooh' falls; ask: ends high, 'mmmoo-uh?'; bliss: long, soft, shaking, mouth closed; huff: short and rough with breath · 2.00 s / 403 Hz / 12 % / 0 % / -2.3 dB
- **moo:ask**: water buffalo, a RECORDED cow taken down to buffalo size. calm: 'mmmoooh' falls; ask: ends high, 'mmmoo-uh?'; bliss: long, soft, shaking, mouth closed; huff: short and rough with breath · 1.51 s / 517 Hz / 8 % / 3 % / -1.7 dB
- **moo:bliss**: water buffalo, a RECORDED cow taken down to buffalo size. calm: 'mmmoooh' falls; ask: ends high, 'mmmoo-uh?'; bliss: long, soft, shaking, mouth closed; huff: short and rough with breath · 2.86 s / 316 Hz / 30 % / 0 % / -3.7 dB
- **moo:huff**: water buffalo, a RECORDED cow taken down to buffalo size. calm: 'mmmoooh' falls; ask: ends high, 'mmmoo-uh?'; bliss: long, soft, shaking, mouth closed; huff: short and rough with breath · 0.84 s / 535 Hz / 21 % / 4 % / -2.5 dB
- **chew** `(n=3, rate=1.55)`: buffalo chews, RECORDED bites (9 to choose from, no bite twice in a row), 4 semitones down: 'crumsh ... crumsh'; my jaw and some wet grass give the size · 1.78 s / 1519 Hz / 12 % / 14 % / -1.4 dB
- **snort_water**: nostrils under water: fluttering 'pbbbbrrh' and a burst of bubbles · 1.05 s / 551 Hz / 1 % / 2 % / -1.3 dB
- **ear_flick**: one buffalo ear, very small: 'fip' · 0.33 s / 1048 Hz / 3 % / 21 % / -1.7 dB
- **egret_squawk** `(n=1)`: white egret, offended, RECORDED: hoarse 'kraaak', cut to a hard start, every call another length and pitch · 0.67 s / 1895 Hz / 0 % / 33 % / -0.0 dB
- **bird_ask**: the bird still sitting on the floating branch: one short question 'twi-it?', soft, 1.6-2.4 kHz · 0.59 s / 1906 Hz / 0 % / 48 % / -0.0 dB
- **wing_flap** `(n=4, rate=9)`: egret takes off: 'fup-fup-fup-fup', soft feathers, each beat a pressure push and a short rustle; short separate beats, so no whoosh · 0.71 s / 1095 Hz / 13 % / 10 % / -1.1 dB

### COMEDY

- **dungeon_clank**: somebody guesses 'a dungeon': iron door 'KLANNG', chain links rattle down, big stone echo · 1.46 s / 992 Hz / 1 % / 7 % / -1.4 dB
- **hook_tok**: the girl's hook lands on dry mud: 'tok', then the line falls, 'tk' · 0.55 s / 1082 Hz / 1 % / 4 % / -0.4 dB
- **slurp** `(d=0.55)`: one long noodle goes in: 'ssslllLLURP-p', wet lips, the pitch climbs, ends with a small smack · 0.86 s / 1114 Hz / 1 % / 3 % / -0.3 dB
- **wing_boing** `(note='A3', d=0.95, wob=10.0, bend=1.0)`: the hat wing springs back: 'b-doi-oi-oi-oing'. A clamped beam: the slow swing (wob Hz) makes it stiffer twice per swing, so the pitch of the higher modes (1 : 2.80 : 5.49 : 9.07) wobbles wide and then settles on `note` · 0.99 s / 751 Hz / 0 % / 5 % / -2.1 dB
- **wing_slap** `(tail=0.3)`: a hat wing across somebody's face: flat 'PAK!' with cheek under it, a small twang after it · 0.61 s / 1159 Hz / 3 % / 10 % / -2.8 dB
- **beads** `(d=0.55, n=38)`: the emperor's bead curtain: jade and wood pearls clack against each other, dense at first, last ones single · 0.74 s / 2008 Hz / 0 % / 25 % / -0.0 dB
- **ladle_pot** `(note='C#5', hard=0.6)`: the noodle seller bangs the ladle on the pot: 'BONG' of thick iron with a small bright edge, wobbling because the soup moves · 1.32 s / 1249 Hz / 0 % / 20 % / -0.3 dB
- **chopstick_tick**: two chopsticks: dry little 'tik-tk' of bamboo · 0.26 s / 1649 Hz / 0 % / 24 % / -0.0 dB
- **pour_hole** `(d=1.5, wait=0.75, stop=True)`: tea is poured, and goes on falling: RECORDED trickle, my rising tone in it, then nothing, then far below a late 'plop' with a deep echo (stop=False: only the pouring) · 4.04 s / 880 Hz / 0 % / 5 % / -2.5 dB
- **snip** `(n=1, dt=0.24)`: barber's giant scissors: blades slide 'shhk' and close 'tk' · 0.37 s / 2316 Hz / 0 % / 4 % / -0.0 dB
- **razor** `(d=0.42, stop=True)`: the razor goes down the cheek 'shhhrrp' ... and stops in the middle: 'tk' · 0.74 s / 4981 Hz / 0 % / 22 % / -0.0 dB
- **reel** `(d=1.0, r0=16, r1=46)`: the girl's fishing reel: wooden pawl clicks that speed up and slow down, 'trrrRRRRrrr-k' · 1.14 s / 1758 Hz / 3 % / 14 % / -0.3 dB
- **cork** `(note='A4', sq=True)`: 'p-TOK!': squeak of the cork, then the bottle neck sounds as a hollow pop · 0.33 s / 835 Hz / 0 % / 3 % / -0.3 dB
- **slide_down** `(d=0.8, hi='E6', lo='A4')`: slide whistle falls: 'peeeeeooooo', wooden pipe with breath and a little vibrato · 1.03 s / 997 Hz / 0 % / 3 % / -0.0 dB
- **slide_up** `(d=0.6, lo='A4', hi='E6')`: slide whistle rises: 'ooooweeep!', faster at the end · 0.82 s / 732 Hz / 0 % / 1 % / -0.1 dB
- **wobble_board** `(d=1.1, note='E3', wob=5.2)`: a thin board is shaken: 'wubba-wubba-wub', the tone and its mouth-like colour open twice per swing · 1.22 s / 708 Hz / 1 % / 1 % / -1.1 dB
- **stretch** `(d=0.8, snap_=True)`: rubber is pulled: squeaky stick-slip that climbs 'nnnrrreeEEEK', then lets go with a 'pwip' · 1.05 s / 492 Hz / 2 % / 1 % / -1.7 dB
- **tada** `(lo='E4', hi='A4', crackle=True)`: tiny tin trumpet: 'ta-DAAA', proud, a little flat, the last note breaks · 0.96 s / 869 Hz / 0 % / 7 % / -0.2 dB
- **coin_hole** `(wait=1.5, note='E6')`: a coin drops into a deep hole: 'ting', two smaller tings on the way, further away each time, a long wait ... and a tiny wet 'plink' at the bottom · 3.50 s / 1621 Hz / 0 % / 26 % / -0.0 dB
- **umbrella_pop**: oil-paper umbrella: bamboo catch 'k-k-k' and it snaps open at .115 s: 'FUMP', a tight drum skin, ribs rattle, one spring. The air is short (60 ms), so it is a pop and no whoosh · 0.66 s / 627 Hz / 6 % / 5 % / -3.5 dB

### SIGNS

- **guess_pop** `(k=0)`: a guess appears: soft round 'pop' from a mouth; k=0,1,2... climbs the scale · 0.31 s / 406 Hz / 0 % / 0 % / -1.2 dB
- **tick123** `(k=0)`: counting 'one, two, three': wood tick with a small bell inside; k=0,1,2 = A, C#, E, the third one rings longer · 0.47 s / 1069 Hz / 1 % / 8 % / -0.4 dB
- **brush_tick** `(k=0)`: problem solved: an ink brush makes a tick, short stroke down, long stroke up ('sk-shhk'), and a small wood-and-bell note answers .175 s after the start. k=0,1,2: A, C#, E, each a step higher; k=3: high A, all done · 1.10 s / 1574 Hz / 0 % / 16 % / -0.1 dB
- **wrong_honk** `(n=2)`: wrong guess: rubber-ball horn, 'honk-hoonk', second one lower and tired · 0.67 s / 480 Hz / 0 % / 3 % / -2.9 dB

### HITS

- **hero_boom** `(note='A1', d=1.5)`: the big one: felt transient, drum skin that drops from 110 to 55 Hz, saturated so that 110-330 Hz carries it on a phone, a push of air, hall tail · 1.52 s / 696 Hz / 49 % / 3 % / -5.4 dB
- **gong_soft** `(**k)`: warm temple gong, swells for 60 ms: "dooong" · 3.00 s / 267 Hz / 12 % / 0 % / -5.6 dB
- **gong_hard** `(**k)`: opera gong "DANGgg", the top blooms after the stroke and the pitch sinks · 2.83 s / 764 Hz / 0 % / 6 % / -3.2 dB
- **sub_drop** `(d=1.1, hi=132, lo=36)`: the floor goes away: a bass tone slides down two octaves; its overtones make it readable on a phone · 1.14 s / 179 Hz / 63 % / 0 % / -7.6 dB
- **opera_block** `(n=2, dt=0.085, note='A5')`: Peking-opera clapper: hard little 'da-da', dry · 0.42 s / 1546 Hz / 1 % / 14 % / -0.1 dB
- **opera_cymbal** `(open_=False)`: small hand cymbals: 'tsai!', choked after .2 s by the hands, or open · 0.49 s / 4795 Hz / 0 % / 12 % / -0.0 dB
- **small_gong** `(note='E5', d=0.9)`: xiaoluo, the small opera gong: 'tai~', the pitch bends UP after the stroke, that is its joke · 1.02 s / 1056 Hz / 0 % / 7 % / -0.0 dB
- **opera_pattern** `(q=0.5)`: entrance of the minister in five strokes on the beat (q = seconds per beat): da-da | CANG - tsai - CANG . tai~ · 2.36 s / 964 Hz / 0 % / 6 % / -2.0 dB

## 2. The 25 effects of GAP.md
1 shovel_slam · 2 rubble_pan + slab_land · 3 crowd_gasp · 4 chew(n=1), then moo('huff' or 'calm') with nothing round it · 5 flood_hit · 6 lens_gulp · 7 wing_boing (note= A3, C#4, E4 so that every turn is another step) · 8 ladle_pot · 9 drip or rain_crown, umbrella_pop · 10 heap_slump · 11 plaque_drop(k=0,1,2), wrong=True for number four · 12 schlonk(k=0,1,2,3) · 13 door_creak · 14 snip, razor · 15 crowd_push, ear_flick · 16 dungeon_clank, bubbles, snort_water · 17 reel, hook_tok, float_twitch · 18 coin_hole · 19 mud_suck, dam_crack, plank_pull, then nothing · 20 river_hit · 21 set_down, set_down(light=True) · 22 slurp, fish_blub · 23 log_tune(k) · 24 raft_creak + logs_bump, raft_loop as bed · 25 palace_slide (landing 1.59 s after its start: `f0 = land - 30*X.palace_land()`), foot_tok. Emperor = beads.

## 3. The music (`sound/music5.py`): "The Dig", original
A major pentatonic (A B C# E F#), 112-128 beats a minute: every section gets a whole number of half beats between its first and last frame, so it always ends on the cut. One cheeky wrong note: **Bb**, a semitone above home, answered by A.
**The cell** (2 beats = one scoop): dig, dig, TOSS, it tumbles back: `A4 A4 A5 F#5 E5 C#5`. With every scoop the low notes go one step down (A, F#, E, C#), the toss stays on A5: the hole gets deeper.
Theme, 8 bars (/ = half bar): 1 `A4 A4 A5 F#5 E5 C#5 / F#4 F#4 A5 F#5 E5 B4` · 2 `E4 E4 A5 B5 A5 F#5 / E5 Bb4! A4 -` · 3 = 1 · 4 `E4 E4 A5 C#6 B5 A5 / F#5 E5 A5 -` · 5 `C#6 B5 A5 F#5 / B5 A5 F#5 E5` · 6 `A5 F#5 E5 C#5 / E5 F#5 E5 C#5 B4` · 7 = 1 · 8 `E4 E4 A5 - Bb5! - / Bb4 Bb4 A4`. Chords A F#m D E | A F#m D A | D Bm A Esus | A F#m D A.
**Three problems** = `F#5 E5 C#5` (the tail of the cell). **Number four** = `Bb`, wrong, with bassoon, tuba, muted trumpet. **One hole** = `F#5 E5 C#5 -> A`, home (frame 1889, and again on "palace", 2039). plaque_drop has the same notes (F#4 E4 C#4, wrong Bb3); brush_tick climbs A C# E.
Variations, each a function of a section `S(f0,f1,beats)`: main (the theme), grumble (street, bassoon in minor), machine (digging; gives the frames of the 8 scoops), hole (one plucked note that sinks half a tone, then nothing), river (B part in strings and horns, running plucked water, choir), proof (tune at half speed, one more layer every 4 beats) with rise (each landing = next step of the scale), three, joke (three notes and a trapdoor at 2093 that leads into frame 0). Alone: `music5.py sketch` -> `work/sketch/*.wav`.
Instruments: General MIDI soundfont (flute, piccolo, bassoon, tuba, muted trumpet, horns, strings, choir, marimba, glockenspiel) plus our own plucked string (Karplus-Strong), big soft drum and noise-free trapdoor slide.
**Whole film**, silences included: 82-121 blink and flood · 1240-1251 before the river · 1108-1149 your turn · 1160-1168 · 1408-1423 · 1504-1511 nobody looks · 1868-1889 "one ... hole".
`work/music_cues.json` = sync points, moved to the pictures: digs 692, 707 ... 767 (one every 15 frames: door 722, beard 767), boards 608, 613, 618, board 4 at 846 (Bb), 885 again, land 1591.8 ... 1709.3, boards 1852, 1856, 1860, `home` 1889, `home2` 2039, `trapdoor` lands on the last slam 2084.

## 4. Levels and the mix
`score.py`: `fx(frame, sound, class, pan, db, hush, at)`. Mono and stereo sounds. `at` = the second inside the sound that must sit on the frame (`X.palace_land()`, .24 for set_down, .175 for brush_tick, .11 for schlonk). A hero hit makes its own silence: 11 frames before it music -26 dB, beds -20, tails of other effects -14; .5 s after it music -4 dB. `hush=0` for a hero with an own run-up (palace_slide). `dip(x,t,db)`: the rest of a long hit gets out of the way of the next word. `tile(x,d)`: loop a bed.
Classes against the voice: hero -.5 (loudest 40 ms; lands at 0 to +.5) · story -6.5 (peaks at -5.5) · light, tick -11.5 (peaks -10.5) · wash -10 · bed -14.5 · air -21. Effects bus -3 dB round 5 kHz. Pan is used at 85 % (was 55 %).
`tools/mix.py voice music sfx out seconds [music_db=-19] [fx_db=0] [pocket=1]`: while somebody speaks, music and effects make room between .85 and 4.6 kHz: attacks (first 40 ms) of effects only 2.5 dB, long textures (foam, debris, crowd, tails) 10 dB, the words in `work/key.json` (them, tea, hole, he, Holes) up to 10 dB more. Nothing changes where nobody speaks. Clean limiters; -14 LUFS, true peak under -2 dBTP. It prints the numbers of GAP.md D and the words that are hardest to hear. The end runs into frame 0 (loop).
`audio.py` = the score on the picture frames of notes/cues_1..4.md, 169 effects, heroes 6, 121, 1251, 1889, 2084. `c(frame, sound, S N B H, left/right -1..1, dB, at=)`. `OUT` lists the cues left out so that the voice stays clear. The first draft on word frames is work/audio_draft.py.

## 5. The recordings (`sound/samples/*.mp3`, 16 files)
`X.smp(name)` loads one (needs ffmpeg), `X.sm(name,a,b,semitones,...)` cuts seconds a..b with a tight start. The recording is the main layer, the synthetic layer adds only sub, bite, tuning. File or ffmpeg missing: the old version `<name>_syn` plays by itself.
shovel_slam -> shovel_slam · dig3 -> shovel_dig (3 bites, 4 scoops), slam crumbs · palace_slide -> palace_slide · wave_wall -> flood_hit, wave_roar, river_hit, dam_burst · dam_burst -> dam_crack, dam_burst, river_hit, wave_roar, palace landing · rafts -> logs_bump (11 knocks), raft_loop, river planks · gasp -> crowd_gasp · snicker -> laugh_small (5 cuts), last voice of laugh_stop · laugh_crowd -> laugh_big, laugh_stop · crowd_yell -> crowd_scream, crowd_grumble (no words in it) · push_give_up -> crowd_push · moo -> the four moos · chew -> chew (9 bites) · egret -> egret_squawk · market -> **market_loop** (new, very quiet bed, `'bed',db=-4`, ends before the silence of frame 108) · tea_well -> pour_hole.
Seeds change cut, pitch and side. Contact is still at 0; still later: palace landing 1.59 s, dam_crack snap .52 s, crowd_push release at d, pour_hole plop at d+wait. These sounds are stereo now; `pan()` takes stereo too. crowd_cheer has no recording and stays synthetic.
