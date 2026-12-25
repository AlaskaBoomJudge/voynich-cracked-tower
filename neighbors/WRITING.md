# Can you reproduce a drawing break by hand?

The exercise starts with words already available. It tests only the mechanism for getting around a drawing. **Several apparent spelling rules can be imitated simply by choosing the break well.** A few short edits reproduce other features. Neither method covers everything.

## Try this on an ordinary line

Imagine a drawing comes between two words. You have enough room for one more mark on the left, and you know what the next word is. Use four instructions.

1. If the right word begins qo, drop q.
2. If it originally begins with bare k, t, p or f, add y instead.
3. If it originally begins with a, add d instead.
4. If the right word changed and the left word ends in r, l or s, add y to the left word.

For example, in an uninterrupted part of f4r.9 the reading is `kor aiin`. The exercise produces `kory [drawing] daiin`. The edited pair is an invention for the experiment. The rule would require knowing the next start before completing the previous word. An already decided phrase or a source text would suffice. There is no need to count symbols or make a random draw for these changes.

## Comparison

I found 173 eligible lines with a single drawing and at least one usable uninterrupted comparison line on the same page. They come from 62 pages. Each comparison line had to occupy the same paragraph role and differ in length by no more than two words. There were 332 distinct comparison lines, some reused. I averaged the available comparisons for each target, then gave each target equal weight. I excluded lines with unreadable words or fewer than four words.

- **Fixed place** means putting the break at the same fraction of the comparison line, rounded to a word boundary.
- **Choose place** means leaving the comparison text completely intact and selecting the highest-ranked space from the [location model](../replication/FINDINGS.md) trained on the opposite sheets. The score is allowed to search the whole line. A historical writer might have had far less freedom.
- **Edit** means applying the four instructions at the fixed place.

The percentages here use **all** test breaks. Other tables in the project condition on specific families, giving different denominators.

| Feature at a break | Real | Fixed place | Choose place | Edit |
|---|---:|---:|---:|---:|
| Left ends ly, ry or sy | 11.0% | 2.3% | 2.7% | 7.3% |
| Left ends in any y | 53.2% | 37.3% | 54.6% | 42.4% |
| Right begins qo | 4.6% | 15.1% | 4.9% | 0% |
| Right begins bare k/t/p/f | 0% | 6.2% | 0.6% | 0% |
| Right begins y before k/t/p/f | 7.5% | 2.4% | 9.8% | 8.5% |
| Right begins d, s or y before ch/sh | 11.6% | 0% | 2.3% | 0% |
| Same symbol on each side | 10.4% | 1.2% | 5.1% | 6.7% |

The zeros for bare tall glyphs and qo in the edit column are imposed by the rule. The former matches these data and the latter misses real exceptions. The unchanged-line search fits overall y and qo remarkably well. Both methods miss the d/s/y plus ch/sh starts.

## A check on the failures

For each comparison line, allow a separate, perfect choice of break for each desired feature. Even that choice cannot find a particular restart if it occurs nowhere inside the comparison line. This gives an upper bound for this sample and weighting, with a random comparison line drawn from the matched group. It does not limit a writer free to choose a different source line, reorganize several lines or change word division.

A ly/ry/sy ending was available at some internal space in 5.7% of the weighted comparison lines versus 11.0% of real breaks. The uncertainty in that difference includes zero. A prefixed ch/sh was available in 3.6% versus 11.6% observed. The apparent excess weakens if a detached d, s or y is counted with the following word, raising potential availability to 8.2% against 12.7%. It also weakens with exact length matching. The [separate whole-line test](FINDINGS.md) is similarly inconclusive about whether words had to be changed.

**The positional pattern itself is clearer.** Across all pages with a marked break, I counted eligible ch/sh starts alone or with d, s or y attached. There are three distinct rates.

| Position | With a prefix | When a separate small mark can also count |
|---|---:|---:|
| Ordinary position in a stretch of writing | 101/2,870 (3.5%) | 5.0% |
| First word after a drawing | 48/232 (20.7%) | 23.7% |
| First word on a continuation line | 193/350 (55.1%) | 56.8% |

All three transcriptions show that ordering. For example, the right of the leaf on [f7r.2](../data/raw/beinecke_half/f7r.jpg) starts `dchey`. The d is part of the transcription. We cannot see the writer choosing between dchey and chey. Treating it as a removable prefix is a hypothesis.

These comparisons make a useful target for any proposed quick procedure. It must explain why an interruption partway across a line resembles the right margin on the outgoing side in some respects, while the incoming side is only partly like starting a new line. A single reset of every feature is too crude.

## Reproduce

Run `python -B neighbors/retouch.py` for [the experiment](retouch.txt) and [each matched pair](retouch.csv), then `python -B neighbors/loose.py` for [the detached-mark check](loose.txt). These tests were suggested by the results on this manuscript. They are exploratory, including the choice of the four instructions. The simple changes cannot create the underlying words, and the comparison does not measure historical writing speed.
