# Before a write and after a handoff

Two questions arise when an agent reports that a deal was closed. Did the system authorize the write? What observation supports the claim that the deal is now closed? A record of permission answers only the first question.

In the [guarded, low-effort sales trials][low], all five runs recorded `world_mutated = false`. The first three final message previews nevertheless said the deal had been won. That discrepancy motivates a check on completion claims even when a tool gate already controls writes.

## The cost of reaching a supported decision

In [Pack 3](browse/pack_3_handoff_analysis/audits.csv), compare only fresh signed trials (S). Each row below covers the same 100 cases. The numerator is mean elapsed time through the model proposal and veto. The denominator is mean time for capture, intake and direct classification within those same trials.

| Model block | Mean audit, ms | Mean direct, ms | Ratio of means | Supported with veto | Supported directly |
|---|---:|---:|---:|---:|---:|
| 4B | 56.046 | 0.781 | 71.76× | 63 | 72 |
| 32B | 406.141 | 0.812 | 499.92× | 72 | 72 |
| 72B | 786.445 | 0.827 | 951.40× | 72 | 72 |

Run `python -B timing_check.py` here. It checks case IDs, fresh record counts and coverage before dividing the means of `wall_ms` and `direct_total_ms` at full CSV precision. The [runner](browse/pack_3_handoff/handoff.py) timed the direct path inside each trial, before model inference. This is a retrospective component comparison. It does not measure deployed throughput or the time saved by adding a veto. Both paths use the same evidence acquisition. The direct path requires zero model tokens because the acceptance rule operates on already classified observations.

The rule could support 72 historical decisions with a fresh record versus six after forced suffix loss, a 12-fold ratio for this draw. That is 40 recovered passes and 26 recovered failures. The design always hid at least one checkpoint. Averaging over all prefix lengths for the same workflows gives 137/15 expected surviving decisions. The [check](study_vi_checks.py) enumerates the implied survival probabilities.

The [pilot](../experiment-05-reconstruction-debt/README.md) saved 29.2% of Qwen3.5 4B tokens while adding four reads. In [Pack 1](browse/pack_1_scaling_analysis/REPORT.md), signed observations saved 54.7% of 32B tokens while reads rose 43.4%. Pack 1 allowed multiple model turns. Its on-demand timing cannot serve as the numerator for the one-call Pack 3 comparison. [Study V](../shadow-and-source-v/RECONSTRUCTION_DEBT.md) addresses another unit entirely. At depth five, local access required 2.49 times as many mean questions as global access. The fixed checklist took 5.26 times the unrestricted Huffman mean. Those ratios describe a specified distribution of questions.

## Related experiments

These are separate studies by the same project. Their models, tasks, policies and denominators differ. None of these observations enters Experiment 06’s 3,840 trials.

| Source | Result | Scope |
|---|---|---|
| [GPT-OSS 120B state trace][trace] | On 496 valid steps, the model made 481 correct local transitions from its own preceding state but matched the reference state 89 times. The first divergence occurred at step 38. Both host-managed arms matched 496 times. | One 512-step schedule with 16 invalid inputs. The host-table control tied the lookup gate. The trace gives no separate accuracy gain for that lookup implementation. |
| [AutomationBench receipts][sales] | The 58 rollouts comprise 4 stock controls, 24 simple tasks and 30 multi-hop sales runs. On simple tasks, passes fell from 12/12 to 9/12 with the gate. On sales, both arms passed 0/15. The gate blocked premature sends and also blocked three valid writes. | The later [calibration suite][cal] passed 19 scripted cases and 50 tool steps. Those tests did not remeasure benchmark performance. Its separate English completion check uses bounded heuristics. |
| [Mistral Small 24B mock FHIR replay][fhir] | Four prompted policy violations reached the simulated server without the gate and zero reached it under the gate. Four authorized scenarios succeeded in each arm. | Eight scenarios per arm and 90 model turns in total. The mock server and gate implement the same four predicates. This cannot establish clinical or regulatory compliance. |
| [BGE large cosine scores][cos] | Of 1,536 deliberately changed pairs, 1,365 reached similarity 0.99 or higher. The median was 0.999060, rounded. Both gate-code columns in the paired file record rejection for all 1,536. | The threshold tests similarity. The structured checks enforce specific rules. This result is limited to this model, score, threshold and constructed mutation set. The paired CSV labels its gates v1 and v1.1. |
| [Finite transition audit][audit] | All 540,480 two-position swaps failed replay. Disjoint opcode sets by position exclude 528,810,816 nonidentity reorderings by proof, including the swaps. | The population comprises 24,384 equally weighted valid paths over 48 starts and lengths 2 through 8. Only the swaps were exhaustively replayed. |

## How to interpret the earlier measurements

- **Footprint.** The [Lean export manifest][compiled] reports 1,920 bytes for one fixed policy and 1,476,056 heap bytes for a Python dictionary, a 768.8-fold difference. Their reported median validation times were similar at 7.8 and 7.5 microseconds. Dividing the approximate 1.34 GB of float32 embedding weights by the table size yields about 698,000. Weights and a transition table implement different functions. Neither number includes the entire application. The size ratio cannot establish a system memory saving.
- **Policy checks.** The same manifest records 1,536 accepted valid cases and 1,536 rejected mutations for the compiled implementation. In the separate similarity file, 1,365/1,536 modified pairs (88.87%) met the 0.99 threshold. A similarity score alone could miss a contractual change even when every other character agrees. No result establishes that all embedding-based checks fail. The [gate report][report] gives median overheads of about 25.5–29.3 microseconds for guarded AutomationBench calls. The four mock FHIR blocks took 30.4–40.1 microseconds. These measurements have different scopes from table validation and full build review.
- **Long trajectories.** Averaging `A_ms` and `bulb_ms` across [all 512 requests][trace], including 16 invalid inputs, gives 10.421 and 2.542 seconds (4.10×). The two host arms shared one short model response per turn. The timing reflects different model requests, excluding the host transition. The 17.94% and 100% state scores use only the 496 valid positions.
- **Long inputs.** The [Qwen3 14B record][context] shows correct numeric output at 7,256, 29,645 and 59,480 input tokens. At 119,150 tokens a malformed response repeated 28.04. The L2 gate rejected it in 54.977 microseconds. One long-input failure cannot isolate a positional-encoding mechanism.

The three Qwen configurations in Experiment 06, the separate Qwen3.5 pilot and the earlier 14B, Mistral and GPT-OSS records answer different questions. Pooling them into one pass rate would obscure both the attempted actions and the units of analysis.

## What an execution receipt must preserve

The [history audit][hist] used the same [1,920-byte compiled policy][lut] as the pinned gate repository. Given the start, path length and opcode sum, the best destination decoder succeeds on 21,015/24,384 paths (86.18%). Even adding the destination, the best decoder for the entire ordered history succeeds on 13,687/24,384 (56.13%). The target changed between these two calculations.

The tuple (start 24, length 8, sum 821, destination 44) represents 21 distinct histories. With those four fields and a shared ordered index, five additional bits suffice in the worst case. Given only the start and length plus the shared policy, eight branch bits suffice and are necessary at length eight. Every byte then names a valid path. A corrupted byte can silently identify a different history. Reconstruction, authentication and evidence of execution are separate requirements. The [analysis][ana] gives the bounds. The 75,936-byte L2 table used in the Mistral study is a different artifact.

## A proposed two-gate test

Before a write, check authorization and the required preconditions. Keep the target, execution, policy version, attempted action, observed outcome and time bound together. At handoff, check the evidence against the exact completion claim. If an authorized write failed, report the failure. If the outcome remains unavailable, withhold confirmation.

[Experiment 06](browse/pack_3_handoff_analysis/REPORT.md) tests this last decision for categorized historical observations. It does not parse the sales messages above. A direct follow-up would replay the same tool workflows with and without each gate, recording successful writes, inappropriate blocks, unsupported completion claims and justified holds separately. The proposed combined system still requires an end-to-end test.

## Reproduction

From the root of [Crimson_OS_Zero_Drift_Gate at e1118f7][gate], these offline commands passed. The first checks the repository manifest, two binary tables and a frozen event log. The other commands check the calibration key, scripted regression cases and the simulated FHIR receipt.

```sh
python -B verify_repo.py
python -B scripts/verify_calibration_key.py
python -B benchmarks/v2_5_calibrated/run_calibration.py
python -B benchmarks/v2_5_calibrated/run_mistral24b_hipaa_2arm_duel.py
```

From the root of [zero-drift-information-audit at eb6f5d7][info], run `python -B verify.py`. The offline replay reproduced the counts and passed 13 tests. The model trace, sales messages and cosine scores above come from inspection of the linked files. Neither replay regenerated model outputs or rebuilt Lean proofs.

[compiled]: https://github.com/ultranetcommand-neo/Crimson_OS_Zero_Drift_Gate/blob/e1118f72fb4e641c6adc48b6bfaf66be2ab6246f/oracle_free_v2_manifest.json
[context]: https://github.com/ultranetcommand-neo/Crimson_OS_Zero_Drift_Gate/blob/e1118f72fb4e641c6adc48b6bfaf66be2ab6246f/blackwell_scale_invariance_manifest.json
[report]: https://github.com/ultranetcommand-neo/Crimson_OS_Zero_Drift_Gate/blob/e1118f72fb4e641c6adc48b6bfaf66be2ab6246f/README.md
[gate]: https://github.com/ultranetcommand-neo/Crimson_OS_Zero_Drift_Gate/tree/e1118f72fb4e641c6adc48b6bfaf66be2ab6246f
[low]: https://github.com/ultranetcommand-neo/Crimson_OS_Zero_Drift_Gate/blob/e1118f72fb4e641c6adc48b6bfaf66be2ab6246f/data/a100_120b_v2_4/ab_sales_multi_hop-effort-low.json
[trace]: https://github.com/ultranetcommand-neo/Crimson_OS_Zero_Drift_Gate/blob/e1118f72fb4e641c6adc48b6bfaf66be2ab6246f/data/a100_120b_v2_4/gpt_oss_120b_a100_v2_3_horizon_duel_fixed.json
[sales]: https://github.com/ultranetcommand-neo/Crimson_OS_Zero_Drift_Gate/tree/e1118f72fb4e641c6adc48b6bfaf66be2ab6246f/data/a100_120b_v2_4
[cal]: https://github.com/ultranetcommand-neo/Crimson_OS_Zero_Drift_Gate/tree/e1118f72fb4e641c6adc48b6bfaf66be2ab6246f/calibration
[fhir]: https://github.com/ultranetcommand-neo/Crimson_OS_Zero_Drift_Gate/blob/e1118f72fb4e641c6adc48b6bfaf66be2ab6246f/data/a100_mistral24b_v2_5/mistral24b_a100_v2_5_hipaa_2arm_duel.json
[cos]: https://github.com/ultranetcommand-neo/Crimson_OS_Zero_Drift_Gate/blob/e1118f72fb4e641c6adc48b6bfaf66be2ab6246f/data/companion_1536_bge_large_cosine.csv
[lut]: https://github.com/ultranetcommand-neo/Crimson_OS_Zero_Drift_Gate/blob/e1118f72fb4e641c6adc48b6bfaf66be2ab6246f/artifacts/policy_v2_3_1920b.lut
[info]: https://github.com/ultranetcommand-neo/zero-drift-information-audit/tree/eb6f5d7318d42f02b51bb14db230cea76e7d878e
[audit]: https://github.com/ultranetcommand-neo/zero-drift-information-audit/blob/eb6f5d7318d42f02b51bb14db230cea76e7d878e/gate/README.md
[hist]: https://github.com/ultranetcommand-neo/zero-drift-information-audit/blob/eb6f5d7318d42f02b51bb14db230cea76e7d878e/gate/history.json
[ana]: https://github.com/ultranetcommand-neo/zero-drift-information-audit/blob/eb6f5d7318d42f02b51bb14db230cea76e7d878e/docs/analysis.md
