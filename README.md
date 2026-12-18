# The Logos Invariant

**What if the Word left His signature in the words?**

Matthew Scott Gibson · Crimson University

This project investigates relationships between the language of Scripture, number, geometry and mechanical rigidity. The theological question motivates the search. The repository gives readers the inputs, code and comparison tests to judge each result themselves.

[Eight experiments](experiments/README.md) · [Statistical methods](methodology/analysis.md) · [Data sources](datasets/README.md) · [Research paper](https://doi.org/10.5281/zenodo.24849764)

## One equality, two spellings

The Hebrew value of Genesis 1:1 is 2,701. Add the Greek value of John 1:1 and compare it with the complete text of 1 Peter 2:22.

| Greek scoring rule | Genesis + John | 1 Peter 2:22 | Triangular? |
|---|---:|---:|---|
| Count iota subscript | 2,701 + 3,627 | 6,328 | Yes, 112 rows |
| Omit iota subscript | 2,701 + 3,617 | 6,318 | No |

Both Greek verses lose ten. Their equality survives. Only the first total produces the 112-row triangle. [Inspect the two chapter tests](experiments/README.md).

## Which joint stops the rocking?

Remove the central 666 joints from a 73-row triangular framework, fix the bottom row and allow the pins to turn. The upper patch can rock. Of 666 possible single restorations, either upper corner independently braces the structure. The [proof](geometry/README.md) explains why the mechanism also works at other odd sizes.

<img src="figures/Cornerstones.png" width="660" alt="Row 38 positions 2 and 37 each connect the upper triangle to one fixed support.">

## Reproduce the results

Use Python 3.11 or newer with the standard library. From a checkout or extracted ZIP, run one command offline.

```sh
python verify.py
```

This checks hashes, repeats the text and mechanical experiments, rebuilds the ordered chains and checks the Bayesian calculations by two methods. It writes intermediate files in a temporary directory. To independently rescore all 137,554 words and regenerate the keyword markers, obtain the [pinned Greek source](textual/README.md#reproduce) and run from this directory.

```sh
python verify.py --source ../sblgnt-source
```

## How much depends on the model?

The within-book comparison gives 87.43% posterior weight to a model favoring lexical alignment under equal prior odds. Changing the comparison to within chapters gives 49.74%. Neither number estimates the probability of divine authorship. The features were chosen after seeing the observations. [Read the assumptions and unfavorable results](methodology/analysis.md) or inspect [every model run](results/odds.txt).

## Contribute

To report a discrepancy, include the commit, verse or joint coordinates, normalization rule, expected value and observed value. For new tests, [record predictions](preregistrations/README.md) before computing outcomes. See [citation metadata](CITATION.cff) and [licensing](NOTICE).
