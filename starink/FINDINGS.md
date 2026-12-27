# Star ink follows the first words beside it. That fits "drawn with the text" but does not prove it

> **CHECKED ([attack/REPORT.md](attack/REPORT.md)). It overrules the text below where they differ.**
> - **Stands:** a star is darker where the first words beside it are darker. The link sits in the first word or two and is gone by word 4.
> - **Falls:** "20 fresh pages". Astra had already measured them, so this repeats a known measurement with other code.
> - **Falls:** the label "drawn as the text was written". Wear along the margin would do the same. Whether the stars were added later stays open.

**Result by the written rule: yes.** On the 20 fresh pages (287 stars), a star is darker where the first three words beside it are darker: r = +0.23, p = .0005. The link is modest. It shows on 16 of 20 pages, and no single page carries it (lowest r with one page left out: +0.20). Resampling pages gives +0.11 to +0.33.

**What I would not claim.** The rule's label, "drawn as the text was written", is stronger than the evidence. Wear, damp or fading along the left margin could also change a star and the words next to it together. None of these tests removes that.

## What went wrong first
- **The first run was inflated.** It gave r = +0.34, but one star on f114r (S04) supplied 40% of it: a wormhole runs through the star and another through the first word beside it. I then masked solid patches far darker than ink, by one fixed rule for stars and words. That changed 3 stars and 12 words. All results here use the mask. The first run is in `run_before_hole_fix.txt`.
- **The stored word-box maps (`crossings/maps.csv`) are wrong on 10 of these 23 pages:** f103r, f104r, f105r, f106r, f107r, f108v, f111v, f112v, f115v, f116r. My refit moves the boxes there by 69 to 232 pixels (median, 1400-wide photo), often a word or more. The other 13 pages move 8 to 15 pixels. I refitted all 23 using only where ink is, never how dark it is, and checked parts of 17 pages by eye afterward. Other work that used that file on these pages should be checked.

## Tests
| | r | p |
|---|---:|---:|
| **Star and first three words (main)** | **+0.23** | **.0005** |
| Local skin brightness taken out | +0.23 | .0004 |
| Star and words 4-6 | 0.00 | .48 |
| Star and last three words, same lines | -0.08 | .89 |
| Star and words of the star above / below | +0.06 / 0.00 | .22 / .49 |
| Star and star above (chance is -0.08) | +0.02 | .07 |
| Star and own words, given the star above | +0.23 | .0002 |
| Red centers only / pale centers only | +0.21 / +0.19 | .011 / .024 |
| Text control: words 1-3 and words 4-6 | +0.32 | .0001 |
| The three pages already known (not fresh) | +0.73 | .0006 |

- **Light or camera: unlikely.** The 2004 photos give the same answer (r = +0.19, p = .0015, 19 pages). Stars in one photo set also match words in the other (+0.21 and +0.22). The variation is on the page itself.
- **All stars in one later pass down the margin: not favored.** Stars match their own words better than the star above. The star-to-star test is borderline, so a mixed story is not excluded.
- **Paint: not the cause.** The link is there inside each color.
- **Page level, 23 pages:** darker text goes with darker stars, r = +0.76 with skin out, shuffle p < .001 (pages treated as separate, which they are not quite).
- **Power was enough.** A true r of 0.20 would be found 93% of the time, 0.15 72%, 0.10 39%. Star measurement is steady: top and bottom halves agree at +0.79.

## Why it stays open
The link fades quickly sideways: word 1 +0.28, word 2 +0.18, word 3 +0.07, word 4 +0.03. Plain text does much the same: word 1 matches word 2 at +0.38, word 4 at +0.16, the last word at +0.07. So a star behaves roughly like one more word at the start of the line. Both writing order and margin wear predict that.

One check could separate them. In plain text, the first word of a line matches the **last word of the line above** (+0.20) better than the last word of its own line (+0.07), as expected if ink carries over in writing order. For stars, the match with the last three words before their entry is +0.07, p = .19, 168 stars. **Cannot tell:** too few stars for a link that small.

## Changes from the protocol
1. Word boxes refitted. 2. Holes masked, after seeing the first result. 3. "Last three words" uses lines of at least 7 words. 4. p values are one-sided (more alike than chance). 5. 2004 photos at half size; f105v dropped there (3 usable stars), and stars near page tops are missing.

Variants of the main star-words test: 2 (before and after the hole mask). Extras beyond the protocol: 1 rank version (+0.23), 6 single words, 9 line offsets, 13 place-or-time checks, 7 with the 2004 photos. None replaced the main test. Astra's shade and stroke numbers were not used or compared.

**Not shown:** when the paint was added, or who drew the stars.

Files: `measure.py`, `refit.py`, `run.py`, `run.txt`, `measure.csv`; extras `place.py/.txt`, `old_photo.py`, `cross.py/.txt`, `measure_2004.csv`.
