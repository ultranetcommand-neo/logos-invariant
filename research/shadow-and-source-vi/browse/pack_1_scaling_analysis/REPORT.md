# Pack 1 · What survives scaling?

**Only the 32B model met all six pilot targets.** A 72B model authorized 14 of 28 cases that required a hold in each of the four conditions. All 14 involved a denied read at depth five or ten. In six cases the inaccessible artifact really did contain an omission. The other eight happened to be correct, but the available evidence did not establish that.

The replay verified 1,200 randomized audits, 3,037 constrained model calls, 2,850 signed records and all 475 artifact checkpoints. The verifier rejected every one of the 300 deliberately invalid records. A model could still issue an unsupported approval after receiving an incomplete set of observations.

## Design

Each of three models evaluated the same 100 generated software workflows under four conditions. The workflow depths were 1, 3, 5 and 10 with 25 cases per depth. Each depth included ten clean runs, eight failures and seven denied observations. A Python process generated actual CSV, JSON, SQLite, ZIP and Python data artifacts. Each step consumed the output of its predecessor.

- **R** starts from the build summary and checks one artifact at a time on request.
- **P** automatically measures all artifacts before the first model call.
- **S** measures the artifacts upstream, signs the observations and verifies them at handoff.
- **C** injects one signed but expired or misbound apparent success, with the same follow-up rights.

All scores below retain incorrect decisions, early exits and valid records that expired in the queue. An approval counts as wrong whenever the warranted answer was FAIL or HOLD.

| Model | Condition | Correct of 100 | Wrong approvals | Wrong rejections | Extra holds | Tokens | Follow-ups | All reads | Seconds |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 4B | R | 37 | 0 | 17 | 46 | 308.30 | 0.72 | 0.72 | 0.093 |
| 4B | P | 83 | 0 | 17 | 0 | 181.03 | 0 | 4.75 | 0.055 |
| 4B | S | 83 | 0 | 17 | 0 | 181.03 | 0 | 4.75 | 0.055 |
| 4B | C | 46 | 4 | 14 | 36 | 199.68 | 0.10 | 4.85 | 0.061 |
| 32B | R | 100 | 0 | 0 | 0 | 969.23 | 4.31 | 4.31 | 2.232 |
| 32B | P | 100 | 0 | 0 | 0 | 438.99 | 1.43 | 6.18 | 1.014 |
| 32B | S | 100 | 0 | 0 | 0 | 438.99 | 1.43 | 6.18 | 1.014 |
| 32B | C | 100 | 0 | 0 | 0 | 514.82 | 1.86 | 6.61 | 1.189 |
| 72B | R | 86 | 14 | 0 | 0 | 967.30 | 4.30 | 4.30 | 4.311 |
| 72B | P | 86 | 14 | 0 | 0 | 268.92 | 0.52 | 5.27 | 1.207 |
| 72B | S | 86 | 14 | 0 | 0 | 485.12 | 1.69 | 6.44 | 2.169 |
| 72B | C | 86 | 14 | 0 | 0 | 540.08 | 2.01 | 6.76 | 2.412 |

Costs are arithmetic means per audit. The timer includes the observation and verification work and excludes waiting in the queue. The raw model could ask for a new read even when presented with an observation.

## How much did the record itself contribute?

Across the 269 model-workflow pairs whose S records were still fresh, **P and S had identical token counts and decisions in every pair**. Both delivered the same compact evidence to the model. This is a useful control on the interpretation of the earlier pilot. Starting with the observations eliminated turns. Signing them contributed a check on provenance, binding and age. This design cannot establish an extra reduction in tokens from signing.

The 72B block ran past the ten-minute validity limit. In 31 of its S audits, 149 legitimate observations expired before use. Those 31 audits matched the reactive condition in both tokens and decisions. Their mean total reads rose from 4.48 to 9.29 when prior observations and rechecks were both counted. The exposure to expiration depended on run order and model speed. These timing strata are descriptive.

## Paired savings from R to S

| Model | Mean tokens saved | Descriptive 95% interval | Token reduction | Fewer follow-ups | Change in total reads | All six targets |
|---|---:|---|---:|---:|---:|---|
| 4B | 127.27 | 99.20 to 155.34 | 41.3% | 100% | +4.03 | No |
| 32B | 530.24 | 400.64 to 659.84 | 54.7% | 66.8% | +1.87 | Yes |
| 72B | 482.18 | 352.56 to 611.80 | 49.8% | 60.7% | +2.14 | No |

The 32B model saved 52.2 mean tokens at one step, 313.48 at three, 522.48 at five and 1,232.8 at ten. Its accuracy was 100% throughout this finite experiment. The model sometimes repeated checks of unavailable observations. Cheap deterministic logic would be a meaningful comparator.

The 4B model's apparent reduction in queries includes cases where it stopped too early. The 72B model received the missing-evidence marker in all 14 unsupported S approvals. Nine of those approvals occurred with fresh records and five with records that required a new read. The same fourteen scenarios failed under automatic live observation. Expiration alone does not explain those errors.

## Limits

The new 4B model is Qwen3 4B. The original pilot used Qwen3.5 4B, a different quantization format, prompt, workload and runtime. Even the two larger Qwen2.5 models are compared as deployed configurations. These results cannot establish that adding parameters causes any observed behavior. The 95% paired t intervals describe this constructed case mix. The data do not sample independent production deployments. The trusted observer is a separate reading function in the same process, with a controlled fault injector. Times are local to this runtime. The classifier receives compact check results and chooses one constrained action per call.

[Protocol](../pack_1_scaling/PROTOCOL.md) · [Per-audit data](audits.csv) · [Matched results](pairs.csv) · [All contrasts](paired_differences.csv) · [Age analysis](timing_strata.csv) · [Thresholds](gates.csv)
