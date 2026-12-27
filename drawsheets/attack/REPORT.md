# Attack on "the two leaves of a sheet look alike"
2026-12-27, Opus 5.6, own code. Numbers: [attack.txt](attack.txt). Scripts: attack.py, feats.py, contact.py, logs.py, notes.py.

**The match survives as a fact about the pictures. It does not survive as a fact about the plants.** Helpers did pair true partners far above chance. But they were asked which leaves look like "the work of the same moment", line included, and both gray helpers warned that broken or faint lines may have driven their scores.

## What fails first
1. **"Gray outlines" are not free of ink or paint.** Lines were found by a darkness cutoff, so pale ink gives thin broken lines and dark ink thick ones. Where paint hides the pen, a thin edge was drawn in. Seen by eye in F2, E3 and D1.
2. **Shared ink takes about half the effect.** Line thickness, writing ink and drawing ink out: 0.401 falls to 0.209 (p .0045). Skin, paint, plant size, fineness and cut edges out too: 0.170, p .0133, just over the pass mark. If those controls catch only about 58% of what they stand for, nothing is left. This was run after the result and is rough. The writing ink alone matches by sheet better than any drawing trait (p < .0001).
3. **Shape questions are close to blind.** They do not match a leaf's own front to its own back (p .34). They would find a shared habit 88% of the time at partner correlation .3, 47% at .2, 12% at .1. The null is "cannot tell".
4. **Paint** goes with the outermost sheets: p .054 without them. Taking skin out leaves p .0029; taking skin and ink out leaves p .0133. Not a pass.

## What held
- Pairing in the key agrees with oneline/sheets.json. Recount: gray 0.401, p .0001; color 0.444, p < .0001.
- Any two sheets out: p .0011 at worst. Any two booklets out: p .0104 at worst (B and C).
- Distance: false pairs one sheet apart score hardly higher than others (0.013 against -0.006 and -0.024). Leaf habits (one leaf scoring high with all) out: p .0001.
- Reader logs: each matching helper made two shell calls (list the deck, write the answers) and opened only its 42 pictures. The shapes helper opened only its 92 pictures and the questions. No call named the key.
- Pictures: no page numbers or readable text seen; one small stray mark on f1v. f3v, f6r, f49r, f49v and f56v have a sheared side, and these fall in sheets A3 and G1. Without A3 and G1: p .0005; without A1 too: p .0007. The program's own cut-edge measure is weak, because the cut lines are broken.

## Lines redrawn one pixel wide (computer only, after the result)
Direction, height and width profile, picture shape: partners 0.123, p .029; own front and back p .076. A weak lean, not a finding. It explains 8% of the gray helpers' scores.

## Shape questions
Kept ten: p .094. Of 1,500 random question lists 3.4% reach .0125, median p .11, so the choice of questions did not hide a clear result.
**Astra alone:** kept ten p .17, all 15 p .051. With style B sheets added: p .074 with styles mixed, .043 within style. No single question below .16. It says nothing different: a lean, cannot tell.

## Not possible here
Helpers saw front and back together, so test 4 cannot be split into same-face and cross pairs. They never scored two leaves of the same half, so true neighbors in the book were not compared.
