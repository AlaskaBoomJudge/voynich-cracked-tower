# Attack on the f116r switch: the numbers
2026-12-26, Claude Opus 5.6 (skeptic). Own reader and own code (base.py, model.py, p0 to p7). Outputs are in the .txt files.

**Verdict: the switch is real and very unusual, but "a separate piece of writing" is not supported.** Two habits change: t almost vanishes, and -edy gives way to -ey. When both are taken out, the lower part differs from the upper part no more than halves of other pages do.

## Bugs and weak spots first
- **No counting bug.** k v t 76:77 to 76:9, -edy v -ey 58:45 to 9:51, G 42.9 after line 28, 41.9 at 30/31, next page 24.6 (f52v). All repeat. IT2a agrees. The RF reading is a little weaker: 74:11 below, G 37.6, best cut after line 23.
- **The paragraph-order test (p .042) cannot say much.** Only 7.1% of the orders put paragraphs 7 and 8 together at one end, so p can hardly go far below .04. Do not read it as weak evidence against the switch.
- **Shuffled lines are too kind.** Lines near each other are alike, so p .0002 is overstated.
- **Whole-page likeness in run.py allows end pieces of 8 lines.** Its top page, f84v after 42, is a tail of one-word lines. With 15+ lines each side f84v leaves the top 8, and f116r is 4th of 41, not 17th of 51.
- **The place and the choice of k/t were seen before the test.** No correction fully repairs that.

## 1. How rare
Models fitted on the whole book, with page, paragraph and line spread, drift and self-copying. "Any page" already covers all pages and all cuts.

| Model (f116r included in the fit) | this page | any page in the book |
|---|---:|---:|
| Paragraph and line spread | under .0003 | .005 |
| Drift from line to line | .0003 | .028 |
| Self-copying with a fading memory | .0008 | .018 |
| Everything together (best fit) | .0008 | .056 |

- With f116r left out of the fit, any page gives .005 to .018. The models get the other large changes about right.
- Eight choices were scanned. Times 8, k/t alone is **not** safe: about .04 to .44.
- **-edy/-ey alone is not rare**: any style B page .15 to .42. f114v has a bigger one (43.5 against 30.3).
- **Both at one cut is the strong point.** The smaller of the two G's is 30.3 on f116r. The next page has 11.0. Models give any page .001 to .026, depending on how closely the two habits are tied. The pair was picked after seeing it.
- Real paragraphs: largest of 436 neighbor pairs (25.8, next 18.9), largest of 386 cuts at paragraph starts (41.9, next 16.9).
- 20-line stretches: k share .894. No other star stretch reaches it (range .350 to .837). Outside the star section f83v and f77v do.

## 2. Sharp or a slide, and where
- k/t: lines 22 to 32 all fit (95%). -edy/-ey: 27 to 32. Line 30 fits both, and cannot be singled out.
- **Sharp or slide cannot be decided.** A step gives G 43.5, a slide over about 13 lines 46.4. A straight slope over the whole page is worse (34.2).
- An early start is possible, not shown. k v t is 10:19 in lines 18-22, 28:14 in 23-30, 76:9 below. A cut inside lines 1-30 has p .23. -edy/-ey shows no early start (17:15 in lines 23-30).
- Paragraph 8 is like 7: k v t 20:4 and 56:5 (p .26), -edy v -ey 0:12 and 9:39 (p .18).

## 3. One change or two
- **Two habits, not one word swap.** Both changes remain in separate words: k/t in words without -edy/-ey G 27.6; endings in words without k or t G 23.0.
- They are loosely tied in the rest of the book. k goes a little with -ey inside a word (odds ratio .71 on the other star pages) and next to the word before (z 3.6). Five-line blocks in style B: r .21. Whole paragraphs: r .07, not significant.
- **Elsewhere they mostly change alone.** f114v: endings 43.5, k/t 0.0. f114r: k/t 16.9, endings 0.2. f106r: endings 18.2, k/t 0.1. f107v: endings 19.5, k/t 4.0 (p .08).

## 4. What else changes
- 74 measures, corrected together: only t, d, "ot", "te", -dy and -edy pass. All are the same two habits.
- With 5-line blocks nothing passes, but that test has little power with ten blocks.
- ch/sh leans to sh (sh share of signs .030 to .048, p .03, .81 corrected). The word Sey goes from 4 to 13.
- Word length, number of different words, new words, repeats and words per line: no significant change. 13 uses of one word is high (p .007, uncorrected).
- Not changed: -aiin/-ain, -ar/-al, -or/-ol, q-, l-. The counts for -or/-ol are small (39), so only a big change would show.
- Whole text, letter pairs: z 6.7 as is, 4.0 with k=t, **1.7 (p .05) with both habits removed**. Then f116r ranks 19th of 41 pages.

## 5. A star page flavor?
- Nearest pieces: f111v, then the upper half of f116r, then f103v. With k=t the upper half is the nearest of 135 pieces.
- In the two habits it is outside the range of all other star stretches: k share .894 (others up to .837), -edy share .150 (others from .216).
- In all letter pairs it is far out but not outside: 2nd farthest of 72 pieces, 6th with both habits removed. f108v is farther.

## 6. Fakes
- Star layout, 880 pages per program. Kestrel's largest k/t change is 16.3, our pen 27.1, the skribe 24.2 to 29.2, E3 as published 23.2.
- **Two fakes do reach 41.9, on one page each of 880**: E3 refitted (54.3) and the open Jackdaw (49.5).
- Both choices at one cut as large as f116r: one page, by Astra's raw model, among all fakes. So such a switch can come from a program with a drifting taste, but rarely.
- The photocopier is a copy of real pages and does not count.

## So
**Holds:** the counts, the rank, the unchanged signs, and that both habits turn close to the end of the stars.
**With limits:** "at 30/31" (22 to 32 for k/t), and rarity after fair correction.
**Not supported:** a separate piece of writing. A change of habit, model, mood or day explains the numbers as well.
**Not checked:** ink, hand and spacing on the scan; line-by-line readings against the image; fits where the hidden rates of the two choices are estimated jointly.
