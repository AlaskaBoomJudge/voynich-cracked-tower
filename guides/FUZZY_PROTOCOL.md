# Can it translate fuzzily between languages? (2026-12-23, the user's question; rules before scores)
Targets: Italian and German gospels and Acts, 38,000 words, disguised. Guide: Latin Old Testament. Groups: groups.py (19 meaning groups, 4 coarse kinds).
**Fuzzy scores, among the 130 commonest words that have a label:** (a) the word chosen is in the right meaning group; (b) right coarse kind; (c) a true translation is among the 5 or 10 best guide words. Luck = the same answers shuffled among words of similar frequency. Pass: (a) at least twice luck and beyond 99% of shuffles.
**Which distance?** Every word as a row of neighbour counts. Fair comparison: give each measure the same few known pairs (0, 10, 30 or 60 of the translations, picked at random, 20 draws), describe every other word by its neighbours among the known words, then rank guide words by cosine, L1, L2, dot product, or the count likelihood (Poisson) used by match.py. Score as above on the words not given.

# True embeddings with the strong search (2026-12-23, asked by the user; before results)
Each language gets its own embedding from its own text (neighbour counts within 5 words, log ratio to luck, squeezed to d numbers a word by SVD). No shared space. The two maps are laid over each other with no words given: find the one-to-one pairing under which all word-to-word closenesses agree best (closeness = cosine, dot product, L1 or L2), helped by word frequency and spread as in match.py, with the same number of starts. Text pairs: Columella and Livy (same language), Italian and German gospels from the Latin Old Testament. d is chosen on Pliny 21-25 only. Same scores as before, against the count matcher.

# Many languages voting (2026-12-23, before results)
Hidden text: German or Italian gospels, 38,000 words. Guides: Old Testament in Latin, Spanish, English, Hungarian, Finnish, Turkish, Hebrew, Korean (and Italian or German, whichever is not hidden). Each guide word gets a meaning group through the verse-aligned Bible: the groups of the Latin words that share its verses most. Each guide's 8 best searches vote for a group; then all guides' votes are added, equal weight. Pass: the joint vote beats the best single guide's average and lies beyond the 99th percentile of luck. Controls: the same with the hidden text's words shuffled inside sections; and the share of votes won by the leading group (a mark that needs no key).

# Can two languages be brought into the same shape? (reshape.py, 2026-12-23, before results)
Two maps from different books of the Bible (never the same content), 300 commonest words each, 50 directions. Two thirds of the known word pairs fit the reshaping; the other third is looked up among all 300 guide words (6 random splits). Steps, each added to the last: rotate; centre and equal length, then rotate; also stretch or shrink each direction (whitening with a ridge); any linear reshaping at all; hub correction (CSLS). Text sizes 10,000 to 200,000 words a side. If more text closes the gap, size is the problem; if not, the languages are.
# Merging close spellings in the Voynich (voymerge.py, before results)
Candidates: words one sign apart, both 12 or more uses, scribes 2 and 3. Evidence as in merge.py. Controls: word pairs of like frequency that are not one sign apart; seam books; Latin and German words one letter apart (truly different words). Merging helps only if it raises the unseen-half score more than merging random pairs of like frequency (10 draws), and more than in the seam books.
**Merge, second version (voymerge2.py).** The first version chained nearly all words into one group (865 candidate pairs, 41% accepted), so its before/after score is void. Now: merge the best pair, add up its counts, re-test, stop below 3 bits. Positive control added: Columella and German gospels where half the uses of 300 common words get a one-letter misspelling. Random control: groups of the same sizes from words of like frequency.

# The vote on the Voynich (voyvote.py, 2026-12-23, before results)
No answer key exists, so the mark is: split the text into two halves, let five guide languages (Latin, Italian, German, English, Hungarian) vote on each half alone, and count how often both halves give a word the same meaning group, against shuffling words of like frequency. Proof: hidden Spanish, Turkish and Korean gospels of the same size (20,000 words; none is a guide) must agree beyond luck; the same with words shuffled must not; seam books and self-copying text show the false-alarm level. **If the Voynich is not above the look-alikes, no meanings are reported.** Also run on the Voynich with close spellings merged.
**Remaining guides for the ruler (voyrun2.py):** the first run was stopped after Latin, Latin and Italian Bibles to free the computer; the other six are run with fewer look-alikes (seam books 1 and 2, self-copying 1), plus merged versions of the Voynich and of seam book 1.

# Combine very close words, then vote (mergevote.py, 2026-12-23, before results)
Two ways to combine words with 12 or more uses. **Spelling + company:** one sign apart and at least 3 bits of evidence that they keep the same company (as voymerge2.py). **Company alone:** any two words, spelling ignored, at least 8 bits (about one partner expected among 260 words). Best pair first, counts added up, then re-tested.
**Proof (known answers):** hidden German and Italian gospels, 21,700 words, six guides (Latin, English, Spanish, Hungarian, Finnish, and Italian or German). Versions: clean; half the uses of 300 common words misspelled by one letter; that, combined each way; that, with random words of like frequency combined (same group sizes); half the uses replaced by an unrelated made-up word, as is and combined by company. Score: for each labelled word among the 100 commonest of the clean text, the share of its uses that get a right meaning group (evened vote is the main mark, plain vote second), averaged over words; luck by shuffling the votes among words of like frequency. Combining is useful if it beats both the damaged text and the random combining in both languages.
**Voynich:** as voyvote.py (do the two halves of the text give a word the same group?), combined each way, ZL and IT, beside seam books 1 to 3 and self-copying 1 combined the same way, and damaged German combined. Meanings are reported only if both Voynich transliterations beat every look-alike, and the proof passed.
**Known weakness, seen before this test:** on German with its words shuffled inside sections the nine-guide vote scored 17% (99th percentile of luck 16) plain and 12% (14) evened. A little of the vote comes from how words are spread over the text, not from order.

# Rotating the Voynich map onto languages (rotate.py, 2026-12-23, before results)
Word maps of the 120 commonest words, 20 directions, 20,000 words of text, centred, equal length. Find the rotation (mirroring allowed) and one-to-one pairing that lay one map best on another, no words known, 40 random starts. Fit = mean cosine of the pairs. **A rotation can make anything look somewhat alike, so the mark is the fit minus the fit of a shapeless blob** (random points with the same squashedness in every direction, 4 draws). Guides: Old Testament in Latin, Italian, German, English, Hungarian, Finnish, Turkish, Korean. Positive control: ten real languages or authors, including two (Columella, Livy) that share neither subject nor book with the guides. The test counts only if most of these beat their blobs by more than the made-up texts do. Then: is the Voynich (ZL, IT, scribe 1) among the languages or among its look-alikes? For Latin the rate of rightly paired words is also given: a good fit need not be a right one.
**Change to mergevote.py, before any result:** four guides in the proof (Latin, English, Spanish, Finnish), to save time. Voynich ZL and seam book 1 combined by spelling are already in voyvote.py and are not repeated.

# Corrected vote check (votecheck.py, 2026-12-23)
Written after the attack and AFTER seeing these voyvote rows: controls, Voynich ZL 11%, IT 17%, ZL merged 14%, and the Voynich ZL row of mergevote_voy.txt (15%). So this is a tightening, not a fresh preset.
- Fault: merges were chosen on the whole text before the halves were compared. mergevote.py's Voynich part was stopped; its rows and "merged" rows in voyvote.txt are not used. Here the merges are chosen on one half only and applied to both, then the other way round, and averaged.
- Main mark: same group in both halves, uncombined text. The Voynich passes only if BOTH ZL and IT are above their own 99th percentile of luck, above their own row without word order, and at least 5 points above every look-alike. Otherwise no meanings are reported.
- Combined words (by company, chosen on one half): same rule. Proof: misspelled Spanish must be above its own luck line and its no-order row, else the combined rows say nothing.
- mergevote's damaged control for the Voynich part was Spanish, not German as first promised, since German is a guide.
- Also printed: how many of the agreed groups are right for Spanish, Turkish and Korean.

# Turkish as the guide for the Voynich (turkvoy.py, 2026-12-23, before any result)
Guide: the modern Turkish Old Testament only. Each text is halved; each half is matched alone; mark = share of words given the SAME Turkish word in both halves (second mark: same meaning group), against luck by shuffling words of like frequency.
- Proof: hidden Turkish gospels must be far above luck AND mostly right, else the test says nothing.
- Wrong-language rows (Hungarian, Spanish) show what a wrong guide gives.
- The Voynich is "like Turkish" only if ZL and IT are both above their 99th percentile of luck and above every wrong-language and look-alike row. Otherwise: no sign of modern Turkish. Old Turkish, other spelling or wrong word breaks stay untested.

# Ancient Hebrew as the guide (hebvoy.py, 2026-12-23, before any result)
Same marks and rule as turkvoy.py. Guide: Hebrew Old Testament without 1 and 2 Kings. Proof 1: hidden Kings (ancient, same period). Proof 2, information only: hidden modern Hebrew gospels, to see what centuries of change do. Wrong-language rows: Turkish, Spanish. Note: words are compared as wholes, so a cipher that swaps or reorders the letters inside each word the same way every time (as in the Hebrew claim of Hauer and Kondrak) would not hide the words from this test, except where two words fall together.

# Old Turkish (oldturk.py, 2026-12-23, before any result; the modern-Turkish Voynich rows, 1% and 0%, were already seen)
Texts: Dede Korkut (Dresden 32,000 words, Vatican 17,000) and hymns of Yunus Emre (5,000), from the MIT-licensed lets_crack_voynich folder, saved in data/raw/old_turkish. Modern letters, wording near Old Anatolian Turkish.
1. Modern Turkish Old Testament as guide, hidden Dede Korkut: if this is above luck and partly right, the finished modern-guide Voynich rows also speak about old Turkish.
2. Dede Korkut (both copies) and Yunus Emre as guide: hidden modern Turkish gospels (proof), hidden Spanish (wrong language), Voynich ZL and IT, two seam books. Same rule as before. The guide is only about 54,000 words, so a failed proof means the test says nothing.

# Bigger guides (bigguide.py, 2026-12-23, before any result; the user's idea)
Hidden text stays at Voynich size (21,700 words); only the guide grows. Hidden: Columella (farming), Livy (history), Jerome (letters), never with the same author in the guide. Guides: mixed non-Bible Latin at 30,000, 100,000, 300,000 words and all there is; Latin Old Testament at 30,000 and 300,000; everything together. Mark: exactly right among the hidden text's 100 commonest words that the guide also has.
- "Size helps" if all-there-is beats 100,000 words by 10 points or more on at least two of the three texts.
- "Mix helps" if mixed 300,000 beats Bible 300,000 by 10 points or more on at least two of three.
- Across languages (hidden Italian and German gospels, Latin Old Testament at 30,000, 100,000 and all): right meaning group by plain vote. "Size helps" if both rise by 5 points or more from 30,000 to all.
One search seed each, so gaps of a few words mean nothing.

# Ready-made embeddings as the guide (wikiemb.py, 2026-12-23, before any score)
Guide side: Meta's Latin Wikipedia fastText vectors (300 numbers a word). Hidden side: Columella, Livy, Jerome at 21,700 words, own maps (counts + SVD 25 and 60 numbers; fastText recipe without spelling, 20 passes). Guide words: the 160 commonest of our mixed Latin without that author; frequency and spread also from there. Compared on the same words with a map I make from that mixed Latin (about a million words).
1. Ceiling: two thirds of the true pairs given, rotate, is the right word first / in the nearest ten for the other third (20 splits).
2. No words given: match by closeness alone plus frequency, as embmatch.py. Right among the 100 commonest, best of the found solutions by its own score.
Embeddings are worth trying on the Voynich only if step 2 gets 25% or more on at least two of three texts. The count matcher on the same guide (bigguide.txt, "mixed, all") is the one to beat.

# The Voynich against big mixed Latin (mixvoy.py, 2026-12-23, before any result)
Why: a Bible guide recognised only 7% of a hidden Latin farming book, mixed Latin of a million words 73% (bigguide.txt). So every earlier Voynich "no" made with Bible guides is weak evidence, even against Latin.
Guide: all non-Bible Latin here (Pliny, Celsus, Isidore, Columella, Livy, Jerome; about 1.1 million words), leaving out the hidden author. Mark: same Latin word in both halves.
- Proof: at least two of the three hidden Latin books must reach 20% and be mostly right (over half) on the agreed words.
- The Voynich passes only if ZL and IT (scribes 2 and 3 together, or scribe 1) are both above their 99th percentile of luck and 5 points above every wrong-language and look-alike row. Else: no sign of ordinary Latin prose with steady spelling, word for word. Latin shorthand, dialect, loose spelling or cipher stay untested.
- Seen before: a self-copying text reached 8% against Hebrew, so single-digit scores mean nothing.

# Trained next-door embeddings (predemb.py, 2026-12-23, before any score)
The checkers' best predicting model (window 1, before and after kept apart, 25 numbers, no thinning, rate 0.05, 5 passes, no spelling), trained on the hidden book (21,700 words) and on mixed Latin without that author. Same two steps and same bar as wikiemb.py: worth trying on the Voynich only if "no words given" reaches 25% or more on at least two of three texts. Known already: Wikipedia vectors failed that bar (0 to 3 right of 60 to 79).

# The Voynich against medieval medical, herbal, bath, astrology and magic books (medvoy.py, 2026-12-23, before any score)
Texts: data/raw/medieval_books (37 files; the French one, "fisiognomia", is left out). No two books share more than 0.2% of six-word runs. Cleaning, the same for every book: "&" read as "e", roman numbers dropped, words split at line-end hyphens joined, accents dropped, j=i, v=u. Medieval spelling is left as it is.
Guides: (LM) medieval Latin; (LA) medieval Latin plus our classical Latin; (CA) Castilian; (IT) Italian. The hidden book is always left out of its guide.
Practice, 21,700 words each: Latin herbal (Egerton), Michael Scot, Platearius, Torrella, Bacon; Castilian Chirino, Lapidario, Lilio, Sevillana, Picatrix; Italian Crescenzi, Libro dei colori. One of each again at the size of scribe 1's text.
Mark: same guide word in both halves (as mixvoy.py). Everything that did not belong scored 0 to 8% so far; everything that did, 18% or more.
- A guide is proven if more than half of its hidden books reach 15%, beat their 99th percentile of luck, and have at least 80% of the agreed words right.
- The Voynich passes on a proven guide only if ZL and IT of the same scribes are both above their 99th percentile and both 5 points above every look-alike and wrong-language row on that guide. Four guides times two scribe groups are eight looks, hence the margin.
- If scribe-1-size practice fails on a guide, scribe 1's rows on it say nothing.
- A "no" counts only against a book on such subjects, in that language, spelled about as steadily as these books, word for word. It assumes the text matches the pictures.
Also recorded: how a book in a sister language does (Latin herbal on Castilian, and so on), to see how near a language has to be.

# Does any real language score above luck on the medieval guides? (langany.py, 2026-12-23)
Seen before writing this: in medvoy, 10 of 12 "wrong language" rows (Castilian, Italian, Latin, German) beat their 99th percentile of luck, 4 to 24%; the Voynich 0 to 4%. This run is to test that on texts not yet seen here. An earlier attack found that a related mark (unseen half) could NOT tell languages from non-languages, so the default expectation is that this fails.
Texts, 21,700 words each, on guides LM, IT and CA: gospels in Spanish, English, Hungarian, Turkish, Hebrew, Korean; the same with word order shuffled over 500-word blocks for Spanish, Turkish and Korean; and the Naibbe cipher text (a real text in a cipher made to look like the Voynich).
Mark: rows above the 99th percentile of luck, and the mean over the three guides.
- "Real languages stand out" holds only if at least 5 of the 6 languages, Hungarian, Turkish, Hebrew and Korean included in the count, have a mean of 5% or more, and every shuffled and non-language text (seam books and self-copying from medvoy too) has a mean under 5%.
- If only the European ones do, it is a test for European grammar, not for language. The Voynich's low marks then say "not like a European language word for word".
- If shuffled texts score as high, the mark comes from word counts, not word order, and the finding is void.
- If the Naibbe text scores low, a cipher that splits words can hide a real language from this test.
