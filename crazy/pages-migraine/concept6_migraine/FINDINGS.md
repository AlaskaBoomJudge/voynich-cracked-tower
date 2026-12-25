# Migraine diary: NO SIGN OF IT (2026-12-24)

**Attacked afterwards and corrected: read [the corrected summary](../../FINDINGS.md) first.**
**Short answer:** the writer repeats look-alike words at a steady rate. No spells that build up and fade were found.

**What was measured.** Pairs of words in a line that are the same or one sign apart, against what that page's own words would give anyway. Do lines near each other share a high or low score (LINES)? Do pages next to each other but on different sheets (PAGES)?

**Practice.**
- Planted attacks (40% of pages, about 10 lines long) were found every time (12 of 12) when, at their height, 20% or more of the words became copies. At 10% they were missed.
- Attacks lasting about 6 pages were found 10 of 12 times at 20%, always at 30%.
- Quiet, as they should be: shuffled Voynich lines, steady copying from nearby lines, join-only text, Naibbe, Italian.
- Loud: Latin (z about 13), German (4.8), Spanish in some runs, one self-copying book (2.6). Real prose has runs of alike phrases too. So the test can clear the writer but could never have proved an attack. This was written down before the Voynich was scored.

**Voynich.**

| | seen / expected look-alikes | LINES p | PAGES p |
|---|---|---|---|
| ZL, scribes 1+2+3 (176 pages, 3,807 lines) | 1.23 | 0.30 | 0.64 |
| IT, same | 1.22 | 0.22 | 0.34 |
| Scribe 1, ZL / IT | 1.21 / 1.23 | 0.59 / 0.17 | 0.10 / 0.015 |
| Scribe 2, ZL / IT | 1.21 / 1.19 | 0.04 / 0.33 | 0.79 / 0.80 |
| Scribe 3, ZL / IT | 1.27 / 1.27 | 0.75 / 0.38 | 0.96 / 0.96 |

The two lowest numbers (0.015 and 0.04) appear in one reading and not the other, and are far from the 0.001 asked for among this many tries. Lines are no more like their neighbours than like any other line of the page (likeness between -0.02 and +0.03 at every distance, all scribes together).
All three scribes sit at nearly the same excess, 1.2 to 1.3.

**Killed:** strong or middling attacks in repetition that last some lines within a page. For attacks lasting several pages the evidence is thinner: only 43 page pairs, in an order that is partly not original (the plant assumed it was).
**Not killed:** faint spells (10% of words at the height), spells shorter than about two lines, an attack that covers one whole page evenly, or odd writing that shows in something other than repetition. Practice was on all three scribes together; for a single scribe the test is weaker.
**A difference worth noting, not a finding:** the Latin and German samples were loud here and the Voynich was not. Italian was quiet too, so this does not separate language from non-language.

Files: PROTOCOL.md, c6.py, practice6.py, practice_fakes.txt, practice_plants.txt, voynich6.py, practice_voynich.txt (Voynich results)
