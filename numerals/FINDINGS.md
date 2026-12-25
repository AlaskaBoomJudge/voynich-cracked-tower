# Are the words numbers, looked up in a key? (2026-12-24, own runs, not attacked)
Your idea. Rules and later changes: [PROTOCOL.md](PROTOCOL.md). ZL reading only, paragraph text. No readings were tried.

**Answer: not in any form built here. The words do not form a compact number system like Roman numerals, and none of the 13 codes comes close to the book's habits. A book code with many free choices and extra writing habits cannot be ruled out without the key book.**

## 1. Shape: ordered like numerals, but not a full set of numbers
A program looked for the best system of slots and digits on half of the different words and was scored on the other half. Output: [shape.txt](shape.txt), [shape_more.txt](shape_more.txt). Practice: it found 10 of 10 made-up number systems, and 9 of 10 with a tenth of the words damaged.

| Different words of | Unseen words covered | Possible numbers | Share used | Evenness of digits (1 = all equal) |
|---|---:|---:|---:|---:|
| Roman 1 to 999, three styles | 100% | about 1,000 | all | 0.96 to 1.00 |
| Roman 1 to 5000, 2,400 of them | 100% | about 5,000 | 48% | 0.94 to 1.00 |
| **Voynich, scribe 1 / scribes 2+3** | **79 / 79%** | **about 80 / 100 million** | **about 0.002%** | **0.36 / 0.39** |
| Voynich words seen twice or more | 78 / 87% | 1 / 6 million | 0.08 / 0.02% | 0.50 / 0.45 |
| Self-copying program (no meaning) | 84% | 155 million | under 0.01% | 0.36 |
| Latin, Castilian, German | 37 to 43% | billions | about 0 | 0.28 to 0.34 |

- The Voynich has slots, far more than a language has. But its slots depend on each other (about 1.1 bits; Roman 0 to 0.5), some digits are used far more than others, and almost all possible numbers are missing. A list uses all or most of its numbers.
- Asking for a tidier system does not help. More slots reach 82 to 91%, with still under 0.02% used. Fewer digits cover only about half the words, and use at most 2%.
- **Stolfi's clue is not special.** Voynich word lengths do fit a binomial curve (misfit 0.025). So do those of the self-copying program (0.026). Roman 1 to 999 fits in the subtractive style (0.014), not in the additive style more usual in the Middle Ages (0.107).
- Not covered: several forms for the same digit, which would make the number of possible numbers look too large.

## 2. Codes: 17 facts, Latin and Castilian, 22,606 words on the Voynich's own lines
Full table: [facts_table.txt](facts_table.txt). The limits were set from the Voynich itself, so its own 17 is no achievement. In Voynich notation up to 5 facts (sign order, signs in use, twins, two of length) are borrowed from the notation.

| Code | Facts met, Roman / Voynich notation | Main trouble |
|---|---:|---|
| a. list by first appearance | 5 to 7 / 7 to 8 | word order 0.54 to 0.65 bits; spelling drifts far too much |
| b. alphabetical list | 5 to 6 / 8 | word order 0.54 to 0.65 |
| c1. book position, any occurrence | 3 / 5 to 6 | far too many different words, no common ones |
| c2. nearest occurrence | 5 / 6 to 7 | look-alike neighbours 26 to 54 times luck |
| c3. key book page by page | 5 to 6 / 8 | drifts too much; no common words |
| c4. always the first occurrence | 5 / 6 to 7 | word order 0.59 to 0.67 |
| d. page, line, word as 2 or 3 words | 5 to 8 / 5 to 9 | only 130 to 320 different words |
| e. letters by first letter | 4 to 7 / 6 to 9 | only 650 to 1,300 different words |
| f1, f2. several numbers per common word | 4 to 6 / 6 to 7 | no common words left |
| f3. at most 3 numbers per word (tuned after looking) | 6 to 7 / 8 to 9 | word order 0.47 to 0.52 |
| *Self-copying program / Naibbe cipher* | *14 / 10* | |

**Free with numbers:** strict sign order, few signs, many look-alike words. That is the real strength of your idea. Labels were not tested.
**Needs an extra rule in every code:** the tie from the end of one word to the start of the next (0.14 and 0.25 bits; codes mostly under 0.03, at most 0.07), its stop at line ends, and line-start and line-end habits. A number has no reason to care about its neighbour or the margin.
**Contradiction:** the Voynich has both common words (the top 100 cover 47 to 49%) and weak word order (0.08 and 0.17 bits here, much of it the tie). One to three numbers per word keeps the common words, but also the word order (0.47 to 0.67). Many numbers per word hides the order (0.02 to 0.10) and destroys the common words (top 100: 8 to 13%). No code here gives both. A message with weak order of its own, such as a bare list of names, might.

## The special test: does one slot move slowly?
**No, by the rule set beforehand.** 0 = no memory, 1 = always the same digit as before.

| Strongest slot | 1 word apart | 5 | 20 | 100 |
|---|---:|---:|---:|---:|
| Code c2, nearest occurrence (true digits) | 0.61 | 0.13 | 0.02 | 0.02 |
| Code c3, page by page (true digits) | 0.34 | 0.35 | 0.35 | 0.35 |
| **Voynich, slots found blind** | **0.03 to 0.04** | 0.02 to 0.03 | 0.01 to 0.02 | 0.01 |
| Voynich, slots set by hand: number of e, scribe 1 | 0.14 | 0.11 | 0.09 | 0.07 |
| Voynich, slots set by hand: d or no d, scribes 2+3 | 0.13 | 0.08 | 0.07 | 0.04 |
| Self-copying program, same hand-made slots | 0.08 | 0.09 | 0.07 | 0.03 |

- Every main slot of the Voynich drifts a little, two of them somewhat more. That is not one high slot moving slowly over fast low ones.
- Look-alike neighbours are only 1.2 to 1.4 times luck. Choosing the nearest occurrence just 5% of the time already gives 2.7 times.
- Limit: a page-by-page code followed less than about half the time (tried at 40%) looks no stronger than this drift. The slow slot alone does not exclude it; its lack of common words does.
- New words in order of appearance: a numbered list moves in blocks (0.42 to 1.00), the Voynich does not (0.04 or less).

## 3. Can it be settled without the key?
- **One number per word:** yes, mostly. That is only a renaming of the words, so the word order must survive. Earlier work here already speaks against it ([../joinfree/FINDINGS.md](../joinfree/FINDINGS.md)).
- **Many numbers per word, freely chosen:** I found no test that such a code must pass and a meaningless generator must fail. Only the key book could settle it.
- **What a test with a candidate book needs:** the exact copy and way of counting, a fixed rule turning every Voynich word into a number, and the same key shifted by random amounts as comparison. In my trial the right key stood out at 20,000 words with 30% of numbers misread (2.6 to 18 standard deviations; weakest for c4). At 2,000 words it was 3 to 10. With 60% misread it is often lost. This assumes the number system is known. It is not, and trying many books and systems would throw up false hits, so the mark must rise with every try. Output: [key.txt](key.txt).

## Corrections and count
- My first word-order figure for the Voynich came out negative. The shuffling had mixed line-first and line-last words with the rest. Fixed for all texts, after I had seen it.
- Looks at the Voynich: 13 slot fits; 17 facts for two scribe groups, twice; the slow slot blind, then with 8 hand-made slots in 4 groups; new words in 2 groups. The hand-made slots and f3 were added after the first look.
- Two languages, one message and one key book each. The IT reading was not run, as nothing positive needed checking.

**For the odds:** a compact numeral list and simple list or book codes: clearly less likely. A free-choice book code with added habits: open, but it explains less than a self-copying text does.


**After attack (2026-12-24, verdict.json: holds with limits).** Simple list and book codes clearly less likely. A messier code (uneven or re-used numbers, 25 to 40% empty numbers) is not ruled out and meets as many facts as the self-copying program. Do not write that a code explains less than self-copying does.
