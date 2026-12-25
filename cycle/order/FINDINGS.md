> **CHECKED: holds with limits. [../FINDINGS.md](../FINDINGS.md) replaces this text where they differ.**

# Does the spelling come back in order? (2026-12-24, not attacked yet)
**No return was found, in the pages or in the star list. That counts against a steadily turning page wheel only if the sheets are bound in the order they were written.** With sheets out of order the test is nearly blind. The zodiac circle cannot be tested with the pages that survive.

| Part | Did practice work? | Voynich, chance after all looks (ZL / IT) |
|---|---|---|
| Pages: return after 3 to 40 pages or 2 to 20 leaves, 772 / 764 looks | Yes | 0.50 / 0.59: nothing |
| Star list: 7, 12 or 30 entries | Yes, on few runs | 0.48 / 0.44: nothing |
| Zodiac: element, mode, day/night signs | Only for a total effect | 0.88 / 0.94: nothing |
| Zodiac: circle against line, ruling planet, two pages of one sign | **No, not scored** | - |

ZL and IT are two readings of the same pages, not two confirmations.

## Pages
- 179 pages of scribes 1, 2 and 3, each scribe and style compared only with itself. Same leaf, sheet, quire, side and slow drift were allowed for. Four ways of counting were tried: pages, leaves, the scribe's own pages, and sheet by sheet.
- **What we would have seen:** a wheel moving evenly in book order and causing a quarter of the page-to-page difference: 20 of 20 for 7 pages, 18 of 20 for 12, only 9 of 20 for 28. At half the difference, 20 of 20 for all three. At a tenth, mostly missed.
- 7, 12, 28, 29 and 30 pages show nothing. The strongest single look is 12 of scribe 2's own pages (0.004 alone in ZL), which is ordinary among 772 looks and loses first place when any of seven quires is left out.
- **Sheets out of order:** with sheets shuffled inside quires, a full-strength cycle was found in 5 of 20 (12 pages) and 10 of 20 (28 pages); shuffled through the book, 1 of 20. Steps certain whatever the binding are front to back of a leaf and the four pages of a quire's middle sheet. No cycle of 4 or more pages can come round inside those, so **nothing useful is left** if the order is wrong.
- **Uneven turning** (0, 1 or 2 notches a page): found in about half the runs, even at full strength. Turning 5 notches a page was found every time.
- Two pages cannot be told from front and back, and was not tested.

## Star list
- 285 paragraphs (284 in IT), the parts before and after the lost sheet kept apart. A cycle causing half of the difference was found in 29 of 30 runs, a quarter in 22 of 30. Shuffled sheets or uneven steps mostly hide it.
- This says nothing about whether the list had 365 or 360 entries, only that spelling does not turn with 7, 12 or 30 of them.

## Zodiac
- **Circle or line cannot be decided.** Only 9 pairs of panels lie far enough apart to "close the circle". Even with no word noise at all, a true circle beats a bent gradient only 13% of the time. Sign order is also page order, so sign, place in the book and foldout cannot be separated.
- Elements, modes and day/night would show in 80 to 90% of cases only if they made *all* the difference between panels. At half, almost never. So this is weak evidence against them.
- The known change in the labels between Cancer and Leo is one step, not a cycle, and falls where the foldout turns.

## What this does to the idea
- Counts against: one setting per page or leaf, advanced evenly in the present page order; and a 7, 12 or 30 step cycle through the star list as bound.
- Still open: sheets written in another order, uneven or free turning, a setting changed inside pages, effects below about a quarter (half for about 28 pages), and scribes 4 and 5, whose other pages were not tested.
- The page jump found earlier stands, but gets no support here as a turning wheel.

## Checks
No-cycle texts (drift, wandering, random pages, two styles, real books, copied text, letter chain) rang in 7 of 320 page runs and 1 of 160 star-list runs, so the test is on the strict side. The first version rang too often on one of these; it was repaired before the Voynich was scored (see the log in [PROTOCOL.md](PROTOCOL.md)). Leaving out any one quire changes nothing.
Output: [voynich.txt](voynich.txt), [pages](practice_pages.txt), [one scribe only](practice_pages_one_scribe.txt), [star list](practice_stars_first.txt), [zodiac](practice_zodiac.txt), [circle](practice_zodiac_circle.txt). Code: lib.py, pages.py, stars.py, zodiac.py, score.py.
A web search found no earlier test of a return after a fixed number of pages. The 365-entry idea for the star list is old (Tiltman, as reported on ciphermysteries.com).
