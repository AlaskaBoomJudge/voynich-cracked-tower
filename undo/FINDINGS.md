> **CORRECTED after an attack (undo/attack/REPORT.md). Read this first; the text below is the first report and claims too much.**
> Safe: line-first words differ from mid-line words at their start, mostly in the first two signs. Many look like an ordinary word with d, s, y, t, p (or o) in front, and plain ch/sh words are scarce there. Mid-line words have the same build, less often. **We cannot tell whether a sign was added or such words were preferred.**
> - Fair control (words unknown as written): 71% become known v 56%, +14 [+7, +23]; IT2a +13. Fakes that only PREFER such words give +13; fakes with signs really added +20. Matched on the next sign too, the gain is gone (-2 [-11, +9]).
> - Paragraph openers: no better than control (+0 [-19, +16]). Line ends: no gain.
> - Share with an added sign: about 40% IF signs were added; the honest floor is 0. The "at least 41%" and "83%" below are how much the first-sign mix differs, not proof of added signs.
> - Once-only words removed beyond chance: about 0.8% of them. Not words broken across lines, not the join rule, not line wrapping as such (four books).
> - layers/FINDINGS.md already had much the same effect.

# Are odd edge words changed ordinary words? (owner's idea, 2026-12-24; first report, attack pending)
Earlier work: see plain/FINDINGS.md, last point. The added-sign idea is NOT new.
edges.py/.txt, pic.py -> edges.png. Scribes 1-3, lines of 5+ words, ZL. Fixes learned on half the sheets, judged on the other.
- Difference from inside words sits at the OUTER side: first word of a line first sign 22.3, last sign 2.0; last word of a line first sign 5.4, last sign 9.6; paragraph opener first sign 65.3, last sign 1.7.
- Fix learned for line starts: drop d, s, y, t, p. Touched words that are real inside words 54% -> 83%; same fixes on inside words with the same first sign 72% -> 78%. All line starts 62% -> 79% (inside words 82%).
- Paragraph openers: drop p, t, k, f: 12% -> 57% (control 45% -> 74%); all 16% -> 55%.
- Line ends: weaker. m > r, drop d, g, s: 40% -> 62%, but control 46% -> 66%, so no more than any word gains. m itself remains a line-end sign.
- The added sign suits what follows: y, d mostly before ch, sh; s before a, o (examples only).
## Does the first word predict its page? (openers/predict.txt, letter.txt)
Pick the page out of same scribe, style, picture kind (50 = luck): first word 54.0 +-4.4 (55.4 without the tall letter), any other top-line word 59.5 +-2.5, any body word 57.4 +-2.0, five body words 64.7, ten 69.9. Pages opening with the same tall letter are not more alike (z -1.5). Blind to keys that work without making bodies look different.
## Is every line-first word changed? (owner's claim; all.py/.txt, NOT attacked)
- At least 41% of line starts and 83% of paragraph starts must differ in the first sign from the inside mix. A floor: swaps that cancel out are not seen.
- Undoing only the surplus d, y, s, t, p at line starts gives back nearly the inside mix of first signs (distance 19.2 -> 3.0; paragraph starts 65.9 -> 8.8). Which signs to drop was fitted, what appears underneath was not.
- It is selective: at line starts words in a (5% inside -> 0%) and ch (20 -> 4) nearly vanish, sh (9 -> 6) and o (22 -> 16) thin out, q (18 -> 16) hardly changes. Overshoots a (12), undershoots ch (13).
- So "all" fits paragraph starts nearly, not line starts.
## Added sign, or another way to draw a letter (a capital)? (owner's idea; swap.py/.txt, NOT attacked)
- **First words: added, not swapped.** At line starts bare ch- words fall 16.2 points while words with another sign before ch fall 0.1; bare a- 5.0 against 0.4. Paragraph openers in p-: 8% real inside words as written, 65% with p dropped, 19 to 23% with p read as k, t, ok, ot, qok; t-: 31%, 67%, 31 to 34%. Shorter strings are likelier to be words, so the gap is somewhat flattered.
- Cannot tell apart: "a sign added before ch" and "a fancy ch drawn as p+ch".
- **Rest of paragraph top lines: partly a swap.** Per 100 words p 0.7 -> 12.3, f 0.2 -> 4.0, k 31.8 -> 23.3, t 14.2 -> 16.9; cph+cfh 0.4 -> 2.7, cth+ckh 5.8 -> 3.0. f words real 12% -> 52% read as k; p words 30% -> 58% read as k, 55% as t, 48% left out. p and f as forms of k and t is an old idea, not checked against the literature here. Rises (15.4) exceed the net fall of k and t (5.8), so a swap alone does not cover it.
