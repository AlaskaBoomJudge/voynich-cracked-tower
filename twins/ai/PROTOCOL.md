# Planted twins and the tiny AI: plan (2026-12-25, written before any training or measuring)
Question (the owner's idea): are ch/sh, t/k, p/f, cth/ckh, m/g, l/r one letter drawn two ways? And is p a dressed-up t or k on first lines? First we hide twins of known kinds in a real Latin herbal poured into the Voynich's lines, and see what the tiny AI makes of them.

## Planted texts (make.py, fixed random seeds)
Text A and text B carry the same kinds of twin in different letters, so a result can be told from a habit of one letter. Several plants share a text to save training.

| Kind | A | B | Meant to be like |
|---|---|---|---|
| free 50/50, common | t | r | |
| free 70/30, common | r | t | ch/sh, t/k |
| free 50/50, rare | q | g | cth/ckh |
| free 79/21, rare | g | f | p/f |
| free 88/12, very rare | x | h | m/g |
| neighbor-bound: 9% after some letters, 40% after others | u | a | the loop rule of t/k and p/f |
| page share: each page has its own share | d | n | |
| place rule: special shape at word end | s | m | long and round s |
| first-line costume: special shape on every first line of a paragraph | p | d | |
| shared costume: on first lines 30% of two letters get one new shape | m+n | c+l | p for t or k |
| line-start costume: special shape when it opens a line | c | p | |

Text V (extra): the same trick inside the Voynich itself, in signs not under question: d 50/50, y 70/30, s 50/50, n 88/12, e first-line costume, o neighbor-bound, a page share. Reason: a scale made in Latin may not carry over to Voynichese, whose signs are more alike in general.

## Models
Same script as Jackdaw. Small: width 80, 3 layers, 4 heads, 5000 steps, dropout .1. Big: width 160, 4 layers, 5 heads. Page groups 0 and 3, seeds 1 and 2. Text V: small only. The only change: validation every 250 steps instead of 100, patience 750 steps instead of 600 (saves card time). Voynich: the 8 existing copies f0..f7, seed 1.

## Measures, all on pages the copy never studied
1. **Embedding likeness**: cosine after taking out the mean of all signs with 80+ uses (as in maps.py).
2. **Swap cost** in bits, averaged over both directions so that a mere difference in frequency cancels: "itself" (how much less expected the other shape is there) and "next 3 signs" (how much worse the following signs are guessed). A free twin should cost 0 on both.
3. **Predictable choice**: given that one of the two stands here, what share of the uncertainty about which one is removed by the AI, from the signs before, and from the signs before and after. Free twin 0%, two unrelated letters near 100%.
4. For costumes: choice on first lines only, new shape against its parent(s) taken together (p against t or k).
Yardstick without AI: the same measures from plain counts of the one sign before and the one sign after (learned on the same training pages).

## Rules fixed now
- "Real pairs" = all pairs of signs in the same text that come from different letters, both with 80+ uses.
- A kind of twin is **found** by a measure if its pair beats every real pair in that text, in the average over copies; **missed** if 5% or more of the real pairs are closer; else **half found**.
- A Voynich pair is **like a free twin** on a measure if it is at least as close as the farthest planted free twin of Latin AND of text V with similar counts; **like two letters** if no closer than the closest real Latin pair; else **between**. "Like a bound twin" is said only if it falls beside the planted bound twins and outside the real pairs.
- A pair is called a free twin only if embedding, swap and choice all agree.
- The AI earns its place only if it finds a kind the counts miss, or orders the pairs differently and rightly in the planted texts.
- Known before: t/k and ch/sh choice depends on the sign before (signs/FINDINGS.md), and the embeddings of the Voynich pairs (.53 to .75) against the closest Latin pair (.39). So "not a free coin flip" would be no news for those two. The new parts are the planted scale and the size of the gap.
- What no result here can show: a twin whose shape is chosen by a strict rule of neighbors is the same thing, in the text, as two letters with different neighbors. Counting cannot part them.

**Note, before any result (same day):** the card is busy with other jobs, a small copy takes about half an hour. Order: all small copies and the big copies of text A first; big copies of text B only if time is left.
**Added before any result:** the predictable choice is also given as a hit rate: take one place of each shape; how often do the guesses say correctly which is which? 50% = a coin flip, 100% = never confused. It does not depend on how common the two shapes are, so rare and common pairs can be compared.

**Added after the first look at one copy per text (exploring, not part of the fixed rules):** for ch/sh and t/k the AI tells the shapes apart better (hit rate about .7) than the one sign before does (.6). choice.py asks what else it uses: the page (compare only places on the same page), or two and three signs before (letter chains with fallback).
