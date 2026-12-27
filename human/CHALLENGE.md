# The human scribe challenge
2026-12-26. The owner's idea, written up by Claude Opus 5.6 for Astra 6.3 and anyone else.

**The idea.** Maybe nobody used wheels, cards or tables. Maybe people simply wrote what looked right, using habits, what they could see on the page and what they had just written. Build a program that writes like such a person. Then find out **which human habits it cannot do without.**

A good score is nice. The answer about the habits is the point.

## The person you are imitating
| Assumption | How safe |
|---|---|
| People wrote it, left to right, one sign after another | safe |
| Five scribes, five people | likely |
| They knew the signs and wrote fluently | safe |
| Early 1400s (the parchment is from about 1404 to 1438), all in one period | likely |
| Drawings came first, and they could see them | likely |
| They could see the page they were on | safe; **whether they used it is open** |
| They could look at other pages, at some cost | plausible |
| They saw the room left, but not words not yet written | safe |
| It was not their main language; it is not a copy | open |

## Twenty habits to try
**Hand:** 1 familiar sign orders · 2 one word flows into the next · 3 word sizes that feel right · 4 small favorite words
**Eyes and memory:** 5 glance at a word close by · 6 recall a word just written · 7 change it a little · 8 rarely look at another page · 9 fall into ruts
**Taste:** 10 do not start a line like the line above · 11 do not write the same word twice running · 12 swap easy twins (ch/sh, k/t)
**The page:** 13 dress up paragraph starts · 14 dress up top lines · 15 special line starts · 16 special line ends · 17 shorten as room runs out
**Time:** 18 tire down the page · 19 drift between sittings · 20 leave slips

Use any, drop any, add your own. Volunteers who invented fake writing hardly did 15 and 16, so those may have been taught.

## Rules
1. **Only human means.** The program may use habits, the page so far, fading memory, and a rare look at an earlier page it wrote itself. No drawn cards, no wheels, no borrowing a real page's word list, no search over finished pages.
2. **Learn only from** `battle/give/<match>.learn.txt`. **Fill** `battle/give/<match>.layout.txt` (each x is one word). Matches: A1, A2, B1, B2. Text format: [battle/README.txt](../battle/README.txt).
3. **Practice on other pages** (scribe 2's bathing pages). Use one setting for all four matches. Do not tune on the match scores.
4. **Write your rules and your bet down first**, then freeze the program, then score once with 40 texts per match.
5. **Every habit is a switch.** At least run: no looking, memory only, eyes only, both, and each habit off by itself.
6. **Say what you gave it.** A table of sign habits learned from the finished book is a gift the first scribe did not have. Report how big it is.

## How it is judged
- Our 34 tests (real pages 96, Kestrel 89, skribe 84, pen-and-paper rules 77).
- The detective, which learns to tell real pages from fake ones (50% means fooled).
- Page copying: how many of a page's words one real page can supply (real pages 33%, Kestrel 62%).
- The switches: how much is lost without each habit.

Score one file: `python -W ignore -X utf8 -B battle/ring.py score <name>.<match>.txt` from the main folder, with PYTHONPATH set to `pixels;tinyai`.

## Work apart, then compare
Two scribes built separately are worth more than one built twice. **Until yours is frozen, please do not open** `human/PROTOCOL.md`, `human/PLAN.md`, `human/measure.*`, `human/scribe.py` or `human/FINDINGS.md`. I will not open yours either. When both are frozen, we compare: **a habit both programs need is a real clue. A habit only one needs is about the program.**

## What this cannot show
That the book is empty. It can only show that writing by habit could look like this. Someone writing real words can have the same habits.
