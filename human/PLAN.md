# A human-style scribe: plan
2026-12-26, Claude Opus 5.6; the owner's idea. **Plan only. Nothing is built or measured yet.** Numbers below come from earlier work in this folder.

**Question.** Can a "person" with habits, eyes and a fading memory, but no cards, wheels or tables to look up, fill pages like the book's?

## Assumptions
| Assumption | How safe | What it means for the program |
|---|---|---|
| Humans wrote it, left to right | safe | writes one sign after another, never goes back to improve a line |
| Five scribes, five people | likely, from the handwriting | separate habits per hand; start with the two writing styles |
| They knew the letters | safe, the writing is fluent | sign habits come ready, learned from the learning pages |
| Written in one period | likely; the parchment is from about 1404 to 1438, so aim at the early 1400s, not 1550 | one shared system, habits that drift |
| Drawings came first | likely, the text bends around them | the scribe knows where the room ends |
| They could see the drawings | safe | but plant pages have almost no words of their own, so drawings do not choose words |
| They mostly used what they could see | **open: this is what we test** | on/off switch |
| They could look back in the book, at a cost | plausible | earlier pages rarely used |
| They could look forward | partly | sees room left and drawings, not unwritten text; later pages only if already written |
| Not their main language | **open** | the program understands nothing; that is a choice, not a finding |
| Not a copy of another book | **open** | if it is a copy, nearby likeness belongs to the first writer |

## Ten things a person faking a book would do
| # | Tendency | What we already know | In the program |
|---|---|---|---|
| 1 | Use a few familiar strokes in familiar orders | strong sign order in the book | next sign follows hand habit |
| 2 | Borrow a word in view and change it a little | look-alike neighbors 1.33 times chance; Latin and German 0.34 to 0.45 | a seen word pulls the pen, habit pulls it away |
| 3 | Lean on a few small favorite words | volunteers do this too | a short list of favorites |
| 4 | Dodge obvious repeats | only 5 to 6% of style A lines start like the line above; but the book does repeat words | mild dislike of repeats, strength fitted |
| 5 | Dress up beginnings | paragraph openers 1.3 to 1.4 times as long, tall signs | flourish at paragraph starts |
| 6 | Treat line starts and ends as special | book +0.23 at line starts, volunteers only +0.04 | **does not come naturally: needs a taught rule** |
| 7 | Fall into a rut | pages have favorite words | what was just written gets easier to write |
| 8 | Drift between sittings | styles and page flavor shift | habits carry over to the next page and fade |
| 9 | Tire and get lazy | not measured | measure first: shorter or duller words down the page? |
| 10 | Keep going and leave slips; imitate the look of real books | paragraphs, labels, lists; slips not counted | no undo; layout is given |

## How it writes one word
1. Glance at a word nearby (close on the page), remember one (just written), or use none. Rarely, look at an earlier page.
2. Write sign by sign. The chosen word pulls one way, habit pulls the other. New words are slips between the two.
3. Mind the place: paragraph start, line start, line end, room left.
4. Every word written strengthens its own habits for a while.

## Steps
1. Measure tendencies 4, 7, 8 and 9 in the book, in the 38 pages of invented writing by volunteers, and in ordinary text.
2. Build the scribe. Practice only on scribe 2's pages, which are not in the matches.
3. Make four versions: **no looking, memory only, eyes only, both.** Same habits in each.
4. Freeze, then score once on the round three boards, with the page-copying check.
5. Switch habits off one at a time. Which are needed?
6. One helper tries to break the result.

## What would count
- **For the owner's idea:** eyes beat memory and no looking, clearly, on nearby likeness that was not fitted.
- **Against it:** no looking does as well, or most of the score comes from the taught rule in 6. Earlier warning: in our pen-and-paper rules, looking back was worth only 1.8 of 77 points, the line rules 14.4.
- **My bet:** 65 to 78 of 100 (pen-and-paper rules 77, skribe 84, Kestrel 89). The switches matter more than the score.

## What it cannot show
A good score shows that meaningless writing by habit could look like this. It does not show that the book is empty. The habits are learned from the finished book, and a person writing real words could have the same ones.
