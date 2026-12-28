# Does the drawing change when the scribe changes? (2026-12-27, Opus 5.6, attacked: weaker than it first looked)
Rules: [FROZEN.md](FROZEN.md). Numbers: [score.txt](score.txt). Attack: [attack/REPORT.md](attack/REPORT.md).

**In booklets D to G (f25 to f56), plants on scribe 2's sheets are wider and hold far more drawn line than those on scribe 1's. Whether another person drew them is open.** 16 sheets, 64 plants, 576 ways to deal the labels inside the booklets.

![shadows](shadows_by_scribe.png)

| | p |
|---|---|
| AI readers, lines of one thickness | .0035 |
| AI readers, plain shadows | .0017 (smallest possible) |
| AI readers, chopped lines (control) | .0069 |
| Lines minus chopped | .22: by the frozen table the design stays open |
| **No readers: line length only** | .0035; the five sheets with the most line are exactly the five of scribe 2 |
| Line amount taken out | lines .14, shadows .007, chopped .10 |

## What fails first
- **"Drawing habits change with the scribe" is not shown.** Most of the readers' score for lines is the amount of line. Shadows keep something beyond it.
- **Clusters are not people.** Scribe 1's own sheets split into kinds as well.
- **Eight simple shape measures with width taken out do not separate the scribes** (p .09; a left-out booklet 60% right).
- **The cutting was not blind.** The helper who cut the plants had read the rules, which name the sheets, and saw the writing. Hand repairs differ by scribe; taking them out does not change the result.
- **The readers are one AI model, all recognized the Voynich,** and took about a minute each. No path to the scribe labels was found, but the model's own knowledge cannot be ruled out.

## The five sheets of scribe 2
Seen after the key was opened, so a description, not a test. One reader named exactly those five as a firm group. Two named four and added the fifth as a weak fit. The fourth named three and one loose. No sheet of scribe 1 or 5 was in these groups. Scribe 5 has one sheet here: no conclusion.

## Open
One artist who drew fuller plants on some sheets, two artists, other plants, another time, more or less room for text. None was told apart here. Scribe 2 and 5 sheets also hold more words (p .007).

**Next:** match plants on amount of line and width, then ask new readers.

## Before us
Koen Gheuens and Cary Rapaport, [Can we sort plants in Herbal A and Herbal B based on images alone?](https://herculeaf.wordpress.com/2024/04/17/can-we-sort-plants-in-herbal-a-and-herbal-b-based-on-images-alone/) (2024), listed plant features that go with one group or the other and leaned toward the artist rather than the plants. New here as far as we know: readers without scribe labels, color and ink removed, the folded sheet as the unit, and a chance level.
