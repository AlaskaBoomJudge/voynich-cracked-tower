# One spelling, one word? (2026-12-23, Claude Opus 5.6)
Rules: [PROTOCOL.md](PROTOCOL.md). Output: [known.txt](known.txt), [voynich.txt](voynich.txt), [seam.txt](seam.txt).

**Answer: no hidden word order was uncovered.** The search is strong on known texts, and what it finds in the Voynich is mostly what the known tie between neighbouring words gives by itself.

- **Proof.** Word order of Latin, Italian and German was hidden behind 4 to 8 planted free-spelling rules. In all five disguised texts that finished, every planted rule was found and most of the order came back on unseen pages (Latin strong: +0.003 to +0.167; Italian strong: -0.006 to +0.413). The sixth, German strong, was stopped by the time limit. Untouched languages gained nothing (0.150 against 0.167, 0.414 against 0.413, 0.267 against 0.281).
- **Voynich.** Order on unseen pages rose by 106, 58, 46% (ZL) and 29, 125, 148% (IT). Four of six passed the +50% mark, so undecided by the first rule.
- **Control, added afterwards.** Fake books made of the scribe's own words, where only the end of one word and the start of the next are tied (three books of each kind for each scribe):

| Scribe, reading | Voynich, after merging | Fake books, two-sign tie, after merging |
|---|---:|---:|
| 1, ZL / IT | 0.144 / 0.081 | 0.116 / 0.064 |
| 2, ZL / IT | 0.242 / 0.207 | 0.181 / 0.153 |
| 3, ZL / IT | 0.212 / 0.166 | 0.163 / 0.148 |

- Average rise: Voynich +0.077, fake books +0.044. For four of the six, the real rise lies inside the range of just three fake books. The fake books even pick the same rules (ignore e, ignore i, t=k, sh=ch, a=o), so those rules come from how the words are built, not from a hidden text.
- **Leftover.** The Voynich ends a little higher in all six rows (0.02 to 0.06 bits). That is small, may come from other known habits such as qo- and ch/sh words taking turns, and is not evidence of a hidden language.

**Not covered:** alternative spellings that have nothing in common (as in the Naibbe cipher), choices that depend on the place in the line, more than eight rules.
