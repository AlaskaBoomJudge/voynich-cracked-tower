# Letter maps of Jackdaw (Voynich) and Monedula (Latin): plan
2026-12-25, written before any letter map was looked at. Idea: the owner.
**Names:** Jackdaw = the tiny GPT trained on the Voynich. Monedula (Latin for jackdaw) = its twin trained on a Latin herbal poured into the same layout.
- **What is compared:** for each sign (1) its embedding, (2) its behavior: how much worse the guesses get if it is swapped for another sign in unseen pages. Behavior counts most; embeddings of a tiny model are noisy. Repeat over all 8 copies and several seeds; keep only what repeats.
- **Yardstick without an AI:** plain neighbor counts of each sign. The AI is only useful if it beats this.
- **Answer key in Latin:** vowels a e i o u against the rest; c/k, i/y, u; chance = random groups of the same size.
- **Planted twins in Latin (retrained):** (a) one letter written two ways at random; (b) one letter with a special shape on the first line of a paragraph; (c) at line starts; (d) one word spelled two ways. The method must find them before it is used on the Voynich.
- **Voynich questions, fixed now:** vowels: is there a group that behaves as the Latin vowels do in the test? Same letter: p with t or k, f with k or t (first lines); ch with sh; the four cth-type signs; a with o; r, s, l; m with other line-end signs; in, iin, iiin.
- **Direct check in the text:** each pair the AI proposes is then tested by counting: do the words match after merging, more than with random merges and more than planted non-twins?
- **Not to be claimed:** matching a Voynich sign to a Latin letter by position on the two maps. Two maps can be turned to fit; earlier work here (guides/, recut/) found such matches fail their own tests.
- **Known before:** poem/FINDINGS.md found no readable vowels by simpler means.
