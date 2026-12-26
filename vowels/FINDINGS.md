# Having "vowels" does not prove a language
2026-12-25, Claude Opus 5.6, the owner's question. **NOT attacked.** Rules: [PROTOCOL.md](PROTOCOL.md). Code: [find.py](find.py). Output: [find.txt](find.txt).

![picture](vowels.png)

- The finder works: it names exactly a e i o u in both Latin texts and the Italian one.
- **Voynich:** o a y e n (also c in style A). Alternation +28% and +32%, inside the range of the languages (+25 to +42%).
- **But so do other things.** Latin in the Naibbe cipher +28% (it borrows Voynich words), Latin with several signs per letter +42%, letters coded as row and column signs +83%, 38 people's gibberish +25%, one of six invented slot systems +28%.
- **The 45% match was empty.** Nearly every text, real or not, puts 43 to 59% of its signs in the group (one slot system 36%).
- **What it does rule against:** a plain ABC ordering of letters, shuffled letters, or a changing key on ordinary Latin; those give 0 to +12%.
- **A hint against plain vowels:** in the Latin, Italian and Castilian texts the group's members resemble each other more (.98 to 1.00) than in the Voynich (.83, .78). German gives .78, so this is weak.
- **Limits:** one run each, 8,000 words, one sign alphabet, six slot systems of our own design. Gibberish writers knew vowels, so their score is no surprise.
