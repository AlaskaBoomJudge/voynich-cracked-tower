# What remains after stripping the line openings?

[Removed symbols and remainders by paragraph](streams.txt) · [Line-level data and altered text](stripped.csv) · [Earlier wheel tests](../lines/FINDINGS.md)

**The strongest evidence is for a position-dependent choice of spelling.** Removing four candidate prefixes recovers many forms found inside lines elsewhere and removes most of the ability to reconstruct vertical order. The choices also depend on the letters underneath. A prefix could be selected from a short list of alternatives depending on the word and the previous line. The experiments do not identify a plaintext, prove that the shorter form was written first, or demonstrate that these spellings have the same meaning.

## What changed

The sample is ZL3b paragraph text, P0 and P1. I used the 484 paragraphs with at least four lines and set aside each opening line because it often has special tall glyphs. There are 2,870 remaining lines. The CSV keeps all of them and flags 17 unclear first tokens. It uses the project's parsed readings, with uncertain spaces treated as spaces. The main vocabulary comparison uses 2,851 readable first tokens with at least one word following. Each candidate is looked up only among interior words on the other 25 physical sheets.

The broad rule removes **one** initial d, y or s if a remainder exists, or q when followed by o. The units ch and sh are kept intact. A narrower rule only removes d, y or s immediately before ch or sh. The names refer to the EVA transcription. They make no assumption about sound. The test concerns written forms, and “match” means exact string equality.

| Treatment at line start | Occurrences changed | Found inside lines on other sheets | Gained matches | Lost matches |
|---|---:|---:|---:|---:|
| As written | 0 | 71.8% | 0 | 0 |
| q before o | 459 | 72.2% | 18 | 9 |
| d, y, s before ch or sh | 425 | 78.5% | 191 | 0 |
| Four candidate prefixes | 1,729 | 82.5% | 323 | 20 |
| Remove the first glyph group everywhere | 2,851 | 82.8% | 500 | 188 |

Blanket removal left 88 empty words. The four-prefix rule left none. Among just the 425 affected ch/sh openings, matches rose from 189 to 380. With ambiguous spaces joined, the same narrow rule gained 192 and lost one. These are word occurrences, including repetitions.

A shorter word is often easier to find. For 1,676 changed first words I matched interior controls on hand, sheet half, original first unit and number of glyph groups. Applying the same four-prefix rule improved the match rate by 17.2 percentage points at line starts and 11.4 points inside lines. **Only part of the improvement is specific to the margin.** The most distinctive feature is how disproportionately often the candidate forms occur there.

| Location | As written | After removal | Counts inside lines on the opposite sheets |
|---|---|---|---:|
| f6v.8 | ychor | chor | 0 → 99 |
| f7r.2 | dcheey | cheey | 0 → 86 |
| f108v.17 | qokeey | okeey | 131 → 75 |

The last example matters. Both forms are common. Stripping q can remove information as easily as it can expose a familiar spelling.

## A specific rule to check against the pages

Restrict the comparison to plain ch/sh starts and variants with one of d, y or s immediately before them. In Hand 1, the next glyph after ch or sh makes a large difference.

| Remainder begins | With prefix at word 1 | With prefix at word 2 |
|---|---:|---:|
| che | 54 / 55 | 2 / 101 |
| cho | 62 / 124 | 4 / 204 |
| she | 14 / 20 | 1 / 52 |
| sho | 20 / 98 | 1 / 70 |

The single bare che example in this Hand 1 sample is **chees** on [f99r, locus 31](../data/raw/beinecke_half/f99r.jpg). All 37 herbal examples have a prefix. In Hands 2 and 3 the che counts at line start are 43/60 and 52/66. Among shorter paragraphs excluded from discovery, all hands combined give 42/45 at the opening and 1/70 at the second word. I found the specific che comparison while exploring several groups, so the high rate is a lead for independent replication.

[EMS, 2021](https://agnosticvoynich.wordpress.com/2021/07/28/bench-initial-line-position/) previously tried removing d and y before ch and sh and found that some position differences remained. [JoJo_Jost, 2026](https://voynich.ninja/printthread.php?tid=5644) also investigated first-unit stripping. My comparison adds s, separates che from cho and she from sho, and tests spellings against other sheets.

The second word remains special. On the same 2,283 lines with at least six tokens and five clean opening words, the first word starts with ch/sh about 10% of the time as written and 24% after narrow stripping. Word two reaches 39%, then words three through five fall to 31%, 30% and 27%. A model trained on interior transitions, using the hand and features of the preceding word, predicted only about 28% at word two. The margin effect extends past one character.

## Does a message emerge?

**Order is concentrated in the first marks.** I used identical four-line windows, holding the outer two lines fixed and scoring the possible orders of the middle two. I learned transition weights from the opposite sheets for each representation. Ties earn half credit. Here each distinct first unit is retained, unlike the seven-group wheel.

| What the model sees | Correct order in 1,391 windows |
|---|---:|
| First unit as written | 69.5% |
| First unit after stripping q alone | 61.2% |
| First unit after all four candidate removals | 53.7% |
| Removed symbols alone, with a marker for no removal | 61.4% |
| Last unit of first word | 49.5% |

Both removal and a change in the available alphabet can reduce prediction. I also tested what remained at the seams. Across 2,114 line breaks, the last word of the upper line did not regain the usual within-line spelling relationship to the lower word. After four-prefix removal the excess boundary score was 0.007 bits against a shuffle spread of 0.014. Within the same lines, word one to word two gave 0.277 against 0.014. The stripped text still respects line breaks.

The three matching starts on f108v.16–18 are striking but do not generalize. After stripping all four candidates there were 42 identical openings on adjacent lines against 45.4 expected under paragraph shuffling. Holding each prefix and the first remaining unit in place gave 39.8 expected.

**The prefix stream is structured.** I found 517 d, 459 q, 424 y and 331 s among the 2,853 readable openings. The other 1,122 have no removal. The total is slightly different from the vocabulary table because the stream includes readable one-word lines. The text file preserves the positions of non-removals and unclear readings.

In 729 o/qo choices, metadata alone predicted q presence with 62.0% accuracy on the other sheets. Adding the word remainder raised this to 68.7%, adding the opening above instead gave 75.0%, and combining the two gave 79.1%. For the 584 ch/sh choices with a readable predecessor, the remainder was more informative than the opening above. The regression used hand, section and variety as background. This supports different local constraints on different prefix families.

## A false lead and a useful check

I tested periods 2–8 with alignment at the book, page or paragraph, preserving the sequence within each page while randomizing its starting phase. An apparent five-position rhythm emerged when only removed symbols were retained. The strongest period changed across representations. After excluding the second physical paragraph line, none of the three main streams passed a 5% threshold adjusted for the periods and alignments tested. A shared paragraph opening can resemble a repeating clock.

In the same 478 paragraphs with three readable post-initial openings, q occurred **36, 110 and 79 times on lines 2, 3 and 4**. The rise occurs in both sheet halves (20 → 55 and 16 → 55). The earlier o/qo switch survives this control. Keeping exact line position, hand, variety and section fixed and reassigning the lower q choices produces about 129 switches against 183 observed. Splitting the test into two disjoint sets of adjacent pairs gives 99 vs 73 and 84 vs 56.

## Historical comparisons

- **A real acrostic.** In Boccaccio's fourteenth-century [Amorosa visione](https://it.wikisource.org/wiki/Pagina%3ABoccaccio_-_Amorosa_visione%2C_Magheri%2C_1833.djvu/13), the opening letters of successive tercets form three poems. I used the texts of [I](https://it.wikisource.org/wiki/Amorosa_visione/Sonetto_I), [II](https://it.wikisource.org/wiki/Amorosa_visione/Sonetto_II) and [III](https://it.wikisource.org/wiki/Amorosa_visione/Sonetto_III) as a known message, stripped whitespace and punctuation, and placed the 1,502 letters into matched Voynich sequence lengths. I did not reconstruct the poem from a facsimile. At matched length, using the previous letter improved prediction by 0.341 bits for the Italian poems, 0.329 for Latin Pliny and 0.040 for the original line-opening units. That weighs against a straightforward letter-by-letter acrostic resembling those samples.
- **A limit on that conclusion.** Folding Boccaccio's letters into four symbols by 60 random assignments gave first-order gains from −0.012 to 0.063 bits between the 5th and 95th percentiles. The four-symbol Voynich stream gave 0.038. This test cannot distinguish such a compressed message from the observed signal. A different positive control encoding one letter as two base-four digits showed a strong two-position rhythm, which the manuscript did not reproduce as a stable book-wide effect. Only one such encoding was tested.
- **Alternatives to a wheel.** Marco Vito's [study of fifteenth-century Italian cryptography, pp. 260–263](https://archiviodistatomantova.cultura.gov.it/fileadmin/risorse/Pubblicazioni/Opuscoli/NAM_N._21._7._VITO_La_crittografia_diplomatica_e_militare_nell_Italia_del_Quattrocento.pdf#page=14) describes a reconstructed 1411 Venetian key with alternative symbols, nulls and a short list of special codes. He also discusses Giovanni Fontana's illustrated *Bellicorum instrumentorum liber*, which mixes cipher and clear explanation. [DECRYPT catalogs the latter at 1420–1430](https://de-crypt.org/decrypt-web/RecordsView/2960). These examples motivate testing alternate spellings, fillers or a lookup table. Neither source links those works to the Voynich manuscript.

## How to check the work

Run each script from the project root with Python 3.12 and NumPy. The existing ZL parser, glyph segmentation and 25-sheet splits are reused. The two networked scripts read the public Wikisource texts and print their normalized checksums. All outputs are local to this folder.

| Script | Output or test |
|---|---|
| [peel.py](peel.py) | Rebuilds [stripped.csv](stripped.csv) and [streams.txt](streams.txt). The literal token can be recovered by concatenating the removed part and remainder for each readable row. These are parsed EVA tokens, with manuscript markup omitted. |
| [remainder.py](remainder.py) | [Spelling checks, controls and families](remainder_results.txt) |
| [order.py](order.py) | [Reconstruction by representation](order_results.txt) |
| [choice.py](choice.py) | [Models for competing spellings](choice_results.txt) |
| [seams.py](seams.py), [echo.py](echo.py) | [Boundary scores](seams_results.txt), [repetitions](echo_results.txt), [fixed prefix check](flags_results.txt) |
| [acrostic.py](acrostic.py), [rhythm.py](rhythm.py) | [Historical controls](acrostic_results.txt), [phase tests](rhythm_results.txt) |
| [position.py](position.py), [condition.py](condition.py) | [Trimmed phase tests](position_results.txt), [matched switches](condition_results.txt) |
| [second.py](second.py) | [Second-word estimates](second_results.txt) |

The strongest remaining question is why the second word still behaves differently after the proposed prefixes are removed. The tests are exploratory, with overlapping examples, shared transcriptions and model choices informed by these pages. Any reading should predict new examples on independently checked lines before it is treated as a translation.
