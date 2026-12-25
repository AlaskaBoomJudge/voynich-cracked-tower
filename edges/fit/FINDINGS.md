# Did the next word fail to fit?

**No sign of it.** The space left at a Voynich line end says nothing about the width of the word that opens the next line. A copyist carrying whole words from line to line would have left a clear trace. Real medieval copyists leave only a faint one, because they break words over the line end, so on the main score alone copying is not excluded. A second check, thought of afterwards, finds no broken words in the Voynich either.

[Plan and amendment](PROTOCOL.md) · [Voynich output](run.txt) · [Practice](practice.txt) · [Real manuscripts](real.txt) · [Checks added afterwards](after.txt), [more](after2.txt)

## The question
When a finished text is copied, a line stops because the next word is too wide. So lines with much space left should be followed by wide words. The score is the correlation between the two inside each page: 0 means no link. Space left counts both the physical gap at the right edge and any shortage of writing in the line, so stretching and squeezing cannot hide it.

## Result
| Lines | Line ends | Link, ZL | Link, IT |
|---|---:|---:|---:|
| **Scribe 3, star pages (main score)** | 783 | **-0.01** [-0.12, +0.07] | 0.00 [-0.11, +0.09] |
| Scribe 3, all | 806 | -0.01 [-0.11, +0.07] | 0.00 [-0.12, +0.08] |
| Scribe 2 | 822 | +0.02 [-0.07, +0.11] | +0.05 [-0.05, +0.11] |
| Scribes 2 and 3 | 1,628 | +0.01 [-0.05, +0.08] | +0.03 [-0.04, +0.08] |
| Scribe 1 | 526 | -0.03 [-0.11, +0.05] | -0.04 [-0.11, +0.04] |
| All scribes (added afterwards) | 2,207 | 0.00 [-0.05, +0.04] | +0.01 [-0.05, +0.06] |

Ranges draw whole sheets again (only 7 sheets in the main row, so that range is rough). Counts are for ZL. ZL and IT read the same pages and are not two confirmations. Taking a likely added first sign off, using only words without one, or using the drawn width instead of the usual width changes nothing: every figure lies between -0.04 and +0.07, none below the 1% luck level.

## Practice
| Text poured into scribe 3's page shapes | Link | Found |
|---|---:|---:|
| Fixed text, no adjusting | 0.35 | 40 of 40 |
| Fixed text, stretched and squeezed | 0.33 | 40 of 40 |
| The same, a quarter of the overflowing words split | 0.36 | 40 of 40 |
| Words chosen to fit | -0.01 | 0 of 40 |
| Lines made as wholes | -0.01 | 1 of 40 |
| Fixed text, words split wherever there is room | 0.06 | 2 of 20 |

**Seven real manuscripts with measured lines** all lie above zero, but low: Salamanca 0.035, Paris 412 0.035, Vienna 4135 0.036, Frederick 0.043, Vienna 2875 0.064, Klosterneuburg 0.084, Herne 0.112. Only four of seven passed my 1% mark; I had asked for five. Cut to the Voynich's 785 lines they are found in only 5 to 78% of tries. So this part of the practice **failed**, and I wrote the amendment before scoring: a missing link may rule out tidy whole-word wrapping, not copying as such.

**The rectangles are fine enough.** They sit on a grid of 3 units, with a typical word 45 wide. Space left measured from ink on the scans agrees with them (correlation 0.76, 767 lines). With ink line ends the main score is again 0.00.

## Added after seeing the result
- **No broken words.** Glue the last word of a line to the first of the next, and ask how often that gives a word known elsewhere in the book. In all seven real manuscripts this beats luck by far: 1.2 to 19.1% against 0.1 to 1.8%. In the Voynich it does not: scribe 3 0.2% against 0.3% by luck, scribe 2 0.3% against 0.6%, scribe 1 0.4% against 0.3%. With a quarter of overflowing words split, Voynich-like fakes gave 7 to 11% against 1 to 3%.
- **Sloppiness does not hide the link.** A whole-word copyist whose stopping point wobbles by a full word still gives 0.14 on average, and his lines become twice as uneven as the Voynich's.

Together: the faint link in real manuscripts goes with splitting words. The Voynich has neither the splitting nor the link. This is the most useful outcome here, but **it was not planned and needs its own fixed test**.

## What it means
- Scribe 3's lines were not simply ended by an overflowing whole word from a text fixed in advance. His even right edge came about some other way.
- It fits words picked or shaped to suit the space, and lines made as wholes. The test cannot tell these two apart.
- It also speaks against a word-by-word maker who carries an overflowing word to the next line, such as a self-copying program with ordinary wrapping.

## What it does NOT show
- It does not show that the text is meaningless. Someone composing or encoding line by line, or copying line for line from a model whose lines were already fitted, would look the same.
- It does not exclude a copyist who breaks words but respells the halves so that they no longer join into a known word. Nor one who sets his word breaks afresh on each line, since then no "next word" exists.
- The fakes are mine. Real copyists behaved differently from them, which is why the real manuscripts count more.
- In the real manuscripts word widths come from letters only, and line ends from machine-drawn baselines. That weakens their link somewhat. No comparison manuscript is a known case of invented text.
- One placebo was not near zero for scribe 3: a line's own first word and the space left by that line, +0.10 to +0.12 (fakes: -0.10 to +0.05). I did not follow it up.

## Choices, stated openly
Before planning I had seen the rectangles of five pages and the overall raggedness of the lines, not any next-word figure. My first ink fit failed on several pages and was replaced before scoring. Fakes with heavy splitting and the shortened real manuscripts came in with the amendment. The Voynich was scored once.


---
## Wording that survived the attack (2026-12-24, use this one)
In the Voynich, the space left at a line end shows no link with the width of the word that opens the next line. For scribe 3's star pages it is -0.01, with a rough range of -0.17 to +0.10 from only seven sheets. The other scribes show none either, and both readings of the text agree.

This does not fit the simplest kind of copying or word-by-word making, where a word that is too wide is carried whole to the next line. Computer versions of that scored 0.22 to 0.35.

It does not rule out copying a fixed text. Seven real manuscripts show only a faint link (0.04 to 0.11), mostly too small to see at this size, and we do not know why it is so faint. A copyist who freely shortens the last word to fit would also leave almost no link.

A check added afterwards finds no more broken words at line ends than luck gives, unlike the seven real manuscripts. That check cannot see halves that were respelled, or words that were shortened.

The result fits words chosen or shaped to suit the space, lines made as wholes, or a fixed text adjusted at the line end. It cannot tell these apart, and it says nothing about meaning.
