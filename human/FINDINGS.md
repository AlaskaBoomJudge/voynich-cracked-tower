# A scribe who writes like a person
2026-12-26, Claude Opus 5.6; the owner's idea. Rules first: [PROTOCOL.md](PROTOCOL.md). Attacked by three helpers ([program](attack_program/REPORT.md), [eyes](attack_eyes/REPORT.md), [book](attack_book/REPORT.md)) and corrected here.

**The question.** Could a person write this by habit alone, looking at what they had just written? The program writes sign by sign from habits, and lets a word it sees or remembers pull the next one.

## Score (frozen before judging, scored once; real pages 96)
| | Score |
|---|---:|
| Kestrel (best program) | 89 |
| skribe | 84 |
| pen-and-paper rules | 77 |
| **scribe, eyes** | **72.9** |
| scribe, eyes and memory | 71.9 |
| scribe, memory | 71.7 |
| scribe, no looking back | 69.8 |

- The detective spots it 97 to 100% of the time. **So this program does not show that habit alone is enough.**
- **A bug, found afterward.** Two habits shared one drawer, which made words like *yq...* far too common. Repaired: 75.0, and 78.5 without ruts ([check](v2/check_new.txt)). Found after seeing the judged pages, so these are not contest scores.
- **Looking back is worth about 5 to 7 points,** not the 2 to 3 I first said; the ruts hid it.
- **Steadiest habit:** special paragraph starts, 6 to 9 points. Flow into the next word also matters (2 to 13).
- **Copying exactly** costs about 4 points, not 34, if the scribe simply looks less often.
- It leans on a table of about 10,000 sign habits taken from the book. Without those seen once it loses 5 to 8 points.

## Where did they look?
- Words are clearly like the line above (+1.15 [+0.91, +1.42]). No clear extra likeness to the word straight above (+0.21 [-0.31, +0.63]).
- Copying mostly from straight above is unlikely. A wide glance over the lines above, or memory, is not ruled out.
- Likeness drops across a paragraph break (+1.29 inside, +0.21 across). No version of the program does that. **Lead: a mood that starts over with each paragraph.**

## Human habits in the book
- Words get about 0.25 to 0.3 signs shorter from top to bottom on star and bathing pages. On plant pages this may only be paragraphs.
- Lines avoid the first sign of the line above: plants A 0.32 of chance, bathing 0.50, stars 0.74 (I first said 0.94). Volunteers writing fake text do not (1.05).
- **Wrong:** "odd signs gather on paragraph top lines". Only fancy tall signs do, just as often as plain p and f. Other odd signs do not (18 against 23 expected).
- Likely pen dips: the test could not answer.

More: [did it come easily?](ease/FINDINGS.md) · [pen angle](pen/FINDINGS.md) · [Kelley's dictated angel text](kelley/FINDINGS.md) (not attacked)
