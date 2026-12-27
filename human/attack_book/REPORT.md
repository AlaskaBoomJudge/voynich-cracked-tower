# Attack on the claims about the book
2026-12-26, Claude Opus 5.6. Own reader and counts: lib.py, c1.py (claims 1, 2), c345.py (3 to 5), c6.py (6 and follow-ups). Ranges are 95%, by redrawing pages. "Signs" count ch, sh, cth, runs of e and i as one.

| Claim | Verdict | Main number |
|---|---|---|
| 1 Longer words at the top | holds on star and bathing pages; not on plant pages by itself | +0.40, +0.57, +0.06 |
| 2 No slow start | fails for the page's real first line on star pages; else no sign of one | +8.9 points rare words |
| 3 Odd signs on top lines | count right, meaning wrong: only fancy tall signs | 47 against 11; others 18 against 23 |
| 4 Repeats 1.34 against 0.59 | holds with limits | 1.32 [0.96, 1.72], 1.38 [1.08, 1.71], 0.54 [0.27, 0.98] |
| 5 Line starts differ from the line above | holds; star figure is wrong | plants 0.32, bathing 0.50, stars 0.74 |
| 6 Dips do not break the thread | nothing was tested | no thread found on these pages |

**1.** First fifth minus last fifth: plants +0.18 [0.05, 0.32], stars +0.25 [0.09, 0.41], bathing +0.30 [0.06, 0.54]. All three readings agree.
- Last lines of paragraphs have much shorter words (0.4 to 0.8 signs). That is a stronger effect than the page.
- Top to bottom with line number in the paragraph, last line, place in line and words per line held equal: plants +0.06 [-0.12, 0.29] (IT -0.01, RF -0.04), stars +0.40 [0.20, 0.60], bathing +0.57 [0.27, 0.89].
- On plant pages words shorten down the paragraph (-0.03 a line). Page and paragraph are nearly the same thing there, so the two cannot be told apart well.
- Plant pages in style B: +0.12 [-0.09, 0.32], not shown.

**2.** pace.py leaves out all paragraph top lines, so it leaves out the first line of every page, where a slow start would show most.
- Page's first line against later paragraph top lines, words found on no other leaf: stars +8.9 points [2.5, 16.1]; still +8.2 [1.4, 15.6] without p/f words; same in IT and RF.
- Other pages: +5.0 [1.3, 9.0], but gone without p/f words (-0.6 [-5.1, 3.5]): there it is the dressed-up top line.
- I looked at this after the main tests, in several cuts. It is a lead. It may be dressing up or headings, not slowness.
- Lines other than top lines: no difference in rare words, new words or echo. Ranges are 3 to 10 points wide on each side, so small effects are not ruled out.

**3.** I sorted the numbered signs by what IT and RF read at the same spot. Where they read k, t, p, f, the sign is a fancy tall sign.
- Fancy tall: 47 on top lines, 11.1 expected, ratio 4.23 [3.54, 5.03]. Against words with p or f on the same page: 47 against 46.4, ratio 1.01. They sit just where p and f sit.
- All other odd signs: 18 against 22.7, ratio 0.79 [0.44, 1.15]. The letters alone 12 against 12.0. Moving the doubtful clusters to this group changes little (c3_strict.txt).
- "Less often low on the page" fails: top third 32 against 45.6 is as low as bottom third 31 against 46.8. Without top lines in the draw: 0.91, 1.26, 0.86 down the page, all ranges include 1.
- Holds: non-tall odd signs end lines twice as often as chance, 25 against 12.0 [1.35, 2.91].
- Grouped: b is 12 of 15 in style A plants, x is 14 of 22 on scribe 3's star pages and absent from scribe 1.

**4.** Plants 1.32 [0.96, 1.72]: range touches 1. Stars 1.38 [1.08, 1.71]: firm. Bathing 1.02 [0.73, 1.31]. IT and RF agree.
- It is not a liking for repeats. Against the same line shuffled: 1.04, 0.97, 0.80. The same words gather in the same lines; words two apart repeat as much on star pages (1.60).
- Volunteers: 0.54 [0.27, 0.98]. One writer supplies 11.0 of 57.8 expected; without them 0.64 [0.34, 1.09]. Words of 3+ letters 1.05 [0.46, 1.82], without each page's 3 commonest words 1.26 [0.62, 2.15]. So they avoid doubling favorite small words; more is not shown.
- The gap between book and volunteers is real for plants [0.21, 1.27] and stars [0.33, 1.26], in ratio points. Not shown for bathing [-0.02, 0.89].

**5.** Plants 0.32 [0.22, 0.42], bathing 0.50 [0.36, 0.62], stars 0.74 [0.57, 0.91], plants in style B 0.61 [0.37, 0.88]. Same in IT and RF.
- **Bug:** measure.py removes top lines and then treats the lines on both sides as neighbors. Star pages have many short paragraphs, so 0.94 is too high. With shuffling inside paragraphs: 0.85 [0.71, 0.98].
- Mostly q (0 of 18.1) and o (1 of 37.0) in style A plants. d and y avoid less; s shows none.
- Not strict turn-taking: two lines up is at chance in plants (1.09), above it on bathing pages (1.33 [1.18, 1.49]).
- Known before here (0.37 in battle/round3/attack_pages), not new.

**6.** On these 15 pages the next word is no more like the last than chance: +0.27 points [-1.39, 1.56]. A thread that cannot be seen cannot be seen to break.
- Dips are guesses: 56 big jumps darker, but also 45 big jumps lighter. The lean is right (skew 0.61 [0.21, 1.11]), most "dips" may be noise.
- After a dip -0.4 points [-9.2, 8.1] by redrawing pages. Only a change of about half the usual likeness (17.8) would show.
- Star and bathing pages only.
