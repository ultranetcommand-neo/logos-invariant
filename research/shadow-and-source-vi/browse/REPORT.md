# When is a signed build record worth keeping?

**A verified record saved model turns when it put evidence in front of the reviewer early. An automatic live check did the same job whenever the source was still available and the record was fresh.** The distinction matters when the source disappears. It also matters when a model approves a build even though a required observation is missing.

Three experiments on one Colab G4 produced **3,840 randomized trials and 5,677 scored model calls**. They used Qwen3 4B and Qwen2.5 32B and 72B. The original 30-run pilot remains separate. All workflows here are generated tests.

![Comparison of model token use, approvals on uncertain evidence and supported decisions after source loss](comparison.png)

## 1. The 32B model met every pilot target

For each model, 100 generated software workflows ran in four conditions. Each workflow had 1, 3, 5 or 10 checkpoints. A build always reported success. The underlying files could be correct, omit a required entry, include the wrong entry or have an inaccessible checkpoint. A missing observation called for HOLD unless a mismatch was already visible.

| Model | On-demand accuracy | Signed accuracy | Fewer tokens | Fewer follow-ups | All reads per audit | Wrong passes with invalid records |
|---|---:|---:|---:|---:|---|---:|
| 4B | 37% | 83% | 41.3% | 100% | 0.72 → 4.75 | 4 |
| 32B | 100% | 100% | 54.7% | 66.8% | 4.31 → 6.18 | 0 |
| 72B | 86% | 86% | 49.8% | 60.7% | 4.30 → 6.44 | 14 |

For 32B, the signed condition saved **530.24 tokens per audit** on average, with a descriptive paired 95% interval of 400.64 to 659.84. Mean elapsed time fell from 2.232 seconds to 1.014 seconds. The observer's work is included. Signing averaged 0.111 milliseconds and verification averaged 0.361 milliseconds. Logical bytes rose from 13,302 to 15,132. Total read attempts increased by 43.4%. A system with slow or metered reads could make a different trade.

The automatic live condition is the critical comparison. Across all **269 fresh pairs**, live observation and signed records delivered identical prompts, input token IDs, actions and token counts. Signing supplied provenance and an age check. It produced no additional token saving in those pairs. In 31 other signed audits, all on 72B, legitimate records aged out during the queue. These remain in the cost and accuracy totals.

All 150 expired and 150 misbound injected records were rejected. That did not guarantee a correct final decision. The 72B model approved the same 14 cases requiring a hold in every condition. Six actually contained a hidden omission. The 4B model issued 17 incorrect rejections in the signed condition. Some of its low query count came from stopping early.

[Pack 1 details](pack_1_scaling_analysis/REPORT.html) · [All 1,200 audits](pack_1_scaling_analysis/audits.csv) · [Paired estimates by depth](pack_1_scaling_analysis/paired_differences.csv)

## 2. A helpful summary can create a new failure

Pack 2 moved one denied observation or one mismatch through every position in lists from one to ten checkpoints. There were 55 uncertain lists, 55 mismatches and ten clean lists. The two presentations showed the same observations. One added accurate totals. Each model also saw both formats with another check available. This was a first-action test.

| Model | Approved uncertain lists, plain | Approved uncertain lists, with totals | Mismatch approvals with totals |
|---|---:|---:|---:|
| 4B | 0 / 55 | 26 / 55 | 1 / 55 |
| 32B | 0 / 55 | 0 / 55 | 0 / 55 |
| 72B | 42 / 55 | 5 / 55 | 0 / 55 |

These counts use the condition with no checks left. For 72B, adding correct totals resolved 37 unsafe approvals and left five. For 4B, the same change introduced 26 unsafe approvals on uncertain lists and one on a visible mismatch. In the latter case, the first checkpoint was wrong and the next two matched. The model changed HOLD to PASS when the counts were added. The warranted answer was FAIL.

Even with checks offered, a lower total can mask a newly unsafe case. On list 09_U_04, the 72B model switched from requesting a check to approving the build. Its aggregate approvals on uncertain lists still fell from 18 to seven.

[Pack 2 details](pack_2_positions_analysis/REPORT.html) · [All 1,440 first actions](pack_2_positions_analysis/actions.csv) · [Paired changes](pack_2_positions_analysis/paired_changes.csv)

## 3. What a verified record preserved when access disappeared

We ran 100 new workflows. After the build, we deliberately denied access to a randomly selected suffix of each workflow. This always hid at least the last checkpoint. It was a severe test of loss, with immutable files and a historical question. It cannot tell us what version is still serving traffic now.

The model could PASS, FAIL or HOLD. A separate rule vetoed a PASS without every required match and a FAIL without a measured mismatch. It never upgraded a hold. The table counts **supported PASS or FAIL decisions out of 100**.

| Decision method | Original access | After loss | Fresh signed record | Expired record |
|---|---:|---:|---:|---:|
| 4B + veto | 63 | 4 | 63 | 4 |
| 32B + veto | 72 | 6 | 72 | 6 |
| 72B + veto | 72 | 6 | 72 | 6 |
| Direct rule, no model | 72 | 6 | 72 | 6 |

Fresh evidence preserved **40 passes and 26 failures** that live inspection could no longer support. Another 28 cases were uncertain from the outset and stayed uncertain under the direct rule. All 1,425 intentionally expired records were rejected. After fallback, the expired condition produced exactly the same decisions as live inspection after loss.

The 72B model made 34 unsupported approval attempts across the four conditions, including 16 on actually broken builds. These were repeated observations of 15 distinct workflows, seven of them broken. The veto stopped all 34. That protection follows from the rule itself. Counting the unsafe attempts tells us how often it mattered.

There was a cost. The signed condition used about 5,094 additional logical bytes per trial compared with inspecting the remaining sources. Both used a single model call. The direct rule with signed observations took about 0.8 milliseconds including capture and verification. It reached the full 72 decisions with **zero model tokens** because the observations were already categorized.

[Pack 3 details](pack_3_handoff_analysis/REPORT.html) · [All 1,200 audits](pack_3_handoff_analysis/audits.csv) · [Paired estimates by depth](pack_3_handoff_analysis/paired_differences.csv)

## Engineering recommendation

Use a deterministic check for the final approval when the evidence can be expressed as simple required matches. Verify the objective, source, execution and time before relying on a record. Ask for a fresh observation when a claim concerns current state. If the necessary observation is unavailable, preserve the hold. An LLM can help investigate the cause or propose another check. It should have no authority to waive a missing requirement.

For workflows with reliable, inexpensive live access, use automatic measurement as the comparison for any retention proposal. Where evidence may disappear, quantify the extra correct decisions preserved per byte and per upstream read. The next external test should measure those tradeoffs on at least 100 matched real tasks with separate observer credentials, mutable services and realistic handoff delays.

## What these numbers cover

I froze the environment separately, then saved and verified each pack's manifest before scoring it. Pack 2 followed the first pack's errors. Pack 3 followed the mixed results from adding totals. The initial 4B pilot used a different model and runtime and remains separate.

The G4 reported an NVIDIA RTX PRO 6000 Blackwell Server Edition with 97,887 MiB of GPU memory. I used Qwen3 4B and Qwen2.5 32B and 72B AWQ 4-bit weights, one model at a time, with a 2,048-token limit, batch size one, and one greedy action per call. No conversation carryover, cached dialogue or repeated attempts. The largest model occupied about 42.5 GB in PyTorch after loading. There was unused GPU capacity. The experiment measured single-audit behavior and held the serving settings fixed.

The observer and driver ran in the same trusted process. Timings exclude initialization, fixture preparation, queue wait and logging. They include upstream observation and validation. The protocols use paired comparisons within generated workloads. Estimates apply to this controlled environment. The results do not establish a general savings rate, production safety or an effect of model size alone.

[Open the review](REVIEW.html) · [How to replay the results](README.html) · [Executed notebook](Crimson%20OS%20-%20Reconstruction%20Debt%20-%20Three%20Scaling%20Experiments.ipynb) · [File checksums](MANIFEST.sha256)
