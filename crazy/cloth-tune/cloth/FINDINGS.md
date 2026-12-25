# Is it cloth? No sign of it. (2026-12-24)

**Attacked afterwards and corrected: read [the corrected summary](../../FINDINGS.md) first.**
**Stacked line under line, the signs do not repeat straight down or on a slant more than they do after sliding the lines sideways or swapping nearby lines.** [Rules](PROTOCOL.md), [code](cloth.py), [scores](voynich.txt).

| | ZL, p | IT, p |
|---|---:|---:|
| Scribe 1 | 0.90 | 0.71 |
| Scribe 2 | 0.99 | 0.34 |
| Scribe 3 | 0.61 | 0.48 |
| Scribes 2+3 | 0.995 | 0.90 |

The mark was 0.002. By the rule written beforehand (all above 0.05) the idea dies in the form tested. ZL and IT read the same pages and are not two confirmations. The best place in the grid differs from run to run, as luck does.

**Would it have been seen?** Yes, for direct copying. In fakes with 2% of the signs copied from a fixed place above, straight or slanted, all 8 were found at the right place, and all 8 at 5%. At 1%, 3 of 8. If the place wobbled by one step, 5% copied was still found (scribe 1 size only). A repeating tile of 5 rows by 11 threads needed 20% of the signs; 10% was missed.

**False alarms.** None in 24 Voynich-like fakes (lowest p 0.31), and none at 0.002 in 15 other texts. German prose gave 0.005, the only one under 0.05 there. ([fakes](practice_fakes.txt), [texts](practice_texts.txt), [plants](practice_plants.txt))

**Limits.** Places are counted in signs or words from the left edge, not measured in ink. The grid covers 1 to 6 lines down and 8 signs sideways, whole slants only. It leaves out paragraph top lines, first and last words, and text after a drawing. A pattern with a longer repeat, or one woven from another way of cutting the signs, could be missed. The practice run stopped without an error message before the tile and wobble plants at scribe 2+3 size, so those were tried only at scribe 1 size. `latin_egerton` and `latin_clean` are the same text, so there are 14 different texts, not 15.
