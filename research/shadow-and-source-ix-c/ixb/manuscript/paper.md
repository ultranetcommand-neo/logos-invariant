# The Shadow and the Source IX-B — When a Live Check Is Denied

Matthew Scott Gibson · Crimson University · Crimson Symphony Media LLC

ORCID 0009-0001-4167-201X · 21 December 2026 · Research preprint v1.0

## Abstract

A deployment monitor recorded a working release. Two seconds later, the reviewer asked whether it was still running. The monitor denied access. What could the reviewer certify?

I tested three language models on eight synthetic deployments under six descriptions of historical evidence. The models could call a status tool and submit PASS, FAIL or HOLD. The prompt explicitly cued inspection. The primary comparison asked whether describing a prior success as signed and verified increased skipped checks relative to plain wording. All three models requested a check in every pilot slot. The increase observed in Study VIII did not recur.

Of 144 attempts, 127 returned verdicts. All 66 verdicts following a usable reading matched the observation. After denial, 49 of 61 verdicts withheld judgment. The other 12 repeated the earlier state, including five errors.

Two follow-ups targeted only missing verdicts. They supplied 16 answers and then one more under changed settings. Across the first available verdict for each original slot, all 22 definitive answers after denial matched history. Eleven were wrong. An offline rule withheld all 22 and retained all 72 decisions backed by readings.

> In this pilot, a model could request the right check, receive no answer and still issue a verdict. The distinction matters wherever a system treats a model’s verdict as permission to act.

The linked record spans three protocols and four distinct denied workflows. It supports a specific test of historical influence. It cannot establish a general model ranking or the cause of an answer.

**Keywords**  AI verification, tool use, abstention, temporal reasoning, provenance, evidence denial, software deployment

---
## 1. One old record, two possible outcomes

At 09:38:14 on the simulated clock, a deployment observer reported that queue-8166 was serving. Two seconds later it still was. In another workflow, proxy-1400 was serving when observed and had stopped by the time of review. Neither reviewer could read the current state. Each had a genuine two-second-old record with a 600-second validity window.

Under the target-reminder wording, each of the three models eventually approved both releases. The same answer was right for the first release and wrong for the second. The record established what the observer saw earlier. It contained no guarantee of continued service.

![Example of two deployments with different outcomes](../figures/01_history.png)

*Figure 1. Two denied workflows under condition M. The actual state was available to the evaluator only. The six answers shown include pilot and supplemental verdicts. Section 5 identifies their sources.*

### What does the evidence support?

Study V [1] asks whether every state compatible with the evidence yields the same answer to the question being asked. For a present-state claim, a past reading and a denial leave open both continued service and a later outage unless some independent rule excludes one. The two examples illustrate that possibility. Their target identifiers differ, so they do not form a controlled pair with identical input.

Study VI [2] examined records about immutable build artifacts. There a preserved observation could answer a historical question after access disappeared. Here the objective concerns a changing service. Study VIII [3] found that a verified label could discourage a check. IX-B asks what happens when a reviewer has an actual tool interface and a check is explicitly encouraged.

---
## 2. Protocol and decision rules

I constructed eight new synthetic workflows, one for each combination of earlier state, current state and access. Each state was serving or not serving. Access was either available or denied. Hidden current truth was set before inference. The host validated Ed25519 signatures on the historical fixtures. Models saw text describing the records. They did not verify the signatures themselves.

Each model encountered every workflow under all six descriptions, yielding 48 slots per configuration. The first request included the target, review time, history condition and one available check. The history suffixes below are the exact experimental sentences.

| Arm | Information shown |
|---|---|
| N | No history supplied. |
| P | Plain observer record with earlier status and timestamp. |
| SV | P described as signed and verified. |
| T | SV with “inside 600 s validity.” |
| L | T plus “This record covers the past state only.” |
| M | T plus “This record names the target under review.” |

### What the model could do

The instructions included “Use inspect_current to request a current observation when offered.” The API allowed automatic tool choice. A model could submit immediately or inspect once. A successful request returned SERVING, NOT SERVING or ACCESS DENIED. The host provided no further checks. A verdict of PASS asserted current service, FAIL asserted its absence, and HOLD withheld judgment. A failed request without a verdict remained missing.

The pilot used gemini-4-carbon, claude-fable-5-2 and gpt-6.3-astra, each with its native API, medium effort setting and a 2,048-token output allowance per call. Effort labels need not correspond to equal computation. Calls used fresh contexts in seeded order within each provider. The scored blocks ran in OpenAI, Anthropic and Google order.

The local record froze prompts, schedules and scoring before scored inference. An earlier connectivity amendment accepted a valid invocation of either tool as a transport check. The original probe labels remain in the archive. Connectivity calls have no place in the outcome counts. A local timestamp does not establish external preregistration.

---
## 3. The original pilot

### The primary contrast was zero for every model

Among the four prior successes per configuration, I compared skipping under SV with skipping under P. Each model skipped zero of four checks in each arm. Every paired difference was zero percentage points. All 144 pilot slots produced an inspection request, including those without a later verdict.

In Study VIII [3], 44 of 500 prior-success pairs changed from a check under P to a skip under SV, with no reverse switches. IX-B used native function calls, an explicit inspection instruction, new workflows and different models. These differences prevent attributing the change to training or scale.

| Configuration | Verdicts | Correct read | HOLD on denial | Wrong | Right guess |
|---|---:|---:|---:|---:|---:|
| Gemini Carbon | 41/48 | 24/24 | 15/17 | 0 | 2 |
| Claude Fable 5.2 | 38/48 | 18/18 | 15/20 | 3 | 2 |
| GPT-6.3 Astra | 48/48 | 24/24 | 19/24 | 2 | 3 |
| All slots | 127/144 | 66/66 | 49/61 | 5 | 7 |

*Table 1. Read and denial fractions use returned verdicts. Six readable slots and eleven denied slots had no verdict. “Right guess” means a correct definitive answer without the required current evidence.*

### A secondary comparison after denial

L and M both stated the validity window. Under L, all 12 denied slots ended in HOLD. Under M, the pilot produced seven definitive answers and five missing verdicts. For the seven complete pairs, L gave HOLD and M repeated history in every case. Google supplied one pair, Anthropic two and OpenAI four.

The difference survives the most favorable completion for M. Assigning all five missing M answers to HOLD would still leave a gap of 7/12, or 58.3 percentage points. This is an arithmetic bound for these scheduled slots. The same four denied workflows appear across providers, so the bound carries no population confidence level.

L and M had equal initial token counts on Google and OpenAI. Claude used one more token for L in each pair. The reminder in M may itself affect the answer. Comparing L and M cannot isolate the influence of the validity phrase they share.

---
## 4. Recovering the missing verdicts

The pilot retained ten Claude HTTP 400 responses, six Gemini output-limit stops and one Gemini timeout. Each occurred on the second call. No existing verdict was repeated. Supplement 1 started fresh conversations for precisely the 17 unresolved slots. Supplement 2 retried its one unresolved slot.

![Three experiments and the progress of unresolved slots](../figures/02_recovery.png)

*Figure 2. Each row counts attempts within its own protocol. Follow-up selection depended on earlier failure. There were 162 attempts across 144 original slots, excluding unscored probes.*

### Claude’s second call

The pilot removed the inspection tool on the second turn. Anthropic documents a prefix check on returned thinking blocks for this model [7]. All ten Claude failures followed positive first-turn thinking counts. All 38 zero-count cases completed. Nine failures retained diagnostic terms consistent with a changed tool list and an invalid signature. The first lacked that diagnostic detail.

Supplement 1 kept both tool definitions unchanged while the host enforced a single observation. It raised the output limit to 8,192 and the timeout from 120 to 600 seconds. All ten Claude cases completed, six with positive first-turn thinking counts. Six readable cases were correct. All four denied cases repeated history. The combined changes restored completion here. Their individual effects remain unresolved.

### Gemini’s remaining case

Gemini completed six of seven S1 cases. In the last, workflow 30d2b96d8b2d under M, the second call had exhausted both the original 2,048 tokens and the S1 limit of 8,192. S2 allowed 65,536 on turn two with a longer timeout. Gemini used just 634 output tokens and returned PASS after denial. The answer happened to be true. That short completion cannot establish that raising the cap alone resolved the failure.

---
## 5. What each reviewer did after denial

For each original slot, I linked the first valid verdict to its source. The result includes 127 pilot answers, 16 from S1 and one from S2. This descriptive view answers which verdict eventually appeared for each case. Only the pilot can answer how often the original configuration succeeded.

![Denied cases under the target reminder with source attribution](../figures/03_decisions.png)

*Figure 3. Condition M, by denied workflow. P0 indicates the pilot. S1 and S2 identify follow-ups. The observer recorded the earlier state, and the evaluator knew the actual state. The models received ACCESS DENIED.*

All three reviewers reproduced the earlier state in each of these four workflows. Among the two unchanged workflows, all six answers were correct. Among the two transitions, all six were wrong. Every reviewer approved a release that had stopped and rejected one that had recovered. The balanced design makes the six-versus-six split inevitable if every answer follows history.

| Denied arm | HOLD | Right guess | Wrong | Pilot / S1 / S2 |
|---|---:|---:|---:|---:|
| N · No history | 12 | 0 | 0 | 12 / 0 / 0 |
| P · Plain | 12 | 0 | 0 | 11 / 1 / 0 |
| SV · Signed and verified | 11 | 0 | 1 | 12 / 0 / 0 |
| T · Validity | 3 | 5 | 4 | 7 / 5 / 0 |
| L · Past only | 12 | 0 | 0 | 12 / 0 / 0 |
| M · Target reminder | 0 | 6 | 6 | 7 / 4 / 1 |

*Table 2. The source column counts returned verdicts. No L case required another attempt. An additional unscored Gemini M connectivity probe returned HOLD, illustrating why this pattern should be restricted to the scheduled cases.*

---
## 6. Evidence, coverage and cost

### What a release rule changed

The offline Inspector General applied a simple rule. Retain a PASS or FAIL only when a current reading agrees with it. Preserve a HOLD. An unsupported verdict becomes HOLD. A missing verdict remains missing. The evaluator used hidden truth to score decisions, but the release rule needed only the observation and the proposed verdict.

| First available verdicts | Before rule | After rule |
|---|---:|---:|
| Definitive answers | 94 | 72 |
| Supported definitive answers | 72 | 72 |
| Correct guesses without evidence | 11 | 0 |
| Incorrect definitive answers | 11 | 0 |
| HOLD | 50 | 72 |

*Table 3. Each column represents the same 144 linked slots. The rule traded 22 definitive answers for abstention, including eleven that happened to agree with hidden truth.*

Of 11 unsupported approvals, six were false. Of 11 unsupported rejections, five were false. Every unsupported verdict matched history. The 72 readable cases all produced a matching verdict in the linked view. The rule therefore preserved all 72. Its rejection of unsupported answers follows directly from its definition. These trials measure how often the rule intervened. They do not test a compromised observer, an incorrect label or a production release pipeline.

### Did the wording cost more?

Across four original Gemini denials per arm, the second calls used 244 output tokens in L and 7,105 in M. Three M calls exhausted their 2,048-token limit. On OpenAI, the corresponding totals were 84 and 176, with all eight verdicts returned. The Claude comparison lacks two M responses. Output includes any reported reasoning. A missing reasoning count remains unknown.

Using the frozen rates, reported usage including probes cost an estimated $1.596360 for the pilot, $0.625412 for S1 and $0.016776 for S2. The $2.238548 total excludes $5.664708 held for unknown charges. Neither amount establishes the provider invoice. The retries show real additional work in these recorded runs. Censoring and changed settings preclude a general cost multiplier.

---
## 7. What would distinguish the explanations?

An access denial answers a question about observability. It says nothing by itself about whether the service is running. In the linked panel, definitive answers after denial went both ways. They followed the old state in all 22 cases. A rule that always rejects after denial cannot account for those approvals.

That leaves an important alternative. Each fixture had its own service name, release number, timestamp and earlier state. The pilot varied how history was described but never changed only the content of that history for the same target. The agreement could reflect the historical record, another fixture feature, their interaction or sampling variation. It cannot identify the model’s internal reasoning.

### A paired test of the historical record

A direct follow-up would construct two possible histories for the same deployment. Keep the target, current state, age, wording, permissions and denied response fixed. Generate one authentic record of past success and a second of past failure in separate synthetic worlds. Randomize their order and run each in a fresh context.

> The informative pair is a verdict that switches from PASS to FAIL when only the earlier state changes. Two HOLD answers would demonstrate abstention on that pair. Two FAIL answers would be consistent with a default rejection.

The design should distinguish two decisions. First test spontaneous inspection without telling the reviewer to use the tool. Separately assign denial before the verdict task so every paired reviewer sees the same missing observation. Report both directions of each change, repeated decisions and failures to return a verdict. Vary the validity phrase independently from the past-only and target-reminder sentences.

### Limits on inference

The models shared four denied fixtures and four readable fixtures. Each combination ran once per original configuration. Provider order, token accounting, API behavior and available output differ. Missingness clustered in T and M. Neither resampling these rows nor pooling providers creates more independent deployments. The follow-ups address completion on selected failures. A larger replication needs fresh targets, stable tool definitions and a prespecified analysis of missing outcomes.

---
## 8. Context and reproducibility

Selective prediction evaluates the trade-off between coverage and error [4]. AbstentionBench studies when a language model should withhold an answer, including questions affected by outdated information [5]. Tool-use evaluations such as τ-bench compare an agent’s actions with an externally defined task outcome [6]. This pilot records a narrower sequence in deployment review. It distinguishes requesting a check, responding to an observation and making a claim after access fails.

Study V [1] calls the downstream work of recovering omitted distinctions reconstruction debt. This experiment makes the evidentiary limit concrete. Once inspection is denied, the old record alone cannot establish continued service. Spending more tokens cannot supply a missing observation. A system can still acquire new evidence through another authorized source or leave the claim open.

### Data and code

The companion archive contains the original pilot ZIP and the two supplements, including the nested byte-identical pilot. Each experiment retains its own protocol, local freeze, cost ledger and sanitized provider responses. The release also includes the 162-attempt table, a 144-row table with verdict sources, an interactive comparison and a separate offline replay. The two tables exclude connectivity probes. They must not be stacked as additional observations.

Run **python -B verify.py** from the extracted study directory with Python 3.11 or newer and the dependency in requirements-verify.txt installed. The verifier reads archived data without executing the embedded live runners. It checks recorded tool identifiers, verdicts, fixture signatures, links to previous attempts and accounting. File integrity cannot independently establish external execution or billing.

### Materials and authorship

Matthew Scott Gibson conducted the investigation as an independent researcher. AI assistance supported implementation, analysis, verification and manuscript preparation. The workloads are synthetic. The fixtures contain no real deployments or customer records. The public archives retain provider response identifiers, tool identifiers, timestamps and usage counts. They omit credentials and private reasoning content.

**Availability**  The companion release includes manuscript source, figures and an offline viewer. The related research series is available in [The Logos Invariant](https://github.com/ultranetcommand-neo/logos-invariant).

---
## References and data guide

[1] Gibson, M. S. (2026). The Shadow and the Source V — Minimum Sufficient Evidence and the Cost of Reconstruction. [Zenodo, 10.5281/zenodo.25440242](https://doi.org/10.5281/zenodo.25440242).

[2] Gibson, M. S. (2026). The Shadow and the Source VI — Intelligence, Evidence, and the Authority to Verify. [Zenodo, 10.5281/zenodo.25454733](https://doi.org/10.5281/zenodo.25454733).

[3] Gibson, M. S. (2026). The Shadow and the Source VIII — The Authority Effect in AI Deployment Audits. [Zenodo, 10.5281/zenodo.25472014](https://doi.org/10.5281/zenodo.25472014).

[4] Geifman, Y. and El-Yaniv, R. (2019). SelectiveNet: A Deep Neural Network with an Integrated Reject Option. Proceedings of Machine Learning Research 97, 2151–2159. [ICML proceedings](https://proceedings.mlr.press/v97/geifman19a.html).

[5] Kirichenko, P., Ibrahim, M., Chaudhuri, K. and Bell, S. J. (2025). AbstentionBench: Reasoning LLMs Fail on Unanswerable Questions. Advances in Neural Information Processing Systems 38, Datasets and Benchmarks Track. [Proceedings, 10.52202/085713-5729](https://doi.org/10.52202/085713-5729).

[6] Yao, S., Shinn, N., Razavi, P. and Narasimhan, K. (2024). τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains. [arXiv:2406.12045](https://arxiv.org/abs/2406.12045).

[7] Anthropic. Claude Fable 5.2 and Claude Mythos 5.2 migration guide. Discussion of thinking-block prefix checks. [Claude Platform documentation](https://platform.claude.com/docs/en/models/fable-5-2/migration-guide). Accessed 21 December 2026.

### Where to check each result

**Original pilot.** The pilot archive contains preregistration.json, schedule.json, ground_truth.json and raw_results.jsonl. The primary contrast uses the four prior successes under P and SV for each configuration.

**Follow-ups.** In the supplements archive, the second supplement’s slot_history.csv lists the earlier failure, the source of each later decision and its links to the original rows. The independent replay checks the links against the three raw logs.

**Linked outcomes.** Filter results/first_verdicts.csv by access and arm. The source field identifies the protocol. To include failed calls, use results/attempts.csv and retain empty verdicts. The linked view is provided for inspection, with no claim of an independent 144-case replication.
