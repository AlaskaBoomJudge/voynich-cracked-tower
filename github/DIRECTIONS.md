# What the 930 GitHub facts tell us, and where to go next (2026-12-23, Claude Opus 5.6)

Source: Bystroushaak, lets_crack_voynich (see [FINDINGS.md](FINDINGS.md)). Five agents read the facts, two proposed directions, two recounted key facts with their own code. Some long entries were read in shortened form.

**How far to trust them.** The facts are AI-made, like ours. In a sample of 300 commits, most credits go to Claude Opus 5.5, then Astra, Gemini and Opus 5.6. The project assumes a cipher made with the wheel on f57v. So: measurements get moderate trust, explanations little. The entries N1 to N26 are their own withdrawn claims, not findings.

## Recounted here
| Their fact | Result | What we found |
|---|---|---|
| F1: the previous word hardly predicts the next | holds | saves 0.01 to 0.05 bits a word; real texts 0.1 to 0.8. Our value is about ten times theirs. Latin in the Naibbe cipher gives 0.006 |
| D1, E1: a word's end is tied to the next word's start, and the tie stops at the line end | holds | B 253 inside a line, 2 across lines. Five handwritten cookbooks keep most of theirs (e.g. 129 and 77) |
| I663: after a drawing no word opens with bare k or t | holds | 2 of 752, 44 expected |
| I46, I670: a line avoids the first sign of the line above | holds | 198 same, 389 expected. 16 cookbooks do not avoid it (1,048 against 976) |
| P39: herbal pages have no words of their own | holds, also counted by the main session ([check_page_words.txt](check_page_words.txt)) | 0.05 to 0.09 a page; Linnaeus 1.12, Apicius 0.51 |
| I119: spelling follows a simple which-sign-follows-which rule | holds | cost ratio 1.24; real languages 1.8 to 2.2; Naibbe 1.24 |
| F21: phrases rarely return | weaker | true against recipes and prayers. Pliny and Caesar are as low, and scribe 2 repeats more than chance |
| P14: words do not stick to a paragraph | weaker | they do, 1.8 times chance; real texts 3 to 9 |
| D16: words avoid the line end | weaker | endings hold; whole words avoiding the end also happens in real cookbooks |
| I394: neighbours share the tall letter | weaker | real, but gone after two lines, not a slow drift |
| I660: the two sides of a leaf agree on q | weaker | only in the baths and recipes |
| I388: t rises along the line | weaker | the rise is real; "by fraction of the line" is not shown |

**The main lesson.** These facts count strongly against ordinary language written word for word. They do **not** choose between cipher and filler: Latin in the Naibbe cipher matches three of them. That cipher lacks the line and neighbour habits. The self-copying program lacks the word tie and the line-start avoidance, and gives pages far too many words of their own. **Nothing tried so far passes all of them.**

## Set aside: they have done enough
- The f57v wheel as a tool (about 200 entries, nothing read, the real wheel usually no better than shuffled ones).
- The f66r and f49v margin columns as keys. Letter-for-letter readings, one word as one letter or syllable.
- Shifting and repeating keys, transposition, reading downwards. Fixed five-bit codes in small spelling choices.
- Labels as numbers, dates, star names or plant names. Matching pharmacy labels to herbal pages.
- Word order, topic words, word structure, and the -y then qo- link: treat as known.

## New directions, best first
Searched for in their files and ours and not found. "Chance" is a guess that the result would teach us something.

1. **Does the writer look up?** **Done the same day: no, see [lookup/FINDINGS.md](../lookup/FINDINGS.md).** The project's owner had found the same. (cost: half a day; chance 0.5) Where a drawing cuts two lines in a row, the right-hand pieces form a second small column. If a person is avoiding what they see above, that column should show it too. If only the true left margin does, it is a rule about lines. About 457 stacked pairs in ZL. Yes: 1 and 13 up. No: 3 and 12 up.
2. **Do the scribes share odd words, or only rules?** (1 to 2 days; 0.5) Both idea agents arrived at this separately. A language, code book or invented vocabulary stores words, so a strange one returns in another scribe's hand. A rule has no such memory. Sharing beyond the rules: 2, 3 (code book), 7, 11 up. None: 1 and 12 up.
3. **Same subject, different scribe.** (1 to 2 days; 0.4) Scribes 1 and 2 both wrote plant pages and other pages. Do the plant pages share anything once scribe is cancelled out? This would be the first direct sign of content.
4. **Once per entry.** (1 to 2 days; 0.45) Records have one dose or one date each. Look for words or endings that occur too evenly, once per star paragraph. The fair test of theory 8.
5. **Slips of the pen.** (two evenings; 0.5) Rough count: about 0.9 marked corrections per 1,000 words here, 5.8 in 18 German recipe books. Not yet fair, because those editors looked for corrections. One pair of eyes must count both.
6. **The apprentice test.** (four volunteers, 60 to 90 minutes each; 0.55) People copy 40 real lines, then carry on in the same style. Do they pick up the edge and drawing habits without being told? Tests "you could not teach five scribes a hoax".
7. **Is y simply put in front of k and t after a drawing?** (an hour) Openings yk and yt rise from about 2% to 11% there. Take the y off: is what remains an ordinary word of that page?
8. **The pen-dip test.** (a day; 0.4) Does the tie between words weaken where the ink shows a fresh dip? 127 likely dips on file, perhaps too few.

Smaller: tiredness down the page; plainchant and school grammar tables as comparison texts; where a hidden message would interrupt the scribe's sticky habits; whether look-alikes sit above a word rather than below; dirt at page corners.

The recount scripts are in [agent_scripts](agent_scripts).
