# Greek morphology and two models of English pronouns

Matthew Scott Gibson · [The Shadow and the Source IV](README.md)

[Aggregate counts](corpus-counts.json) · [Results](corpus-results.json) · [Mixed-number verses](mixed-verses.csv) · [Reproduction code](corpus.py)

## How much does an isolated Greek form tell us?

Give each of the 137,554 MorphGNT tokens equal weight. The target label combines part of speech (column 2) with the eight-slot morphological parse (column 3). The 602 observed labels have empirical entropy **6.580805 bits per token**. The parse alone omits the part of speech.

| Observed Greek field | Distinct forms | Forms with multiple labels | Tokens in those forms | Remaining label uncertainty, bits per token |
|---|---:|---:|---:|---:|
| Normalized word, column 6 | 17,566 | 1,005 | 44,969 | 0.206296 |
| Word with punctuation stripped, column 5 | 19,335 | 1,047 | 43,067 | 0.198470 |

Both fields use the exact strings supplied by MorphGNT. For each form, calculate the Shannon entropy of its label frequencies. Weight each form by its token count divided by 137,554 and sum. A form with only one observed label contributes zero. This describes ambiguity in a finite corpus. Context may distinguish readings that the isolated form leaves open. No held-out prediction or English alignment enters this calculation.

## What happens when pronouns merge?

The lemma σύ occurs 2,894 times in 2,023 verses. The table includes all eight observed case and number combinations. The two encoding models use the same 1,857 non-genitive tokens, excluding 1,037 genitives to keep possessive forms outside the comparison.

| Greek case | Singular | Plural | Four-label model, singular / plural | One-label model |
|---|---:|---:|---|---|
| Nominative | 173 | 236 | thou / ye | you |
| Dative | 215 | 607 | thee / you | you |
| Accusative | 195 | 431 | thee / you | you |
| Genitive | 478 | 559 | excluded | excluded |

| Remaining uncertainty in bits per included token | Four labels | One label |
|---|---:|---:|
| Grammatical number | 0 | 0.897677 |
| Case and number jointly | 0.767725 | 2.415166 |

The four labels preserve number while merging dative and accusative. The single label also loses the number distinction. The four-label output carries 1.647441 bits on this sample, exactly the reduction in uncertainty about the joint target before rounding. These are stipulated grammatical mappings. They cannot establish frequencies or information loss in an actual English Bible.

**Twenty-two verses contain both singular and plural forms of σύ.** Removing the genitives leaves twelve such verses among 1,495 verses with a retained pronoun. John 3:7 has a dative singular followed by an accusative plural. In 2 Timothy 4:22 both forms are genitives, so that verse drops out. The [verse list](mixed-verses.csv) preserves token order. The first letter gives case (N, D, A, G) and the second gives number (S, P). A 1 in the final column means both numbers remain after excluding genitives. This test uses verse boundaries and the specified lemma alone. It does not count inflected verbs or number changes between adjacent verses.

## Replay and provenance

From this directory, run `python -B corpus.py` with Python 3.11 or newer. The offline replay recomputes both results files from the compact ledger. The ledger contains all label totals and two form histograms. A key such as `5 2` counts forms whose two observed labels occur five and two times. Single-number verses are grouped by their case and number counts. Mixed-number verses retain their identifiers.

Run `python -B corpus.py --source /path/to/sblgnt` to check the [27 input hashes](../../textual/source_hashes.csv), rebuild the ledger from the original files and compare it byte for byte. Both commands check the regenerated summary and verse list against the published files. Entropies use base-two logarithms and are rounded to nine decimal places in the JSON.

Source edition by Michael W. Holmes, *The Greek New Testament, SBL Edition*, © 2010 Society of Biblical Literature and Logos Bible Software. Parsing and lemmatization by James K. Tauber, ed., [MorphGNT, SBLGNT Edition](https://doi.org/10.5281/zenodo.376200), [pinned revision](https://github.com/morphgnt/sblgnt/tree/aaed91e57c8e4a8dc9a2383e129ca5e75fe6393d). The adapted counts and grammatical comparisons retain [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Python code is covered by the repository [license](../../LICENSE).
