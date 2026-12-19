# Six points on the gold edge

Matthew Scott Gibson · Crimson University · *The Shadow and the Source* v1.2 · Appendix C · 19 December 2026

[Read pages 13–15](../../The_Shadow_and_the_Source.pdf#page=13) · [Open the offline lab](Gold_Edge_Lab.html) · [Download the full experiment](https://github.com/ultranetcommand-neo/logos-invariant/raw/main/research/Gold_Edge_Six_Points.zip) · [Inspect the count tables](results/)

**Why these six?** Choose all faces of a regular simplex with 2, 3 or 6 vertices. Drop the center of each face perpendicularly onto edge CD. On a scale from 0 to 36 the off-center hits are **9, 12, 15, 21, 24 and 27**. The midpoint also receives hits. It cannot tell you which endpoint a face favors.

![Six marked positions on CD form three pairs around the midpoint. Nine-vertex faces add positions 16 and 20.](Six_Points.svg)

Download [Gold_Edge_Lab.html](Gold_Edge_Lab.html) and open the file locally. Switch between 12 and 13 vertices. The positions stay fixed while the counts change. Then select all sizes to see the fourth pair. If you label the first site 1, the six positions read **10, 13, 16, 22, 25 and 28**.

## Derivation

Write k for the number of vertices in a face, so its dimension is k − 1. Let c and d be 1 or 0 according to whether the face contains C and D. Orthogonal projection maps C to 0 and D to 36. Each remaining vertex is equidistant from the two endpoints and projects to 18. A projection onto a line preserves averages, so the center lands at

$$
x=\frac{36d+18(k-c-d)}{k}=18+\frac{18(d-c)}{k}.
$$

With both or neither endpoint, the answer is 18. With exactly one, the center moves by 18/k toward that endpoint. Reflection swaps the two positions. There is no rounding.

| Vertices per face | C only | D only | Hits per side in 11D | Hits per side in 12D |
|---:|---:|---:|---:|---:|
| 2 | 9 | 27 | 10 | 11 |
| 3 | 12 | 24 | 45 | 55 |
| 6 | 15 | 21 | 252 | 462 |

For n vertices there are C(n − 2, k − 1) choices on each side. At the midpoint, C(n − 2, k) faces contain neither endpoint and C(n − 2, k − 2) contain both. In 11D the totals left, center and right are 307, 596, 307. In 12D they are 528, 1,024, 528. Testing all 66 and 78 edges respectively checks the implementation. The symmetry of a regular simplex makes these trials dependent.

## How much can the six positions tell us?

[Appendix B](../README.md) lists every choice of complete nonempty proper face layers totaling 2,080 faces. Here we ask a different question of the same 51 candidates. We discard endpoints, the midpoint and locations between grid sites when comparing positions. We keep those counts in the [model table](results/models.csv) so readers can test other rules.

| Cumulative observations | Candidates left |
|---|---:|
| 2,080 faces | 51 |
| Six distinct off-center interior grid sites | 10 |
| Exactly the six positions in the diagram | 5 |
| Eleven hits at position 9 | **1** |

A hit at 9 forces k = 2. An edge from C to any vertex other than D contributes one such hit, so n − 2 = 11 and n = 13. Hits at 12 and 15 force k = 3 and 6. Their three complete layers use up the entire budget of 78 + 286 + 1,716 = 2,080 faces. The four alternatives all have 12 vertices and ten hits at 9. The midpoint count of 1,024 alone cannot separate the five. This is a reconstruction within a fixed model family. The 11D example in the first table uses just 1,210 faces and belongs to a different total.

## What changes the answer?

- **Layer choice.** [Bars, Deliduman and Minic (1999), equation (10)](https://arxiv.org/pdf/hep-th/9904063#page=4) supplies the tensor sizes used in the comparison. The projection and filter are this study's construction. Limiting k to 2 through half the vertex count also gives six off-center sites in both examples, since the only divisors of 18 in that interval are 2, 3 and 6. The extra layers change the counts. Including all sizes 2 through n − 1 admits k = 9, giving **16 and 20** too.
- **Grid choice.** For m intervals the pairs lie at m(k ± 1)/(2k). The k = 6 location 5m/12 requires 12 to divide m. That condition suffices for the other five as well. The six positions disappear at 35 and 37 intervals and double their coordinates at 72. The verifier also checks every m from 1 through 144.
- **Point count.** In 11D ten triangles share CD. Each contributes 703 − 37 = 666 unique off-edge samples. The entire union holds 6,697 points. Retaining every off-edge point and only these six on CD gives **6,660 + 6 = 6,666**. This choice removes 31 edge sites including the midpoint. Retaining the fourth pair gives 6,668. In 12D there are eleven triangles and the six-site rule yields 7,332. The face centers choose existing edge samples. They add no new samples.
- **Textual comparison.** The project already knew the [Colossians 1:17 score](../../../../textual/README.md) of 6,666 with iota subscript counted, or 6,656 with it omitted. The filter was proposed afterwards. The arithmetic supplies no probability of intent or inference about physical dynamics.

## Reproduce

From this folder, run with Python 3.11 or later and the standard library.

```sh
python -B ../verify.py
```

That command also regenerates the original 51 candidates in memory. For Appendix C alone, run `python -B verify.py`. The calculation uses the adjacent [Appendix B table](../results/models.csv). Retain the folder structure when copying the study. To check just the geometry, [verify_gold_edge.py](verify_gold_edge.py) runs as a single file.

| File | What it checks |
|---|---|
| [verify_gold_edge.py](verify_gold_edge.py) · [output](results/verification.txt) | Enumerate subsets as indicators in Euclidean coordinates. Project onto every edge by integer division. |
| [projection.py](projection.py) · [edges](results/edges.csv) · [layers](results/layers.csv) | Independently compute binomial multiplicities at exact rational positions and compare all integer hits. |
| [Controls](results/controls.csv) · [summary](results/summary.json) | Compare 24 grid and layer settings. Enumerate the unions of triangular grids in barycentric coordinates. |
| [verify.py](verify.py) · [models](results/models.csv) | Recount every candidate by averaging individual vertex coordinates over its faces or subtracting the omitted vertices. |
| [illustrate.py](illustrate.py) · [graphic](Six_Points.svg) | Generate the labeled diagram from the layer and control tables. |

The default commands only compare saved outputs. To regenerate the files in a working copy, run `python -B projection.py --write` followed by `python -B illustrate.py --write`. The [study instructions](../../README.md) cover the PDF source, checksums and earlier experiments.
