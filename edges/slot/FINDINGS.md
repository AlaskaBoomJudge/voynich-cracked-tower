# The bookkeeping slot (2026-12-24, Claude Opus 5.6)

Plan, pass marks and the one amendment: [PROTOCOL.md](PROTOCOL.md).

## Short answer
**Blind test. The Voynich was not scored.** The method finds a planted once-per-entry word easily, but it finds too few real recipe books, and none or few once spellings are disguised. A Voynich "no" would therefore not count against recipes.

**The idea's starting point also fails.** In 13 real recipe and remedy books, amounts are not spread one per entry. They bunch: several in one recipe, none in the next.

## Practice
| Text | Found at p < 0.05 | Pass mark |
|---|---:|---:|
| No slot: join-only, self-copying, cipher, word chain, prose | 1 of 41 | at most 2 in 20 |
| Planted slot in 80 of 100 entries | 10 of 10 | 8 |
| Same, 60 of 100 entries | 10 of 10 | extra |
| Same, 50 of 100 entries | 9 of 10 | extra |
| Ten real recipe books, plain | 6 of 10 | none set |
| Same books, three forms differing only at the front | **7 of 10** | 8 |
| Same books, three unrelated forms | **0 of 10** | 8 |
| Amendment (word groups learned from the text), unrelated forms | **3 of 10** | 8 |
| Amendment, no-slot texts | 0 of 20 | at most 2 in 20 |

- One of the 7 (Ricettario galante) is an artefact: its winner is the front sign added by the disguise. An honest count is 6, the same as plain.
- The missed books mostly have no detectable slot even in plain spelling, so 8 of 10 was hardly reachable. The fault is partly in the premise, not only in the tool.

## What real recipe books do have
A set phrase, not an amount. Vienna W4: *machen* ("wiltu machen") about 0.85 times per recipe, exactly once in 81 of 100 recipes against 44 by chance. Two others: *gib* ("give it out"). Apicius: *liquamen*, fish sauce. Linnaeus: *foliis*, "with leaves".

## Amounts, checked directly (extra, thought of after the practice failed)
Numerals and measures together, z for "exactly one per entry" (above 0 = more even than chance):

| Book | Per entry | z |
|---|---:|---:|
| Libro dei colori | 1.58 | -1.7 |
| Guerrini cookbook (37 recipes only) | 1.41 | -1.1 |
| Apicius | 0.86 | -0.9 |
| Frati cookbook | 0.56 | -2.0 |
| Ricettario galante | 0.52 | -2.2 |
| Trotula | 0.30 | -3.5 |
| Seven others | 0.06 to 0.30 | -1.9 to +0.1 |

No book is above +0.1. The word lists for amounts were quick ones: number words written out (*ein*, *duo*) and odd spellings are missed. See [amounts.txt](amounts.txt).

## Limits
- No account book with its own entries was in the project, so accounts, the best case for one amount per entry, are untested. Nothing was downloaded.
- Real books were re-laid in lines of 11 words with their own entry lengths. Six of the ten had fewer than the Voynich's 279 usable entries by a clear margin (98 to 216), which costs power.
- Each book had one random disguise. A borderline result could move by one or two.
- Lines were filled with made-up breaks, so real line habits of recipe books are not included.
- The steady-place, whole-line shuffle and sheet-by-sheet checks were planned for the Voynich only and never ran.
- Herbal pages were not tried, because practice did not allow it.

## What this does NOT show
- Not that the Voynich lacks such a slot. *daiin* and *aiin* were not scored either.
- Not that it is or is not a set of recipes or accounts.

## Choices made after seeing something
- Page f103r-v was read, to learn the file layout, before the plan. No family was counted.
- The amendment was designed after seeing the practice failures. It failed, and was dropped.
- My protocol would have allowed one limited Voynich run after a failed practice 3. The task said stop, so I stopped. That narrower question is still open and unspoiled: "is there a slot as strong as the planted one, with word forms that look alike?" `run(voynich(ZL))` and `run(voynich(IT))` in [lib.py](lib.py) would answer it in about a minute. A "no" would be of small value, since real recipe amounts would not show either.

## Suggested effect on the odds
None on any theory. Idea 17 should be marked "tried, blind; premise wrong for recipes", with accounts left open.
