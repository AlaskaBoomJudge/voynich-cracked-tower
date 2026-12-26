# Attack: is the sheet likeness of -ain/-aiin really the sheet?
Own rebuild (base.py). Chance by listing every way to pair leaves into sheets, inside each group. Outputs a1-a5.txt. All numbers ZL unless said.

**Short answer.** Pages do differ (certain). The sheet part is a weak result (p .045) that no place-on-the-page confound explains. But it is not special to -ain/-aiin: it moves together with ch/sh and with how full the page is, and once those are taken out no sheet likeness can be seen.

## Holds
- **Rebuild:** same page +.204, other side of leaf +.130, other leaf of sheet +.108, facing +.096; sheet p .0447 (run.py .0463). Stars alone p .079, bathing alone p .134, plants p .29. It counts only when pooled.
- **Place in line, crowding:** sheet +.107/+.108 after taking them out. Inside pages the last word of a line does have less -aiin (-.10, p .0025; in full lines -.15, p .0005), but it does not touch the sheet result.
- **Stem:** +.100, p .047. **Line width:** +.098, p .046. **Paragraph place:** +.083, p .030. **All of these together:** page +.115, sheet +.067, p .035.
- **Copied words:** same word within 3 lines dropped: +.102, p .010. Each word once per page: +.066, p .054. One word per line: +.114, p .012.
- **Reading doubt:** readers agree on 2834 of 2884 matched -ain/-aiin choices; only those: +.119, p .044.
- **Drift through today's order:** smooth trend taken out: +.117 to +.120, p .004 to .014. Slow drift does not make the sheet result.
- **Not one page:** without f75r, f75v, f116r: +.088, p .046. Without sheets M1 and T1: +.091, p .007.

## Fails or is weak
- **Edge of chance:** leaving one page out, p stays under .05 in 45 of 62 cases (range .002 to .079); one sheet out, 10 of 16 (.005 to .092). In the stars, without T3 p .17.
- **Page fullness:** in the stars, pages with more lines have less -aiin (rank corr -.47, p .030). Taking out one number, lines per page: sheet +.108 -> +.035 (p .18). Words per page: -> +.021 (p .24). The same numbers dealt to wrong leaves leave about +.100; so low only 2% / 1% of the time. (Lines per paragraph does not do this: +.055, p .016.)
- **ch/sh:** pages with more -aiin have more plain ch. Stars r +.59 (p .003-.004), bathing +.70 (p .0004-.0008); holds when the two are counted on different lines (three of four splits p < .05, the other .062). Not in plants (-.10). Taking ch/sh out: sheet +.108 -> +.017 (wrong-leaf control +.096; this low 2.2%). All four other choices out: -.008 (control +.056; 1.0%). IT2a the same: +.013 and -.004.
- In the stars this link is between sheets (r +.80 over 6 sheets), none inside sheets (.00), and none line by line inside a page. So a sheet or stretch of work has a flavor; single lines do not.
- "Taken out" does not prove "caused by". With 11-12 leaves a group, fitting covariates also eats real signal; the control shows how much.

## One axis or several?
- Neither one nor fully separate. -aiin with ch: yes in both sections. -aiin with -ar: strong in bathing (-.61, p .007), absent in stars (+.07). -ar with -or: stars only (noise-corrected +.94, p .026, 30 tests tried). k/t: nothing clear.
- Sheet likeness is as clear or clearer in k/t (p .0003), -ar/-al (.005), ch/sh (.007) as in -ain (.045); none in -or/-ol (.44). -ain has the biggest page swing, not the best sheet evidence.

## Facing pages
- +.096 looks like the sheet value but is not beyond chance: leaves in random order, facing p .105, whole next-door leaves p .121. The other next-door pages give only +.048. Turning leaves over at random: p .025 (stars .070, bathing .161). For ar/al and ch/sh facing is about 0 (+.002, +.007). A hint at most.

## Top to bottom, recto to verso
- No change down the page: -.031, p .45 (stars -.072, p .16; bathing +.074, p .43).
- No carry-over: recto bottom -> verso top is no more alike than other halves (-.005, p .52; thirds -.023, p .53). Same for facing pages (-.018, p .79).
- Lines near each other are hardly more alike than far ones: stars +.012 (p .13), bathing +.033 (p .028). The rate looks set per page. Planted runs: a fast slide (70 lines) is unlikely in the stars (5% of runs look this flat); a slow one (150 lines) cannot be ruled out, nor either in bathing. So no writing order from this.

## Second leaf lower in the stars?
- 5 of 6 lower, mean -.149; exact p .062 both ways (.031 one way, but the direction was picked after looking).
- Bathing does not agree: +.043, 3 of 5 lower, p .88. Plants go the other way: +.080, 4 of 5 higher, p .13. Treat as chance.

## Bugs looked for
- No bug that changes the main result. run.py's sampled p agrees with the full listing.
- f76r (same sheet M2, no picture type) is left out by the protocol. With it: pooled p .0497, bathing leaf likeness +.145 -> +.086.
- The page-shuffle and some other small p values in run.py can shift slightly between runs: it loops over sets of names, whose order changes per run.
- "Share .53" is loose: run.py's own planted test gives .11 to .82 for a true share of .5.

## Tries
About 110 analysis variants (some 75 likeness tables, 42 covariate-removal tests with controls, plus correlations, place, drift and leaf tests), and 107 leave-one-out runs. Nothing here is corrected for that. The ch/sh and page-fullness findings came after looking; the ch/sh link would survive correction for 30 pair tests in bathing (p .0004-.0008, so about .02), not in the stars alone.

## Not checked
Images (real right margin, letter width: widths here are guessed from letters), ink or pen, other section orders, A pages, and whether ch/sh and fullness are causes or fellow symptoms.
