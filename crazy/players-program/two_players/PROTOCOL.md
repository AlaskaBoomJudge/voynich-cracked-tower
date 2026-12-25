# Two players: plan, written before scoring the Voynich (2026-12-24)
**Earlier work here:** lists/FINDINGS.md (likeness two apart is real, tiny, and more than half of it is a by-product of neighbour rules) and lists/zigzag.txt (no strong zigzag). No earlier test for hidden two-stock turns was found.

**Question:** do words 1, 3, 5... come from a different stock than words 2, 4, 6...?

**Main score (W), needs no knowledge of who starts.** Each word is described by its starts, endings, signs, length and, if common, itself. On half of the sheets, find the one mix of these that zigzags most at distances 3 to 7 within a line (weights -1/2, +1, -1, +1, -1/2, which cancel any smooth fading). Score that mix on the other half. Average over 20 random halvings, both ways. Distances 1 and 2 are left out because neighbour habits explain most of them.
**Second scores:** R = the turn restarts at each line (same words favour the same parity on different sheets; places 3 to next-to-next-to-last only). C = the turn carries over to the next line (zigzag between neighbouring lines, distances 3 to 13).
An unread word keeps its place in the count. Drawing breaks end a stretch for neighbour habits, but not the count.

**Chance case:** 999 copies in which inner words are moved about only inside their own line. First and last words stay. Moves are weighted so that these are kept: last sign with next first sign, first with first, last with last, same word, one-stroke look-alikes, and which signs like second and next-to-last place. Page, sheet and line vocabulary are kept exactly.

**Pass mark:** W at p 0.002 or better in ZL and in IT, for scribe 1 or for 2+3, with 2 and 3 singly pointing the same way. R or C alone: 0.0007 (1 in 1000 copies is the finest step, so none may beat it).
**Killed if:** W does not reach it, while practice shows two real stocks would be seen.
**Practice.** Must be found: odd words from one stock and even from another, with 10 in 100 lapses, restart and carry. Must not be found: join-only fakes, self-copying text, Naibbe cipher, real books. Weaker mixes are run to learn the smallest thing the test can see.

## Amendment after practice, before any Voynich score
- W found two stocks in the 2+3 frame (z 17.9 to 20.2; 3 to 3.7 for weak mixes) and stayed quiet on most rivals, but plain Latin reached z 2.6 (p 0.005). **W must reach z 4 and p 0.001.**
- W is weak in the scribe 1 frame (z 3.2 and 2.1 for a full plant). For scribe 1 only R can decide.
- R was clean: 5.8 to 50 on restarting plants with 10 in 100 lapses, never above 1.8 on rivals. **R must reach z 4 and p 0.001** (0.0007 was not reachable with 999 copies).
- C gave z 5.1 on plain Latin, so it cannot tell players from ordinary prose. **C is reported, but cannot pass.**
- With a quarter of the turns lapsing nothing was found. Such a game stays untested.
