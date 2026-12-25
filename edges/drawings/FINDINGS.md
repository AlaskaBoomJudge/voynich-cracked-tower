# Does the joining habit carry on across a drawing?

**Undecided by the rule fixed in advance, but it leans against anything that simply carries on.**
In scribe 1's pages a bit under half of the ordinary tie between neighbouring words is left across a drawing (ZL 0.46, IT 0.58 on a scale where 0 = gone, 1 = as at a normal space).
The uncertainty by whole sheets is too wide for a verdict (ZL 0.16 to 1.64). Taking an added y-, o-, qo-, d-, s- off the word after the drawing did not bring the old tie back.

"Tie" = how well the last sign of one word fits the first sign of the next. Rules: [PROTOCOL.md](PROTOCOL.md).

## Practice
- **The first version failed.** A fixed text whose stops happened to fall at handy places looked like a fading tie. I used the one allowed amendment: ordinary spaces are now matched
  to drawings on place in line and on the look of both word edges, and the main score is the larger of two shares (words as written; front signs taken off).
- **Scribe 1 then passed, only just:** the planted pen habit crossed the 0.5 line in 10 of 200 runs, exactly the limit. Planted "carries on" accounts were above 0.5 in at least 95% of runs, in practice nearly all.
- **Scribes 2+3 failed** (10% false alarms with 183 drawings). The main score is blind for them. Scribe 3 alone has 23 drawings: nothing can be said.
- Latin and Castilian verse and prose, a two-disguise cipher and the join-only look-alikes, poured straight on over the drawings, keep a share of about 1.0. So a fixed text would show, if its own tie is as strong as theirs.
  It would not show for Platearius' prose, the Naibbe cipher or the self-copying texts: their own tie is too weak to follow over 517 drawings.

## Scribe 1 (ZL 517 drawings on 27 sheets; IT 544, the same pages read again)
| | ZL | IT |
|---|---:|---:|
| Main score (95% range by sheet) | **0.46** (0.16 to 1.64) | 0.58 (0.20 to 6.65) |
| Words as written | 0.46 (0.11 to 0.85) | 0.58 (0.18 to 1.06) |
| Front signs taken off | 0.44 (-0.16 to 1.64) | 0.00 (-6.13 to 6.65) |
| Line ends, words as written | 0.12 (-0.05 to 0.30) | 0.33 (0.08 to 0.62) |

With front signs off there is almost no tie left to follow even at matched ordinary spaces (0.059 bits ZL, 0.021 IT), which is why that row is so loose.

Where do the planted accounts land? (Afterthought, computed after seeing 0.46; ZL, 200 runs each)
| Account | runs at or below 0.46 |
|---|---:|
| Straight on, real Voynich words | 0 |
| Straight on, stops at handy places | 0 |
| Chained table carries on, edges repainted | 0 |
| Forgets at half of the drawings | 20 |
| Pen habit, forgets at every drawing | 187 |

So the "carries on" accounts miss the observed value every time in ZL. But full forgetting misses too in one respect: for words as written it never reached 0.46.
What is seen lies between them. These plants vary less than real sheets do, so this is a lean, not the verdict. IT's 0.58 is on the other side of the line.

## Scribes 2 and 3 (description only)
Words as written: scribes 2+3 pooled 0.03 (-0.24 to 0.33) ZL, 0.10 (-0.13 to 0.44) IT; scribe 2 alone 0.11 and 0.23; scribe 3 alone unusable. In practice a text going straight on gave over 0.5 in 99-100% of runs here and
the pen habit in none, so a plain straight-on text does not fit. That reading was added after practice. The repainted-edges account cannot be tested here.
**Loose end:** scribe 2's words do have some link across drawings, just not the ordinary one (shuffled words as linked in 1.0% of tries ZL, 2.0% IT; 7-8% without paragraph top lines).
It rests on a handful of cases (-n then ch-, -m then o-, -y then d-). Found by looking; could be luck.

## Are they line ends and line starts?
**They are a kind of their own.** (Later lines only, place in line matched. Tool checked on planted mixtures.) The best mix of mid-line and line-edge words is about 60% line-end for the word before
and 39% line-start for the word after (scribe 1; scribe 2: 55% and 30%), but no mix fits: misfit is 8.7 and 6.6 times chance for scribe 1 (planted mixtures reached at most 3.5 and 1.7), 4.0 and 2.7 for scribe 2. IT agrees.
| Scribe 1, ZL, % of words | at drawing | mid-line, same place | line edge |
|---|---:|---:|---:|
| Before: y added after r/l/s | 7 | 0 | 5 |
| Before: ends m or g | 2 | 2 | 15 |
| Before: ends d or s | 17 | 7 | 10 |
| After: bare k, t, p, f | 0 | 8 | 7 |
| After: qo + k, t, p, f | 1 | 6 | 13 |
| After: y + k, t, p, f | 11 | 2 | 6 |
| After: d + ch/sh | 6 | 1 | 7 |

So the word before shares the added y with line ends but not their -m; the word after shares d- before ch/sh with line starts but avoids their qo- and bare tall signs. (Most of these counts were known in the project; the mixture test is new.)

## Width (scribe 1, ZL, words as written, tie in bits; not matched on word looks)
Under half a word wide: 0.28 +- 0.11 (60 drawings), like ordinary spaces (0.13 to 0.33). Half to one word: 0.03 +- 0.04 (169). One to two: 0.07 +- 0.04 (121). Wider: 0.03 +- 0.07 (55).
What survives seems to sit in the narrowest gaps, as a habit that needs the last sign close by would predict. Only 60 cases, read after the fact. Words of three or more signs only: share 0.17.

## What this does and does not say
- It leans against a chained table, a memory device or a fixed text running on across drawings unchanged or with only a sign added in front, for scribe 1.
- It does **not** prove a pen or eye habit, and does **not** rule out a device that restarts at every gap, a text whose stops coincide with the drawings, or a first word replaced outright. Nothing here can tell those from a pen habit.
- It says nothing about whether the text has meaning. A meaningful text whose writer adjusts word edges by eye fits as well.
- The planted devices are my own simple versions. Practice used the ZL layout only. The data were already well studied here, including the raw drop at drawings, so this is not a fresh test.

## Files
base.py, base2.py (reader, score) · practice.py (first version, failed: practice_first_*.txt) · practice2.py (practice_1.txt, practice_23.txt, pen_exact.txt) · texts.py/.txt · voynich.py/.txt (the one run, with checks) · kinds.py (kinds_practice.txt, kinds_voynich.txt) · afterthoughts: where.py/.txt, look23.py/.txt
