# Were lines written straight across the plant?

**Yes, as a rule. The ink says the writer finished the left piece, jumped the stem and carried on to the right.** The old assumption holds here. This is clear for scribe 1 and for the plant pages together, and only a lean for scribe 2.

## How the ink shows it
A word is about as dark as the word written just before it: the pen dries and is refilled. This also works round the end of a line, where the two words are far apart on the page. So darkness tells us which piece was written next. I took out the effect of which signs a word has, its length and smooth shading over the page.

Score S: above 0 means straight across, below 0 means left block first and then right block.

| Practice, at the size of the real sample | S | Right side of 0 |
|---|---:|---:|
| Unbroken lines, cut by me | +0.15 | 100% |
| Real paragraphs treated as side-by-side blocks | -0.13 | 99% |
| Real ink poured into the real layouts, across | +0.20 | 100% |
| Same, as blocks | -0.21 | 100% |

| Voynich, plant pages | Row pairs | S | 95% range by sheet |
|---|---:|---:|---:|
| **All, IT** | 425 (73 pages, 31 sheets) | **+0.17** | +0.08 to +0.28 |
| **All, ZL** | 352 | **+0.20** | +0.10 to +0.32 |
| Scribe 1, IT / ZL | 316 / 267 | +0.19 / +0.21 | +0.08 to +0.30 / +0.08 to +0.34 |
| Scribe 2, IT / ZL | 77 / 58 | +0.09 / +0.12 | -0.07 to +0.47 / -0.01 to +0.52 |
| Scribes 2 and 3 pooled, IT / ZL | 82 / 62 | +0.11 / +0.13 | -0.04 to +0.56 / +0.01 to +0.48 |
| Scribe 3 alone | 5 / 4 | too few | |
| Scribe 5 | 27 / 23 | +0.24 / +0.29 | only 2 sheets, no real range |

- **Not stains by the stem.** The left end matches the right piece on its own row (link +0.21) but not the one a row up or down (-0.08). The difference is +0.29, range +0.17 to +0.42.
- **Not the binding.** Right-hand pages +0.16 and left-hand pages +0.18 in IT. In ZL the left-hand pages just touch 0.
- **Most of the weight is on the jump itself.** The link from the right end to the next row's left start has the right sign (+0.09), but its range just touches 0.
- Checked after seeing the result: other ways of removing shading give +0.19 and +0.17; the widest gaps show the link as clearly as the narrow ones.

## Row heights
The word boxes are usable: they were drawn round each word, not placed by row. I measured the heights again from the scan. The rows are so evenly spaced that heights say little. The small bumps in the left rows are partly shared by the right rows: link 0.16 (IT, range 0.00 to 0.33) and 0.16 (ZL, -0.01 to 0.31). Unbroken lines give 0.26 (0.12 to 0.39), blocks from different places -0.01 (up to 0.12). This leans to straight across, and rules out nothing if a writer lined up the second block by eye. I also tried to measure how far the right pieces start above or below the left ones; it was too rough to use (offsets.txt).

## By eye
f2r, f8r, f8v, f9v, f15r, f26r, f29v, f33v, f34r, f42v, f48v, f93v. Eleven look level across, with no sign of extra or missing rows on either side (my one look, mostly at reduced size, not blind). **f34r is odd at the top:** right of the tilted flower the rows sit about one row too low and slope up while the left ones run flat (Stolfi noticed the low text before). The row count still agrees. That corner could have been written separately; six rows are too few to test.

## What this does not show
- It is an average. Roughly up to three in ten rows could be in blocks without this test noticing, and single pages cannot be judged.
- Pages outside the plant section are undecided (44 row pairs).
- It shows the order of the pen, not of the thought. A copyist could copy across from a source laid out otherwise.
- IT and ZL read the same pages. They are not two confirmations.

## What it changes
Our earlier puzzle, that spelling cannot tell which right piece belongs to which left piece (50.7%), is **not** explained by a wrong reading order. The pen carried on, but the tie between neighbouring words stopped at the drawing.

## Choices, honestly
I had seen f8r and f2r before writing the protocol. I made ink the main score and heights the second after seeing how unbroken lines behave, not the broken ones. The one-row-off control was added after practice and before scoring. Scribes 2, 3 and 5 alone missed the practice mark (81% against 90%), so their rows count as weak. The three-in-ten figure is a rough sum made afterwards. The height finder was tuned on f8r and unbroken lines.

Files: PROTOCOL.md, measure.py, rows.py, ink.py, practice.py/.txt, score.py/.txt, heights.py, heights_practice.txt, heights_score.txt, after_checks.py/.txt, offsets.py/.txt, overlay.py. Run in that order from this folder.
