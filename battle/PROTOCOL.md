# Battle of the fakes: rules, written before any contestant was scored
2026-12-25, Claude Opus 5.6. Question: which program writes the best fake Voynich text?

**What I knew when writing this.** Earlier results in copying/ and a trial duel (see CONTESTANTS.md) had already scored Markelov's program, our wheels and a letter chain on many of these tests, on scribe 1's plant pages. So I am not blind. To limit the damage: the list of tests is chosen by a rule on OTHER pages, with throwaway fakes only (below), and the weights are equal by kind.

## Rounds
| Round | Learn from | Judged on |
|---|---|---|
| A1 | style A, scribe 1 plant pages, sheets 1, 3, 5... (12 sheets) | sheets 2, 4, 6... (12) |
| A2 | the even sheets | the odd sheets |
| B1 | style B, scribe 3 star list, sheets 1, 3, 5 | sheets 2, 4, 6 |
| B2 | the even sheets | the odd sheets |

Whole sheets, never single pages. Reading: ZL, paragraph text only, uncertain spaces count as spaces. Forty texts per program and round (fewer for finished texts).

## Class 1: programs that can learn. Same sheets for everyone
All get the judged pages' layout: words per line, where paragraphs, pages and sheets begin. None sees a word of the judged pages.
1. **Markelov's copying program**, unedited. Word memory: the first learning sheet. His settings: A1 his published ones (he tuned them on exactly these sheets); B1 the best refit on disk; A2 and B2 new refits with his own error measure, smaller search than his (that is a handicap for him).
2. **Markelov + our three repairs** (copying/variants.py; OUR change, not his). Repair strengths were set on the A1 learning sheets and are used everywhere, so A2 has a small leak in its favor.
3. **Big wheel** (src/generators.py). 4. **Stream + word position** (same file). 5. **Echo wheel** and 6. **Drift wheel** (src/), whose strengths are set again here on the learning sheets only.
7. **Letter chain**, two signs of memory, space included. 8. **Shuffled words**: the words of the learning sheets in random places. This is the floor.

Our habit wheel and compact wheel stay out: near copies of the big wheel, and entering many of our own would give us more lottery tickets.

Side rows, not ranked: Markelov with all learning sheets as word memory (our change, not refitted); wheel and chain that learn from one sheet only.

**Controls, never ranked:** the real other half (the ceiling); a **photocopier** that reprints the learning sheets in random order; a **line thief** that deals out real lines in random order.

## Class 2: finished texts, cannot be refitted. Ranked apart
Self-citation text (Rozanova and Temerev's remake of Timm and Schinner's idea, not the original program), own lines kept. Naibbe cipher text (Greshko, a real cipher carrying Latin), poured into the judged lines because its own lines are those of the Latin book. They mark no pages, sheets or Voynich-like paragraphs, so they are judged on the first five kinds only.
**Human gibberish** (Gaskell and Bowern 2022): not Voynich signs, so only shown beside the "look-alike neighbors" kind, no rank.

## Tests: seven kinds, equal weight
| Kind | Candidates (source) |
|---|---|
| 1 Sign chains in words | h2, word length, length spread, sign order (Markelov); sign-pair table; t rare after l (A6) |
| 2 Stock of words | one-off words (Markelov); new words keep coming; words that make half the text; one-off words near common ones; drop first sign (copying/outside.py); share of words not on the learning sheets |
| 3 Look-alike neighbors | words 2 to 5 and 6 to 20 apart; two apart; next line; start changes, rest stays (outside.py); near repeat, repeat, repeated pairs, same word above, similar word above, shared signs left and above, tall-sign share of changes (Markelov) |
| 4 Joins across spaces | join strength, join over the line break (Markelov); the same joins; tie between middles (outside.py) |
| 5 Line starts and ends | line edges (Markelov); second sign, plain ch/sh, drop-first gain, line above avoided, order of first signs (outside.py); which signs begin lines, which end them |
| 6 Paragraph tops | p, f at paragraph start (Markelov); p, f through the top line (outside.py); which signs open paragraphs |
| 7 Page to page, sheet to sheet | page-turn jump (A3); rare words keep to a page (A8); sheet likeness and its stability (Markelov); word taste of pages; word taste of sheets |

Left out from the start: "o and qo take turns" (known to be poor); anything needing ink, widths or far more text.

**Which candidates enter: fixed rule, on pages that are not in the battle** (scribe 2's bathing pages and scribe 2's plant pages, halves by sheets). Five throwaway fakes: shuffled words, words with their signs scrambled, a one-sign letter chain without joins, Naibbe text from Caesar, self-citation text no. 2. A test enters if, in at least one of the two groups, at least two of the five fakes are 2 or more error widths off while the real other half is not. If a kind keeps fewer than two tests, its two sharpest are used and this is said. After that the list is frozen.

## Marks
- For each single text and test: z = (text - real judged pages) / error, where error = the two real halves' own leave-one-out errors added in quadrature, at least 2% of the real value. So the ruler is "how much may two real halves differ".
- Tests that compare tables (sign pairs, joins, signs that begin and end lines, signs that open paragraphs) measure distance to the judged pages, and the learning sheets' own distance is the zero point. Being nearer than that costs nothing. The real other half passes these by construction.
- **Points:** 1 if |z| is up to 1, falling evenly to 0 at 4. **Pass:** |z| under 2. Points are averaged over texts, then tests, then the seven kinds. Final score 0 to 100. Pass counts are shown beside it.
- A test that cannot be computed for a text counts 0.
- **Tie:** if tests are redrawn at random inside each kind (2,000 times) and the leader is not ahead in at least 95%, it is a tie.

## No reprints
Counted for every contestant: share of running words that exist on the learning sheets; share of running words inside runs of 4 or more words copied in order from there; longest such run; the same when every word may differ by one sign. Real unseen pages are measured the same way.
**A contestant is out if its share in copied runs is more than 2 points above that of the real unseen pages.** Both cheating controls must be caught by this, or the check is no good.

## What the result can and cannot mean
A high mark shows a good imitation of these measured habits. It says nothing about whether the book has meaning. Our own tests and our own wheels come from people who had looked at the whole book, judged pages included.

## What happened after the rules were written
- The rule kept 34 of 46 candidates (pilot.txt, tests.json). No kind fell below two, so the emergency clause was not needed.
- A1 and B1 were scored first, while Markelov's new settings for A2 and B2 were still being searched. Tests, marks, weights and contestants were not changed afterwards.
- "Best refit on disk" for B1 is the longer search in copying/attack (chosen by its error on the learning sheets).
- Added after A1 and B1 were seen, outside the ranking: the "checks added later" at the end of report.txt.
- Finished texts gave 12 to 18 (self-citation) and 6 to 9 (Naibbe) texts per round.
