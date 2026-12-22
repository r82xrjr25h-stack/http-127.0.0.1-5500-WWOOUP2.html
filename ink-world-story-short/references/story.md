# 04 — Story: how the three scripts work, and a linter that checks ours

> Study notes. Script, image and data files named below that are not in this skill were working files and are not needed.

**Contents:** 0. What is new here (not in the older skills) · 1. Beat maps · 2. Sentence-level measurement · 3. The information-gap ledger · 4. Comedy mechanics · 5. Hook anatomy · 6. Ending anatomy · 7. The linter · 8. Worked example — "The Bridge That Fired Its Own Legs"


How far to trust the numbers:
- Sentence times come from the burned-in captions, sampled every 0.2 s. Words/s for a sentence under 2 s is ±15 %.
- RAIL ends at 50.57 s in our file. Percentages for RAIL use the full film from the older study (65.2 s, 218 words, 21 sentences). Its last ~53 words are not on our recording. Beats after 50.6 s are taken from that study and marked †.
- The captions are automatic and contain errors ("it's Jockey" = *its jockey*, "dragons jaw", full stops in the wrong place at 40–43 s of RAIL). I corrected these before measuring. Ours must be corrected by hand too.

## 0. What is new here (not in the older skills)

1. **The clock is the same in all three films.** The sentence that starts with "Then" begins at 53.9 / 50.5 / 55.2 % of runtime. The last mockery ends at 70.4 / 70.5 / 73.3 % (in words: 72.0 / 71.1 / 72.0 %). The truth gets the last 27–30 %.
2. **Mockery comes in three waves**, not one: at 5–30 %, 34–55 % and 60–73 %.
3. **Mechanism and proof can swap places.** MIRROR explains first and proves on the last word. JAR proves first (rubble at 70.5 %) and explains after. §3 gives the rule for choosing.
4. **Sentence 2 is part of the hook.** In MIRROR it contradicts sentence 1 ("bet his life savings" / "hasn't bet a single dollar").
5. **The rule of the world hangs on a sign long before it is spoken.** "BETS OPEN" is in frame at 4.6, 6.2, 24.4, 36.6 and 48.9 s. The narrator says it at 51.4 s.
6. **The mechanism has no jokes.** Joke-free stretch at the end: 12.4 s in MIRROR (45.2–57.6), 19 s in JAR (45.8–64.9).
7. Older rules that these films do **not** follow:
   - "Every sentence starts from a consequence": measured 47 / 50 / 53 %.
   - "9–11 words per sentence": MIRROR averages 14.3, with a 29-word sentence.
   - "Numbers as digits": only *39* is a digit. *nine, eight, fifth* are spelled out.
   - "Present tense": JAR is past tense from start to end.
   - "Hero name + stake by 5–9 s, question to camera at the end" (ink3d §1b): none of the three has a name, a year, a question to the viewer or a call to action. That rule came from the user's advisor, so the lead must choose. The linter follows the references.
   - "No label text anywhere" (ink3d §0): the references use signs all the time. If the user's rule stays, the plant in point 5 needs a picture instead, for example an open shutter that later closes.

## 1. Beat maps

### MIRROR — 64.17 s, 243 words, 17 sentences
| beat | s | % time | words | w/s | job |
|---|---|---|---|---|---|
| HOOK | 0–3.2 | 0–5.0 | 12 | 3.8 | all his money on the worst horse; piggy bank smashed with a hammer |
| CHORUS 1 | 3.2–7.8 | 5.0–12.2 | 18 | 3.9 | the room laughs, and the text contradicts the hook |
| PLANT | 7.8–10.8 | 12.2–16.8 | 12 | 4.0 | an object that does not fit: a mirror |
| QUESTION | 10.8–12.6 | 16.8–19.6 | 7 | 3.9 | a mocker asks what the viewer is thinking |
| WORLD | 12.6–18.4 | 19.6–28.7 | 25 | 4.3 | hill, buddy, big mirror = half an answer |
| COUNT | 18.4–24.8 | 28.7–38.6 | 24 | 3.8 | race after race, nothing; bets on whether he will bet |
| JAB 1 | 24.8–27.0 | 38.6–42.1 | 7 | 3.2 | "Maybe try wiping it." |
| LOW | 27.0–34.6 | 42.1–53.9 | 29 | 3.8 | two gags show how hopeless his horse is |
| **TURN** | 34.6–38.6 | **53.9**–60.2 | 14 | 3.5 | the hill flashes, he bets everything |
| JAB 2 | 38.6–45.2 | 60.2–**70.4** | 27 | 4.1 | the clerk pities him; milk-cart topper |
| MECH (rule) | 45.2–52.4 | 70.4–81.7 | 27 | 3.8 | results come by wire; until then bets stay open |
| MECH (event) | 52.4–57.6 | 81.7–89.8 | 20 | 3.8 | what the buddy saw |
| CLOSE | 57.6–64.17 | 89.8–100 | 21 | **3.2** | the wire spells nine, the laughing stops |

### JAR — 64.93 s, 235 words, 22 sentences
| beat | s | % time | words | w/s | job |
|---|---|---|---|---|---|
| HOOK | 0–5.2 | 0–8.0 | 19 | 3.7 | ball in a dragon's mouth, warning ends on "run" |
| CHORUS 1 | 5.2–7.2 | 8.0–11.1 | 6 | 3.0 | the court laughs |
| WORLD | 7.2–17.6 | 11.1–27.1 | 40 | 3.9 | the jar, then the emperor's army (pride) |
| LOW (false failure) | 17.6–22.2 | 27.1–34.2 | 16 | 3.5 | a ball falls, nothing happens, no ripple in the wine |
| CHORUS 2 | 22.2–24.2 | 34.2–37.3 | 5 | **2.5** | they laugh harder |
| LOW (exile) | 24.2–32.8 | 37.3–50.5 | 34 | 4.0 | nickname, thrown out, alone on a hill |
| **TURN + COUNT** | 32.8–37.0 | **50.5**–57.0 | 13 | 3.1 | one ball, another, all eight |
| JAB 2 | 37.0–45.8 | 57.0–**70.5** | 34 | 3.9 | he warns the gate, the guards joke |
| BLOW | 45.8–48.4 | 70.5–74.5 | 10 | 3.9 | the palace is rubble |
| MECH | 48.4–60.2 | 74.5–92.7 | 43 | 3.6 | pendulum → rod → jaw → ball; one ball = far away |
| CLOSE | 60.2–64.93 | 92.7–100 | 15 | **3.2** | all eight = underneath them |

### RAIL — 65.2 s, 218 words
| beat | s | % time | words | w/s | job |
|---|---|---|---|---|---|
| HOOK | 0–3.3 | 0–5.1 | 9 | 2.7 | saws gaps every 39 feet |
| WORLD | 3.3–13.4 | 5.1–20.6 | 36 | 3.6 | race, canyon, prize, youngest engineer |
| JAB 1 | 13.4–21.6 | 20.6–33.1 | 27 | 3.3 | purple boss, one shout, refusal |
| LOW | 21.6–31.2 | 33.1–47.9 | 30 | 3.1 | the rival does it perfectly and wins |
| CHORUS 2 | 31.2–36.0 | 47.9–55.2 | 15 | 3.1 | newspaper nickname, customers leave |
| **TURN** | 36.0–38.8 | **55.2**–59.5 | 7 | 2.5 | summer, something weird |
| COUNT | 38.8–44.0 | 59.5–67.5 | 20 | 3.9 | gaps shrink: coin, then paper |
| JAB 2 | 44.0–47.8 | 67.5–**73.3** | 13 | 3.4 | the boss reads the proof the wrong way |
| BLOW 1 † | 47.8–54.3 | 73.3–83.3 | ? | | small symptoms on the perfect track |
| MECH † | 54.4–59.4 | 83.4–91.1 | ? | | his gap closes and he is safe |
| CLOSE † | 59.5–65.2 | 91.3–100 | ? | | the perfect track bends, a train arrives |

### The shared skeleton (budget for a 225-word script)
| # | beat | % of words | words | must do |
|---|---|---|---|---|
| 1 | HOOK | 0–8 | 9–19 | one person, one physical act, no reason |
| 2 | CHORUS 1 and/or WORLD | 5–28 | 40–60 | who laughs, what they are proud of, where we are |
| 3 | LOW (hero loses) + wave 2 | 28–52 | 45–65 | false failure, rival wins or nothing happens; nickname |
| 4 | **TURN "Then …"** | **starts 51–55** | 7–14 | one small physical change |
| 5 | COUNT (before or after the turn) | 6–10 | 5–24 | 2–3 steps, same framing |
| 6 | JAB 2 | **ends 71–72** | 13–34 | the mocker sees the proof and misreads it |
| 7 | BLOW / MECH in either order | 71–93 | 40–55 | §3 |
| 8 | CLOSE | last 6–9 | 14–21 | one sentence, slower, the reversal sits on the last word |

Word share predicts time share within 1.8 / 1.1 / 2.9 points. **A script can therefore be checked for timing before any voice exists.**

### Where they differ
| | MIRROR | JAR | RAIL |
|---|---|---|---|
| engine | the hero knows something earlier than the crowd | the hero built something true that nobody can read | nature punishes what looks perfect |
| what the crowd gets wrong | why he waits | what the ball means | what the gap means |
| hero | calm, wins money | desperate, loses everything, is right | stubborn, silent, safe |
| COUNT | before the turn (waiting) | at the turn (alarm) | after the turn (measuring) |
| order of the end | explain → prove | prove → explain | explain → prove on the rival |
| first spoken mockery | 24.8 s | 40.4 s | 18.2 s |

### Three reusable formulas
RAIL is Formula A of the older skill; below is its sharper version. E and F are new. Slots describe the function. Never keep a reference's nouns or sentences.

**Formula E — The Head Start** (hidden information; 225–245 words; explain → prove)
```
HOOK     12  He [staked everything he has] on [the worst possible choice].
CHORUS   18  The whole [room] [mocks] him, because [fact that contradicts sentence 1].
PLANT    12  He just [waits in a place with a view], because he has [a household object].
QUESTION  7  [Mocker:] What's [the object] going to do?
WORLD    25  [Where the event is / what separates it from the crowd / who is standing in between, with the object].
COUNT    24  [Round] after [round], [normal result]. By [nth], the crowd [jokes about his waiting].
JAB       7  [Nickname], [bad household advice about the object].
LOW      29  [Favourite so far ahead that + everyday gag], and [his choice so far behind that + everyday gag].
TURN     14  Then [the signal], and he [commits everything].
JAB2     27  [The official almost pities him.] "[Insult]. [Same insult, one step worse]."
MECH     47  You see, [the rule everybody forgot, 2 sentences]. [What the partner has already seen, 1 sentence].
CLOSE    21  So while [crowd's laugh from sentence 2], [result arrives piece by piece], and [the laugh is gone].
```
Topic test: did somebody really know the result earlier than the people taking the bet, order or toll? Can the head start be drawn as a line of sight?

**Formula F — The Laughed-Out Alarm** (mocked inventor vindicated; 220–240 words; prove → explain)
```
HOOK     19  He [put a small thing in a strange thing] and told [the most powerful person]: if [tiny event], [one-word order].
CHORUS    6  The whole [court/board/crew] [laughs].
WORLD    40  You see, [what the machine looks like, countable parts]. But [the powerful one's pride], and he wasn't about to [the order] because of [the object].
LOW      21  [Time] later, [tiny event] happens. Nothing. [Smallest possible proof of nothing.] Now they [laugh harder].
LOW      34  [Nickname]. [Hero and machine thrown out.] So he [lives with it, alone, within sight of them].
TURN     13  Then one [night], [event once], then [again]. Then [all of it].
JAB2     34  He [runs to warn them]. "[Nickname]! [Joke about the machine's parts]?" [They send him away laughing.]
BLOW     10  The next [morning], [the thing they were proud of] is [rubble], stated flatly.
MECH     43  [Part hangs]. [Nudge moves part]. [Part opens part]. [One signal = far.]
CLOSE    15  [All signals] meant [the biggest X] was [exactly where they stood].
```
Topic test: was the warning recorded, ignored, and then proved right? Does the machine have countable parts that can fire one by one?

**Formula A2 — The Ugly Fix** (nature beats perfection; 215–235 words; evidence → explain → prove on the rival)
```
HOOK      9  He [damaged his own work] every [number + unit].
WORLD    36  You see, [two sides race], [one impossible place]. [The prize]. [Hero is the least important person there].
JAB      27  When [boss] sees [the damage at finger scale], his face [changes colour]. "[You're ruining it]." But he won't [undo one].
LOW      30  The other side does it [perfectly] and wins. Theirs [silent/smooth]; his [annoying sound].
CHORUS   15  The papers call it [the sound], and everyone switches.
TURN      7  Then [season] comes, and something [odd] happens.
COUNT    20  His [damage] starts [changing]. In [month], [household gauge]. By [month], [thinner household gauge].
JAB2     13  And his boss is [happy]. "[Reads the proof the wrong way]."
BLOW     15  Meanwhile, on the perfect one, [two small symptoms].
MECH     18  On the worst day, [the law pushes], and his [damage] [answers].
CLOSE    20  And on [the perfect one], [the law has nowhere to go], right as [the crowd's favourite] arrives.
```
Topic test: does the ugly detail move, shrink, rattle or drip on camera over days or months?

## 2. Sentence-level measurement
| measure | MIRROR | JAR | RAIL (heard part) | target |
|---|---|---|---|---|
| words / sentences | 243 / 17 | 235 / 22 | 165 / 17 (full 218 / 21) | 210–250 / 16–24 |
| words per s | 3.79 | 3.62 | 3.26 (full 3.34) | 3.3–3.8 |
| mean / median / SD | 14.3 / 13 / 7.0 | 10.7 / 10 / 5.4 | 9.8 / 8.5 / 4.7 | mean 9–15, SD ≥ 4.5 |
| shortest / longest | 3 / **29** | 2 / 21 | 4 / 20 | ≤ 30 |
| ≤ 5 words / ≥ 18 words | 2 / 6 | 4 / 4 | 3 / 1 | ≥ 2 / ≥ 1 |
| length sequence | 12 18 12 7 25 11 13 3 4 29 14 10 17 20 7 20 21 | 19 6 21 19 8 8 5 20 14 8 3 2 12 5 6 11 10 14 10 11 8 15 | 9 20 9 7 16 4 7 14 16 15 7 4 9 7 5 8 … | never 3 long in a row |
| Flesch-Kincaid grade | 4.8 | 3.7 | 4.9 | ≤ 6 |
| one-syllable words | 76 % | 77 % | 68 % | ≥ 65 % |
| words of 3+ syllables | 4 (1.6 %) | 11 (4.7 %) | 14 (8.5 %) | ≤ 9 % |
| nouns you can draw (object or staged event) | 95 % | 97 % | 93 % | ≥ 90 % |
| abstract nouns, whole film | 3 (life, nowhere, time) | 2 (nothing, way) | 3 (business, job, something) | ≤ 4 |
| adjectives per 100 words | 4.5 | 7.2 | 7.9 | 4–8 |
| superlatives | slowest, biggest | biggest ×2, slightest, most expensive | youngest | 1–4 |
| contractions | 7 | 2 | 4 | ≥ 2 |
| spoken lines / share of words | 4 / 12.8 % | 2 / 4.7 % (+ half the hook) | 2 / 5.5 % | 2–5 / 3–14 % |
| "said", "asked", "replied" | 0 | 0 | 0 | 0 |
| names / years | 0 / 0 | 0 / 0 | 0 / 0 (months only) | ≤ 2 / 0 |
| numbers | nine ×4, fifth, last | eight ×3, one, all | 39, two, first ×2 | one number, repeated |
| most repeated noun | horse 5, race 5, hill 5, mirror 4 | ball 6, jar 4 | gap(s) 5, railroad 4 | hero object ≥ 4 |

Noun and adjective counts are hand-tagged (`nouns.py`). Expect ±2 with another tagger.

**First words.** He/His 2 of 17, 2 of 22, 3 of 17. "The" 2 / 6 / 2. "And" 2 / 0 / 3. "Then" 1 / 2 / 1. "You see," exactly **one** in each. Link openings (And, But, So, Then, Now, Meanwhile, or a time/place phrase): 47 / 50 / 53 %. The other half simply states what happens, starting from a person or a thing.

**Tense.** The rule behind all three: *present tense = the scene that is running; past tense = everything outside it.*
| where | tense | why |
|---|---|---|
| Hook, MIRROR and RAIL (0–3.3 s) | past | a finished fact, told like gossip |
| Sentence 2 onward | **past → present** | we step into the scene; the result is open again |
| MIRROR 41.2–45.2 (clerk's insult) | past inside speech | the horse's history |
| MIRROR 45.2–52.4 ("back then") | **present → past** | a rule of the old world |
| MIRROR 52.4–57.6 (buddy "just watched") | past | it happened before the bet; the tense is the trick |
| MIRROR 57.6 → end | **past → present** | back in the room for the kill |
| JAR, whole narration | past | the explanation comes after the disaster, so nothing is running |
| JAR guard's line | present | speech |

So: explain → prove films use present with a past window. A prove → explain film may stay in the past throughout.

**Speed inside the film.** Setup is fast: 4.3 w/s (MIRROR 12.6–18.4), 4.5 (JAR 13.4–17.6). The turn is slow: 3.5 / 3.1 / 2.5. The last sentence is 16 % (MIRROR) and 12 % (JAR) slower than the film's average. If the voice does not do this by itself, slow the last sentence to 85–88 %.

## 3. The information-gap ledger
✔ = knows, ? = has a question, ✘ = believes something false.

**MIRROR**
| s | viewer | crowd | hero |
|---|---|---|---|
| 0–7.8 | ? why the slowest horse, why no bet yet | ✘ he is a coward or a fool | ✔ all |
| 7.8–12.6 | ? how can a mirror help (asked aloud at 10.8) | ✘ | ✔ |
| 12.6–18.4 | ✔ a partner can signal. ? what good is that | ✘ | ✔ |
| 18.4–34.6 | ? when will it flash | ✘ he will never bet | ✔ waits |
| 34.6–45.2 | ✔ he has the signal. ? why that horse, it is last | ✘ he is throwing it away | ✔ horse nine has already won |
| 45.2–52.4 | ✔ the bets are still open: **"how" closes at 52.4 s (81.7 %)** | ✘ | ✔ |
| 52.4–57.6 | ✔ everything. ? when will they find out | ✘ still laughing | ✔ |
| 61.6–64.1 | ✔ | ✔ **"when" closes at 97 %** | ✔ |

**JAR**
| s | viewer | crowd | hero |
|---|---|---|---|
| 0–5.2 | ? run from what | ✘ joke | ✔ |
| 5.2–17.6 | ? what is it for | ✘ | ✔ |
| 17.6–24.2 | **✘ it does not work** (the film misleads the viewer) | ✘ proved useless | ✔ but cannot show it |
| 24.2–32.8 | ? was he wrong | ✘ | ✔ |
| 32.8–45.8 | ? all eight, what is coming | ✘ | ✔ screams it |
| 45.8–48.4 | **"was he right" closes at 45.8 s (70.5 %)**. ? how did it know | learns too late | ✔ |
| 48.4–58.2 | ✔ how | – | ✔ |
| 58.2–60.2 | ✔ the first ball was real as well (repairs 17.6 s) | – | ✔ |
| 60.2–64.9 | ✔ where: **closes on the last word** | – | ✔ |

**RAIL**
| s | viewer | crowd | hero |
|---|---|---|---|
| 0–13.4 | ? why damage a railroad | – | ✔ |
| 13.4–36 | ? is he wrong, the rival wins | ✘ gaps are a fault | ✔ silent |
| 36–44 | sees gaps shrink while the rail changes colour. ? why | ✘ | ✔ |
| 44–47.8 | begins to suspect | ✘ proof that he was wrong | ✔ |
| 47.8–54.3 † | ? what happens to a track with no gaps | asleep in a deck chair | ✔ |
| 54.4–59.4 † | ✔ how | ✘ | ✔ |
| 59.5–65.2 † | ✔ | learns on the last word | ✔ |

Rules that follow:
- At least one question is open until the last word. When one closes, the next is already open.
- The question changes type once, from *"is he crazy?"* to *"how?"* (JAR, RAIL) or *"when will they notice?"* (MIRROR).
- The crowd is never undecided. It is certain and wrong until the end.

### Why the mechanism comes at 70–75 %
- **MIRROR (70.4 %).** The mechanism is a *rule* (bets stay open until the wire clicks). Hearing it makes the win certain, so it can only come after the last joke at his expense. Then it turns the remaining 20 % into pleasure, because the viewer knows and the room does not. Cost: 27 words for the rule, 20 for the event.
- **JAR (74.5 %).** The mechanism is a *machine*. Explained early, it would prove him right, and all three laughs would become irritating instead of funny. It would also spoil the false failure at 17.6 s. After the rubble the viewer finally wants to know.
- In both, it starts straight after the last laugh ends (0 s later in MIRROR, 2.6 s in JAR), and takes 47 / 43 words, 12.4 / 11.8 s, 3–4 sentences, one step per sentence.

### When it may come earlier
| allowed from | condition | example |
|---|---|---|
| 12–20 % | only the *tool* and the *place*, not why it helps | the mirror and the hill |
| 55–68 % | as *evidence without a cause*: it changes on screen and the mocker misreads it | RAIL's gaps, coin and paper. The words heard never mention heat; only "summer" and the glowing rail do |
| 68–72 % | the ending is still *delayed* after the viewer understands | MIRROR |
| 74–78 % | the proof has just happened | JAR |
| never | as a definition, or before the second laugh | – |

**Order test.** Does knowing *how* make the ending certain but still not seen? Then explain → prove. Does it make the mockery unfunny? Then prove → explain.

## 4. Comedy mechanics
| film | s | % | joke | type |
|---|---|---|---|---|
| MIRROR | 0–2 | 0 | life savings = a pink piggy bank and a hammer | literal picture |
| | 9.6 | 15 | "because he has a mirror" | false reason; surprise on the last word |
| | 21.8 | 34 | they bet on whether he will bet | the crowd's habit turned on itself |
| | 25.8 | 40 | "Maybe try wiping it." | mocker's helpful advice |
| | 27–31 | 42 | the jockey waves to his mom (a sign says THAT'S MY BOY) | exaggeration, success side |
| | 31.2–34.5 | 49 | practically in the parking lot (sign: PARKING 10¢) | exaggeration, failure side: a pair |
| | 38.6 | 60 | the clerk weeps into a banknote, "almost feels bad" | understatement against the picture |
| | 41.2–45.1 | 64 | lost to the milk cart … it was pulling the milk cart | **topper**: same insult, one step worse |
| | 61–64 | 97 | nobody's laughing anymore | callback |
| JAR | 4.6 | 7 | a solemn warning ends in "run." | one-word drop |
| | 16.4 | 25 | biggest army in the world / run from a jar | big thing against small thing + callback to "run" |
| | 20.4 | 31 | not even a ripple in the wine | understatement |
| | 24.2 | 37 | the world's most expensive toy; "jar and all" | nickname + tag |
| | 40.4 | 62 | "Did your frogs get hungry again?" | mocker explains the alarm with nonsense |
| | 43.4 | 67 | they "laughed him" up the hill | verb joke |
| RAIL | 16.8 | 26 | his face goes purple, steam | colour, literal picture |
| | 28.6 | 44 | silent trains / clickety-clack | sound contrast |
| | 31.2 | 48 | the clickety-clack line | nickname |
| | 45.6 | 70 | "even your gaps know you were wrong" | **misread proof** |

**The four machines**
1. **Mocking chorus, three waves.** MIRROR 5.0–12.2 / 34–42 / 60–70 %. JAR 8–11 / 34–45 / 62–70.5 %. RAIL 21–30 / 48–55 / 67.5–73 %. Wave 1 is a crowd sound. Wave 2 is a nickname or public loss. Wave 3 is one named-by-job person (clerk, guard, boss) with a spoken line, and it comes *after* the proof is already visible.
2. **Understatement.** The narrator never raises his voice. The worst event of JAR gets 10 plain words.
3. **Escalation.** Always a pair or a triple: ahead/behind, milk cart/pulling it, one/another/all eight, coin/paper. The second item must be *worse in the same direction*.
4. **Callback.** The last sentence takes the crowd's verb or the hook's order and turns it round.

**Hidden plants, MIRROR.** The board already reads "9 MILK RUN 100-1" at 4.6 s. A milk bottle stands on the clerk's counter at 38.2 s. The milk-cart line comes at 43 s, and the cart is painted MILK RUN DAIRY. The odds read 100-1 at 36.6 s and 1000-1 by 51.6 s. A good joke is on screen twice before it is spoken.

**Density.** Until 70 % of the film there is one joke about every 6 s (MIRROR), 9 s (JAR) and 12 s (RAIL). After that, none until the last sentence. Longest gap between two jokes before 70 %: 12 s in MIRROR (9.6 → 21.8), 16 s in JAR (24.2 → 40.4, where he is lonely).

## 5. Hook anatomy
**Sentence 1:** `He/They` + `past-tense physical verb` (always word 2: *bet, put, sawed*) + `object` + `one odd detail` (superlative, number or condition). 12 / 19 / 9 words. The surprising part comes in the last third. Zero reasons, names, years.

**Sentence 2**, three measured kinds:
- **2a Laugh + contradiction** (MIRROR, 18 words): the crowd mocks him *because* of a fact that does not fit sentence 1.
- **2b Pure laugh** (JAR, 6 words): use it when sentence 1 is long or already contains speech.
- **2c "You see," + rivals + impossible place** (RAIL, 20 words): use it when the act is self-explaining and the stakes are not.

By 7.8 s the viewer has the act, somebody's doubt or a race, and one unanswered question.

### Twelve original examples
All pass rules R06–R08. Only 5 and 10 were searched. **The others are from general knowledge and need two sources each before production.** None is on the older skills' "already made" lists; still check that no same-style channel has used them.

| # | formula | sentence 1 (words) | sentence 2 | fact status |
|---|---|---|---|---|
| 1 | E | He put armed guards around a field of potatoes and told them to take every bribe. (16) | The whole city is laughing, because in France, potatoes are pig food. | Parmentier, Paris, 1780s. The guarded field is well known; the bribe order is partly legend |
| 2 | A2 | They dug the dirt out from under a leaning tower, one bucket at a time. (15) | You see, everyone who ever tried to fix it only made it lean more. | Pisa, soil extraction around 1999–2001; the buckets are ours (it was drilled) |
| 3 | E | He counted the bullet holes in every bomber and told the army to armor the clean spots. (17) | And the generals look at him like he's holding the plane upside down. | Abraham Wald, 1943; the meeting is dramatized |
| 4 | F | He ran at the high jump and threw himself over it backwards. (12) | The papers say he looks like a fish flopping into a boat. | Dick Fosbury, 1960s; check the newspaper wording |
| 5 | A2 | They lifted a whole city hotel on five thousand jacks while the guests ate breakfast. (15) | You see, the street outside is about to be six feet higher. | Tremont House, Chicago, 1861. Searched: ~5,000 screws and ~6 ft are reported, guests stayed inside. Breakfast is ours |
| 6 | F | He poured himself a glass of live germs and drank the whole thing. (13) | You see, every doctor alive knows that nothing can live in a stomach. | Barry Marshall, 1984 |
| 7 | E | He served pickled cabbage to his officers and told the crew they didn't have to eat it. (17) | And the whole crew is laughing, because it smells like a wet boot. | Captain Cook, 1769 voyage; the smell joke is ours |
| 8 | A2 | They clipped a tiny firebomb to a sleeping bat and put it in the fridge. (15) | You see, the army has ordered a million more. | US bat bomb, 1943; bats were cooled to keep them asleep; check the number |
| 9 | A2 | They put a whole church on wheels and drove it down the main street. (14) | You see, the ground under the old town is being eaten. | Kiruna, Sweden, August 2025 (iron mine) |
| 10 | F | He carried a canary into a mine full of gas and gave it its own oxygen tank. (17) | The miners can't stop laughing, because nobody ever gave them one. | Haldane-type cage. Searched: the Science Museum Group holds one with an oxygen tank on top. The laughing is ours |
| 11 | A2 | They stopped every car in Sweden at five in the morning and told everyone to switch sides. (17) | You see, eight out of ten people had voted no. | Dagen H, 3 Sept 1967; the vote was in 1955 |
| 12 | E | They parked a rubber tank in a farmer's field and left the tracks showing. (14) | And two men on bicycles just watched four soldiers pick one up. | Ghost Army, 1944; the bicycle story is a veteran's anecdote |

**Hook test:** cover the picture. If a listener can say *who did what to which object* and then asks "why?", it works.

## 6. Ending anatomy
| | MIRROR | JAR | RAIL † |
|---|---|---|---|
| last words | "nobody's laughing anymore" | "right underneath them" | "right as a train rolls onto it" (as quoted in the ricks-story-style skill; not on our recording) |
| what the crowd was proud of | its laugh (from 4.2 s) | its size: army, palace (13.4 s) | its smooth, quiet trains (21.6 s) |
| how the last word turns it | the same laugh, negated | the same people, now on the wrong spot | the same train, now on the wrong track |
| first scene again | same room, same wide framing at 4.6 and 58–64 s; the empty WINNER slot fills with N-I-N-E | answers "run" (4.6 s): from what, and why | the perfect rail against the sawed rail |
| run-up before the key word | 19 of 21 words | 13 of 15 | ? |
| film ends after the last word starts | 0.8 s | 0.3 s | – |

**How to choose the last word**
1. Write down what the crowd enjoys or shows off in the first 35 %.
2. Turn it: *gone*, *now on the wrong side*, or *it was theirs all along*.
3. Make that the last content word: a short concrete noun or the crowd's own verb. At most one small word may follow ("anymore", "them").
4. Put time and cause in front of it ("So while …", "by the time …").
5. Reuse at least two content words from the opening. Return to the opening's framing.
6. Stop. No moral, no summary, no question.

**Six original examples** (stories from §5; same fact status)
| story | first scene | last sentence (words) | last word turns |
|---|---|---|---|
| potatoes | guards around a worthless field | So by spring, all of Paris is growing stolen potatoes, and the only empty field is the one with the guards. (21) | guards: protecting nothing |
| leaning tower | digging under a tower that is falling | After eight hundred years of people trying to hold it up, the thing that saved it was a hole. (19) | hole: the danger is the cure |
| high jump | the only man going backwards | Today every jumper on Earth goes over backwards, and the only one anybody laughs at is the one facing forwards. (20) | forwards: now the odd one |
| bombers | armor the clean spots | So the bombers full of holes were the lucky ones, and the clean spots were where the missing planes got hit. (21) | hit: a clean spot is a wound |
| canary | a bird with its own oxygen | The bird drops, the miners run, and by the time they reach daylight, the only one breathing easy is the canary. (21) | canary: the victim is the best off |
| bats | the army clips a bomb to a bat | So the bats flew to the nearest roof and burned it to the ground, and it belonged to the army. (20) | army: hit by its own idea |

## 7. The linter
`python3 scripts/lint_script.py script.txt` (add `--selftest` to re-run the references). One sentence per line: `BEAT | N or D | text`. Exit code 1 when a hard rule fails. A repeated line keeps its beat name wherever it stands.

Values are MIRROR / JAR / RAIL. "n/a" = needs the missing end of RAIL.

| id | kind | test | pass range | measured | error message |
|---|---|---|---|---|---|
| R01 | hard | total words | 210–250 | 243 / 235 / 218 | Total words out of range |
| R02 | hard | sentences, mean length | 16–24, 9–15 | 17, 14.3 / 22, 10.7 / 16 heard, 9.8 | Merge crumbs or split a long one |
| R03 | hard | longest sentence | ≤ 30 | 29 / 21 / 20 | Cannot be read in one breath |
| R04 | hard | sentences ≤ 5 words, ≥ 18 words | ≥ 2, ≥ 1 | 2, 6 / 4, 4 / 3, 1 | Flat rhythm |
| R05 | hard | long sentences (≥ 18) in a row | ≤ 2 | 2 / 2 / 1 | Put a short one between |
| R06 | hard | hook length, first word | 8–20, He/She/They | 12 / 19 / 9, He | One person doing one physical act |
| R07 | hard | hook word 2 | past-tense action verb | bet / put / sawed | Verb must come second |
| R08 | hard | reason words in hook | 0 | 0 / 0 / 0 | Hook gives the reason away |
| R09 | soft | odd detail in hook | number, superlative, "own", "if" | slowest / if / 39 | Nothing to remember |
| R10 | hard | names, years | ≤ 2, 0 | 0, 0 in all | History-lesson smell |
| R11 | hard | first CHORUS or JAB starts | ≤ 25 % of words | 4.9 / 8.1 / 20.6 | Nobody doubts him early enough |
| R12 | hard | spoken lines, share, longest | 2–5, 3–14 %, ≤ 17 words | 4, 12.8, 17 / 2, 4.7, 6 / 2, 5.5, 8 | Dialogue missing, too much, or a speech |
| R13 | hard | said / says / asked / replied | 0 | 0 / 0 / 0 | Start the line with the insult |
| R14 | hard | sentences starting "You see," | exactly 1, at 2–13 % or 68–80 % | 72.0 / 10.6 / 4.1 | Opens the world or the mechanism, once |
| R15 | hard | TURN starts with "Then", 5–15 words | at 48–58 % | 55.1, 14 w / 51.1, 8 w / 53.7, 7 w | Turn missing or off centre |
| R16 | hard | end of last JAB2 | 68–76 % | 72.0 / 71.1 / 72.0 | The last laugh must end just before the truth |
| R17 | hard | MECH start, share, sentences | 68–85 %, ≤ 25 %, ≤ 5 | 72.0, 19.3, 3 / 75.3, 18.3, 4 / n/a (by time † 83 %) | Too early, too long or missing |
| R18 | hard | last sentence | 12–22 words | 21 / 15 / n/a | Must be a run-up to its last word |
| R19 | hard | content words of the last sentence used in the first 35 % | ≥ 2 | laugh, room / biggest, eight, ever / n/a | Ending does not call back |
| R20 | hard | calls to action; final mark | 0; full stop | 0 / 0 / n/a | Stop on the image |
| R21 | hard | grade; 1-syllable; 3+ syllables | ≤ 6; ≥ 65 %; ≤ 9 % | 4.8, 76, 1.6 / 3.7, 77, 4.7 / 4.9, 68, 8.5 | Too bookish |
| R22 | hard | lecture words; hype words | 0; 0 | 0, 0 in all | Show the thing instead |
| R23 | hard | is/has verbs vs was/had verbs in narration between hook and mechanism | one side = 0 | 11–0 / 0–4 / 7–0 | Tense drifts |
| R24 | soft | sentences opening with a link word | 40–65 % | 47 / 50 / 53 | List of facts, or nursery rhyme |
| R25 | soft | most repeated noun | ≥ 4 | horse 5 / ball 6 / gap 5 | No hero object |
| R26 | hard | questions; by the narrator | ≤ 2; 0 | 1, 0 / 1, 0 / 0, 0 | Give the question to a mocker |

**Result:** MIRROR and JAR pass all 23 hard and 3 soft rules. RAIL passes 19 hard and all 3 soft rules; R17–R20 need its missing end and are not tested.

**Does it catch bad scripts?** I broke MIRROR in 13 ways (reason in the hook, mechanism moved to the front, no turn, call to action, tense drift, lecture line, speech tag, flat ending, no dialogue, narrator question, run-on, half length, "In 1920 a gambler named …"). All 13 were caught by the intended rule.

**What it cannot see:** whether the facts are true, whether a joke is funny, whether the mocker misreads the *right* proof, whether frame 0 can be drawn, and whether the beat labels are honest. With three films behind each range, treat the numbers as house style, not as proof of what performs.

**If the user's advisor rule stays** (hero name + closing question): R10 already allows it. R18, R19, R20 and R26 must then be applied to the sentence *before* the question.

## 8. Worked example — "The Bridge That Fired Its Own Legs"
Formula F ending (prove → explain) with a hidden-information hook. 227 words, 23 sentences, ≈ 65 s at 3.5 w/s. Passes all 26 rules (grade 2.3, simpler than the references; turn 51.5 %, last mockery ends 72.2 %, mechanism 77.5–93.8 %).

| beat | est. s | line |
|---|---|---|
| HOOK | 0–3.7 | He crept under his own bridge at midnight and hammered the supports loose. |
| CHORUS 1 | 3.7–7.1 | And the next morning, he tells his bosses it's never been safer. |
| WORLD | 7.1–17.1 | You see, he's just built the flattest brick arch in the world, so flat you could play pool on it. And every expert in England swears the first train will end up in the river. |
| JAB 1 | 17.1–19.1 | *That's not a bridge. That's a shelf.* |
| LOW | 19.1–22.9 | So his bosses make him leave the wooden frame underneath, just in case. |
| COUNT + CHORUS 2 | 22.9–28.6 | The first train crosses, and not one brick moves. And his bosses go down and pat the wood. *Good wood.* |
| LOW | 28.6–33.4 | By fall, the wood has its own brass plaque, and he still has to buy a ticket. |
| **TURN** | 33.4–37.4 | Then one night, a storm hits the river, and the wood starts to go. |
| COUNT | 37.4–42.6 | By midnight, one beam. By two, half the frame. By breakfast, all of it is floating to London. |
| JAB 2 | 42.6–46.9 | His bosses come running in their nightshirts. *Stop the train! Your bridge has no legs!* |
| BLOW | 46.9–50.3 | But the train is already on it, and not one brick moves. |
| MECH | 50.3–60.9 | That night with the hammer, he'd dropped the frame just low enough to touch nothing. A flat arch pushes sideways, into the banks, like books squeezed between two hands. So every train just packs the bricks tighter. |
| CLOSE | 60.9–64.9 | And all that time, the only thing those supports held up was his bosses. |

Why it works:
- Sentence 2 contradicts sentence 1.
- Three mocking waves (5.7 %, 39 %, 66 %). In wave 2 the crowd thanks the wrong thing, so the *proof itself* is misread.
- "Not one brick moves" is said twice: first the wood gets the credit, then the bricks do.
- "Supports" and "bosses" open the film and close it.
- Plants for the picture: a gap one finger wide between wood and brick, visible from the hook on but never mentioned; the brass plaque floats past at "floating to London".

### Facts (Maidenhead Railway Bridge, River Thames, I. K. Brunel, completed 1838, opened 1 July 1839)
I ran 4 searches. Page fetches of Wikipedia and Project Gutenberg were blocked by this session's network, so this rests on search summaries, not on the pages themselves.

| claim | support |
|---|---|
| widest and flattest brick arches in the world when built; 128 ft span, 24 ft rise | Wikipedia; Historic England |
| critics said the arches would fall | search summaries; blog "The Sounding Arch" |
| the railway's board ordered the wooden frame left in place; Brunel lowered it slightly so that it only *looked* useful | Wikipedia, citing the historian MacDermot, as an account; Network Rail's history also says he had it lowered. **Reported story, not a documented order** |
| the frame was destroyed and the bridge stood | all agree. **Storm** (Wikipedia, 1839; the 1870 *Life of Brunel* as quoted on thames.me.uk) or **flood** (another account) |
| still carries trains | general knowledge, not searched |

**Dramatized:** the midnight hammering by himself; telling the bosses it is "safer"; all spoken lines; patting the wood; the plaque and the ticket; the hour-by-hour loss of the frame; nightshirts; a train arriving at that moment; one arch instead of two; "every expert"; "play pool on it".

**Left out, and worth saying in the reply to the user:** an early easing of the frame by the contractor let the eastern arch sag (5 in according to the Historic England summary). It was repaired before the story starts. The critics had a reason.

**Before production:** read the MacDermot passage or Network Rail's page for the "lowered" claim, and decide on storm or flood.

Sources:
- [Wikipedia, Maidenhead Railway Bridge](https://en.wikipedia.org/wiki/Maidenhead_Railway_Bridge)
- [Network Rail, history of the Maidenhead Bridge](https://www.networkrail.co.uk/who-we-are/our-history/iconic-infrastructure/the-history-of-the-maidenhead-bridge/)
- [Historic England, list entry 1125021](https://historicengland.org.uk/listing/the-list/list-entry/1125021)
- [thames.me.uk](https://thames.me.uk/s00710.htm)
- [The Sounding Arch](https://mikehigginbottominterestingtimes.co.uk/2025/02/06/the-sounding-arch)
- [Raising of Chicago](https://en.wikipedia.org/wiki/Raising_of_Chicago) and [Tremont House](https://en.wikipedia.org/wiki/Tremont_House_(Chicago)) (hook 5)
- [Science Museum Group, cage for reviving canary](https://collection.sciencemuseumgroup.org.uk/objects/co8412250) (hook 10)
