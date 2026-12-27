# New drifts, slow waves, closed ring along the spelling line (tests 1, 2, 4)
2026-12-26, Claude Opus 5.6. Code: run.py, check.py; output: run.txt, check.txt.

**Result: nothing passes.** No new drift, no wave, no closed ring. How much that means differs by test:
- **Waves (test 2): cannot tell.** The test is close to blind. It is not evidence against a wheel.
- **New drifts (test 1): only strong ones are ruled out.**
- **Ring (test 4): the only firm answer.** The two ends do not meet. The book's path is bent, but that is the known arch trap and does not count.

## What fails first
Test 2 fails on the order itself. The order built from half of the lines and the order from the other half put a sheet 2.4 places apart on average, 13 at most. Short waves are smeared out by that. With the true order handed over, the same wave finder sees a wheel causing 25% of the words in 98 to 100% of runs (periods 4, 7, 12, 20 sheets). With the order rebuilt from spelling, as it must be, it sees almost none, even at 50%.

## Test 1, new drifts (47 sheets, 42 in groups big enough)
19 measures. None reaches corrected p .05 in even one half. Best: link from word end to next word start, r +.38, corrected p .17; in the other half it turns round (-.27). Pen angle (+.26, +.37) and thick-thin (-.29, -.39) lean as already known, corrected p .26 or worse, and shrink (+.01, +.14; -.07, -.19) when today's page order is taken out.
Planted drifts found in both halves: true r .7: 99%; .5: 38%; .3: 5%. So a drift as strong as .7 would have been seen; .5 or less is "cannot tell". These rates leave out the two sign lists (first and last signs of lines), which have no planted control.

## Test 2, slow waves (3 to 24 sheets, 55 periods, 19 signs)
| | odd lines make the line | even lines make the line |
|---|---|---|
| Strongest single sign | o, 24.0 sheets, p .42 | T (bench t), 19.1 sheets, p .09 |
| All signs together (extra) | 24.0 sheets, p .06 | 19.1 sheets, p .13 |
| Same, made-up books that also keep each group's mean (extra) | p .21 | p .38 |

Different sign and different period, so it fails on every count. Two looser runs do dip under .05 in one half: page by page (p .017 folded, .010 across; other half .080, .073) and one swap test (p .023, .039). All sit at 19 to 24 sheets, where the search ends and where jumps between groups look like a wave. Not a lead.

Planted wheels, found in both halves (30 runs each):
- 5% or 10% of words: 0 to 17% of runs at any period.
- 25%: 0 to 13%, except 20 sheets with signs driven directly and the order right: 70% (33% with the same period in both halves); 20% with neighbors swapped.
- By the strict pass mark (same sign, same period): 0 to 3% everywhere.
- 200 and 1,000 words are shorter than 3 sheets for most of the book, so this test cannot see them. Test 3 is the one for that.
- False alarms in 200 books without a wave: 0.5% single sign, 0% all signs.

## Test 4, does the ring close?
Score: distance between the ends, divided by the way through the middle. Straight is 1, half circle about .85 with our sheets, closed about .13.

| Ends | odd lines make the line | even lines make the line |
|---|---|---|
| A plants and bathing, by name | .87 | .87 |
| 8 outermost sheets at each end | .80 | .74 |

- Lower than every one of 2,000 straight made-up books (p .0005, both halves). So the path is bent. A straight trade of A words for bathing words does not explain it either.
- That bend is not a ring. The two ends are still the farthest apart of the five main kinds (.61; the next is .52). B plants and stars lie off to the side, which is enough to bend the path. This is the arch the protocol warns about.
- Planted arcs: 240 degrees or more always scored lower than the real book (300 of 300, both halves, ends by name). Half circles did so in 71 to 74%. So a path that nearly closes is unlikely; an open bend up to about a half circle fits.
- The "8 outermost sheets" version is poor: planted full rings scored lower than the real book in only 19 to 35%, because sorting along a line picks the wrong sheets as ends. Use the version by name.
- This covers one turn from A plants to bathing. A wheel that turns many times is not tested here.

## Changes from the protocol
- Folded or across order inside a sheet cannot matter for sheet averages. It was run only for test 2, page by page.
- "Leans on the line above": that line belongs to the half that makes the order, so the line two above was used.
- "New words" means not seen on an earlier sheet of the line; a second version, "on no other sheet", was added. Repeats are the same word twice in one line.
- Paragraph starts fall mostly on odd lines, so gallows there could be measured on only 30 sheets.
- Pen and ink have no odd and even lines. Their two halves share the same pen data and are not two witnesses.
- Extras: page order taken out (test 1), all signs together and group means (test 2), ends by name (test 4).
- check.py was written after seeing run.txt, to learn why planted waves were missed.
- A short trial of the code printed the real test 4 scores and one pass/fail line of test 2 before the full run. Nothing was tuned after it.

**Tried:** 112 p-values on the real book (test 1: 76; test 2: 24; test 4: 12), 84 planted wheel cases in run.py, 20 more in check.py, 7 planted arcs per half.
