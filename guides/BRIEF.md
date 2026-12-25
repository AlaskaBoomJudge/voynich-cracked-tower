# Voynich project brief: using known herbals as a guide to meaning

## Goal

Assume Voynichese is a real natural language, written plainly. It is not a cipher, and not a substitution of a known language. Under that assumption, find out how much *meaning* can be recovered without knowing the language or its sounds.

Known medieval herbals (Latin first, then others) serve as a guide to what the text is probably talking about. They are **not** a translation target.

A good result looks like: "this group of words probably names plant parts", with evidence that holds up on pages the method never saw. A clear negative result is also a success.

## Do not

- Do not try to read Voynichese as Latin, or as any other language.
- Do not propose word translations because they look or sound similar to known words.
- Do not produce a "translated" page. Broad word categories with confidence levels are the limit.
- Do not change the method after seeing the held-out pages.

## Background (verify before relying on it)

- About 38,000 words; vellum carbon-dated to the early 1400s.
- Sections, named from the pictures: herbal, astronomical/zodiac, bathing ("biological"), cosmological, pharmaceutical, recipes ("stars").
- Two statistical "dialects", Currier A and B, plus several proposed scribal hands. These partly overlap with the sections, so a "topic" difference may really be a dialect or scribe difference.
- Words have a rigid beginning-middle-end structure, letters are unusually predictable, similar words cluster together, and there are few repeated phrases.
- Position matters: certain tall "gallows" letters are strongly favored at the start of paragraphs, and line starts and ends behave differently from the middle.

## Data

1. **Voynich transliteration.** Look for the IVTFF-format files on René Zandbergen's site, voynich.nu. Use one main transliteration and repeat key results on a second. Keep page, section, dialect, scribe, paragraph, line and label information. Record how uncertain spaces and unreadable letters are handled.
2. **Guide texts.** Latin herbals and medical texts, ideally 15th century or earlier (candidates: Macer Floridus, Circa instans, the Herbarius tradition). Then the same genre in Arabic, Hebrew, German or Italian, where usable digital text exists.
3. **Plant picture features.** A simple table per herbal page: root shape, leaf shape, flower present, flower color and so on. Fill it in from the images **before** looking at any text results.

If a source can't be downloaded, stop and ask me for the file. Never substitute made-up or remembered text.

## Plan

### Phase 0: Can the method work at all?

Do this first. Take a known Latin herbal, cut it to about 38,000 words, and replace every word with a random ID. Run the full pipeline on it, using a *different* herbal as the guide.

**If it can't recover meaningful categories from disguised Latin, it can't be trusted on Voynichese. Stop and report.**

### Phase 1: Are first words on plant pages plant names?

Hypothesis: the first word of a herbal page is a plant name, so it should be unusually rare.

Compare how often first words are unique against:
- first words of later paragraphs on the same pages
- first words of paragraphs in non-herbal sections
- random words from the same pages

Repeat with the opening gallows letter removed. The rarity may only be a decoration or paragraph-start effect, and this is the most likely way to fool ourselves. Also check whether the core of the word reappears later on its page more often than chance.

### Phase 2: Find the recipe

Medieval herbals follow a pattern: name, other names, qualities (hot/cold, wet/dry), where it grows, uses, preparation. Test whether Voynich words prefer certain positions within plant-page paragraphs beyond the known line and paragraph effects, and whether that order resembles the guides.

### Phase 3: Match relationships

Describe each reasonably common word by its behavior: section spread, burstiness, position, neighbors. Compare groups of words with groups in the guide texts. With this little data, prefer simple count-based methods (such as PPMI + SVD) to neural embeddings, and trust groups over single words. Also try grouping words by shared core, since they may be inflected forms.

### Phase 4: Several guides

Repeat with each guide language. Keep only the categories that appear across guides. Anything that shows up with Latin alone is probably Latin leaking in.

### Phase 5: Held-out test

Before Phase 1, set aside a random half of the herbal pages, balanced between dialects A and B. Tune only on the other half. Then write down specific predictions (for example, "pages with this word group show prominent roots") and test them once against the picture table.

## Controls for every result

- Voynich text with words shuffled within pages, and within sections
- Meaningless text from a copy-and-modify generator (Timm and Schinner's "self-citation" idea)
- The disguised Latin from Phase 0
- Results reported separately for dialects A and B

A pattern that also appears in the meaningless text is not evidence of meaning. Correct for the number of tests run, and report effect sizes as well as p-values.

## Deliverables

- Reproducible Python code with fixed random seeds
- `RESULTS.md`: what was tested, what survived the controls, what failed
- A table of proposed word categories with confidence and evidence

## Start here

1. Check which data sources you can actually get, and tell me what's missing.
2. Fix the held-out split and save it.
3. Run Phase 0 and show me the result before moving on.
