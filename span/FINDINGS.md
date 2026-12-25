# How far does the first mark reach?

[Research index](../START_HERE.md) · [Methods](METHODS.md) · [Line comparisons](lines.csv) · [Matched spellings](twins.csv) · [Generator trials](synthetic.csv)

**The beginning of one word helps predict the beginning of the next, even with the whole intervening spelling held constant.** The clearest example involves EVA `ch` and `sh`. These are transcription labels. No particular sound or meaning is assumed.

On [f103v](../data/raw/beinecke_half/f103v.jpg), look at the second and third words in two lines.

```text
line 19     daiin    chey    lkeey
line 36     saiin    shey    qokeey
```

Cover the beginnings of the last two words in each row. Both rows leave `ey` and `keey`. In this example the openings change together, `ch … l` in one row and `sh … qo` in the other. ZL, IT and RF agree. This is a particularly clean illustration of a statistical preference. [Folio 106r](../data/raw/beinecke_half/f106r.jpg) has the opposite combination, `cheey qokaiin` at line 20 and `sheey lkaiin` at line 40.

## What repeats across the five hands?

[Patrick Feaster reported in 2020](https://griffonagedotcom.wordpress.com/2020/08/24/ruminations-on-the-voynich-manuscript/) that the next word begins with `q` more often after `sh…` than after `ch…`, about 30% versus 16% in his sample. I tested how far that association extends and what happens when the rest of the word, layout, and writing width are matched.

| Attributed hand | Next starts with `q` after `sh…` | After `ch…` |
|---|---:|---:|
| 1 | 127/777 · 16.3% | 131/1,613 · 8.1% |
| 2 | 397/955 · 41.6% | 275/1,172 · 23.5% |
| 3 | 292/797 · 36.6% | 322/1,624 · 19.8% |
| 4 | 9/48 · 18.8% | 3/53 · 5.7% |
| 5 | 18/86 · 20.9% | 10/119 · 8.4% |
| **Together** | **843/2,663 · 31.7%** | **741/4,581 · 16.2%** |

All five point the same way. The strongest controlled evidence comes from Hands 2 and 3. Hand 4 supplies only one informative matched group, Hand 5 eight. A held-out prediction using width and spelling actually got slightly worse for Hand 4 when given the opening.

For a fairer comparison I took forms like `cheol` and `sheol` on the same page, requiring the same remaining letters and the same position classes for both words. In groups where both openings and both outcomes occurred, `sh` preceded `q` **388 times against 324.4 expected** if the openings were interchangeable. The pooled matched odds ratio was 2.00. It ranged from 1.81 to 1.92 in the other readings or spacing treatment. Removing the two common remainders `edy` and `eedy` still gave 219 against 165.4.

[Counts and checks by hand](direction.csv) · [Tests by word family](families.csv)

## The signal peaks one word ahead

I used exactly the same 4,294 positions with room for two neighbors on each side. A value of one means equal matched odds of seeing `q` after comparing the two openings.

| Position of the `q` start relative to the `ch/sh` word | Matched odds ratio |
|---|---:|
| Two words before | 0.97 |
| One word before | 1.00 |
| **One word after** | **2.14** |
| Two words after | 1.18 |

Across line wraps, the next row begins with `q` after 15/107 `sh` words and 49/326 `ch` words, about 14% versus 15%. There were too few comparable wraps to establish a reset. The direction of the association alone cannot tell us which mark the scribe decided on first.

### A test on individual lines

Take two words on the same line that differ only by `ch` versus `sh`. Each must have an ordinary continuation, with just one continuation starting in `q`. Hide the two openings. Which was `sh`?

The rule “pick the one before `q`” gets **42 of 60 lines** right. Always picking the earlier word gets 33. The rule works in both orders, 24/33 when `q` comes earlier and 18/27 when it comes later. I kept only the first eligible comparison on each row. The 60 rows come from 20 sheets, and the approximate sheet-resampling range for accuracy is 61–82%. This is a deliberately selected two-choice problem. It says nothing about 70% accuracy on arbitrary words.

Other treatments give 29/40 with uncertain spaces joined and 40/56 each in IT and RF. The adjacent lines [f34v.4 and f34v.5](../data/raw/beinecke_half/f34v.jpg) show a success immediately followed by a failure.

In [the line list](lines.csv), `selected=True` identifies the first comparison on each row. The file includes the ten additional comparisons for inspection. [Order and overlap checks](line_tests.csv) · [Held-out position tests](position.csv)

## The opposite cue is also useful

After `sh…` the next word begins with `l` or `r` **less** often than after `ch…`. It happens 103/2,663 versus 363/4,581 times. In the matched groups the count is 42 against 73.4 expected. Removing every `q` start still leaves 36 against 56.6 expected. This matters because adding extra `q` starts mechanically leaves fewer opportunities for everything else. Words beginning in the single unit `s` show little of this contrast.

There are two places where the association could arise. The next reduced word begins with `k` more often after `sh`, 29.7% versus 21.6%. And when it does begin with `k`, its written form starts `qok` more often, 63.5% versus 44.3%. The second comparison still favors `sh` when the current remainder and the next reduced form are both fixed within a hand. Requiring both on the same page leaves little evidence, 13 against 12.7 expected.

The `lkeey/qokeey` comparison at the top is narrower. It asks whether `l` and `qo` could occupy a similar position before `k`. Within a hand, requiring both word bodies to match left 20 informative groups, all from Hands 2 and 3. In them 72 of 75 `sh` cases had `qok…` against 63.1 expected. Within a page only seven groups survive, with 8 against 6.0 expected. **There is too little evidence to treat initial `l` as a removable prefix throughout the manuscript.**

[Competing openings](switches.csv) · [All same-page contrasts](twins.csv)

## Does the pen travel a particular distance?

On the [previous length question](../restrictions/FINDINGS.md), I could measure 7,588 ordinary spaces after `s/l/r` endings. Relative to knowing the ending and two position classes, adding horizontal width saved 44.8 bits of prediction loss on held-out hands. Adding the grouped glyph count saved 76.6. Giving the count model width as well **cost** 9.9 bits. In a separate split by sheets the difference was close to zero. These are cumulative gains across the measured positions.

A word before `q` was on average wider by 8.6% of a typical word on its page. Matching the exact previous word, page and position classes reduced the difference to 0.6%, with a range from −0.8% to +2.1%. Even at equal measured widths, the separate `sh` versus `ch` test gives 152 next-word `q` starts after `sh` against 134.1 expected. Horizontal extent is a coarse measure. It cannot time a pen stroke or reveal the path the pen took.

[Measurement coverage](coverage.csv) · [Matched physical measurements](matched.csv) · [Held-out forecasts](models.csv)

## A generator that can look one word ahead

I tried a deliberately different order of construction. First generate a passage. Keep the words already made, allowing `ch` and `sh` to trade places only where the rest of the spelling and position classes match. Give `sh` about twice the usual weight before `q`, about half before `l` or `r`, and ordinary weight elsewhere. I estimated the strength on the other four hands. On real pages this single fitted parameter predicted the placements better than using the `q` cue alone in all four transcription treatments.

| Diagnostic, Hands 1–3 | Manuscript | Existing generator | With the placement rule |
|---|---:|---:|---:|
| Same-line choice accuracy | 69.5% | 50.7% | 66.2% |
| Extra frequency of `q` after `sh` compared with `ch` | +15.8 points | +2.5 | +8.1 |
| Extra frequency of `l/r` after `sh` compared with `ch` | −4.2 points | +1.1 | −1.7 |
| Eligible lines per sample | 59 | 42.9 | 49.8 |

The 32 paired trials use the same generated text in each comparison. The adjustment preserves every generated word count and every `q` position. It also changes which lines qualify. The same-line score comes close while the broader effects stay too weak. I left the original [line lab](../persistence/line-lab.html) unchanged.

The important ambiguity is that a writer could choose the next opening from the previous word, plan both openings together, or decide on the `ch/sh` distinction after knowing the next opening. A statistic that runs forward on the page can arise from any of those procedures. Evidence about the order in which the strokes were laid down would provide a different kind of test.

[Placement predictions](placement.csv) · [Simulation code](placement.py) · [Run-by-run results](synthetic.csv)
