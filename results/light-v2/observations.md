# What the two LIGHT predictions have in common

**Exploratory follow-up · 18 December 2026**

[First evaluation](README.md) · [Frozen rules](../../preregistrations/2026-12-18-light-v2/protocol.md) · [Original report](https://github.com/ultranetcommand-neo/logos-invariant/blob/2057fbcfe97ae3cee4939c85e0bb1971409eb055/results/light-v2/light-v2-result.json)

**Both predictions failed.** The connection between them is visible in the spelling. The first LIGHT in “Let there be light” is אור, worth 207. All 15 other eligible spellings contain those same three letters together, in the same order, exactly once. Each score therefore starts at 207 and increases by the value of the remaining letters.

## Why 24 matters

The registered rule accepts odd-index triangular numbers with at least five rows. The three consecutive eligible values around the observed scores are

$$H(10)=190,\qquad H(11)=231,\qquad H(12)=276.$$

P1 tested the word in Genesis 1:3 by itself. Its score of 207 falls between 190 and 231. The P2 spellings range from 209 to 257, so **231 is the only eligible total in their observed range**. To hit it, the remaining letters had to contribute exactly $231-207=24$.

| Added value | Total | Normalized spellings | Occurrences |
|---:|---:|---|---:|
| +2 | 209 | באור | 5 |
| +5 | 212 | האור | 4 |
| +6 | 213 | אורו, ואור | 9 |
| +11 | 218 | אורהו, והאור | 2 |
| +12 | 219 | ואורו | 1 |
| +20 | 227 | אורכ, כאור | 7 |
| **+24** | **231** | **No observed spelling** | **0** |
| +26 | 233 | וכאור | 1 |
| +30 | 237 | לאור | 19 |
| +36 | 243 | לאורו | 1 |
| +40 | 247 | אורמ, מאור | 4 |
| +50 | 257 | לאורכ | 1 |

The table groups the [54 occurrences](light-positions.csv) by score. The scorer folds final letters into their ordinary forms. The highlighted row marks the arithmetic gap. It adds no observation. The value 24 follows from the observed range and the original rule. It was never a separate prediction.

## What depends on what?

**54 occurrences → 15 spellings → 11 distinct scores.** Four pairs of spellings contribute the same extra letters in different positions. For example, ואור places the letter vav before אור and אורו places it after. Both score 213. Addition loses the information about position, so those two spellings must receive the same hit or miss decision.

The P1 miss did not force the P2 miss. Two different spellings adding 24 apiece would have satisfied the two-hit minimum. The effect size and rank requirements would still apply.

The two misses share a numerical base. They cannot be counted as two independent statistical tests. P1 was a deterministic check. P2 compared whole noun families, keeping **0 of 15 spellings** as the registered result. Eleven counts distinct totals only. Among 73 matched families, 53 also had zero hits and 20 had more. The inclusive upper-rank probability remains 1. This provides no evidence for the predicted enrichment.

## From words to their context

The [earlier exploratory observations](../../experiments/README.md) used several different units of analysis.

| Passage | Where the original observation occurred |
|---|---|
| Genesis 1:1 and John 1:1 | A complete Hebrew verse and its sum with a complete Greek verse |
| Colossians 1:17 | The complete Greek verse, totaling 6,666 with iota counted |
| Matthew 16:18 | The word πέτρᾳ within a triangular verse |
| 1 Peter 2 | An opening group of four words in verse 3 and a complete verse at 2:22 |

The [v1 forecasts](../logos-predictor-v1/README.md) asked whether verses with selected vocabulary showed particular numerical features more often than expected. All three textual forecasts failed. The separate geometry check passed. In v2 the word itself had to carry the pattern. Neither study established that selecting words by meaning reliably predicts the proposed numerical geometry. The studies also changed vocabulary and comparison rules, so these results cannot isolate the effect of changing the unit of analysis.

A question for future work is whether a word's **position and function within a clause** predict a numerical relationship. For example, a study could distinguish the command “Let there be light” from the narrative response “and there was light,” then compare those roles across other passages. The full Genesis 1:3 verse, its relation to Genesis 1:1 and the light imagery of John 1:4–9 are possible research questions. They remain untested here. A new study would need to fix boundaries, roles, comparison passages and failure criteria before scoring. The two original decisions stand.

## Check the reduction against the saved report

Run this Python snippet from the repository root. It uses only the archived JSON.

```python
import json
from collections import Counter, defaultdict
from pathlib import Path

report = json.loads(Path("results/light-v2/light-v2-result.json").read_bytes())
base = report["P1"]
assert (base["form"], base["value"]) == ("אור", 207)
groups = defaultdict(list)
counts = Counter()
for row in report["P2"]["forms"]:
    assert row["form"].count(base["form"]) == 1
    delta = row["value"] - base["value"]
    groups[delta].append(row["form"])
    counts[delta] += row["occurrences"]

assert sum(counts.values()) == 54 and sum(map(len, groups.values())) == 15
assert sorted(groups) == [2, 5, 6, 11, 12, 20, 26, 30, 36, 40, 50]
for delta in sorted(groups):
    print(delta, base["value"] + delta, groups[delta], counts[delta])
```

The [report verifier](verify_report.py) separately checks the word sums, triangular indices and rank calculation. This follow-up uses the published output only. No new corpus scan was performed.
