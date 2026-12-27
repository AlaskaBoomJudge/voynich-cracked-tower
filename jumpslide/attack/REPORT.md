# Attack on "Jump or slide?" (2026-12-26, Claude Opus 5.6, second worker, own code)
**Short answer: the fade in the long pages and the page jump in the A plant pages stand. "Slides" is too strong a word, the bathing jump is mostly not a page jump, and "no sign of the side" is wrong for the A plant pages, where there is a weak sign.**

My method: no pieces. Every word is compared with every other word of its sheet, at the true line distance, counted straight through the page turn. Planted worlds are shuffled Voynich words with the six choices made anew. I ran the first worker's own measure on the same worlds.

## What failed first
1. **"Slides" is not shown, only "changes along the page."** A new key at random lines (on average every 25) gives the same curve as a smooth drift: 2.9, 2.0, 1.4, 0.9 against 2.9, 2.0, 1.3, 1.0. Both fire the fade test 34 of 34 times. The "many choices at one spot" test cannot separate them (it fires 47% against 12%, and 9% against 3% with a sheet key on top). So a key that changes inside pages, at places we do not know, is still open.
2. **Bathing jump: mostly not a page jump.** The +3.75 compares only the foot of the front with the head of its back. But foot and head of one and the same bathing page are also unlike (0.8). Whole front against whole back differs by only +1.0 (p .03 / .06). A key per page of matched strength gives +4.4, and one that holds half the flavor +2.3 (0 of 40 came as low as the Voynich). At equal line distance the jump is +3.2, p .47 / .38. A page or side key that strong would have fired there 76 to 91% of the time.
3. **Side of the sheet: the pooled "no sign" hides the plants.** In plants A the two pages of one side are more alike than front and back of a leaf: +2.0, p .026 ZL, +2.2, p .015 IT2a. The outer sides carry it (p .011 / .002), the inner sides do not (p .19 / .16). A key per side should show on both. It is a follow-up in one of five sections, so times five it is .13 / .08. Weak lean only.
4. **At equal line distance the overall jump is thin:** p .04 / .03 before correction, and .08 / .08 when both words stand in different paragraphs, as they always do across a page turn. In plants A alone p .12 / .10, though the test catches a half-strength page key 91% of the time.
5. **Fixed table, plain book:** real books with every word swapped for one fixed Voynich word also fade: the first worker's test fires on 41%, mine on 82%. None of 34 faded as much as the Voynich. The fade is not proof that the system changed, only its size speaks for it.

## What held
| Attack | Result |
|---|---|
| Fade, long pages, equal line distance | p under .001 in both readings; stars p .016 (the lowest possible with 6 sheets), bathing .031 (lowest possible with 5) |
| Fade with equal words left out | still p under .001 |
| Fade only between different paragraphs | p .001 / .001 |
| Fade beyond the next piece (2 steps against 4 or more) | p .03 / .02 with 5 pieces, .002 / .001 with 6 |
| Fade without any one of the six choices | p under .001 each time; five of six choices show it alone |
| Plants A, whole page against its other side | +3.4 / +3.7, p .001 / .001 |
| Plants A jump, equal sheet weights / worst sheet left out | p .010 / .018 (ZL) |
| Plants A jump, two or three lines dropped at the inner cut, for the missing title lines | p .02, then .07 / .08 |
| Only words both transcribers read alike (63%) | jump p .002 overall, plants A .006; fade .001 |
| Stars, page turn | no jump: +2.4, p .31. A page key holding half the flavor gives +15 and fired 97% of the time; 0 of 34 came as low as the Voynich |

- Plants B: 5 sheets, one (F3) is far above the rest; whole-page p .09 / .13. Cannot tell. Jars: three sheets, blind.
- One steady key per page, side or sheet alone: none of 136 planted books faded as much. Agreed.
- Key against copying: agreed, cannot tell.
- In plants A, words of one paragraph are more alike than words of different paragraphs at the same distance (p .01 / .008), but plants B lean the other way. A fresh start at a paragraph and at a page may be the same thing there. Cannot tell.

## What this means for "a new key per side"
- **As the only thing going on: out for the long pages.**
- **As one part among others, stars and bathing: unlikely.** A side key holding only a quarter of the flavor showed 95% of the time in the long pages, and 0 of 40 runs came as low as the Voynich (+0.2 against +1.2).
- **Plant pages: open.** Plants A lean toward the side, on outer sides only. Plants B do not. It needs a new test written beforehand, but there are no new plant pages to test on.
- This holds for keys that move these spelling choices. A key that leaves them alone would be invisible.

## Safe sentences
- Inside the long star and bathing pages, spelling flavor changes along the page; we cannot tell a smooth slide from new starts at unknown places.
- In the A plant pages, front and back of a leaf differ in flavor more than the two halves of one page do.
- In the star pages we see no break at the page turn, and a strong one would have shown.
- A steady key per page, side or sheet alone does not fit the long pages. Whether any cipher is involved, we cannot tell.

**Not safe:** "flavor slides"; "it jumps in bathing"; "there is no sign of the side" without naming the sections; "plants jump and stars do not" as a proven difference.

## Limits
- All planted strengths depend on my simple worlds: every key moves all six choices at once, on shuffled words. Real keys may differ.
- ZL and IT2a read the same pages. A habit shared by both transcribers cannot be ruled out.
- I looked at about 700 Voynich p values, uncorrected, many of them near copies. I designed the whole-page and side tests after seeing the first results.

Files: core.py (measure), a_voynich, b_known and b_report (planted worlds), c_jump (first worker's pieces taken apart), d_whole (whole page and side, with power), e_side (plants A), each with its .txt.
