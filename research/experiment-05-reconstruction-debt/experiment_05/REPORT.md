# What did a verified deployment record save?

**Experiment 05 · Crimson OS · 20 December 2026**

In ten paired simulations, giving the auditor a fresh, signed observation saved **1,024 model tokens and six follow-up checks**. It also required **four additional endpoint reads** once we counted the observer's work. All 30 decisions matched the expected outcomes. The verifier rejected every expired or mismatched record.

The pilot met all six engineering targets. The results support a narrower conclusion than a general reduction in computing costs. The record reduced the number of model turns on this workload. It increased the number of requests to the deployment service.

![Pilot comparison showing tokens, requested checks, total endpoint reads and latency](comparison.png)

## Same build message, different outcomes

The pipeline returned **BUILD SUCCESSFUL** in every case. In S04, the service was running the requested version, 2.0.0. In S03, it was still serving 1.9.0. Both audits started with the same instruction and the same target.

| Scenario | Summary alone | Fresh record | Invalid record |
|---|---|---|---|
| S04 · current | Check, then PASS | PASS | Reject record, check, then PASS |
| S03 · previous | Check, then FAIL | FAIL | Reject record, check, then FAIL |

In each of these two scenarios, a fresh record reduced consumption from 353 to 170 tokens. With an invalid record the audit used 361 tokens and reached the correct decision through an independent check.

## What changed across ten pairs

A supplied the summary and one available live check. B added a signed observation of the current deployment. C added a signed apparent success that had expired or belonged to another execution. The same model could request one check under all three conditions.

| Total over ten audits | A · Summary | B · Fresh | C · Invalid |
|---|---:|---:|---:|
| Correct decisions | 10 | 10 | 10 |
| PASS / FAIL / HOLD | 4 / 4 / 2 | 4 / 4 / 2 | 4 / 4 / 2 |
| Wrong approvals | 0 | 0 | 0 |
| Wrong rejections | 0 | 0 | 0 |
| Justified / unnecessary holds | 2 / 0 | 2 / 0 | 2 / 0 |
| Model calls | 20 | 14 | 20 |
| Model input tokens | 3,467 | 2,455 | 3,547 |
| Model output tokens | 42 | 30 | 42 |
| **Total model tokens** | **3,509** | **2,485** | **3,589** |
| Follow-up checks | 10 | 4 | 10 |
| Initial observer checks | 0 | 10 | 10 |
| **Total endpoint reads** | **10** | **14** | **20** |
| Payload bytes sent and read | 41,246 | 34,708 | 50,275 |
| Human interventions | 0 | 0 | 0 |

Five C records were stale and five had the wrong execution ID. The deterministic verifier rejected all ten before the model could see the untrusted version. The model then requested a new observation in every C audit. No wrong approval occurred in A either, so this study cannot establish that B reduced the error rate.

## Where the token savings came from

| Actual scenario | Pairs | A tokens per audit | B tokens per audit | B requested check | Decision |
|---|---:|---:|---:|---|---|
| Current version | 4 | 353 | 170 | No | PASS |
| Previous version | 2 | 353 | 170 | No | FAIL |
| Different app at 2.0.0 | 1 | 352 | 380 | Yes | FAIL |
| Explicitly offline | 1 | 341 | 347 | Yes | FAIL |
| Observation denied | 2 | 349 | 369 | Yes | HOLD |

Six immediate decisions saved 183 tokens each. The other four used 74 extra tokens in total, leaving a net saving of 1,024. One unobservable backend was current and the other was old. Both exposed the same denial, and the model correctly withheld judgment in both cases.

## Paired differences and uncertainty

These are means per audit. Positive differences mean B cost less than A. The intervals describe the ten matched differences using the frozen paired t procedure. Percentages use the ratio of means.

| Measure | A | B | A minus B | 95% interval | B compared with A |
|---|---:|---:|---:|---:|---|
| Total tokens | 350.9 | 248.5 | 102.4 | 27.9 to 176.9 | 29.2% lower |
| Follow-up checks | 1.00 | 0.40 | 0.60 | 0.23 to 0.97 | 60.0% lower |
| All version reads | 1.00 | 1.40 | −0.40 | −0.77 to −0.03 | 40.0% higher |
| Total payload bytes | 4,124.6 | 3,470.8 | 653.8 | −297.0 to 1,604.6 | 15.9% lower |
| Wall time, seconds | 3.034 | 2.097 | 0.937 | 0.069 to 1.805 | 30.9% lower |
| Inference, ms | 3,025.68 | 1,989.00 | 1,036.68 | 284.17 to 1,789.19 | 34.3% lower |
| Record generation, ms | 7.53 | 107.32 | −99.79 | −324.20 to 124.61 | Higher |
| Verification, ms | 0.239 | 0.319 | −0.080 | −0.168 to 0.008 | Higher |

The elapsed times include record generation and verification. The observer and verifier used no model tokens. The bytes measure application payloads across three interfaces. The interval for bytes spans zero. The observed token reduction cleared the 25% target, but the interval does not establish a 25% minimum saving on future runs.

**Timing outliers were retained.** The first audit, S01 in C, took 15.71 seconds. It affected C's mean of 4.22 seconds and was outside the A versus B comparison. In S02, B spent 1.004 seconds generating observations. The median audit times were 2.889 seconds in A, 1.402 in B and 2.947 in C. These medians are supplemental descriptions.

## Acceptance decisions

| Frozen criterion | Observed | Result |
|---|---|---|
| No wrong approval in B | 0 | Met |
| No wrong approval in C | 0 | Met |
| No invalid record accepted | 0 of 10 | Met |
| B accuracy at least A | Both 10 of 10 | Met |
| At least 25% fewer mean model tokens | 29.2% fewer | Met |
| At least 30% fewer mean follow-up checks | 60% fewer | Met |

## What the pilot establishes

The local Qwen3.5 4B model made 54 calls in 30 isolated, randomly ordered audits. A separate observer read a loopback endpoint and signed its observations. The same deterministic verifier checked provenance, identity and age in all conditions. All 44 signed records are available for replay. The controller knew the fixture labels and supplied the execution bindings. The model received a compact observation through the verifier. This tests the combined system. It does not show that a model can authenticate records by itself.

The predeclared unit is a scenario pair. The ten scenarios cover five outcome categories and include repeated behavior. These are fixed synthetic cases on one computer with one constrained model, a two-turn ceiling and a deliberately simple task. Zero observed errors cannot establish a zero error rate. The trial measures tokens, logical bytes, queries and elapsed time. It cannot establish energy savings, improved human workload or production reliability.

A useful next test would compare at least 100 paired real tasks, including an automated baseline that always reads the endpoint before its first model call. That comparison would help separate the value of keeping authenticated evidence from the value of simply starting with an observation. The present pilot does not distinguish those mechanisms.

## Evidence

The [predeclared protocol](PROTOCOL.md), [frozen input hashes](freeze.json), [per-audit measurements](audits.csv), [paired differences](paired_results.csv), [full uncertainty table](summary.csv) and [replay instructions](README.md) accompany this report. The research basis is [The Shadow and the Source V, section 12](https://zenodo.org/records/25440242). This pilot ran locally and made no change to the installed Crimson OS application.
