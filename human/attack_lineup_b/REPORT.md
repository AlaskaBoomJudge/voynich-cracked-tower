# Does any pen evidence favour the lineup as a chain of neighbours?

2026-12-26, Opus 5.6. Scripts: `chain.py` (main), `breakit.py` (follow-up, chosen after seeing the main result).
22 star pages (f115r and f116v have no data). Seven measures: angle on both rulers, thick against thin, stroke width,
ink darkness, writing height, slant. Lineup: 105/114, 104/115, 106/113, 107/112, 108/111, 103/116.

## Short answer
**A weak hint, not support.** The pen angle gives the lineup nothing (175th of 360). The full fingerprint does rank it well
(7th of 360, p .019), but that comes from the other measures. Corrected for 54 tries the best result is p .058.
The hint shrinks when photo and skin are taken out, and goes when letter mix is taken out. Letter mix alone
ranks the lineup 3rd of 360, and the lineup was built from the words, so this is not a clearly independent witness.

## Chain, rank among 360 orders (18th or better is p .05)
| fingerprint | lineup | today's stack | link 108/111 to 103/116, of 15 (1 = closest) |
|---|---|---|---|
| full (chosen as main before running) | 7, p .019 | 272 | 11 |
| angle only | 175, p .49 | 303 | 12 |
| everything but angle | 1, p .003 | 222 | 1 |
| full, photo/skin removed, slopes from star pages | 47, p .13 | 319 | 6 |
| full, photo/skin removed, slopes from other pages | 22, p .061 | 308 | 7 |
| full, letter mix removed | 118, p .33 | - | - |
| no angle, letter mix removed | 52, p .14 | - | - |

- 54 tries (9 fingerprints, 2 distances, both/fronts/backs). Best p .003, corrected .058. Today's stack: best .25, corrected .81.
- The main choice was not blind: `lineup.txt` had already shown neighbour steps for single measures (p .09 to .25).
- Fronts 58th, backs 2nd. Leaves 103-108 alone 13th; partner leaves 111-116 alone 52nd.
- Not only an end effect: with the ends fixed, the middle four are 2nd of 24. Dropping 104/115 gives p .35; dropping page f112v, 95th.
- The measures carrying it are weak: stroke width and darkness hardly agree between two leaves of one sheet (r .13, .04).
  Angle agrees strongly (.95, .93) and is the one that does not favour the lineup.
- **The link 108/111 to 103/116 is not supported.** By angle it is among the farthest pairs (12th of 15). It is closest only
  without angle, and 1 in 15 is p .067 before any correction.

## Do the measures find the real sheet pairs? (10,395 pairings of 12 leaves)
| | rank | p | real pairs in the best pairing |
|---|---|---|---|
| angle only | 8 | .0008 | 4 of 6 |
| full | 352 | .034 | 2 of 6 |
| no angle | 3062 | .29 | 0 of 6 |
| angle, photo/skin removed | 308 | .030 | 1 of 6 |
| angle, letter mix removed | - | .0022 | - |
| photo and skin alone | 2081 | .20 | 0 of 6 |

Angle passes the bar for 20 tries (.0025); the full fingerprint does not. Neither finds all six. Adding measures dilutes the angle.

## Photo and skin
Angle goes with skin colour (r -.48 and -.33) and stroke width with sharpness (-.37). Skin brightness puts **today's** stack
1st of 360, so photos/skin follow the present order. They rank the lineup only 99th, so they do not make the hint alone.
Removing three photo measures from 22 pages can also remove real signal; the removed rows are a warning, not proof.
The same goes for removing letter mix. With letters balanced in thick-thin only, the full rank stays at 5th.

## What could this have seen? (share of made-up cases passing p .05)
- Wander: if ALL real sheet differences came from drifting along the lineup, 32% (full), 53% (angle). If half did, 12%.
- Steady slide with today's sheet wobble: full passes 77% at 2 page-spreads end to end (about 11-12 degrees of angle, with every other
  measure sliding too); angle alone passes 35% there and 86% at 4 spreads (about 21-25 degrees).

So the angle's failure does not rule a wander out: a real one would be missed about half the time. Six sheets are too few.

## Fair wording
"The pen angle ties leaves to their own sheets but does not favour the lineup. Other pen measures lean towards it; that lean
does not survive correction and may come from the letters written."
