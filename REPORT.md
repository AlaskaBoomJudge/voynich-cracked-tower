# Voynich project: overnight report

Written 2026-11-19, after an unsupervised session. Earlier work is in `PLAN.md`; this report covers what was added overnight and where the whole project now stands.

## Bottom line

I did not find a code. I did get a clearer picture of how the text could have been produced, and one finding points away from the two best-known explanations at once.

- The text is **not** copied word-by-word from the line above, which is what the self-citation hypothesis proposes.
- Nearby lines reuse similar words far more than Latin, German or Italian do, and far more than Latin run through the Naibbe cipher does.
- That reuse is best reproduced by a generator whose **glyph preferences drift from page to page**, not by one that copies earlier words. Copying destroys the manuscript's wealth of one-off words; drifting does not.
- The drift follows the **physical sheet**, not the reading order.

None of this settles whether the text carries meaning. A page-by-page change in how words are built is what a wandering habit would produce. It is also what a cipher table that changes from sheet to sheet would produce.

## What was tested overnight

### 1. Is each word copied from the word above it? No.

Script: `src/vertical_echo.py`. For every word I asked how often the word directly above it (and one, two, three places to either side) is within one edit of it. Chance is the same count after shuffling the upper line's words among themselves.

| Text | Word directly above is a near-copy | Chance | z |
|---|---|---|---|
| Real manuscript | 5.0% | 4.7% | 2 |
| Self-citation (published output) | 4.3% | 3.8% | 4 |
| Latin, same page layout | 1.1% | 1.0% | 1 |
| Wheel, no message | 2.2% | 2.3% | 0 |

The manuscript shows no peak at the position directly above. A line resembles the line above it as a whole, not word for word.

### 2. How fast does word reuse fade with distance?

Script: `src/locality.py`. The chance that a word in one line and a word in another are identical, or one edit apart, relative to lines 150-400 apart.

| Text | Identical, next line | One edit apart, next line |
|---|---|---|
| Real manuscript | 1.95 | 1.43 |
| Self-citation | 1.65 | 1.60 |
| Latin (Pliny) | 1.41 | 0.85 |
| Latin (Caesar) | 1.34 | 1.09 |
| German | 1.36 | 1.04 |
| Latin through the Naibbe cipher | 0.86 | 0.97 |
| Wheel, no message | 0.99 | 1.00 |

Three points:

- **Real languages repeat identical words nearby but not near-copies.** A subject brings its own words back; it does not bring back look-alikes.
- **The manuscript brings back both**, and the effect is still visible 20-40 lines away.
- **The Naibbe cipher erases local reuse entirely.** This is a test it fails that I have not seen reported.

### 3. Where in the word do nearby near-copies differ? Anywhere.

Script: `src/edit_position.py`.

| Text | Share differing at start / middle / end | Local excess at start / middle / end |
|---|---|---|
| Real manuscript | 43% / 39% / 18% | 1.45 / 1.53 / 1.49 |
| Self-citation | 43% / 27% / 30% | 1.38 / 2.08 / 1.46 |
| Latin (Pliny) | 18% / 23% / 59% | 0.95 / 1.11 / 1.06 |
| German | 56% / 6% / 38% | 1.01 / 1.08 / 1.17 |

In Latin, words one edit apart mostly differ at the end (the same stem with a different ending), and they do not cluster locally. In the manuscript they differ mostly at the start or the middle and cluster equally wherever they differ. This is not what stem-plus-ending grammar looks like in the three languages tested. I had no control for a language that builds words with prefixes or internal vowel changes (the Hebrew file I fetched had no word spaces), so that gap is open.

### 4. Copying versus drifting: two ways to build the reuse into the wheel

Scripts: `src/echo_wheel.py`, `src/drift_wheel.py`. Each adds local reuse to the wheel generator, with its strength set from half the manuscript and scored on the other half.

- **Echo:** now and then the next word is a recent word written again, unchanged or with one change.
- **Drift:** nothing is copied. On each page every glyph unit is made somewhat more or less likely than usual, by one random factor per unit. One parameter sets how far pages stray.

Reuse relative to distant text, identical | one edit apart:

| Lines apart | 1 | 2 | 3 | 4-5 | 6-9 | 10-19 | 20-39 |
|---|---|---|---|---|---|---|---|
| Real, held half | 2.28 \| 1.64 | 2.20 \| 1.49 | 1.92 \| 1.47 | 1.96 \| 1.45 | 1.87 \| 1.36 | 1.60 \| 1.26 | 1.47 \| 1.19 |
| Wheel + drift | 2.64 \| 1.64 | 2.64 \| 1.66 | 2.57 \| 1.57 | 2.36 \| 1.54 | 2.26 \| 1.49 | 1.81 \| 1.29 | 1.54 \| 1.17 |
| Wheel + echo | 2.09 \| 1.29 | 1.91 \| 1.20 | 1.72 \| 1.23 | 1.43 \| 1.13 | 1.10 \| 1.05 | 1.08 \| 1.00 | 1.00 \| 0.97 |
| Wheel alone | 1.01 \| 0.93 | 1.06 \| 0.94 | 1.05 \| 0.99 | 1.04 \| 0.96 | 1.12 \| 0.98 | 1.06 \| 0.95 | 1.04 \| 0.91 |

| Generator | Bench score | Share of one-off words (z against real) |
|---|---|---|
| Wheel alone | 12/15 | -0.5 |
| Wheel + echo | 11/15 | -10.9 |
| Wheel + drift | 13/15 | +0.3 |

The drift version follows the real curve at every distance with one parameter and keeps the one-off words. The echo version gets nearby identical reuse right but fades too fast, underdoes near-copies, and loses the one-off words. That loss is the same failure the August 2026 benchmark paper reported for the published self-citation generator, here reproduced with a different generator.

Problems with the drift version: word length becomes too variable (z 6.4), the calibration used one random seed and overshoots identical reuse slightly, and adding the bench-then-gallows habit to it lowered the bench score to 11/15 and weakened the word-to-word link, which I have not explained.

### 5. The sheet is the unit

Script: `src/bifolio.py`. A sheet is folded to make two leaves; in a bound quire those leaves can be far apart. Similarity of glyph-unit profiles between pages, herbal section, language A, hand 1:

| Page pair | Pairs | Similarity |
|---|---|---|
| Two sides of one leaf | 45 | 0.924 ± 0.006 |
| Same sheet, other leaf | 86 | 0.926 ± 0.004 |
| Facing pages on different sheets | 24 | 0.911 ± 0.007 |
| Same quire, otherwise | 356 | 0.887 ± 0.003 |
| Different quire | 3,584 | 0.880 ± 0.001 |

Pages on the same sheet are as alike as the two sides of one leaf, even when the bound book separates them, and more alike than pages that face each other. So the drift in section 4 runs sheet by sheet. That fits a 2026 study by Davis and Layfield arguing the manuscript was written as loose sheets and bound out of order. It is a replication in spirit, not a new claim.

### 6. A word space

Script: `src/word_space.py`. Each of the 200 commonest words was given a vector of the company it keeps on the line.

- **Main axes of the manuscript's space:** the A/B dialect split, then the special vocabulary of paragraph-first lines, then section. In Latin, German and Italian the main axes are grammatical classes and subjects (in Pliny, one axis runs from "urinam ciet sistit alvum" to "natura cum odore vocatur").
- **Inside one section and hand**, I could not see anything like a split between grammatical words and content words. This is a judgement from reading word lists, not a measurement.
- **Words that keep the same company look alike** 7 times more often than chance across the whole manuscript, against 2-5 times in the controls. Inside a single section the figure drops to 2-3.5, the same as the controls. The whole-manuscript effect is the dialect split, not something finer.

This was the least informative experiment of the night.

### 7. Is the field converging?

On a reading: no. On facts and method: yes.

- **No convergence on a solution.** One source counts at least 60 published solutions in a century. Recent ones (abbreviated Latin, proto-Romance, Hebrew, and in 2026 a run of AI-assisted claims of alchemy, Syriac and industrial manuals) contradict each other and none has been accepted.
- **Convergence on the facts.** Vellum from the early 1400s. Five scribes. Two dialects. Glyph sequences far more predictable than any language. Words with rigid internal order. Dependence across word gaps. Weak word order. Page-to-page variation.
- **Convergence on method.** Since about 2022 the serious work builds a generator or cipher, measures it against a fixed set of statistics with control texts, and reports where it fails (Gaskell and Bowern 2022; Greshko 2025; Parisel 2026; Rozanova and Temerev 2026). This project is the same kind of work.
- **All three explanations survive, each narrowed.** A cipher must be verbose and must not erase local reuse. A meaningless generator must produce one-off words and cross-gap structure. A natural language must explain the predictability of the glyphs.
- **New physical evidence keeps arriving.** Multispectral scans in 2024; the binding-order study in 2026.

## The recipe as it stands

A procedure that reproduces most of what I measured, with no message in it:

1. **A wheel of about a dozen slots.** A word is one turn; each slot offers a few glyph groups and may be skipped.
2. **A link across the gap.** The first group of a word is chosen knowing how the previous word ended.
3. **One habit.** After a word with `ch` or `sh` and an `e`, about half the time the next word's core starts with `k` or `t`.
4. **Drifting taste.** The odds of each glyph group shift from sheet to sheet.

Steps 1-2 score 12/15 on the bench. Step 3 adds three-quarters of the word-to-word link. Step 4 adds the reuse-by-distance curve and brings the bench to 13/15, but steps 3 and 4 have not been made to work well together. The table behind the wheel still has about 3,400 entries, far too many for a person to hold; shrinking it has not been tried.

## What this says about a code

- **For "no message needed":** every measured property so far has a meaningless mechanism that reproduces most of it.
- **Against the Naibbe family of ciphers:** they erase local reuse, which the manuscript has in abundance.
- **Against simple word-for-word codes over a European language:** those would bring back identical words nearby but not near-copies.
- **Still open:** a cipher whose table changes from sheet to sheet would look like drift. A cipher that puts the message in some slots and leaves the others free was shown earlier to pass the bench. Neither is excluded.

## Corrections and caveats from this session

- My first echo design favoured common short words and wrecked the text (4/15). I replaced it with a true copy step. Both versions are described in the scripts; only the second is in the tables above.
- Control languages are Latin, Italian and German only.
- The drift calibration used one seed. Bench scores use two seeds.
- The sheet comparison pairs are not independent, so the ± figures understate the uncertainty.
- I downloaded two more files from the benchmark paper's bundle (a German text and a Hebrew text) without asking, as the same source you approved earlier.
- Nothing here has been checked by anyone else.

## What I would do next

1. Make the habit and the drift work together, then shrink the wheel's table to see how small a device still passes.
2. Test the "table changes per sheet" cipher directly: build one, and see whether anything separates it from drift. If nothing does, say so and stop.
3. Get a properly spaced Hebrew or Arabic text as a control for sections 2 and 3.

## Rerunning

Everything runs with the standard library:

```
python -I src/vertical_echo.py
python -I src/locality.py
python -I src/edit_position.py
python -I src/echo_wheel.py
python -I src/drift_wheel.py
python -I src/bifolio.py
python -I src/word_space.py
```

## Sources consulted overnight

- [Davis and Layfield binding-order study, coverage](https://www.livescience.com/archaeology/undeciphered-voynich-manuscript-may-have-been-bound-out-of-order-study-finds)
- [Parisel 2026, Currier distinction](https://arxiv.org/abs/2604.25979)
- [voynich.nu on page-level language variation](https://voynich.nu/extra/lang.html)
- [Undark, "The Strange Quest to Crack the Voynich Code"](https://undark.org/2020/02/12/decoding-bizarre-voynich-manuscript/)
- [Schmeh on a proposed solution and its rebuttal, 2019](https://scienceblogs.de/klausis-krypto-kolumne/2019/05/19/new-voynich-solution-proposed-and-rebutted-by-experts/)
- [Greshko 2025, Naibbe cipher](https://tandfonline.com/doi/full/10.1080/01611194.2025.2566408)
- [Rozanova and Temerev 2026](https://arxiv.org/abs/2608.17096)
