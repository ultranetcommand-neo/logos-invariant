# Crimson OS · Experiment 05

Open **[REPORT.html](REPORT.html)** in a browser for the illustrated report. The chart is embedded and the report works offline. [REPORT.md](REPORT.md) is a plain Markdown copy. [comparison.png](comparison.png) opens separately.

This folder contains the completed 30-audit research pilot. It is independent of the installed application. No model weights, live data, credentials or private signing keys are included.

## Evidence map

| File | Purpose |
|---|---|
| [PROTOCOL.md](PROTOCOL.md) | Design, thresholds, resource accounting and exclusions fixed before scoring |
| [preflight.json](preflight.json) | Unscored endpoint and record-validation controls |
| [freeze.json](freeze.json) | Source, model, observer, environment and randomized-plan commitments |
| [ground_truth.json](ground_truth.json) | Released fixture labels, control types, seed and trial order |
| [start.json](start.json) and [closed.json](closed.json) | Observer public key and run boundaries |
| [observations.jsonl](observations.jsonl) | Original signed observations, model prompts, inference responses and timings before scoring |
| [raw_results.jsonl](raw_results.jsonl) | All 30 trials with expected decisions and scored metrics |
| [audits.csv](audits.csv) | One readable row per audit, ordered by execution |
| [paired_results.csv](paired_results.csv) | One row per scenario, including A, B, C and A minus B per measure |
| [summary.csv](summary.csv) and [results.json](results.json) | Group means, descriptive 95% paired intervals and targets |
| [REVIEW.md](REVIEW.md) | Independent review of the recorded pilot and remaining limits |
| [MANIFEST.sha256](MANIFEST.sha256) | File hashes for checking a copy |

## Check this run offline

Extract the ZIP first. In a terminal inside the extracted experiment_05 folder, use Python 3.12 with cryptography installed. The original runtime was Python 3.12.10 with cryptography 50.0.1.

```powershell
python -B verify_results.py
```

The check replays the frozen plan, signed evidence, validation times, prompts, model responses, decisions, metrics, paired estimates and thresholds. It does not make fresh model calls. A successful evidence check can coexist with a missed engineering target. The hash chain checks local consistency and is not an externally timestamped preregistration. Preserve original file bytes, including line endings.

To recreate the CSVs and PNG in a disposable copy, install Pillow 12.3.0 and run `python -B present.py`. Fonts and image encoding can differ across platforms. Use the supplied files for checksum verification.

## Run a separate replication

Leave the completed folder intact. Create a new empty directory and copy only the Python files and PROTOCOL.md into it. The runner refuses to overwrite an existing plan or restart a scored experiment.

A fresh run uses the Windows llama.cpp distribution and Qwen model named in freeze.json. The default inference directory is the user's local Crimson OS Inference directory. Set the E05_INFERENCE environment variable to an alternate parent containing both the llama-b13269-vulkan directory with llama-server.exe and the Models directory with Qwen3.5-4B-Q4_K_M.gguf. It runs one private offline server and a local simulated version endpoint. Both stop when the pilot ends.

```powershell
python -B preflight.py
python -B run_experiment.py freeze
python -B run_experiment.py run
python -B verify_results.py
python -B present.py
```

A replication draws its own seed, signs with a new temporary key and records new timings. Keep incomplete runs and any adverse outcomes separate. The source files responsible for generating data and scoring are listed in the freeze. The verifier, tables, chart, review and narrative were prepared separately and do not participate in the audit policy.
