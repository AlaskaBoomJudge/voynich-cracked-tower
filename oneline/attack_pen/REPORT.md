# Attack on "the pen follows the line"
2026-12-26, Claude Opus 5.6. Own code: core.py, a.py, b.py, c.py; output in the .txt files. Place and the published numbers were rebuilt exactly.

**Verdict.** As a claim about the whole book it fails. What breaks it is page order: with that taken out, nothing but spelling is firmly shown to follow the line (one of the four page-order and quire checks per line, second ruler on the blind line, still reaches p .043). One lead is left, in A plants only, and it was picked after looking.

| Check | Anchored line | Blind line |
|---|---|---|
| Pen angle, as published | r +.34, p .037 | r +.45, p .007 |
| Thick-thin, as published | r -.37, p .033 | r -.36, p .042 |
| **(a)** Joint test, seven measures | **p .063, misses** | p .039, passes |
| Joint, page order out | p .45 | p .22 |
| Joint, shuffled inside quires | p .69 | p .69 |
| **(c)** Angle, page order out | r +.09, p .62 | r +.21, p .22 |
| Angle, inside quires | r +.03, p .89 | r +.16, p .49 |
| Thick-thin, page order out | r -.16, p .45 | r -.11, p .56 |
| Second ruler, page order out | r +.21, p .18 | r +.34, p .043 |
| Second ruler, inside quires | r +.10, p .63 | r +.20, p .37 |

**(b) Letters are not the cause.** The letter-balanced angle does as well (+.37, +.47). Made-up pages with the same words lean the other way (-.47, -.46). Thick-thin is weaker once the made-up value is out (-.23, p .17; -.20, p .24).

**(c) Page order.** The angle follows page order better than it follows the line (+.55, p .001 or less), and still does with place out (+.47, p .003; +.41, p .005). Both leaves of a sheet have the same average position, so "page order" here nearly means "which quire". Power: a true r of .4 would be found 60% of the time with page order out and 69% inside quires; .3 only 37 to 39%. So a weak link to the line is "cannot tell", not "absent".

**(d) One group carries it.** A plants +.75 (23 sheets). The other groups together lean the other way, -.30 and -.26 (19 sheets, not significant). Stars, bathing, B plants and jars have 3 to 6 sheets each and cannot be judged alone. Anchored: dropping sheet 87/90 or 51/54 gives p .10 or .065, and dropping any one of seven quires (A, B, C, E, G, O, Q) gives p above .05. Blind survives every such cut.

**(e) Photo and skin.** No single fact explains it all. Photo height and line tilt follow the line somewhat; with either out, the anchored angle has p about .10. With all 11 out, r is +.12 and +.22, but that is a harsh test for 42 sheets. Skin color, brightness and roughness do not follow the line.

**(f) Number of tests.** Best of 7 measures: p .11 anchored, .038 blind. Best of all 14: p .043. The protocol's own bar of .007 for one measure is only touched, by the blind angle (.006 in the first run, .007 here). The two lines are nearly the same line (r .995), so blind is not a second witness.

## The lead that is left: A plants
- r +.75 on both lines. Page order out: +.52, p .011 (blind +.55, p .009); second ruler +.62, p .003. Allowing for the choice among 4 groups: p about .05 and .04.
- Letters do not explain it. Inside quires it is about as large (+.61, +.57) but p is .05 to .08.
- Three steep sheets do much of the work: 51/54, 87/90, 93/96 (55 to 60 degrees; the others 35 to 51). Without them, page order out: +.47, p .041 and +.44, p .062.
- Against it: inside a sheet, the leaf further along is not the steeper one (-.17, p .44, 22 sheets). In all groups, -.23, p .14. Leaves are noisy, and a pen kept for a whole sheet would also give nothing here.
- Six photo facts out: +.47, p .06; second ruler +.64, p .009. Same photos, so the second ruler confirms the measuring, not the cause.

## What may be said
Inside groups, pen angle and spelling both change with position in the book. That is a shared link to the quires, not proof that the pen follows the spelling line. In A plants alone the angle may follow the line beyond page order: a lead, needing a new test fixed in advance. None of this shows time or direction.

About 275 tests were printed, plus leave-one-out runs. Three scripts were run once each; b.py and c.py were written after seeing a.py.
