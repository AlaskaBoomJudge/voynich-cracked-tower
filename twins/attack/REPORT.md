# Attack on the twin-letter results (2026-12-25, Claude Opus 5.6)
Attacked: [text](../text/FINDINGS.md) (counting) and [ai](../ai/FINDINGS.md) (tiny AI). This attack had no plan fixed beforehand; everything here is a check made after seeing their results.

**Verdict: the numbers hold, the meaning is limited. ch/sh, k/t, p/f, cth/ckh and l/r trade places in a way no letter pair does in the plain Latin and Castilian books tested. But two DIFFERENT letters do exactly the same in text whose words are built sign by sign or slot by slot. Voynich words look built that way, so neither test can say "one letter".**

## Safe wording
> In the Voynich, the rest of the word says almost nothing about whether ch or sh, k or t, p or f, cth or ckh, l or r stands there. Letters in ordinary Latin or Castilian do not behave so. One letter drawn two ways would. So would two different signs that share a slot in made-up or enciphered words. We cannot tell which. p is not a plain swap for t or k.

## What held
- **Recount, own code, other formula:** S (0 = word does not help, 100 = word settles it), ZL / IT2a: ch/sh 0.2 / 0.2, k/t 0.3 / 0.3, l/r 0.4 / 0.4, cth/ckh 0.0 / 0.0, p/f -0.5 / -0.3. Share left a coin toss 91, 88, 77, 87, 88%. Merged words 596, 577, 556, 97, 95: exact match.
- **Practice counts are right.** Latin and Castilian letter pairs thinned to the Voynich counts score 52 to 92 for the three common pairs (12 pairs a book). For p/f counts one pair fell to -7, for m/g the lowest are 25 to 31: rare pairs are shakier, as reported.
- **Scribes 1, 2, 3 agree** for ch/sh, k/t, l/r (S between -0.5 and 0.5). For cth/ckh scribes 2 and 3 also give 0.0, on few uses. p/f by scribe is too noisy.
- **Transcribers' mix-ups cannot be the cause for the common pairs.** To push Latin e/i, m/n or r/s down to S 1 to 3, about 30% of labels must be wrong at random. ZL, IT2a and RF1b disagree on 0.2 to 0.6% of ch/sh, 0.7 to 1.2% of k/t, at most 0.1% of l/r, 0.8 to 1.2% of cth/ckh, 1.5 to 2.4% of p/f. In the older photo check (plumes/), no sh with a clear view lacked its plume, and 8 of 87 clear ch had a possible touch above. These readings are not independent, so a shared error could hide, but not one of 30%.
- **Small errors do matter for the scale:** 5% wrong labels cut Latin e/i from 81 to 39. S is not a gentle ruler.
- **A new check the idea passes:** in Latin, a word met twice on a page keeps its letter (extra agreement +.11 for e/i, +.29 for r/s). In the Voynich it hardly does (+.01 to +.02). The shape does carry over to the next word a little (+.16 to +.18 for ch/sh and k/t, +.07 for l/r), whichever word that is. That suits a passing habit of the pen. Copying of nearby words could add to it.

## What broke
**1. The frame test calls different letters "one letter" when words are stiff** ([fakes.txt](fakes.txt)). Every pair below is two different letters by construction.

| Text | Pair | S | Left to chance | R (1 = as one letter) |
|---|---|---:|---:|---:|
| Voynich | ch/sh, k/t | 0.2, 0.3 | 91, 88 | .97, 1.01 |
| Latin letters drawn one by one, each from the letter before | e/i, a/o | 0.0, 0.0 | 86, 87 | 1.02, .96 |
| Slot words, free choices | t/k, ch/sh | 0.0, 0.0 | 100, 101 | 1.00, 1.00 |
| Slot words, each choice leaning on the last | t/k, ch/sh | 0.1, -0.1 | 91, 91 | .98, .96 |
| Random numbers | 1/2, 3/7 | 0.0, 0.0 | 102, 102 | .99, 1.01 |

- So the added "coin toss" measure does not rescue the claim either.
- **But not ANY two signs look like twins.** Signs with different jobs still separate (Voynich d/k 37% left, a/o 34%). Twins are pairs that share a slot.
- Fakes learned from the Voynich (our wheel, letter chain, Jackdaw) give the same twin numbers. They need no idea of "one letter" for that, but they copied it from the Voynich, so this proves little alone.

**2. The tiny AI's "neighbor-bound twin" also fits different letters.** The missing opponent is now trained (one copy each, same page group and seed; [ai.txt](ai.txt)).

| Text | Pair | Likeness | Swap cost | Hit rate |
|---|---|---:|---:|---:|
| Voynich, same page group | ch/sh | .59 | 0.6 | 71% |
| | t/k | .61 | 0.7 | 78% |
| Planted leaning twins | u, a | .82, .82 | 0.5, 0.5 | 65, 71% |
| Slot text, different letters | t/k, ch/sh | .74, .74 | 0.4, 0.4 | 69, 71% |
| Latin letter chain, different letters | a/o | .72 | 0.6 | 71% |
| Naibbe cipher of Latin | ch/sh | .63 | 0.8 | 73% |

In the Naibbe key, swapping ch and sh changes the hidden Latin letter in all 27 cases where the swap gives another listed group. (For k/t it does so in only 15 of 48, so k/t there is often a free spare.) Naibbe was designed to look like the Voynich, so its likeness is partly built in. The slot text and the Latin chain were not fitted to the Voynich's numbers, though the slot signs were put in shared slots on purpose.

**3. Smaller corrections**
- **"The cipher does it too" is weaker than reported.** One Naibbe text gives S 6 to 7 for ch/sh and k/t, a second one 34 and 26. A simple code of Latin that I made gives 79 and 91. The Voynich's 0.2 to 0.4 is lower than every message-carrying text tried. Either the choice carries nothing, or it carries something unrelated to the rest of the word. This is only three texts.
- **"Passed every check that could have sunk it" is too strong.** In stiff text no result of this test could have sunk it.
- **Real scribes' twins mostly do not look like this.** In 6 of the 11 real twin pairs place nearly fixed the shape. Free trading like ch/sh is best matched by round and straight r in one book.
- **p as t or k with e written as ch:** p stays nearest to t and k in both readings, and f, not used before, does the same. But by my measure the rewriting leaves a gap: p against t 65, where t on top lines against t elsewhere gives 56 (50 = no difference). As is: 83. So "similar job" is safe, "costume" is not shown. My rewriting is the same one, found on their fourth try.

## Is the test fair to a twin with word habits?
Partly. A mild habit (spread 1 in log odds) would show as S 8 to 9 for common pairs; strong ones as 24 to 27. So the Voynich's word habits are very weak, about 0.25 to 0.3 for the three common pairs. For p/f and cth/ckh a mild habit could be missed. A twin with strong habits would be taken for "in between".
**Two real letters that seldom make different words** are judged fairly: they score high, because the word then fixes the letter.

## Odds (suggestion; THEORIES.md not changed)
My judgment, not a calculation.

| Claim | Now | Suggested |
|---|---:|---:|
| At least one pair is one letter in two shapes | 45% | 48% |
| Most of them are | 15% | 15% |

- **p/f:** up a little, the best candidate. The f57v row has f, f, p, p in one place (known before).
- **cth/ckh:** up a little; little data.
- **ch/sh:** up very slightly.
- **k/t:** no change. The word test helps, but on f57v k and t keep separate places four times over (known before; the row may be copied from itself).
- **l/r:** no change, or slightly down. The signs after them differ too, and both stand in the f57v row.
- **m/g, cph/cfh:** no change, too little data. ZL and IT2a disagree on m/g: IT2a keeps only 61% of ZL's g.
- What should fall is a different claim: that these signs are ordinary separate letters of a plainly written language.

## Picture (twins/text/twins.png)
Matches the reported numbers, but needs two changes before use: add the "different letters in stiff text" row (S 0, 86 to 100% left), and say that 6 of the 11 real scribes' pairs are left out because they got no verdict. Its last lines should not lean on "fits one letter".

## Not tested
- The photos themselves: no fresh blind look at k/t loops or plumes.
- The AI opponents on more than one copy each; German; languages with very regular syllables.
- Whether the shape choice carries a separate message (accent, count, hidden signal).
- The AI's claim that l/r differs in the following signs was not recounted.

Files: own.py (method), recount, practice_check, fakes, mixup, recur, next, costume, ai (.py and .txt each), mktrain.py, train.sh, gpt2.py, measure.py (copies of the twins/ai scripts), op*.json (texts).
