# Can new words or new spellings bring hidden word order out of the Voynich? (user's idea, 2026-12-24)

Written before any score. Known already: merging spellings by a small word-pair search raised word order in the Voynich by 0.077 bits and in look-alike books by 0.044 ([../spellings/FINDINGS.md](../spellings/FINDINGS.md)); all chunk levels looked unlike language ([../levels/FINDINGS.md](../levels/FINDINGS.md)). New here: a much stronger predictor, moved and removed spaces, deleted signs, learned chunks, and every change also given to the look-alikes.

**Trap.** With enough changes any text can be made to match a number. So nothing is tuned toward a language's number. Each text gets the same list of changes and the same search, and results count only on pages the search did not see.

**Predictor** (recut.cs). Reads the text sign by sign and guesses the next one, learning as it goes, from about 20 views at once (last 1 to 6 signs, word so far, the words before, their beginnings and endings, place in line), mixed by a small learned layer. Same aim as a large language model, built for texts of 20,000 words.

**Order bits (D).** Cost of the text with its words shuffled, minus cost of the true text, in bits per original word. Words are swapped only within blocks of 500 words and within the same place in line (first, middle, last), so page vocabulary and line rules do not count. The shuffle is done on the original words, before any change. Merging signs can only remove true information, so if D rises after a merge, a hidden regularity has become visible.

**Changes** (about 170, the same recipe for every text, on its own 12 commonest signs): treat two signs as one; delete a sign; collapse runs; cut words after or before a sign; remove all spaces, then cut after or before a sign, or let the text form its own chunks (50, 150, 500, 1,500 joins); join short words to a neighbour; join words in pairs; drop the first or last 1 or 2 signs; keep only the first or last 2. A greedy search adds up to 6 changes, each worth at least 0.01 bits, on one half (alternate 500-word blocks). D is then measured on the other half, after learning on the first. Both directions, averaged.

**Texts, 21,700 words:** Latin, Italian, Spanish, German, clean and damaged two ways.
- *Spelling damage:* 3 common letters each get a second shape at random, one meaningless sign is dropped in at random after 1 letter in 8, 1 letter in 10 is doubled.
- *Space damage:* true spaces are removed and new ones put after 3 common letters.
Voynich: scribes 2 and 3 together, scribe 1 (10,400 words), ZL and IT. Look-alikes: 8 seam books of each group (scribe's words, only word-end to next-word-start tie kept), 2 self-copying texts, Naibbe.

**Proof.** The search works on spelling damage (or space damage) if held-out D wins back at least half of what the damage took, in 3 of 4 languages. A part that fails gives no verdict on that kind of change.

**Reading the Voynich** (gain = held-out D after the chosen changes minus D before):
- **Lead:** in ZL and IT of the same group the gain beats all 8 seam books of that group, and D after is also above all of them by 0.05 bits or more. Then look at which changes, and whether both readings chose the same.
- **Looks like a language after the change:** as above, and D reaches half of the weakest clean language.
- **No:** gains within the look-alikes' range. That says no simple change of this kind uncovers order. It leaves true ciphers, many unrelated spellings per word, and invented text open.

**Changes made after practice on Latin, Spanish and German only, before any Voynich or look-alike number:**
- Space damage does not hide order, it adds to it (Latin 0.84 clean, 2.72 with moved spaces): pieces of one word now stand next to each other. So "win back half of the loss" means nothing there. The space rows are kept as information, and a second damage is added: half of all words are run together with the next (*joined*).
- For speed, after the first round only the 40 best changes of that round (plus the three kinds of joining) are tried again.
