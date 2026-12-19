# LIGHT · Individual word test · Frozen protocol v2.0.0

**18 December 2026, Eastern time.** Matthew Scott Gibson selected LIGHT in the creation command of Genesis 1:3. OpenAI Codex built the protocol and code. The scorer for a future run is unassigned. Record the actual scorer, any prior inspection, the immutable registration commit and the start time before opening outcomes. Publish every outcome on the day of the first authorized run or report the technical abort. No run date has been set.

## Question and predictions

Does the noun in “Let there be light” itself supply an odd triangular frame, and does the same property recur unusually often in other written forms of that noun? The shape comes from the earlier foundation rule and the geometry of paired repair sites. Applying it to LIGHT is a new conjecture. The hypothesis concerns a lexical identifier. It does not distinguish literal and figurative uses.

For a complete written word with standard Hebrew score S, a hit requires

$$S = k(2k-1) = T_{2k-1}, \quad k \in \mathbb{Z},\quad k\ge3.$$

Equivalently, 8S + 1 must be the square of an odd integer r with (r−1)/2 odd and at least 5. These are the same size and parity conditions used in v1. The word must supply the entire value. No adjacent word, stem extraction, added constant, alternate alphabet, negative k, even-index triangle or other figurate family may qualify.

1. **P1 · Exact word.** Predict a hit for the first qualifying Hebrew common noun with numeric lemma 216 in Gen.1.3, the LIGHT of the command. Require the unsegmented form normalized to אור. Score that occurrence once. The later repetition in the verse gets no vote. A shape miss fails P1. A missing or inconsistent anchor is a technical abort. This is a single deterministic check with no p-value.
2. **P2 · Other forms.** Predict that among distinct eligible spellings of the same noun in the comparison books, at least two will hit, the hit fraction will be at least twice the average matched noun fraction, and the inclusive upper-rank probability will be at most 1/20. Require at least 19 matched controls. All conditions are mandatory. A zero control mean still requires two hits and the rank gate. A missing target or fewer than 19 controls is insufficient evidence and cannot pass. No widening of the match.

Report both predictions even if the first fails. The joint forecast succeeds only if both pass. P2 is the sole statistical test, one-sided at 0.05. No secondary search, combined p-value, pooled languages, alternate spellings selected by hand, or rescue criterion is allowed. The two-hit and twofold gates are design choices for this study. Power is unknown.

## Text and prior exposure

Use the [Open Scriptures Hebrew Bible](https://github.com/openscriptures/morphhb/tree/db6c5c9b46b8f39346f10915ddb1a70dcd429901) at the revision and exact paths in [inputs.json](inputs.json). Genesis supplies only the anchor. P2 uses the earlier 37 books excluding Genesis and Psalms, with 19,153 source verses before token filtering. The list excludes VerseMap.xml. Verify all 38 Git object IDs and the 37 prior SHA-256 values before scoring. Record all 38 SHA-256 values in the result. The Genesis blob ID comes from the archived v1.0.1 file inventory.

The Genesis passage is familiar. The earlier project investigated Genesis, Psalms and the Greek New Testament. The [v1 evaluation](../../results/logos-predictor-v1/README.md) already processed the other books and their word scores. The reduction revisited positions in that material. This registration precedes the new LIGHT analysis. The underlying texts are reused. This is neither a blinded new corpus nor an independent replication. The vocabulary and geometry were motivated by earlier work. No correction is claimed for the broader history of research choices.

## Token rules

- Use direct OSIS w children of each verse in XML order. Positions count those children from 1. Ignore nested alternate readings and notes outside those words. No selection by English translations.
- The numeric lemma must contain exactly one run of ASCII digits, parsed as a whole integer. Pool alphabetic variants. Require the Hebrew H language marker and exactly one slash-delimited morphology part beginning Nc. Every other part must start with C, R, T or S. This excludes Aramaic, proper names, verbs, multiple numeric IDs and untagged items. The target is [H216](https://www.blueletterbible.org/lexicon/h216/kjv/wlc/0-1/), excluding the related verb and other illumination vocabulary. See the [source morphology codes](https://github.com/openscriptures/morphhb/blob/db6c5c9b46b8f39346f10915ddb1a70dcd429901/parsing/HebrewMorphologyCodes.html).
- Concatenate text in each w. Fold ךםןףץ to כמנפצ. Keep only the 22 Hebrew consonants. Ignore vowel marks, accents, punctuation, slashes and other characters. Retain the letters of attached prefixes and suffixes. Add values 1 through 9 for aleph through tet, 10 through 90 by tens for yod through tsadi, and 100 through 400 by hundreds for qof through tav.
- In P2 require at least one extra morphology part alongside Nc. Drop empty spellings and the anchor spelling from every family. The purpose is to test words with attached material using a symmetric rule. A standalone unsegmented inflection is outside P2. A spelling means the complete normalized consonant string. Collapse duplicates within each numeric lemma across the entire comparison set. A homograph tagged under two lemmas contributes once to each. The matched noun families get exactly the same filtering.

## Comparison and decision

For each noun family let D be the number of distinct eligible spellings and Q the fraction of them that hit. Match the target to every other eligible common noun with both the same lower median normalized length and the same floor of log base 2 of D. Lengths are over distinct forms, with the shorter of the two middle observations used for even D. Match strata are fixed before using values. Unmatched nouns do not enter the reference distribution.

Under the conditional comparison model the LIGHT label is exchangeable among the M + 1 families in its stratum. Each family has equal weight. Compare Q for LIGHT to the arithmetic mean of the M other fractions. Enumerate all possible placements of the designated label. With ties counted against the prediction,

$$p = \frac{1 + \#\{i \text{ among controls with } Q_i \ge Q_{LIGHT}\}}{M+1}.$$

Use exact fractions for all gates. The rank measures rarity under this assumption. Matching controls only typical word length and spelling diversity. Shared stems, letters, affix inventories, homographs, morphology, genre and usage can still affect the ranking. The test cannot identify a cause, assign a probability of authorship, or establish a general law from one noun.

## Audit and stopping

Read the pinned objects with Git replacement disabled. On an input, code, format or integrity error stop and preserve the error. Document any necessary fix in a separate dated registration before scoring again. Never overwrite an earlier registration or a result. One complete evaluation is allowed. Publish the full JSON including misses, target word scores and positions, the matched noun table and ties, plus the registration commit, execution details and interpretation. Reproduction of the identical calculation must be labeled as such. Report unsuccessful and inconclusive outcomes as prominently as successes.

Original work of the Open Scriptures Hebrew Bible available at https://github.com/openscriptures/morphhb. Lemma and morphology data are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). No corpus text files are bundled.
