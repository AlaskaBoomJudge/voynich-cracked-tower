# A second look at the Voynich experiments

The strongest result is a warning about how to judge a proposed solution. A generator with no message and one carrying readable Latin both pass 12 of the 15 tests. The manuscript has further structure that both miss. The evidence supports constraints on any proposed explanation, while leaving the historical writing process open.

I reviewed the text experiments in [WRITEUP.md](../WRITEUP.md), [REPORT.md](../REPORT.md), the project log, code and saved outputs. I used the project's parser, models, and definitions of words and paragraphs. I did not independently transcribe the pages or repeat the image analyses. The new checks below are exploratory.

## Neighboring lines have more in common than the page model predicts

The original comparison uses lines 150–400 lines away as its baseline. That can pick up changes in subject matter, hand, or section. What happens if the same words stay on the same page, in the same paragraph, and even on the same line, and only the order of those lines changes?

I used paragraphs of four or more lines and omitted each opening line, following the project's line-initial analysis. For each adjacent pair of remaining lines I compared every word on one with every word on the other. Of 185,408 word pairs, 6,357 differed by exactly one insertion, deletion or substitution in EVA transcription. Identical pairs were counted separately. The observed rate was **3.429% compared with 3.169%** across 4,999 within-paragraph shuffles. That is 0.26 percentage points, or **8.2% more** than expected. None of the shuffles reached the observed rate.

| Check | One-edit pairs, observed / shuffled | Identical pairs, observed / shuffled |
|---|---:|---:|
| All eligible lines | 1.082 | 1.066 |
| Omit first and last words | 1.071 | 1.058 |
| Exchange only lines with equal word counts | 1.051 | 1.025 |
| Shuffle within blocks of four lines, keep the final line fixed | 1.052 | 1.023 |
| Join uncertain spaces | 1.089 | 1.054 |
| Count edits in the wheel's glyph groups | 1.079 | 1.066 |
| Currier A | 1.072 | 1.047 |
| Currier B | 1.085 | 1.075 |
| Original held pages | 1.063 | 1.060 |
| Page drift alone, same held layout, two runs | 1.000, 0.991 | 0.980, 1.022 |
| Pliny, reflowed onto the full layout | 0.983 | 1.012 |
| German, reflowed onto the full layout | 1.016 | 1.010 |

Exact matches are less robust. The equal-length and four-line tests gave one-sided permutation p values of 0.066 and 0.078 for exact matches, and 0.0002 for one-edit pairs in both tests. These are exploratory comparisons using overlapping material. The permutation unit is a line within its paragraph. The 185,408 word pairs are dependent.

This narrows the question. A page-wide preference can make two lines on a page similar. It cannot by itself explain why putting those same lines back into their original order increases the resemblance. Local changes in vocabulary, layout, a writing habit extending over several lines, and copying with alterations are all worth testing. The result does not distinguish among them. The German and Latin controls also lose their original layout.

## Which findings reproduced?

- I got 34,163 clean tokens. Across 2,386 eligible consecutive line pairs, the opening glyph group repeated 187 times against an exact within-paragraph expectation of 351.75. The ratio was 0.386 in Currier A and 0.636 in B. [A May 2026 discussion](https://www.voynich.ninja/archive/index.php/thread-5718-5.html) already describes the avoidance in A. The quantitative comparison is still useful.
- The plain wheel and the wheel carrying Latin in the middle slots each scored 12/15 on the original split. Both Latin runs recovered the normalized input exactly at 0.740 and 0.742 letters per generated word. They fail different tests. The neighboring word-core association was 0.051 bits above shuffle in the manuscript, 0.010–0.012 for the plain wheel and 0.189–0.197 for the Latin wheel. This discriminates between these particular versions even when pass counts tie.
- [Round 8](../results/round8.json) gives 13/15 to drift alone and 11/15 to drift with the neighbor rule. The [saved distance curve](../results/drift_wheel.json) is for the combined model. My rerun gave 12 and 11 respectively. In [drift_wheel.py](../src/drift_wheel.py), random weights are assigned by iterating over a Python set. Its order can vary between processes even with the same random seed. Use a sorted sequence or fix the hash seed before starting Python.
- The summary's 5/15 for one letter per word describes the whole-word version. [Round 4](../results/round4.json) also has a prefix-plus-core version at 10/15 for the same approximate rate. The design matters.

## Keeping sheets separate

Under the project's sheet mapping, every one of the 50 sheets represented in the original test set also has training pages. The generator does not receive a lookup table of sheet contents. The problem is that the original split tests other pages from familiar sheets, making it a weak measure of generalization to new sheets.

I divided the sheets into two groups of 25, balancing word counts by section, Currier variety and hand. I trained on each group and checked the other in turn, keeping the drift setting fixed. These are targeted comparisons, not a rescoring of all 15 metrics.

| Held words | Real opening repeats / expected | Drift with neighbor rule, two runs | Real core association, bits | Drift with neighbor rule, bits |
|---:|---:|---:|---:|---:|
| 17,103 | 0.501 | 1.002, 1.027 | 0.045 | 0.008, 0.010 |
| 17,060 | 0.569 | 1.010, 1.019 | 0.061 | 0.013, 0.012 |

The tested wheel resets at each line. Its failure to avoid repeated openings makes sense. It also falls short on neighboring word cores even with the added rule. A better comparison would require one fixed model to match all three patterns together, including the within-paragraph similarity above, across multiple splits and random seeds.

## Interpretation

The fixed-slot argument assumes that the visible symbols carrying a message must stay stable between sheets. Even with a fixed key, the underlying text can change vocabulary, and several spellings can represent one letter. The planted example tests one encoding. It cannot exclude a whole family of messages. Likewise, smooth changes in photographed ink darkness are compatible with a continuous writing pass, but the images alone do not date the strokes.

## Reproduce the checks

Run from the project root in PowerShell. I used Python 3.12.10 and NumPy 2.5.5. The scripts print results without changing the project's saved outputs. The first reuses the original noise scales from `results/noise.json`.

```powershell
$env:PYTHONHASHSEED = '0'
python -B review/check.py
python -B review/sheets.py
python -B review/local_reuse.py
```
