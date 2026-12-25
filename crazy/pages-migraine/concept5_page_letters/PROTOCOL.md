# Concept 5: each page is one letter. Rules, written before any order score on the Voynich (2026-12-24)
**Claim tested:** the look of a page's text (which signs it favours) is one symbol; the pages in a row spell something.
**Earlier work here:** page make-up follows the folded sheet (REPORT.md section 5, src/bifolio.py). Nobody in our notes read pages as single letters.
**Pages:** paragraph text only, at least 40 readable words. Look = average count per word of each common sign, minus the average of the same scribe and section, scaled by word-sampling noise.
**Types:** k-means. Number of types (2 to 26) chosen from the odd and even lines of the pages (types made on one half must foretell the other half best). Order is never used.
**Two candidate scores; ONE is chosen on the practice only:**
- G: how far steps from one type to a DIFFERENT type depart from "no preference". Staying in the same type is not counted.
- D: one-way steps: A to B more often than B to A. Plain likeness of neighbours cannot produce this.
**Chance case:** sheets change places inside the same scribe and section (same number of pages), leaves of a sheet swap, fronts and backs swap. Sheet, leaf, section, scribe and types stay. 2,000 shuffles.
**Fakes:** pages with the real sheet pattern and page noise but no message; also with extra likeness of facing pages; join-only text; self-copying text; Naibbe; real books cut to the same page sizes. At most 1 alarm in 40 at p 0.02 (about 5% in all) allowed.
**Plant:** a 225-letter Latin sentence from a medieval herbal, one letter per page, its style the size of ALL the real page variation inside sheets (the most the Voynich could hide there), then 2x, 4x, 8x that spread. Also the true letters handed over with no noise, to learn the ceiling.
**Practice passes if** the 1x plant is found (p at most 0.002) in at least 80% of trials and fakes stay quiet. If only larger plants are found the test is blind for a real-size message.
**Voynich pass mark:** p at most 0.002 in ZL and IT. **Killed if** practice passes and p is above 0.05.

## Practice result and the one amendment (written before any order score on the Voynich)
Practice failed at real size. True letters handed over: G found 82% at p 0.002 (D 17%), so 200 letters are just enough if every page is read right. With types sorted from the pages the 1x plant was found 5% of the time, and even huge plants only 20%, because each sheet's own look smears the types. One self-copying book also raised G alarms (2 of 4 starts), since its look drifts.
**Amendment (only one allowed):** score is G. The sorting now estimates each sheet's own offset together with the types (going back and forth, offsets shrunk) and uses 12 directions instead of 8. Types run to 30. Also run: the best any sorter could do, where the true letter styles AND sheet offsets are handed over and only word noise remains. Pass mark unchanged (80% of 1x plants at p 0.002). If it fails, the concept is a blind test; the Voynich number is then printed for the record only and carries no weight.

## Outcome of the amended practice
Real-size plant found 1 of 12 at p 0.002 (4 of 12 at 0.02). Twice real size: 7 of 12. FAILED: blind test. A perfect reader, handed the letter styles, would read 98% of pages right and find the order 78% of the time: the information would be there, my sorting cannot get it out. The Voynich number below is for the record only.
