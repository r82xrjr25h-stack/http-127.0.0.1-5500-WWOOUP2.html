# 05 — Sound: voice, music, effects, mix, cue sheet

**Contents:** 0. Method and limits · 1. Voice · 2. Music · 3. Effects · 4. Mix targets · 5. Cue sheet for a new 65 s film


Measured, not heard. Every sound name is a reading of a spectrogram plus the picture at that time.
"0 dB" in this file = RMS of the voice while it speaks (−16.2 dBFS in the finished file). Example: "−12" means 12 dB below the voice.

**The recipe in eight lines**
1. One mono, dry, bright narrator, talking 83–86 % of the time, 3.4–3.8 words/s, gaps of 30–280 ms. No pause is longer than 0.3 s.
2. One music loop per film, one tempo, minor key, from the first frame to the last word. It sits 18–20 dB under the voice.
3. The music changes by muting and adding layers at story beats, not by changing tune.
4. No measurable ducking (gap level vs speech level: +1.5 / −1.0 / −0.9 dB, inside the noise).
5. Effects follow the picture, not the voice. They play under the words: only 7 of 90 short effects fall in a sentence gap.
6. About one clear effect every 1.1–2.1 s, in clusters. Between clusters there are holes of 2–8 s with music only.
7. The biggest effect of the film is as loud as the voice (0 dB). Normal hits are 8–15 dB lower.
8. The film ends with a short chord on or just after the last word, and stops within about 0.6 s.

## 0. Method and limits
- Tools: ffmpeg EBU R128; pocketsphinx forced alignment of the captions (word times ±0.1 s); pyin pitch; tempogram and autocorrelation; RNNoise voice estimate, and the remainder as music + effects; side signal (L−R)/2; frame strips at 30 fps for the listed events.
- The voice is centred, so the side signal shows only music and effects. It is 30–32 dB below the mid signal.
- Under speech, effect levels are estimates (±4 dB). A band in brackets means that only that band was free of voice leakage: the full sound is louder than the number.
- Sharp rectangular side patches (mirror 8.17, 30.1, 51.13; rail 46.9) are AAC coding artefacts, not effects. I left them out.
- Confidence: **A** = clear in the spectrum and matches the picture. **B** = clear in one, plausible in the other. **C** = may be a consonant or codec noise; do not copy.
- rail.mp4: 0–0.97 s is a phone ping at 1.2 kHz with no film sound; the film sound starts at 0.97. The original ending is missing.

## 1. Voice

### 1.1 Rate and pauses
| | mirror | jar | rail (to 50.56) | target |
|---|---|---|---|---|
| words | 244 | 235 | 169 | 225–240 in 65 s |
| words/s incl. gaps | 3.81 | 3.61 | 3.44 | 3.6 |
| median sentence, w/s | 3.95 | 3.81 | 3.46 | 3.8 |
| voice active | 86 % | 83 % | 84 % | 84 % |
| sentence gap, median ms | 150 | 170 | 155 | 160 |
| gap range ms | 50–280 | 30–240 | 80–250 | 50–280 |

Pooled gaps (54): under 100 ms 17 %, 100–149 ms 24 %, 150–199 ms 33 %, 200–280 ms 26 %. Syllables: about 4.9/s.

Speed is acting:
- **Fast (4.4–6.0 w/s):** mockery, asides, small jokes. "Wait, what's a mirror…" 6.0; "In May, you can fit…" 5.5; "See, even your gaps…" 5.2; "The guards laughed him…" 5.1.
- **Slow (2.5–3.4 w/s):** turn, count, last line. "Then summer comes…" 2.6; "Then all eight." 3.1; last sentences 3.4 (mirror) and 3.1 (jar).
- The longest gaps (200–280 ms) come before a change of speaker, a new place or a turn. The shortest (30–100 ms) join a set-up to its pay-off ("Then all eight." → 30 ms → "At once.").

### 1.2 Pitch and energy
| f0 Hz | P10 | P25 | median | P75 | P90 | P10–P90 |
|---|---|---|---|---|---|---|
| mirror | 130 | 156 | 201 | 248 | 293 | 14.1 semitones |
| jar | 123 | 143 | 181 | 233 | 280 | 14.2 |
| rail | 138 | 163 | 205 | 259 | 320 | 14.6 |

- The range is wide: 14 semitones is animated storytelling, not a newsreader.
- Usual shape: start high (210–330 Hz), step down, end low (110–230 Hz). Median glide on the last word: −2.3 / −0.6 / −3.6 semitones.
- Peaks sit on the funny or new word, not on the noun of the topic: jar "toy" 422 Hz, "screaming" 361, "again" 355; rail "something" 446, "see" 402, "railroad" 396; mirror "just" 395, "racetrack" 361, "betting" 350.
- Energy is almost flat: whole sentences lie between −14.5 and −18.0 dBFS. The loudest are the pay-offs: jar "Then all eight. At once." (+1.1…+1.3 dB, pitch +4 to +5 semitones), mirror "Then the hill flashes…" (+1.2 dB).

### 1.3 Quoted lines
The same narrator seems to act all parts (guess: the spectrum shows no other microphone or effect). The change is register and speed, not volume.

| line | register vs narration | w/s |
|---|---|---|
| mirror, mocker "Wait, what's a mirror…" | 123 Hz, −8.5 semitones | 6.0 |
| mirror, mocker "Maybe try wiping it" | 97 Hz, −12.6 | 4.2 |
| mirror, clerk "Pal. That horse…" | 215 / 173 Hz, near narration | 3.2 / 4.8 |
| jar, guard "Hey, it's the toy guy" | 403 Hz, **+13.9** | 3.9 |
| jar, guard "Did your frogs…" | 282 Hz, +7.7 | 4.1 |
| rail, boss "You're wrecking my railroad" | 335 Hz, +8.5 | 3.2 |
| rail, boss "See, even your gaps…" | 183 Hz, wide 114–349 | 5.2 |

Rule: a dry mocker goes **8–12 semitones down**, an excited or angry one goes **8–14 up**. On average, quotes are 0.5–0.7 dB quieter than narration. The gap before a quote is 110–280 ms.

### 1.4 Processing
- **Dynamics:** sentence RMS spread about 3 dB; 50 ms peaks: median −8, P99 −3.3 dBFS. That is firm levelling plus a limiter near −2.5 dBFS. Peak minus speech RMS is 14.5 dB, so transients survive.
- **Brightness (speech + bed, dB re 120–250 Hz):** 250–500 −2; 500–1k −5…−7; 1–2k −10; 2–4k −13; 4–8k −11; 8–12k −13; 12–16k −18. The 4–8 kHz band is 2.3 dB higher than 2–4 kHz: an airy top without a hard presence peak. Nothing above 16 kHz (AAC).
- **Low cut:** the spectrum falls 10–13 dB between 125 and 100 Hz. What is left below 100 Hz is music and effects (guess: high-pass at 90–110 Hz).
- **Room:** after a phrase the level falls from −5 to −15 dB in 60–75 ms (median). As a decay time that is at most 0.36–0.45 s, and it includes the natural end of the word. Dry booth sound, no added reverb.
- **Stereo:** pure centre.

### 1.5 Every sentence
MIRROR

| t | w/s | gap before ms | f0 median Hz (P10–P90) | level re film mean dB | words |
|---|---|---|---|---|---|
| 0.07–2.96 | 4.2 | – | 251 (167–312) | +1.0 | He bet his life savings … |
| 3.01–7.79 | 3.8 | 50 | 233 (138–319) | +0.1 | The whole betting room is … |
| 7.96–11.05 | 3.9 | 170 | 245 (145–337) | -0.4 | He just sits by the … |
| 11.33–12.50 | 6.0 | 280 | 123 (98–261) | -0.2 | **quote** Wait, what's a mirror going … |
| 12.65–18.17 | 4.5 | 150 | 169 (123–296) | +0.2 | Well, the racetrack is right … |
| 18.39–21.70 | 3.3 | 220 | 200 (114–287) | -0.2 | Race after race, the favorite … |
| 21.83–24.80 | 4.4 | 130 | 183 (142–268) | +0.2 | And by the fifth, the … |
| 24.93–25.83 | 3.3 | 130 | 260 (95–339) | +1.1 | **quote** Hey, mirror man. |
| 25.96–26.91 | 4.2 | 130 | 97 (88–123) | -1.3 | **quote** Maybe try wiping it. |
| 27.08–34.99 | 3.8 | 170 | 212 (146–292) | +0.8 | In the last race, the … |
| 35.08–38.57 | 4.0 | 90 | 210 (144–243) | +1.2 | Then the hill flashes and … |
| 38.74–41.20 | 4.1 | 170 | 189 (132–263) | -0.9 | The guy behind the counter … |
| 41.40–41.71 | 3.2 | 200 | 215 (168–217) | -0.8 | **quote** Pal. |
| 41.89–45.26 | 4.7 | 180 | 173 (118–266) | -0.9 | **quote** That horse lost a race … |
| 45.36–50.32 | 4.0 | 100 | 195 (141–287) | -0.2 | You see, back then, betting … |
| 50.49–52.34 | 3.8 | 170 | 166 (125–218) | +0.0 | And until it did, bets … |
| 52.51–57.89 | 3.7 | 170 | 220 (166–300) | +0.6 | Up on that hill, his … |
| 58.01–64.13 | 3.4 | 120 | 162 (120–287) | -0.4 | So while the room is … |

JAR

| t | w/s | gap before ms | f0 median Hz (P10–P90) | level re film mean dB | words |
|---|---|---|---|---|---|
| 0.09–5.13 | 3.8 | – | 176 (118–270) | -0.2 | He put a bronze ball … |
| 5.27–7.06 | 3.4 | 140 | 154 (124–244) | -1.2 | The whole court burst out … |
| 7.27–13.35 | 3.5 | 210 | 183 (128–254) | -0.4 | You see, there were eight … |
| 13.45–17.60 | 4.6 | 100 | 151 (122–272) | -0.2 | But the emperor had the … |
| 17.74–20.26 | 3.2 | 140 | 166 (116–243) | +0.0 | Weeks later, a ball fell, … |
| 20.37–22.10 | 4.6 | 110 | 166 (131–274) | +0.6 | Not even a ripple in … |
| 22.34–23.98 | 3.0 | 240 | 171 (118–226) | -0.1 | Now they laughed even harder. |
| 24.20–29.30 | 3.9 | 220 | 203 (140–304) | -0.4 | The emperor called it the … |
| 29.46–32.65 | 4.4 | 160 | 176 (124–282) | -1.0 | So he dragged it up … |
| 32.85–35.30 | 3.3 | 200 | 144 (113–252) | +0.2 | Then one night, a ball … |
| 35.50–36.47 | 3.1 | 200 | 231 (173–295) | +1.1 | Then all eight. |
| 36.50–36.98 | 4.2 | 30 | 242 (188–301) | +1.3 | At once. |
| 37.11–40.26 | 3.8 | 130 | 242 (188–328) | +0.3 | He ran to the city … |
| 40.49–41.77 | 3.9 | 230 | 403 (375–422) | -0.9 | **quote** Hey, it's the toy guy. |
| 41.94–43.41 | 4.1 | 170 | 282 (201–337) | -0.3 | **quote** Did your frogs get hungry … |
| 43.52–45.67 | 5.1 | 110 | 212 (156–271) | -0.1 | The guards laughed him all … |
| 45.90–48.39 | 4.0 | 230 | 147 (107–231) | -1.0 | The next morning, the palace … |
| 48.58–52.29 | 3.8 | 190 | 153 (116–232) | +0.2 | Inside the jar hung a … |
| 52.50–55.17 | 3.7 | 210 | 211 (126–277) | +0.1 | The slightest nudge and the … |
| 55.25–58.13 | 3.8 | 80 | 162 (122–275) | +0.1 | The rod snapped the dragon's … |
| 58.29–60.21 | 4.2 | 160 | 140 (116–205) | +1.1 | One ball meant a nudge … |
| 60.39–64.89 | 3.1 | 180 | 185 (134–266) | +0.8 | All eight meant the biggest … |

RAIL (the first sentence starts late in the recording, so its rate is too high; the end of "thrilled" is about 45.5, so that rate is really about 3.4)

| t | w/s | gap before ms | f0 median Hz (P10–P90) | level re film mean dB | words |
|---|---|---|---|---|---|
| 1.39–3.28 | 5.3 | – | 258 (131–304) | +1.2 | He sawed gaps into a … |
| 3.36–8.45 | 3.9 | 80 | 204 (144–290) | +1.1 | You see, two companies are … |
| 8.60–11.59 | 3.0 | 150 | 213 (137–326) | +0.8 | And whoever finishes first gets … |
| 11.67–13.27 | 4.4 | 80 | 210 (139–311) | +1.7 | He's the youngest engineer on … |
| 13.44–18.05 | 3.7 | 170 | 211 (154–288) | +0.6 | And when his boss sees … |
| 18.16–19.43 | 3.1 | 110 | 335 (222–378) | -0.3 | **quote** You're wrecking my railroad. |
| 19.68–21.43 | 4.0 | 250 | 171 (129–225) | +1.5 | But he won't close a … |
| 21.65–25.98 | 3.2 | 220 | 201 (134–316) | -0.6 | The other company lays their … |
| 26.06–31.02 | 3.4 | 80 | 200 (143–260) | -1.3 | Their trains glide across the … |
| 31.23–35.86 | 3.5 | 210 | 191 (137–298) | -1.2 | The newspapers start calling it … |
| 35.95–38.68 | 2.6 | 90 | 222 (126–345) | -1.8 | Then summer comes and something … |
| 38.76–40.07 | 3.1 | 80 | 209 (176–309) | -1.6 | His gaps start shrinking. |
| 40.25–41.88 | 5.5 | 180 | 174 (115–343) | +1.5 | In May, you can fit … |
| 42.02–43.87 | 3.8 | 140 | 225 (146–267) | -1.1 | By July, barely a sheet … |
| 44.05–46.01 | 2.6 | 180 | 188 (135–344) | -0.2 | And his boss is thrilled. |
| 46.17–47.72 | 5.2 | 160 | 183 (114–349) | +0.3 | **quote** See, even your gaps know … |
| 47.88–50.56 | 3.0 | 160 | 178 (117–333) | -0.7 | Meanwhile, on the perfect railroad, … |

## 2. Music

### 2.1 Facts per film
| | mirror | jar | rail |
|---|---|---|---|
| tempo | 151.1 BPM (feels like 75.5, two to the bar) | 96.6 BPM (eighths 193) | 78.5 BPM (eighths 157) |
| confidence | high (ACF 0.79) | medium-high; accent 3+3+2 | high |
| key | G minor, turns to G major for the win and the last chord | D natural minor | E minor, Andalusian cadence |
| loop | Gm7 Gm7 Cm6 D7(♭9)-type, 8 bars = 12.71 s | Dm Dm B♭ C, 4 bars = 9.94 s | D C B7 Em, 8 beats = 6.11 s |
| guess: instruments | plucked bass, muted guitar/banjo or piano off-beats, clarinet or muted brass line | harp or zither plucks with bell-like top, low bass, later strings/flute, frame drum | plucked bass, muted guitar, gliding lead with vibrato (saw, theremin or whistle) |
| story colour | caper, 1920s swing | court, legend | dry western, slightly odd |
| starts | full level on frame 1 | frame 1–2 | with the film |
| tempo changes | none | none | none in the recorded part |

An older study gives rail 104–108 BPM in C–G major. That tempo is 4/3 of 78.5 (104.7); 78.5 BPM explains the peaks at 1.31, 2.62, 3.93 and 5.24 Hz.

### 2.2 Section changes and their beats
**Mirror**
| from | layer change | beat |
|---|---|---|
| 0.05 | full band at once | hook, laughing room, mirror joke |
| 12.65 | thin: bass + high plucks | "Well, the racetrack…": explanation |
| 21.8 | full band | "And by the fifth…": the crowd mocks |
| 34.75 | **stop bar**, only a rising line (470 → 1150 Hz) | "Then the hill" |
| 35.70 | band slams in | "flashes" |
| 42.75 | thin + cart rumble | milk-cart joke |
| 45.05 | light; almost empty at 50.1–50.75 | "You see, back then…": the rule |
| 50.75 | medium, thin again at 53.2 | bets stay open, the hill |
| 53.95 | long full chords, G major at 57.12 | horse nine wins |
| 58.0 | full band + laughter | the room still laughs |
| 60.92 | full stop of 0.16 s, one bar, then **drop-out from 61.55 to 63.42** | "nine, nobody's laughing" |
| 63.45 | one G6 chord, fades by 64.1 | last word |

**Jar**
| from | layer change | beat |
|---|---|---|
| 0 | light plucks + bass | hook, court, jar tour |
| 13.7 / 17.4 | adds a layer / stronger | army pride / false alarm |
| 22.4 | sustained lead 420–1000 Hz, bells disappear | mockery, exile, sunset |
| 34.4 | effects take over | one, two, eight balls |
| 37.1 | low string/drum pulse 170–420 Hz | run to the gate |
| 42.3 | very dark: almost nothing above 1 kHz | guards laugh, walk home |
| 46.1 | covered by the collapse | rubble |
| 48.6 | back to the **opening texture** | inside the jar: mechanism |
| 58.3 / 61.7 | build / covered by quake rumble | one ball, all eight |
| 64.0 | rumble cut dead; chord at 64.55 | "underneath them" |

**Rail**
| from | layer change | beat |
|---|---|---|
| 0.97 | bass + chords, under train | hook |
| 4.2 | light | the race, canyon |
| 11.3 | thin rising line | "the youngest engineer" |
| 13.1 | **gliding lead enters** and becomes the mood | boss sees the gap |
| 20.4 | thin | he refuses |
| 22.1 | lead | the rival |
| 28.4 | covered by coach rumble until 31.2 | clickety clack |
| 31.2 | lead | nickname, summer, gaps shrink |
| 47.0 | almost only the lead, 0.75 s | "you were wrong" → before "Meanwhile" |
| 47.8 | bass + chords return | the perfect railroad |

### 2.3 Common grammar
- Explanation = thinnest arrangement. Mockery and action = fullest.
- Mirror empties the music for 0.9 s **before** the turn word and brings the band back **on** it. Rail does a milder version (0.75 s, only the lead) before "Meanwhile". Jar has no stop: there the ball hits take over.
- 18 of 32 layer changes fall within 0.35 s of a sentence start. The others follow one word or one picture event inside the sentence ("flashes", the balls, the coach).
- Mechanism returns to the texture of the opening.
- Before the last word: drop the band (mirror) or cut the noise dead (jar), then one chord.
- Level in clean gaps: −36 / −38 / −36 dBFS mid, so −19 to −21.5 dB in the quietest gaps; median of all gaps −35 dBFS = −19 dB.

## 3. Effects

### 3.1 Density
| | mirror | jar | rail (49.5 s) |
|---|---|---|---|
| listed (without music hits) | 42 | 60 | 44 |
| confidence A + B | 31 | 57 | 38 |
| per second, A + B | 0.48 | 0.88 | 0.77 |
| screen time with an effect | 34 % | 37 % | 28 % |
| busiest 10 s | 40–50: 9 | 30–40: 14 | 1–10: 13 |
| quietest 10 s | 10–20: 2 | 10–20: 4 | 40–50: 4 |

Long events (gallop, rumble, train) count once. Some rows are parts of a longer event (rail train peaks, clack groups).

### 3.2 Levels by class (dB re voice, best from moments without voice)
| class | typical | range | dur | examples |
|---|---|---|---|---|
| hero hit, 1–2 per film | **0** | −2…+1 | 0.6 s | jar all eight balls 36.10; quake low band 62.29 |
| story hit | −8 | −4…−10 | 0.3–0.6 s | ball in frog −7…−10, landing −8, gate slam −8, tower crash −5 |
| light hit, knock | −14 | −10…−17 | 0.1–0.2 s | jaw, dissolve thud, cart settles |
| whoosh | −12 | −9…−17 | 0.3–0.5 s | 2.02, 20.18; rail 8.40, 21.45 |
| tick, click | −13 | −9…−20 | 0.05–0.1 s | telegraph key, chalk letters |
| noise wash (steam, sparks, dust) | −12 | −9…−16 | 0.4–1.1 s | rail 13.06, 25.45 |
| rumble/ride bed | −14 | −5…−20 | 1.4–7 s | gallop, coach, cart; the noisy train is −5 on purpose |

### 3.3 How effects are placed
- **Hits land on the contact frame** (±1 frame in the strips): hammer 0.95, ball 19.00, floor 23.62, balls 34.38 / 35.10 / 36.06, spike 25.70 (rail).
- **Whooshes start before the change:** 0.10–0.25 s before the middle of the dissolve or whip (jar 20.18 → dissolve 20.40; 40.28 → 40.45).
- **A small click often marks the dissolve itself** (jar 32.02, 37.18, 45.86; mirror 52.61; rail 47.70).
- **Repeats escalate:** ball 1 −10, ball 2 −9, all eight 0 dB. The loudest hit is saved for the turn.
- **The same sound returns with the same meaning:** ball clang at 1.8, 19.0, 34.4, 35.1, 36.1, 57.7, 60.6, 61.1. The proof of the story has its own sound.
- **Low end belongs to effects:** gallop, coach, collapse and quake live at 25–150 Hz, where the voice has nothing.
- **Beds end with the shot:** gallop stops at the cut 3.70; coach rumble stops at 31.2; quake stops at 64.0, before the last word is finished.

### 3.4 Where effects are missing on purpose
- **rail 26.35–28.35** "glide across the canyon without a sound": no effects, music only. The noisy train starts at 28.35 at −5 dB. The best sound joke of the three.
- **mirror 61.55–63.42:** the band is gone while the room stops laughing; only the cash rumble and a sparse line.
- **mirror 3.7–20.9:** almost only music for 17 s. A dialogue comedy needs few effects.
- **jar 8.3–12.2, 49.0–53.0, rail 38.3–42.1:** object tour and mechanism set-up stay clean, so the first contact sound is clear.
- **jar 40.6–46.1:** dark and nearly empty before the crash at 46.4.
- I found no effect on blinks, ordinary arm moves, mouth moves or captions (no caption pop).

### 3.5 Maps
MIRROR

| time | likely sound | picture event | dB re voice (band) | dur s | st/m | conf |
|---|---|---|---|---|---|---|
| 0.90 | ceramic/wood smash | hammer hits the piggy bank (f28), cracks f28, bursts f30 | -8 | 0.11 | m | A |
| 1.10 | coin and shard shower, bright rattle | coins and shards fly, then fall | -13 (2000-15500 Hz) | 1.40 | m | A |
| 1.10 | gallop thumps under it | horse runs past, dust cloud; stops with the cut at 3.70 | -11 (25-120 Hz) | 2.60 | m | A |
| 5.15 | dry tick | whip pan to the hero | -17 | 0.19 | m | C |
| 10.28 | small bright "ting" | hand mirror comes up | -15 | 0.11 | m | B |
| 12.28 | small bright tick | push-in through the hand mirror starts | -15 | 0.05 | m | B |
| 18.15 | soft air/crowd haze | telescope view opens | -18 | 0.35 | m | C |
| 19.82 | soft thud | favourite passes the post | -10 (25-120 Hz) | 0.06 | m | C |
| 20.95 | cloth rustle | sack thrown over the big mirror | -34 (4000-15500 Hz) | 0.65 | m | B |
| 22.20 | room laughter/murmur | regulars at the barrel table laugh | -23 (2000-8000 Hz) | 1.60 | m | B |
| 27.50 | gallop bed, low | race: favourite passes, wave to his mom, rival far behind | -19 (25-120 Hz) | 7.00 | m | A |
| 34.58 | short burst/whoosh | end of the parking-lot shot, cut to the hill | -16 (1000-15500 Hz) | 0.17 | m | B |
| 35.68 | band hit on flash | mirror on the hill flashes | -13 | 0.35 | m | A |
| 36.48 | knock | hero stands up with the cash brick | -9 | 0.08 | m | C |
| 37.13 | tick | walk to the counter | -7 (4000-15500 Hz) | 0.05 | m | C |
| 37.70 | cash slap plus paper burst | brick lands on the counter, bills jump | -5 | 0.19 | st | A |
| 41.60 | paper flutter | bill sticks on the clerk's visor | -15 | 0.31 | m | C |
| 42.90 | cart-wheel rumble growing | milk cart drives toward camera | -16 (25-120 Hz) | 2.15 | st | A |
| 43.58 | gravel/wheel pass | cart passes the suitcase | -14 | 0.32 | m | B |
| 44.24 | hard knock 1 (partly the /p/ of "pulling") | cart hits a bump | 1 (25-120 Hz) | 0.07 | st | B |
| 44.35 | hard knock 2 | same | -12 (25-120 Hz) | 0.22 | st | A |
| 45.62 | skid/stop hit | horse brakes, dust | -11 | 0.15 | st | A |
| 46.02 | wood/bottle knock, 630 Hz ring | cart settles | -22 (500-1000 Hz) | 0.10 | st | B |
| 46.46 | same knock | dissolve to the race track | -10 (25-120 Hz) | 0.15 | m | C |
| 47.40 | tick | push into the judge's booth | -19 | 0.05 | m | C |
| 47.65 | telegraph key clicks (train) | judge taps the key, sparks from f1430 | -13 | 0.40 | m | A |
| 49.20 | sounder clicks | spark at the sounder on the desk | -20 | 0.42 | m | B |
| 49.80 | sounder clicks | same | -22 | 0.35 | m | B |
| 50.12 | sounder click cluster in the voice gap | two sparks at the sounder | -11 | 0.40 | m | A |
| 51.03 | tick | cut to the room | -10 (4000-15500 Hz) | 0.06 | m | C |
| 52.20 | soft haze | regulars grin | -16 | 0.32 | m | C |
| 52.61 | click | dissolve to the hill at dusk | -11 | 0.11 | m | B |
| 54.88 | gallop surge | horse nine rears, bolts out of dust | -7 | 1.57 | st | A |
| 55.42 | hit | hoof/launch accent | -17 (25-60 Hz) | 0.19 | m | C |
| 57.10 | win chord swell (music) | by a nose | -12 | 0.35 | m | A |
| 58.50 | knee slaps/laughter thumps, stereo | room laughs | -23 (60-500 Hz) | 1.25 | st | B |
| 59.46 | tick | (before the first letter) | -24 | 0.21 | m | A |
| 60.03 | low tick, stereo | first N is drawn 60.3-60.5 | -21 | 0.17 | st | A |
| 60.88 | chalk/click tick | letter I starts (60.9) | -10 | 0.05 | m | A |
| 61.28 | chalk/click tick | second N starts (61.25) | -9 | 0.05 | m | A |
| 61.48 | chalk/click tick, stereo | second N done (61.5) | -9 | 0.10 | st | A |
| 61.88 | chalk/click tick | E, first cash enters | -9 | 0.06 | m | A |
| 62.05 | money avalanche, low rumble plus paper | cash falls from above and buries the hero | -18 (25-120 Hz) | 1.40 | st | A |
| 63.43 | final chord sting (music) | last word | -14 | 0.52 | m | A |

JAR

| time | likely sound | picture event | dB re voice (band) | dur s | st/m | conf |
|---|---|---|---|---|---|---|
| 0.55 | whoosh in | push-in to the dragon's mouth (0.70–0.95) | -22 (1000-8000 Hz) | 0.35 | st | A |
| 1.22 | soft thud | ball reaches the jaw | -21 | 0.35 | m | B |
| 1.76 | metal clang, partials 370/650/1000 Hz, low drop 120 to 60 | ball seated, glint star on the fang | -13 (250-1000 Hz) | 0.64 | st | A |
| 2.02 | whoosh | camera rises over the jar lid to the throne | -10 | 0.34 | m | A |
| 4.72 | whoosh plus speed-line hit | snap zoom on "run", radial lines | -24 (4000-15500 Hz) | 0.08 | m | A |
| 5.25 | hit | whip pan to the court starts | -7 | 0.18 | m | A |
| 5.40 | whoosh tail | pan lands on the throne | -13 | 0.16 | m | B |
| 7.48 | low rumble/drone | big jar revealed, slow orbit | -23 (25-120 Hz) | 0.77 | m | A |
| 10.10 | knock | orbit accent | -16 (25-120 Hz) | 0.21 | m | C |
| 12.25 | creak/air, low | push down to the frog | -25 | 1.15 | m | B |
| 14.35 | big whoosh | crane up over the army | -20 (500-8000 Hz) | 0.33 | st | A |
| 17.90 | rumble then crack | jar trembles, jaw opens | -18 | 0.62 | st | A |
| 18.98 | clang, 430/525/780 Hz | ball lands in the frog, impact lines | -7 | 0.57 | st | A |
| 20.18 | whoosh | frog to wine cup dissolve | -16 | 0.35 | m | A |
| 23.02 | crowd laughter | court laughs, one falls off the bench | -16 | 0.46 | st | B |
| 23.58 | body thud 200 to 80 Hz | he hits the floor | -10 | 0.10 | st | A |
| 26.42 | whoosh | cut to the gate | -9 | 0.15 | m | B |
| 27.02 | throw whoosh | inventor flies through the arch | -22 (4000-15500 Hz) | 0.34 | st | A |
| 27.66 | landing thud plus dust | he lands, dust puff | -8 | 0.44 | st | A |
| 29.15 | gate slam | gate closes behind the jar | -8 | 0.45 | st | A |
| 29.66 | thud | dissolve to the hill | -17 | 0.16 | st | B |
| 30.05 | drag scrape | cart dragged uphill | -33 (4000-15500 Hz) | 0.45 | m | A |
| 30.55 | cart bump | wheel | -30 (4000-15500 Hz) | 0.14 | m | A |
| 30.94 | cart bump | wheel | -17 | 0.21 | m | A |
| 31.38 | cart bump | wheel | -24 | 0.11 | m | A |
| 31.82 | cart bump | wheel | -16 | 0.23 | m | A |
| 32.02 | click | cut to the hut and fire | -23 | 0.35 | st | B |
| 33.20 | snore/low rumble | Zz over the sleeper | -32 (25-60 Hz) | 0.60 | m | B |
| 33.91 | jaw click | ball starts to fall | -11 | 0.05 | st | A |
| 34.36 | clang 1 | ball 1 in frog | -10 | 0.44 | st | A |
| 35.08 | clang 2 | ball 2 in frog | -9 | 0.42 | st | A |
| 36.04 | clang 3, biggest, all eight | all balls land, hair stands up, dust ring | 0 | 0.61 | st | A |
| 37.18 | bar click | cut to the gate bars | -17 | 0.33 | st | A |
| 37.50 | 7 running steps | he runs to the bars | -32 (4000-15500 Hz) | 1.45 | st | B |
| 38.98 | bars rattle, 4 pulses | he shakes the bars | -16 (2000-15500 Hz) | 0.60 | st | A |
| 40.28 | whoosh | dissolve to the wall walk | -13 | 0.19 | m | A |
| 43.50 | laughter/low rumble | guard laughs, dissolve | -22 (25-120 Hz) | 0.75 | m | B |
| 45.86 | click | dissolve to morning | -20 | 0.06 | m | B |
| 46.40 | crash 1 | tower tips over | -5 | 0.55 | st | A |
| 46.95 | collapse rumble 30–150 Hz | dust column grows | -6 | 1.45 | st | A |
| 47.15 | crash 2 | closer view, debris | -6 | 0.60 | st | A |
| 48.14 | thud | late stone | -25 | 0.18 | st | B |
| 48.40 | rumble tail | dust wipes the picture | -16 | 0.60 | m | B |
| 53.06 | nudge: low thud plus two clicks | pendulum housing jolts, spider falls | -9 (25-120 Hz) | 0.36 | st | A |
| 53.72 | knock | pendulum starts | -11 | 0.05 | m | C |
| 54.62 | bell hits rod | contact | -17 (1000-15500 Hz) | 0.10 | st | A |
| 54.72 | rod slide, 1–8 kHz | camera follows the rod | -10 | 0.35 | st | A |
| 55.28 | ratchet | rod runs through the wall | -18 | 0.18 | m | A |
| 55.82 | jaw click | dragon jaw | -18 | 0.28 | st | A |
| 56.86 | jaw click | jaw opens further | -22 | 0.35 | m | C |
| 57.43 | click | ball leaves the jaw | -15 | 0.16 | m | B |
| 57.68 | clang | ball in frog | -16 (1000-4000 Hz) | 0.37 | m | A |
| 58.28 | whoosh | dissolve to the far mountain | -15 (500-4000 Hz) | 0.34 | st | A |
| 58.96 | rock crack plus slide | summit breaks off | -12 (1000-15500 Hz) | 0.18 | st | A |
| 59.30 | low rumble, distant | camera races back over the fields | -22 (25-120 Hz) | 1.40 | st | A |
| 60.55 | clang | first of eight | -8 | 0.09 | st | A |
| 61.10 | clang, all eight | all balls land | -4 | 0.55 | st | A |
| 61.68 | quake rumble 30–150 Hz | road and ground split | -7 (25-120 Hz) | 2.27 | st | A |
| 62.40 | crack to 16 kHz | fault bursts open | -7 (1000-15500 Hz) | 0.16 | st | A |
| 63.45 | noise swell, stops dead | glow peak, then stop at 64.0 | -25 (4000-15500 Hz) | 0.47 | st | A |
| 64.53 | final chord (music) | last word | -24 | 0.35 | m | A |

RAIL

| time | likely sound | picture event | dB re voice (band) | dur s | st/m | conf |
|---|---|---|---|---|---|---|
| 1.40 | saw strokes/low rumble | hero saws the rail, train lamp behind | -22 (25-120 Hz) | 0.60 | st | B |
| 1.63 | tick | saw | -30 (4000-15500 Hz) | 0.21 | st | B |
| 1.80 | metal tick | saw leaves the cut | -15 | 0.27 | m | A |
| 2.20 | steam hiss 8–16 kHz | camera orbits, train near | -12 | 0.14 | st | A |
| 2.40 | train pass, broadband | loco sweeps past the hero | -17 (25-2000 Hz) | 1.28 | st | A |
| 2.80 | pass peak 1 | wind on the hero | -10 | 0.35 | st | A |
| 2.99 | pass peak 2 | same shot | -7 | 0.17 | st | A |
| 3.22 | pass peak 3, loco enters frame | buffer beam cuts in at f97 | -15 | 0.30 | st | A |
| 3.68 | whoosh out, low | camera leaves over the canyon | -14 | 0.47 | m | A |
| 7.78 | click | plank creak/beam end | -32 | 0.35 | st | B |
| 8.30 | burst | whip up starts | -13 | 0.28 | st | B |
| 8.40 | whoosh | tilt up out of the canyon | -12 | 0.38 | m | A |
| 9.80 | fly-over whoosh | flight over desert and houses | -13 | 0.80 | m | A |
| 10.55 | hall air | into the station hall | -25 (1000-4000 Hz) | 0.57 | st | B |
| 11.36 | soft hit | camera stops on the tycoon | -12 | 0.35 | m | A |
| 12.50 | thud | workers on the beam | -8 | 0.07 | st | B |
| 13.06 | splash/steam, cymbal-like, 1.5–14 kHz | bearded worker with the mug, then dissolve to the boss | -14 | 0.42 | st | A |
| 14.38 | low hit with the chord | boss bends to the gap | -16 | 0.35 | m | A |
| 17.47 | hit plus hiss | face full purple, steam starts | -14 | 0.07 | m | A |
| 18.18 | steam jets | ears blow while he shouts | -22 (4000-15500 Hz) | 0.38 | m | A |
| 21.45 | whoosh | pan off to the ground | -9 | 0.35 | m | B |
| 22.00 | click | rail set down | -16 (2000-8000 Hz) | 0.06 | m | C |
| 23.58 | metal hit | inspector tests the joint | -13 | 0.17 | st | A |
| 23.72 | glide along the rail, 0.5–5 kHz | macro move over the joint | -13 | 1.10 | st | A |
| 25.45 | sledge swing, hit (peak 25.70) and spark wash | golden spike hit at 25.70, sparks to 26.3 | -9 | 0.90 | st | A |
| 28.35 | coach rumble 40–270 Hz | cut to the noisy train | -5 | 2.85 | st | A |
| 28.48 | clack group 1 | wheels on gaps | -8 | 0.47 | st | A |
| 29.40 | clack group 2 | cup jumps | -17 (25-120 Hz) | 0.50 | st | A |
| 30.05 | clack group 3 | coffee over the boss | -5 | 0.70 | st | A |
| 33.48 | paper crumple | newspaper lowered | -12 | 0.15 | st | A |
| 33.80 | paper swish plus step | he turns away, light change | -9 | 0.06 | st | A |
| 35.10 | step/shuffle | crowd boards | -16 | 0.15 | m | A |
| 35.30 | step/shuffle | crowd | -18 | 0.12 | st | A |
| 37.70 | air/low swish | camera drops to the rail | -33 (4000-15500 Hz) | 0.60 | m | B |
| 38.15 | thud | camera lands on the rail | -13 (1000-15500 Hz) | 0.19 | m | A |
| 42.18 | calendar page rip, rising 1–12 kHz | page flies off, July | -27 (2000-8000 Hz) | 0.23 | st | A |
| 42.66 | knock | gap shut | -12 (25-120 Hz) | 0.05 | m | C |
| 43.78 | click | paper pulled out of the gap | -12 | 0.05 | m | A |
| 44.38 | click | boss steps on the crate | -21 | 0.17 | m | C |
| 44.88 | tutti accent (music) | "thrilled" | -17 | 0.21 | m | A |
| 45.46 | click | cut | -13 | 0.35 | m | B |
| 47.45 | tap | cane tap in the pause | -26 | 0.22 | m | C |
| 47.70 | click | dissolve | -18 | 0.24 | m | B |
| 48.74 | rail tick | rail macro, heat | -13 | 0.24 | m | C |
| 49.80 | creak/hiss | rail bends | -16 | 0.35 | m | C |

st = clearly stereo, m = centre or not measurable. "dur" is the event window for long sounds, the time above −12 dB for short ones. Letter ticks in mirror (60.9–61.9) fit a painter writing N-I-N-E on the board and also the spoken telegraph clicks; I cannot tell which.

## 4. Mix targets

### 4.1 Reference and target
| | mirror | jar | rail | **target** |
|---|---|---|---|---|
| integrated LUFS | −14.0 | −14.1 | −14.2 | **−14.0 ±0.3** |
| loudness range LU | 2.6 | 2.1 | 3.4 | **2–3.5** |
| true peak dBTP | −2.1 | −2.2 | −2.6 | **≤ −2.0** |
| short-term P10 / P90 LUFS | −15.1 / −12.8 | −14.9 / −13.2 | −16.0 / −12.7 | **−15 / −13** |
| momentary P95 LUFS | −11.3 | −11.9 | −11.4 | **−11.5** |
| voice RMS while speaking, dBFS | −16.2 | −16.1 | −16.4 | **−16.2** |
| music in gaps re voice, median dB | −18.4 | −18.7 | −18.5 | **−19** |
| side re mid, whole film dB | −32 | −30 | −30 | **−28…−32** |
| side re mid, music only dB | −16 | −18 | −14 | **−14…−18** |

### 4.2 Numbers for a script
```json
{
 "master":   {"lufs": -14.0, "lra": [2.0, 3.5], "true_peak_db": -2.0, "limiter_ceiling": 0.74},
 "voice":    {"rms_db": -16.2, "pan": 0, "highpass_hz": 95, "shelf_hz": 5000, "shelf_db": 2,
              "sentence_spread_db": 3, "reverb": 0, "gap_ms": [50, 280], "gap_median_ms": 160},
 "music":    {"db_re_voice": -19, "thin_db": -22, "full_db": -17, "stop_db": -60,
              "duck_db": 0, "highpass_hz": 45, "dip_hz": [1500, 4500], "dip_db": -3, "side_re_mid_db": -16,
              "fade_in_s": 0, "end_tail_s": 0.6},
 "fx":       {"hero_hit": 0, "story_hit": -8, "light_hit": -14, "whoosh": -12, "tick": -13,
              "wash": -12, "bed": -14, "noisy_bed": -5, "side_re_mid_db": -12, "max_hero_hits": 2},
 "low_end":  {"mono_below_hz": 120, "rumble_band_hz": [30, 150], "voice_empty_below_hz": 100},
 "timing":   {"hit_offset_frames": 0, "whoosh_lead_s": 0.15, "stop_before_turn_s": [0.2, 1.0]}
}
```
My recommendations, not measurements: all `highpass`, `shelf` and `dip` values, `thin_db`, `full_db`, `stop_db`, `mono_below_hz` and the effects `side_re_mid_db`. The other values are measured or lie inside the measured range.

### 4.3 In this engine
`engine/score.py` places every effect at its class level with `fx(frame, sound, 'story')`, and `tools/mix.py` keeps the music at −19 dB without ducking. So write class names, not gains. Whoosh and paper sounds are left out by a standing rule of the channel owner (SKILL.md §1), although the references use both.

## 5. Cue sheet for a new 65 s film
Beats follow story.md. Levels are dB re voice. Pick one motif sound (the object of the story) and keep it for the marked cues.

| time | beat | music layer | effects (function names from `alib.py`) | level |
|---|---|---|---|---|
| 0.00 | HOOK first frame | full loop, level at once, no fade | – | −17 |
| 0.7–1.0 | first act | same | **MOTIF 1**: the act itself (`metal`/`wood`/`crunch`) | −7 |
| 1.0–3.3 | result flies | same | wash or debris (`jingle`, `sizzle`), low ride if something moves | −12 |
| 3.4–3.6 | first big camera move | same | `wind` swell, 0.35 s, starts 0.15 s early | −12 |
| 3.6–8 | CHORUS 1, they laugh | full | short `crowd`, one body gag hit | −16, −10 |
| 8–17 | WORLD | thin: bass + plucks | leave 4–8 s empty; at most two camera whooshes and one tick | −22, −12 |
| 17–19 | false proof | thin | **MOTIF 2**, single | −7 |
| 19–22 | nothing happens | thin | nothing | – |
| 22–33 | LOW, wave 2 of mockery | full or sustained lead; bright layer out | place bed (cart, wind) + 2–4 story hits; one deliberate silence of 2 s if the script says "quiet" | bed −16, hits −8 |
| 33.0–33.6 | last beat before TURN | **stop bar**: one rising line or nothing | – | – |
| 33.6–34.5 | TURN "Then …" | band returns on the changed word | **MOTIF 3** + `ding` or low `boom` | −9 |
| 34.5–37 | COUNT 1-2-3 | pulse only | **MOTIF 4, 5, 6**: −10, −9, then the hero hit | −10 → **0** |
| 37–40 | reaction, run | low ostinato | 5–7 `step`, one rattle | −15, −12 |
| 40–46 | JAB 2 | darkest or thinnest, nothing above 1 kHz | nearly none; one laugh; last 1 s empty | −16 |
| 46.3–49 | BLOW | masked by effects | crash 1, crash 2 after 0.7 s, rumble bed 30–150 Hz (`thunder`, `boom`) | −5, −6 |
| 49–53 | MECH set-up | opening texture returns | nothing | −20 |
| 53–59 | MECH chain | thin + one added layer | one sound for each cause: nudge (`boom` short), contact (`metal`), slide (`scrape`), release (`click`), **MOTIF 7** | −9, −9, −10, −14, −8 |
| 59–61 | CLOSE begins | build | `wind` swell, far `boom` | −12 |
| 61–63.5 | the big picture | full, or band out for 1.9 s | hero 2: rumble bed, or a drop-out with one small tick for each reveal step | −2, or −10 |
| 63.6–64.0 | before the last word | everything cut dead | – | – |
| 64.2–64.8 | last word | one short chord (0.5–0.6 s) | – | −14 |

**Budget:** 35–55 effects, 0.55–0.85 per second; 1–2 hero hits; 8–12 story hits; 5–10 whooshes; 8–15 ticks; 3–5 beds; at least three holes of 2–4 s.

**Check before release**
- [ ] No gap in the voice over 0.3 s; one loop, one tempo; three or more layer changes on sentence starts.
- [ ] A stop bar before the turn, and the loudest effect at or just after it.
- [ ] Every contact on screen that the script names has a sound on its contact frame.
- [ ] The motif sound is heard at least four times with the same pitch.
- [ ] Last 0.5 s before the final chord has no rumble.
- [ ] −14 LUFS, LRA 2–3.5, true peak ≤ −2, voice still clear in mono on a phone.

**Keep it original:** take the grammar, not the tunes. Use another key, tempo and progression than the three loops above. Three starting points: 88 BPM in C minor (Cm A♭ Fm G), 124 BPM in A minor, swung (Am E7 Am Dm), 70 BPM in F♯ minor (F♯m D E C♯).

