> **CHECKED: holds with limits. [../FINDINGS.md](../FINDINGS.md) replaces this text where they differ; the 'smallest wheel we would catch' table below is mislabelled (its planted wheels had the wrong size).**

# Do the pages lie on a wheel? No sign of it (2026-12-24, not yet attacked)

**Idea.** If a turning wheel set each page's spelling, pages should form a closed ring, or fall into a few settings that come back in other parts of the book. Page order was not used. Plan and changes: [PROTOCOL.md](PROTOCOL.md). Code: [ring.py](ring.py), [voynich.py](voynich.py).

**Result.** Nothing passed, in either transcription (ZL and IT are two readings of the same pages). A score above 0 would favour a wheel; the mark is the best score any text without a cycle reached in practice.

| Pages | Ring: ZL / IT (mark) | Returning settings: ZL / IT (mark) |
|---|---|---|
| Scribe 1 (105) | -9 / -9 (0) | -16 / -27 (49) |
| Scribes 2+3 (74) | -9 / -12 (8) | -35 / -44 (75) |
| Scribes 2+3, half pages | -33 / -35 (0) | -88 / -52 (133) |
| All pages, styles A and B evened out (191) | -16 / -11 (1) | 1 / -21 (189) |
| Scribe 2 or 3 alone | too few pages to judge | too few pages to judge |

These are middle values of 5 ways of splitting the sheets. One of the 5 splits for scribe 1 favoured a ring (+23 ZL, +4 IT); the other four did not.

**1. Ring, line or horseshoe?** None clearly. A shapeless cloud, or a cloud with a slight lean, does about as well as anything. No clean horseshoe either.

**2. Do settings return?** No sign. For scribes 2+3, a page's best match in another quire is only about half as alike as the page is to itself (0.48; made wheels 0.69 to 0.94, no wheel 0.38 to 0.77). Pages on the same sheet match better (0.68 to 0.74). For scribe 1 the distant match is closer (0.75 ZL, 0.68 IT), inside the range of made wheels. That drops to 0.61 and 0.55, ordinary values, once plant pages and jar pages are evened out. The number of settings cannot be estimated, as no set of settings won.

**3. Do word families peak in turn?** No sign. This only means something on a ring, and there is none. The two main directions of change are also less even (0.34 for scribe 1, 0.15 to 0.17 for scribes 2+3) than in made wheels (mostly 0.01 to 0.16; 0 = evenly round). Family order does repeat between halves of the sheets, but it does so just as well in texts with no wheel.

**Ordinary causes.** What there is looks like what was known: same-sheet pages alike, picture kind, slow change. Evening out the picture kind did not uncover a ring.

**Practice** (about 1,600 made texts, [practice_summary.txt](practice_summary.txt))
- The ring test tells a ring from a horseshoe: texts with no cycle (drift, random pages, two styles, horseshoes, real books, copying, letter chain, Naibbe) scored above 0 in 0 to 3% of cases. Shuffling the sheets did not matter.
- The returning-settings test is weaker: no-cycle texts, real books included, often look like repeating settings. The marks had to be high.

**Smallest wheel we would catch**, with the real pages' own differences in the background ([inject2.txt](inject2.txt)):

| Wheel's share of all page-to-page difference | Smooth wheel, 12 settings | 7 unrelated settings |
|---|---|---|
| 90% | 70 to 100% found | 90 to 100% found |
| 70% | 40 to 70% found | 0 to 20% found |
| 50% | 0 to 10% found | 0% found |

So this counts against a wheel that causes **nearly all** of the page-to-page change. It does **not** rule out a wheel behind half of it or less.

**Limits**
- Wheels with only 4 settings are caught poorly, even at 90%, apart from scribe 1 and all pages.
- Scribe 2 passed first practice only just, and failed once the real pages' own differences were put in the background, so it gets no verdict.
- A first way of planting wheels in the real pages (redrawing each page's own words) found almost none, 1 of 96. It adds a lot of noise. The second way, in the table, was added after seeing that and after the Voynich result.
- A wheel that turns within a page, word by word or line by line, would average out and be missed. So would one that changes the order of words, not their spelling.
- Only spelling habits of paragraph words were used: no labels, ring texts or zodiac pages.
- The scribe 1 picture-kind check was done afterwards.

No reading is proposed. This is no evidence for a wheel, and only moderate evidence against a strong page-by-page one.
