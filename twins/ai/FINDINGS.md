# Planted twins and the tiny AI (2026-12-25, Claude Opus 5.6)
> **CHECKED ([attack/REPORT.md](../attack/REPORT.md)): the numbers hold, the meaning is limited.** Different letters give the same numbers when words are built sign by sign or slot by slot, so "one letter" is not shown. Mix-ups by transcribers cannot be the cause for ch/sh, k/t and l/r. The lead "p = t with a following e written ch" is not shown either. Safe to say: these pairs do not act like two letters of plainly written Latin or Castilian.

**Attacked: holds with limits.** Owner's idea. Rules: [PROTOCOL.md](PROTOCOL.md). Full output: [verdict.txt](verdict.txt), [analyze.txt](analyze.txt), [choice.txt](choice.txt), [uses.txt](uses.txt), [it.txt](it.txt).

**Answer: no Voynich pair is one letter drawn two ways at random. ch/sh, t/k, p/f and cth/ckh behave like our planted twins whose shape leans on the sign before. Two different letters that share a job could look the same, so this does not prove one letter.** l/r and m/g fit less well. p is not a plain costume of t or k.

## What was done
Twins of known kinds were hidden in a Latin herbal (texts A and B) and in the Voynich itself, in signs not under question (text V). All 20 planned copies are trained: small and big for A and B, small for V, 2 page groups, 2 seeds. All measures come from pages the copy never saw.
- **Likeness:** how close two signs lie inside the AI. 1 = same.
- **Swap cost:** extra bits when one shape is put where the other stands, for that sign plus the next three.
- **Hit rate:** given one place of each shape, how often the AI says which is which, from before and after. 50% = coin flip.

## Does it find planted twins? (small copies)
| Kind of twin | Likeness | Swap cost | Hit rate | AI | Neighbor counts |
|---|---:|---:|---:|---|---|
| Free, 50/50 to 88/12, common or rare | .85 to .96 | 0.0 to 0.13 | 45 to 56% | found | found |
| Leans on the sign before | .77 to .82 | 0.5 | 69 to 70% | found | mostly half found |
| Share changes by page | .55 to .88 | 0.0 to 1.7 | 51 to 88% | found in Latin, half in V | found |
| First lines of paragraphs only | .47, .50; V .08 | 6; V 9.6 | 100% | mixed in Latin, missed in V | mostly half found |
| One new shape for two letters, first lines | .34 to .41 | 5 to 7 | 93 to 96% | mixed | mostly half found |
| Line starts only | .30, .39 | 7 to 8 | 100% | mixed | missed |
| Word ends only (long and round s) | .00, -.04 | 22 to 24 | 100% | **missed** | **missed** |
| *Closest real Latin pair* | *.43 (e/i)* | *8.6* | *95%* | | |

"Found" = closer than every real pair; "missed" = 5% or more of real pairs are closer.
- So: .9 means a free twin, about .8 a neighbor-bound one, .5 or less a costume. **Costumes are the blind spot.** A strict place rule looks like two letters.
- The big copies give the same picture with lower likeness (free .81 to .91). They were no better at guessing these texts than the small ones.

## The Voynich pairs (8 small copies)
| Pair | Likeness, AI / counts | Swap cost, AI / counts | Hit rate, AI / counts | By the fixed rules (AI) | Reading |
|---|---:|---:|---:|---|---|
| ch/sh | .61 / .95 | 0.60 / 0.23 | 72 / 64% | between | behaves like a neighbor-bound twin; likeness lower |
| t/k | .62 / .94 | 0.67 / 0.32 | 74 / 64% | between | same |
| p/f | .75 / .94 | 0.39 / 0.33 | 67 / 66% | between | closest to a neighbor-bound twin |
| cth/ckh | .68 / .87 | 0.65 / 0.47 | 71 / 67% | between | near a neighbor-bound twin |
| l/r | .53 / .81 | 1.48 / 0.97 | 82 / 73% | between | farther off: the *following* signs differ too (0.9), which no neighbor-bound plant shows |
| m/g | .67 / .68 | 2.62 / 2.33 | 86 / 88% | between | the choice is largely fixed by the sign before; only 122 g |
| p/t | .37 / .65 | 3.2 / 1.8 | 92 / 83% | not placed | not a free twin |
| p/k | .15 / .47 | 4.9 / 2.9 | 96 / 89% | not placed | not a free twin |

- "Between" = farther than every free twin of like count, closer than every real Latin pair, on all three measures. By counts alone, l/r and m/g land on "like two letters". One side measure (m/g, signs before only, 87%) does so for the AI too.
- "Neighbor-bound" is my judgment; the plan set no exact edge for it. Swap cost and hit rate match for the first four pairs; likeness is lower than the plants' for ch/sh, t/k and cth/ckh.
- The copies trained on text V give similar values for all these pairs (likeness within .08).
- **Second reading (IT2a):** plain counts only, no AI trained. ch/sh, t/k, p/f, cth/ckh and l/r agree with ZL within .02 in likeness. m/g has too few g there.
- cph/cfh was not tested: cfh is too rare.

**p as a dressed-up t or k.** On first lines the AI tells p from t-or-k 85% of the time (81% by counts). A planted shared costume gives 49 to 54%. The lowest of the other Voynich signs tested this way gives 79%, the middle one 99%. So p is no plain swap, though it is unusually close to t and k. If the signs around p were rewritten too (twins/text found a hint: e becomes ch), this test would miss it. The same goes for a costume whose use also leans on the sign before: from the signs before alone the AI is right only 70% of the time, and the signs after raise that to 85%.
- **Mark of a one-letter costume, seen after looking:** the sign itself is a surprise (cost 6 to 9) but the next signs are not disturbed (0.0 to 0.4). p against t disturbs them by 1.6, p against k by 2.1. Costumes shared by two letters do too (0.8 to 2.6), so this speaks only against p being a costume of t alone or k alone.

## What decides ch or sh, t or k? (exploring, added after looking)
- The AI does better than letter chains of one to four signs before: 70 against 60 to 62% for ch/sh, 73 against 60 to 66% for t/k.
- A simple formula nearly closes that gap. Neighbors and place alone give 65 and 66%. Adding **the shapes already used on the same page** gives 70 and 71%. The whole start of the word adds nothing.
- So the scribe tends to keep to a shape, and the sign before pushes the choice. Real Latin letters are different: e/i, a/o and b/p reach 87 to 92% from the signs before, and the longer the chain, the better.
- That suits a habit of the pen. It also suits words that repeat on a page, or a writer copying his own recent words.

## Is the AI worth it?
Only a little. It finds the neighbor-bound twins more clearly than one-sign counts, and costumes in Latin a bit better by likeness. Counts find page-share twins better. A chain of four signs tells real Latin letters apart as well as the AI. No kind of twin is found by the AI and wholly missed by counts, except line starts, and there only by swap cost.

## What this cannot tell
- A twin whose shape follows its neighbors, and two letters with different neighbors, are the same thing in a text. No counting can part them.
- The strength of the planted lean (9% against 40%) was modeled on the known t/k habit. That the Voynich pairs land near it is partly by design.
- Voynich signs are more alike in general than Latin letters. The closest pair outside the list is cph/cth (.45, swap 1.2), near l/r. So beating all Latin pairs is less impressive than it sounds.
- Not planted: two different letters with the same job in a very stiff script. That fair opponent is missing here. In twins/text a nonsense text and a cipher also had freely trading signs.
- Text A and B are one Latin book, not two confirmations.

**For the odds:** the "random second shape" form is out. The "second shape that follows a habit" form survives for ch/sh, t/k, p/f and cth/ckh, weaker for l/r and m/g. The sum moves little.

**Run note:** a first run was stopped by hand with 14 of 20 trainings done; this run finished the rest. Checked first: the planted texts rebuild exactly, and two old Voynich measurements repeat. One earlier look at partial results had been taken; the fixed rules were not changed. Validation came every 250 steps, not 100. Voynich copies are 8 with one seed, planted copies 4.

Files: make.py (plants), gpt2.py, train.sh, measure.py, measure_all.sh, analyze.py, analyze_lib.py, verdict.py (fixed rules), choice.py, uses.py (exploring), it.py; results.json.
