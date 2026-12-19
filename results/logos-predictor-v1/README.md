# Logos Predictor v1 · First complete evaluation

**18 December 2026, Eastern time · 37 books · 19,153 verses**

**None of the three Hebrew forecasts passed.** The separate 161-row mechanical check passed exactly. The protocol required all three textual forecasts to pass. The proposed transfer to the held-out books failed under these rules.

[Original registration](https://github.com/ultranetcommand-neo/logos-invariant/tree/dacb746888d25be58b45368fc9f8cfc47aab3587/preregistrations/2026-12-18-logos-predictor-v1) · [Technical amendment](https://github.com/ultranetcommand-neo/logos-invariant/tree/538d71ce707d4d4084327bcf4b0d849020db6dcd/preregistrations/2026-12-18-logos-predictor-v1.0.1) · [Raw report and input hashes](report.json) · [Verse evidence](hits.csv) · [Mechanical output](geometry.json)

## Textual forecasts

Each verse counts at most once per test. “Marked” counts verses with the specified vocabulary. “Feature” counts verses with the numerical property anywhere in the test corpus. “Hits” counts their intersection. The baseline preserves both counts within each book and 20-consonant length band.

| Forecast | Marked | Feature | Hits | Expected | Observed / expected | Upper-tail p | Adjusted p | Decision |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| 001 Creation | 72 | 188 | 0 | 0.7129 | 0.000 | 1.0000 | 1.000 | Fail |
| 002 Foundation | 634 | 2,437 | 81 | 88.8624 | 0.912 | 0.8399 | 1.000 | Fail |
| 003 Restoration | 67 | 528 | 2 | 1.8068 | 1.107 | 0.5443 | 1.000 | Fail |

Each test required at least three hits, at least twice the positive expected count, and a Bonferroni-adjusted one-sided p-value at most 0.05. The exact calculation sums the hypergeometric overlaps across strata by convolution. Bonferroni multiplies the raw p-values by three and caps them at one. These values measure an upper tail under this placement model. They do not give the probability of chance or design.

- **Creation.** No marked verse completed 2,701 to a triangle. Fewer than one hit was expected under the baseline, so zero has limited power to distinguish alternatives.
- **Foundation.** This was the largest sample. The qualifying prefix appeared in 12.78% of marked verses against 14.02% expected. The twofold threshold required at least 178 hits. Eight of the 81 qualifying verses had two such prefixes. They each counted once.
- **Restoration.** The observed rate was 2.99% against 2.70% expected. The only hits were Ezekiel 47:11 and Proverbs 14:30. In Ezekiel, ירפאו marked the verse and וגבאיו supplied 28 (6 + 3 + 2 + 1 + 10 + 6). In Proverbs, מרפא marked the verse and חיי supplied 28 (8 + 10 + 10). The registered test allowed any word in the marked verse. In neither case did the marker itself supply the perfect number.

These results address the three specific Hebrew predictions. They leave the historical observations intact and do not resolve authorship or theological interpretation.

## 004 · Pinned-base geometry

The [original solver](https://github.com/ultranetcommand-neo/logos-invariant/blob/9e9a34fb4a62b2f5a11dad5e81675304de8a9387/geometry/verify.py) evaluated all 3,240 possible single restorations. The 161-row triangle had 13,041 joints before removal and 9,801 afterward. The gap includes the middle joint of the base. Fixing the 160 surviving base joints leaves 9,641 movable joints and 19,282 scalar coordinates. The constraint matrix has rank 19,281, leaving exactly one rocking motion.

Only **row 82, position 2** and **row 82, position 81** independently restored full rigidity. Coordinates are one-based from the top and left. Of the remaining placements, 235 left one degree of freedom and 3,003 left three, including the two motions of an isolated joint. The theorem predicts this behavior for every odd size of at least five rows. This is a separate check of a mathematical consequence with zero independent statistical weight.

## Execution record

Matthew Scott Gibson requested the study. OpenAI Codex ran the published code and verified the outputs. Scoring took place in the same assistant workflow that prepared the forecasts. Independent replication remains open.

| Eastern time | Record |
|---|---|
| 7:20:23 p.m. | Original registration, commit `dacb746888d25be58b45368fc9f8cfc47aab3587` |
| 7:22:54 p.m. | The original code counted the mapping table as a 40th book. The manifest guard aborted before any book was read. See the [traceback](../../preregistrations/2026-12-18-logos-predictor-v1.0.1/v1_abort.txt). |
| 7:24:13 p.m. | Commit `538d71ce707d4d4084327bcf4b0d849020db6dcd` recorded the exclusion of the non-book file `wlc/VerseMap.xml` before scoring. The original version remains available. |
| 7:24:29–7:24:33 p.m. | The amended runner completed one full textual evaluation. |

The amendment changed only file discovery in the engine. The source revision, exclusions, vocabulary, numerical predicates, length bands, statistic and decisions were unchanged. Archive digest checks, manifest regeneration and five unit tests passed. The initial abort yielded no scientific outcome.

## Reproduction

Use Python 3.11 or later and Git. The original execution used Python 3.12.16 and Git 2.56.1. From the repository root follow the [v1.0.1 instructions](../../preregistrations/2026-12-18-logos-predictor-v1.0.1/Logos_Predictor/README.md) for the pinned source and scorer. The original output file is preserved byte for byte. The checks below assume a local source clone at `../morphhb`.

~~~sh
python -B results/logos-predictor-v1/check_hits.py ../morphhb > verified.csv
cmp verified.csv results/logos-predictor-v1/hits.csv
python -B -c "from geometry.verify import run_case; print(run_case(161))"
~~~

The [verification script](check_hits.py) checked all 37 source hashes and rechecked the 83 reported positive verses by direct summation and construction of triangles. It does not perform another search or establish absence of missed hits. The CSV shows the first numerical witness in each verse, its one-based word positions, all matching vocabulary words and the number of witnesses. Empty triangular indices denote the perfect-number test.

| Artifact | SHA-256 |
|---|---|
| Original forecast | `4cbd4ff617c5e57dbdcc81a06abf70c8ea466fd88d7328bbdcc809761606ddf0` |
| Corrected forecast | `fe5f44e0b37ebc3f52c0e37dc2de66569bed5684095c6037775d0cf4f814007e` |
| report.json | `0431d9f3d864e93b7df810325a0e12649f457c2d67ac53d07c25a362e7ca1d5d` |
| geometry.json | `ce8890bd156bb489e1a507e82532a0fd7b582d098e828c6e74b2ad9094558761` |

Original work of the Open Scriptures Hebrew Bible available at https://github.com/openscriptures/morphhb. [Pinned revision](https://github.com/openscriptures/morphhb/tree/db6c5c9b46b8f39346f10915ddb1a70dcd429901) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The evidence table selects excerpts, retains consonants, and adds positions, lexical markers and scores.
