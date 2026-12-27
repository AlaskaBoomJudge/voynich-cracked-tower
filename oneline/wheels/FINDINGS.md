# Long wheels in the running text, sheets in the new order (test 3 of WHEEL_PROTOCOL.md)
2026-12-26, Opus 5.6. Not yet attacked by a second worker.

**No wheel found. But if our sheet order is a bit wrong (about 15 neighbor pairs swapped), the test is close to blind, so for a beat kept from sheet to sheet the answer is "cannot tell".** Nothing passed, by words, lines or paragraphs, in the new order or in today's.

## What failed
1. **New order, main run (folded order in the sheets).** Chance values, even lines / odd lines. Each is already corrected for all periods and all 11 series.

| clock | strength 1 | strength 2 | same period and series in both halves? |
|---|---|---|---|
| words | .24 / .98 | .94 / .92 | no |
| lines | .39 / .051 | .28 / .55 | no |
| paragraphs | .34 / .73 | .66 / .95 | no |

2. **Across order, both orders run backwards, and today's order:** nothing. The lowest of all 66 chance values is the .051 above (words ending in l, every 18.1 lines, odd lines only). About three below .05 were to be expected, so not even a lead. The new order does not beat today's order.
3. **One match that is not a wheel:** by paragraphs in today's order both halves peak at "starts qo", 205 paragraphs, but with chance .62 and .53. 205 is the longest period allowed: that is the slow change through the book.
4. **Inside single sheets (extra test, needs no sheet order):** do the pages of one sheet share a beat? Chance .52 to .91. Nothing.

## What we would have seen
33 planted wheels per case, three per series. Share that passes the written mark (both halves, same period within 10%, same series). Ranges cover the three clocks. Short = 200 words, 24 lines or 4 paragraphs. Middle = 1,000 words, 120 lines or 21 paragraphs. Long = 5,000 words, 600 lines or 107 paragraphs. Strength 2 first, strength 1 in brackets.

| wheel causes | sheet order exactly right | about 15 neighbor pairs swapped (two sheets in three off by one place) |
|---|---|---|
| 5%, short | 3-15% (0-12%) | 0 (0) |
| 5%, middle and long | 0 (0) | 0 (0) |
| 10%, short | 45-64% (36-58%) | 0 (0) |
| 10%, middle | 9-18% (15-21%) | 0 (0) |
| 10%, long | 0 (0) | 0 (0) |
| 25%, short | 73-79% (61-70%) | 9-21% (0) |
| 25%, middle | 48-61% (61-76%) | 0-3% (0) |
| 25%, long | 0-12% (24-33%) | 0 (0-3%) |
| 50%, short (extra) | not run | 18-24% (0-6%) |

- **The new order is not exact.** Place from odd lines and place from even lines agree only roughly (rank r .95): 30 of 47 sheets move, some by 12 or 13 places. Wheels planted in the all-lines order and searched in those two half orders, as in the real run, pass at 25% in 55 to 79% (short), 0 to 21% (middle), 0% (long) with strength 2. This is kinder than the truth, because the all-lines order is itself a guess.
- **Inside single sheets**, a 25% wheel passes in 58 to 76% (short), 36 to 45% (middle), 0 to 3% (long), whatever the sheet order. At 10%: 0 to 21%.
- Wheels acting only on p or f gallows are mostly missed even at 25%. Both are too rare.

## What this says
- Fair evidence, not proof, against a steady wheel of about 200 words, 24 lines or 4 paragraphs that causes a quarter or more of one of the common choices. This part rests mostly on the test inside sheets and does not need the new order.
- For weaker wheels, for periods from about 1,000 words up, and for any beat that must run on from sheet to sheet: **cannot tell.**
- Not covered: a wheel turned unevenly, restarted on each page, or counted with words we do not have (labels, circle pages, lost leaves, sheets under 150 words).

## How
34,334 words, 4,004 lines, 705 paragraphs on 47 sheets. Order from one half of the lines, test on the other half. Position counts all words, so the beat is right even though only half the lines are read. Each period: add up the wave over all sheets with the beat running on. Strength 1 divides by the sheets' own waves (1 = no shared beat). Strength 2 divides by the usual level at nearby periods. A smooth drift (cube) over the sheet averages is taken out, again for every order tried. Compared with 1,000 random sheet orders with the same full search (200 for the planted wheels). Orders that only shuffle near neighbors give the same picture: lowest .015 of 60 values, in one half only.

## Changes from the protocol, and the count
- The protocol does not define "strength". I ran strength 1 on the real text first (nothing passed). The first planted wheels then showed that a strong wheel partly hides in its own yardstick, so I added strength 2. Both are reported; neither finds anything.
- "Folded" = leaf 1 front, back, leaf 2 front, back. "Across" = outer face first (leaf 2 back, leaf 1 front, then the inner face). Inner face first was not run.
- The drift removal is my reading of "the trap". The series "ch against sh" uses only words with exactly one of the two. Words with unread signs are skipped but counted.
- Added: both orders backwards (we do not know which end came first), the test inside sheets, planted wheels at 50%, and planted wheels searched in the half orders.
- Planted wheels act on one series at a time, dealing out the same sheet's own values. A wheel that moves many series at once would be easier to see.
- A first planted table also asked that the found period equal the planted one. That was stricter than the pass mark (narrow wheels often win at half their period), so I dropped it. Old outputs are in earlier/.
- Shortest period by paragraphs is 2.5, since 50 words is about one paragraph.
- Tried on the real text: 3 clocks x (5 orders x 2 strengths + 1 inside test) = 33 searches, each in two halves (66 chance values), each over 11 series and 1,367 periods (558 for paragraphs). One reading only (ZL).

Files: run.py (real | power), run.txt, earlier/.
