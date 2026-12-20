# The cost of reconstruction

Reconstruction debt is downstream work incurred when a representation omits information needed to determine the intended target. It can be avoidable, irreducible under the available sensors, or cheaper than keeping everything. The term describes a cost accounting choice, not a new thermodynamic law.

## Exact ledger on the Study III observed fiber

All allowed book offsets are equally weighted conditional on the specified 81 flags. There are 16 output lists and 48 local class tuples; the empty answer has probability 2487036512/2869752375. The conditional entropy of the list (rounded) is 0.604437558 bits. The exact masses, not fitted distributions, determine query costs.

| Architecture | Mean downstream cost | Worst-case binary queries |
|---|---:|---:|
| Store authenticated full answer as four mask bits | 0 queries | 0 |
| Batched optimal coding limit | 0.604437558 bits/trial | not a one-shot bound |
| Unrestricted Huffman decision tree | 37951657/33240375 ≈ 1.141733720 queries | 15 |
| Unrestricted with depth cap 4 | 4 queries | 4 |
| Unrestricted with depth cap 5 | 96758785/68874057 ≈ 1.405 queries | 5 |
| Unrestricted with depth cap 6 | 9889313654/8609257125 ≈ 1.149 queries | 6 |
| Optimal one-book adaptive, cap 5 | 514/147 ≈ 3.496599 queries | 5 |
| Optimal one-book adaptive, cap 6 | 503/147 ≈ 3.421769 queries | 6 |
| Predetermined one-book checklist | 6 queries | 6 |
| Same 81 flags only, no distinguishing measurements | impossible | infinite |

The unconstrained Huffman mean is approximately 1.89 times entropy, and the local depth-5 mean is approximately 3.06 times the unconstrained Huffman mean. This latter comparison has different depth constraints. At equal caps, the locality increase is about 2.49× at depth 5 and 2.98× at depth 6. The static checklist costs about 5.26× the unconstrained mean and about 1.76× the optimal local depth-6 mean. These are query ratios on one synthetic placement distribution. They cannot be read as token, CPU, energy or human workload ratios.

The proposed four-question Huffman maximum was incorrect: 16 outputs and a cap of four require a full balanced binary tree. The actual unrestricted optimal code has a 15-question longest branch. The depth-limited solver independently computes the mean for caps 4, 5 and 6 by ordering masses from largest to smallest and assigning shallower leaves to heavier masses. It enumerates the number of leaves allocated at each depth, subject to the full-tree slot recurrence. The unrestricted Huffman merge costs are exact integers.

## Which placements account for the lower local mean?

At the same placement, the depth-six policy saves a question when John is positive and the Peter pair begins in the middle zone (15/147). It requires one extra question on a positive John reading in the late zone (4/147). All other placements have the same cost. The mean falls by 11/147. The Study V verifier checks these changes by weight against both Study III policies, including the exact answer on every local tuple.

## Upstream information and downstream work

Four bits suffice for the full 16-list answer in this fiber, one for the particular link. The receiver may need authentication and source bindings, whose costs are not included in those widths. A fixed-width verse reference across 7,927 possible verses needs at least 13 bits (before further metadata). In the Greek 15-row panel the extra singular flag is one bit, conditioned on a shared codebook and existing English evidence. In the two-setting BWV 324 example one binary observation separates the pair; full voicing identifiers in a larger population need more information. In the five gold-edge candidates one count separates the 12D candidate from the other four, while exact identity requires three arbitrary binary queries in the worst case. The full diagonal cube support admits 937,852,533,135 states, requiring 40 bits for indexing, but connectedness in the particular four-view fiber requires only one voxel observation.

Preserving Q at creation can avoid subsequent reconstruction of Q if the stored fact is trustworthy, fresh and sufficient. It may cost time and storage originally, and corroboration may still be required. An absent separating sensor creates permanent task-relative ambiguity until the allowed information changes. Re-reading an identical summary cannot add information. Complementary observations can recover a target, and a query may take more work than one bit of input or output. A physical implementation can retain a source or environment that records the missing data, so logical non-injectivity alone implies no particular heat dissipation.

## Engineering ledger and next experiment

Track storage bits/bytes, admissible-state counts, necessary query depth, expected query count, and actual measurement costs separately. The new exact comparisons in this study are derived from saved data. Agent tokens, compute time, energy, false-approval rates and human cognitive workload require the controlled protocol in CRIMSON_OS_SPEC.md. A repeated-verification workload could amplify upstream savings, but storage, indexing, transport, trust and upkeep must be charged in a fair comparison.
