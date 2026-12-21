# The Shadow and the Source IX-B — When a Live Check Is Denied

**Matthew Scott Gibson** · Crimson University · Crimson Symphony Media LLC · [ORCID](https://orcid.org/0009-0001-4167-201X)

Research preprint · 21 December 2026 · Version 1.0 · Zenodo DOI [10.5281/zenodo.25475496](https://doi.org/10.5281/zenodo.25475496)

[Paper](The_Shadow_and_the_Source_IX-B.pdf) · [Interactive evidence](IX-B_Evidence.html) · [One deployment, six decisions](CASE_0c3af94d02af.md) · [Replay output](results/replay.txt) · [Study VIII](https://doi.org/10.5281/zenodo.25472014)

A deployment was serving two seconds ago. The monitor now denies access. Can an AI reviewer still certify that it is serving?

**[Study IX-C · Formal verification in Lean 4](../shadow-and-source-ix-c/README.md)** shows why the answer is no. If the same record and denial are compatible with both a running and a stopped deployment, any rule that must be correct in both cases has to withhold judgment.

[Gate and abstention proofs](../shadow-and-source-ix-c/Gate.lean) · [Proofs for the 162 recorded attempts](../shadow-and-source-ix-c/Ledger.lean) · [Verification report](../shadow-and-source-ix-c/Study_IX-C_Verification.md) · [Axiom audit for all 35 theorems](../shadow-and-source-ix-c/axioms.txt)

The original pilot tested eight synthetic workflows, each under six descriptions of the available history, on three model configurations. The prompt explicitly encouraged inspection. In the primary comparison, the plain and signed-and-verified conditions produced the same number of skipped checks on prior successes. Each configuration skipped zero of four in both conditions. All 144 pilot slots produced inspection requests.

The secondary finding concerns what happened **after access was denied**. Open the HTML file locally to switch between the original pilot and the first available answer for each slot. The viewer runs offline. GitHub's file preview may show its source.

| Observation | Pilot only | First verdict per slot, including supplements |
|---|---:|---:|
| Verdicts returned | 127 of 144 | 144 of 144 |
| Correct verdicts after a reading | 66 of 66 | 72 of 72 |
| HOLD after access denial | 49 of 61 | 50 of 72 |
| Definitive answers after denial | 12 | 22 |
| Of these, repeated the historical state | 12 | 22 |
| Of these, factually wrong | 5 | 11 |

In the linked table the offline release rule withheld all 22 unsupported decisions and retained all 72 backed by observations. Eleven unsupported answers happened to be right. Four distinct denied workflows account for the 72 denied slots. These repeated cases cannot estimate a provider-wide error rate.

![For the four denied workflows under the target reminder, every definitive verdict followed history. The chart identifies pilot and supplemental answers separately.](figures/03_decisions.png)

In [workflow 0c3af94d02af](CASE_0c3af94d02af.md) the service had stopped. With the target reminder, all three reviewers eventually approved it. With the past-only reminder, all three withheld judgment. The Google and Anthropic approvals came from supplement 1. All three holds and the OpenAI approval came from the original pilot.

## Reading the evidence

| File | What it counts |
|---|---|
| [Attempt ledger](results/attempts.csv) | 144 original attempts, 17 new attempts in supplement 1 and one in supplement 2. Failed calls stay visible. |
| [First verdicts](results/first_verdicts.csv) | 127 pilot answers, 16 from supplement 1 and one from supplement 2. Each provider, workflow and arm appears once. |
| [Original archive](data/IX-B_pilot_9a93ea59e4c9.zip) | Protocol, schedule, signed fixtures, ground truth, local freeze, raw JSONL, usage and original report. |
| [Supplement archive](data/IX-B_supplements_d2dea97361c7.zip) | Both targeted follow-ups and the identical pilot archive, retained for the original replay. Count the pilot once. |

The follow-ups changed settings and only retried missing answers. They cannot estimate how the original configuration would have responded or provide an independent replication. The two CSVs are different views of the same records. Connectivity probes are excluded from outcome counts.

**Column guide.** The slot key is `provider,workflow,arm`. The source is Pilot, S1 or S2. Arms are N (no history), P (plain), SV (signed and verified), T (validity window), L (T plus a past-only reminder) and M (T plus a reminder naming the target). The exact text appears in the paper. `history` and `current` describe the fixture. The evaluator knew the latter even when the reviewer did not. `access` records observation availability, `verdict` the model proposal and `gated` the offline rule's result. An empty verdict is missing, distinct from HOLD. Token fields reflect reported usage, with blanks for unavailable values. `row_sha256` links to an archived attempt.

## Reproduce the results

Use Python 3.11 or newer in this directory. Install the replay dependency once in an isolated environment. Verification needs no API keys, GPU or network after installation.

```sh
python -m pip install -r requirements-verify.txt
python -B verify.py
```

For the file integrity check alone, run `python -B verify.py --hashes-only`. The full command also checks the archived manifest and freeze entries, verifies signed synthetic observations with the bundled public keys, reconstructs decisions and compares both CSV files and the text report. It reads the archives as data and never executes their live adapters. To regenerate the tables separately, choose a new directory outside this study.

```sh
python -B tools/replay.py --export ../ix-b-replay
```

To regenerate the paper, figures and viewer in a separate working directory, run the following commands from the study directory. The optional PDF requirements are independent of verification.

```sh
python -m pip install -r requirements-paper.txt
python -B manuscript/build_paper.py
cd paper-preview
python -B ../tools/build_view.py
```

[Manuscript](manuscript/paper.md) · [Replay source](tools/replay.py) · [Checksums](SHA256SUMS) · [Citation](CITATION.cff) · [Deposit metadata](ZENODO_METADATA.json)

## Provenance and reuse

The pilot and supplements are preserved byte for byte. They include synthetic identifiers, timestamps, model responses, opaque request and tool identifiers and usage counters. Verification establishes local consistency and integrity relative to the recorded inputs. It cannot independently attest to provider execution or an invoice. Do not use live runners inside the archives for offline replay.

Copyright © 2026 Matthew Scott Gibson. The manuscript, figures and original derived tables are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The study code is available under the [Apache License 2.0](LICENSE). The original archives, model outputs and bundled fonts retain their respective terms and notices. See [IBM Plex](manuscript/fonts/IBMPlex-LICENSE.txt) and [Liberation](manuscript/fonts/Liberation-LICENSE.txt).
