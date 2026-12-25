# Are some Voynich words fillers placed by a rule? (2026-12-23, Claude Opus 5.6, checked)
Rules: [PROTOCOL.md](PROTOCOL.md). Proof: [known.txt](known.txt). Result: [voynich.txt](voynich.txt). Rebuilt and attacked by two agents and a judge.

**Answer: no listed rule or combination raises word order by half in all three scribes and both transcriptions.** 134 rules could be scored in at least one text, 87 in all six. **This clears fillers only if the real words keep word order as plain Latin, Italian or German does.** If the real words are in a cipher that hides order, or have many spellings, the test is blind.

- **What it would have seen** (planted every second, every third and marked fillers): one spelling per word 26 of 27; two spellings 6 of 9; four or eight spellings 0 of 18; Naibbe cipher 0 of 8.
- **Skipping words makes order worse.** Leaving out every second word removes nearly all of it.
- **Line ends.** No reliable sign that order runs on once edge words are skipped. The earlier +0.07 to +0.10 values came mostly from words shared by a page (within the page: 0.00 to +0.03). One weak value is left for scribe 1 with one word skipped at each edge.
- **Combinations** covered dropped words only. The judge added 486 pairs with sign-cutting rules; none passes.
- **Still open:** irregular fillers (in a one-spelling text about half the words or more), fillers inside a cipher, lost counts, many wrong spaces, scribes 4 and 5.
- **Agrees with** the GitHub project's `null_readings` (3 October 2026): 1,256 ways of ignoring part of the text, none stands out.
