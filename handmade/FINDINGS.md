# Do people inventing words by hand do what the Voynich scribes did?

2026-12-23, Claude Opus 5.6. Plan: [PROTOCOL.md](PROTOCOL.md). First run: [run.txt](run.txt). After corrections: [run_corrected.txt](run_corrected.txt). Five agents then tried to break the results, one of them rebuilding the tests without seeing the code: [attack_verdicts.txt](attack_verdicts.txt) holds the other four reports.

Samples: 38 files from [Gaskell and Bowern (2022)](https://ceur-ws.org/Vol-3313/paper4.pdf). One agent reports that at least three were written by the experimenters.

| Measure | Handwritten | Voynich | Latin, German |
|---|---:|---:|---:|
| Look-alike neighbours, as planned (corrected) | 1.03 [0.77, 1.36] | 1.33 [1.24, 1.42] | 0.34, 0.45 |
| Same, each unit's 5 commonest words set aside (agent, chosen later) | **1.77** [1.39, 2.25] | 1.60 [1.47, 1.72] | 0.64, 0.46 |
| Line openings differ from mid-line words | +0.036 [0.014, 0.057] | **+0.228** [0.207, 0.249] | +0.026, +0.023 |
| Line closings | +0.018 [−0.002, 0.040] | **+0.110** [0.094, 0.126] | −0.005, +0.010 |

- **Look-alikes: the planned test failed, but it was hiding an effect.** Volunteers avoid doubling their favourite little words, as real languages do. Among their other words they put look-alikes together about as much as the Voynich does. The planned test would have missed a Voynich-sized effect about half the time.
- **Line edges: volunteers do not reproduce them.** At matched sizes a Voynich page beats a writer in 89% of pairs for openings. About half the closing effect is the two signs `m` and `g`.
- **The self-copying program does show line-edge effects** when its own lines are kept: +0.11 to +0.13 for openings, +0.12 to +0.14 for closings. Its authors wrote line rules into it. The near-zero figures in the first run came from my re-wrapping its lines.
- A plain writing habit, such as special letter forms at line edges, would be enough to give the effect. It would sit equally well on meaningful or meaningless text.

## Bugs found and fixed

One-letter words were counted as look-alikes, against the plan (0.88 became 1.03). Generated controls had lost their own lines. Still open: words on either side of a drawing count as neighbours in Test A, and the Italian file is read in the wrong encoding.

## Already known

The agents' literature check reports that line-edge effects have been known since Currier (1976), and that a 2026 preprint by [Rozanova and Temerev](https://arxiv.org/pdf/2608.17096) already measured look-alike neighbours. It gives a plant catalogue by Linnaeus 2.57 against 1.12 for the Voynich, so an excess does not point to chant in particular. **Lists are a serious alternative.** I have not read these papers myself. **Corrected later the same day:** the 2.57 comes from one-letter citation marks in Linnaeus. With words of two letters or more it is 0.08, so it is not a reason to favour lists. See [lists/FINDINGS.md](../lists/FINDINGS.md).
