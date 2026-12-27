# Attack on the pen-angle comparison
2026-12-26, Claude Opus 5.6. Only `pages.json` was used; no page was measured again. Unit = whole sheet. Cutoff 1.25 unless said. Outputs: a.txt, b.txt, c.txt, d.txt.

**1. Label gaps.** The averages in FINDINGS.md come out again. The ranges were too narrow: when 4 or 5 label 1 sheets play a fake "label 2" with no true difference, redrawing sheets misses the truth 12 to 16% of the time instead of 5%. Fairer ranges (sheet averages, one shared spread, t):

| Comparison | Gap in degrees | Shuffle p over sheets |
|---|---:|---:|
| Label 1 - 2, plants (23 against 4 sheets) | +5.3 [-2.0, +12.5] | 0.14 |
| Same, only quires D-G, where both labels occur | +6.4 [-1.8, +14.7] | 0.10 (inside quires) |
| Label 2 plants - bathing (4 against 5) | +7.0 [-1.9, +15.9] | 0.12 |
| Label 2 - 3 (9 against 8) | -2.5 [-9.0, +4.0] | 0.43 |
| Label 1 - 2, all subjects (26 against 9) | +9.2 [+3.9, +14.5] | 0.002 |

At cutoffs 1.0 to 1.5 the plant gap runs from +5.3 down to +2.3, with shuffle p 0.14 to 0.47. A Welch t range does leave out zero at 1.25 ([+1.6, +8.9]), but only because the 4 label 2 sheet averages happen to lie within 1.9 degrees of each other. At cutoff 1.0 (5 sheets each) plants against bathing is borderline: +8.6 [+0.5, +16.7], shuffle p 0.04. The large gap over all subjects is real as a gap, but most of it is the bathing quire, which only label 2 wrote.

**2. What could be noticed.** Planted shifts, found at p < 0.05: 5 degrees 20%, 8 degrees 49%, 10 degrees 68%, 12 degrees 84%. So the plant comparison misses a true 5-degree difference four times in five. "Not shown" is not "alike".

**3. Drift.** Label 1 gets steeper later in the book: +5.0 degrees per 10 quires [+0.1, +9.9], mostly from the few late sheets; up to quire G it is unclear (+9.2 [-2.0, +20.5] without f54r). Labels 2 and 3 lean the other way, so there is no common drift. Taking drift out does not shrink the label gap over all subjects (-9.2 becomes -10.0 [-15.5, -4.6]). Drift does not explain it. Section and label stay tangled.

**4. "One person changes as much as two differ."** As averages, yes (7.0 and 5.3). As a finding, undecided: the difference between those two gaps is +1.8 [-6.6, +12.8], and neither gap is itself secure. The odds for two people against one from the plant pages are 0.6 to 1.2, whatever reasonable spreads I put in: no information. Over all subjects they run from 0.6 to 85, depending wholly on how much one person is allowed to change between sections.

**5. Conjoint halves agree: yes, clearly.** Two leaves of one sheet differ by 4.2 degrees on average (37 pairs), the next sheet in the quire by 8.4, any other sheet of the same quire and label by 7.3. Difference 3.1 [0.5, 5.7]; shuffling leaves inside quire and label, p = 0.0002. It holds in each label alone (p 0.010, 0.0016, 0.001), without middle sheets (whose halves face each other in the book), on plants only, and after contrast, tilt, ink width and stroke count are taken out. Fronts alone are weaker (p 0.11). Quire T, leaf averages per sheet: 30/31, 42/43, 35/39, 47/49, 39/40, 42/42. Leaves that are neighbors in the book but not on one sheet differ by 8.3.
This fits a hold or pen that stayed the same through a sheet and changed between sheets. It does not prove one sitting: something about the sheet itself could do it. It was one of five questions set beforehand, not picked from many. It should be repeated with a second ruler.

**Problems in the comparison**
- The rules promised a shuffle test over sheets. compare2.py dropped it after the angle fix and FINDINGS.md does not say so. The first version had p = 0.50 for plants.
- The gap over all subjects (+8.9 in compare2.txt) is not mentioned in FINDINGS.md.
- f54r (-86, read as 94) adds about half a degree to the plant gap. Not serious.
- No coding error found that changes the averages.
