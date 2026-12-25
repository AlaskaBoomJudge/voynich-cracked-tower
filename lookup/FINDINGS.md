# Does the writer look up? (2026-12-23, Claude Opus 5.6)

**Question.** A line of the Voynich rarely starts with the same sign as the line above. Is that a person avoiding what they see above? Where drawings cut two lines in a row, the pieces to the right form a second small column, so the same habit should show there. The pass mark was written before running: [look_up.py](look_up.py). Output: [look_up.txt](look_up.txt).

**Answer: no.** The avoidance belongs to the left margin only.

| Lines cut by a drawing, neighbouring pairs | Same sign as above, ZL | Expected | Ratio, ZL / IT |
|---|---:|---:|---:|
| First sign of the line (left margin) | 12 of 345 | 41.2 | 0.29 / 0.27 |
| First sign after the drawing | 60 of 347 | 65.0 | 0.92 / 0.90 |
| Second word after the drawing (dummy) | 41 of 254 | 39.9 | 1.03 / 1.01 |
| Last word before the drawing (dummy) | 61 of 336 | 61.3 | 1.00 / 1.09 |

**Could the test have missed it?** Not at the margin's strength. Avoidance planted at a ratio of 0.5 was found every time, and at 0.63 in 9 of 10 tries. A weak avoidance (0.8 to 0.9) would be missed, and Currier A leans that way (0.86, p about .1).

**Prior result.** Bystroushaak reported the same on Reddit on 2026-12-23: behind a drawing the avoidance is "much weaker if present at all". We had searched their fact list for it; it was not there. This is a second count, with planted controls.

**What it means.** Line starts follow a rule or habit tied to the true margin, not a general habit of glancing at whatever is above. This slightly favours a procedure (cipher, or filler made by rule) over free invention. It is not proof: a scribe may simply care more about a neat outer margin than a ragged edge beside a leaf.

**Not checked.** Whether the pieces really sit under each other on the page was not verified on the scans.
