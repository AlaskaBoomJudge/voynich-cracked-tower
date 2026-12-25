# A map of words by the company they keep, and flexible spelling (2026-12-23, written before any result)
**The user's idea.** If this is a language, words should fall into a map as they do in language models. Two spellings of one word should sit almost on top of each other.

**Map.** For each word: counts of the words just before, just after, and within three places in the same line. Turned into surprise scores (PPMI), 60 dimensions (SVD). Small and old-fashioned, but it can be learned from 10,000 to 35,000 words.

**Yardstick.** Split the uses of each word (20+ uses) at random into halves and map each half as if it were a word.
- SELF: closeness of a word's two halves. OTHER: closeness of halves of two different words with like counts.
- Map strength = how often the nearest half is the word's own other half. Same after shuffling words within each page: that is the part due to page and subject only.
- **Same-word score of a pair = (closeness - OTHER) / (SELF - OTHER).** About 1 if two spellings are one word, about 0 if unrelated.

**Asked.** Pairs of words that differ in one sign (unit list: middle 18). Grouped by swap (k/t, ch/sh, o/a, ...).

**Proof.** Latin, Italian, German at 10,500 and 30,000 words: as they are; with one letter written two ways at random; with one letter written two ways by page. Usable if planted swaps score above 0.6 and ordinary one-letter pairs below 0.4.

**Verdict.** FLEXIBLE for a swap if its score is above 0.6 and above what page shuffling gives, in scribes 2 and 3 and both editions. NOT if below 0.4. If the map strength of the Voynich is hardly above its page-shuffled copy, the map says nothing about spelling: NO MAP.
