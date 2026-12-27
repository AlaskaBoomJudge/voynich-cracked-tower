# Drawing or ink? Result of the redrawn decks

![plants as plain shadows](shadows.png)
2026-12-27, Opus 5.6. Rules: [FROZEN.md](FROZEN.md). All numbers: [score.txt](score.txt). Helper logs: [logs.txt](logs.txt).

**Not solved. With ink and line thickness gone from the pictures, new blind helpers still matched the two leaves of a sheet (lines p .0001, plain shadows p .0036). But the control passed too: the same lines cut into shuffled squares also matched (p .0087), and the whole drawings did not clearly beat it (p .13).** By the frozen table this is row 2: "still ink or line quality: not solved".

| Deck | True minus other pairs (0-1 rank scale) | p | Best pick right | Added points (of 10) found 80% of the time |
|---|---:|---:|---|---|
| Lines | 0.325 | .0001 **pass** | 15 of 21 (chance 7) | about 1.5 |
| Shadows | 0.255 | .0036 **pass** | 11.5 of 21 | about 1.5 |
| Chopped lines (control) | 0.223 | .0087, passes too | 13 of 21 | about 1.3 |
| **Lines minus chopped** | 0.102 | **.13, fails** | | gap of about 0.23 needed |
| Front and back of one leaf | 0.169 | .0004 | 15.5 of 41 (chance 7) | about 0.8 |
| Earlier gray deck | 0.401 | .0001 | 15.5 of 21 | about 2.5 (stricter mark) |

## What fails first
1. **The deciding test was weak.** If the true gap were the 0.10 seen here, it would pass only about 3 times in 10. So "no gap" means cannot tell, not "no difference".
2. **The control is not pure pen quality.** The squares still show what kind of plant it was: many small wiggly leaves, or a few long smooth lines. Its pass may come from the plants, from the pen, or both. This deck cannot separate them.
3. **Ink still runs along with sheets.** The pictures do not show ink darkness, but leaves of one sheet share it (p .004). Taking likeness in drawing and writing ink out leaves lines at 0.191 (p .0055) and shadows at 0.141 (p .054). With all 17 measured traits out, lines are p .063 and shadows p .15. With 21 sheets that also removes real likeness, so it settles nothing.
4. **Shadows are weaker.** Booklets A and G show nothing, and without booklet C p is .029.

## What speaks against an ink leak
Checks chosen after the result:
- Among the 46 pairs that are not partners, ink likeness does not go with the lines scores (.02, p .46), nor writing ink (-.16). If the helpers were seeing ink, it should show there too. With 46 pairs a small leak could be missed.
- What does go with them there is the share of line (.41, p .02), skin tone (.30, p .049) and perhaps paint share (.31, p .054). Nine traits were tried. Share of line does not match by sheet, and taking it out changes nothing (p .0001). Skin tone does match by sheet; without it lines are p .0006.
- Piece count, line ends, plant size, picture shape and cut edges, taken out one at a time, leave lines at p .0002 or better. Without the sheets with sheared sides (A3, G1): p .0004.
- With the chopped scores taken out, lines keep 0.224 (p .0017). That is not the frozen test and does not replace it.

## What holds
- **Each helper alone:** lines .0001 and .0004; shadows .016 and .0011; chopped .022 and .0051.
- **Lines:** distance in the book held .0001; without f1r's sheet .0003; any one sheet out .0005 at worst; any one booklet out .0028 at worst. A, D and G are the weak booklets.
- **Lines minus chopped** fails in every such version (p .058 to .30). Without f1r's sheet: .23.
- **Without the 13 poor pages** only 9 sheets are left and .021 is the smallest p possible: lines .021, shadows .063, chopped .042, gap .17.
- **Same impression as before:** lines and earlier gray scores agree .80 pair by pair, .66 among non-partners. Shadows and gray .58. Once the lines scores are taken out of gray, nothing is left (p .46).
- **Extra, from the front/back deck:** the front of one leaf against the back of its partner leans the same way (0.099, p .050, one helper). Not a finding.

## What is alike in the strongest pairs
I knew the partners when I looked, so this describes; it is no evidence.
- f35 + f38: one big goblet-shaped leaf mass on a thin stem.
- f20 + f21: fronts are bushes of many small leaves; backs have thistle-like heads above long leaf bands.
- f42 + f47: few large smooth leaves in a cup, thin bare stem, spreading roots.
- f18 + f23: large flower head, leafy upright stem, wide flat root.
- f9 + f16: spiky, star-like leaves and dense flower spikes.

Weak true pairs: f49 + f56, f4 + f5, f44 + f45, f28 + f29.

## Checks on the work
- Answers were hashed before the key was copied in. The key agrees with oneline/sheets.json for all 208 pictures. The 166 line and shadow pictures were rebuilt from the named pages and are identical.
- Logs: each of the 7 helpers listed its own deck, opened only its own pictures (42, or 82 for front/back) and wrote its answers. None opened the key or other files. One chopped helper corrected two scores before scoring began.
- Helpers saw the folder name and recognized the Voynich style. Two helpers of the same AI agreeing (.80 to .88) are not two independent witnesses.
- Front/back used 200,000 random deals; the others all 497,664. Its best-pick count has one helper.
- The builder added cleanup rules after seeing style A pages, against the plan. No matching result was used.

## Sentences
**Safe:** "Blind AI helpers still match the two leaves of a sheet when the plants are redrawn in one line thickness or as plain shadows. A shuffled-squares control matches too, so we cannot yet say whether it is the plant design or the way the lines were drawn."

**Unsafe:** "The plants were designed sheet by sheet." "Ink is ruled out." "The match was only ink." "The drawing beats the control." Anything about meaning.

## Best next check
A stronger control: more helpers or people on the same lines and chopped decks, to narrow the gap test. More helpers cannot add sheets, so the limit of 21 sheets stays.
