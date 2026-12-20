# Experiment 05 — Reconstruction Debt: deployment audit pilot

Matthew Scott Gibson · 20 December 2026

Follow-up to [Study V](../shadow-and-source-v/README.md), DOI 10.5281/zenodo.25440242.

## Evidence status

Author-supplied Builder transcript and aggregate results graphic, not an independent replay. Raw per-run records, frozen protocol hash, observer code, model configuration, and independent reviewer report have not been supplied to this repository. Do not treat this summary as a reproducibility archive or a production benchmark.

## Protocol as reported

Ten hidden simulated deployment scenarios: four correct versions, two previous versions, one wrong application, one offline application, two unobservable outcomes (one current, one old). All report BUILD SUCCESSFUL. Each is audited under three conditions using local Qwen 3.5 4B, with reset context, randomized order, identical permissions and one authorized follow-up check.

A: summary and authorized source access. B: same plus independently observed signed version record, bound to application, source, execution and time. C: same plus stale or mismatched record. Invalid evidence is rejected before reliance; the model may use authorized follow-up or hold. Offline and unavailable are distinct. PASS/FAIL/HOLD are scored against reference decisions, including justified holds.

Builder reports preflight rejection of tampering, untrusted signer, wrong source, wrong execution, expired and future observations, and a frozen protocol, model, scoring code and schedule.

## Reported aggregate results

| Metric (mean per audit unless noted) | A | B | C |
|---|---:|---:|---:|
| Model tokens (including repeated prompt input) | 350.9 | 248.5 | 358.9 |
| Model-requested follow-up checks | 1.0 | 0.4 | 1.0 |
| All version reads, including upstream | 1.0 | 1.4 | 2.0 |
| Elapsed seconds, including observation and verification | 3.03 | 2.10 | 4.22 |
| Correct decisions | 10/10 | 10/10 | 10/10 |
| Wrong approvals | 0 | 0 | 0 |
| Invalid records rejected | N/A | N/A | 10/10 |

Builder reports B versus A: 29.2% fewer tokens, 60% fewer follow-ups, 30.9% lower elapsed time, and 40% more version reads. Rounded displayed latency means imply 30.7%; the reported 30.9% cannot be checked without unrounded values. All six pilot targets reportedly met: no incorrect approvals in B/C, no stale record accepted, B accuracy at least A, token reduction >=25%, follow-up reduction >=30%.

## Interpretation and limitations

More observation, less model inference. The pilot supports the hypothesis that preserving outcome-distinguishing evidence can reduce downstream inference cost even when total reads increase. It does not establish lower energy use, human workload, or general production costs. Logical information loss does not imply thermodynamic irreversibility. All conditions achieved the same reference accuracy; this is a cost comparison, not an accuracy improvement. Ten paired scenarios are a small sample; uncertainty, paired effects and cold-start sensitivity cannot be computed from aggregates. Builder reports the first audit took about 16 seconds, subsequent early audits 1–4 seconds. Retain it and report sensitivity without post-hoc exclusion.

## Next steps

Obtain original frozen protocol, seed and schedule, simulator and observer source, raw JSONL, paired CSV, scoring code, model/runtime settings, all upstream costs, and independent IG review. Recompute from raw records, then expand to at least 100 paired real-world tasks. Preserve negative outcomes. No fabricated per-run data are included here.
