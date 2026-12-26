# Attack on "Voynich word endings show little sign of agreement" (2026-12-25)

**Verdict: holds, with limits.** Plain, openly written text in the languages tested is ruled out as a match on this test. "About like a fake" is too strong, and "no grammar" would be wrong: several ordinary ways of hiding a text push Latin down to the Voynich level.

Numbers are thousandths of a bit per pair of neighbors, for *different* endings unless noted. "Normal" keeps page, first sign and line-end place of the second word. "Strict" keeps its first two signs. "+-" is the page-to-page error.

## 1. Recount with separate code (a1.txt)
| text | normal | strict |
|---|---|---|
| Latin herbal / medicine / verse | 139 / 113 / 61 | 39 / 42 / 17 |
| Italian / Castilian / German | 167 / 220 / 72 | 56 / 38 / 23 |
| Voynich | 14.7 +- 1.2 | 5.4 +- 0.7 |
| Voynich, IT2a reading | 10.6 +- 1.0 | 4.5 +- 0.7 |
| style A / style B | 7 +- 2 / 24 +- 2 | 3 +- 1 / 9 +- 1 |
| skribe B1 / A1 (fakes) | 14 / 8.5 | 0.2 / 0.3 |
| Timm copier (fake) | 5 | 0.5 |
| Naibbe (a real cipher of Latin) | 8 | 4.8 |

The main numbers stand. Italian came out 167 instead of 146, because the list of 25 endings was picked slightly differently.

## 2. Is the test fair? Yes (a2.txt)
- Endings are about equally uncertain: 3.8 bits in the Voynich, 3.8 to 4.2 in the languages.
- The control does not strip more from the Voynich. After it, a trade still changes the ending 72% of the time (Latin 63%); strict 50% (Latin 31%).
- Per ending still free to change: Voynich 26, languages with this check 121 to 439. Strict: 15 against 72 to 221.
- Strength put in on purpose: Voynich endings were rearranged, under the same control, to follow the Latin, Italian or German odds. They then score about 119, 145 and 70 on average, against a real 19 (same + different together). Single runs went as low as 43. This method gives back only about 60% of a language's own score, so it is cautious.
- In the strict form this check is weak: 20 to 29 expected against a real 7; for style A with German odds 5 against 4, which decides nothing.
- Size matters. Cut to the size of style A, the languages score 37 to 199, still far above A (7).

## 3. Agreement proper (a3.txt)
- A large part of the language score is little words (ex, et, si), not agreement. With both words 4+ letters: Latin 113 / 55 / 41, Italian 69, Castilian 46, German 31. Voynich 6 (IT2a 5, style B 9).
- Without the 100 commonest words as well: Latin 58 / 40 / 21, Italian 24, Castilian 20, German 8. Voynich 0.8 +- 2.1 (IT2a 5, style B 9 +- 3). Latin still passes. German does not separate from style B.
- Agreement often means the *same* ending (-um -um, -is -is), which the main score leaves out. On same endings the Voynich (4) is *not* clearly below the languages (4 to 29; long words: 4.4 against 2 to 18). Copying nearby words also makes same endings, so this side cannot decide.

## 4. What would hide grammar at 14 or below? (a4*.txt, a7.txt)
Range over six texts (three Latin, Italian, Castilian, German), normal control.

| treatment | score | hides it? |
|---|---|---|
| endings cut to several short marks | 37 to 164 | no |
| all endings cut to one same mark | 23 to 160 | no |
| wrong spaces 10% / 20% / 30% | 51+ / 38+ / 28+ | no |
| 2 spellings per ending | 15 to 96 | nearly, in verse |
| 3 spellings per ending | 4 to 42 | verse yes; three others 16 to 18 |
| filler words 25% / 35% (four texts) | 23 to 46 / 12 to 28 | no / German yes |
| **half filler words** | 3 to 12 | **yes, all** |
| neighbors swapped half the time | 14 to 52 | nearly, in German |
| **word order free inside the line** | 3 to 13 | **yes, all** |
| word-for-word code | 6 to 133 | verse and German only |
| look-alike copying, 30% of words | 16 to 67 | no |
| **look-alike copying, 60% or more** | 3 to 14 | **yes, all** |
| marks + 10% wrong spaces + 2 spellings | 6 to 29 | verse and German |
| marks + 20% wrong spaces + 30% copying | 7 to 38 | verse and German |
| Naibbe cipher | 8 | yes |

Naibbe matters most: it is a real cipher of Latin, and it scores no higher than the Voynich. With endings found by data Naibbe does stand out (32, strict 24), where the Voynich gives 8 and 4.

## 5. The small Voynich rest (a5.txt, a7.txt)
- **Real:** it is there in both readings and strict, z about 8 to 10. In style A it is weak (3 +- 1; scribe 1: 1.8 +- 1.1). It lives mainly in style B (9; scribe 2: 6, scribe 3: 9). B cut to A's size still gives 6 to 10, so size is not the cause.
- **"Like a fake" fails in the strict form:** Voynich 5, skribe and Timm 0 to 0.5. skribe's 14 comes from its join rule and vanishes when two first signs are held.
- **Join of end to start:** the largest share. 14.7 falls to 5.4 with two signs held, and to 1.3 with three. But that control also removes freedom (Latin falls from 139 to 10), so the last drop is not proof.
- **Doubtful spaces:** joining them lowers 14.7 to 8.2, cutting there to 9.5 (strict 3.3 and 3.9).
- **Turns of qo-/ch- words:** a small part (strict 5.4 to 3.9). Place in line: part (to 3.2).
- **Passage flavor:** strict, long words only, the score is as high 2 and 3 words apart (4.4, 4.8) as next door (4.2). In Latin it falls from 31 to 14 to 4. So for long Voynich words this is no link between neighbors. Over all words some neighbor link remains (5.4, then 2.5, then 1.6).
- **Common words carry it:** without the 50 commonest words strict is 0.6 +- 0.8.
- **Which pairs:** mostly pairs that are *avoided*: -ey before -dy (565, expected 672), -al before -ey (101, expected 147), -in before -dy (793, expected 875). Liked: -al -dy (386, expected 334), -in -al (355, expected 309). In style A -al before -ey is also rare, but -ey -dy is not among its leading pairs.

## 6. Other endings (a6.txt)
Last 1, 2 or 3 signs, 60 endings, from the last o/a/y/e on, endings found by data, twins merged: Voynich 1 to 18, strict 0.5 to 7. The languages under the matching choices: 20 to 311, strict 6 to 96. No choice lifts the Voynich to the languages; merging twins adds only about 3. Closest approach: style B with twins merged (26) against German with endings found by data (20) or last sign (29), which are different settings.

## Safe wording
"In openly written Latin, Italian, Castilian and German, the ending of a word helps predict a different ending on the next word. In the Voynich this link is roughly 4 to 15 times weaker, in two readings and under every way of cutting endings we tried. So we find little sign of ordinary agreement between neighboring words, and plain text in these languages does not fit. A small rest is real, mostly in style B. Most of it goes with how words join, doubtful spaces and a few common words. This does not show there is no language: half filler words, free word order, heavy copying, or a cipher like Naibbe bring Latin down to the same level."

## Not tested
Languages without endings that agree; Latin with real scribal abbreviations from a manuscript (the marks here are simulated); agreement checked with a Latin dictionary (word length and commonness stood in for it); labels and text in circles. The six texts were set in Voynich lines. Many settings were tried, so single small z values mean little.

Files: lib.py (loader, scorer), a1 to a7 (.py and .txt; a4b, a4c are more texts for a4).
