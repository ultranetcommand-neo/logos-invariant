# Can five readings reveal their order?

**The Logos Invariant · Crimson University · 19 December 2026**

Swap the second and third readings in the first human profile of Logvinovich and Perez's [Human Mitochondrial Torus Atlas, Part III](https://github.com/Dr-Logvinovich/mito-torus-atlas-part2/blob/9f65031e46c745f37e2bd6402be8ec4cd384f358/mito-torus-atlas-part3_v219_final.tex). Both orders close. Both put the largest internal change at 4 → 5 with the same sign and size. Both return along 5 → 1. **Those observations cannot tell the two orders apart.** The first step can.

![Two orders with the same closure, peak and return in H01](two-orders.svg)

[All six orders in H01](data/first_profile.csv) · [Inputs](data/profiles.csv) · [All 672 comparisons](data/orders.csv) · [Design and timing](DESIGN.md)

## What does closure tell us?

We used the H20 aggregate results from v2.1.9. There are 21 human contrasts from nine cohorts and seven rodent contrasts from three cohorts. These are 28 mathematical examples. Several share a cohort. A through E denote layers 1 through 5 in the tables. Rotating an order leaves the cycle unchanged. Traversing it backwards counts as a different direction.

A jump is the next reading minus the current reading. On a closed path each reading enters once with each sign. This gives exact closure for **all 24** directed circular orders on five distinct readings. Fixing E → A leaves six ways to order the middle three. Even granting D → E as well leaves **ABCDE** and **ACBDE**.

| H01 · GSE113957 | First step | Largest internal jump | Return | Sum |
|---|---:|---:|---:|---:|
| 1 → 2 → 3 → 4 → 5 → 1 | −0.117972 | −0.130922 | +0.239011 | 0 |
| 1 → 3 → 2 → 4 → 5 → 1 | −0.050394 | −0.130922 | +0.239011 | 0 |

The table rounds for display. The sum uses exact differences of the supplied decimal readings. We allow an absolute tolerance of 10⁻¹² when matching the separately stored edge outputs.

## Would the Fiedler value resolve this tie?

A proposed explanation in discussion invoked a Floor 4 spectral lock. No formula for that phrase accompanied the proposal. We tested one concrete interpretation, a uniquely largest internal jump by magnitude at 4 → 5, including the sign and both endpoints. H01 is a counterexample to uniqueness under that interpretation. This question about recovery is ours. We do not attribute the proposed uniqueness claim to the atlas authors.

The [atlas defines its Fiedler value](https://github.com/Dr-Logvinovich/mito-torus-atlas-part2/blob/9f65031e46c745f37e2bd6402be8ec4cd384f358/mito-torus-atlas-part3_v219_final.tex#L144-L156) on a normalized, correlation-weighted network of **16 organelles**. H01 reports 0.6054 and 0.0202 for its two comparison groups. Relisting the five readings leaves that network fixed. We transcribed the reported values where available (18 human and five rodent contrasts). We did not recompute the 16-node matrices.

As a separate control, we symmetrized each unweighted five-cycle. All 24 have the same combinatorial Laplacian characteristic polynomial, t(t² − 5t + 5)². Its second eigenvalue is (5 − √5)/2 with multiplicity two. Normalizing this degree-two graph halves that value. A permutation of a fixed graph also preserves its spectrum.

**Open question.** What independently specified operator assigns each of the six candidate orders its own score, and what scores does it give the two H01 paths above? The operator must say which observations stay fixed and how a new candidate changes the calculation.

## Which information actually recovers the order?

We kept all five node readings and hid the identities of the measured edges. The signed peak is the signed value of the largest internal change by magnitude. The last two rows use the entire loop, including the return.

| Given to the decoder in addition to the readings | Unique human | Unique rodent | Unique overall |
|---|---:|---:|---:|
| Fixed return and closure | 0/21 | 0/7 | 0/28 |
| Fixed return and unsigned internal peak | 10/21 | 1/7 | 11/28 |
| Fixed return and signed internal peak | 11/21 | 1/7 | 12/28 |
| Fixed return and four unordered signed internal jumps | 21/21 | 7/7 | 28/28 |
| Five unordered jump lengths, return hidden | 0/21 | 0/7 | 0/28 |
| Same lengths plus the sign of the longest jump, return hidden | 21/21 | 7/7 | 28/28 |

The signed internal peak leaves two candidates in the remaining 16 cases. If we require a common ordering across all profiles in a panel, intersecting those peak matches recovers ABCDE in each panel. This uses multiple summaries computed from the same assumed ordering. [Per-profile counts](data/profile_counts.csv) and [panel totals](data/summary.json) show both tests.

### Why one bit works here

For each profile, all ten pairwise distances between the five readings are different. The smallest separation between two distances across these within-profile tests exceeds 0.0002204. Each supplied length therefore identifies one undirected edge. The five lengths recover a ring with exactly two possible directions. Reversing it flips the sign of the longest jump. **One bit is necessary and sufficient to choose between those directions given these readings and lengths.**

The [anonymous decoder](decode.py) gets sorted readings, sorted lengths and one Boolean. It recovered **672 of 672** choices when we generated the observations from every possible order in each of the 28 profiles. This control shows that the decoder can recover whichever order produced the observations. It provides no independent evidence that any one order describes physical organization.

- Rounding only the lengths and keeping the original bit and readings gave unique recovery in **26/28** published orders at two decimals and **8/28** at one decimal. [Precision tests](data/direction.csv)
- Repeated distances can defeat even signed data. The two cycles (0,1,2,4,3) and (0,2,3,4,1) both have the signed jump multiset {−3,−1,1,1,2} including their returns.

### Can the readings alone favor an order?

With the return specified, we tried an exploratory smoothness criterion using only the readings. Divide each internal step by the profile range, square, sum and average across profiles. Lower scores indicate smaller changes between neighbors. The common return adds the same amount to all six scores.

The atlas order ranked first in the human panel (0.887084 versus 0.924255 for ACBDE) and remained first in eight of nine runs omitting one cohort. Omitting GSE97084 changed the winner. In the rodent panel ACDBE won and the atlas order ranked third. Leaving out range scaling favored ACBDE in both panels. The ranking depends on the criterion and the panel. [All sensitivity checks](data/smoothness.csv)

## Reproduce offline

Extract the study ZIP or open this directory in the repository. With Python 3.11 or later and the standard library, run

```sh
python -B verify.py
```

The verifier checks file hashes, recomputes the tables with rational arithmetic and runs a separate decimal decoder. To check the source extraction too, save the [pinned H20 JSON](https://github.com/Dr-Logvinovich/mito-torus-atlas-part2/blob/9f65031e46c745f37e2bd6402be8ec4cd384f358/results_human_mito_aging_h20/human_mito_atlas_h20_aging_results.json) locally and run

```sh
python -B extract.py /path/to/human_mito_atlas_h20_aging_results.json
```

The extractor checks the pinned SHA-256 digest and compares the extracted bytes with the included CSV. H01–H21 and R01–R07 preserve the source order within each panel. Blank network fields denote unavailable outputs. To regenerate the tables and diagram, run `python audit.py --write`, `python decode.py --write` and `python figure.py` in that order.

**Source and scope.** Victor Logvinovich and Jean-Claude Perez, *The Human Mitochondrial Torus Atlas — Part III*, H20, [commit 9f65031](https://github.com/Dr-Logvinovich/mito-torus-atlas-part2/tree/9f65031e46c745f37e2bd6402be8ec4cd384f358). [Upstream MIT notice](UPSTREAM-LICENSE.txt). This study checks what can be inferred from the published numerical summaries. It makes no biological or clinical inference.
