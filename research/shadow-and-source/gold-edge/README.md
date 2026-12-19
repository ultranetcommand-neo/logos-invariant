# The gold edge challenge

**Which simplex produced the counts?** Give a person or an AI system the [challenge without answers](CHALLENGE.md) first. The [paper](../The_Shadow_and_the_Source.pdf#page=11) covers the experiments on pages 11–12. [Download the 51-row table](results/models.csv) to inspect every candidate.

Matthew Scott Gibson · Crimson University · The Shadow and the Source · Appendix B · 19 December 2026

A model selects whole layers of a simplex. On n vertices, choose a set R of sizes from 1 through n − 1. For each r in R include all r-element subsets exactly once. The face dimension is r − 1. Selecting triangles does not require selecting edges. Each distinct pair (n, R) counts once. Every edge is equivalent by symmetry.

**Next experiment.** [Six points on the gold edge](six-points/README.md) compares projected face centers across the same 51 candidates. The command below runs both appendices.

## Reproduce in one command

Run from the root of [logos-invariant](../../../README.md) with Python 3.11+ using the standard library.

```sh
python -B research/shadow-and-source/gold-edge/verify.py
```

The verifier runs all three original programs, checks their saved output and compares every model with a separate enumeration. It tests a unique response, ambiguity, conflicting readings and all 13 erasures. The repository's main verification command also runs this check.

## The five trials

Fix endpoints C and D. B counts all selected faces containing both. The optional split records C alone, both or neither, then D alone. Each trial starts with 2,080 selected faces.

| Trial | B | Split | Models | Answer |
|---|---:|---|---:|---|
| A | withheld | withheld | 51 | Ambiguous |
| B | 342 | withheld | 1 | 13 vertices, sizes 2, 3, 6 |
| C | 396 | withheld | 3 | Ambiguous |
| D | 396 | 528, 1,024, 528 | 2 | Ambiguous until the original edge is checked |
| E | 343 | withheld | 0 | Inconsistent |

For a custom reading, run the following from this folder. The [solver](solve.py) returns JSON and lists every compatible model. It computes the observations directly from the subsets. It never reads an answer file.

```sh
python -B solve.py
python -B solve.py --both 342
python -B solve.py --both 396
python -B solve.py --both 396 --split 528 1024 528
python -B solve.py --both 343
python -B solve.py --both 396 --split 528 1024 528 --edge-selected yes
python -B solve.py --both 396 --split 528 1024 528 --edge-selected no
```

## Why the search is exhaustive

A complete layer has at least n faces. Thus n runs from 2 through 2,080. At n ≥ 66, even the size-two layer is too large and only sizes 1 and n − 1 fit individually. For each n, retain every combination of layers whose costs sum to 2,080. Complementary sizes count separately.

| Vertices | 12 | 13 | 64 | 65 | 1,040 | 2,080 |
|---|---:|---:|---:|---:|---:|---:|
| Models | 24 | 18 | 4 | 2 | 1 | 2 |

For a layer of size r the total cost is C(n,r). Fix both endpoints and choose r − 2 others from n − 2. This gives C(n − 2,r − 2) contributions to B. Requiring only C gives C(n − 2,r − 1), as does requiring only D. Requiring neither gives C(n − 2,r). Treat invalid binomial coefficients as zero.

### Trial B recovers a withheld observation

The [earlier comparison with Bars, Deliduman and Minic](../../itzhak-bars/README.md) starts from equation (10) on [page 4 of the 1999 paper](https://arxiv.org/pdf/hep-th/9904063#page=4). The authors use antisymmetric tensors with 2, 3 and 6 indices in 13 dimensions. We used their index sets to construct a known example. The edge reading of 342 is our derived input.

| Layer | Selected | C only | Both | Neither | D only |
|---|---:|---:|---:|---:|---:|
| 2 | 78 | 11 | 1 | 55 | 11 |
| 3 | 286 | 55 | 11 | 165 | 55 |
| 6 | 1,716 | 462 | 330 | 462 | 462 |
| **Total** | **2,080** | **528** | **342** | **682** | **528** |

Supplying only the total and B = 342 recovers this model. Merging both and neither gives 1,024, so the split (528, 1,024, 528) follows from the reconstructed model. Across the 51 models, the closest competing value of B is 386, a gap of 44. This is a gap between exact counts in this family.

The original staged test first supplied the split. That left 16 models, only one of which had fewer than one sixth of all faces containing both endpoints. The threshold was chosen retrospectively and relies on that split. The later 342 test removes the split entirely.

### Trials C and D expose the ambiguity

| Vertices | Sizes R | C only | Both | Neither | D only | Fits D? |
|---:|---|---:|---:|---:|---:|---|
| 12 | 2, 3, 4, 5, 8, 11 | 506 | 396 | 672 | 506 | No |
| 12 | 2, 3, 5, 6, 10, 11 | 528 | 396 | 628 | 528 | Yes |
| 13 | 3, 6, 11 | 528 | 396 | 628 | 528 | Yes |

Both survivors also contain 166 selected faces through any fixed triple. Hide any one label in the 13-vertex family. A layer of size r splits into a complete layer of size r and a complete layer of size r − 1 on 12 vertices. Sizes 3, 6, 11 therefore yield the disjoint pairs (2, 3), (5, 6), (10, 11). All 2,080 resulting subsets are distinct. After relabelling, the entire collection equals the 12-vertex family. Two implementations check all 13 deletions. This operation erases label membership from sets. The lattice cameras elsewhere in the study operate on coordinates.

**Was the face {C,D} itself selected in the original source?** A yes identifies the 12-vertex model. A no identifies the 13-vertex model. Both give the same observed collection, so zero additional bits cannot always succeed. One truthful bit from the original source suffices for this pair. With only the erased collection, a solver should report ambiguity.

## Data and checks

| Program | Output | Role |
|---|---|---|
| [Recover_the_Gold_Edge.py](Recover_the_Gold_Edge.py) | [recovery.txt](results/recovery.txt) | Enumerate eligible layer combinations, check the total by generating-function coefficients and test the split first. |
| [Gold_Edge_51_to_1.py](Gold_Edge_51_to_1.py) | [all_models.txt](results/all_models.txt) | Use the total and B alone, then recover the withheld split. Run with `--all` to print every model. |
| [Gold_Edge_342_vs_396.py](Gold_Edge_342_vs_396.py) | [control.txt](results/control.txt) | Compare the two counts, test label erasures with multiplicities and check the source question. |
| [independent.py](independent.py) | [models.csv](results/models.csv) | Search complementary layers by Pascal recurrence, double-count incidences and verify erasure with bit masks. |
| [verify.py](verify.py) | Console | Regenerate and compare the outputs, model sets and all four endpoint counts. |

The CSV uses space-separated ranks. `neutral` sums `both` and `neither`. `triangle` counts selected faces containing a fixed triple. `edge_selected` records membership of the two-label face itself. Of 30 distinct values of B, 16 occur once, eight twice, five three times and one four times. Unique recovery depends on the observation.

## Origin and limits

The project grew from Matthew Gibson's gold-edge film and the [simplex reading guide](../../itzhak-bars/README.md). During the public discussion, Grok suggested that the total and 342 alone would suffice. The second program tests that suggestion. ChatGPT assisted with analysis, the control, verification code and writing. The programs and tables let readers check each claim offline.

The 342 case reconstructs a known target and 396 was chosen after enumeration. These are retrospective checks within a specific model family. Partial layers, multiplicities or additional kinds of faces change the inverse problem. The calculations establish no spacetime metric or physical dynamics. The challenge provides examples for testing agent behavior. No deployed agent network was evaluated.
