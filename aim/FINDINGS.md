# Are the strokes aimed at one another?

[Try the shape comparison](inspect.html) · [Measurements](prediction.csv) · [Methods](METHODS.md) · [Initial plan](DESIGN.md) · [Previous contact study](../touch/FINDINGS.md)

**I found no convincing evidence of a shared rule to aim for ink.** The writer’s ordinary letter shapes and the positions of their bases explain much of the apparent precision. The most interesting possible difference between the two best represented hands appears in the angle of the lower letter when there is little vertical space.

## Two strokes that look like one

Compare [Hand 2 on f79r, line 39](inspect.html#59) with [Hand 3 on f107v, line 5](inspect.html#95). A descending q lines up with the left upright of the t in `otshdy` in the first and the right upright of the t in `qotol` in the second. Both have 41 reference pixels between the measured upper head and lower body. Extending the short straight sections from either end brings them within half a reference pixel of each other at the midpoint. Toggle **Extend measured angles** to see this.

The close alignment is real. Its frequency is the better test of aiming. In 76 measurable q encounters, including misses, the projected lines approached within two reference pixels in 22 cases. Exchanging lower inclinations with other examples in the same hand and lower letter class gave an expectation of 18.9. The excess of about four percentage points has a rough 95% interval from −2.6 to +13.9. Swapping the upper inclinations gave a similar result. [Angle checks](angle_tests.csv)

## How much do ordinary shapes explain?

I took 282 separate silhouettes from other words on the same pages. Each is a real tail of q or y or the upper part of a k or t. I placed every matching pair from the same hand at the measured relative positions of the upper head and lower body. The original junction supplied no ink to the replacement silhouettes.

The main comparison includes 226 places on 47 faces. These are a subset of the [407 likely encounters](../touch/readings.csv) with usable landmarks in Hands 2 and 3. The model can predict each meeting differently because the horizontal offset and the vertical separation change.

| Among supported left or right contacts | Hand 2 | Hand 3 | Combined |
|---|---:|---:|---:|
| More likely side correctly identified | 48/53 | 58/65 | **106/118** |
| Using silhouettes from the other hand | 46/53 | 59/65 | 105/118 |
| Using only which side the upper head was on | 41/53 | 56/65 | 97/118 |
| Always choosing the right | 35/53 | 48/65 | 83/118 |

The 106 correct predictions include 27 of 35 actual left contacts. This is an answer to **which side, given that a side was touched**. It excludes ten middle contacts and is not an accuracy rate for predicting whether two strokes meet. The photographs are familiar and this is an exploratory reconstruction. [Side counts](side.csv)

Across all 226, visual inspection and a dark path supported 128 contacts. Averaging the model gave 134.2. Using stricter or looser darkness cutoffs for the silhouettes changed the expectation to 108.8 or 164.2. The side prediction stayed at 106/118. **Where a contact falls is more reliably modeled than whether faint ink actually connects.** Of the 45 sites with less than a one-in-five modeled chance of contact, two had a supported join. In the highest fifth of the probability scale, 76 of 89 did. [Calibration](calibration.csv)

See [f107v.17.7](inspect.html#87) and [f107v.26.7](inspect.html#6). Both layouts produced about 94% overlap among reference pairs. The photograph shows a join in one and a fine gap in the other.

## Could the writer have moved the word to create the contact?

Holding the actual positions fixed would miss deliberate placement of the whole word. I therefore kept the upper stroke and vertical separation fixed and exchanged the lower horizontal displacements between comparable positions. The reference point comes from the end of the preceding word and the prefix, before measuring the tall sign.

For 175 sites with another instance on the same face with the same prefix and lower tall sign, contact was modeled in **57.8% at real positions versus 60.0% at exchanged positions**. The difference was −2.2 percentage points (−5.8 to +1.5). Matching the upper letter too gave −2.9 (−6.9 to +0.9). Requiring the whole lower spelling left only 37 sites. The comparisons give little support to moving words to create extra contact. [Displacements](displacements.csv)

One especially useful control is to move each lower shape four pixels in both directions and average. Overlap fell by 2.79 points. It fell by 2.36 points even after exchanging placements, leaving **0.44 points** of extra precision (−1.39 to +2.28). We had selected close encounters in the first place. Some decrease after sideways movement was to be expected. [Displacement check](peak.csv)

The model also predicted fewer middle overlaps at real placements (−3.1 points). That difference weakened after a second landmark check (−1.3 points, −4.3 to +1.8) and reversed in the small exact-spelling comparison. It is a tentative observation.

## Is there a difference in how the hands lean?

A local test asks which way a lower upright would have to lean to make contact more likely. I compared moving each lower shape two pixels left with moving it two pixels right. In 100 of 205 comparable cases the two directions differed by at least ten percentage points. I then checked the actual measured lean relative to other instances of that lower letter on the same face. **The test includes gaps.**

| Hand | Leaned toward the more contact-prone side | Expected after exchanging leans |
|---|---:|---:|
| 2 | 26/46 (57%) | 48% |
| 3 | 21/54 (39%) | 48% |
| Combined | **47/100** | **48%** |

The difference between hands is worth another test. It is 17.6 percentage points with a whole-sheet interval of −3.5 to +37.2. A within-page shuffle is more suggestive (two-sided p ≈ 0.046), but this was one of many exploratory comparisons. Estimating how much overlap each lean actually buys gives a weaker result. Repeating the comparisons only where the measured head and body are at least 29 pixels apart gives 7/18 and 16/39, respectively. Hand 2 contributes just five sheets and Hand 3 seven in the main angle comparison. The signs and writing conditions vary with the sections of the manuscript. [Individual cases](direction.csv) · [Shuffles and intervals](permutation.csv)

## Do the scribes meet at the same places?

The right side is the commonest meeting point for both principal hands. In the original supported contacts, including those without usable angle measurements, **Hand 2 has 2 middle contacts in 65 and Hand 3 has 14 in 111**. Eight of Hand 3’s middle joins involve the two-loop t. Hand 3 has 37 contacts involving t, compared with 13 in Hand 2.

Giving both hands the same mix of upper and lower shapes and spacing bands reduces Hand 3’s excess in the middle from 9.5 to 4.6 points (−3.3 to +15.0). Hand 3 may also favor the right side a little more, but the amount is sensitive to which contacts qualify. The small control sample from Hand 1 and Hand 5 gave the expected side in 10/10 and 2/2 usable side contacts when the two main hands’ shapes were borrowed. Some of these had very low overlap probabilities. There were no eligible Hand 4 examples. [Hand comparison](hand_comparison.csv) · [Other hands](transfer.csv)

## Eight instructive mistakes

The most revealing exceptions are the curved y tails. After a second visual check using only narrow strips around the anchors, 108 of the 118 original side contacts remained. **All eight errors in that subset went the same way**. The shape model favored the right, but a y met the left. Three occurred in Hand 2 and five in Hand 3. Four additional wrong predictions in the original 118 went the other way, so this pattern depends on the quality check.

Look at [f76r.41.8](inspect.html#19) and [f116r.8.4](inspect.html#267). In the second, the upper y curves left about ten reference pixels to the top of the left upright. Even this pronounced curve was within the observed range. Six of 40 separate Hand 3 tails came within two pixels of that point when their heads were aligned. Across the eight exceptions there were between six and 22 such reference tails per case. This checks reach only. A different right loop could have intercepted the same tail earlier. [Measured junctions](curves.csv)

**My reading** is that the shared appearance can arise from ordinary pen movements and locally adjusted spacing. The cleanest remaining question is whether the two hands respond differently when the rows are very close. A replication should use fresh positions, set the spacing cutoff in advance and measure the two ends with the junction hidden. A scan cannot establish which line was written first, whether any ink was still wet, or what the scribe intended.
