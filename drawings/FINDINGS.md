# Why does the spelling change beside a drawing, and does that leave room for a language?

2026-12-23, Claude Opus 5.6. Own parser ([common.py](common.py)), no code shared with the earlier studies. Exploratory: the features tested are the ones [earlier work](../neighbors/WRITING.md) had already picked out.

## 1. The words were changed at the drawing, not just chosen

[WRITING.md](../neighbors/WRITING.md) left this open. Suppose a scribe has a fixed text and only picks where to stop. Then words that suit a stop get moved next to the drawing, so the whole line holds no more of them than a plain line, and the rest of the line runs short. If words are altered or newly picked there, the whole line holds extra.

99 pages, 468 lines with a drawing and 744 without. Within-page comparison, paragraph openings and outer line edges left out. [Output](conserve.txt)

| Feature | Beside drawing | Elsewhere in those lines | Plain lines | Whole-line excess | Elsewhere | Elsewhere if the text were fixed |
|---|---:|---:|---:|---:|---:|---:|
| ends ly/ry/sy, among r/l/s ± y | 40/198 | 11/924 | 23/1,193 | **+9.6** [+2.3, +17.5], p 0.0015 | −1.6 [−5.5, +2.2] | −13.3 |
| starts d/s/y+ch/sh, among ch/sh | 38/141 | 28/787 | 40/1,065 | **+8.7** [+1.8, +16.3], p 0.022 | −0.7 [−6.0, +4.2] | −10.7 |

The first holds in all three transcriptions (p 0.0005 to 0.0015). The second is weaker (p 0.018 to 0.058). For `y`+tall, bare tall and `qo` the test cannot decide.

[Fake scribes](fake_scribes.txt) on the same pages: a scribe who chooses the spot gives an excess of −0.3 ± 2.9 and −0.4 ± 3.7, even with the whole line to choose from. One who respells gives +8.9 ± 3.5 and +7.9 ± 3.9.

**What this rules out:** a fixed string of signs copied unchanged, with only the break chosen. **What it does not:** a fixed *message* whose spelling adapts to position, or text made up on the spot.

## 2. After a drawing, most of the effect is a few removable prefixes

Undo four prefix edits and one ending edit everywhere (`dchey`→`chey`, `okal`/`ykal`/`qokal`→`kal`, `qol`→`ol`, `daiin`→`aiin`, `oly`→`ol`), then try to locate the hidden drawing. [Output](undo.txt)

| Evidence used | As written | All five undone | Guessing |
|---|---:|---:|---:|
| Word after the space | 31.1% | **16.3%** | 14.5% |
| Word before the space | 31.1% | 30.0% | 14.5% |

IT2a and RF1b give 17.2% and 17.1% for the word after. **But a sharper test still finds something** ([output](core_split.txt)): the first-sign mix after a drawing differs from ordinary words by 0.33 as written and 0.13 undone, against 0.06 by chance (z +5). So prefixes carry most of the effect, not all. At true line starts much more remains (0.34 to 0.20, chance 0.04).

Before a drawing the edits explain little. The leftover includes words ending in `d` (7% against 1%) and `s` (10% against 4%).

**Some words may be cut in two by drawings.** Gluing the pieces gives a word seen three or more times in 25 of 746 cases, against 2.0% for shuffled partners (p 0.002; IT 24 of 767 against 1.7%). That is about ten extra cases, a small effect.

## 3. Do words follow words, as in a language?

Repeated neighbouring pairs against the same words shuffled within the page. Values near 1 mean order does not matter. [Script](language.py)

| Text | Next word | Two on | Same word twice running |
|---|---:|---:|---:|
| Voynich as written | 1.38 | 1.16 | **1.28** |
| Voynich, five edits undone | **1.16** | 1.10 | 1.36 |
| Voynich, bare stems | 1.09 | 1.06 | 1.29 |
| Latin herbal (Pliny) | 2.31 | 1.34 | 0.02 |
| Italian | 1.94 | 1.44 | 0.05 |
| German | 1.69 | 1.22 | 0.05 |
| Latin with Voynich-style dressing, 40% noise | 2.91 | 1.29 | 0.07 |
| Latin in the Naibbe cipher | 1.23 | 1.02 | 0.43 |
| Fake text by self-copying | 1.21 | 1.02 | 0.82 |

- Removing the prefixes makes the text **less** like a language. The link between neighbours sits largely in the edges of words.
- Dressing cannot hide a language from this test: dressed Latin still scores 2.9.
- So **a Voynich word is unlikely to be a word of a European language, however oddly spelled.** Dictionary-style lists, languages with heavy word doubling, and text with scrambled order were not tested.
- **A language under a cipher is not excluded.** Naibbe is real Latin and scores 1.23, close to the fake text. This test cannot separate those two.

## 4. Is there a Rosetta stone?

- **f116v line 4**, `oror sheey` before German words, and **f17r.13**, `oteeeon oiil` after a marginal note. Nothing shows that either pair translates its neighbours. If all the letters in `oror sheey` were known, words spelled only with them would be 7.3% of the running text. That is too little to confirm a reading.
- **f1r has a real old attempt at a key.** [Davis's multispectral study](https://manuscriptroadtrip.wordpress.com/2024/09/08/multispectral-imaging-and-the-voynich-manuscript/) reports three faint columns: a Roman alphabet, Voynich signs, and a second Roman alphabet shifted by one. She suggests Johannes Marcus Marci (17th century), and says the substitutions give nonsense. I read this from her page and did not examine the image.

## Reproduce

From the project root, with Python 3.12 and no packages: `python -B drawings/conserve.py`, `fake_scribes.py`, `undo.py` (a few minutes), `core.py`, `split.py`, `language.py`, `crib.py`.
