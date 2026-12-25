# What decides the added sign at a line start? (2026-12-24, attacked: holds with limits)

![extra letter by page](starts.png)

> **CHECKED by a second agent: holds with limits. This box replaces the text below where they differ.** Details: [attack/REPORT.md](attack/REPORT.md)
>
> Most Voynich lines whose first word is built on ch or sh have one more sign in front: 68%, against about 4% inside lines. The rest of the word and the line above tell us a little about whether it is there, about a quarter of the uncertainty. Which sign it is stays mostly open, about 2 bits, as Denis Reiss reported in 2026. The sign of the line above is avoided, and signs on one page are somewhat alike. We found no trace of a message written with a simple fixed table, but a message that follows the scribe's habits would not be seen. We cannot tell free choice from hidden information, nor an added sign from a preferred word.
>
> - **3,094 ordinary lines, 920 clean cases, 624 (68%) with a sign in front**: holds. Same numbers from my own loader. IT2a: 933 and 641 (69%). By scribe 60, 76 and 73%.
> - **Ordinary words starting with d, s, o are not driving the clean cases**: holds. At the inside-line rate they would be about 14 of the 624. This does not prove a sign was added; such words may have been preferred.
> - **The word decides much of WHETHER a sign is added**: fails. It saves 0.17 of 0.91 bit, about a fifth. All known factors together save about a quarter. It is clear in scribes 1 and 3, but not in scribe 2 (0.02, range touches 0), where the line above matters more.
> - **WHICH sign stays mostly open, about 2 bits, in line with Denis Reiss (2026)**: holds. My own fit leaves 1.99 [1.85, 2.12] of 2.14 bits in the clean cases, and 1.95 in IT2a. Crossed factors save only 0.02 more. The all-lines figure of 1.61 is partly circular.
> - **The sign of the line above matters**: holds. Same sign as above: 53 times against 94 expected after shuffling within pages (z -5.9), in all three scribes. No sign added under q: 113 against 79 (z +7.4). Known before this study.
> - **The rest of the word helps decide WHICH**: holds with limits. Small: 0.05 [0.00, 0.09]. By scribe, only scribe 2 is clear.
> - **Leftover in the whole book is at most about 2,200 bits (WHICH) and 3,930 bits (WHETHER + WHICH)**: fails. It is not a ceiling. It depends on the guess of what was added: about 4,010 and 4,740 bits under two other definitions, and 5,800 for the first sign with no guess. The quoted range is too narrow; their own output gives 1,771 to 2,649 for WHICH.
> - **Signs on one page resemble each other more than the known habits say**: holds. My own test without a fitted model: 528 equal pairs against 457 (z +3.7), IT2a 611 against 550 (z +2.8). It stays without the three named pages, without lines under a short line, and without p and t. Clear in scribe 3, weak in scribe 2, not shown in scribe 1 in the clean cases.
> - **The planned order test fired at p 0.007 in ZL**: holds with limits. With centre and alarm line taken from separate simulated books it is p 0.02, which misses their own 0.01 rule. It rests on the page echo alone (p 0.62 without it). An IT2a drift along the book (z +4.4) was not mentioned; it goes away once pages have favourites.
> - **The leftover shows only page favourites and no message-like order**: holds with limits. Their page-favourite books were off (1.37 against 1.27 bits per line). With better-tuned books (1.26) nothing sticks out: p 0.49 and 0.55 in ZL, 0.42 and 0.68 in IT2a. Favourites are enough to copy the echo but not proven, and only the message types tried are covered.
> - **The planted messages were fair and nothing found is not just weak power**: holds with limits. Their planted signs had the wrong overall mix, but giving them the right mix changed little: 90% found at 10% of the signs, 100% from 25%. Scattered messages, a new key per page and messages in WHETHER were also found. A half-hidden code was found in 100% when it filled the book but only 40% at a quarter of the signs.
> - **A message that keeps the scribe's habits would escape, so free choice and hidden information cannot be told apart**: holds. Their habit-keeping code filling the book was found in 0 of 25 trials with my alarm line and 8% with theirs, no more than false alarms.
> - **The habit returns, weaker, after a drawing, mostly with d**: holds. 43 of 178 against 16 expected within pages (p 0.0002). Without d still 15 against 7 (p 0.0015). Few cases, and the check was added after seeing the data.
> - **No leaks between learning and test sheets**: holds with limits. None that matters in the clean cases. In all lines the rest of the word helps define the added sign and is then used to foretell it. They admit this for WHICH but not for WHETHER or the book total.

Plan written first: [PROTOCOL.md](PROTOCOL.md) (one section added later, marked). Follows Denis Reiss (2026, glenviddich/voynich-analyse), who already reported about 2 bits per added sign unexplained. **His figure holds up here.** Known before us: the avoidance of the sign above, y/d before ch/sh, s before o/a.

**Short answer.** The word decides much of WHETHER a sign is added. WHICH sign is mostly not explained: 2.0 of 2.1 bits stay open in the clean cases. The leftover shows no message-like order. But a message that keeps the scribe's habits would escape every test here, so "free choice" and "hidden information" cannot be told apart.

## Cases
ZL, scribes 1-3, 3,094 readable ordinary lines on 46 sheets. Clean cases: 920 lines starting ch/sh or sign + ch/sh; 624 (68%) have the sign. All lines, best guess: 1,368 added signs (44% of lines, more than Reiss's 20%; words such as saiin or tol are guesses). ZL and IT2a disagree on the first sign in 1% of lines, so misreading explains almost nothing (0.02-0.03 bit).

## What decides it (bits saved per item on unseen sheets, clean cases)
| | WHETHER (start 0.91) | WHICH (start 2.14) |
|---|---|---|
| all factors | 0.205 [0.155, 0.257] | 0.118 [0.059, 0.170] |
| next sign, alone | 0.038 | 0.017, range touches 0 |
| next two signs, alone | **0.137** [0.089, 0.185] | 0.015, touches 0 |
| whole rest of the word, alone | **0.118** [0.061, 0.174] | 0.041 [0.004, 0.076] |
| first and added sign of the line above, alone | 0.066 [0.036, 0.097] | **0.069** [0.030, 0.112] |
| words above, alone | 0.058 | 0.031 |
| earlier lines of the page, alone | 0.028 | 0.024 |
| scribe, alone | 0.008, touches 0 | 0.036, touches 0 |
| style, picture, line number, two above, last word above, line length, second word | nothing shown | nothing shown |

- Passed the preset rule in ZL and IT2a: WHETHER, the next two signs and the rest of the word. WHICH, the sign above. In ZL only: page so far (WHETHER), words above (WHICH).
- The sign above also matters for WHETHER, but it overlaps with "words above", so it fails the taken-away rule alone. Even as a group the loss is 0.023 [-0.004, 0.052].
- In plain counts: under a line starting with q, 59% of clean words get no sign; under s or t, 16%. Under y another y is rarer (17% against 33% under t), under d another d (16% against 31%).
- All lines (partly circular, because the next sign helped to guess the hidden state): the next sign alone saves 0.54 bit on WHICH.

## What is left (upper limits, not message sizes)
| ZL | bits |
|---|---|
| WHICH, per added sign, clean | 2.01 [1.86, 2.15] |
| WHICH, per added sign, all | 1.61 [1.52, 1.71] |
| WHETHER, per line, clean | 0.68 [0.64, 0.72] |
| Book, WHICH | about 2,200 [2,080, 2,340] |
| Book, WHETHER + WHICH | about 3,930 [3,680, 4,180] |
| Tall sign at paragraph starts, apart | about 1,110 in 661 words |

At about 4 bits per plain letter, 2,200 bits are some 550 letters and 3,930 about 980: a page or so of Latin. IT2a gives the same (2,220 and 3,960). Better models could only lower it. In all lines the model itself helped define the cases, so the clean figures are safer.

## Does the leftover have order?
- **The planned test fired** (ZL p 0.007, IT2a p 0.008): one page's signs resemble each other more than the model says. It is spread over distances 2 to 17 lines, mostly within pages, and comes from s, t and p. A few pages carry much of it: f75r (p five times, 1.2 expected), f58v (t seven times, 1.1 expected), f83r (s). Some may be paragraph openings nobody marked; I did not check the images.
- **Page tastes are enough.** Compared with simulated books in which each page has its own favourites, nothing sticks out (ZL p 0.22, IT2a p 0.19). The size of the tastes was fitted to this very echo, so the echo no longer counts as a test there.
- No fixed beat, no returning strings, no two-, three- or five-sign blocks, no gain from the last 1 to 4 signs in either comparison.

## What we would have found
| Planted Latin, one unbroken run | 10% of signs (about 140) | 25% | 50% | 100% |
|---|---|---|---|---|
| two signs per letter, habits ignored | 96% found (88% with page tastes) | 100% | 100% | 100% |
| one sign per letter, habits ignored | 88% (72%) | 100% | 100% | 100% |
| five yes/no per letter, habits kept | 16% | 16% | 8% | **8% (4%)** |

- Smallest found: about 140 signs, some 70 letters, if the message ignores the habits. It is caught mainly because it upsets the usual mix of signs, not because its order is read. About 25% of the signs is the safe figure for one sign per letter.
- **A message that keeps the habits is not found even when it fills the book.** The test does find the same code when the yes/no string is given to it bare. The habits cover it. Better hidden messages are invisible in principle.
- False alarms on 100 fresh simulated books: 10% at the nominal 5% line. Books with mild page tastes: 22%. So the first alarm deserves little weight.
- **A real message would show** as WHICH near 2.3 bits in all contexts, letter-like repeats at a fixed block length, and signs in places where habit forbids them. We see none of these at the strengths above.

## Is it a writing habit?
Share of ch/sh words with y d s t o p in front (ZL; IT2a nearly the same):

| Place | Share | Which |
|---|---|---|
| ordinary line start | 68% [64, 72] | y 37, d 34, t 12, s 7, o 7, p 3 |
| **after a drawing** | **24% [17, 32]** | d 65, y 16, s 16, o 2, no t or p |
| inside lines | 4% | t 40, d 28 |
| second word | 4% | t 38, d 23, y 17 |
| labels | 6 of 29 | too few |
| rings and rays | 14 of 60 | mixed, too few |

- **The habit returns, weaker, where the pen restarts after a drawing.** On the same pages, in lines with a drawing: 21% after it, 12% for the next word, 7% elsewhere (shuffled within pages p 0.0002; this check was added after seeing the table). It favours d and never uses t, unlike inside lines.
- This fits a habit of starting a stretch of writing. It is awkward for a message carried only by true line starts. It does not exclude one.
- By my preset rule the match is only partial: the line-start table foretells signs after drawings better than the inside table (2.03 against 2.58 bits), but worse than their own shares (1.42, counted on the same 43 signs, so flattered).

## Failures and blind spots
- The added sign is a guess outside the clean cases. If the scribe chose whole words, "added sign" is the wrong unit.
- The simulator was tuned to the real level of predictability, so that level is no evidence. Books with page tastes came out less predictable than the real one (1.37 against 1.27 bits per line).
- Learned on straight additive effects plus a few pairs. A finer rule could shrink the leftover.
- Not tested: scattered messages, messages in WHETHER, a key per page, reading order other than today's page order, codes tied to pictures.
- ZL and IT2a are two readings of the same pages. No outside check.

Files: base.py, look.py/.txt, factors.py + factors_*.txt, groups.py, groups_ZL.txt, leftover.py/.txt, model.py, order.py, judge.py, order.txt, order_first.txt (null books pooled), echo.py/.txt, habit.py/.txt, gaps.py/.txt, agree.py/.txt, ord/ (every simulated book's measures).
