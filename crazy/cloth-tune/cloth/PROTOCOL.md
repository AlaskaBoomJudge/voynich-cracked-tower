# Concept 1, cloth: rules fixed before scoring the Voynich (2026-12-24)
**Earlier work here.** `src/vertical_echo.py`: words are not like the word directly above (adjacent-ish lines, one-edit likeness). `PLAN.md`: word starts in ink line up mildly with lines 1 to 5 below. Neither looked at single signs, at lines further down as separate rows, or at slants. Reference list: one outsider tried column-wise reading (failed).

**Picture.** Lines stacked, counted from the left edge. Four grids: signs without spaces; signs with the space as a cell; signs with runs of e and of i counted once; words. Text after a drawing break, line's first and last word, and paragraph top lines are blanked but keep their place. ch, sh and benched gallows are one sign.

**Main score (one number).** For lines d = 1 to 6 apart and sideways step s (signs -8..8, words -3..3) count equal cells, rare signs weighing more; subtract the average at the four steps to either side (this removes "nearby lines are alike"). Take each d,s alone and each straight or slanted run (s = k x d, k = -3..3) summed over d = 1 to 6. The score is the largest of all of these over all four grids, in units of its own chance spread.

**Two chances, both must be beaten (p = the worse one).** *Slide:* each line slid by its own random step (signs -4..4, words -2..2). Keeps every line whole and nearby likeness. *Swap:* lines trade places inside blocks of 6. Keeps left-edge habits by column.

**Pass:** p at most 0.002 in ZL and IT for the same scribe, the same place in the grid, and excess positive in at least two thirds of the sheets. **Dies** if p > 0.05 for scribes 1, 2, 3 and 2+3. Between: something odd, not cloth.

**Practice.** Must be found: join-only fakes with a share of cells copied from the cell d rows up and k steps over (straight and slanted), and a repeating tile of threads seen through random cells. Must not: habit-keeping fakes (Voynich words traded within the page, same first and last sign and place), join-only fakes, self-copying fakes, Naibbe, real prose. At most 1 in about 20 at p 0.05 and none at 0.002. Verse with refrains may pass honestly.

**Written before any Voynich scoring (after the first practice runs).** Copying of 3% of the cells was already found at 7 spreads, so the practice doses were lowered to 1, 2 and 5%, and a loose plant was added (place off by up to one step). To save time each Voynich run uses 400 chance copies; only a run with p at most 0.02 is repeated with 2,000. No change to the score, the pass mark or what kills it.
