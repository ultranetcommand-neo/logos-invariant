# The Shadow and the Source VI — Intelligence, Evidence, and the Authority to Verify

Matthew Scott Gibson · Crimson University · Crimson Symphony Media LLC · 20 December 2026

**[Zenodo preprint · 10.5281/zenodo.25454733](https://doi.org/10.5281/zenodo.25454733)** · [Reading copy with DOI](The_Shadow_and_the_Source_VI_DOI.pdf) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

[Read the 19-page preprint](The_Shadow_and_the_Source_VI.pdf) · [Manuscript source](paper/manuscript.md) · [Zenodo metadata](ZENODO_METADATA.json) · [Related studies](RELATED_EVIDENCE.md)

[**Watch the Study VI film**](https://github.com/ultranetcommand-neo/logos-invariant/raw/refs/heads/main/videos/The_Shadow_and_the_Source_VI.mp4) · 1:44 · [English captions](../../videos/The_Shadow_and_the_Source_VI.srt) · [Scene guide](../../videos/README.md#study-vi)

The four builds from Figure 1 return at 0:46. Earlier observations establish one pass and one failure. The other two records confirm that access was denied, so both decisions stay on hold.

**When should a build reviewer keep an observation?** This follow-up to [Study V, §12](../shadow-and-source-v/The_Shadow_and_the_Source_V.pdf#page=13) tests the cost of collecting evidence, how a model acts on it, and which decisions remain justified after handoff.

[Complete Experiment 06 ZIP](experiment_06.zip) · [Results](browse/REPORT.md) · [Evidence review](browse/REVIEW.md) · [What this establishes for AI verification](IMPLICATIONS.md) · [Executed notebook](browse/Crimson%20OS%20-%20Reconstruction%20Debt%20-%20Three%20Scaling%20Experiments.ipynb)

![Three comparisons with distinct denominators](browse/comparison.png)

## Three experiments on the same model configurations

| Experiment | Cases | Trials | Model calls | Evidence |
|---|---|---:|---:|---|
| 1. Evidence timing | 100 workflows, four conditions per model | 1,200 | 3,037 | [Protocol](browse/pack_1_scaling/PROTOCOL.md) · [Results](browse/pack_1_scaling_analysis/REPORT.md) · [Audits](browse/pack_1_scaling_analysis/audits.csv) · [Raw ZIP](browse/pack_1_scaling_results.zip) |
| 2. Presentation | 120 lists, four conditions per model | 1,440 | 1,440 | [Protocol](browse/pack_2_positions/PROTOCOL.md) · [Results](browse/pack_2_positions_analysis/REPORT.md) · [Actions](browse/pack_2_positions_analysis/actions.csv) · [Raw ZIP](browse/pack_2_positions_results.zip) |
| 3. Source loss | 100 new workflows, four conditions per model | 1,200 | 1,200 | [Protocol](browse/pack_3_handoff/PROTOCOL.md) · [Results](browse/pack_3_handoff_analysis/REPORT.md) · [Audits](browse/pack_3_handoff_analysis/audits.csv) · [Raw ZIP](browse/pack_3_handoff_results.zip) |
| **Total** | **Generated cases with paired comparisons** | **3,840** | **5,677** | **5,700 signed observations in packs 1 and 3** |

The [30-audit pilot](../experiment-05-reconstruction-debt/README.md) used a different model and environment and is counted separately. The three follow-ups used Qwen3 4B and Qwen2.5 32B and 72B in single-action, 4-bit AWQ inference. Each pack had its own prior freeze. The second and third experiments followed findings in earlier packs.

**Timing.** For 32B, evidence available on entry reduced tokens by 54.7% and follow-ups by 66.8% relative to on-demand reads. Total reads increased by 43.4%. For all 269 pairs with fresh records, automatic live reads and verified records gave identical prompts, input IDs, actions and token counts. The 72B queue expired ordinary records in 31 signed trials. Only 32B met all six targets.

**Presentation.** With no checks remaining, adding truthful counts to unchanged lists moved approvals of uncertain cases from 42 to 5 for 72B and from 0 to 26 for 4B, out of 55 each. Both 32B counts were zero. [Paired changes](browse/pack_2_positions_analysis/paired_changes.csv) include both helpful and harmful switches.

**Authority.** After simulated access loss, the direct rule could support six definitive decisions in 100 historical cases. Fresh records restored 40 passes and 26 failures. The other 28 still warranted HOLD. The veto blocked 34 unsupported 72B approval attempts across repeated conditions. It never upgraded a hold. The direct rule achieved the same or greater coverage with zero model tokens because the observations were already categorized.

[Matched timing ratios and earlier gate studies](RELATED_EVIDENCE.md) · [Recalculate the ratios](timing_check.py)

## Reproduce from a clone

From the repository root run these commands in Python 3.12. The first command uses only the standard library. For full validation install the analysis dependencies in an isolated environment.

```sh
python -B verify.py
python -m pip install -r research/shadow-and-source-vi/browse/requirements-analysis.txt
python -B research/shadow-and-source-vi/verify.py --full
```

The standard check authenticates neither a signer nor a host. It checks both archive digests, manifest entries, browsable copies, audit counts, and [retrospective calculations](study_vi_checks.py). The full command also runs both original verifiers and the notebook checker on temporary copies. It checks Ed25519 signatures against included keys, evidence binding and age, constrained choices, recomputed results and notebook source. It does not rerun GPU inference. See [the original replay guide](browse/README.md) for fresh inference.

The complete ZIP preserves the original directory, including all 1,107 manifest entries plus the manifest itself. The [browse folder](browse/) mirrors original files byte for byte for reading on GitHub. To avoid duplicating unpacked fixtures, raw model blocks and frozen trees here, the browser view includes those in their respective ZIPs. Use the full archive for a standalone replay. SHA-256 of the original ZIP is `621f9182afe627032fc95d5aee6bd6062702543841b288c431461ce9c8405b48`.

This work measures controlled synthetic tasks. The observer and driver share one trusted process. Signatures cannot independently attest that host. No production release, energy measurement, human workload test or general effect of model scale is claimed.

### Citation and file identity

Gibson, M. S. (2026). *The Shadow and the Source VI — Intelligence, Evidence, and the Authority to Verify*. Zenodo. [https://doi.org/10.5281/zenodo.25454733](https://doi.org/10.5281/zenodo.25454733)

The [public record](https://zenodo.org/records/25454733) lists version v1, published 20 December 2026. Use the DOI above for this version or [10.5281/zenodo.25454732](https://doi.org/10.5281/zenodo.25454732) for the series of versions of Study VI. The CC BY 4.0 license covers the preprint. Code, data and fonts retain their respective terms.

Zenodo lists an MD5 of `5a2770d3899a3c969cffd6487116c844`. The matching 153,312-byte copy begins with all 128,317 bytes of the [original repository PDF](The_Shadow_and_the_Source_VI.pdf), followed by a 24,995-byte incremental PDF update containing C2PA Content Credentials. All 19 pages matched in extracted text and rendered pixels in a 72 dpi comparison. The extra bytes explain the different file digests.

The [DOI reading copy](The_Shadow_and_the_Source_VI_DOI.pdf) adds a clickable DOI to page 1 and includes the additional Zenodo keyword in its PDF metadata. It is a convenience copy of the same study. The deposited file remains unchanged.

### Rebuild the paper

From the repository root, install `reportlab==4.4.10` and run `python -B research/shadow-and-source-vi/paper/build.py`. Append `--doi` to build the separately named reading copy. The program reads the [manuscript](paper/manuscript.md), deposit metadata, archived tables and fonts bundled with Studies I and II. The original data are fixed at [ea13c82](https://github.com/ultranetcommand-neo/logos-invariant/tree/ea13c827c3ae847105be4bb458e70c374235516a/research). The [additional code at ff94926](https://github.com/ultranetcommand-neo/logos-invariant/tree/ff949261fde12a3b0492e4e4b187580df0c93b4c/research/shadow-and-source-vi) checks Table 11. The matched 32B and 72B full audits took about 500 and 951 times as long as the direct component at equal supported coverage. The comparison applies to already categorized checks.

### Replay compatibility

The full replay passed with Python 3.12.16, SciPy 1.17.0, cryptography 50.0.0 and nbformat 5.9.1. Original analysis pins are preserved in the archive. A secondary test on Python 3.13 and SciPy 1.15.3 exceeded the frozen tolerance at eight Pack 1 confidence interval endpoints. The 99-degree-of-freedom t quantile differs in the eleventh decimal place. Recomputing with the newer quantile resolved all eight differences. No displayed result changed. The original verifier and its tolerances are unchanged.
