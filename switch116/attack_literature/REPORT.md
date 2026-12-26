# What others have written about the end of f116r (2026-12-26, Claude Opus 5.6)

**Short answer.** The special place of the last 20 lines is old news. The word-ending change there was made public on 18 December 2026, eight days before our test. The same public note lists t to k among the signs that drift down the page, and speaks of a "cliff" at f116r line 31. I found nobody who gives the k and t counts of the two halves (76:77 and 76:9). So "first to print the counts" may be true. "First to notice" is not safe to say.

## Slips and limits in our own notes
- **G 42.9 is for a cut after line 28, not 30.** At 30/31 it is 41.9. Six cuts from 23 to 32 are within 3 points. The star edge fits, but the count does not pin it.
- **-edy/-ey is only the second largest change** (f114v is first), and it is not special to this page. See the check below.
- With whole paragraphs shuffled, the k/t change has p .042 (run.txt). That is the weakest of the four chance tests.
- Our notes do not mention the 18 December post or the older remarks below.

## Said by the sources
**The unstarred paragraphs**
- Zandbergen: ten tailless stars, 50 lines, the last two paragraphs unstarred. He finds this unusual and a strong hint of concluding remarks. http://www.voynich.nu/q20/index.html
- Stolfi ends his star section at f116r line 30 because the rest does not look like the earlier "recipes". He says 19 lines are left out; our text has 20. https://ic.unicamp.br/~stolfi/voynich/Notes/076/Note-076.txt
- Pelling 2010: the large unstarred ending supports f116v as the original end page. https://ciphermysteries.com/2010/08/26/voynich-quire-20-notes
- Pelling 2014: the last paragraph probably holds an attribution or conclusion. https://ciphermysteries.com/2014/12/24/voynich-block-2-the-recipe-section
- Pelling 11 Dec 2022: two large unstarred paragraphs, like a colophon. https://ciphermysteries.com/2022/12/11/attack-the-block-quire-20-part-1

**A change in the text itself**
- Pelling 30 Dec 2022: a structure break halfway down f116r, fitting an ending or colophon, and almost no "ho" words (cho, sho and so on) in the last two paragraphs. No counts, no k/t. https://ciphermysteries.com/2022/12/30/voynich-manuscript-q20-in-homogeneity-and-baafu
- Post by VR on X, 18 Dec 2026 (UTC), as logged on GitHub: -dy against -ey falls down the pages of the whole quire; f116r goes from 51% to 17%. It names t to k as one of five drifting pairs. Merging all five removes an "f116r L31 cliff" (z +11.8 to -0.2). It does not say what z measures, or how much k/t adds. I read the log, not the post. https://github.com/alxbouchard/voynich-research/issues/13#issuecomment-7833148163
- Reply signed by Astra, same day: -dy : -ey in lines 18-30 against 31-45 is 27:21 to 7:34 (ZL) and 28:21 to 9:39 (IT). The z could not be repeated. No separate k and t counts. https://github.com/alxbouchard/voynich-research/issues/14#issuecomment-7833784365
- Pelling 2022 and Nov 2026 give k and t for the whole quire only. http://ciphermysteries.com/2022/04/07/voynich-paper-suggestion-4-unpicking-the-k-t-gallows and https://ciphermysteries.com/2026/11/29/q20-gallows-behaviour-in-the-voynich-manuscript
- Feaster 2022: k and t words favor different places in the line and paragraph, over the whole book. f116r is not named. https://ceur-ws.org/Vol-3313/paper12.pdf

**The scribe**
- Zandbergen's page, using Davis's hands, gives hand 3 for all of f116r. On f115r hand 2 writes lines 1-12, then hand 3.
- Layfield and Davis 2026: f115r is the one page shared by two scribes (2 and 3). https://journals.openedition.org/digitalmedievalist/2331
- Currier: one folio in this section is clearly in another hand; the text does not number it. http://www.voynich.nu/extra/curr_main.html
- Stolfi's page notes leave the Currier hand of f116r as "?". https://ic.unicamp.br/~stolfi/voynich/work/Notes/073/desc25e1.txt

**Was f116 the last leaf?** Open, but most lean to yes.
- For: Layfield and Davis's best order of the loose sheets starts at f105r and ends at f116v. They say it cannot be confirmed yet. Pelling's proposed second half of the quire also ends at f116v.
- Against or unsure: Pelling, 20 Dec 2022, says f115v may once have been the last page, from wormholes; the comments argue both ways. https://ciphermysteries.com/2022/12/20/quire-20-order-from-chaos-part-1-evidence

## My check on our text (check.py, check.txt)
I split all 23 star pages after 3/5 of their lines, the same share as line 30 of 50.

| Other 22 pages, ZL | top | bottom | pages going the same way as f116r |
|---|---|---|---|
| -edy share | .583 | .472 | 17 of 22 |
| -dy share | .658 | .544 | 19 of 22 |
| k share | .633 | .683 | 15 of 22 (IT2a 16) |

- f116r: k share +.40. The next largest rise is +.23 (f112r). So k also creeps up on other pages, but this jump is far outside that.
- f116r: -edy share -.41. f114v falls .63. The ending change is a strong case of a habit of the whole quire.
- **Pelling's "ho" remark holds in direction:** 7 such words in lines 1-30, 0 in lines 31-50 (ZL and IT2a; p .024 and .032, lines shuffled). Seven words is thin. This is a further sign that changes, one we had not listed.

## My inference
- The sources make "closing text" a common guess. None of them shows it. The k/t change fits it, but also fits a new session, a new source, or a strong local run of one habit.
- One page with one scribe (as the experts have it) means the change cannot simply be put down to the known hand 2 / hand 3 change on f115r.
- The two changes should not be counted as two independent surprises: both signs drift this way in the quire.

## How far I looked
About 20 web searches and 35 pages. No search hit gave a k/t change inside f116r. That is not proof that nobody saw it.

**Not reached:** Davis's 2020 paper (one copy refused; I did not get around it), her 2022 talk (too large), Stolfi's Note 086 (refused) and report 076 (refused, too many requests), hidden links and most threads of voynich.ninja, X itself, the old mailing list, Grove's own list of titles, Feaster's blog post, the academia.edu "last paragraph translated" paper (seen as a title only).
