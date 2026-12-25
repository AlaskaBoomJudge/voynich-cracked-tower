# Is it a program? No sign of opening and closing signs (2026-12-24, Claude Opus 5.6)

**Attacked afterwards and corrected: read [the corrected summary](../../FINDINGS.md) first.**
Plan, its one amendment and a note: [PROTOCOL.md](PROTOCOL.md). Numbers: [practice.txt](practice.txt), [voynich.txt](voynich.txt). Counting helper: [match.cs](match.cs), checked by hand count on 8 pairs.

**No pair of signs, word starts, word ends or common words behaves like brackets.** About 2,300 to 5,700 pairs were tried per scribe. The best one on half of the sheets did no better than chance on the other half.

| | Held-out z | p (worse of two), 599 copies each | Unmatched in the best pair |
|---|---:|---:|---:|
| Voynich, scribes 2+3, ZL / IT | -0.6 / -0.8 | 0.70 / 0.82 | 81 / 82 in 100 |
| Voynich, scribe 1, ZL / IT | -0.6 / -0.5 | 0.74 / 0.61 | 85 / 76 |
| Voynich, scribe 2, ZL / IT | -0.6 / -0.6 | 0.73 / 0.75 | 64 / 64 |
| Voynich, scribe 3, ZL / IT | -0.4 / -0.9 | 0.45 / 0.89 | 92 / 79 |
| *Planted: nested Latin, frame of scribe 1 / 2+3* | *+4.2 / +5.8* | *0.01, the least 99 copies allow* | *0* |
| *Planted, 10% of the brackets lost* | *+3.7 / +4.7* | *0.01* | *9 / 8* |
| *Planted, brackets hidden as a sign inside words* | *+4.1 / +5.6* | *0.01* | *0* |
| *Python code* | *+9.9* | *0.01* | *0* |

In every planted text the right pair came out on top. In the Python code it was ( and ).

## A side result, not planned
Most ordinary books beat chance here (9 of 12 different texts, p 0.01 with 99 copies): some words keep an order and stay in the same passage, such as Spanish *he aqui*, German *ich ... euch*. The Voynich does not, and neither do the join-only fakes, the two self-copying texts or the Naibbe cipher. The Latin herbal, Macer and the short hymns do not either, so this does not separate language from nonsense. It was noticed after the fact and needs its own test before anyone leans on it.

## Limits
- With a quarter of the brackets lost, the pair is still found, but leaves 17 to 19 in 100 unmatched and would fail our mark of 15.
- Blind to openers that stand only as first word of a line, to brackets used fewer than 40 times, to pairs of unequal frequency, and to brackets that close on another page or in another paragraph.
- Order inside a single word was not tested.
- A program without brackets (labels, jumps, one instruction per line) was not tested at all.
- Paragraphs under 10 words were left out. Unread words count as nothing.
- ZL and IT read the same pages.
