# Logos Predictor v1 · Pre-run record

**18 December 2026 · Matthew Scott Gibson · Unscored at registration**

[Original ZIP](Logos_Predictor_v1.zip) · [Frozen protocol](Logos_Predictor/protocol.md) · [Forecast manifest](Logos_Predictor/forecast.json) · [Scoring code](Logos_Predictor/engine.py) · [Tests](Logos_Predictor/test_engine.py)

## What was recorded

Matthew Scott Gibson supplied the theological hypothesis, discovery history and a copy of his X announcement dated 18 December 2026 at 7:17 p.m. Eastern. OpenAI Codex archived the original package and its five files, compared the forecast fingerprint with the announcement, verified the three internal hashes, reproduced the manifest byte for byte and ran the five unit tests. All checks passed. The announcement time comes from the supplied copy. GitHub records the separate deposit in this commit.

No held-out books were opened or scored in preparing this deposit. The code was developed using synthetic inputs and an excluded Genesis sample. Neither the Hebrew outcomes nor a new 161-row simulation are included. No independent scorer has been named. Readers can verify this record from its commit even if the default branch changes.

The [discovery baseline](https://github.com/ultranetcommand-neo/logos-invariant/tree/9e9a34fb4a62b2f5a11dad5e81675304de8a9387) includes exploratory Greek New Testament and Hebrew work. The test source is the [pinned Open Scriptures Hebrew Bible revision](https://github.com/openscriptures/morphhb/tree/db6c5c9b46b8f39346f10915ddb1a70dcd429901). The package fixes that revision and excludes Genesis and Psalms. The scoring program will record individual input hashes when it reads the 37 books.

## Decisions fixed before scoring

The original protocol and code above specify the exact rules. This note summarizes them.

| Test | Verse selection by numeric lemma ID | Predicted feature |
|---|---|---|
| 001 Creation | 1254, 3335 | Adding 2,701 to the full verse produces a triangular number. |
| 002 Foundation | 68, 1129, 3245, 5553, 6697 | A nonempty opening of whole words ending before the final word totals a triangular number with odd index at least 5. |
| 003 Restoration | 7495, 4832 | At least one whole word in the verse scores 6, 28 or 496. Any word can qualify. |

For each test, count at most one hit per verse. Compare within books and 20-letter length bands. Each test requires at least three hits, at least twice a positive expected count, and a raw one-sided exact p-value at most 1/60. Equivalently, the Bonferroni-adjusted p-value must be at most 0.05. The full textual forecast requires all three passes.

**004 Geometry** follows separately from the existing theorem. The 161-row frame starts with 13,041 joints. Removing 3,240 leaves 9,801 and one rocking mode. The two predicted single repairs are row 82, positions 2 and 81. This check adds no independent statistical evidence.

## Verify without opening the corpus

The SHA-256 value posted for the forecast applies to the manifest. The original ZIP has its own digest.

| File | SHA-256 |
|---|---|
| `forecast.json` | `4cbd4ff617c5e57dbdcc81a06abf70c8ea466fd88d7328bbdcc809761606ddf0` |
| `Logos_Predictor_v1.zip` | `a4440c244eeb24d288bdd7ef22a46d0c5f6740c3144d31927770bf6e0b2087ce` |

From this directory with Python 3.11 or later, run the following commands. The final comparison succeeds silently.

```sh
sha256sum Logos_Predictor_v1.zip Logos_Predictor/forecast.json
cd Logos_Predictor
python -B test_engine.py
python -B engine.py plan | cmp - forecast.json
```

## Reporting commitment

Use the [original run instructions](Logos_Predictor/README.md) for a single complete evaluation. Report all three results together, including failures, observed and expected counts, verse references, tails, input hashes and the exact registration commit. Identify the scorer and report date with the outcomes. Record technical aborts separately. Preserve this version and disclose any amendments in a new dated record.
