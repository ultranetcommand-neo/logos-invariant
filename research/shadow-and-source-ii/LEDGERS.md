# Reconstruct the 40,219 comparisons

The two ledgers let readers recount the published rows, rebuild the comparison set from word scores, or recompute both tables from the pinned Greek edition. The files are gzip-compressed UTF-8 CSV. Keep all verse keys as six-character strings to preserve leading zeros.

## Recount from cases alone

Run the following from the folder containing `ledgers.py` with Python 3.10 or later.

```python
import csv, gzip
with gzip.open("data/cases.csv.gz", "rt", encoding="utf8", newline="") as f:
    rows = list(csv.DictReader(f))
print(len(rows))
for flag in ("share_any", "share_rare", "share_taste", "john", "triangles"):
    print(flag, sum(int(row[flag]) for row in rows))
print(next(row for row in rows if row["share_taste"] == "1"))
```

There are 40,219 rows. The five column sums are 3,627, 5, 1, 7 and 6 in that order. These counts overlap. The two final flags identify subsets of the numerical search.

## Regenerate and check the tables

- `python ledgers.py` reads the word ledger, checks word order, verse labels, both scores and verb identifiers against `scores_verbs.txt.gz`, then rebuilds all case rows and compares their CSV bytes to the decompressed case file. This works offline.
- `python ledgers.py --source /path/to/sblgnt` also checks the hash of each of the [27 original files](https://github.com/morphgnt/sblgnt/tree/aaed91e57c8e4a8dc9a2383e129ca5e75fe6393d) against `source_hashes.csv` and verifies every score, tag and named verb against those files. Use this check to audit the spelling of the headwords.
- `python ledgers.py --source /path/to/sblgnt --build` regenerates both compressed files in a working copy. Compare decompressed contents across platforms because gzip headers or compression routines can differ.

## Word ledger

The 137,554 rows in [words.csv.gz](data/words.csv.gz) include 28,056 verb tokens and 1,853 distinct verb lemmas. The source order is the manifest order, then the order of printed words within each book.

| Column | Meaning |
|---|---|
| `bcv` | Two digits each for book, chapter and verse in MorphGNT order. John 1:1 is `040101`. |
| `book` | Abbreviation from the source filename. |
| `position` | Word index within the verse, starting at 1. |
| `counted`, `omitted` | Word scores with iota subscript assigned 10 and 0, respectively. |
| `pos` | MorphGNT part of speech from source field 2. |
| `verb` | Exact field 7 lemma when the tag is `V-`, otherwise empty. |

For each printed word in source field 5, decompose Unicode to NFD and lowercase it. Sum alphabetic characters in the rows αβγδεϛζηθ (1 through 9), ικλμνξοπϟ (10 through 90 by tens) and ρστυφχψωϡ (100 through 900 by hundreds). Final sigma counts as 200. Add 10 for each combining U+0345 only in the counted column. Ordinary written iota scores 10 in both. Verb identity uses the supplied lemma, independent of scoring.

## Case ledger

One row in [cases.csv.gz](data/cases.csv.gz) has key `(opening, k, v, w)`. Sum both word scores in parallel. A score match requires equality in both columns for the same passages.

1. Group whole verses by the pair of totals. Keep only groups with exactly two verses. Try each orientation of the pair as V and W.
2. For every verse strictly earlier than V in V's own chapter, take its first k words for each k from 1 to the verse length minus one. Call this opening P.
3. Compute the pair of differences V − P. Keep the case if at least one whole verse A in the corpus has that pair of scores. A may coincide with any of the other passages.
4. Exclude the case if any proper opening of a verse strictly earlier than W in W's own chapter has both scores of P. Even a different cutoff or different words exclude it when both scores match.
5. For each remaining case, intersect the distinct verb lemmas of P and all of W. Count each grammatical verb token in the full corpus when assigning a lemma's frequency.

| Column | Meaning |
|---|---|
| `opening`, `k` | Verse key and number of initial words retained in P. |
| `v`, `w` | Later verse and its other whole-verse candidate, respectively. |
| `p10`, `p0` | Scores of P with iota counted and omitted. |
| `v10`, `v0` | Whole-verse scores shared by V and W. |
| `a10`, `a0` | Scores of A, equal to V − P. |
| `anchors` | Space-separated keys of **all** possible A verses. |
| `verbs`, `frequencies` | Space-separated shared lemmas in Unicode order and their corpus token counts in matching order. Both cells are empty for no overlap. |
| `share_any` | 1 if the intersection contains any lemma, otherwise 0. |
| `share_rare` | 1 if at least one shared lemma occurs at most 15 times, otherwise 0. |
| `share_taste` | 1 if the intersection contains γεύομαι, otherwise 0. |
| `john` | 1 if John 1:1 appears among the possible anchors, otherwise 0. |
| `triangles` | 1 if both `p10` and `v10` are triangular numbers, otherwise 0. |

For example, `210203,4,210222,012734` means the first four words of 1 Peter 2:3, all of 1 Peter 2:22 and all of Matthew 27:34. The opening totals 2,701 in both conventions. Its second word shares γεύομαι with word 9 of Matthew 27:34. The only anchor is `040101`.

Each opening and cutoff is counted once per ordered pair. Expanding every list of anchors gives 47,376 rows. Collapsing all qualifying openings and cutoffs by ordered pair gives 1,160 pairs. The differing denominators describe distinct counting rules. The overlaps preclude reading these as independent trials.

## Attribution

James K. Tauber, ed., [MorphGNT: SBLGNT Edition, v6.12](https://doi.org/10.5281/zenodo.376200), provides the segmentation, tags and lemmatization. Michael W. Holmes, ed., [The Greek New Testament, SBL Edition](https://github.com/Faithlife/SBLGNT), © 2010 Society of Biblical Literature and Logos Bible Software, provides the printed words. The ledgers replace printed tokens with two scores, keep verb lemmas and derive the comparisons above. The derived tables are shared under [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/).
