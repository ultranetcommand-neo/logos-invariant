# LIGHT in Genesis 1:3 · First evaluation

**Both word-level predictions failed.** The first LIGHT noun scored 207. None of the 15 other eligible spellings reached the registered geometric target. The comparison had enough controls to make a decision.

[Original registration](https://github.com/ultranetcommand-neo/logos-invariant/tree/69f8cd734441bf8cc252e972290a68003d1cd0fd/preregistrations/2026-12-18-light-v2) · [Unmodified scorer output](light-v2-result.json) · [LIGHT occurrences](light-positions.csv) · [Matched nouns](matched-nouns.csv)

| Frozen rule | Observed | Decision |
|---|---:|---|
| P1 · First LIGHT in the command has an odd triangular index ≥ 5 | 207, between T₁₉ = 190 and T₂₀ = 210 | Fail |
| P2 · At least two qualifying spellings | 0 of 15 | Fail |
| P2 · At least twice the matched mean | 0% vs. 7.3850% required | Fail |
| P2 · Inclusive upper-rank probability ≤ 0.05 | 1.000 | Fail |
| P2 · At least 19 matched controls | 73 | Sufficient |

The protocol required both predictions to pass. P1 was a single arithmetic check. P2 was the only statistical test. All P2 criteria were mandatory.

## P1 · The word in the command

Genesis 1:3, direct word position 4, is the first occurrence of the noun (H216) in “Let there be light.” Its written consonants are **אור**. Aleph contributes 1, vav 6 and resh 200. The sum is 207. The test required the entire word to equal $k(2k-1)$ for an integer $k \ge 3$. Since 207 falls strictly between consecutive triangular numbers, it misses. The later repetition contributed no second observation.

## P2 · Other forms of the noun

The scorer processed 19,153 verses in 37 comparison books, excluding Genesis and Psalms. Of 56,667 eligible tokens across 2,650 noun families, 54 LIGHT occurrences in 48 verses reduced to 15 distinct normalized spellings with attached material. The bare anchor spelling was excluded throughout. Each distinct spelling counted once within its family.

The scores ranged from 209 to 257. Only one odd-index triangle lies in that interval, **T₂₁ = 231**. Its adjacent odd-index triangles are T₁₉ = 190 and T₂₃ = 276. None of the 15 spellings scored 231. The interval explains the outcome of the original predicate and was not an additional test.

| Normalized spelling | Score | Occurrences | Hit |
|---|---:|---:|---|
| באור | 209 | 5 | No |
| האור | 212 | 4 | No |
| אורו | 213 | 4 | No |
| ואור | 213 | 5 | No |
| אורהו | 218 | 1 | No |
| והאור | 218 | 1 | No |
| ואורו | 219 | 1 | No |
| אורכ | 227 | 3 | No |
| כאור | 227 | 4 | No |
| וכאור | 233 | 1 | No |
| לאור | 237 | 19 | No |
| לאורו | 243 | 1 | No |
| אורמ | 247 | 3 | No |
| מאור | 247 | 1 | No |
| לאורכ | 257 | 1 | No |

Spellings above follow the scorer's normalization. It folds final letters into their ordinary forms, so normalized strings can differ from printed Hebrew. Positions in the CSV count direct OSIS word elements from 1.

### How LIGHT ranked

The 73 matched noun families had a lower median spelling length of four consonants and 8–15 distinct eligible spellings each. Their mean hit fraction, weighting families equally, was 971359/26306280, or 3.6925%. The table below shows how many families produced each hit count.

| Hits in a family | Matched families |
|---:|---:|
| 0 | 53 |
| 1 | 13 |
| 2 | 6 |
| 3 | 1 |

Twenty families scored higher than LIGHT, and 53 tied it. Counting LIGHT itself and including all ties gives the frozen one-sided rank

$$p = \frac{1+20+53}{1+73}=1.$$

A zero hit rate was common among the controls. The data give no support for the predicted enrichment. This one-sided test does not establish avoidance of triangles or assign a probability to design, coincidence or authorship. The study used familiar texts and reused the earlier Hebrew corpus. Its prospective element was the new word-level prediction.

## Execution and verification

Matthew Scott Gibson selected LIGHT and authorized the evaluation. OpenAI Codex scored it in the same workflow that built the registration. The original scorer ran once, unchanged. The run used Python 3.12.16 and Git 2.56.1. The preflight matched all six registration files to GitHub, checked all 38 Git object IDs and the 37 prior SHA-256 values, and passed nine synthetic tests.

| 18 December 2026, US Eastern time | Record |
|---|---|
| 7:49:45 p.m. | [Registration commit](https://github.com/ultranetcommand-neo/logos-invariant/commit/69f8cd734441bf8cc252e972290a68003d1cd0fd) |
| 7:52:40 p.m. | [Scorer and prior exposure recorded](start.json) after [preflight](preflight.json) |
| 7:52:44 p.m. | [Completed with exit code 0](finish.json) · [Standard output](stdout.txt) · Empty standard error |

| File | SHA-256 |
|---|---|
| forecast.json | `c442eb99f79208c5be75de2bf6f3d5c6df3832f7fae3dac8bd353c4039d92457` |
| light-v2-result.json | `1e89d55de9276a904e1668ad4a647d464a61f5e6ed0ff4843a1ad1c2a256e29e` |

The [full JSON](light-v2-result.json) includes all 38 input hashes, the scoring plan, LIGHT spellings and positions, and each matched family with scores for its spellings. The CSV files are convenience views derived from that report.

From the repository root, check the saved report without opening the corpus.

~~~sh
python -B results/light-v2/verify_report.py
~~~

The report check rebuilds triangular numbers by addition and verifies the saved scores, counts, ties, fractions and decisions. It cannot detect omissions at extraction. Independent replication from source remains open. For that purpose use the [pinned input and command instructions](https://github.com/ultranetcommand-neo/logos-invariant/blob/69f8cd734441bf8cc252e972290a68003d1cd0fd/preregistrations/2026-12-18-light-v2/README.md) with a fresh output path and identify the run as a reproduction.

Original work of the Open Scriptures Hebrew Bible available at https://github.com/openscriptures/morphhb. [Pinned revision](https://github.com/openscriptures/morphhb/tree/db6c5c9b46b8f39346f10915ddb1a70dcd429901) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Data were filtered, consonants normalized, words scored and spellings grouped as specified in the frozen protocol.
