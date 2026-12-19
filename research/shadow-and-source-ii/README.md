# The Shadow and the Source II

**Relational Reconstruction, Numerical Invariance and Lexical Correspondence in the Greek New Testament**

Matthew Scott Gibson · Crimson University · Crimson Symphony Media LLC
Research preprint · 19 December 2026 · v1.0

[Read the paper](The_Shadow_and_the_Source_II.pdf) · [Rules and column definitions](LEDGERS.md) · [Word ledger](data/words.csv.gz) · [Case ledger](data/cases.csv.gz) · [Seven John cases](john_cases.csv) · [Five rare rows](rare_matches.csv)

Matthew 27:34 and 1 Peter 2:22 score 6,328 with the iota subscript counted and 6,318 with it omitted. Subtracting John 1:1 gives 2,701 in both columns. The first four words of 1 Peter 2:3 score 2,701. No earlier verse of Matthew 27 has a proper opening with both scores. That chapter question separates these candidates when verse order is known. The opening in 1 Peter 2:3 and the alternative whole verse in Matthew share the verb γεύομαι, “to taste.”

## Recount from the named verb ledger

From this directory with Python 3.10 or newer, run the following. No installation or internet connection is needed.

```sh
python recount.py
python verify.py
```

The first program recomputes each match from the verb headwords. The second also rebuilds every comparison from the two word scores, checks a separate enumeration and verifies the counts in the paper.

| Comparison | Cases | Share a verb | Share a verb with ≤15 uses | Share γεύομαι |
|---|---:|---:|---:|---:|
| Original opening cutoffs | 40,219 | 3,627 | 5 | 1 |
| Different opening and comparison verses | 40,206 | 3,614 | 5 | 1 |
| Unique ordered candidate pairs | 1,160 | 457 | 4 | 1 |
| John 1:1 as anchor | 7 | 1 | 1 | 1 |

**Why the totals differ.** The original rule allows an opening to be compared with its own verse. All 13 such rows have a verb in the opening. Removing them changes the shared-verb count to 3,614, so the numerical equality with John’s counted score of 3,627 depends on this counting choice. All five rare rows survive. Two of the five use different cutoffs in Acts 15:1. The results are retrospective and overlapping. They do not estimate the odds of authorial intent.

## Which configurations enter the search?

Take a pair of whole verses V and W that share both scores with each other and with no third verse. Try both orders. Take the first k words of a verse U earlier in V’s chapter, leaving at least one word out. Call this opening P. Keep (U, k, V, W) once if both conditions hold.

1. At least one whole verse A anywhere has both scores of V minus the corresponding scores of P.
2. No opening earlier in W’s own chapter matches P on both scores.

Intersect the verb lemmas in P and W. Set the rare flag when at least one shared lemma has 15 or fewer tokens in the 27 books. The original example motivated this threshold. The [complete rules](LEDGERS.md) also specify Unicode handling, all alternate anchors, the two triangles and the archived per-word scores.

## Independent checks and underlying text

- [recount.py](recount.py) reads every named verb in [words.csv.gz](data/words.csv.gz) and recomputes the flags in [cases.csv.gz](data/cases.csv.gz).
- [ledgers.py](ledgers.py) regenerates the case ledger. [independent.py](independent.py) instead takes the symmetric difference of earlier opening score sets.
- [focal.py](focal.py) checks the seven Hebrew values, the candidate verses, the 34 broader John cases and the seven filtered cases.
- [overlap_control.py](overlap_control.py) tests self-comparison and substitutes V for W as the comparison partner. [check.py](check.py) regenerates the [concordance](concordance.csv), [comparison counts](comparisons.csv), John rows and rare rows from compact numeric data.
- [source_hashes.csv](source_hashes.csv) pins each of the 27 [MorphGNT files](https://github.com/morphgnt/sblgnt/tree/aaed91e57c8e4a8dc9a2383e129ca5e75fe6393d). To verify every score and verb headword against the original text, run `python verify.py --source /path/to/sblgnt` with that exact revision.

To rebuild the PDF, install the version in [paper/requirements.txt](paper/requirements.txt) and run `python paper/build.py`. The renderer takes text from [manuscript.md](paper/manuscript.md) and populates two tables from CSV. The repository shares Inter and Lora with the [earlier lattice paper](https://github.com/ultranetcommand-neo/logos-invariant/tree/main/research/shadow-and-source). The standalone supplement includes both fonts. PDF rendering is separate from verification.

[Rights and provenance](RIGHTS.md) · [Citation](CITATION.cff) · [Preceding Greek gap search](https://github.com/ultranetcommand-neo/logos-invariant/tree/main/textual/greek-gap) · [Project](https://github.com/ultranetcommand-neo/logos-invariant)
