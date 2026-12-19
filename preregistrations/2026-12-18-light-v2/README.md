# LIGHT · “Let there be light” · Genesis 1:3

**Logos Predictor v2.0.0 · 18 December 2026 · Preregistration before scoring**

Matthew Scott Gibson chose the Hebrew noun for LIGHT in the creation command. The [earlier Hebrew tests](../../results/logos-predictor-v1/README.md) allowed a numerical pattern elsewhere in a verse. This experiment requires the target word itself to carry the full value. The registration contains no LIGHT results.

| Prediction | Frozen criterion |
|---|---|
| P1 · Exact word | The first LIGHT noun (אור, H216) in Genesis 1:3 will itself total an odd-index triangular number with at least five rows. |
| P2 · Recurrence | Across the 37 comparison books, at least two distinct eligible spellings of LIGHT with attached material will meet that same condition. Their hit rate will be at least twice the matched noun mean and the inclusive upper-rank probability will be at most 0.05. |

The same formula applies throughout, $S=k(2k-1)$ for an integer $k\ge 3$. P2 excludes the anchor spelling everywhere. Each spelling counts once within a noun family. We require at least 19 comparable families, matched on typical word length and spelling diversity. Both forecasts must pass for joint success. Only P2 has a statistical test. A missed P1 does not stop the P2 evaluation.

The texts have been used in previous research. This record freezes a new question before evaluating it on those texts. A result applies to this specific vocabulary and model.

[Complete protocol](protocol.md) · [Predictions and file hashes](forecast.json) · [Source pins](inputs.json) · [Scorer](engine.py) · [Synthetic tests](test_engine.py)

## Verify without scoring

SHA-256 of the exact forecast.json bytes

```text
c442eb99f79208c5be75de2bf6f3d5c6df3832f7fae3dac8bd353c4039d92457
```

Use a clean checkout at the registration commit. From this directory, with Python 3.11 or later, these commands verify the frozen files and run nine synthetic tests. Neither command reads any biblical source file.

```sh
python -B engine.py check c442eb99f79208c5be75de2bf6f3d5c6df3832f7fae3dac8bd353c4039d92457
python -B -m unittest -v test_engine.py
```

## First evaluation after authorization

Record the registration commit, scorer and start time before scoring. Use a local Git clone of [Open Scriptures Hebrew Bible](https://github.com/openscriptures/morphhb) containing the pinned revision. Run the command below once from this directory with the actual path to the clone. The scorer verifies the source objects and refuses an existing output path. This command is separate from verification and continuous integration.

```sh
python -B engine.py score c442eb99f79208c5be75de2bf6f3d5c6df3832f7fae3dac8bd353c4039d92457 --source /path/to/morphhb --output light-v2-result.json
```

Publish the raw report and disposition of both predictions in a separate results commit, including any miss, insufficient comparison set or technical abort. Keep this registration intact.
