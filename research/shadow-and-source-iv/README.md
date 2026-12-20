# The Shadow and the Source IV

**Recovering Greek morphology from English word choices**

Matthew Scott Gibson · Crimson University · Crimson Symphony Media LLC ·
Exploratory study · 19 December 2026

[**Watch the 81-second film**](https://github.com/ultranetcommand-neo/logos-invariant/raw/refs/heads/main/videos/The_Shadow_and_the_Source_12D_and_Koine_Greek.mp4) · [Scene guide and captions](../../videos/README.md#12d-geometry-and-koine-greek) · [Six points on the gold edge](../shadow-and-source/gold-edge/six-points/README.md)

[Illustrated preprint](The_Shadow_and_the_Source_IV.pdf) · [Corpus controls](CORPUS.md) · [Verse panel](panel.tsv) · [All 608 comparisons](search.csv) · [Results](results.json) · [Verification code](verify.py) · [Study III](../shadow-and-source-iii/)

Five English translations use **tasted** in both John 2:9 and Hebrews 6:5. John uses ἐγεύσατο, a third-person singular indicative. Hebrews uses γευσαμένους, an accusative masculine plural participle. With just those five English words, a reader cannot tell which of the two Greek forms produced the observation.

[Study II](../shadow-and-source-ii/) identified a shared verb, γεύομαι, in Matthew 27:34 and 1 Peter 2:3. This study examines all 15 occurrences of that verb in the pinned Greek New Testament. They have nine distinct inflected forms and nine distinct MorphGNT grammatical tags. **One extra bit from the Greek source resolves all remaining ambiguities in this panel** when the English labels distinguish nouns from verbs.

**What happens when the verse is missing from the lookup table?** With the NIV and NLT labels plus the Greek singular flag, all 15 rows resolve in the complete table. When each verse is withheld in turn, only five have a matching entry among the other 14. The other ten receive no answer.

## What counts as recovery?

Group the 15 rows by their English labels. A row is resolved if every row in its group has the same full eight-slot Greek tag. Several rows can share a tag. The grouping never uses references, Greek spellings or row numbers. The English inputs are parallel observations of a passage, with no assumed sequence of translation between editions.

| Observations retained | Rows resolved | With Greek singular flag |
|---|---:|---:|
| Five English word labels | 5/15 | 13/15 |
| Five labels distinguishing nouns from verbs | 7/15 | 15/15 |
| NIV and NLT labels distinguishing nouns from verbs | 6/15 | 15/15 |

The [panel](panel.tsv) records a six-digit book, chapter and verse identifier, the Greek tag and five English labels. V means *taste* as a verb, N means *taste* as a noun, D means *tasted*, G means *tasting* and a dash denotes no form of *taste*. The bare-word comparison merges V and N. A missing English match can reflect a paraphrase.

## Why one bit works here

Exactly three groups contain conflicting tags after preserving noun and verb distinctions in KJV, NASB 1995, ESV, NIV and NLT, in that order.

| English labels | Greek number is singular | Greek number is plural or inapplicable |
|---|---|---|
| V V V V – | John 8:52 | Matthew 16:28, Mark 9:1, Luke 9:27 |
| D D D D D | John 2:9 | Hebrews 6:5 |
| – – – – – | Acts 20:11 | Acts 10:10 |

Store 1 when the sixth tag slot is S, and 0 otherwise. The infinitive in Acts 10:10 has no number and receives 0. Every group above now separates into two groups, each with just one tag. Zero additional bits cannot suffice because identical observations require different answers. With this panel as a lookup table, one binary answer suffices in the worst case. Only the eight rows above require that question.

The [search](search.csv) tests all 32 subsets of the five translations, including the empty set, against 19 questions of the form “Does this tag slot equal this observed value?” The choices include inapplicable fields and values constant in the panel. Each cell counts resolved rows. The unassisted baseline is separate. Ten of 608 combinations resolve all rows. Every success uses the singular flag together with either NIV and NLT, or KJV, NASB 1995 and NLT, including supersets. NIV and NLT are the unique smallest pair in this search.

## What the lookup table can do

An English paraphrase can help distinguish rows even when it drops a Greek grammatical distinction. John 8:52, Hebrews 2:9 and Colossians 2:21 all receive the label V in the first four editions. The NLT column gives them a dash, D and V respectively. In 1 Peter 2:3 the NLT uses a noun. That marks the row differently from Hebrews 6:5, where the NLT uses *tasted*. A label can identify a passage in a small table without carrying the grammar of the source verb.

For the following diagnostic, keep the selected rule fixed. Hide one row, retain its English labels and its Greek singular flag as the query, then look for that key among the remaining 14. Return a tag only if at least one matching row exists and every matching row agrees. Repeat for each verse.

| Labels plus the Greek flag | Groups of size 1 / 2 / 3 | Correct lookups | No matching key | Wrong tag |
|---|---|---:|---:|---:|
| NIV and NLT | 10 / 1 / 1 | 5 | 10 | 0 |
| All five editions | 12 / 0 / 1 | 3 | 12 | 0 |

The five covered occurrences are the three Synoptic parallels and the Acts 10:10 and 23:14 infinitives. Both infinitives have no form of *taste* in NIV or NLT. Their shared key no longer matches when the additional editions distinguish Acts 23:14. More details can separate known rows while making exact matches to a new row less frequent.

The same panel was used to select the rule. This diagnostic measures lookup coverage under deletion. A blind assessment of grammar would require independent examples and an explicit account of which information the reader receives. These numbers do not rank the translations.

## A separate Greek corpus control

The [corpus supplement](CORPUS.md) counts 602 combinations of part of speech and parse across 137,554 tokens. Even knowing a normalized Greek form leaves an average 0.2063 bits of uncertainty about its annotated analysis. Of 2,894 occurrences of σύ, 1,857 are nominative, dative or accusative. Across all cases, 22 verses contain both singular and plural forms. The pronoun comparison models idealized English labels. It does not assume that actual translations render each word in isolation.

## Limits and checks

- The flag comes from the original Greek annotation. This retrospective search measures how much extra information suffices on these rows. It cannot establish that a reader can infer the flag from English, that the same rule works on unseen verbs, or how much meaning a complete translated sentence conveys.
- The KJV verb *taste* corresponds to four distinct tags and the ESV verb to five. The difference is the infinitive in Acts 23:14. The [verse comparison](../translation-audit/Taste_Translation_Comparison.md) links each passage.
- On the 13 occurrences where both ESV and NASB 1995 retain a form of *taste*, NASB 1995 separates Matthew 27:34 as *tasting* from four other ESV *tasted* matches. Under equal weights, the resulting decrease in conditional entropy is 0.277665 bits per occurrence for the full tag and 0.065750 bits for the participle indicator. These are sample averages. All recovery decisions use integer counts.

## Reproduce

From this directory in the repository, use Python 3.11 or newer. The offline command checks the panel against the [word table](../translation-audit/Taste_Translation_Comparison.md) and [part-of-speech ledger](../translation-audit/data/taste.csv), then recomputes the panel results, the withheld lookups and the corpus controls from saved counts. The optional second command also checks all [27 digests](../../textual/source_hashes.csv) and extracts every occurrence, form and tag from the pinned Greek source. Both use the standard library. They rely on the published English observations.

```sh
python -B verify.py
python -B verify.py --source /path/to/sblgnt
```

## Sources and reuse

Michael W. Holmes, ed., *The Greek New Testament, SBL Edition*, © 2010 Society of Biblical Literature and Logos Bible Software. James K. Tauber, ed., [MorphGNT, SBLGNT Edition](https://doi.org/10.5281/zenodo.376200), version 6.12, [pinned revision](https://github.com/morphgnt/sblgnt/tree/aaed91e57c8e4a8dc9a2383e129ca5e75fe6393d). The panel joins 15 MorphGNT parses to English categories from Matthew Scott Gibson’s [translation audit](../translation-audit/). The adapted morphology tables retain [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). The Python code uses the repository’s [Apache 2.0 license](../../LICENSE).
