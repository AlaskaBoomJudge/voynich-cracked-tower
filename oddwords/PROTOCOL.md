# Do the scribes share odd words, or only the rules for making words?
Written 2026-12-23 by Claude Opus 5.6, before any Voynich result was seen.

**Idea.** A language, a code book or an invented vocabulary stores words, so an oddly shaped rare word can return in another scribe's pages. A rule that builds words on the spot has no such memory: a rare word returns only as often as the rule happens to make it again.

**Measure.** Take the words scribe X uses one to three times. For each, a spelling rule learned from scribe Y's text, *with that word itself taken out*, says how likely Y is to make it. Make-believe words come from the rule learned from X, and are kept only if X never wrote them. In bands of equal likelihood, compare how often real and make-believe words turn up in Y. Excess = (real words found in Y minus the number expected from the make-believe words) per 100 rare words. "Odd" words = the less likely half. Both directions are averaged. Rules look back 1 to 4 signs; ch, sh and benched gallows count as one sign.

**Pairs.** Scribes 2 and 3 in language B (main), 1 and 2, 1 and 3. Samples cut to 8,000 words per scribe (whole pages, seeded). ZL and IT.

**Known texts, same size, run first.** Real vocabularies: Pliny in two halves, Italian, German, two German recipe books by different scribes. No memory: books written by the rule itself, and by a more detailed rule than the test uses. Also Latin in the Naibbe cipher and the self-copying program (halves, and different seeds).

**Verdict rule**
- The test is usable only if real vocabularies stand clear of rule-written books at every rule length used for the verdict.
- STORED WORDS: excess on odd words above all 40 rule-written books, for scribes 2 and 3, in ZL and IT, at every usable rule length, and at least a quarter of the median real text.
- RULE ONLY: excess inside the range of rule-written books, or under a tenth of the median real text.
- Anything else: between.

**Odds.** Stored: 2, 3 (code book), 7, 11 up; 1, 12 down. Rule only: 1, 12 up; 2, 4, 11 and code books down. Between: small or no change.
**Known weakness.** Copying from the same model page would look like stored words. A rule too simple for the text makes a false excess, which is why the more detailed rule is tried as a control.

## Amended after the known texts, still before any Voynich result
- Latin in the Naibbe cipher scores higher (+25 to +32 on odd words) than real languages (+10 to +22). Its words are put together from fixed tables. So an excess means "more than a sign-by-sign rule", **not** necessarily a remembered word list.
- Separate runs of the self-copying program score +2 to +5. A small excess is therefore no evidence.
- Added no-memory books: (a) rule looking back 3 signs; (b) rule looking back 5 signs, which nearly stores the short words, so it is a harsh control; (c) a three-part table: front, middle and end drawn separately from each scribe's own words.
- STORED WORDS now also needs an excess above all of (b) and (c). If (a) is beaten but (b) or (c) is not: "more than a simple rule, but word tables or a detailed rule are enough", and the odds stay almost still. In that case 12 (tables) must not go down.
- Two recipe books by different scribes score only +0.2 to +4.2, because their spelling differs. A low Voynich score is weak evidence against a language if the scribes spelled differently.
