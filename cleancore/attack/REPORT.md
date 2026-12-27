# Attack on the clean core
2026-12-26, Claude Opus 5.6, own builder and own measures (build.py, meas.py, two.py). The yardstick texts come through the builder's loaders.

**Answer: the core is sound and seven of the eight survivors hold. Number 5 has to be worded down. For 10, "absent in full too" is not supported: the test is nearly blind.**

## What fails first
1. **"Two apart shrinks, so part of it comes from the edges" falls.** With words shuffled only among the same places in the line, full and core agree: ZL letters 31.0 and 31.9%, ZL units 29.4 and 27.5%, IT2a letters 32.6 and 37.6%, IT2a units 30.5 and 31.9%. Under the builder's page shuffle I also get the drop (units: below all 30 of my thinned texts), so it comes from the comparison.
2. **"Two apart" as something special: cannot tell.** Mostly it is result 1 again. Shuffled inside a tenth of a page it is 12%, not 32%; inside the line 7.7% (p .035, misses after correcting for ten). My thinned full text reaches p .005 there in only half the draws, so a miss says little. Two apart beats one and three apart clearly in IT2a, not clearly in ZL.
3. **10: the test is nearly blind.** I gave EVERY rare word in a dealt core a fixed partner; my version of the measure found it 48% of the time (28% in full). It sees big groups only (all rare words in groups of 5: 98%). Real score against dealt words: p .060 core, .010 full. "Not there, before or after" is too strong.
4. **8 is not about foot and head.** Every pair of neighboring thirds on a star leaf is as alike (.38 to .45) as front foot and back head (.44). The leaf simply runs on. Fakes do it too: all three self-copier texts and one of three skribe texts pass 8 in the builder's own core table, which the summary leaves out.
5. **7 in B plants comes from comparing across quires and scribes.** Against other sheets of the same quire the gain there is +.02 (only 4 sheets, so cannot tell). It holds in A plants, bathing and stars.

## The core itself
- My builder: 18,026 core words, theirs 18,028. All 3,708 ZL lines agree except six, all on f34r: the column-gap mark `<~>` was dropped and two words glued ("chckhyoltchedy", "arykeed" are in the core and are not real words). IT2a: identical. No effect on any result.
- Read by eye against the raw file, about 12 lines each: f1r, f34r, f78v, f88r, f105v. Only f34r is wrong.
- No pair in the core is counted across a cut word, a drawing or a line break.

## The ten rows (core; ZL letters unless said)
| Row | My number | Hardest checks | Verdict |
|---|---|---|---|
| 1 Like words crowd | +9.0% | place in line held +8.8; same heights on other pages of the sheet: +29% within 10 words, falling to +4% beyond 160; each sheet left out: 8.1 to 9.0 | **Stands** |
| 2 End and next start | 232 | inside the line 223; second and next-to-last words, second line and last line of paragraphs also cut 232; doubtful spaces out 186; 45 of 45 sheets | **Stands** |
| 3 sh before q | .74 | inside the line .60; last letter of the first word held .62; harder cut .56; 0 of 7 more fakes | **Stands** |
| 4 Lengths | .157 | inside the line .109; ending held .129; harder cut .142 | **Stands** |
| 5 Two apart | +32% | see above | **Weaker** |
| 6 Page flavor | own page beats other pages of its sheet by .104, 39 of 45 sheets | odd against even lines .168; harder cut .086 | **Stands** |
| 7 Two leaves | same quire only: p .0001 | beats the next sheet in the nest 34 of 38; harder cut 15 of 22 | **Stands**, B plants and jars cannot tell |
| 8 Star leaves | .44 | beats the partner leaf in 5 of 5 sheets; harder cut .21, 3 of 5 | **Stands** as "a leaf runs on" |
| 9 Matching endings | 11 (error 3), units 12 (4), IT2a 8 and 10 | lowest real text, Vienna 4135: 26 (3); other 15 real: 37 to 174; skribe 4 | **Weaker**: low, yes; "far below all", no |
| 10 Rare words | p .060 | planted partners missed half the time | **Cannot tell** |

On 9 my measure (chance table fitted to the different endings only) puts the Voynich below all 16 real texts in both readings, core and full. The builder's puts it level with Vienna 4135. It is a second measure chosen after seeing the first, so the softer wording is right.

## Fair thinning
The builder's thinning leaves 11% fewer neighbor pairs than the core. Mine takes as many lines as the core has, from all lines, and drops two words from the ends at random: same words, same pairs (14,594 against 14,621). Rows 1 to 4 pass in all 30 draws, letters and units. Rows 2 and 4 are stronger in the core than in nearly every draw, so edges water them down. The range of draws is not a full error range: draws share most words.

## Limits
- The harder cut leaves 4,280 two-apart pairs; misses there mean little.
- Units change the alphabet, not the text. L and U agreeing is one witness, not two. The same goes for ZL and IT2a.
- Poured books have no true lines or pages, so rows 6 to 8 mean little there. Row 3 cannot be judged in real books.
- My planted test for 10 uses dealt words, not the builder's mixed halves.
- First drafts of the tests for 9 and 10 were bad (9 mixed in equal endings, 10 was blinder still) and were replaced. Numbers above are from the second versions.

**Counted:** 40 shuffle runs (meas.txt); 124 thinning runs, 12 distance profiles, 2 leave-one-out, 26 texts, 12 page runs, 27 ending runs twice, 2 rare-word runs with 9 planted settings each, twice, 16 two-apart runs.
Files: build.py, meas.py, two.py; meas, thin, prof, jack, fakes, pages, nine, ten, five (.txt).
