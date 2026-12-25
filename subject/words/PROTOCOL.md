# Rules for the whole-word test (written before looking at any Voynich result from this measure)
**Question.** When the kind of picture changes, do a few topic words come and go while common words stay put (SUBJECT), or does nearly every word move, common ones too, along with its spelling pieces (SHIFT)?

**Voynich text.** ZL transcription, paragraph words, no first line of a paragraph, no first or last word of a line, no unreadable words. Only same scribe and same A/B style. Two main rows: scribe 1 style A, plants v jars; scribe 2 style B, plants v bathing. Repeat on the IT transcription. Anything else is a side look.
Known beforehand: quick look subject.py gave p about .02 and .013 for these rows, and the sheet counts (24 v 3; 5 v 5). Nothing else.

**Measure.** A whole sheet is the unit. For each word, the squared gap between its rates in the two sections, using only products of different sheets, so that page luck and sheet-to-sheet wobble average to zero. Divided by the word's rate and averaged over a band = typical squared relative change. Seven numbers:
1. band 1: ten commonest words; 2. band 2: ranks 11-50; 3. band 3: ranks 51-200;
4. spelling: how well the letters of a word (counts, first, last, length) forecast its change, for words left out of the fit;
5. share of all the movement in ranks 11-200 that sits in five words;
6-7. sheet-to-sheet wobble inside a section, for ranks 1-10 and 11-200.

**Practice.** Same sheets and word counts as the Voynich row. Four classes, equal numbers: NEITHER, SUBJECT, SHIFT, BOTH. Books: Bibles in eight languages by section (one translator each), and Latin, Castilian medieval books with sections; made-up Voynich-like books (join-only, copying machine) with planted topic words. Shift = (a) words redrawn with a tilt on their first, middle and last pieces, or (b) letter rules applied to part of the words. Random strengths. In half of the cases real words are renamed one-for-one as Voynich words of equal rank; in a third every word also gets loose near-twin spellings.
A 4-way classifier is trained with the whole book family left out, then tested on that family. Real-only and made-up results are reported separately. Also: practice cases whose total movement is within a factor of 2 of the Voynich's.

**Reading the Voynich.** A label is claimed only if (i) that gap beats shuffled sheets at p < .05, (ii) the practice cases of similar size given that label are right at least 80% of the time, (iii) the classifier gives it at least 80%, (iv) the Voynich's seven numbers are not outside the practice cloud (distance within its 95%), and (v) IT agrees. Otherwise: "cannot tell". "Subject present" (SUBJECT or BOTH) and "shift present" (SHIFT or BOTH) are judged separately under the same rules.

## Change after the first practice, still before any Voynich result
First practice: [practice_first_version.txt](practice_first_version.txt). Two faults: about 40% of made-up books with no change were called SHIFT, and Voynich-like text was too rare in training. Changes: (1) an eighth number, how well letters forecast the change between random halves of ONE section, so everyday drift is not called a shift; (2) half of the cases now start from Voynich-like text; (3) a test base made of the real star list pages alone (split into two false sections, topic words or shifts planted). The star list plays no part in the two main rows. Rules for reading unchanged; "practice right at least 80%" must hold on the Voynich-like cases as well as on all cases.
