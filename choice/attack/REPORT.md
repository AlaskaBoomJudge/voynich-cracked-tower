# Attack on "what decides the added sign at a line start" (2026-12-25)
Own loader, own fits, own page test; the first study's order measures reused with new planted messages and a better-tuned comparison. ZL and IT2a are two readings of the same pages, not two witnesses. About 2 bits per added sign unexplained is Denis Reiss's result (2026).

**Verdict: holds with limits.** The counts and the "about 2 bits" figure are solid. Three sentences claim too much: "the word decides much of WHETHER", "at most about 2,200 bits", and that the leftover shows *only* page favourites.

| Statement | Result | Why |
|---|---|---|
| 3,094 lines, 920 clean, 624 (68%) with a sign | **Holds** | Same numbers from own loader. IT2a 933, 641 (69%). By scribe 60, 76, 73% |
| Ordinary words with d, s, o in front do not drive the clean cases | **Holds** | At the inside-line rate they would be about 14 of 624. This does not show that signs were added: such words may have been preferred (undo/attack) |
| The word decides *much* of WHETHER | **Fails as worded** | It saves 0.17 [0.11, 0.24] of 0.91 bit, about a fifth; everything known saves about a quarter. Scribe 1: 0.23. Scribe 3: 0.08. Scribe 2: 0.02, range touches 0; there the line above matters more (0.17) |
| WHICH sign stays open, about 2 bits | **Holds** (clean cases) | Own fit 1.99 [1.85, 2.12] of 2.14; IT2a 1.95 [1.80, 2.10]. Crossed factors save only 0.02 more |
| The sign above matters | **Holds** | Same sign as above 53 times, 94 expected after shuffling within pages (z -5.9), seen in all three scribes. No sign under q: 113 against 79 (z +7.4). Known before |
| The rest of the word helps WHICH | **Limits** | 0.05 [0.00, 0.09]; by scribe only scribe 2 is clear |
| *At most* 2,200 / 3,930 bits in the book | **Fails as a ceiling** | It depends on the guess of what was added, see below. The range 2,080 to 2,340 is also too narrow: their own leftover.txt says 1,771 to 2,649 |
| Page signs resemble each other more than habit says | **Holds** | Own test without any fitted model, see below |
| ... mostly s, t, p and a few pages | **Limits** | Without f75r, f58v and f83r it stays (z +3.5). In clean cases y contributes as well. Clear in scribe 3, weak in 2, not shown in 1 |
| No message-like order beyond page favourites | **Holds with limits** | Better-tuned fakes: p 0.49 and 0.55 (ZL), 0.42 and 0.68 (IT2a). Only for the kinds of message tried |
| A message that keeps all habits escapes | **Holds** | Their habit-keeping code filling the book: 0 of 25 found here, 8% there |
| Signs return after a drawing, mostly d | **Holds** | 43 of 178, 16 expected (p 0.0002). Without d still 15 against 7 (p 0.0015). Few cases; the page check was theirs, made after seeing the data |

## Leaks and tuning
- Clean cases: no leak that matters. The state is read off the word and whole sheets are held out. Their list of allowed features was drawn up on all sheets, without looking at the answers; mine used learning sheets only and gives the same.
- All lines: **circular**. The rest of the word helped to decide whether a sign was "added", then is used to foretell it. So 1.61 per sign and 0.56 per line are not clean measurements. The first study says this for WHICH, but not for WHETHER or the book total.
- The inside-line word list alone foretells nothing about WHETHER (0.00). The effect sits in the next two signs: a sign stands before che 88%, she 76%, cho 60%, sho 28%.

## Book totals under other definitions (ZL, own fits)
| What counts as an added sign | Signs | WHICH, bits per sign | WHICH + WHETHER, bits |
|---|---|---|---|
| theirs, best guess | 1,368 | 1.61 | 3,930 |
| rest is commoner inside lines than the whole word | 1,414 | 1.69 | about 4,010 |
| every first word in y d s t o p, 3+ signs | 2,120 | 1.61 | about 4,740 |
| no guess: first sign of the word, whatever it is | 3,094 lines | - | about 5,800 |

So say "some 4,000 to 6,000 bits, depending on definition". This is what our models cannot foretell, not a message size. Choice of the rest of the word is not counted at all.

## Page echo
- Pairs of equal signs 2+ lines apart on a page, against shuffling between pages with the same scribe, style, picture kind and next sign: clean 528 against 457 (z +3.7, p 0.001), IT2a 611 against 550 (z +2.8, p 0.005).
- **Not unmarked paragraph openings:** lines under a short line start with p or t *less* often (3% against 8%). Leaving out those lines, the three pages, and all p and t: still z +3.4 (IT2a +2.9). Images not checked.
- The alarm against plain habit books is weaker than p 0.007. With centre and alarm line taken from separate fake books it is **p 0.02** (100 books), so it misses their own 0.01 rule. It rests on the echo alone (without it p 0.62).
- Not mentioned in their findings: IT2a also showed a slow drift along the book against plain books (z +4.4). It goes away once pages have favourites.
- Page favourites are *enough* to copy the echo; that does not prove favourites. Their size was fitted to it, by them and by me.

## Were the fakes and planted messages fair?
- **Page-favourite books were off** (1.37 bits per line, real 1.27). I tuned both strength of habit and size of favourites (1.26 bits, echo about right). The odd values they had (learner 4 at -3.4) vanish and nothing else appears.
- **Planted letters had the wrong sign mix:** p never used, s, t and o too common. I gave the signs their real overall mix. Result: just as easy to find. So the first study was not too kind to itself here.

| Planted Latin, right overall mix (20 trials each) | Found |
|---|---|
| one sign per letter, 10 / 25 / 50 / 100% of signs in one run | 90 / 100 / 100 / 100% |
| same, on tuned page-favourite books, 10 / 25 / 100% | 85 / 100 / 100% |
| two signs per letter, 10 / 25 / 100% | 85 / 100 / 100% |
| **scattered**, 25 / 50% of signs | 100 / 100% |
| **new key on every page**, whole book | 100% |
| **message in WHETHER**, 25 / 100% of lines | 100 / 100% |
| **half-hidden**: two fixed groups of signs carry yes/no, habit picks within the group, 100% / 25% | 100% / **40%** |
| yes/no steered by the habit odds themselves (theirs), whole book | **0%** (8% there) |

With 20 trials, "100%" means at least about 83%. So "nothing found" is not weak power for simple fixed tables. It is nearly blind once the code bends to habit, and weak for short or half-hidden messages. They are mostly caught because they break habits, not because an order is read.

## Safe wording
"Most Voynich lines whose first word is built on ch or sh have one more sign in front (68%, against about 4% inside lines). The rest of the word and the line above tell us a little about whether it is there, about a quarter of the uncertainty. Which sign it is stays mostly open: about 2 bits, as Denis Reiss reported in 2026. The sign above is avoided, and signs on one page are somewhat alike. We found no sign of a message written with a simple fixed table, but a message that follows the scribe's habits would not be seen. We cannot tell free choice from hidden information, nor an added sign from a preferred word."

Avoid: "the word decides", "at most N bits", "N letters could be hidden", "only page favourites".

## Not tested
- Messages in the clean cases alone, in the choice of the whole word, or in signs outside y d s t o p.
- Other page orders, keys tied to pictures, short messages under about 140 signs, half-hidden messages between 25 and 100%.
- Order tests on each scribe apart; planted messages in IT2a.
- Whether the echo belongs to the page or to the sheet; the images; any outside witness.
- The order measures themselves are the first study's code, read and reused, not rewritten.

Files: lib.py, counts, fit (_ZL, _IT), ord2.py + runset.py + ord/, tune_ZL.txt, judge2, echo2. ord/ZL_M1_0.5_100.json is one stray timing trial, not used.
