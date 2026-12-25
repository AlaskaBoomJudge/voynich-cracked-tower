# Assumptions under attack
Started 2026-12-23. The user's idea: if this is a real code, one early and basic mistake, near the start of public study, may have led most later work astray. **Order of attack (user's rule): likeliest to be false first, and among equals the oldest first.** Each gets a test it could fail, tried first on texts where the truth is known.

Dates were checked by four research agents on 2026-12-23. The doubt column is judgement. **Reach matters as much as doubt:** respelling words consistently cannot change word order, so a wrong alphabet (1) cannot explain the weak order. Free spellings (1b) and fillers placed by rule (2) can.

| Order | Assumption | Entered | Doubt | Test | State |
|---|---|---|---|---|---|
| 1b | One spelling, one word: two spellings are two words, and a sign always means the same | before July 1921 (cipher experts reported by Manly) | medium, **widest reach** | Search for spelling differences that can be merged and bring order back. Proven on Latin with free spellings ([spellings/](spellings/FINDINGS.md)) | **survived** for spellings that differ by a few general rules. Unrelated alternative spellings: joining words that keep the same company brings no meanings out of the Voynich, though it works on misspelled Spanish ([guides/MATCH_FINDINGS.md](guides/MATCH_FINDINGS.md), 14); weak evidence, since the guides were Bibles |
| 1 | Each sign that looks separate is one letter | before July 1921; Friedman's list May 1944; EVA 1990s | high, small reach | Find units from pen strokes, proven on Latin written stroke by stroke. Recount main results in six alphabets | running |
| 2 | Every sign carries meaning, no fillers | from the start | medium, was high | Drop one kind of sign at a time. Proven on Latin with fillers added | **survived** for one filler sign dropped in at random (below). Filler words placed by a listed rule: **cleared only for a text with one spelling per word**; the test is blind if a cipher hides word order ([fillers/](fillers/FINDINGS.md)) |
| 3 | The text is about the pictures beside it | 1639 (Barschius); before July 1921 | high | Same subject, different scribe: do plant pages share anything | to do. Herbal pages have almost no words of their own |
| 4 | It is a cipher, so there is a message | 1912 | medium | Not testable directly. Falls or stands with the others | - |
| 5 | Spaces separate words | from the start | low, was medium | Does order cross the spaces; what happens to Latin with wrong spaces | **survived** (below). |
| 6 | The same sign means the same thing everywhere | from the start | medium | Compare a sign's company by place in word and line | to do |
| 7 | The scribes understood what they wrote | from the start | medium | Slips, corrections, copying errors | to do |
| 8 | One system for the whole book | from the start; questioned by Currier in 1976 | medium | Learn rules on one scribe, test on another; units per scribe | mostly holds, habits differ |
| 8b | The text can be attacked as a whole, all pages pooled (user, 2026-12-24) | from the start; questioned by Currier in 1976 | high for word-level attacks, low for rules inside words | Same neighbour attack on one even stretch and on an equal-sized mix of pages; practise on hidden books of that length | running ([stretches/](stretches/)). Page jumps follow the A/B style more than the pictures ([pixels/FINDINGS.md](pixels/FINDINGS.md), not attacked) |
| 9 | Lines are read left to right, top to bottom | from the start | low | Other reading orders, proven on Latin in scrambled order | writing direction looks safe |

**Modern ones (2000 and later)**

| Order | Assumption | Doubt | Test |
|---|---|---|---|
| M1 | Language-like statistics (Zipf's law, word clusters) show that there is a language | high | Rule-made texts give the same curves; recount them |
| M2 | Low letter predictability figures rule out simple ciphers | medium | Depends on assumption 1; recount under other alphabets |
| M3 | The parchment date is the writing date | low | Script and drawings point to the same century; nothing to test here |
| M4 | The transcriptions are right | low | Compare two independent readings: **survived**, 1.6% of signs differ |
| M5 | Five scribes, as identified in 2020 | low to medium | Our own sign shapes and habits, by scribe |

**Already fallen:** one author (several scribes); Roger Bacon, 13th century (parchment is early 15th century); a line is only layout (line edges have their own habits).

**Contested, not fallen:** the pages' present order. Layfield and Davis (2026) argue strongly against it but cannot confirm another.

**The Cracked Tower hypothesis** (named 2026-12-24 at the user's request; earlier notes call it the "John Manly hypnosis") is the idea that early, unexamined assumptions put everyone on the wrong track. It fits twice: Manly warned in 1931 that the attack "has proceeded on false assumptions", and still took the cipher itself for granted.

**What the history says.** No single early mistake was found that explains everything. Every assumption here was in place by the 1940s, most by 1921. Several were doubted at the time: Manly wrote of fillers in 1920 and of misleading pictures in 1921, and in 1931 that the attack had gone ahead on false assumptions. Currier, Firth and Stolfi doubted the spaces between 1976 and 1997.

**Rule for all:** "everyone made an early mistake" can excuse any failure. So write down beforehand what result would clear an assumption.

## Results
**Spaces (assumption 5): survived for plain text and simple ciphers.** Order crossing each space, in bits saved on the next four signs:

| Text | Spaces right | Spaces at random | Spaces after syllables |
|---|---:|---:|---:|
| Latin (Pliny) | 0.43 | 1.54 | 2.45 |
| Italian | 1.09 | 1.93 | see spaces_known.txt |
| German | 0.62 | 1.60 | 2.85 |
| Same three in a cipher of two or three signs a letter | 0.21 to 0.49 | - | 1.44 to 2.02 |
| **Voynich, scribes 1, 2, 3 (ZL)** | **0.37, 0.55, 0.56** | | |
| **Voynich, scribes 1, 2, 3 (IT)** | **0.29, 0.52, 0.51** | | |

Counting *aiin*, *ain*, *air*, *ee*, *eee* and *qo* as one letter each hardly changes this (0.27 to 0.53).

Wrong spaces let more order through, not less. The Voynich sits with the correctly spaced texts. This corrects what Claude first told the user, that wrong spaces could explain the weak word order. Not excluded: a cipher that starts afresh at each space, or fillers put at word edges.
**Spaces are unusually predictable, recounted:** precision and recall about 0.9 from two signs either side (languages 0.80 to 0.86 and 0.64 to 0.74; Naibbe cipher 0.93 and 0.92; syllable spacing 0.94 to 0.99). So a space follows from the spelling more than in a language.
**Transcriptions (M4): survived.** ZL and IT differ in 1.6% of signs and 5.1% of spaces; 87% of words are read the same. The commonest disagreement is a against o. Scripts: [assumptions/](assumptions/).

**Filler signs (assumption 2): survived in its simplest form.** A filler hides order, so taking it out should raise the order that crosses the spaces. In Latin with a filler after 10% or 30% of letters, dropping the filler raised it by 83% and 280%, far more than dropping any real letter tried (at most 14%). In the Voynich no sign does this: the best is +15%, in one scribe and one reading only. The mark to pass was +50% in all three scribes and both readings. Output: [assumptions/more.txt](assumptions/more.txt).
**Side result:** some distinctions can be thrown away at almost no cost: how many *i*, how many *e*, and *t* against *k* with *sh* against *ch* (changes of -8% to +15%). They tell the reader next to nothing about the following word. That fits decoration or habit, but also a second message kept apart from the word order.

**Levels (the user's "wrong layer" idea):** no level tried looks like language in every respect. Sign groups come closest to syllables but there are too few kinds. See [levels/FINDINGS.md](levels/FINDINGS.md). Strokes smaller than a sign are dropped at the user's wish.

**Each sign is one letter (assumption 1):** partly fallen as a habit, not settled. Best working list has about 18 common letters, with rivals of about 14 and 25 to 30. The loop that turns k into t follows a rule set by the sign before it, so k and t are not one letter with a random loop. Results that depend on the alphabet need redoing (next-sign predictability, word length, vowel finding, letter matching); weak word order and look-alike neighbours do not. See [signs/FINDINGS.md](signs/FINDINGS.md).

**Parts of one letter (2026-12-23):** in real medieval writing the strokes inside a letter are spaced just like strokes of two neighbouring letters, and one letter can be drawn as two loose curves (a like cc). So splitting ee and aiin into several signs, as the usual alphabet does, is a choice and was never shown. See [signs/stiffness/FINDINGS.md](signs/stiffness/FINDINGS.md).

**ee and aiin (2026-12-23, corrected):** both undecided. A first claim that ii cannot be i twice was refuted: medieval scribes write ff more often than f. Lead: e and i are tripled about ten times as often as any common real letter. See [units/FINDINGS.md](units/FINDINGS.md).

**Unrelated spellings (2026-12-23):** they can hide word order as strongly as needed, but the search cannot find them even when planted. Open. See [spellings2/FINDINGS.md](spellings2/FINDINGS.md).

**Wrong alphabet (2026-12-23, attacked and corrected):** weak evidence only. Latin, Italian and German with split or lumped letters do not match the Voynich on all measures, but the gap is small (1.3 to 3 times) and other languages are untested. The earlier claim that its signs act like members of a few classes is withdrawn: it came from a wrong setting. See [alphabets/FINDINGS.md](alphabets/FINDINGS.md).

**One spelling, one word (1b), again (2026-12-24, attacked):** a wider search over spellings and word breaks finds no hidden order. Simple, regular loose spelling over a well-ordered text is unlikely. Near twins (chedy, cheedy) or several forms per word could still hide a text from every order test tried. See [recut/FINDINGS.md](recut/FINDINGS.md).

**Alphabet and word map (2026-12-24, attacked):** lumping 4 or 8 pairs of different signs, or splitting 3 common ones, still leaves a hidden book visible to the word map; only large, irregular splitting hides one. Nine merges of Voynich signs bring no groups out. Wrong spaces (20% or more) or many spellings are the bigger risk. See [joinfree/FINDINGS.md](joinfree/FINDINGS.md).
