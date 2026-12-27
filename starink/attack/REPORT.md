# Attack on the star-ink result
2026-12-26, Opus 5.6, independent check with own pixel code and own statistics.

**The link is real and I could not break it. Its meaning is weaker than the label "yes, drawn as the text was written".** A star follows only the first one or two words beside it. It does not follow the rest of the line, or its whole entry.

## Problems found
1. **The 20 pages are not unseen.** Astra had already measured ink on every star and word of all 23 pages (`sheet_survey/turn/INK_RUN.md`). Leaving out f104v and f115r, with paper brightness and page slope removed, Astra got -.010 and -.029 for star against whole entry. FINDINGS.md only says it did not compare with those numbers.
2. **The two results fit together, and that narrows the claim.** With the new measure, star against its whole entry is +.035 (p .29; my pixels +.014, p .42). Star against all words of the nearest two lines is +.065 (p .15; mine +.076, p .11). Words 4 to the end: -.026 and -.020. The gap between words 1-3 and words 4-6 is +.22 (pages resampled +.05 to +.40).
3. **That does not settle writing order against margin wear.** Word 1 of the same lines hardly follows words 4-6 either (+.07, p .15).
4. **The place-or-time check is "cannot tell", now with a power figure.** 32% at a true r of .10, 52% at .15, 81% at .20. Even word 1 of those same entries reaches only +.11 (p .10).
5. **The slide test is slightly generous** for smooth series: 6 to 9 false alarms per 100 at the .05 level. At this size it does not matter: smooth unlinked series reach .226 about 1 time in 1,000. So quote "about .001", not .0005.
6. Part of the link is slow drift down the page: r falls to +.17 (p .007) with a cubic curve removed.
7. The 2004 photos rule out a camera effect. They show the same ink, so they are not a second sample.

## Attacks that failed
| Attack | r | p |
|---|---:|---:|
| Helper's numbers, my statistics | +.226 | .0002 |
| Words from another page at the same height, as the null | +.226 | .0001 |
| Steps from star to star against steps in the words | +.202 | .001 |
| My pixels, skin taken outside the star, star and word pixels kept apart | +.227 | .0002 |
| Star tips only, away from paint | +.234 | .0005 |
| Red light (paint matters least) | +.198 | .001 |
| Only the 230 stars that touch no word box | +.231 | .0002 |
| Skin and stroke width out | +.222 | .0005 |

- **Rings:** 24 random stars viewed (`rings.png`). The marked points sit on the outlines. A few stray points fall on stains, neighboring letters or the gutter.
- **Word boxes:** 8 pages viewed (`boxes.png`, `boxes2.png`). The refit sits on the words. The stored map is plainly off on f103r, f106r and f116r. I did not check the other seven pages on the helper's list.
- **Text control:** passes. Ink does vary inside pages.
- **Page level:** +.63 to +.69 on the 20 pages, with or without skin removed. Pages share sheets, so its p value is only a guide.

## Safe to publish
- "On 20 pages, margin stars are darker where the first words beside them are darker (r = 0.23, p about .001)."
- "The link is limited to the first word or two. We found no link with the rest of the line."
- "It is not explained by skin brightness, paint or the camera."
- "Writing order and wear along the margin both remain possible."

## Not safe
- "The stars were drawn with the text."
- "Fresh" or "unseen" pages. Say "pages where an earlier test found little".
- "Confirmed by a second set of photos" without adding that it is the same ink.

Count: about 60 correlations printed, mostly the same link measured in different ways.

Scripts: `own.py`, `test.py`, `more.py`, `entry.py`, `whole.py`, `view.py`, `boxes.py`, `boxes2.py`. Every variant run is printed in the .txt files.
