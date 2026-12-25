# The wheel idea, free of page order. Protocol
Written 2026-12-24, before practice and before any Voynich shape was looked at. Seen before: the published totals in ../../pixels (how much pages differ, and that style, place in book, page and sheet all carry some of it).

**Units.** Paragraph text only (no labels, rings), without paragraph top lines and without the first and last word of a line (they have habits of their own). Pages of 30+ such words. ch sh cth ckh cph cfh are single signs.
**Groups (5).** Scribe 1 style A; scribe 2 B; scribe 3 B; scribes 2+3 B; all pages.
**Features.** Per word: first sign, last sign, signs contained, sign pairs contained, long word; those in 3 to 97% of words. Made independent of each other (whitened on words), averaged per page, reduced to the 4 main directions of page difference (6 for test 2). Page order is never used.

**Test 1, ring.** Shapes fitted to the cloud of pages, each with its own free noise in every direction: closed RING (evenly filled), against plain CLOUD, LINE, open ARCS of 180 and 270 degrees (horseshoes), and 2 or 3 CLUMPS. Fitted on 4/5 of the sheets, scored on the pages of the left-out sheets. Score = ring minus the best of the others (log-likelihood).
**Test 2, returning settings.** 4 to 10 clumps minus the best of cloud, line, arcs, 2 or 3 clumps, scored on left-out SHEETS, so a setting counts only if it returns on other sheets. Number of states = best scoring number of clumps. Descriptive: "twin" score, how well a page's best match on another quire (chosen on odd lines) matches on even lines, as a share of the page's match with itself.
**Test 3, order of families.** Only means something if test 1 passes, because any two-way spread gives families different peaks. Opposition index (1 = pure see-saw, 0 = evenly round the ring) and whether family peaks keep their order between two halves of the sheets.

**Pass mark.** 10 looks (5 groups x 2 tests), so 0.005 each: (a) score above every one of the no-cycle practice cases' 99.5% point (and above 0), (b) p <= 0.005 against 400 fakes made from the best non-wheel shape fitted to the Voynich group itself, (c) ZL and IT both. Then: does it survive removing picture kind; do the states merely repeat sheet, scribe or picture kind.
**Practice.** Real page sizes and sheets; real words drawn from the group's pooled list, tilted. Total page-to-page difference set to the Voynich group's own total (one number). Cycle share 30, 50, 70, 90%, the rest random page changes and drift. Smooth wheels of 4, 7, 12, 28 settings, wheels whose settings are unrelated (4, 7, 12); step every page, every sheet, irregular; sheets in order and shuffled. No cycle: drift, page-wise random, two styles, gradient with families that rise and fall in turn (makes a horseshoe), real books, copy-and-change text, letter chain, Naibbe.
**Failure.** A group in which no plant up to 90% is found 80% of the time is blind: no verdict. If controls ring in more than 1 in 20 at a mark of 0, the mark moves up to their 99.5% point; if plants are then lost, the test failed.

## Amendment 1, after a 54-text trial on made pages (trial.txt), before full practice and before any Voynich shape
- A bendy open road can be imitated by many clumps (gradient case scored +200 for "states" on all pages). A five-term bendy open curve joins the rivals in test 2.
- "All pages" mixes styles A and B, which gave two copies of everything. Each style's own mean is now removed first.
- Smooth wheels of only 4 settings look like 4 clumps, not a ring; they belong to test 2. A wheel counts as found if either test finds it.
- Practice has about 150 no-cycle cases a group (75 for all pages), so the mark is simply the largest of them. An extra case, clumps following the real picture kinds, is reported on its own: it is an ordinary cause that test 2 cannot tell from a wheel without the picture-kind check.
- Practice uses ZL page sizes and words only.

## Amendment 2, while practice runs, before any Voynich shape
- Voynich scores are the median of 5 ways of dealing sheets into fifths (practice uses one).
- The 400 fakes (b) are only run for a group and test that passes (a); a score below the mark is a "no" already.
- Added group: scribes 2+3 in HALF pages (upper and lower lines apart), with its own practice. 12 looks, so 0.004 each. Scribe 1 half pages are too short (about 25 words).
- Added after-check: the same wheels put into the REAL pages (each page's own words redrawn with a tilt), to see that the real pages' own shape does not hide a wheel.
