# What stays fixed when the iota score changes?

Matthew Scott Gibson · The Logos Invariant · Retrospective analysis

The score of 1 Peter 2:22 minus the score of John 1:1 is **2,701** under either convention. It equals the Hebrew score of Genesis 1:1 and the score of the first four words of 1 Peter 2:3. The Greek wording stays the same throughout.

| Iota subscript | John 1:1 | 1 Peter 2:22 | Difference | Later verse triangular? |
|---|---:|---:|---:|---|
| Count as 10 | 3,627 | 6,328 | 2,701 | Yes, 112 rows |
| Count as 0 | 3,617 | 6,318 | 2,701 | No |

Each whole Greek verse contains one iota subscript. Give that mark any common weight *w* and the difference is (6,318 + *w*) − (3,617 + *w*) = 2,701. This cancellation explains why the difference stays fixed. The result makes no claim about changing every letter weight or translating between languages.

## Reproduce the result offline

Use Python 3.10 or newer. From the extracted ZIP directory, run `python verify.py`. From the repository root, run `python textual/greek-gap/verify.py`. Each command recomputes the results and checks the two saved outputs. No network access or additional packages are required.

To inspect a fresh run, change to the directory containing `Greek_Gap_Check.py` and run

```sh
python Greek_Gap_Check.py > new_matches.csv 2> new_summary.txt
```

The script checks the input digest before scanning. It accepts an optional path to the pinned score file. To rebuild the distribution from a checkout, use `python textual/greek-gap/verify.py --build`.

## Search in Greek, then compare with Hebrew

1. Take each complete Greek verse in turn as an anchor *A*. John 1:1 is the example of interest. Anchors may come from any chapter and may also appear elsewhere in a triple. Different verses with equal scores count separately.
2. Take an opening *P* of one or more whole words from the start of a verse, stopping before its final word. Take any later whole verse *V* in that same chapter.
3. Keep the triple if *P + A = V* with the subscript counted **and** omitted. The same three passages must work twice.
4. Check whether *P* and *V* are both triangular in each convention. A positive integer *n* is triangular exactly when 8*n* + 1 is a perfect square. The test allows any row counts.
5. After the Greek search, score Hebrew Genesis 1:1 with standard letter values and final forms normalized. Compare its value with the recovered opening.

The search does not take 2,701, 6,328, a four-word cutoff or a passage in 1 Peter as inputs. The known example motivated the choice of John, the two scoring rules, the chapter boundary, the reading order and the triangular filter. These are retrospective counts. They cannot establish intentional encoding or supply odds of authorship.

## How often does another verse work?

The table covers 7,927 candidate anchors across 260 chapters of the Greek New Testament. Every row requires the same equality under both scoring rules. The last row is the intersection of the two preceding rows.

| Additional filter on the opening and later verse | John 1:1 pairs | All triples | Distinct anchors |
|---|---:|---:|---:|
| None | 34 | 263,419 | 7,594 |
| Both triangular with iota counted | 1 | 39 | 36 |
| Both triangular with iota omitted | 0 | 37 | 32 |
| Both triangular under both rules | 0 | 21 | 19 |

For John 1:1, only the first four of six words in 1 Peter 2:3 paired with all of 1 Peter 2:22 pass the counted triangle test. The opening sums to 15 + 828 + 380 + 1,478 = 2,701, the 73rd triangular number. Its cutoff separates an adjective from its subject. The complete verse scores 3,571. The later verse scores 6,328, the 112th triangular number, when the subscript counts.

[summary.txt](summary.txt) gives the full counts. [matches.csv](matches.csv) lists all 34 John matches and every triple passing either triangular filter, with overlapping cases included once. The 88 data rows are a subset of the 263,419 triples. The `words` column gives the prefix length. Each final flag is 1 if both scores are triangular under that rule. Subtract the opening score from the whole score to recover the anchor score in either convention.

## Data and licensing

The numeric input is the unchanged [score table and source documentation](https://github.com/ultranetcommand-neo/logos-invariant/tree/e822ca9e3d6dac2b4ba4916d07b5dd389d2ad92e/textual) from Matthew Scott Gibson, [Inside the Logos Invariant T112](https://doi.org/10.5281/zenodo.25332606), v1.0 (2026). This comparison uses previously scored words. The repository's separate source verifier can rescore the Greek text.

Michael W. Holmes, ed., [The Greek New Testament, SBL Edition](https://github.com/Faithlife/SBLGNT), © 2010 Society of Biblical Literature and Logos Bible Software, CC BY 4.0. James K. Tauber, ed., [MorphGNT, SBLGNT Edition](https://github.com/morphgnt/sblgnt), supplied the segmentation. The original scores and derived numeric comparisons are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The Python code uses the repository's Apache-2.0 license.
