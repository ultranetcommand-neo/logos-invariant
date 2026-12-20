# Experiment 05 · Reconstruction debt in a simulated deployment

Matthew Scott Gibson · 20 December 2026

[Full pilot ZIP](experiment_05.zip) · [Report](experiment_05/REPORT.md) · [Protocol](experiment_05/PROTOCOL.md) · [Internal review](experiment_05/REVIEW.md) · [Audit rows](experiment_05/audits.csv) · [Paired differences](experiment_05/paired_results.csv) · [Offline verifier](experiment_05/verify_results.py)

This pilot tested the paired comparison proposed in [Study V, §12](../shadow-and-source-v/The_Shadow_and_the_Source_V.pdf#page=13). Ten simulated deployments each reported BUILD SUCCESSFUL. A local Qwen3.5 4B reviewer received authorized access and either a summary alone (A), a fresh signed observation (B), or an expired or misbound observation (C). Each scenario could trigger one follow-up read.

| Across ten audits | A | B | C |
|---|---:|---:|---:|
| Correct decisions | 10 | 10 | 10 |
| Tokens | 3,509 | 2,485 | 3,589 |
| Follow-ups | 10 | 4 | 10 |
| Endpoint reads, including capture | 10 | 14 | 20 |

The original archive supersedes the preliminary [reported aggregates](reported_aggregates.csv). Offline replay confirmed 30 audits, 44 signed observations and 10 rejected controls. The first slow trial was retained. Each arm gave four passes, four failures and two justified holds. Between A and B, tokens fell 29.2% and follow-ups fell 60%, while total endpoint reads rose 40%. No energy or human workload was measured.

The [full evidence folder](experiment_05/) includes raw logs. With Python 3.12 and cryptography installed, change into it and run `python -B verify_results.py`. The original ZIP has SHA-256 `4ef7de720a40eb3ebe0b4bf1884ae6c2ce7e171c333e4b5674c40c72e6dd505c`. The verification is an internal consistency check on archived measurements. [Experiment 06](../shadow-and-source-vi/README.md) adds a proactive live baseline and keeps the pilot separate.
