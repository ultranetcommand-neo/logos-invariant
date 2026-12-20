# The Shadow and the Source III

**Recovering the links behind a score**

Matthew Scott Gibson · Crimson University · Crimson Symphony Media LLC · Exploratory study · 19 December 2026

[Illustrated preprint](The_Shadow_and_the_Source_III.pdf) · [16 examples](witnesses.csv) · [Exact counts](results.json) · [Optimal questions](queries.txt) · [Study IV](../shadow-and-source-iv/)

The first four words of 1 Peter 2:3 score 2,701. Add John 1:1 and the total reaches 6,328 at 1 Peter 2:22. Start with the first word alone and add John 16:10 instead. The total is again 6,328. Both additions cover verses 4–21, including the cornerstone language in verses 6–7.

The [original placement model](../../methodology/analysis.md) records which verses lie inside eligible intervals. Delete the 2,701 chain alone and all 412 eligible sites remain. Every book's score distribution and the model's 87.43% posterior weight remain unchanged. **Which addition produced the match?** The score cannot answer that question. This study tests the link directly, then counts how many additional observations recover every qualifying link.

## Two ways to count a match

The [counted catalog](../../results/chains_counted.csv) uses the iota subscript. An opening is a nonempty proper verse prefix worth a triangular number of odd index at least five. Adding a separate whole verse must reach the triangular total of a later verse in the opening chapter. The added verse must differ from both endpoints. An interval excludes its endpoints.

| Opening in 1 Peter 2 | Prefix | Added verse | Added value | End | Creation marker at added verse |
|---|---:|---|---:|---|---|
| 2:3, first word | 15 | John 16:10 | 6,313 | 2:22 | No |
| 2:3, first four words | 2,701 | John 1:1 | 3,627 | 2:22 | Yes |
| 2:1, first 13 words | 4,950 | Matthew 24:25 | 1,378 | 2:22 | No |

The original cornerstone test accepts a marker inside **any** catalog interval. In 38 of 57 single-record deletions the full eligible set stays unchanged. The [eight possible deletions](deletions.txt) among the three rows above yield three distinct sets of eligible sites.

The coupled test requires a creation marker on the added verse and a cornerstone marker inside **that same record's interval**. The creation rule accepts κτίζω, κτίσις, κτίσμα, κτίστης or the pair λόγος and ἀρχή. The cornerstone rule accepts ἀκρογωνιαῖος or the pair λίθος and γωνία. The test considers every eligible prefix. Exactly one of the 57 records passes in the observed text. Removing the John 1:1 record leaves zero observed matches.

## What the rotations measure

Keep the numerical catalog fixed. Move all marker types together by one uniform circular offset per book or per chapter, independently across units. The 1 Peter 2:6–7 pair must remain adjacent in order within a chapter, without wrapping. Count offsets separately even when they produce identical labels. The table gives the chance that **at least one** record qualifies anywhere in the catalog. In the last column all offsets for John are zero.

| Rule and units | Observed matches | Attainable records | Any match | Any match with John fixed |
|---|---:|---:|---:|---:|
| Count iota, books | 1 | 25 of 57 | 0.383647% | 19.198146% |
| Count iota, chapters | 1 | 2 of 57 | 2.757067% | 79.421620% |
| Omit iota, books | 0 | 21 of 74 | 0.135475% | 0.133306% |
| Omit iota, chapters | 0 | 1 of 74 | 1.595745% | 1.595745% |

Under book rotations, both conditions are separately possible for 28 counted and 26 omitted records. Three counted and five omitted records require conflicting offsets in the same book. Excluding these leaves 25 and 21 respectively. With iota omitted, the original equality survives at 6,318 but that endpoint is no longer triangular. The probability of meeting or exceeding the observed count of zero is then one.

### Hold the original observations fixed

Each book contributes three yes-or-no flags. Does a creation marker complete 2,701 to a triangle? Does a cohesion marker land on a four-digit repeated number? Does a cornerstone marker land inside any eligible interval? Let K be the sum across all 27 books. The following rows are different conditioning choices for the counted book model.

| Information supplied | Any qualifying link | Specific 2,701 and John 1:1 link |
|---|---:|---:|
| None | 0.383647% | 0.021940% |
| K = 3 | 1.602174% | 0.270676% |
| John has a creation point | 3.033501% | 2.714286% |
| All 27 observed book scores | 13.336198% | 12.925170% |
| All 81 observed flags | 13.336198% | 12.925170% |
| John at its original offset | 19.198146% | 19.000000% |

For the observed vector, the 27 scores and 81 flags select the same offsets in every book. This equality need not hold for other vectors. Among the 6.565391 × 10⁵³ placements consistent with these flags, **86.6638% have no qualifying link**. That figure is the share of placements in this class. It measures neither the fraction of information lost nor the probability of a historical explanation.

Seven John offsets earn the creation point. Only one keeps the marker on John 1:1. In 1 Peter, 19 of 21 scoring offsets allow the target interval. Thus the target survives in (1/7)(19/21) = **19/147** of the class. The exact fraction for any link is 382,715,863 / 2,869,752,375.

## From one link to a complete list

Retaining the marked completion of T₁₁₂ in John and a marked interval with prefix T₇₃ in 1 Peter forces the target. On this class, equivalent questions ask whether the marked completion supplies an increment in the catalog and whether the cornerstone markers intersect intervals with at least two distinct starting verses. [The verifier](recovery.py) compares these sets of offsets directly. The two positive answers still leave **eight possible lists** and approximately 8.485879 × 10⁵² placements.

With the original 81 flags alone, four added verses remain possible. All their intervals end at 1 Peter 2:22. The table gives the first verse of the shifted pair. Either marker may intersect the interval.

| Start of pair in 1 Peter 2 | Positions | Possible added verses |
|---|---:|---|
| 1–2 | 2 | Matthew 24:25 |
| 3–17 | 15 | Matthew 24:25 and John 1:1 |
| 18–21 | 4 | Those two plus Luke 11:40 and 1 Timothy 2:12 |

Set the 1 Peter offset to +13. The pair occupies 2:19–20 and intersects every candidate interval. Four independent choices of increment-book offset now produce **all 16 subsets**. The [witness table](witnesses.csv) supplies an example and exact count for each list in John, Matthew, Luke, 1 Timothy order. Every witness is checked against all 57 records.

## Minimum questions for exact recovery

Assume the 81 flags and catalog are already known. Every answer is binary. The task is to recover the complete list for every permitted placement. A local question may inspect a single book's offset. An adaptive strategy can choose its next question after hearing previous answers.

| Allowed questions | Minimum worst case | Reason |
|---|---:|---|
| Any question about the full placement | 4 | Sixteen lists require four bits. Test the four links directly. |
| One book at a time, adaptive | 5 | With all links on, changing any one of five books can change the answer. |
| One book at a time, predetermined | 6 | Each increment book needs one question. Distinguishing the three 1 Peter classes requires two more. |

**Five-question strategy.** Ask whether the pair permits all four intervals. If yes, test each increment book. Otherwise test Matthew and John. Only a positive John answer makes the second 1 Peter question necessary. The costs 3, 4 and 5 occur in proportions 102:17:28.

**Minimum mean.** Each question costs one. Weight each allowed placement equally. The [search](queries.py) checks every informative binary partition of every local class at each remaining depth. For each split, it adds the current state's mass to the two optimal child costs. A state with a single answer costs zero. More answers than remaining leaves makes a state impossible.

| Local strategy | Mean questions | Worst case |
|---|---:|---:|
| Fixed checklist | 6 | 6 |
| Always ask both remaining tests outside the last group | 88/21 ≈ 4.190 | 5 |
| Check 1 Peter again before John | 86/21 ≈ 4.095 | 5 |
| Check John before returning to 1 Peter | **514/147 ≈ 3.497** | 5 |
| Optimize without a depth limit | **503/147 ≈ 3.422** | 6 |

For the last strategy, check Matthew and John first. If John is off, ask only whether 1 Peter permits all four. If John is on, ask first about the middle class. A positive answer settles the list. Otherwise distinguish the earliest and latest classes. Ask Luke and 1 Timothy only in the latest class. The sixth question occurs in 4/147 of cases.

**Why 48 combinations suffice.** Each of the four increment books has two classes and 1 Peter has three. Within a class, all offsets have the same effect for every setting of the other books. Given any protocol on raw offsets, independently sample one representative per local class from its conditional distribution. Run the protocol on those representatives. The expected cost over representative choices equals the original mean before removing constant questions. Some fixed choice therefore does at least as well without increasing maximum depth. Conversely a class-based protocol applies to all original offsets. Each informative local split reduces at least one domain size, allowing at most six splits along any path. This establishes the two minima for the stated local rules. The unrestricted worst-case bound of four does not lower-bound the mean.

## Reproduce

From the repository root, run the following offline with Python 3.11 or newer.

```sh
python -B research/shadow-and-source-iii/verify.py
```

- [Catalog](catalog.py) and [deletions](deletions.py) reproduce the projected test and its sensitivity.
- [Coupled solver](coupled.py) counts surviving sets of records. [Exact results](exact.json) include rational probabilities, count distributions and each record's probability in catalog order.
- [Independent cross-check](crosscheck.py) starts from the two published CSVs and conditions recursively on shared offsets. It tests [eight cases](crosscheck.txt) including removal of the target.
- [Conditional calculations](conditioning.py) recover [the joint results for K](conditioning.txt) and independently check the 21 admissible scoring positions.
- [Recovery](recovery.py) and [optimal decisions](queries.py) reproduce the [counts](results.json), all [16 witnesses](witnesses.csv) and [tree costs](queries.txt).

The linked predicate was developed after observing the 1 Peter relationship. The placement model separates marker labels from the words used to compute numerical values. The old K ≥ 3 tail and the new linked-event frequency overlap and cannot be multiplied as independent evidence. These tests describe the effect of retaining or dropping information under the chosen rotations. They give no probability of intentionality or coincidence.

## Sources and reuse

Matthew Scott Gibson, [input data and credits](../../datasets/README.md), [counted](../../results/chains_counted.csv) and [omitted](../../results/chains_omitted.csv) chains at [revision fc81c89](https://github.com/ultranetcommand-neo/logos-invariant/tree/fc81c89bf99f34d559e0f3d3b5f5b8465ab158e3). Numerical tables are under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The MorphGNT lemma data from James K. Tauber and MorphGNT retain [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). The Python code uses the repository's [Apache 2.0 license](../../LICENSE).
