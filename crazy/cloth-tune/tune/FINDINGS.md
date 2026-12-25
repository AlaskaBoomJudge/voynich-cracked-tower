# Is it a tune? No sign of it, after a false start. (2026-12-24)

**Attacked afterwards and corrected: read [the corrected summary](../../FINDINGS.md) first.**
**The first score did reach the mark for scribe 3. The cause is doubled words, not music.** [Rules](PROTOCOL.md), [code](tune.py), [first score](voynich.txt), [follow-up](phase.txt).

The test looks for a stretch whose pattern of repeats comes back on the same page with every sign changed, as a tune does when sung higher or lower. No guess about which sign is high is needed.

| | First score, p (ZL / IT) | Doubled words taken out, p (ZL / IT) |
|---|---:|---:|
| Scribe 1 | 0.17 / 0.69 | 0.86 / 0.65 |
| Scribe 2 | 0.011 / 0.011 | 0.29 / 0.77 |
| Scribe 3 | 0.001 / 0.002, all 8 sheets | 0.16 / 0.60 |

**What went wrong.** Read `qokedy qokedy` from two starting points: `edyqokedy` and `yqokedyqo` have one repeat pattern and no sign in common place by place. Pairs like this head the list for scribes 2 and 3. My chance copies moved words around the page and so broke up doubled words, a known habit they should have kept. Fakes with no tune but with extra doubled words set off the same score (2% extra: p 0.04; 4%: p 0.01).

**The follow-up** skips stretches in which a pair of neighbouring signs comes twice, and asks for at least two new signs. It was written after seeing the first result, so it can explain that result away but could not have proved a tune.

**Would a tune have been seen?** Old tunes written in letters and moved up or down: yes, 5.4 times chance in the first score, 2.7 in the follow-up. Tunes hidden in Voynich-like fakes: the first score found them from 5% of the text, missed 2%. The follow-up found 5% at scribe 3 size and 10% at scribe 1 size, but missed 5% there. The first score gave no alarm in 28 fakes and 13 real or made texts (lowest p 0.04), run with 100 copies, so 0.01 was the smallest p possible.

**Second test, blind.** Learning which signs are high or low on half the sheets worked on tunes but also raised alarms on a fake and on German prose. It was not run on the Voynich.

**Limits.**
- A tune repeated only at the same height is mostly invisible, and so is one whose returns lie wholly inside single words.
- Phrases built on one repeated pair of notes are skipped by the follow-up.
- A tune sung once, never returning higher or lower, cannot be ruled out.
- Exact changes are needed: every sign must stand for one note.
- The old tunes were written down from memory.
- The follow-up used 200 chance copies. The pooled 2+3 run was stopped early to make room for it; its first 200 gave 0.005 in ZL, from the same cause as far as I can tell.
