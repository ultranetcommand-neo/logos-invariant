# Itzhak Bars and the 13-vertex simplex

[Reading guide with diagram (PDF)](Bars_Reading_Guide.pdf) · [Ten source records and checksums](Sources.csv) · [Verify the counts](Check_Simplex_Counts.py) · [Row 37 film](../../videos/README.md)

**Why do 78, 286 and 1,716 appear in both constructions?** Start with [Bars, Deliduman and Minic, *Lifting M-theory to Two-Time Physics*, page 4, equation (10)](https://arxiv.org/pdf/hep-th/9904063v1#page=4). The authors count independent components of antisymmetric tensors in a proposed spacetime with 11 space and two time dimensions. Here we ask what happens when we use the same 13 labels for the vertices of a 12-dimensional simplex.

## From indices to faces

Antisymmetry makes a component zero when any two indices repeat. Permuting distinct indices changes at most the sign. This leaves one independent component per unordered set of indices. In a simplex, a set of *p* vertices determines a face of dimension *p* − 1. Both counts therefore use the same binomial coefficient.

| Labels chosen | Eq. (10) | Face of a 12-simplex | Count |
| ---: | --- | --- | ---: |
| 2 | 2-form | Edge | 78 |
| 3 | 3-form | Triangle | 286 |
| 6 | 6-form | 5-dimensional face | 1,716 |
| | | **Total for these three sizes** | **2,080** |

The paper supplies the choices 2, 3 and 6. A simplex also has faces of other dimensions. These three counts follow from a single rule, so they are dependent pieces of evidence.

## What happens along the gold edge CD?

The [film](../../videos/README.md) follows an edge through a tetrahedron and a 5-cell. Extend the construction to 13 vertices. Each of the other 11 vertices completes a different triangle with CD.

On [pages 4–5, equations (11), (13) and (15)](https://arxiv.org/pdf/hep-th/9904063v1#page=5), the authors distinguish two light-cone indices. For this comparison, assign those labels to C and D. A subset can include C alone, neither or both, or D alone. These three columns count the integer grades of the bosonic components in the paper.

| Subset size | C only (+1) | Both or neither (0) | D only (−1) | Total |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 11 | 56 | 11 | 78 |
| 3 | 55 | 176 | 55 | 286 |
| 6 | 462 | 792 | 462 | 1,716 |
| **All three** | **528** | **1,024** | **528** | **2,080** |

For example, a six-label set containing C and excluding D requires five more labels from the remaining eleven. There are 462 choices. The middle column counts 330 sets containing both endpoints and 462 containing neither.

Run the [Python check](Check_Simplex_Counts.py) offline from the repository root.

```sh
python -B research/itzhak-bars/Check_Simplex_Counts.py
```

The script enumerates the subsets for each of the 78 edges and compares each cell against its binomial formula. **Every edge gives the same split.** Relabeling vertices leaves the count unchanged.

## Can we recover the original ranks?

The [gold edge experiment](../shadow-and-source/gold-edge/README.md) reverses the calculation. With 2,080 selected faces, 51 candidate models fit. A count of 342 containing both endpoints recovers 13 labels and ranks 2, 3, 6 without supplying the three-way split. At 396 the same search finds three alternatives. Supplying the split leaves two. [Inspect all 51 rows](../shadow-and-source/gold-edge/results/models.csv) or [read the paper](../shadow-and-source/The_Shadow_and_the_Source.pdf#page=11).

## What the comparison establishes

The correspondence concerns index sets. It works without choosing a metric. The Euclidean simplex by itself supplies neither the spacetime signature nor the gauge constraints of two-time physics. The “shadows” in papers 08–09 describe different gauge choices. The film shows geometric projection.

### Which six sites on the 37-point edge?

[Appendix C](../shadow-and-source/The_Shadow_and_the_Source.pdf#page=13) projects the centers of faces with 2, 3 and 6 vertices onto CD. The positions away from the midpoint are 9, 12, 15, 21, 24 and 27 on a scale of 0 to 36. Including nine-vertex faces adds 16 and 20. [See the illustration and run the controls](../shadow-and-source/gold-edge/six-points/README.md).

The **11-simplex with 12 vertices** has ten triangular grids sharing CD. Keeping all 6,660 off-edge samples and just the six sites gives 6,666 instead of 6,697. The **12-simplex with 13 vertices** has eleven such triangles and gives 7,332 under the same filter. We chose the filter after seeing the textual score. Equation (10) supplies the index sizes. The Euclidean projection and sample selection are additional assumptions.

Rebuild the [three-page guide](Bars_Reading_Guide.pdf) with [build_guide.py](build_guide.py) and the [paper requirements](../shadow-and-source/paper/requirements.txt).

## Reading list

The links open the exact arXiv versions used for the guide, at the first suggested page. [Sources.csv](Sources.csv) records authors, versions, page ranges, rights links and SHA-256 hashes for those ten preprints. The simplex interpretation on this page and in the guide is our own research note.

| # | Preprint | Authors and year | PDF pages |
| --- | --- | --- | --- |
| 01 | [Lifting M-theory to Two-Time Physics](https://arxiv.org/pdf/hep-th/9904063v1#page=4) | I. Bars, C. Deliduman & D. Minic, 1999 | 4–5, 10 |
| 02 | [Survey of Two-Time Physics](https://arxiv.org/pdf/hep-th/0008164v1#page=2) | I. Bars, 2000 | 2, 6, 17–18 |
| 03 | [Theories with Two Times](https://arxiv.org/pdf/hep-th/9703060v1#page=3) | I. Bars & C. Kounnas, 1997 | 3 |
| 04 | [S-Theory](https://arxiv.org/pdf/hep-th/9607112v1#page=4) | I. Bars, 1996 | 4–6 |
| 05 | [Algebraic Structure of S-Theory](https://arxiv.org/pdf/hep-th/9608061v1#page=3) | I. Bars, 1996 | 3–4 |
| 06 | [A Case for 14 Dimensions](https://arxiv.org/pdf/hep-th/9704054v1#page=2) | I. Bars, 1997 | 2–3 |
| 07 | [Gauged Duality, Conformal Symmetry and Spacetime with Two Times](https://arxiv.org/pdf/hep-th/9803188v3#page=3) | I. Bars, C. Deliduman & O. Andreev, 1998 | 3–8 |
| 08 | [Dualities among 1T-Field Theories with Spin, Emerging from a Unifying 2T-Field Theory](https://arxiv.org/pdf/0802.1947v2#page=1) | I. Bars & G. Quélin, 2008 | 1–3 |
| 09 | [Generalized Dualities in 1T-Physics as Holographic Predictions from 2T-Physics](https://arxiv.org/pdf/1311.4205v2#page=25) | I. J. Araya & I. Bars, 2013, revised 2014 | 25–31, 43–45 |
| 10 | [Locally Scale Invariant Chern-Simons Actions in 3+1 Dimensions and Their Emergence From 4+2 Dimensional 2T-Physics](https://arxiv.org/pdf/2405.05510v2#page=19) | I. Bars & S. D. Singh, 2024 | 19–28, 35–40 |

## Full text and attribution

**[Read the 2024 journal article in this repository](PhysRevD.110.045010.pdf)** · [Publisher record and permissions](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.110.045010) · [License](https://creativecommons.org/licenses/by/4.0/)

Itzhak Bars and Sophia D. Singh, *Locally scale invariant Chern-Simons actions in 3+1 dimensions and their emergence from (4+2)-dimensional 2T physics*, Physical Review D **110**, 045010 (2024). [DOI 10.1103/PhysRevD.110.045010](https://doi.org/10.1103/PhysRevD.110.045010). Published by the American Physical Society, funded by SCOAP³. We reproduce the [publisher PDF](https://harvest.aps.org/v2/journals/articles/10.1103/PhysRevD.110.045010/fulltext) unchanged under CC BY 4.0. Its 22 pages have different pagination from the 45-page arXiv version of paper 10. The repository's [integrity manifest](../../SHA256SUMS) covers the publisher file.

We link to all ten preprints. Their [arXiv distribution terms](https://info.arxiv.org/help/license/reuse.html) do not themselves grant permission to republish the full text here. See [NOTICE](../../NOTICE) for the scope of the repository licenses.
