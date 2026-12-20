# Opening the three experiments

Start with **[REPORT.html](REPORT.html)**. It works offline in a browser. The same results are in [REPORT.md](REPORT.md) for a text editor or another LLM. Use [REVIEW.md](REVIEW.md) for the verification record and limitations.

The notebook is [Crimson OS - Reconstruction Debt - Three Scaling Experiments.ipynb](Crimson%20OS%20-%20Reconstruction%20Debt%20-%20Three%20Scaling%20Experiments.ipynb). It preserves the original Colab run. Open it with Colab, Jupyter or VS Code to inspect the outputs. No GPU is needed to read it. The training weights are external. These experiments performed inference only.

## Where to find the evidence

| Pack | Question | Results | Auditable inputs |
|---|---|---|---|
| 1 | What changes with workflow depth and model size? | [Report](pack_1_scaling_analysis/REPORT.html) · [Audits](pack_1_scaling_analysis/audits.csv) · [Pairs](pack_1_scaling_analysis/pairs.csv) | [Plan](pack_1_scaling/plan.json) · [Protocol](pack_1_scaling/PROTOCOL.md) |
| 2 | Can a model spot one missing fact? | [Report](pack_2_positions_analysis/REPORT.html) · [Actions](pack_2_positions_analysis/actions.csv) · [Counts](pack_2_positions_analysis/counts.csv) | [Plan](pack_2_positions/plan.json) · [Protocol](pack_2_positions/PROTOCOL.md) |
| 3 | What survives a loss of source access? | [Report](pack_3_handoff_analysis/REPORT.html) · [Audits](pack_3_handoff_analysis/audits.csv) · [Pairs](pack_3_handoff_analysis/pairs.csv) | [Plan](pack_3_handoff/plan.json) · [Protocol](pack_3_handoff/PROTOCOL.md) |

Each original pre-run ZIP has a separate results ZIP. The extracted pre-run files are under `frozen/`. Each result folder contains a manifest, a start and closure record and three model blocks. Each block contains the public verification key, preflight, a raw `observations.jsonl` and closing hashes. Each JSON line contains one trial, potentially several model calls. Full prompts, input IDs, eligible action logits and recorded choices are included. The trial key is the combination of model, pair and arm within a pack. Block order rotates across packs.

The `environment/` folder and original environment ZIP are separate from all scoring manifests. The environment name retains its original E05 prefix. The 30-run Experiment 05 archive is a separate historical baseline, bound by digest in each manifest. No original pilot trial enters Experiment 06.

## Replay the accounting locally

Extract the complete ZIP first, preferably to a short path on Windows. Use Python 3.12 with SQLite deserialization, SciPy and cryptography. The offline checker runs in its own temporary directory for the derived tables. It checks every listed SHA-256, compares the extracted files to both original ZIPs per pack, reconstructs workflows, validates signatures and deadlines, checks action eligibility, recounts logged input IDs and compares the recomputed CSVs. It does not download any weights or contact Colab.

```text
python -m pip install -r requirements-analysis.txt
python -B verify_results.py
```

The complete audit on this machine used Python 3.12.10. The neural network calculations are recorded as observed, without a second inference pass. A matching log establishes internal consistency. It cannot independently certify the server or prove that the observer was honest. The integrity list covers the files in this release except the list itself. Running the three summarize scripts in sequence writes fresh derived tables. Work on a copy if regenerating. The optional render script rebuilds the chart and HTML.

## Replicating inference

The original notebook is a run record with hard-coded checksum stops. **Run all on a new machine will stop** because the timestamped environment archive and manifests are unique to the original execution. Preserve this notebook unchanged. On a copy, use a fresh G4 session, inspect the environment capture, compare the packages, confirm the pinned weight revisions and run the unscored preflight. The three model inventories include exact weight SHA-256 digests. The public repository lookup in the original compatibility check used the then-current revisions. A future replication should request those pinned revisions explicitly if the current revisions change.

For an independent replication, record and verify the new environment digest before substituting it in the manifest builder. Keep the pilot hashes unchanged. For each new pack, download the pre-run archive and independently verify the manifest and all its input digests before entering its new root digest in the following launch cell. Do not bypass the checksum stops. Save the resulting logs separately. Fresh keys, timing, timestamps, order-dependent expiration and environment changes can affect replication. Never combine a rerun with these sealed observations.

## Reading the measures

- **Decision** is the actual constrained model choice. PASS, FAIL and HOLD are abbreviated P, F and H. Q requests a check. M indicates match, X mismatch, U denied and ? unchecked.
- **Cost** includes input and output token counts for every modeled turn, source reads including unsuccessful attempts, logical request and response bytes, signing, verification and audit time. Bytes include file data, rendered prompts, serialized messages and one output character per decision. They exclude transport framing, process memory and logging. Zero human interventions means no human decided a scored case. Moving files and starting batches were manual orchestration.
- **Pairing** holds the model and workflow fixed. The comparison label gives the subtraction order. Ratios use the difference in means divided by the first mean. Blank percentages indicate zero denominators. The 95% paired t intervals describe variation across these deliberately constructed scenarios. The complete finite position screen uses counts.
- **Raw and guarded** remain separate in Pack 3. A guarded decision can only keep a supported verdict or return HOLD. The direct reference can decide without model inference once the observations have been classified. P as a condition denotes inspection before loss. P as an action denotes PASS.
- **Timing** includes upstream capture and validation where applicable, with no adjustment for system load. Weight download, model startup, preflight, fixture generation, deliberate logical aging and queue wait are excluded. Pack 1 uses actual age at the moment of verification. Pack 3 controls age explicitly. No production workloads, external deployments or customer data were used.
