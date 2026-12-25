# New words, new spellings, and real messy manuscripts (2026-12-24)
Attacked by two checkers and corrected by a judge; the wording below follows the judge. Rules: [PROTOCOL.md](PROTOCOL.md), [../guides/WORD_TIES_PROTOCOL.md](../guides/WORD_TIES_PROTOCOL.md). Texts: [../guides/MANUSCRIPT_LIST.md](../guides/MANUSCRIPT_LIST.md). Checkers' files: [check/](check/).

"Look-alikes" are made-up books using the Voynich's own words that keep only the tie from the end of one word to the start of the next.

1. **No simple change of spelling uncovers hidden word order in the Voynich.** The first search ([search.txt](search.txt)) mostly found new ways to cut the text. That helps the predictor in any text: clean Latin gained 0.45 bits a word, the Voynich 0.20 to 0.27, its look-alikes 0.20 to 0.29. When only spelling changes were allowed, the Voynich gained almost nothing on unseen pages: +0.002 and +0.003 (ZL), +0.011 and +0.008 (IT), against -0.018 to +0.006 in 20 look-alikes. The same search recovered part of the order in real books with planted loose spelling (+0.150, +0.097) but nearly missed it in a third, weakly ordered book (+0.014). So simple, regular loose spelling over a well-ordered text is unlikely. A weakly ordered text, several unrelated spellings per word, and ciphers with several signs per letter stay open.
2. **Wrong spaces alone do not explain the Voynich's weak word order.** Latin and French with words cut, joined, both, or with all spaces placed at random still show 0.65 to 1.86 bits of order a word, against about 0.25. Cutting raises the figure for a dull reason: pieces of one word now stand next to each other. Joining hardly changes it at equal length. Such texts also have far too many different words. Warning: the simpler neighbour-word count (4) is easily fooled. With half the words joined, or all spaces random, Latin and French drop to about the Voynich's level or below.
3. **Most of the word order this predictor finds in the Voynich is the tie between the end of one word and the start of the next:** about 85 to 90% for scribes 2 and 3, 75 to 90% for scribe 1. In two Latin books about 20%, in Vienna 4135 about 35%. A small rest is real: common words favour certain neighbours two to three times as strongly as in the ZL look-alikes. This does not show whether there is language underneath, since a text written with a strong joining habit gives the same picture.
4. **One real manuscript out of 18, Vienna 4135 (Latin, heavily abbreviated), scores as low as the Voynich on the simple neighbour-word count** (40 to 50 against 44 to 55, at 21,500 words). By the rule set beforehand, a real text can score that low. The match is weak: 1.4 to 2 times the Voynich in samples of 10,300 words, four to five times in samples of 5,000. Copied by 18 modern volunteers, mostly unchecked pages. It scores low because it has twice as many different words, each seen too seldom. Messy writing has not been shown to explain the Voynich.
5. **Vienna 4135 is probably weak in a different way, but the swap test cannot tell whether the Voynich hides a language.** Swapping words only with words that share their first two and last two signs costs Vienna 0.22 to 0.29 bits per moved word, the Voynich 0.05 to 0.08, look-alikes about 0. With its words renamed one-for-one into Voynich words, Vienna still scores 0.16 to 0.18.
   - **The worry about near twins (chedy, cheedy) was justified:** giving each real word three near-twin spellings cut the score four to seven times, to Voynich level in two of five books.
   - A Latin herbal written with up to seven unrelated forms per word, each chosen to suit the word before, matched the Voynich on all the word-order numbers, but not on its small stock of words (7,400 kinds against 4,512). Its settings were picked after seeing nearby results. It shows what is possible, not what is likely.
   - The test argues against an ordinary text with one steady form per word, and no further.

## Withdrawn or corrected
- "93 to 97%" for the word-ending tie: too high; a look-alike partly learns its own text by heart.
- Proof of the first search ("0.21 to 0.80" and so on): clean books gain from it too, so 62% (Latin), 92 (Spanish), 91 (Italian), 70 (German) of the fair ceiling was reached.
- The one-sign version of the swap test (0.41 and so on): void. Look-alikes of Vienna, which have no deep order, score higher than Vienna itself.
- "Joining words lowers the order from 0.69 to 0.53": came from comparing texts of unequal length.

## Profile any explanation must match (scribes 2 and 3, ZL and IT)
Total order 0.26 and 0.23 bits a word, 85 to 90% of it the join; swap score 0.08 and 0.07; neighbour tie 53 and 43; 4,500 kinds of word, the 100 commonest covering 50 and 48%; 10.3 and 10.4 bits a word. Nothing built so far matches it all and can still be read back.

| Idea | Where it stands |
|---|---|
| Ordinary language, messily written | Unlikely, not disproved |
| Language with loose near-twin spellings | Does not fit by itself: total order falls too low, or the join carries too little |
| Simple cipher (one sign or chunk per letter, one code word per word) | Out, except over the weakest-ordered books |
| Three chunks per letter, or Naibbe | Leaves far too little order (0.01 to 0.07) |
| Several unrelated forms per word, chosen to suit the word before | Can match every order number; needs too many different words, or cannot be read back |
| Joining habit only, no meaning | Matches total order and word coverage; misses neighbour tie (18 to 22 against 53, ZL) and swap score |
| Self-copying programs | Too little order, join share and tie |

## Next test, proposed by the judge
A meaningless text with both habits: the Voynich's joining habit, and copying with small changes from nearby lines. Fix the settings on scribe 1, judge once on scribes 2 and 3 against the whole profile. If it fits, the small extra needs no language. If it misses the neighbour tie or the swap score, that extra is the best place to look for a hidden text.
