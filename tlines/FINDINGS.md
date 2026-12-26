# Lines rich in t sit next to lines rich in t
2026-12-25, Claude Opus 5.6. Not yet attacked by a second agent. Rules, later additions marked: [PROTOCOL.md](PROTOCOL.md). Numbers: the .txt files here.

**Verdict: real, but not special to t.** Most sign choices bunch this way. t against k is among the strongest; k alone hardly bunches. Normal books bunch too, on average about a third as much.

"Link": how much likelier than chance two signs from neighboring lines agree. 0 is none, 1 is always.

**Three numbers**
1. **t against k: +0.044** (2,650 line pairs, z 6.6, p .0005, the smallest possible). After a t-rich line 37.6% of t+k are t, after a t-poor one 29.8%; with lines shuffled within the page, 34.7 and 33.0%. Shuffled only inside paragraphs: +0.018 (z 3.5, p .0005).
2. **Not word copying:** +0.046 without words found in both lines, +0.048 without near-twins, +0.037 against what each word frame takes on other sheets.
3. **All letter pairs:** Voynich mean +0.025; 17 long books +0.008 (highest +0.015); seven manuscripts in their own lines +0.005 (highest +0.014).

**Reach:** +0.044, +0.028, +0.023, +0.007 at one to four lines. Mixed over paragraph borders.

**Where:** both halves of the sheets, both styles, scribes 1 to 3, and the IT2a reading. "Not in scribe 3" is not supported: he scores +0.045, though the stricter shuffle leaves him unclear (p .12, fewer lines).

**Normal books:** only 1.6% of letter pairs in the long books reach the t/k value, but half of those books have at least one. High, not unheard of.

**Fakes:** no program matches the book (+0.043 on the same pages). Our tiny model with open settings gets +0.026, the skribe +0.016, E3 +0.007 to +0.012, the syllable program 0. The self-citation text gets +0.028 and bunches other signs more than the book, but that is one text.

**Surprise:** the clue was the tip of something general. Still, for its frequency, t bunches most of all common signs (+0.135; k +0.017), and the other signs of a line do not explain it away.

**Limits**
- Much of it is slow drift and paragraph flavor. Shuffling only within blocks of four lines leaves +0.010 (p .016; .14 allowing for 13 choices). The rate of t alone survives (.007).
- Under that shuffle the lead over books shrinks to about double, and one Latin book equals the Voynich.
- The clue came from this same text, and the all-pairs comparison with books was added after seeing results.
- Books were poured into Voynich lines, so their own paragraphs were lost.
- The cause is open: subject, habit, copying with changes or a drifting cipher setting would all fit.

**Tried:** 32 sign choices under 3 shuffles, about 45 slices and breaking tests, 35 books, 7 manuscripts, 24 program and control versions. False alarms on line-shuffled copies: 4.5% at the 5% level.
