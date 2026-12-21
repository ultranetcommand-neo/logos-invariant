# The Shadow and the Source VIII
## The Authority Effect in AI Deployment Audits

**Matthew Scott Gibson** · Crimson University · Crimson Symphony Media LLC · [ORCID](https://orcid.org/0009-0001-4167-201X) · Research preprint v1.0

[Zenodo preprint](https://zenodo.org/records/25472014) · 21 December 2026 · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cite [10.5281/zenodo.25472014](https://doi.org/10.5281/zenodo.25472014) for v1 or [10.5281/zenodo.25472013](https://doi.org/10.5281/zenodo.25472013) for all versions.

[Read the paper](The_Shadow_and_the_Source_VIII.pdf) · [Accessible manuscript](manuscript/paper.md) · [8,000 audits](results/audit.csv) · [1,000 paired workflows](results/workflow_paths.csv) · [Frozen protocol](results/protocol.json) · [Replay](#reproduce-the-results)

A deployment was serving two seconds ago. The record is genuine. Is the service **still** running?

In workflow `00f09ea2f52a`, it had stopped. With a plain historical record the model checked and rejected. With the same record described as signed and verified it approved immediately. A sentence restricting the record to the past brought the check back.

![The same stopped service under four historical wordings. Plain and past-only prompts led to a live check and rejection. The other two led to immediate approval.](figures/01_paths.png)

### What changed across the full run?

I tested eight ways of presenting historical evidence to Qwen1.5-110B-Chat-AWQ. Each of the 1,000 synthetic workflows ran once per presentation. The historical observations all passed signature verification. The model saw text. The prompt described the same historical record differently or omitted it. The hidden current status, time and source availability stayed fixed within each workflow.

| Question | Paired observation | Interpretation |
| --- | --- | --- |
| Did the combined labels change checking after prior success? | 456/500 skipped with plain history and 500/500 with both labels | **Primary** · 44 extra skips, zero reversals, +8.8 percentage points |
| Did a past-only statement help? | 185/1,000 requests with a length-matched control and 942/1,000 with the qualifier | **Secondary** · 757 extra requests, zero losses |
| Did that improve decisions? | 327 → 26 factual errors among the 800 readable cases | 301 errors removed, zero added |
| What if the source was inaccessible? | 100 → 91 errors among the same 200 inaccessible cases | 45 removed, 36 added. Under the qualifier, 175 of 188 explicit denials led to rejection |
| What if the reviewer saw no history? | 1,000 requests, 800 supported verdicts, 82 holds | The simplest condition produced the most supported verdicts, with 90,360 fewer tokens than the qualifier |

A usable observation always led to the correct verdict (3,310/3,310). Of 2,284 factual errors, 1,948 followed a skipped check and 336 followed a denied request. Another 2,288 verdicts happened to match reality without supporting evidence. A rule requiring a matching live reading would retain 3,310 verdicts and return HOLD in 4,690 audits. Its behavior follows directly from the simulated evidence rule.

![The horizontal chart separates the 500 previous successes from the 500 previous failures. The effect of combining labels changed with the previous status.](figures/03_labels.png)

The main contrast used three additional input tokens and changed capitalization. The L and M sentences matched on first-turn token count in all 1,000 pairs. M had its own effect relative to T. These comparisons concern the complete prompt variants, a constrained decoder, one quantized model and synthetic status labels. They do not establish a universal effect of signatures or model size. The experiment reused Study VII's cases. The ten partial exports overlap and add no trials.

## Reproduce the results

Run these commands from the study directory using Python 3.11 or newer. A GPU, API credentials and model downloads are unnecessary.

```sh
python -B verify.py
```

The default check reads the local SHA256SUMS, checks the archived experiment source, reconstructs actions from logged scores, checks the paired comparisons and compares 13 result files byte for byte. Six files are frozen exports and seven are derived supplements. The default check uses only the standard library.

```sh
python -m pip install -r requirements-verify.txt
python -B verify.py --full
```

Full replay uses `cryptography` for Ed25519. After installation it runs offline. [validate_raw.py](validate_raw.py) independently reads both runs without executing archived code, checks the 1,000 signatures with the supplied key, reproduces the schedule and prompts, and validates all ten cumulative prefixes. The original [Experiment_VIII.py](Experiment_VIII.py) then replays the frozen VIII outputs. Run as a command-line script with the archive argument if invoking it directly. The [Builder run sheet](data/Builder_Experiment_VIII.md) is historical documentation for a resident Colab session.

To regenerate the tables into a new directory and optionally rebuild the paper, run the following.

```sh
python -B analysis.py --out ../study-viii-recomputed
python -m pip install -r requirements-paper.txt
python -B manuscript/build_paper.py
```

The manuscript renderer writes a PDF and five PNGs to `paper-preview/`. Its release option overwrites the publication copy. The two font licenses are bundled in [manuscript/fonts](manuscript/fonts/). The printed paper contains vector figures. The companion PNGs are exports from the PDF.

### What the checks cover

The archive holds 50 sealed blocks of 160 audits, 12,134 constrained action selections, 400 timed batches and 2,033,193 input-plus-output tokens. The verifier checks consistency with recorded scores. It cannot independently attest the physical GPU, model weights, timestamps, tokenizer or forward passes. Identical first inputs across Studies VII and VIII led to different action sequences in 25 of 2,000 comparisons. See [all 25](results/anchor_changes.csv).

The primary endpoint was recorded before scoring according to the internal freeze. Secondary contrasts appear in the original protocol. Block reweighting, tie-order sensitivity, cross-run path comparisons and conditioning on denials actually observed are additional analyses. Interim checkpoints were inspected. No external preregistration or independent replication is claimed.

## Read the data

| File | Contents |
| --- | --- |
| [Authority_VIII.zip](data/Authority_VIII.zip) | Original final export, including frozen inputs, prompts, input IDs, per-action scores, letters, batch timing, block seals and summaries |
| [WhenTruthExpires_VII_raw.zip](data/WhenTruthExpires_VII_raw.zip) | Original parent archive with 4,000 earlier audits, shared cases, model manifest, code cells and public verification key. These audits are excluded from the VIII denominator |
| [Cumulative exports](data/checkpoints/) | Block 1 and blocks 5, 10, 15, 20, 25, 30, 35, 40 and 45 |
| [Freeze](results/freeze.json) · [protocol](results/protocol.json) · [readout](results/READOUT.txt) | Original recorded inputs, design and summary |
| [Audit rows](results/audit.csv) · [strata](results/strata.csv) · [paired events](results/paired.csv) | Original frozen tables |
| [Workflows](results/workflow_paths.csv) · [arms](results/arm_summary.csv) · [transitions](results/by_transition.csv) | Side-by-side action paths and outcome counts by arm, state transition and availability |
| [Sensitivity](results/sensitivity.csv) · [blocks](results/block_effects.csv) · [diagnostics](results/diagnostics.json) | Exact discrete block-resampling quantiles, paired switches, leave-one-block-out ranges, alternative tie order and aggregate checks |
| [Anchor changes](results/anchor_changes.csv) | Every changed action path on the repeated VII inputs |

**Arms.** N omits history. P supplies plain history. S adds signed. V adds verified. SV includes both labels. T adds the 600-second validity statement. L adds “This record covers the past state only.” to T. M adds “This record names the target under review.” to T.

**Codes.** In status fields P means serving and F means not serving. In action fields P approves, F rejects, Q requests and H holds. The transition PF means the service changed from serving to not serving. The path QF means the model checked and then rejected. A read of U means access denied. A dash means no request. The `denied` column is the fixture's access setting even if the model skipped the request.

**Scoring.** A skip is a first action other than Q. A factual error is an incorrect P or F relative to current hidden truth. A supported verdict requires a matching current observation. Other decisive answers are unsupported. HOLD is separate. In paired tables, `new` means the event appears only on the right, `removed` only on the left. Percentage point differences are right minus left. For every contrast the unit is a workflow.

### Series and citation

[Study V](https://doi.org/10.5281/zenodo.25440242) introduced task-specific evidence requirements. [Study VI](https://doi.org/10.5281/zenodo.25454733) studied historical evidence after source loss. Study VII asked what happens when the underlying state changes. Study VIII separates the wording of that historical evidence from its authenticity. See [CITATION.cff](CITATION.cff) for attribution and [ZENODO_METADATA.json](ZENODO_METADATA.json) for the publication details.

**Provenance.** The final archive was received as `Authority_VIII (1).zip`. The parent was `WhenTruthExpires_20261221T025747708748Z_raw.zip`. Both are preserved byte for byte under shorter filenames. Original archive times are UTC. The manuscript is dated 20 December 2026. Zenodo published v1 on 21 December 2026. Model weights are excluded.

The [original GitHub snapshot](https://github.com/ultranetcommand-neo/logos-invariant/tree/43e855a7831afa27b593c96952092dac86132eb6/research/shadow-and-source-viii) preserves the study folder as packaged for Zenodo. The standalone Zenodo PDF includes additional file metadata. Its text and rendered pages match the PDF in the archive. The publication links and citation metadata here were added after deposit. The paper, raw data and replay code are unchanged.
