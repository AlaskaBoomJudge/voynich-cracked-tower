# Which pages are least like the rest? Method and marks
Written 2026-12-24 before any page of the Voynich was scored. Only page sizes, scribe, style and picture labels had been looked at. Already known to me from general reading: f57v (rings), f1r, f58, f66r and the Rosettes sheet are often called odd, and a published classifier disagreed with the scribe labels on f65v, f85r, f86v, f95r, f95v (also f39v, f57v, f116v in one run).

**Text.** Paragraph text, ZL, pages with 30 words or more (207 pages). Words with an unreadable sign are left out of the text measures. IT2a is a second reading. Ring and label text gets a separate side table.

**Seven measures.** 1 spelling (sign pairs with word edges). 2 word choice (200 commonest words, all others in one box). 3 word lengths. 4 line edges (first sign of a line, last sign of a line, paragraph openings left out for the first). 5 repeats (neighbouring words the same or one sign apart; share of words already used on the page). 6 words found on no other page. 7 layout (words per line, lines per paragraph).

**Page length.** For each page, 200 random pages of the same number of words are built from lines of the comparison pages. Distance to the comparison text (information distance for 1-4 and 7, plain share for 5-6) minus the mean of the random pages = excess. Excess is then divided by the spread expected from ordinary page-to-page variation plus sampling noise for that length. Result: score S per measure, 0 = ordinary page. Each S is cut to the range -2 to 6 and the seven are averaged.

**Two rankings.** WHOLE: against all other pages, styles A and B given equal weight. PEERS: against pages with the same scribe, style and picture kind. Groups under six pages are joined: all of scribe 4; scribe 2 text and circles; scribe 3 plants with f94-type unlabelled; scribe 5 all; f1r with scribe 1 all; f58r/v with scribe 3 all; f115r (no scribe given) with scribe 3 stars.

**Practice before looking.** Drift model: each line is a real line taken from pages of the same group, nearer pages more likely (scale 8 pages). In such fake books five pages are altered. Marks:
- M1. No length effect: rank correlation of S with page length between -0.2 and 0.2 in the drift model.
- M2. Pages with 40% of words swapped for words of another group reach the PEERS top ten in at least 70% of cases for pages over 80 words.
- M3. Unaltered drift books: no page passes the cut set by the 95% point of the highest S in other drift books more than 1 time in 10.
If M2 fails the smallest detectable strength is reported instead.

**More strangeness than expected?** (a) typical excess of a page, (b) weight of the tail: mean S of the ten strangest pages, and number above the drift cut. Compared with the drift model, a second model where each page draws on only three nearby pages (page character added), and real books poured into the same page sizes with the same group labels (measures 1, 2, 3, 5, 6 only). "More than books" needs the Voynich above every single book tested.

**The ten.** Order by the mean of WHOLE and PEERS. A page survives if (i) both halves (odd and even lines) score above the median page, (ii) it is in the top 30 by the same order in IT2a, (iii) it stays in the top 30 whichever one measure is left out, (iv) at most 5% unreadable words. Dropped pages are listed with the reason. Stability: rank correlation of the halves, of the measures with each other, and of ZL with IT2a.

**Shared trait.** Traits listed now: scribe, style, picture kind, quire, sheet, recto/verso, first or last page of a quire, page length, position in the book, neighbours being strange, number of paragraphs. Each tested with 10,000 random sets of ten pages. With 11 traits, p under 0.005 counts; 0.005 to 0.05 is a hint. Traits built into the ranking (small groups) are flagged.

**Twins.** Each page is written as its departure from its own group (sign pairs, common words). Twin score = mean of the two correlations, plus the count of words found on just these two pages against expectation; each turned into a z over pairs. Pairs must be 20 or more pages apart and in different quires. Cut: the highest pair in 20 drift books. Twins must also hold in IT2a.

Nothing here can show meaning. Strange can come from subject, sitting, copy source, scribe mood or a bad reading.

## After practice, still before any Voynich page was scored
- M1 narrowly fails for WHOLE (+0.21) and holds for PEERS (-0.16). M3 holds at 1 in 8 books, which is too few books to be sure. M2 fails: 40% swapped words reach the top ten in about 3 of 10 cases, 60% in 6 to 8 of 10 (practice.txt, tune.txt). So the study only sees strong strangeness.
- Of twelve ways to combine the measures, all did much the same. Spelling and word choice now count double (0.77 against 0.63 at 60% swapped).
- f58r, f58v and f1r have no true peers and score high even in drift books. Every page is therefore also compared with its own 20 drift copies. A page that does not beat all of them is marked "expected from its label".

## Changes made after the Voynich was scored (so weaker evidence)
- 12 drift copies instead of 20 (slow computer).
- The twin cut from drift books is unfair: they repeat real lines on several pages and so make false twins. Added: books where each line is used once and moves within its group by about 8 pages, and the real books. The first cut is still reported.
- The five twins are ordered by the mean of the ZL and IT2a scores.
- Odd pages in small or doubtful peer groups are re-scored against a fairer group: f76r with the bathing pages, f58r with style A, late plant pages of scribe 1 (f87, f90, f93, f96, all after the jars begin) with each other and the jar pages.
