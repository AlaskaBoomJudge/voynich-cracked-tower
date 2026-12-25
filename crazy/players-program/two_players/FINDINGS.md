# Two players taking turns: no sign of it (2026-12-24, Claude Opus 5.6)

**Attacked afterwards and corrected: read [the corrected summary](../../FINDINGS.md) first.**
Plan and its one amendment: [PROTOCOL.md](PROTOCOL.md). Numbers: [practice.txt](practice.txt), [voynich.txt](voynich.txt).

**Odd and even words do not come from different stocks, as far as this test can see.** It can see a turn that restarts at each line well. It sees a turn that runs on without restarting only if the two stocks are almost separate.

z is the distance above 999 copies with the same lines, the same page words and the same neighbour habits. The pass mark was 4.

| | Zigzag, any start (main) ZL / IT | Restart at each line ZL / IT | Carry on to next line ZL / IT |
|---|---:|---:|---:|
| Scribes 2 and 3 | -0.8 / -1.2 | +1.7 / +2.5 | +1.7 / -0.2 |
| Scribe 1 | -1.0 / -0.3 | -0.9 / 0.0 | -0.9 / 0.0 |
| Scribe 2 | 0.0 / -0.8 | +0.9 / +1.0 | -0.3 / +0.5 |
| Scribe 3 | +0.2 / -0.9 | -1.1 / 0.0 | -1.2 / -1.5 |
| *Planted: two full stocks, frame of 2+3, 10% lapses* | *+20.2* | *+50.0* | *+18.2 (planted to carry on)* |

The +2.5 (p 0.023 in IT, 0.055 in ZL) is far from the mark, and neither scribe shows it alone.

## What the practice says it can see
- **Turn restarts at each line, scribes 2+3:** found even when only 60 in 100 of a player's words come from the own stock and 40 from the other (z 5.9).
- **Same, scribe 1:** found at 80 against 20 (z 8.0), missed at 70 against 30 (z 3.3).
- **Turn carries on, scribes 2+3:** found with two full stocks (z 17.9). Weaker mixes and a word list cut in two at random reach only 3 to 3.7 on the main score, so they would be missed.
- **Turn carries on, scribe 1:** too little text. Blind.
- **A quarter of the turns lapsing:** blind everywhere.

## Limits
- The planted players drew words from the whole book, without page vocabulary. Real players might be harder to see.
- Single scribes 2 and 3 were not practised separately.
- The restart score is not proof of players: the Latin verse herbal of Macer reaches 4.3. That text was scored after the pass mark was set and after the Voynich, because the first practice run stopped before it. Verse has fixed places in the line. The Voynich did not reach the mark, so this changes nothing here.
- The carry-on score also fires on plain Latin prose (5.1). It was barred from passing before the Voynich was scored.
- First and last words of a line, and words beside a drawing break, are not scored.
- ZL and IT read the same pages, so their agreement is not a second proof.
