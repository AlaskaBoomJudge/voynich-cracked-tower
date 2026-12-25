# Subject change or shifted recipe? (2026-12-24)
Rules fixed first: [PROTOCOL.md](PROTOCOL.md). Results: [practice.txt](practice.txt), [voynich.txt](voynich.txt), [after.txt](after.txt). Not attacked by anyone else yet.

**Answer.** Within one scribe and one style, the picture sections differ the way a shifted spelling recipe differs. No whole words special to a section were found beyond that. This weakens the idea that the sections show subject words, but does not kill it: a spelling shift can hide a subject.

**Method.** Guess from a single word which section it came from, on a sheet kept aside, using (a) only spelling traits (starts, ends, signs, pairs of signs, length) or (b) whole words as well. Main check: learn the recipe from the less common words only, then foretell which common words rise or fall. A shift that hits all words carries over. Subject words do not.

**Practice at Voynich sizes, new random draws** (scribe 1 layout / scribe 2 layout):

| Known answer | Label given |
|---|---|
| One subject | "nothing" 88 / 94% |
| Subject change only, real books, some renamed into Voynich words | "whole words" 64 / 77%, "both" 13 / 13%, "recipe" 2 / 2% |
| Made fakes and spelling rules, same subject | "recipe" 79 / 77%, "whole words" 1 / 1%, the rest mostly missed |
| Subject AND spelling change | "recipe" 75 / 78%, "both" 12 / 19%: **the subject is usually hidden** |
| Meaningless copying machine that keeps to its own earlier pages | "whole words" or "both" 100%: **such words would not prove meaning** |
| Same herbal, print v manuscript | "whole words" or "both" 20 of 20: word-by-word spelling also looks like subject. (A Turkish pair with small spelling differences: "nothing" 16 of 20) |

**Voynich** (gain in thousandths of a bit a word; p from dealing whole sheets anew)

| Comparison | all | whole words beyond recipe | carried to common words | label |
|---|---:|---:|---:|---|
| Scribe 1: plants v jars (9 quires, 3 sheets) | 87 | -14 (p .22) | 43 (p .020) | recipe |
| Scribe 2: plants v bathing (5, 5 sheets) | 136 | 1 (p .008) | 108 (p .008) | recipe |
| Control: scribe 1 plants, early v late quires | -14 | -16 | 6 (p .11) | nothing |
| Control: star list, first v last half | -69 | -20 | -40 | nothing |
| Control: later plants v jars | 47 | -16 | 36 (p .054) | nothing (just missed) |
| Control: plants, scribe 1 (A) v scribe 2 (B) | 216 | 1 | 189 (p .005) | recipe, as expected |
| Bathing v star list (two scribes) | 99 | -3 | 66 (p .005) | recipe |

- The .008 beside a whole-word gain of 1 is not a subject sign: strong made recipe shifts do the same. In practice texts with a total gain like the Voynich's, pure subject changes gave whole-word gains of 15 to 74 (scribe 1 layout) and 46 to 106 (scribe 2 layout), middle 80%. None was as low as the Voynich's.
- What shifts: scribe 2's bathing pages have more words starting *qo* (256 v 97 per 1,000), fewer starting *a* (22 v 94). Scribe 1's jar pages have far more *e* and *eo*, and almost no *chy, thy, cthy* type endings. Common words move too (*ar* 27 v 3, *qol* 1 v 19).

**How big a subject could hide?** Words planted on top of the real sections: 12 raised and 12 lowered, each about 7 times commoner on one side, were never noticed. Even at 37 times, only 11 of 20 (scribe 1) and 12 of 20 (scribe 2). (Looked at after the result.)

**Limits**
- The scribe 1 result is shaky: three jar sheets. Without sheet S1 or S2 the carry-over is no longer clear. Scribe 2 holds without any one sheet and under four other settings.
- Scribe 2's plants and bathing pages lie in different quires. No same-picture control exists for that scribe, so picture and place cannot be separated.
- Not tested: jars or stars v other pictures by scribe 3 (too few sheets), the IT reading, a language where a new subject changes the grammar of most words.
- "Recipe" says how the words differ, not why. A new spelling habit, a new cipher setting or a nonsense generator would all do it.
