# Does the Voynich behave like real magic words?

2026-12-23, Claude Opus 5.6. Plan written first: [PROTOCOL.md](PROTOCOL.md). Results: [run.txt](run.txt). Later checks, chosen after seeing those: [follow.txt](follow.txt), [check.txt](check.txt).

**Real magic words echo their neighbours strongly. The Voynich does so weakly at best.**

Source: the Latin *Ars Notoria*, transcription by Joseph H. Peterson, https://esotericarchives.com/notoria/notoria.htm (CC-BY 4.0). A rule picked 18 passages, 655 words after trimming ([list](runs.txt)), such as `lemogethom hegemochom hazachay hazatha azamachar azacham`.

Extra likeness is how much more alike neighbours are than the same words shuffled, in points out of 100.

| Text | Extra likeness (planned) | 5 commonest words per page set aside (checked later) |
|---|---:|---:|
| **Real magic words** | **+4.56** [3.15, 6.71] | no such words to set aside |
| **Voynich ZL3b** | **+0.17** [−0.15, 0.49] | +0.85 [0.59, 1.10] |
| Voynich IT2a | +0.08 [−0.21, 0.37] | +0.82 [0.56, 1.08] |
| 38 people inventing words | −0.92 [−1.29, −0.54] | −0.67 [−1.01, −0.33] |
| Latin | −0.68 [−0.82, −0.54] | −0.18 [−0.34, −0.03] |
| German | −0.63 [−0.80, −0.47] | −0.24 [−0.40, −0.07] |
| Self-copying program, three runs | +0.69, −0.19, +1.12 | +0.45, −0.26, +0.61 |

- 15 of the 18 passages lean the same way. Leaving out the longest passage gives +5.17, leaving out the two strongest +3.60.
- Neighbours identical or one letter apart: 4.97 times chance in the magic words, 1.10 in the Voynich on the same cutting.
- By the plan, the idea needed the Voynich to be clearly above zero as well. It was not. With common words set aside it is, at about a fifth of the strength.

**Echo at a distance.** Magic words are most alike side by side (+4.56), then drop to +0.99 two apart. Inside Voynich lines it is the other way round: +0.06 side by side, +1.72 [1.39, 2.06] two apart, in all three transcriptions. Part of the reason is that some kinds of word avoid following their own kind: `ch`/`sh` words follow each other 0.75 times as often as chance. The handwritten samples and the three languages do not show the two-apart pattern. Found by looking, so it needs its own test.

**Limits.** One tradition, 655 words, copied and printed over centuries. A few names and ordinary Latin words remain. The source has no original line breaks, so line edges could not be tested. Another kind of chant could echo less.
