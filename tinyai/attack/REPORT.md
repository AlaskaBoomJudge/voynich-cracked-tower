# Attack on the surprise map and the digger's clues (2026-12-25, Claude Opus 5.6)

**Verdict: holds with limits.** No leak found, and the map is stable. But it is mostly a map of rare spellings: a simple two-sign letter chain draws nearly the same picture. The line-end clue survives, and a dull cause now fits it well.

## Safe wording
> The map shows how unusual each word's spelling is, judged by a small AI that never studied that sheet. A simple letter chain gives nearly the same map (link 0.87). The AI predicts about 11% better, partly because it remembers the page so far. Red does not mean error, secret or foreign text. About half of the darkest boxes are words of one or two signs, and 44% of the most surprising words are read or spaced differently in the second reading. Bathing pages really are more predictable than scribe 1's plant pages, also at equal training size.

## The map
| Question | Result |
|---|---|
| Sheets kept apart? | Yes. 50 sheets, none split over groups; all 8 copies rated exactly their own hidden group. No line of 4+ words and no run of 5 words occurs on two pages. |
| Early stopping | Harmless as far as tested: the stopping group is never the rated group. The recipe was chosen using groups 1 and 4; the gain over the chain there (10.0, 11.5%) is like the others (9.5 to 12.0%). |
| Other training seeds | Word link 0.97 to 0.98 for the same recipe; 82 to 84% of the top 5% shared; pages 0.99. Only groups 0 and 3; last words of lines left out. |
| Other reading | Same words: link 0.997. But IT2a has the same word for only 56% of the most surprising 5% of words, against 89% of the others (spacing included). |
| Simple chain | Two-sign chain: link 0.87 (words), 0.91 (pages). Chains of orders 1 to 4 explain 77% of the color differences; word counts alone 29%. |
| What the AI adds | 1.84 bits per sign against 2.06 for the best chain. It gains on common and rare words alike. |
| Page memory | With 12 signs of memory the map is already 0.92 to 0.94 the same. |

**Color and short words: not fair as drawn.** One-sign words average 3.5 bits per sign, five-sign words 1.7. Words of 1 or 2 signs are 12% of all words and 51% of the darkest. A quarter of the darkest words are common ones (*o, s, y, r, l*). Compare words only with words of the same length.

## Planted words, again
Stand-ins come from another sheet and the same place in the line. "Picked" = the planted word is more surprising than the true word in that same spot (50% is guessing).

| Planted | AI | two-sign chain |
|---|---:|---:|
| random letters | 99% | 99% |
| scrambled | 100% | 99% |
| one letter changed | 97% | 96% |
| look-alike slip (a/o, r/s, k/t ...) | 87% | 85% |
| real word, other style | 72% | 57% |
| real word, same style | 62% | 53% |
| real word, same scribe and kind of page | 60% | 53% |
| slip that makes another known word | 57% | 47% |

The published figures are fair in outline. The high ones are not an AI achievement; the chain does as well. The AI's own part is the 72, 62 and 60%. With a cut-off at the top 5%, look-alike slips are caught only 30% of the time.

## Calm bathing, wild plants
Not the amount of training text.

| Test | bathing | plants, scribe 1 |
|---|---:|---:|
| Published AI, bits per sign | 1.59 | 2.04 |
| Chain, 10,000 signs of the same kind only | 1.80 | 2.27 |
| Chain, 28,000 signs of each and nothing else | 1.83 | 2.31 |

New AI copies on about 20,000 signs of each and nothing else (groups 2, 3, 7): gaps 0.41, 0.61, 0.50; published copies 0.39, 0.60, 0.47. Plain cause: bathing repeats more (767 different words in 2,500, against 1,074). Subject, style and scribe cannot be told apart here. Plant pages in style B sit between (1.90).

## The digger's clues, own code
1. **Run-together words at line ends: holds as a count.** ZL 155 against 38 (4.1 times, 2.9 to 5.4), IT2a 124 against 32 (3.8), RF1b 178 against 50 (3.6). Also with doubtful spaces joined (2.9) and for scribes 1, 2 and 3. RF1b is not an independent witness.
   - **The dull cause gained support.** After *y* or *n*, ZL doubts the space before a one-sign last word in 34% of cases, mid-line 6%; two signs 22 against 5%; six or more 1 against 1%. So short last words are squeezed. The stuck-on part is also short: one or two signs in 74%, though only 14% of last words are that short.
   - Signs added on purpose are not excluded. "Run together" is an interpretation; "y or n inside the last word" is the count.
   - Two real books, by a looser rule (rare word that cuts into two common ones): Castilian 1.9 times (1.4 to 2.5), French 1.9 (1.6 to 2.3), Voynich 3.5 (3.1 to 3.8). The direction is ordinary. The sizes are not comparable: Voynich words cut easily (*sam* = *s* + *am*), and books break words at line ends.
2. **Last words are different words: holds.** Final *m* 15.5% against 0.8%. Five signs without *m*: 25% found on no other sheet, middle words 11% (digger 22 and 10%, cleaner words). Of the extra, *m* 31%, inner *y/n* 17%, other 52%. First words are raised too (18%), so this is a habit of line edges, not only ends.
3. **Pages that change partway: holds for 2 of the 5 whichever way it is counted.** With my sign count all five pass (.021 each, the smallest my shuffles can give), and f78r and f108r too. With word starts and ends only f76v and f81v pass; f116r just misses (.063), f107r .21, f86v3 .81. The list depends on the measure.
4. **Surprising signs are where readings differ: holds, but the chain does it too.** IT2a differs at 0.5% of the least and 9.1% of the most surprising signs; RF1b 0.2 to 8.4%. Picking the disputed sign over a random one: AI 68%, chain 65% (RF1b 70 and 68%). I did not recount the 45% preference for IT2a's sign.
5. **Pages with few -n words: counts hold, explanation shrinks.** f27v has 0 in all three readings. Link with page surprise -0.49; for the page's other words -0.07 (digger -0.27 after his corrections). So it is nearly all arithmetic.
6. **Surprising words side by side: not confirmed.** Middle words shuffled inside the line: +0.013 (z 1.6); with length, word count and chain out, 0.001 (z 0.1). Drop it.

## Fix in the pictures
- "Every word in the book" is wrong: only running text is shown, no labels and no ring text.
- "The most predictable page in the book": f77v and f77r tie at 1.58. f77r wins when every sign counts equally (1.43 against 1.51) and in IT2a. Say "one of the most predictable pages".
- Color by rank among words of the same length, or gray out words of 1 or 2 signs.
- Add: "Red = rare spelling, not a mistake or a message."

## Not tested
Photos at line ends; seeds for groups 1, 2, 4 to 7; a copy trained on IT2a; whether bathing is calm because of subject, scribe or style; the two books' transcribers' spacing rules; earlier literature.

Code: `leak.py`, `base1.py`, `what.py`, `plant.py`, `style.py`, `eq.py`, `clues.py`, `runs.py`, `more.py`, `books.py`.
