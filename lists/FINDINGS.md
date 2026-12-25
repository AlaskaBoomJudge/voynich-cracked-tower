# Is the Voynich a set of lists? (2026-12-23, Claude Opus 5.6)

Plan fixed before measuring: [PROTOCOL.md](PROTOCOL.md). Main numbers: [run.txt](run.txt). Four separate agents attacked the results. Their scripts are in [agent_scripts](agent_scripts).

## Short answer
**No real list or recipe text tested behaves like the Voynich.** Lists can give special line starts, and some give likeness two apart. None gives look-alike neighbours or doubled words.

| Text | Look-alike neighbours (1 = chance) | Two apart, above the line's own average | Line openings | Same word doubled (1 = chance) |
|---|---:|---:|---:|---:|
| Voynich, ZL | 1.33 | +1.22 | +0.228 | 1.33 |
| 16 recipe manuscripts, 14th and 15th century, own lines and shorthand | 0.36 | -0.67 | +0.033 | 0.07 |
| Linnaeus, plant catalogue | 0.10 | +0.65, fragile | +0.215 | 0.02 |
| Apicius, Roman recipes | 0.27 | +0.38 | +0.024 | 0.07 |
| Self-copying program, 3 runs | 0.98 to 1.38 | -0.56 to -0.08 | +0.112 to +0.125 | 0.47 to 1.06 |

By the rule in the protocol this is a small change for theory 8, not a refutation: Linnaeus reaches two features at most, and one of them is doubtful.

## Words two apart
- **Real, tiny, and mostly in Currier B.** +1.2 points in 100 (rebuilt blind by an agent: +1.13 [0.79, 1.51]). B +1.37, A +0.53 [-0.09, 1.18], so not shown in A.
- **Not new.** Timm's 2016 tables have it for identical words. Patrick Feaster described "a sharp peak at n+2" in 2020. The lets_crack_voynich project has an A B A excess.
- **Survives five alphabets,** including pen strokes: +0.9 to +1.3.
- **Not exact repeats:** +1.08 [0.71, 1.44] without them ([aba.txt](aba.txt)).
- **What carries it:** three fifths comes from the one word in five that starts with *qo-* and stands in the middle. Its two neighbours are both *ch/sh* words 1.45 times as often as expected (*chedy qokain shedy*).
- **More than half is a by-product of side-by-side rules** (which kind of word follows which). Two agents, using different models, agree: about 55 to 75 in 100 is explained. What is left is +0.3 to +0.5, and depending on the setting it may be nothing. **Do not call it a pattern of its own.**
- **The word in between is enough.** The word before a given word on one leaf resembles the word after that same word on other leaves by +1.08, nearly the whole effect. Once the middle word is known, the word two back adds very little.
- **Not the cause:** place in the line (a tenth at most), lines rich in one kind of word, or spaces marked uncertain.
- **Not settled:** a scribe who really looked two words back would leave the same traces. The models were not fitted to Currier A and B separately.
- **Name, number, name, number: no.** The likeness does not zigzag past two apart. Both kinds of word use about 2,000 different forms, where a made-up list has 60 numbers. At most about 2 lines in 100 could be such lists.
- **"Neighbours avoid looking alike" is mainly the bathing section** (-2.3 there, about 0 elsewhere).

## Corrections
- **The plant catalogue figure of 2.57 is misleading.** Rozanova and Temerev report more look-alike neighbours in Linnaeus than in the Voynich. An agent rebuilt it (2.56): 99.4% of those pairs involve one-letter citation marks such as *t.* beside *f.* With words of two letters or more it is 0.08. We had cited it as a point in favour of lists.
- [two_apart2.py](two_apart2.py) enforces neighbour rules too strongly in its test (b). Do not read that row as the book's own rules.
- [two_apart.py](two_apart.py) compares with the whole page. About half of its +2.50 is only lines being rich in one kind of word, so its tests make neighbour rules look weaker than they are.
- [texts.py](texts.py) leaves 377 words that are broken over a line in two pieces, and keeps some letters supplied by editors. Neither changes a result.
- Linnaeus is in the lines of the Project Gutenberg file, which were not checked against the 1753 print.

## Not tested
Star tables, calendars, name indexes and account books with their own line breaks. Very short lists: the two-apart test cannot see lines under five words. In one recipe book three pages of dish names, read as running text, do show strong two-apart likeness because one word returns in every item.
