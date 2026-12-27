# Does the Voynich look dictated? Compared with Kelley's angel language
2026-12-26, Claude Opus 5.6; the owner's question. Not attacked. Rules first: [PROTOCOL.md](PROTOCOL.md). Numbers: [test.txt](test.txt).

In 1583 Edward Kelley spoke invented words aloud and John Dee wrote them down. 40 calls, about 95 words each, against Voynich pages, volunteers and Latin cut to the same size. 1 = chance in the first three rows, 0 = nothing in the others.

| | Kelley, dictated | Voynich A | Voynich B | Volunteers, silent | Latin |
|---|---:|---:|---:|---:|---:|
| Look-alike words side by side (3+ letters) | 0.6 | **1.4** | **1.3** | 1.4 (few cases) | 0.4 |
| Same word twice running | 1.0 (5 cases) | **1.5** | 1.25 | 0.55 | 0 |
| Row starts like the row above | 1.2 | **0.4** | **0.6** | 1.0 | 1.0 |
| Special row starts | 0.00 | **0.17** | **0.18** | 0.02 | 0.01 |
| Special row ends | -0.03 | **0.10** | **0.11** | 0.01 | -0.01 |

**The Voynich does not look like Kelley's dictation on any of these.** Kelley comes out nearer to Latin and the volunteers.

- **Guess wrong:** I expected chant-like near-twins side by side. Kelley has fewer than chance.
- **Guess right:** no special row edges.

**Did Dee's loose spelling hide look-alikes?** No. With letters that sound alike lumped together, look-alikes next door stay below chance: 0.68 [0.39, 1.00] with light lumping, 0.50 [0.30, 0.72] with heavy ([sound.txt](sound.txt)). When 2% of words were planted as loosely spelled near-twins, the check found them at once (3.0).

**Dictated first, copied into the book later (the owner's idea)?** Special line edges and top lines would then be the copyist's work. But if a running draft was cut into new lines, words should flow across the book's line ends as they do mid-line. They hardly do: 0.01 to 0.02 bits against 0.12 in style A, 0.03 to 0.05 against 0.23 to 0.26 in style B. Taking off the known extra signs at line starts does not bring the flow back ([plain](../../plain/FINDINGS.md), not attacked). Left open: a draft copied line for line, or lines that were separate items from the start.

**Limits.** One speaker and one writer. Rows follow a plan of 49 units, not a page edge, so missing row edges say little. Word breaks are partly Dee's. A dictated text that the scribe respells to fit the page is not excluded.

**Credit:** transcript from [Alexander Boxer's voynich-attack](https://github.com/alexanderboxer/voynich-attack); it is not copied here.
