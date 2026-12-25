# Could one word have several unrelated spellings? (2026-12-23, written before any Voynich result)
**Idea (the user's "spelling thing").** If a word could be written in several ways that look nothing alike, each spelling would keep the same company. Merging spellings that keep the same company should bring back word order. [spellings/](../spellings/FINDINGS.md) only covered rules such as t = k.

**Search.** On half the pages, for the 400 commonest words, compare the words that come before and after each (within a line), less what the word's own first and last signs lead one to expect. Merge the pair whose merging most raises the likelihood of the neighbours per word merged, step by step (agglomerative, mutual-information loss as in Brown clustering). Score on the other half: order between neighbouring words after merging, against 10 mergings of equally common words into groups of the same sizes.

**A trap.** Merging words that behave alike (all prepositions, say) raises order in ANY language, because it pools evidence. So the measure is not the rise but the comparison with (a) untouched languages and (b) texts with planted spellings, at the same size.

**Planted.** Latin, Italian, German: each of the 300 commonest words gets 2, 4 or 8 unrelated spellings, chosen at random each time. Also Latin in the Naibbe cipher. The method works for a case if it puts at least a quarter of the true pairs together, and the rise over chance merging is clearly above that of the untouched text.

**Extra test, no merging needed.** With free choice among spellings, two spellings of a word have the same neighbours up to chance. Statistic: among the 100 commonest words, the share of words whose nearest partner in company is no further away than two random halves of the word's own uses. Untouched languages give the floor, planted texts the size of the effect.

**Verdict.** SUSPECT if both the rise and the partner share for the Voynich lie above every untouched language and every made-up "seam" book, in all three scribes and both readings. CLEARED for a case if the method finds that case when planted and the Voynich does not show it. Undecided for any case the method cannot find.
