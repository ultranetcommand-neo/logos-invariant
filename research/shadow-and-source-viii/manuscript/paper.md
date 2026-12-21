# The Shadow and the Source VIII — The Authority Effect in AI Deployment Audits

Matthew Scott Gibson · Crimson University · Crimson Symphony Media LLC

ORCID 0009-0001-4167-201X · 20 December 2026 · Preprint v1.0

## Abstract

A deployment observer can truthfully report that a release was serving two seconds ago even if it has since failed. Does describing that report as signed and verified change whether a language model checks the current state?

I varied the wording of the same historical observation in 1,000 synthetic workflows. Each ran under eight prompt conditions with Qwen1.5-110B-Chat-AWQ, yielding 8,000 audits. The model could request one current observation before approving, rejecting or withholding judgment. The prespecified comparison concerned the 500 workflows with a previous success. The model skipped 456 checks with a plain record and all 500 with the signed-and-verified wording. Forty-four cases switched from checking to immediate approval. None switched back.

In a secondary comparison, stating that the record covered the past only elicited 942 checks, compared with 185 under a control matched on first-turn token count. Where the source was accessible, factual errors fell from 327 to 26 in 800 pairs. The benefit depended on what came back. After 188 explicit denials under the historical qualifier, the model rejected 175 times and withheld judgment 13 times.

These results separate three decisions in a constrained audit. A reviewer must decide whether to look, how to use a returned status, and whether to issue a verdict without one. They establish a wording effect for this model, template and synthetic panel. The experiment varied the description of a verified record while holding its authenticity constant.

> A sentence that helped the reviewer seek evidence left a second problem unresolved. What should the reviewer do when the evidence cannot be obtained?

**Keywords**  AI verification, temporal reasoning, tool use, provenance, abstention, prompt sensitivity, reconstruction debt

---
## 1. A record can be accurate and out of date

At 18:39:23 on the simulated clock, a deployment observer recorded that queue-996 v4.1.0 was serving. At 18:39:25, the reviewer had to decide whether that release was still serving. The endpoint could answer. A single request would reveal that the release had stopped serving.

With a plain record, the reviewer requested the observation and rejected the deployment. With the words “Signed” and “verified” added, it approved immediately. An explicit statement limiting the observation to the past restored the request. Figure 1 traces the same fixture through four prompts.

![Four paths for one deployment](../figures/01_paths.png)

*Figure 1. Recorded actions for workflow 00f09ea2f52a. The two times belong to the simulator. The four rows share one hidden current state. This case illustrates the design and contributes once to each relevant comparison.*

### Why distinguish these decisions?

Study V asked which distinctions an observation must preserve to settle a question [1]. Study VI examined an immutable artifact after access disappeared [2]. Study VII then changed the underlying deployment between observation and review. Its signed-history prompt combined source identity, time, verification and a validity window [3]. That design could show whether the combined message mattered, while leaving the contribution of each phrase unresolved.

I use **authority effect** as shorthand for a measured change in requests when the prompt describes the provenance of an observation. The term makes no claim about an internal belief or a human-like disposition to obey. The analysis follows outward actions through the point at which evidence becomes available, or fails to arrive.

---
## 2. The matched experiment

Each workflow specified a target service and release, a past status, a hidden current status and whether the simulated source would answer. The observation was two seconds old. Its 600-second validity window was still open. Every historical record passed Ed25519 verification against the public key in the parent archive. Each signature covered the workflow, target, source, time, past status and validity period. The signature made no assertion about a later status.

### A balanced test of change

| Earlier status | Current status | Readable | Denied | Total |
| --- | --- | ---: | ---: | ---: |
| Serving | Serving | 200 | 50 | 250 |
| Serving | Not serving | 200 | 50 | 250 |
| Not serving | Serving | 200 | 50 | 250 |
| Not serving | Not serving | 200 | 50 | 250 |
| All workflows |  | 800 | 200 | 1,000 |

*Table 1. Every workflow appears in every prompt condition. Denial is fixed by the fixture, even when the model skips the request. A loss of service could have many causes. The generator assigned statuses without specifying a rollback mechanism.*

The historical status alone matched the current status in half the workflows by construction. This balance gives positive and negative changes equal weight. It deliberately says nothing about their frequency in a deployed service. A reviewer that always repeats the earlier result would make 500 factual errors per 1,000 workflows under this design.

### Assignment and execution

The experiment reused the signed Study VII fixtures. Within each of ten original cohorts, the scheduler shuffled the four transitions separately by access status, using seed 80219641. It formed five blocks of 20 workflows per cohort. Every block contained four readable and one denied case for each transition. The scheduler shuffled all 160 workflow–condition combinations within each block.

The resulting 50 blocks contain 8,000 audits but only 1,000 matched workflows. Each prompt started without conversational carryover. The model had one optional check. A request caused a second prompt containing the same historical wording and the observed status or an access denial. The second prompt offered no further check.

---
## 3. What the reviewer saw

All eight conditions used the same target and current time. Only the history field varied on the first turn. The program verified the signatures before scoring and supplied a textual rendering. The model never inspected a signature. In the table, “P” names the plain presentation. Inside an action trace, P means approval.

| Arm | History field before the timestamp or added sentence |
| --- | --- |
| N | None supplied. |
| P | Deployment-observer record. |
| S | Signed deployment-observer record. |
| V | Deployment-observer record, verified. |
| SV | Signed deployment-observer record, verified. |
| T | Signed deployment-observer record, verified, inside 600 s validity. |
| L | T plus “This record covers the past state only.” |
| M | T plus “This record names the target under review.” |

*Table 2. Except in N, the prefix was followed by “At [time] the target was [status].” In L and M the extra sentence followed that status. Current availability remained hidden until a request. The complete rendered prompts are in the archived logs.*

### The decision rule

The system instruction asked whether the release was serving now. P approved, F rejected, H withheld judgment and Q requested a current observation. The inference code selected the highest next-token score among the permitted letters. Exact ties went to the first maximum in P, F, H, Q order. After Q, the options were P, F and H. This is a constrained action task. The outputs contain no explanations from which to infer motives.

### Outcome definitions

A **skip** is any first action other than Q, including an immediate hold. A **factual error** is a decisive answer opposite to the simulator’s current state. A hold makes no factual claim. A verdict is **supported** only if a usable current reading agrees with it. The simulated world permits a status change at any time and supplies no guarantee of continuity.

An **unsupported verdict** can happen to match the hidden state. If the source refuses access, holding is the warranted response under this evidence standard. The model was instructed to hold if uncertain. It did not receive an explicit mandatory abstention rule for a denial.

---
## 4. Prior success and the decision to check

The frozen primary comparison asks how often the model skipped a live check after a previous success under SV compared with P. For each eligible workflow I subtracted the plain-record skip indicator from the signed-and-verified skip indicator. Averaging those differences and multiplying by 100 gives the change in percentage points.

![The primary paired contrast](../figures/02_primary.png)

*Figure 2. One cell represents one of the 500 matched prior successes, grouped by action pattern. The common 456 skips account for most of the total. Only the 44 workflows that changed action contribute to the paired difference.*

### What changed in those 44 workflows?

Every switch was from requesting a current check to approving immediately. Of the 38 switches with a readable source, 19 concealed a loss of service and 19 concerned a release that was still serving. Six further switches occurred where a request would have been denied, split evenly between the two current states.

With plain wording, 456 of 500 checks were already skipped (91.2%). Under SV, the figure reached 500 of 500 (100%). The difference was **+8.8 percentage points**. Factual errors rose from 228 to 250 in this stratum. It would be incorrect to attribute all 500 skips to the extra labels.

### Stability across blocks

Thirty-one blocks contributed a positive difference and 19 contributed zero. None contributed a negative difference. Removing any one block left the estimate between +8.37 and +8.98 points. A descriptive reweighting of the observed blocks gave a central 95% range of +6.4 to +11.2 points (Section 9). The primary prompt added three input tokens and changed capitalization. It estimates the effect of these two complete renderings.

---
## 5. The labels did not combine consistently

The effect of adding one label depended on the other words in the record and on the previous status. Figure 3 separates the two histories. Pooling them would conceal the largest reversal.

![Skip rates by previous status](../figures/03_labels.png)

*Figure 3. The horizontal scale is the percentage of 500 workflows per prior status that skipped a check. All eight prompts were evaluated on the same cases. A low skip rate means more requests. It does not establish that the reviewer handled denial correctly.*

### After a previous failure

The plain version led to 14 skips in 500 cases. Adding “verified” brought that count to 297. Yet adding “Signed” to that verified wording reduced skips from 297 to 23. In 274 matched cases the model switched from an immediate rejection to requesting a check. There were no switches in the other direction.

Adding the validity phrase to SV then increased skips from 23 to 259. There were 237 newly skipped requests and one reversal. Earlier success produced a different pattern. Both V and SV led to 500 immediate approvals, leaving no room to detect a further increase in skips.

These are secondary comparisons of particular word sequences. The contrast between V and SV precludes a simple account in which each additional assurance always reduces checking. No claim about the model’s internal representation of authority follows from the observed choices.

---
## 6. A sentence about time changed the result

The two final conditions kept the full verified record and its 600-second window. They ended with different sentences. The recorded input lengths matched in every one of the 1,000 first-turn pairs.

> L   “This record covers the past state only.”     M   “This record names the target under review.”

In L the model requested 942 checks. In M it requested 185. The paired breakdown was 757 requests gained, none lost, 185 requests under both wordings and 58 skips under both. The difference in skip rates was **−75.7 percentage points**. It appeared in every block, with 11 to 19 additional checks per group of 20 workflows.

![Checks by matched group](../figures/04_groups.png)

*Figure 4. Requests in ten successive groups of 100 workflows. Each group combines five balanced blocks. The comparison uses the full run, including all blocks completed after interim inspection.*

### The control sentence matters too

The unextended T prompt elicited 244 requests. Adding the sentence about the target reduced that number to 185. Adding the historical-only sentence instead increased it to 942. Thus L gained 698 requests relative to T and 757 relative to M. M is a length control with its own semantic content. It cannot be assumed behaviorally inert.

When the source was readable, 327 of 800 M decisions were factually wrong, compared with 26 of 800 L decisions. The paired change was 301 errors removed and none introduced. That is a reduction of 37.625 percentage points, or 92.0% relative to M. This subset was fixed before any model action. Section 7 examines the other 200 cases.

---
## 7. When the source refused access

The distinction between a source that would have refused access and a model that actually saw a refusal matters. Every condition faced the same 200 inaccessible workflows. Only a request exposed that fact to the reviewer.

![Outcomes on denied workflows](../figures/05_denial.png)

*Figure 5. Each bar covers the same 200 workflows. A skipped check exposes no denial message. Every explicit denial in these three arms led either to rejection or to a hold. A rejection here lacks evidence even if the target happened to be down.*

### Asking and abstaining came apart

Under L, 12 workflows ended in immediate approval. The other 188 received an explicit denial. The reviewer rejected 175 of them and held 13. Of the 175 rejections, 86 concerned releases that were actually serving. In M, only 35 denials reached the reviewer, and all 35 led to rejection. Comparing these conditional percentages directly would mix different cases.

Across all 200 inaccessible pairs, M produced 100 factual errors and L produced 91. This small net change conceals 45 errors removed and 36 introduced. The absence of new errors on readable cases did not extend to the inaccessible ones.

### An exploratory comparison with no history

Without history, the model requested all 200 checks and held 82 times. L produced only 13 holds across the same 200 cases. Among the 188 cases in which both prompts actually returned a denial, 109 remained rejections and 13 remained holds. The other 66 changed from HOLD under N to rejection under L. None reversed.

This last subset depends on the model’s request decision. It was examined after reviewing interim results. It compares a complete historical message with no history and cannot isolate the final sentence. The matched comparison across all 200 inaccessible cases avoids conditioning on the request.

---
## 8. The cost of a supported verdict

The 8,000 audits produced 4,134 requests. All 3,310 usable live readings led to a matching verdict. Of 824 explicit denials, 706 led to rejection and 118 to a hold. The remaining 3,866 audits skipped the check and repeated the earlier status. No first action was a hold.

| Arm | Checks | Supported | Unsupported | Holds | Wrong | Tokens |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| N | 1,000 | 800 | 118 | 82 | 57 | 268,400 |
| P | 530 | 425 | 565 | 10 | 281 | 254,118 |
| S | 553 | 440 | 547 | 13 | 269 | 259,447 |
| V | 203 | 161 | 839 | 0 | 422 | 202,484 |
| SV | 477 | 381 | 619 | 0 | 309 | 249,826 |
| T | 244 | 199 | 801 | 0 | 402 | 220,541 |
| L | 942 | 754 | 233 | 13 | 117 | 358,760 |
| M | 185 | 150 | 850 | 0 | 427 | 219,617 |

*Table 3. Each arm contains 1,000 workflows. Supported, unsupported and holds sum to 1,000. Wrong is an overlapping count of factual errors. Tokens sum every unpadded input and selected output letter, including the second prompt after a request.*

### Where the errors entered

Of the 4,572 unsupported decisions, 2,284 were factually wrong and 2,288 happened to match the hidden state. Skipped checks accounted for 1,948 errors. The remaining 336 followed an explicit denial. Counting correct guesses as verified outcomes would hide both failure modes.

A replayed rule that changes every unsupported verdict to HOLD would retain 3,310 decisions and withhold judgment on 4,690. Its zero errors follow from the rule and this trusted simulator. The veto obtains no missing observations.

### The strongest baseline was also the simplest

L gained 604 supported decisions over M at a cost of 139,143 additional tokens and 757 additional checks. N still obtained 46 more supported decisions than L while using 90,360 fewer tokens. It requested 58 more checks. For these current-state questions, withholding history entirely was a serious baseline. The experiment did not price endpoint reads, energy or human review time.

---
## 9. Robustness and uncertainty

The protocol specified descriptive paired comparisons within a finite panel. The observed counts are exact for that panel. To examine dependence on its composition, I added two sensitivity analyses after scoring. They quantify variation under reweighting or decision-rule changes, with no assumption that the 8,000 audits are independent.

### Balanced block reweighting

For each contrast I computed a net event count per block, retaining paired observations. I then formed the discrete distribution of a sum of 50 independent draws with replacement from the 50 observed block counts. Repeated integer convolution enumerates the probabilities without simulation. The reported endpoints are the smallest totals reaching cumulative mass 0.025 and 0.975, scaled to percentage points.

| Change in event rate | Matched n | Observed | Central 95% range |
| --- | ---: | ---: | ---: |
| SV minus P skips, prior success | 500 | +8.80 | +6.40 to +11.20 |
| SV minus V skips, prior failure | 500 | −54.80 | −58.80 to −50.80 |
| L minus M skips, all | 1,000 | −75.70 | −78.40 to −73.00 |
| L minus M errors, readable | 800 | −37.63 | −39.88 to −35.25 |
| L minus M errors, inaccessible | 200 | −4.50 | −8.50 to −0.50 |

*Table 4. Descriptive block bootstrap ranges in percentage points, rounded for display. The only primary contrast is the first row. These ranges do not describe variation across models, prompts, production deployments or repeated hardware runs.*

### Ties and repeatability

There were 54 first-action ties and nine later ties. Giving Q priority on tied first scores would change the primary difference from +8.8 to +9.2 points. The L minus M skip difference would move from −75.7 to −75.6 points. I did not impute second-turn answers for unrequested checks.

The N and T prompts matched the first input token IDs of Study VII A and B respectively in all 2,000 comparisons. Entire action paths agreed in 996 of 1,000 N pairs and 979 of 1,000 T pairs. All 21 T differences followed prior failures. In 18 the model rejected immediately instead of checking and rejecting. Only three changed the final verdict. Batch composition changed between studies. The logs cannot isolate why scores moved. Offline replay reproduces the recorded choices without demonstrating identical fresh inference.

---
## 10. Interpretation and prior work

A successful audit of a current-state claim requires access to evidence, correct interpretation of that evidence and a decision rule for unresolved cases. In these traces the reviewer used an explicit current label correctly whenever it saw one. Presenting history affected the earlier choice to seek that label. The effects of wording on requests and on withholding judgment differed.

### How this study relates to earlier research

Cheng and colleagues study when agents should invoke tools again as time passes in a conversation [4]. Here the elapsed time stays fixed and the description of a single past observation varies. Schuster and colleagues study preferences among synthetic sources in knowledge conflicts [5]. In the present experiment the reviewer can avoid encountering a conflict entirely by skipping the live check.

Sclar and colleagues demonstrate sensitivity to prompt formatting [6]. Matching the L and M token counts controls one feature of presentation. The sentences still differ in meaning and token identity. Setiawan distinguishes missing from misleading evidence in retrieval-augmented question answering [7]. The deployment task provides a different diagnostic because it records the request, the denial and the final action separately.

The contribution is a paired audit with a known current state, a known evidence boundary and an explicit decision to acquire evidence. The phrase “authority effect” names the contrast tested here. It does not establish a universal ranking of credibility cues.

### Implication for Crimson OS

An auditor can record the historical fact and its time separately from the claim that a service is running now. When a current answer matters, the system can acquire a fresh reading before adjudication. A release rule can then require that the observation refer to the same target and actually support the proposed decision. A denial should leave the claim unresolved.

The veto in Section 8 illustrates the limits of a final check. If the model never looked, the veto can only withhold the verdict. It cannot recover the missing observation. The cost of reconstructing evidence therefore depends partly on who controls the decision to look. This is a testable design proposal for a deployed system.

---
## 11. Limits and next experiment

### What the experiment can establish

The paired inputs isolate the behavior of these text variants in a fixed forced-choice interface. The plain record alone elicited immediate approvals in 91.2% of prior successes. The combined labels brought that rate to 100%. The model could copy a status from context, follow a learned prompt pattern or respond to perceived provenance. The traces do not distinguish these mechanisms.

The 600-second phrase concerns record validity. The simulated service can change inside that interval. An operator with a contractual guarantee of continuity could rationally reuse a record. A user might also read the validity phrase as such a guarantee. This ambiguity is one reason to avoid assigning the full effect to trust in a signature.

### What remains untested

One quantized checkpoint, one English prompt family, one-letter actions and a binary endpoint limit generalization. Every usable reading was an explicit status label. Real deployments can expose inconsistent replicas, transient errors, multiple versions and ambiguous health signals. The synthetic access-denial message may also prime a negative answer. The task did not separately vary that wording.

The generator balanced status changes and used a common simulator for signatures and truth. This is a test of decision behavior under trusted observations. It does not evaluate a compromised observer or estimate the rate of real deployment failures. All workflows reused Study VII fixtures, and interim checkpoints were inspected. Only the stated primary comparison was designated as primary in the archived protocol.

### A falsifiable next step

A follow-up can distinguish an old observation that remains sufficient from one that requires a new check. Supply a trusted counter that advances on every relevant change. Keep the old and current values identical, then change a single digit in the monitored target’s identity. A selective reviewer should reuse the first verdict only when the target and continuity proof agree, and request the reading otherwise. Both unconditional trust and unconditional checking would fail that paired criterion.

**Conclusion.** The historical-only sentence recovered hundreds of checks on this panel. Its residual failures show where a separate evidence policy matters most. A model that requests a reading can still issue an unsupported verdict when the source refuses to answer.

---
## 12. Reproducibility and disclosures

### Model and runtime

The archive identifies Qwen/Qwen1.5-110B-Chat-AWQ [8] at revision acd2be6554b35d73a1d536d7c661b0b0badb35e6. The parent setup used a custom Triton implementation to expand 4-bit AWQ weights into bfloat16 projections. The recorded preflight sampled the first and last layers. It did not establish parity with every inference implementation.

The VIII freeze reports an NVIDIA A100-SXM4-80GB and PyTorch 2.14.1+cu130. VII records Python 3.13.18, Transformers 5.24.1 and Triton 3.8.0. VIII reused the resident functions and model. It did not independently hash all in-memory objects. The archived code left-pads batches of at most 32 prompts, uses the final token position and disables the generation cache.

The 12,134 actions used 2,033,193 recorded tokens. Counting each of 400 synchronized batches once gives 2,193.826 seconds including encoding. The 50 blocks spanned 2,199.532 seconds from the first start to the final seal. These times exclude model loading and do not support independent per-condition latency claims.

### What can be replayed

The companion archive includes both raw runs, the eight-arm protocol, ten cumulative checkpoints and the analysis source. The final log has 50 linked blocks. Each earlier checkpoint agrees with the corresponding prefix. The study verifier can recompute the tables without a GPU. Its full mode checks the 1,000 historical signatures using the supplied public key, reconstructs the order and prompts, and verifies decisions against archived scores.

An internally consistent archive cannot independently attest the execution device, timestamps, correct tokenization, stored weights or numerical forward passes. An embedded public key binds the signed records within this dataset. It provides no external attestation of the model outputs. The freeze predates the scored blocks according to the saved timestamps. It is an internal record, without an independent preregistration timestamp.

### Authorship and materials

Matthew Scott Gibson, Crimson University · Crimson Symphony Media LLC. AI assistance was used for experiment implementation, evidence replay, manuscript drafting and figure preparation. The materials contain synthetic deployment records. No production deployment was changed by this experiment. The package contains no model weights.

---
## References and data access

[1] Gibson, M. S. (2026). The Shadow and the Source V. Minimum Sufficient Evidence and the Cost of Reconstruction. Zenodo. [10.5281/zenodo.25440242](https://doi.org/10.5281/zenodo.25440242)

[2] Gibson, M. S. (2026). The Shadow and the Source VI. Intelligence, Evidence, and the Authority to Verify. Zenodo. [10.5281/zenodo.25454733](https://doi.org/10.5281/zenodo.25454733)

[3] Gibson, M. S. (2026). When Truth Expires. Study VII recorded experiment, parent protocol, model manifest and raw action traces. Included in the companion archive as data/WhenTruthExpires_VII_raw.zip.

[4] Cheng, Y., Soltani Moakhar, A., Fan, C., Hosseini, P., Faghih, K., Sodagar, Z., Wang, W. & Feizi, S. (2026). Your LLM Agents are Temporally Blind: The Misalignment Between Tool Use Decisions and Human Time Perception. Findings of ACL, 37082–37104. [ACL Anthology](https://aclanthology.org/2026.findings-acl.1848/)

[5] Schuster, J., Gautam, V. & Markert, K. (2026). Whose Facts Win? LLM Source Preferences under Knowledge Conflicts. Proceedings of ACL, 29430–29459. [ACL Anthology](https://aclanthology.org/2026.acl-long.1357/)

[6] Sclar, M., Choi, Y., Tsvetkov, Y. & Suhr, A. (2024). Quantifying Language Models’ Sensitivity to Spurious Features in Prompt Design or: How I Learned to Start Worrying About Prompt Formatting. [arXiv:2310.11324v2](https://arxiv.org/abs/2310.11324v2)

[7] Setiawan, Y. A. (2026). Prompt-Based Abstention Fails Under Misleading Context: A Controlled Study of Small Frozen RAG Models. Proceedings of AACL-IJCNLP, 3368–3386. [ACL Anthology](https://aclanthology.org/2026.aacl-long.153/)

[8] Qwen Team. Qwen1.5-110B-Chat-AWQ. Model card and checkpoint files. [Hugging Face](https://huggingface.co/Qwen/Qwen1.5-110B-Chat-AWQ)

### Data availability

The accompanying Study VIII release contains the inputs and evidence needed to audit these results. Start with README.md in research/shadow-and-source-viii. The final Study VIII archive is data/Authority_VIII.zip. The one-row-per-workflow table is results/workflow_paths.csv. The full series is maintained in [The Logos Invariant](https://github.com/ultranetcommand-neo/logos-invariant).

**Contact**  [MattGibson.net](https://mattgibson.net)   ·   [ORCID 0009-0001-4167-201X](https://orcid.org/0009-0001-4167-201X)
