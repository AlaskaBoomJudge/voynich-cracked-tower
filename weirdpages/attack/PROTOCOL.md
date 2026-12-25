# Attack on "odd pages": plan
Written 2026-12-24 after reading the study's files and results, before running any of my own scores. So the marks are mine, but I knew the study's answer.

**My own measure (own.py, own reader and code, text only).** For a page and its comparison pages: (1) spelling surprise: three-sign letter model learned from the comparison pages; (2) word choice: distance between shares of the 150 commonest words; (3) mean and spread of word length; (4) share of words absent from the comparison pages. Page length is handled by scoring 60 made-up pages of the same number of words, built from comparison lines. Each measure becomes a rank-free z (centred on the median page, divided by the typical spread at that length) and the four are averaged. No line edges, no layout, no repeats.

Practice: pages with 60% and 100% swapped words in line-shuffled books; length link must be within 0.2.

**Comparison groups.** A = the study's. B = all pages of the same scribe and style. C = the 20 nearest pages in the book of the same style, whoever wrote them.

**Marks**
- T1 The ranking repeats if at least 5 of the study's own top ten survivors are in my top ten and 8 in my top 30 (group A plus whole book), in ZL and in IT2a.
- T2 A page is called odd for its kind only if it stays in the top 30 of 207 under A, B and C.
- T3 The study's code with line edges and layout left out: at least 8 of ten stay in the top 30.
- T4 "Beats all 12 own drift copies" is only useful if few ordinary pages do it (under 1 in 5).
- T5 "No more than in old books": can the top-ten score see extra strangeness? Put ten foreign pages into the Voynich (100% swapped words, then disguised words). If the score stays inside the book range 1.95 to 3.81 the claim is untested, not shown.
- T6 "No shared trait": how many of ten pages must share a trait before the test passes p 0.005? Recompute on the peers-only list too.
- T7 "Nearly every page has its own character": count pages one by one, not only the middle page.
- T8 Recount the named words and signs. T9 Look at the scans.
