# Concept 4: it is a clock. No sign of it (2026-12-24)

**Attacked afterwards and corrected: read [the corrected summary](../../FINDINGS.md) first.**

**Paragraphs, pages and rings do not pile up on special totals or multiples.** Words per line stays blind for this test. Plan and amendment: [PROTOCOL.md](PROTOCOL.md). Code: [clock.py](clock.py), [details.py](details.py).

| Reading | Totals and multiples tried | Largest pile | p after counting all tries |
|---|---:|---|---:|
| ZL, uncertain spaces counted | 781 | 28 words in a starred paragraph | 0.07 |
| ZL, uncertain spaces ignored | 773 | lines per page, multiples of 24 | 0.81 |
| IT (marks no uncertain spaces) | 789 | 28 words in a scribe 3 paragraph | 0.17 |

The pass mark was 0.002.

**The 28.** 22 of 292 starred paragraphs have 28 words in ZL (21 of 298 in IT), where neighbouring totals have about 10. They are spread over 14 pages. It looks like a moon month, but with 780 tries a pile this size comes up by chance 7 to 17 times in 100, and it falls to 14 when uncertain spaces are ignored. Not a lead. (28 was also my planted total in practice, picked before I saw this.)

**Practice.** Paragraph and page counts passed.
- Nudged layouts with nothing planted: 0 of 10 rang.
- 40% of cases moved to a multiple: found 9 of 9 (words per paragraph, lines per paragraph, words per page). At 20%: words per paragraph 3 of 3, lines per paragraph 1 of 3, words per page 0 of 3.
- 10% of scribe 3's paragraphs moved to one total: p 0.0075, a near miss.
- Real positive: Latin songs in four-line stanzas rang clearly. Hymns more weakly (p 0.004).
- Paragraphs of 15 real books: one rang, on 8 words, exactly where I had cut off shorter headings. That is my cut, not the book.

**Words per line: blind.** Real manuscripts rang although nobody counted. A second chance case, refilling lines to the same width, failed again (4 of 5 rang). Voynich numbers are printed in [voynich.txt](voynich.txt) without a verdict; the only pile there is lines of one word.

**Were lines counted out? A look, not a test.** For scribe 3 the width of a line in signs is about twice as steady as its number of words (spread 6% against 12%). Seven real manuscripts give 1.7 to 2.3 times. That is a writer filling a line to the margin, not counting words. Scribes 1 and 2 are less clear (1.1 to 1.4), where drawings shape the page.

**Limits**
- Pages are few (112, 46, 31 per scribe) and rings only about 80. A counting habit on a fifth of the pages would be missed, and rings were never given a plant of their own.
- Stars were not counted. Paragraphs on the starred pages stand in for them, and paragraph breaks are the transcribers' choice.
- Multiples above 30, and sums across several pages, were not tried.
- My reader failed on the recipe manuscripts' paragraphs, so they are not used for paragraph totals.
- The "leave one sheet out" step was not needed, as nothing passed.
