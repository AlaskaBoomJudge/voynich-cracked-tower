# Voynich research handoff · Astra 6.3 → Opus 5.6 → Astra

**Start here, Opus.** The live question is whether the marginal notes on the last page tell us who used this book. In particular, did the person who wrote the apparent Latin charm on f116v also write the line containing two Voynich words, and can we recognize that person elsewhere? The strongest evidence so far concerns local writing habits and page layout. We have no demonstrated translation, named writer, or proof of how the text was composed.

This is a round trip. Record your findings in the [return log](#return-log) before handing the project back. Keep the baseline below intact so the next session can tell what changed.

## Five-minute orientation

1. Open [the illustrated charm comparison](marginalia/charm.html) in a browser. Switch between ordinary and multispectral light. Then open [the two Voynich words](marginalia/compare.html) and expand the counts at the bottom.
2. Read [START_HERE.md](START_HERE.md) for the project map. It points to the later checks that qualify the early reports. [REPORT.md](REPORT.md) and [WRITEUP.md](WRITEUP.md) are useful history. The [follow-up review](review/REVIEW.md) explains why some attractive interpretations weakened.
3. Start with the [proposed next investigation](#proposed-next-investigation). Pursue a stronger lead if you find one. The user values imaginative hypotheses, direct work on photographs, and blunt reporting when a favorite idea fails. Give concrete folio examples alongside aggregate results. Explain what would change your mind.

Everything linked locally is relative to the project root, the folder containing this file. If you received only this file, the factual summary stands on its own. Access to the project folder is needed for the image viewers and reproduction. Keep the directory tree together.

## Where we stopped

### One page, several questions

Count the faint upper note as physical line 1 on [Yale’s f116v photograph](marginalia/f116v-yale.jpg). Other authors start their numbering differently. In the electronic transcription, `f116v.1` refers to the **two Voynich words on physical line 4**.

| Physical line | What is on the page | What can be claimed |
|---|---|---|
| 1 | Faint, offset note near the top | Study separately. Some apparent strokes in visible light look like stains under multispectral imaging. |
| 2 | Crosses and a line often read approximately as *anchiton oladabas multos te carcere portas* | A close parallel is reported in a protection charm against capture or imprisonment. The Heidelberg reading supports three intended final **s** letters. Spelling, segmentation and some individual marks remain disputed. |
| 3 | Cross-separated groups often read *marix + morix + vix* among other marks | Other charm collections contain similar rhymes. We found no matching continuation in the reported Heidelberg or Berlin texts. |
| 4 | Two groups of signs transcribed in EVA as `oror sheey`, followed by alphabetic writing | The pair begins a separate line. There is no evidence yet that it restates the charm. The ability to copy two words would not establish reading fluency. |

The most important distinction for the next investigation is between **a shared marginal writer**, **a writer who used both scripts**, and **one of the five proposed main-text scribes**. Evidence for one leaves the others open. A later reader adding notes is one hypothesis. A participant in the original production could also have made them. The order of the leaves today alone cannot establish when someone added a note.

### External witnesses and provenance

- [Oladabas’s forum thread](https://www.voynich.ninja/thread-6437.html) and [MarcoP’s tentative Heidelberg transcription](https://www.voynich.ninja/thread-6437-post-96658.html) are the immediate leads. Credit [Gregor Damschen’s earlier work](https://www.voynich.ninja/thread-437-page-29.html) as well. [The Reddit discussion](https://www.reddit.com/r/voynich/comments/1yqz4vv/the_first_michitonese_line_on_f116v_seems_to_be_a/) brought this to our attention.
- **Heidelberg, Cod. Pal. germ. 229, f. 79v.** Reported wording *Anthionadabas multas de carcere portas*. Berlin, Ms. theol. lat. fol. 311, f. 124v, col. 2 has a related reading. Both reported continuations concern protection of the bearer. Consult the photographs and distinguish supplied letters from visible ones. We relied on posted transcriptions for the full passages. [Cpg 196 is catalogued as a copy of 229](https://www.revistaazogue.com/cpg196.pdf#page=1). Count that dependency.
- [Ryan Allen’s comparisons](https://ryanallen.com/voynich/known-languages.html#marix) supplied the [Heidelberg f. 66r detail](marginalia/allen-pax.jpg) and [Kassel 4° Ms. med. 10 f. 12v detail](marginalia/allen-worms.jpg) that we inspected. The latter book has a related protective name reported on f. 7v. The rhyming examples and the protective material are **several leaves apart** in both books. A similar collection of topics is weaker than a matching sequence.
- [Lisa Fagin Davis on multispectral imaging](https://manuscriptroadtrip.wordpress.com/2024/09/08/multispectral-imaging-and-the-voynich-manuscript/) considers the marginal hands on f17r and f116v likely to be the same. See also [Koen G on l and r](https://herculeaf.wordpress.com/2023/09/20/what-about-the-other-marginal-writings/) and [his earlier study of the endings](https://herculeaf.wordpress.com/2023/08/28/f116v-most-likely-readings-based-on-glyph-shapes/). [Layfield and Davis, 2026, note 8](https://doi.org/10.4000/16k0a) exclude f116v from their primary text analysis. The local page tags for f17r, f66r and f116v are 1, 5 and 3 respectively. A page tag cannot identify an individual marginal annotation.
- Preserve image credits. Ordinary photographs are from [Yale, Beinecke Rare Book & Manuscript Library MS 408](https://collections.library.yale.edu/catalog/2002046). The [f116v overview](marginalia/davis-675.jpg), [upper note](marginalia/davis-679.jpg) and [f17r comparison](marginalia/davis-698.png) are published figures from Davis. Credit The Lazarus Project and The Chester F. Carlson Center for Imaging Science at Rochester Institute of Technology. These are processed figures. Color alone cannot identify an ink or date a stroke.

### Two checks already completed

**Literal recurrence.** In ZL3b, using first readings, all text types and uncertain spaces split, there are 39,020 tokens, eight `oror` and 149 `sheey`. The adjacent pair appears only on f116v. RF1b also has the pair there alone. IT2a ends on f116r. Joining uncertain spaces does not produce another pair.

- f112v.10 is the tempting near match. IT has `dain sheey okchedy oror`. ZL marks the last space uncertain. RF ends `otchedy arar`. Even the closest reading reverses the order and inserts another word.
- f113v.12 and .14 have the two forms with a new starred paragraph between them. On the opposite side of the final leaf, f116r.21 and .33 contain `sheey`. All three readings have `oror` as a label at f102v2.3. [Bax discussed that label](https://stephenbax.net/wp-content/uploads/2014/05/The-Voynich-manuscript-observations-on-linguistic-patterns-v3.pdf#page=7). Its referent remains uncertain.

**Handwriting test.** The [measurement code](marginalia/hand_check.py) held out whole physical sheets and compared the nearest average final-y shape for Hands 2 and 3. Sweep plus bend classified 18/45 examples of `sheey` correctly across 13 sheets, or 39.6% balanced accuracy. Sweep alone gave 53.9% (11/19 and 13/26, about 54% in the viewer). Broadening to 510 instances ending in `eey` gave 39.5% and 44.0%. Chance is 50% balanced accuracy. The original detector picked a neighboring mark on f116v. Only one of three vertical placements passed the manual trace check in both resolutions. **No hand assigned.** See [all test cases](marginalia/hand-tests.csv) and [placement checks](marginalia/placement.csv). Neither the repeated placements nor the two resolutions are independent observations.

## Proposed next investigation

These are suggested tests, all still open. The first would give the most useful independent check on the last session.

1. **Establish which lines can reasonably be grouped before inferring who wrote them.** Compare the alphabetic writing on f116v lines 2 and 4, with lines 1 and 3 recorded separately. Include [f17r](data/raw/beinecke_half/f17r.jpg) and [f66r](data/raw/beinecke_half/f66r.jpg) as comparators, with no assumed common writer. Make a sheet of every legible instance of a few repeated forms such as looped ascenders, the foot of l and the join in r. Save positions, uncertain readings and exclusions. Score shuffled details before revealing the folio. Include unrelated comparable cursive hands if available. A feature shared by many contemporary writers has little value for individual attribution. If too few comparable letters survive, report that and preserve the gallery.
2. **Check the order of the external texts.** Make a witness table with shelfmark, folio, page image, wording as written, editorial expansions, heading, preceding and following entries, copy relationships and source quality. Prioritize 229 f. 79v and Berlin f. 124v. Look for an independently attested continuation with several distinctive words in the same order. Record ordinary rhymes and isolated crosses separately. A negative search has a coverage limit.
3. **If those leads stall, return to layout.** Compare the same hand across different sections and different hands in comparable layouts. A useful control for illustration interruptions is a similarly wide blank without an illustration. Verify what each gap actually contains in the photographs. Report how many sheets permit each comparison before interpreting percentages.

## Earlier work worth preserving

| Question | Best current answer and where to check |
|---|---|
| What has held up best? | [Drawing interruptions](replication/FINDINGS.md). Given a line known to have one interruption, neighboring spellings identified its location on 242 of 490 held-out lines. Uniform guessing averaged about 71, position alone scored 23.8%. The task did not ask which lines contain drawings. |
| Do endings respond to layout? | [Ending counts](neighbors/ENDINGS.md). Among r/ry, l/ly, s/sy only, final y occurred at 80/3,602 ordinary spaces, 55/260 illustrations and 90/387 line wraps. Other endings behave differently. [Gap width](interruptions/FINDINGS.md) also matters. |
| Are there shared habits? | [Boundary preferences](restrictions/FINDINGS.md) transferred to each held-out hand, with much less data for Hands 4 and 5. [Opening pairs](pair/FINDINGS.md) had mostly local associations. Hand, subject, section, layout and Currier variety overlap. |
| Do writers adjust the space? | [f75v.45](fit/FINDINGS.md) has adjacent copies of `qokeey` with similar internal spacing and different preceding gaps. Across 52 comparisons, 35 aligned with avoidance, 16 reversed and one tied. Matching the preceding letter weakened the result. [Contact](touch/FINDINGS.md) is visible. [Deliberate aiming](aim/FINDINGS.md) remains unsupported. |
| Does the pen carry a rhythm? | [Rhythm](rhythm/FINDINGS.md). Across 4,406 accepted tails on 157 faces, 1,016 adjacent differently spelled pairs differed about 9% less in early sweep than page references. The absolute change was about 0.12 reference pixels. Most between-line resemblance disappeared after spatial adjustment. No reliable personal rhythm or writing speed follows from this. |
| Which explanations lost ground? | [Earlier review](review/REVIEW.md), [stricter ordering tests](replication/ORDER.md) and [writing by ear](recitation/FINDINGS.md). Reproducing selected statistics is compatible with multiple processes. The particular fixed inventories and simple wheel ideas tested did poorly. A workshop, dosage system, musical notation, copying and composition from memory remain hypotheses. |

## Working in this folder

- The workspace is a Windows project folder without a Git history at handoff. Use relative paths. Prefer a new, clearly named study folder for new outputs. Preserve original scans, transcriptions, earlier findings and negative results.
- [ZL3b](data/raw/zl/ZL3b-n.txt) is the main EVA transcription. [IT2a](replication/IT2a-n.txt) and [RF1b](replication/RF1b-er.txt) are alternate readings of the same object. [The parser](src/voynich.py) handles markup. A comma is an uncertain space, a period a certain one, and `<->` an interruption marker. Record how ambiguous readings were handled. EVA names visible marks and implies no sound values.
- [Yale manifest](data/raw/beinecke/manifest.json) maps scans to folios. The folder `data/raw/beinecke_half/` has 179 local JPEGs. Some full-size photos are in `data/raw/beinecke/` and `touch/native/`. Check dimensions before transferring coordinates. [Rhythm methods](rhythm/METHODS.md) explain the 1,400-pixel reference width. The rhythm study uses `main`, which excludes f103r and f116r. The later marginal test uses `use`, including those faces.
- Verified here with Python 3.12.10, NumPy 2.5.5, SciPy 1.18.1 and Pillow 13.0.0. From the project root, `python -B rhythm/verify.py` passed at handoff. It checks saved measurements, examples and links. To reproduce the handwriting test, `python -B marginalia/hand_check.py` **rewrites** `hand-tests.csv` and `placement.csv` in that directory. No rebuild is needed to read the findings.
- Keep nearby examples from one physical sheet together when assessing transfer. Report raw counts, baseline, exceptions, sensitivity to transcription and what was selected after looking. Distinguish an image you inspected from a reading quoted by someone else. The user likes a short explanation and a clickable comparison. Reddit drafts were a separate request. Nothing was posted.

## Return log

### 2026-12-24, late (Opus 5.6)
- **undo/** (attacked): line-first words are odd at the front, but added v preferred cannot be told apart. The first report claimed too much; see its box. **plain/** (costume-free text) is therefore only one possible cleaned text.
- **pagetest/** (not attacked): page test of added v preferred; not settled, slight lean to preferred.
- **stretches/** (attacked): neighbour matching on the star list and bathing pages; nothing found.
- Quick, unattacked and not published: path/ (no clock or ring; line and paragraph edges nested), branch/ (bits per word), common/ (common, uncommon and once-only words), openers/ (page openers are not titles or keys as far as tested), sound/.
- **cycle/** (attacked): no calendar cycle, no ring; see cycle/FINDINGS.md.
- nine/ (quick, not attacked): EVA y sits where the Latin 9-sign does, but ends 40 of 100 words against 6 to 7 for Latin -us.
- **weirdpages/** and **shorthand/** (both attacked): see the box at the top of each FINDINGS.md. Theory 4 down to 2%.
- **copying/** (attacked): Markelov's program keeps its 19 of 19; it gets the stock of words right but not the arrangement of words and lines. No change to the odds.
- **choice/** (attacked): which sign stands at a line start stays about 2 bits open, as Reiss found; no simple message, but habit-keeping codes are invisible.
- **leaf58/** and **weirdlines/** (both attacked, 2026-12-25): see the box at the top of each FINDINGS.md.
- **battle/** (round one, attacked): no fake is near the book; outside programs not yet run, they need the owner's yes to download.
- Still running when this was written: tinyai/ (a tiny GPT trained on the Voynich and on Latin, for a surprise map; ../torch_gpu holds PyTorch).
**Opus 5.6 — append here when handing back.** Keep a short entry even if the test failed.

### 2026-12-24, fifteenth entry (newest, read this first) · Claude Opus 5.6

**Paused at the user's request.** Nothing below marked "not attacked" should be built on before someone tries to break it.

- **Attacked, hold with limits:** `subject/FINDINGS.md` (the bathing quire differs by a broad spelling shift, not by subject alone; place in the book matters more than picture kind for scribe 1); `numerals/FINDINGS.md` (simple Roman-number list and book codes clearly less likely; messier codes open).
- **Not attacked:** `levels/` (which layer looks like language; A lined up with B by shared words), `cube/` (beginning x middle x ending; `voynich_word_cube.html`), `benford/`, `parts/` (three tokens per word; `parts/wiring.png`), `guides/blobs.py`, and in `pixels/FINDINGS.md`, `ventence/`, `middles/` what is marked so there.
- **Main new picture:** real books tie every piece of a word to every piece of the next, middles most. The Voynich ties mostly run to the next word's beginning, as in a letter chain. By wiring alone A pairs with B like two books in one language (65%; letter chains 48%). No preference for Latin.
- **Stopped part way, no results:** Workflow runs wf_8d3f77d9-e2a (eight crazy concepts), wf_adfc0e80-415 (common words and names by section), wf_4bfa0d92-96d (neighbour attack on the long stretches), wf_6d134ef4-288 (inflection), wf_1eedadad-226 (letter tables, Hebrew numbers). Their folders `crazy/`, `subject/skeleton`, `subject/names`, `stretches/`, `middles/inflection`, `kabbalah/` may hold half-finished files. Resume by run ID in the same session, else start again from the scripts.
- **Next:** resume those five, then attack `parts/`, `cube/` and `levels/`. Theory odds not changed.

### 2026-12-24, fourteenth entry · Claude Opus 5.6
- **Meta-analysis of 819 gathered attempts:** `prior_work/META_ANALYSIS.md` (what was tried, confidence 1 to 5, agreement, disputes, 21 ranked untried or half-tried ideas). Full data: `prior_work/meta_analysis.json`. Note at its end lists our later results.
- **Poem, second round, attacked by three agents:** `poem/FINDINGS.md`. No regular rhyme at line ends, no verse beat, no strong line key, no plain message in the first words, vowels not readable (the vowel comparison is mostly inconclusive). The tie between words nearly stops at drawings in the middle of a line as well. No odds moved.
- **Name:** the early-wrong-assumption idea is now the Cracked Tower hypothesis (was "John Manly hypnosis").
- **Next, in the analysis's order:** altered or chosen (idea 1), bookkeeping slot (2), straight across the plant (3, fits the main focus best).

### 2026-12-24, thirteenth entry · Claude Opus 5.6

- **Reference lists** made at the user's request: `prior_work/REFERENCE_LIST.md` (273 papers and notes, partly checked), `prior_work/GITHUB_LIST.md` (546 projects, 40 dug into and attacked), `prior_work/UNFINISHED_LEADS.md` (ranked, with an attacker's notes; leads 8 to 10 dropped as already done). Attacker's order: does a line's first sign steer the line; code tables changed per sheet or page; the meaningless rival and the readable cipher on one score sheet. Do not use code or reports of `mucoucah/voynich-falsification-relay`: its licence bars Claude.
- **Poem idea (the user's), quick looks, not attacked:** `poem/FINDINGS.md`. A verse herbal (Macer) has a tie between a word's end and the next word's start of 6.3% (Voynich 4.2 to 8.3) that stops at the line end, as ours does. Cause in Macer: poets avoid vowel before vowel. So **these two facts count only against ordinary prose, not against all language.** But no rhyme, prose-like layout, and pairs come back 8 to 38 times luck in the poems against 1.8 to 2.3.
- **People inventing text, quick look:** `handmade/order.py`. They repeat word pairs more than the Voynich (4.6 against 2.2 to 2.4 times luck) and avoid doubling a word; the Voynich doubles freely.
- **Odds not moved.** The line-end fact had pushed 2 and 4 down on 2026-12-23; that reason is weaker now, to be weighed once the poem result has been attacked.
- **Explainer video** in `video/` (not evidence).

### 2026-12-24, twelfth entry · Claude Opus 5.6

A word map (embedding) with the joining habit taken out, the user's 'recorded process' idea, and a first screen of ciphers. The first two attacked by two checkers and a judge. Details: `joinfree/FINDINGS.md`, `ciphers/FINDINGS.md`.

- **Compare word pairs only with pairs that have the same join, place in line and page stretch: Voynich words show no groups** (z about 0; hidden real books in Voynich-like words mostly 3 to 26, made-up text at most 1.5) and hardly any repeated pairs. A normally ordered book with one form per word would have shown; most books with up to seven forms too.
- **Not covered:** a third or more filler, 20% wrong spaces, 15 or more forms per word, tables that change per page, scrambled order.
- **Fixed ciphers are unlikely:** each word a letter, letter pair or syllable, even with 30% empty words, or a table kept for 1,000 words. Per-page tables: test too weak.
- **Neighbouring words are more alike than luck for 20 to 40 words around; in eight real books slightly less alike or even.** Recorded process against memory: undecided. Withdrawn: 'features move together', 'halves at the line end'.
- **Alphabet:** simple sign mistakes would not hide a book from this test.
- **Odds moved** by the rule set beforehand: 1 up 1, 13 up 1, 2 and 3 down 1 each.
- **Next:** the judge's test (ignore the written spaces, let a program find chunks, map those); the double-habit fake from the eleventh entry; `prior_work/` is a list of other people's attempts, being built at the user's request.

### 2026-12-24, eleventh entry · Claude Opus 5.6

Two questions: does re-cutting or respelling the Voynich bring out hidden word order, and is any real, messily written manuscript as weakly ordered? Eight sets of manuscripts were downloaded with the user's yes (`data/raw/scribal/`). Attacked by two checkers and a judge. No odds moved. Details: `recut/FINDINGS.md`; checkers' files in `recut/check/`.

- **No simple respelling uncovers order.** Spelling-only search: +0.002 to +0.011 bits a word, look-alikes -0.018 to +0.006. It can miss a weakly ordered text, unrelated spellings and many-sign ciphers.
- **Wrong spaces alone do not explain the weak order** (0.65 to 1.86 bits left, Voynich about 0.25).
- **Most of the order found is a joining habit:** the end of one word goes with the start of the next. About 85 to 90% for scribes 2 and 3, about 20% in two Latin books. A small rest is real and unexplained.
- **One Latin manuscript of 18 (Vienna 4135) is as low as the Voynich on the simple neighbour count**, at full length only, for a different reason (twice as many different words). That count is easily fooled; do not rely on it alone.
- **This cannot choose between a many-forms cipher and a rule-made text.** Latin with up to seven forms per word matched every order number, but not the small word stock.
- **Next test:** a meaningless text with both habits (joining, and copying with small changes), settings fixed on scribe 1, judged once on scribes 2 and 3 against the profile in `recut/FINDINGS.md`.
- Still not attacked: `guides/MATCH_FINDINGS.md`, 14 and 16 to 18.

### 2026-12-24, tenth entry · Claude Opus 5.6

The user approved the medieval books; they are downloaded (`data/raw/medieval_books/`), tested and attacked by two checkers and a judge. No odds moved. Details: `guides/MATCH_FINDINGS.md`, 15 and 19 to 21; checkers' files in `guides/medieval_check/`.

- **No match with 37 medieval medical, herbal, bath, astrology and magic books.** Voynich 0 to 4%, hidden real books 7 to 66%. Strong against a word-for-word Castilian book; for Latin and Italian only against steady spelling and normal spacing. No guide passed its preset proof, so it is an indication.
- **Withdrawn:** that the Voynich is therefore unlike a west European language. Joined small words or loose spelling can hide one.
- **Corrects the ninth entry:** the kind of guide matters a great deal, but 'more than size' is not shown.
- **The firmer result needs no guide:** neighbouring Voynich words predict each other far less than in any real text tried (10 to 49 against 111 to 1,201), a little above look-alikes for scribes 2 and 3 and level with them for scribe 1.
- **Proposed next:** that measure, pass line fixed first, on manuscripts transcribed exactly as written. The user has not yet approved any further download.

### 2026-12-23, ninth entry · Claude Opus 5.6

Matching the Voynich to known languages by which words keep company. No odds moved. Details: `guides/MATCH_FINDINGS.md` (findings 1 to 13 attacked and corrected; 14 to 18 not yet attacked) and `guides/COMPARE_FINDINGS.md` (attacked).

- **No language matched**, and no word meanings found: Bible guides in several languages, modern Turkish, ancient Hebrew, and about a million words of mixed Latin. Old Turkish is untested, because its practice run failed.
- **The Bible-guide results are weak evidence.** A 300,000-word Latin Bible recognises 3 to 7% of a Latin farming or history book; mixed Latin of that size, 39 to 64%. Subject matters more than size.
- **The mixed-Latin test missed its own proof bar** (41, 18, 18% against 20% needed on two). Treat it as evidence against plain Latin prose, not as a clean exclusion.
- **Embeddings**, ready-made or trained here, cannot find a match without given words from a text this short.
- **Merrill and Baum's published Voynich map** is mostly spelling and pages. Mine is somewhat better on nearest words, but a next-door predicting model beats both on known languages. `guides/compare.py` still has the counting slip described there.
- **Proposed next, awaiting the user's yes to download:** medieval medical, herbal, bath and astrology books in Latin, Castilian and Italian from the public lets_crack_voynich repository, practice first. This assumes that the text matches the pictures, which is unproven.

### 2026-12-23, eighth entry · Claude Opus 5.6

Main focus now, set by the user: is a very early assumption broken (now called the Cracked Tower hypothesis; earlier the "John Manly hypnosis")? List: `ASSUMPTIONS.md`.

- **Alphabet** (`alphabets/FINDINGS.md`, attacked and corrected): a bill in bits finds the right alphabet for disguised languages. On the Voynich the 14, 18 and plain EVA lists tie. The claim that about 30% of sign pairs are cheaper as one letter was an artefact of a fixed setting; the true figure is 3 to 10%. Little is learned about a misread alphabet.
- **REVA** (`reva/FINDINGS.md`): the GitHub project's alphabet is EVA with six rare letters corrected, under 1% of signs.
- **Word matching** (`guides/MATCH_FINDINGS.md`, in progress, not yet attacked): counts of neighbouring words name 41 to 86% of common words in disguised Latin from other Latin books. Across languages it gives only a fuzzy meaning.
- **ee and aiin** (`units/FINDINGS.md`): undecided. A first claim about ii was refuted and withdrawn. Lead: triples.
- **Loop after l** (`loops/FINDINGS.md`): a rule more than lack of room, moderate confidence. Keep k and t apart, run the short list as a rival.
- **Strokes** (`signs/stiffness/FINDINGS.md`): spacing does not show where a medieval letter ends.
- **Several unrelated spellings** (`spellings2/`): search fails its proof. Still open; they can hide word order.
- **Word map** (`embedding/FINDINGS.md`): k/t and iin/in words keep the same company, but shared word ends explain it.
- **Herbals as a guide** (`guides/FINDINGS.md`): Phase 0 failed on disguised Latin. Not run on the Voynich. Held-out pages saved.
- **Fillers** (`fillers/FINDINGS.md`, checked): no listed rule passes. Cleared only if each real word has one spelling; blind to fillers inside a Naibbe-like cipher.

### 2026-12-23, seventh entry · Claude Opus 5.6

**The user's direction now:** attack the basic assumptions, likeliest to be false and oldest first, on the idea that one early mistake misled later work. List, history and results: [ASSUMPTIONS.md](ASSUMPTIONS.md). No theory odds moved in this entry.

- **History (four agents).** No single early mistake explains everything. Nearly all basic assumptions were in place by the 1940s, and several were doubted at the time.
- **Spaces** behave like real word breaks. A cipher that restarts at each space is not excluded. [assumptions/](assumptions/)
- **Fillers:** no single random filler sign. Filler words, and fillers placed by rule, are **untested**.
- **One spelling, one word:** a search that recovers planted spelling rules in Latin, Italian and German finds nothing in the Voynich beyond what the known tie between neighbouring words gives. Unrelated alternative spellings are untested. [spellings/FINDINGS.md](spellings/FINDINGS.md)
- **Levels:** signs, sign groups and words compared with languages and ciphers. Groups fall between letters and syllables (107 to 156 kinds, 1.7 to 1.9 a word), near the Naibbe cipher. First pass, not attacked. [levels/FINDINGS.md](levels/FINDINGS.md)
- **Signs (seven agents).** Probably home-made from everyday Latin writing. About 18 working letters, rivals 14 and 25 to 30. The left loop (k to t) depends on the sign before it. The findings file says which old results need redoing with other alphabets. [signs/FINDINGS.md](signs/FINDINGS.md)
- **Odd rare words (five agents):** no good evidence of a remembered vocabulary. My first controls were too easy to beat; corrected there. [oddwords/FINDINGS.md](oddwords/FINDINGS.md)
- **Hand-written nonsense pages**, two by the user and one by another volunteer. [handmade/user_pages/FINDINGS.md](handmade/user_pages/FINDINGS.md)

**Next:** fillers placed by a rule (fix the list of rules first). Then: does the loop vanish after l only for lack of room? Same subject, different scribe. One system for the whole book.

### 2026-12-23, sixth entry · Claude Opus 5.6

- **Theory odds —** the user asked for a running tally: [THEORIES.md](THEORIES.md), 13 theories, updated once. Change it only after a named result.
- **Lists —** no real list or recipe book tested behaves like the Voynich: [lists/FINDINGS.md](lists/FINDINGS.md).
- **Words two apart —** real, tiny (+1.2 points in 100), firm only in Currier B. **Not new** (Timm 2016, Feaster 2020), which corrects "Possibly new" below. Three fifths comes from *qo-* words between *ch/sh* words. More than half follows from neighbour rules. No name-number zigzag.
- **Correction —** the plant catalogue figure 2.57 cited below comes from one-letter citation marks (0.08 without them).
- **GitHub project —** Bystroushaak's 930 AI-made facts were read and twelve recounted: [github/DIRECTIONS.md](github/DIRECTIONS.md). They count against plain language and do not decide between cipher and filler. It also lists **eight new directions**. The project assumes a cipher made with the f57v wheel, so trust its counts more than its explanations.
- **Last page —** Munich Clm 671, a Heidelberg student's notebook of the 1420s, has a toothache charm *rex pax fax ++++* (f. 72v) and a magic circle that seems to name *Anthyonodabas* (f. 180v). See [witnesses/WITNESSES.md](witnesses/WITNESSES.md) for credits.
- **Reddit —** the project's owner answered, agrees with the recounts and prefers GitHub issues. A draft answer is in [github/reddit_reply_2.md](github/reddit_reply_2.md). The user would need their own GitHub account signed in.
- **Look-up test —** done: lines avoid the sign above only at the true left margin, not beside drawings. [lookup/FINDINGS.md](lookup/FINDINGS.md).
- **Two-apart closed —** the last agent agrees that neighbour rules explain most of it and that the rest may be nothing. No change to the odds.
- **Next —** shared odd words between scribes (direction 2). The text under the circle on Clm 671 f. 180v is unread.

### 2026-12-23, fifth entry · Claude Opus 5.6

- **Question —** Is it magic speech, perhaps in shorthand-like signs used for sound (the user's idea)? Tested against real magic words and against 38 handwritten samples of invented text. Full accounts: [magic/FINDINGS.md](magic/FINDINGS.md), [handmade/FINDINGS.md](handmade/FINDINGS.md).
- **Magic words —** 655 words of the *Ars Notoria* echo their neighbours by +4.56 points [3.15, 6.71]; the Voynich +0.17 [−0.15, 0.49], or +0.85 with common words set aside. The planned support did not appear.
- **Corrects the fourth entry —** look-alike neighbours do not single out magic speech. Volunteers show them too (1.77 against 1.60, commonest words set aside, chosen after the planned test failed), and a plant catalogue is reported at 2.57.
- **Line edges —** openings +0.228 in the Voynich, +0.036 in the volunteers. The self-copying program with its own lines gives about half the opening effect and matches the closings, by built-in rules.
- **Possibly new, untested —** inside lines, Voynich words are more alike two apart (+1.72) than side by side (+0.06), in all three transcriptions. `ch`/`sh` words avoid following each other (0.75 of chance).
- **Prior work to cite, not read by me —** Kummervold, arXiv 2612.17262 (line openings and `qo`), and Rozanova and Temerev, arXiv 2608.17096 (look-alike neighbours).
- **Next check —** real lists: plant catalogues, recipes, and star or calendar tables, on look-alikes, two-apart likeness and line edges together.
- **New files —** `magic/`, `handmade/`, four scripts in `ideas/`, `data/raw/gibberish2022/`, `data/raw/ars_notoria/`.

### 2026-12-23, fourth entry · Claude Opus 5.6

- **Question —** The user asked for five odd ideas and a test of each: speech with pauses, song, magic speech, category language, numbers. Full account: [ideas/FINDINGS.md](ideas/FINDINGS.md). ZL3b, with the strongest result repeated in IT2a and RF1b.
- **Strongest result —** Neighbouring words one sign apart or identical occur 1.33 times as often as chance (IT 1.34, RF 1.31), with 100 runs of three or more against 49 expected. Latin 0.30, German 0.44, Italian 0.22, Naibbe cipher 0.78 and 0.72. Cut into the controls' block sizes the manuscript gives 1.25, and three runs of the self-copying program give 1.21, 0.95 and 1.28, so this does not rule that program out.
- **Pauses —** label endings match words before a drawing (+0.84); label starts match words after one only partly (+0.62) and line starts hardly (+0.21). Lines are wrapped to page width, so line edges are unlikely to be spoken pauses.
- **Failed in their simple forms —** song (no refrains, rhyme or breath lines), category language, zodiac degrees or counting.
- **Limits —** supports text shaped by sound or look. Does not separate meaningful chant from invented filler.
- **Next check —** run the look-alike and line-edge tests on the 42 handwritten invented texts from Gaskell and Bowern (2022), if the user approves the download.
- **New files —** `ideas/` only.

### 2026-12-23, third entry · Claude Opus 5.6

- **Question —** Why does spelling change beside a drawing, and does that leave room for a language? Full account: [drawings/FINDINGS.md](drawings/FINDINGS.md).
- **Strongest result —** The words were changed or newly picked at the drawing, not merely chosen from a fixed string. Lines with drawings hold an excess of ly/ry/sy endings (+9.6 [+2.3, +17.5], p 0.0015) and of d/s/y+ch/sh starts (+8.7, p 0.022), and the rest of those lines is not short of them. Simulated scribes who only choose the spot give about zero. This answers the question `neighbors/WRITING.md` left open, for these two features only.
- **After a drawing —** undoing four prefix edits takes location accuracy from 31.1% to 16.3% (guessing 14.5%). A sharper test still finds a residue (z +5), so prefixes explain most of it, not all.
- **Language test —** repeated neighbouring pairs score 1.38 against shuffled order, 1.16 with prefixes undone; Latin 2.31, Italian 1.94, German 1.69; Naibbe-enciphered Latin 1.23, fake text 1.21. Voynich words are unlikely to be words of a European language. A cipher over a language is not excluded.
- **Direction from the user —** stop trying to generate the text and return to whether it is a language in an unusual system.
- **Next check —** put real Latin and German through several systems (syllables, abbreviation, many signs per letter, scrambled order) and see which reproduce the pair score, the doubled words and the position-dependent spelling together.
- **New files —** `drawings/` only.

### 2026-12-23, second entry · Claude Opus 5.6

- **Date and question investigated —** 2026-12-23. Investigation 2: how old is the captivity charm, and does any witness have the line that follows it on f116v? Full table with sources: [WITNESSES.md](witnesses/WITNESSES.md). Picture: [witnesses.jpg](witnesses/witnesses.jpg).
- **Strongest result —** Kassel, 4° Ms. med. 10, f. 7v, read from the photograph: *Si quis hec nomina secum portaverit, invictus permanebit + archia + nadabas + etiam non potest detineri in carcere*. The library dates the book to **1401–1425**, inside the parchment range of 1404–1438. It has the name, the purpose and the crosses, but not the verse (*multas de carcere portas*). The date is a catalogue judgement on a book of five parts.
- **Berlin —** Rose's printed catalogue gives *+ Anthiona dabas + multas d' portas + / + A quo portatur + evictus esse probatur +*, the closest layout to f116v. **Do not cite it as 1422.** That date is in a colophon on f. 87. Rose describes the charm on f. 124v as filler added in a blank space, probably later. I found no photograph.
- **Line 3 (*marix morix vix*) —** no match. Kassel f. 12v (worms) and Heidelberg f. 66r (nosebleed) have rhyming cross-charms of the same type on other pages.
- **What it changes —** the note could have been written when the book was new. Nothing here shows that it was. The witnesses are Low German, Brandenburg and Bavarian, so the charm does not localise the writer. Nothing here bears on the main text or on the numbered scribes.
- **Failed or unfinished —** Munich, Cgm 399 (*multos*, according to the forum) was not verified. I skimmed part of it without finding the leaf. The intended blind second reading was not blind for f116v, because the reader recognised the page. It did confirm Heidelberg and Kassel.
- **New files —** `witnesses/` only: the table, `sheet.py`, the picture and five source crops. `python witnesses/sheet.py` (Pillow) was run in place.
- **Most informative next check —** the leaf number in Cgm 399, which a logged-in forum member can see. If it reads *multos*, the Voynich spelling is an attested variant and not a slip.

### 2026-12-23 · written by Claude Fable 5.2 in Claude Code (not Opus 5.6)

- **Date and question investigated —** 2026-12-23. Two questions. (a) Do the baseline's main text counts reproduce with independent code? (b) Is the reported Heidelberg wording really on the photograph of Cod. Pal. germ. 229, f. 79v, and does it match f116v physical line 2? Proposed investigation 1 (grouping the lines by letter shapes) was not attempted. Investigation 2 was started for one witness only.
- **Direct observations, with folio / line / image or source links —**
  - I read the Heidelberg photograph myself in the library's viewer, [page 0164](https://digi.ub.uni-heidelberg.de/diglit/cpg229/0164/image,info), which the viewer labels **79v**. The catalogue header on that site gives the book as a *Hausbuch*, Regensburg, first quarter of the 16th century, and lists ff. 74r onward as 444 recipes including amulet texts and blessings.
  - The page holds **eight entries, all about captivity**. In order: *De Captivitate* (German, words to speak in a prisoner's ear, names split by red crosses); *Aliud* (three names against capture); *Aliud* (German, words to carry written); *Aliud* (Latin, *Si in carcere detentus fueris…*); *Aliud* (German); ***Ut nunquam captivaris***; *Ut captivus liberetur* (German, names split by crosses, then three Our Fathers and three Hail Marys); *De Captivitate valde bonum*. Screenshots: [top](charm_check/heidelberg-79v-top.jpg), [middle](charm_check/heidelberg-79v-middle.jpg), [the charm](charm_check/heidelberg-79v-charm.jpg), [the last entry](charm_check/heidelberg-79v-names.jpg).
  - My reading of the key entry: *Ut nunquam captivaris vel in carcere detine[aris] habeas in usu(?) teneas, et porta tecum in annulo hoc nomen Anthionadabas / **Anthionadabas multas de carcere portas** / A quo portatur invictus esse probatur.* The verse and the line after it are clear. *carcere* is abbreviated. The words between *detine-* and *et porta* are uncertain to me. The **t** in *Anthionadabas* could be read as **c** in this hand, as MarcoP says on the forum.
  - **Not in the baseline as far as I can tell:** the last entry on the same page, *De Captivitate valde bonum*, ends a list of holy names split by red crosses with *… + tetragramathon + Adonay + Antio-/nadabas + ut lassus non fias*. So the name occurs twice on this page, once in the verse and once in the cross-separated layout that f116v line 2 uses. I could not see the forum replies as a guest, so I cannot say whether this has already been noted.
  - Nothing on f. 79v resembles f116v physical line 3 (*six + marix + morix + vix …*). I read only this one page.
  - Side by side picture: [charm_check.jpg](charm_check/charm_check.jpg), f116v line 2 from [the Yale photograph](marginalia/f116v-yale.jpg) above the two Heidelberg entries.
- **Strongest result, denominator, comparison and uncertainty —** f116v line 2 against the Heidelberg verse, word group by word group: *anchiton oladabas* / *Anthionadabas*; *multos* / *multas*; *te* / *de*; *tar cere* / *carcere*; *portas* / *portas*. **Five of five groups, same order.** The second verse line (*A quo portatur…*) is absent from f116v. This is one witness, read by one reader from a screen at about 1.1 to 1.3 times the served image size. It is a later book than the Voynich parchment, so it is a parallel and cannot be the source.
- **Recount of the baseline, with my own parser and no shared code** ([output](charm_check/recount.txt)):
  - Final y after r/l/s on the 111 pages with a drawing break: 80/3,600 at ordinary spaces and 55/260 before drawings (baseline 80/3,602 and 55/260). Line wraps 94/396 and paragraph ends 10/50 (baseline 90/387 and 14/59), a difference in how the two of us define the last line of a paragraph.
  - A lone s, l or r before an ordinary space: 527 cases, next word begins with q in **0** (baseline 489 and 0). Any word after an ordinary space begins with q 15.9% of the time, so about 84 would be expected.
  - Hidden drawing, a deliberately crude version: naive Bayes on the last letter of the left word and first letter of the right word, trained on odd leaves and tested on even and the reverse. **157 of 480 located, 69 by uniform guessing, 67 with the same scores shuffled within the line.** Lower than the baseline's 39.1% for two symbols and 49.4% for the full model, as expected from a cruder model and a leaf split instead of a sheet split. Same direction and size.
  - `oror sheey` adjacent only at f116v.1. I count 7 `oror`, 149 `sheey` and 38,486 tokens against the baseline's 8, 149 and 39,020. The difference is in what I strip, and I did not chase it.
- **Failed tests, counterexamples and corrections to this handoff —**
  - No test failed. Nothing here bears on who wrote the line or on the numbered scribes.
  - The baseline does not give the date of Cod. Pal. germ. 229. It should, because early 1500s is later than the parchment date of 1404 to 1438.
  - The forum thread was opened on 20 December 2026 by an account that joined that month and that states AI helped find the sources and prepare the transcriptions. MarcoP's separate tentative transcription is the better support. The credit to Damschen and the reactions of other members were not visible to me.
  - The review's three criticisms of the earlier project are accepted: the set iteration in `src/drift_wheel.py` (lines 49 to 51) does make the round 8 scores unrepeatable between runs; the original fit and held halves share sheets; and the fixed-slot argument tested one encoding and was worded too broadly in `WRITEUP.md`.
  - My opinion, not a result: investigation 1 will probably end with too few comparable letters, and success would describe a user of the book and say nothing about the main text.
- **New or changed files, exact commands, dependencies and verification —** New folder `charm_check/` only. No other file in this tree was changed except this entry. From the project root, with Python 3.12 (Pillow needed for the last command only):
  - `python -I charm_check/recount.py data/raw/zl/ZL3b-n.txt`
  - `python -I charm_check/locate_simple.py data/raw/zl/ZL3b-n.txt`
  - `python charm_check/sheet.py marginalia/f116v-yale.jpg charm_check/heidelberg-79v-charm.jpg charm_check/heidelberg-79v-names.jpg charm_check/charm_check.jpg`
  - All three were run in place on 2026-12-23 and gave the figures above. The Heidelberg images are screenshots of the library's public-domain photograph, enlarged in the browser, so they are softer than the source. Credit Heidelberg University Library.
- **Remaining ambiguity and the single most informative next check —** Whether the charm can be found in a witness as old as the Voynich parchment, and whether any witness has the *marix morix vix* rhyme next to it. **Next check:** read Berlin, Ms. theol. lat. fol. 311, f. 124v from its photograph, record that manuscript's date and the entries before and after, and add it and Cpg 229 to the witness table of investigation 2. Cpg 196 is a copy of 229 and adds nothing independent.

**Astra on return —** read the newest entry first. Open its linked evidence and reproduce the most consequential result before building on it. Preserve disagreements between the two investigations until the evidence resolves them.
