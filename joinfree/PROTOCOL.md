# Join-free word map: do Voynich words fall into groups once the joining habit is taken out?
Written 2026-12-24 after trying settings on practice texts ([dev.txt](dev.txt): Egerton herbal, Brussels Dutch, one look-alike) and **before any Voynich score**.

**Idea.** Embeddings group words by the company they keep. In the Voynich most of that company is the join (last two signs of a word, first two of the next). So compare neighbouring pairs only with pairs that have the same join, the same place in the line (first pair, middle, last pair) and the same stretch of 2,000 words. Within such a set the expected count is known exactly. What is left over cannot be the join, the page (roughly) or the place in the line. The map is made from what is left over.

**Scores**, learned on one half (alternate 500-word blocks), tested on the other, both ways, words used at least 8 times, 400 at most:
- **repeat:** the same word pairs are over- or under-used in both halves.
- **groups:** one fifth of the pairs is hidden at a time; the map (8 directions) has to guess from *similar words* whether a hidden pair is over- or under-used, and is marked on the other half. Fixed phrases cannot do this, only words that behave alike.
Both are given as distances from chance (z), from 100 reshuffles inside the sets. Settings: scale "pe", span 2,000, 8 directions. Fixed.

**Texts, 21,700 words** (scribe 1 and its controls 10,400):
- *Hidden language, fresh books* (not used for the settings): Torrella, Vienna 4135, German F137, Paris fr. 412, Vienna 2875, Salamanca 2709, F120, F167. Each plain, and dressed in Voynich-like words: one form per word, three near-twin forms per word, seven unrelated forms chosen to suit the join, and five forms with the Voynich's own word stock forced (words then share forms).
- *No language:* look-alikes with the join only (8 ZL, 4 IT); look-alikes whose words are drawn from the same 500-word stretch (8 ZL, 4 IT), to test the page; the seven-forms writer on shuffled words (4). Also the two self-copying texts and Naibbe, reported apart.

**Practice passes** for a kind of dress if at least 6 of 8 fresh books score groups z above 3 and above every join-only text.

**Voynich, scribes 2 and 3 (ZL and IT both needed)**
- **Groups found:** both above 3 and above every join-only text.
- **No groups:** both under 2. Then every kind of dress that passed the practice is unlikely.
- **Undecided:** anything else.

**If groups are found, what makes them?** Same scores with the sets made narrower: (a) three signs on each side of the join; (b) also the same ending of the second word; (c) also the same beginning of the first word; (d) both (b) and (c), leaving only the insides of words; (e) leaving out pairs that are the same word or one change apart (copying). Real words dressed at random lose score only because less can be compared, so the dressed books run beside it as the yardstick. If the Voynich falls to under 2 where at least 6 of 8 dressed books stay above 3, that spelling habit is the explanation and not words. Only if it survives (d) and (e) do the groups look like groups of words. Even then they need not mean anything: this is not a translation.

**Odds (THEORIES.md):** no groups, with practice passed for three or more dresses: plain-language theories and ciphers with fixed words down 1 to 2 points in all, 1 and 13 up. Groups that survive everything: theories with content up 3 to 5 points in all. Nothing moves before a check by others.

## Added on the user's question (2026-12-24), before any Voynich map score
**Take one side away** ([side.txt](side.txt), join sizes only): the same map scores after dropping from every word (1) a starting q, (2) the first sign, (3) the last sign. If one side is only decoration set off by the other, words that differ just by it are one word, and dropping it should *raise* the groups score. Read as a lead only if ZL and IT both gain more than 3 over the undropped text and more than every look-alike treated the same way. Practice: dressed books given a decoration of this kind (q put before a word starting with o or k with the Voynich's own y-to-q strength) must gain from dropping it.
