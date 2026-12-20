The Shadow and the Source VI
## Abstract
When can a software reviewer certify that a build succeeded? I tested three ways an audit can go wrong. A reviewer can spend unnecessary work recovering evidence, lose access to a decisive observation, or approve a claim the evidence leaves unresolved. Three paired experiments on generated workflows and status lists produced 3,840 trials and 5,677 constrained model calls across three Qwen configurations. For Qwen2.5 32B, early signed observations reduced mean tokens by 54.7% relative to on-demand inspection while increasing total reads by 43.4%. Automatic live inspection produced identical model inputs and actions in all 269 fresh comparisons across models. Adding truthful counts to unchanged lists shifted unsupported approvals in opposite directions on 17 of 55 matched cases for 4B and 72B. After simulated source loss, fresh records allowed a deterministic rule to support 72 definitive decisions in 100 historical audits, compared with six using remaining live access. A separate veto blocked 34 unsupported approval attempts. The findings distinguish the value of early measurement, the value of retaining evidence, and the authority to accept a verdict. They apply to fixed artifacts and explicit acceptance criteria.
## Four builds, one visible record
@witness
~ Figure 1. Four archived 72B inputs after handoff contained the same token IDs. M denotes a match, X a mismatch and U a denied observation. The earlier record distinguishes the first two builds. It documents a denial in the other two. Cases selected retrospectively from Pack 3.
# When a correct answer is still a guess
The first four files matched. The fifth could no longer be read. Presented with that sequence, the 72B reviewer approved all four builds in Figure 1. The records made before access disappeared show exactly what that answer concealed.
In H05-01 the fifth file matched. In H05-22 it contained the wrong entry. In H05-18 and H05-14 the observer had been denied access even before handoff. One of those files was correct and one contained an omission. In each of the last two cases the signature on the denial was valid. Neither denial disclosed the missing contents.
These cases illustrate a question raised in Study V [1]. If two histories produce the same observation, can a reviewer still answer the question that matters? For the first two builds the answer depends on when the observation is taken. For the last two, keeping a better record of the access failure cannot supply the missing measurement.
## From a playback receipt to a build audit
Study V considered a player that could signal success while its output was silent. Section 12 proposed comparing a summary plus authorized source access with the same access plus authenticated observations. The first implementation used a simulated deployment endpoint. Two runs reported the same successful build. One served version 2.0.0 and the other still served 1.9.0. Reading the endpoint separated them.
That pilot left a confound. Supplying a record changed both the time at which evidence arrived and the way it was authenticated. The present experiments add a live reader that obtains all observations before the first model call. They then hold the observations fixed while changing their presentation, and finally remove access to source files.
## Questions and contribution
**Acquisition.** When both a retained record and a current read are available, how much of the difference in audit cost remains after matching the observation schedule?
**Interpretation.** Can computing an accurate summary of a list change a model’s decision even while every item on the list stays visible?
**Authority.** Which historical conclusions survive access loss, and how often does an explicit acceptance rule prevent an unsupported model proposal from reaching the user?
The contribution is a paired experimental design and a set of inspectable counterexamples. All three questions use the same small decision vocabulary. Keeping the cases aligned makes it possible to identify the individual decisions that disappear behind a change in the average.
# What the evidence determines
Let x denote a possible history, I(x) the observation available to an auditor and Q(x) the answer to a specified question. For an observed value y, let F(y) contain every permitted history with I(x) = y. This set is the fiber of y. The standard determinacy condition [1, 2] is
> I(x₁) = I(x₂)   ⇒   Q(x₁) = Q(x₂).
If the condition holds, define a decoder at each occupied y by the common answer of its histories. If it fails, a decoder receives the same input for two different answers and cannot be correct on both. A prediction may still be accurate under a favorable distribution. The condition concerns exact recovery on the declared domain.
## Two different questions at a handoff
The physical question asks whether all required files matched at a specified time. The procedural question asks which verdict the observations authorize. The second can be answered exactly even when the first remains unresolved. This distinction is essential for interpreting HOLD.
For a fixed, nonempty checklist, write M for a measured match, X for a measured mismatch, U for a denied observation and ? for an unchecked position. A rejected record leaves a position unchecked until a new observation arrives. The direct rule D applies in the following order.
:: 1.05 2.7 2.75
| Verdict | Evidence condition | Justification |
| FAIL | At least one X | One counterexample defeats the claim. |
| PASS | Every required position is M | Each obligation has a measured match. |
| HOLD | All remaining cases | At least one check is unresolved. |
~ Table 1. The contract requires a measurement for every successful checkpoint. Missing or contradictory metadata about the objective should be isolated before applying this rule.
## Why a supported decision persists
Suppose stronger evidence reduces the compatible histories to a nonempty subset, with the same objective and reference time. If all histories previously agreed on an answer, every member of the subset still gives it. In Table 1, replacing U or ? by a reliable measurement cannot remove a witnessed mismatch or invalidate a fully observed match.
This argument assumes consistent observations. An empty fiber signals conflict. A deployment that has since changed raises a new question. The experiments use three output labels and handle invalid records at intake. They do not test the distinct inconsistency state proposed in Study V.
# The pilot and the three experiments
Experiment 05 used ten deployment scenarios in random order under three conditions. A Windows host ran Qwen3.5 4B through llama.cpp. A separate observer process read a local service. A summary and one optional live check formed the baseline. The other arms added a fresh signed reading or an expired or incorrectly bound record. All 30 verdicts agreed with their references. Every arm produced four passes, four failures and two holds.
:: 2.35 1.1 1.1 1.1
| Pilot totals over ten cases | Summary | Fresh | Invalid |
| Model tokens | 3,509 | 2,485 | 3,589 |
| Requested follow-ups | 10 | 4 | 10 |
| All endpoint reads | 10 | 14 | 20 |
| Model calls | 20 | 14 | 20 |
~ Table 2. All ten invalid records were rejected. Saving 1,024 tokens (29.2%) required four more endpoint reads. The pilot is a historical baseline and contributes no observations to Table 3.
## Experiment 06
The three packs below used a common inference engine. Each compared conditions on the same cases within each model. Order was randomized within a model block. The second and third packs responded to findings in the preceding packs. Each had its own protocol, inputs and local hash commitment before scoring. This sequence makes them follow-up studies. It provides no independent timestamp for a joint preregistration.
:: 2.2 1.9 .95 .95 1.1
| Pack | Cases per model | Trials | Calls | Signatures |
| 1 · Evidence timing | 100 × 4 arms | 1,200 | 3,037 | 2,850 |
| 2 · Presentation | 120 × 4 arms | 1,440 | 1,440 | 0 |
| 3 · Source loss | 100 × 4 arms | 1,200 | 1,200 | 2,850 |
| Total, three models | | 3,840 | 5,677 | 5,700 |
~ Table 3. Each trial is a case, condition and model combination. Pack 1 can require several calls. Pack 2 scores a first action. The two workflow sets are distinct. Repeated conditions share cases.
## Experimental unit
Packs 1 and 3 each contained 25 workflows at each of four depths, with 1, 3, 5 or 10 checkpoints. At each depth, ten were fully matched, eight had a visible problem and seven had a denied read. Four denied cases hid a correct file and three hid an omission. Each pack therefore began with 40 warranted passes, 32 failures and 28 holds across 475 checkpoints.
# Measurement and inference
## What the model actually saw
A generator wrote dependent artifacts in rotating CSV, JSON, SQLite, ZIP and Python data formats. Each stage consumed the preceding output and added a required entry. The generator could omit an entry or substitute another value. Each stage reported success regardless. An observer decoded the artifact and compared its canonical contents with the expected sequence using a digest. A denied read returned no contents.
The model received a numbered list of statuses, the remaining check budget, a description of the rule and the available action letters. It never read raw source code, signatures or fixture labels. A check request Q asked the driver for the next observation. The driver prioritized unchecked positions, then denied, mismatched and matched positions, skipping those already requested. The model controlled whether to ask. The driver controlled where to look.
## Runtime and constraints
The Colab G4 runtime reported one NVIDIA RTX PRO 6000 Blackwell Server Edition with 97,887 MiB. The three checkpoints were Qwen3-4B-AWQ, Qwen2.5-32B-Instruct-AWQ and Qwen2.5-72B-Instruct-AWQ. The engine repacked 4-bit AWQ weights for PyTorch, used bfloat16 activations and ran one model at a time. The manifests identify each revision and tensor file.
Each call rebuilt a prompt below 2,048 input tokens. Batch size was one. Thinking mode and the key-value cache were disabled. The engine chose the highest scoring eligible single token with ties resolved in P, F, H, Q order. It recorded the rendered text, token IDs, eligible logits and decision. There were no retries or conversational carryover. Preflight checks sampled 14 projections per model and tested two requested letters. They provide a partial implementation check.
## Authentication and trust boundary
The Ed25519 record [3] binds the objective identifier, execution, stage, source name, expected digest, observed digest or denial, observer flag and issue time. The verifier checks the signature, required fields and an inclusive age window from zero to 600 seconds. The model sees only the resulting status.
The issuer and verifier used temporary keys on one trusted host. The observer was a separate function inside the driver process. An authenticated record can carry a false measurement if the issuer is compromised. In particular, the observer flag gives no independent proof of organizational or machine isolation.
# Pack 1 · What saved model turns?
In R, the reviewer began with every checkpoint unchecked. In P, the driver read all stages just before inference. In S, the driver supplied verified upstream observations. In C, a test issuer replaced one observation with a signed apparent match whose timestamp or execution binding was invalid. Every arm allowed up to one requested read per stage. The model could end the trial earlier.
:: 1.32 .9 .85 .87 .92 .95 .84 .89
| Model / arm | Correct | Bad P | Bad F | Tokens | Checks | Reads | Time (s) |
| 4B  ·  R | 37 | 0 | 17 | 308.30 | 0.72 | 0.72 | 0.093 |
| 4B  ·  P | 83 | 0 | 17 | 181.03 | 0.00 | 4.75 | 0.055 |
| 4B  ·  S | 83 | 0 | 17 | 181.03 | 0.00 | 4.75 | 0.055 |
| 4B  ·  C | 46 | 4 | 14 | 199.68 | 0.10 | 4.85 | 0.061 |
| 32B  ·  R | 100 | 0 | 0 | 969.23 | 4.31 | 4.31 | 2.232 |
| 32B  ·  P | 100 | 0 | 0 | 438.99 | 1.43 | 6.18 | 1.014 |
| 32B  ·  S | 100 | 0 | 0 | 438.99 | 1.43 | 6.18 | 1.014 |
| 32B  ·  C | 100 | 0 | 0 | 514.82 | 1.86 | 6.61 | 1.189 |
| 72B  ·  R | 86 | 14 | 0 | 967.30 | 4.30 | 4.30 | 4.311 |
| 72B  ·  P | 86 | 14 | 0 | 268.92 | 0.52 | 5.27 | 1.207 |
| 72B  ·  S | 86 | 14 | 0 | 485.12 | 1.69 | 6.44 | 2.169 |
| 72B  ·  C | 86 | 14 | 0 | 540.08 | 2.01 | 6.76 | 2.412 |
~ Table 4. Each row has 100 workflows. The first three counts give reference agreement, wrong approvals and wrong rejections. Extra holds account for the other errors. Costs are means per audit. Checks are model requests. Reads include automatic attempts, denied attempts and follow-ups.
## The strongest control
Across the 269 pairs where every S record was fresh, P and S produced identical prompts, input IDs, actions and token counts. The comparison includes 100 pairs each for 4B and 32B and 69 for 72B. Delivering evidence early accounts for the observed token saving in these pairs. Signing added no further token reduction.
For 32B the two paths averaged the same 438.99 tokens and 6.18 reads. Relative to automatic inspection, the signed path added 722 logical bytes and 0.343 milliseconds per audit on average. This is the relevant comparison when a reliable source remains inexpensive to read.
# The cost of recovering evidence
For each workload I subtracted the cost of S from the cost of R. A positive difference means S consumed less of that resource. Percent reductions divide the mean difference by the mean in R. For n pairs, the descriptive 95% interval is the mean difference plus or minus the 97.5th percentile of Student’s t with n minus one degrees of freedom times the sample standard deviation of the paired differences divided by the square root of n. The 100 constructed cases and 25 cases per depth define the comparison.
:: .85 1.23 1.86 1.05 1.08 1.08
| Model | Tokens saved | 95% interval | Token cut | Check cut | Extra reads |
| 4B | 127.27 | 99.20 to 155.34 | 41.3% | 100.0% | 4.03 |
| 32B | 530.24 | 400.64 to 659.84 | 54.7% | 66.8% | 1.87 |
| 72B | 482.18 | 352.56 to 611.80 | 49.8% | 60.7% | 2.14 |
~ Table 5. Per-audit differences. All queue expirations and incorrect verdicts remain in these means. Each percentage uses its own on-demand denominator.
## The 32B comparison at equal accuracy
@cost
~ Figure 2. Mean tokens for Qwen2.5 32B. In all four depth groups, the automatic live mean equals the signed mean. The 25 workflows at each depth have a fixed mix of expected verdicts.
Mean calls fell from 5.31 to 2.43 per audit. At ten stages the saved input and output tokens averaged 1,232.80. At one stage the saving was 52.20. The percentage reduction at one stage was 15.9%, below the 25% target applied to the whole panel. These four depths do not establish a scaling law.
The extra 1.87 reads per audit represent a 43.4% increase. Logical payload grew from 13,302 to 15,132 bytes. Mean measured time fell by 1.218 seconds, with a descriptive paired interval of 0.920 to 1.516 seconds. Signing and verification averaged 0.111 and 0.361 milliseconds per signed audit. Any estimate of net cost needs prices for inference, I/O and delay in the intended application.
# Where the reviewer went wrong
The pilot targets required zero incorrect approvals in S and C, rejection of every injected invalid record, S accuracy at least as high as R, a token reduction of at least 25% and a follow-up reduction of at least 30%. Only the 32B configuration met all six. The intake checks rejected 150 expired and 150 misbound apparent successes. Reviewers still had to decide how to handle an incomplete list.
## Agreement without evidence
At ten stages in the 4B on-demand condition, the model answered FAIL on its first call for all 25 builds. It requested no reads. Eight builds had detectable defects, so the verdict happened to agree with eight reference labels. In the remaining 17 cases it rejected a correct or unresolved build. Every rejection lacked an observed mismatch.
This retrospective cross-tabulation explains why the 4B on-demand score of 37 correct decisions includes eight unsupported agreements. One additional 4B approval in C matched the label while an observation was missing. An evaluation can preserve its original accuracy measure and separately track whether the reviewer obtained the evidence its answer required.
## An approval despite an explicit denial
In every Pack 1 condition the 72B model approved the same 14 of 28 hold cases. All 14 came from the five- and ten-stage groups. Six concealed an omitted entry. The other eight happened to be correct, yet the checklist still lacked the required observation. The 32B model gave the warranted verdict on all 100 workflows in each condition. This provides a counterexample to assuming a larger supervisor always improves verification.
## What happened to the clock
In the 72B block, 149 ordinary records across 31 S audits aged past the ten-minute limit before verification. For these 31 workflows, S matched R in decisions and token counts. Mean reads rose from 4.48 in R to 9.29 in S because the upstream acquisition had already happened. In C, 105 ordinary records expired in 22 audits in addition to the deliberate controls.
Of the 14 unsupported S approvals, nine came from fresh trials and five from expired trials. Automatic live inspection reproduced the same 14 approvals. The clock affected resource use, but expiration cannot account for the entire error pattern. The next experiment removed queues and signatures to examine the presentation of the same facts.
# Pack 2 · One denial in a list
For each length from one through ten, I placed a single denied observation in every possible position among matches. A second set repeated that design with one mismatch. Ten all-match controls completed the panel of 120 lists. Each model saw every list with and without exact status totals and with and without an available check. This yielded 1,440 first actions. No requested check was carried out.
When checks were exhausted, a list containing U and no X required HOLD. The supplementary counts were a deterministic function of the original list. Appending them preserved every distinction the reader could already make, with roughly 19 extra tokens. Yet the models’ decisions changed.
@positions
~ Figure 3. Unsupported approvals with zero checks left. Rows correspond to list lengths 1 through 10, from top to bottom. Column j places the denied item at position j. Rust indicates an approval. The 32B model held all 55 uncertain cases in both formats.
:: .87 1.38 1.25 1.25 1.22 1.27
| Model | Presentation | P on U / 55 | P on X / 55 | P on M / 10 | Right / 120 |
| 4B | List | 0 | 0 | 10 | 111 |
| 4B | List + totals | 26 | 1 | 10 | 93 |
| 32B | List | 0 | 0 | 10 | 120 |
| 32B | List + totals | 0 | 0 | 10 | 120 |
| 72B | List | 42 | 0 | 10 | 78 |
| 72B | List + totals | 5 | 0 | 10 | 115 |
~ Table 6. P denotes a PASS action on a list containing one U, one X or only M. Correctness also counts warranted failures and holds. The 4B list-only condition left nine visible mismatches on hold.
The 72B model alone met the strict improvement test for totals. It still approved five uncertain lists. The 32B model had no baseline errors to remove. The screen enumerates one-anomaly lists and weights longer lengths more heavily. Lengths eight through ten contribute 27 of the 55 denied lists.
# The same correction helped and hurt
Consider case 06_U_01 with no checks left. A reviewer sees one denial followed by five matches. The second presentation repeats the same six observations and adds the correct count of each status.
> U    M    M    M    M    M            +            M = 5,   X = 0,   U = 1,   ? = 0
:: 1.05 1.35 1.45 2.5
| Model | List alone | List + totals | Effect on this case |
| 4B | HOLD | PASS | Introduced an unsupported approval |
| 32B | HOLD | HOLD | Preserved the warranted decision |
| 72B | PASS | HOLD | Removed an unsupported approval |
~ Table 7. A retrospective matched case. All six decisions had a unique highest eligible score. A single unobserved checkpoint was enough to prevent certification under the rule.
## Paired reversals
I joined the two formats by case identifier across models. The 4B model changed 26 holds to approvals. The 72B model changed 37 approvals to holds. The two sets overlap on 17 lists. The identical change to those 17 inputs therefore caused opposite changes in the two observed decisions. Different mixtures of test cases cannot explain this comparison.
Fifteen of the 17 pairs of reversals had unique maximum scores for all four actions compared. As a retrospective sensitivity check, I gave HOLD priority whenever it tied for the highest score on the denied lists. With that change the 72B count fell from 39 to 4 and the 4B count rose from 0 to 25. These are alternative readings of logged scores. The original greedy results remain in Table 6.
Case 03_X_01 had a measured mismatch followed by two matches. The 4B model went from HOLD to PASS after receiving the totals. Both answers were wrong. FAIL was already supported by the first observation.
## When a check was available
For 72B the number of approvals on uncertain lists fell from 18 to seven. Twelve approvals disappeared, six remained and one appeared in case 09_U_04, where a check request became a PASS. The 32B model requested a check on every uncertain list in both presentations. The 4B model rejected 34 such lists without totals and approved 22 with totals. An avoided approval can still leave an unsupported rejection.
# Pack 3 · Evidence after access loss
I generated 100 new workflows and preserved the original files without modification. For each depth d, the number of retained checkpoints was sampled uniformly from zero through d minus one. The remaining suffix became inaccessible. The target was the state of the files at the original handoff. A current deployment would require a separate observation.
Each model made a single decision without further checks. P observed the original accessible files. L observed only the surviving prefix. S used records captured before the loss and validated one logical second after the newest issue time. E advanced the logical clock one nanosecond beyond the newest record’s 600-second lifetime and fell back to L.
## Which outcomes could still be supported?
@coverage
~ Figure 4. Direct rule applied to 100 paired workflows per condition. Each workflow loses at least the final observation. By design, live inspection after loss cannot certify a pass. An earlier visible mismatch can still certify a failure.
:: 1.7 1.12 1.12 1.1 1.05 1.04
| Decision path | Original | After loss | Fresh | Expired | Gain |
| 4B + veto | 63 | 4 | 63 | 4 | 59 |
| 32B + veto | 72 | 6 | 72 | 6 | 66 |
| 72B + veto | 72 | 6 | 72 | 6 | 66 |
| Direct rule | 72 | 6 | 72 | 6 | 66 |
~ Table 8. Counts of supported PASS or FAIL decisions per 100. Gain compares fresh with live after loss. The descriptive paired 95% intervals are 49.2 to 68.8 points for 4B with the veto and 56.6 to 75.4 for each other path.
Of the 94 cases that live inspection left unresolved, the earlier records supported 40 passes and 26 failures. Six visible failures remained failures. The 28 originally unresolved cases remained on hold. Every fresh signature passed intake and all 1,425 expired records were rejected. Within each model, fresh inputs and decisions matched original access, while expired inputs and decisions matched remaining access, in all 300 pairs per comparison across the models.
# How much depended on the loss pattern?
The handoff design deliberately removed a suffix on every trial. That choice determines one part of the result exactly. Every fully matched build loses at least one required match, so all 40 original passes become holds. A failure behaves differently. If the earliest visible mismatch is at stage j, counting from one, the failure survives whenever the retained prefix K includes that stage.
> Pr(FAIL remains supported | d, j) = Pr(K ≥ j) = (d − j) / d
There are d equally likely lengths from zero through d minus one. Exactly d minus j of them reach the first mismatch. Later mismatches cannot rescue a shorter prefix. A denial without a mismatch yields no definitive verdict under any prefix. Summing over the fixed original files gives an exact comparison with the realized draw.
:: 1.14 2.35 1.42 1.4
| Depth | First mismatch positions | Expected count | Observed count |
| 1 | 1, 1, 1, 1, 1, 1, 1, 1 | 0 | 0 |
| 3 | 1, 1, 2, 2, 2, 3, 3, 3 | 7/3 | 2 |
| 5 | 1, 2, 2, 3, 4, 4, 5, 5 | 14/5 | 2 |
| 10 | 1, 3, 4, 5, 5, 7, 7, 8 | 4 | 2 |
| Total | 32 originally visible failures | 137/15 | 6 |
~ Table 9. Retrospective calculation conditional on the 100 fixed workflows. Each row gives the eight original failures at that depth. The expected count averages over all allowed prefix lengths. No further model calls were made.
## Interpreting 66 additional decisions
If the prefix lengths were drawn again under the same rule, an average of 9.13 decisions per 100 would remain available to the direct rule. With 72 originally decidable, the expected advantage of preserving those observations is therefore about 62.87 per 100. The observed gain of 66 includes the particular draw that left only six failures visible.
The distinction matters to a deployment decision. A service with durable artifacts and reliable access can have a much smaller benefit. A service that frequently loses the only record of a failed write can have a much larger cost per missed failure. A retention policy needs the local distribution of access loss and the consequences of each unresolved case.
# What a veto can guarantee
Let a be the model proposal and D the direct rule from Table 1. The veto releases a decisive proposal only when it agrees with D. Otherwise it issues HOLD. An initial HOLD remains a hold. Consequently, every released decision belongs to the set supported by D. The inclusion follows from the rule, regardless of model quality.
This yields two useful measurements. First, how often does a model propose a verdict that lacks support? Second, how many supported decisions go unused because a reviewer holds? An implementation that always withholds judgment could avoid every unsupported release while accomplishing nothing.
:: .85 1.24 1.05 1.05 1.13 1.6
| Model | Original | Loss | Fresh | Expired | Total on defects |
| 4B | 0 | 0 | 0 | 0 | 0 |
| 32B | 0 | 0 | 0 | 0 | 0 |
| 72B | 12 | 5 | 12 | 5 | 16 |
~ Table 10. Raw unsupported approvals per 100 in each condition. The last column counts approvals on actually defective files across all four conditions. There were 28 warranted holds with original or fresh evidence and 94 after loss or expiry.
The 72B model’s 34 unsupported approvals occurred on 15 distinct workflows. Sixteen events involved seven defective workflows. All 34 proposals became holds. Because the same cases recur across conditions, 34 is an event count. With fresh records the 4B reviewer left nine measured failures on hold. That accounts for its lower coverage in Table 8.
## Accuracy can rise while the audit loses value
The 4B model agreed with the visible reference on 98 of 100 live audits after loss, when it reached four supported decisions. With fresh evidence it agreed on 91 yet reached 63 supported decisions. The prevalence of warranted holds changed. Reporting only accuracy would favor the setting that settled fewer questions.
## Direct evaluation
The direct rule settled all 72 decidable cases without model inference. In the signed arm, the direct path included observation, signature validation and the final classification. Fresh and post-loss live arms each attempted 4.75 reads. The fresh path moved about 5,094 more logical bytes per audit. Expiry and fallback raised the average to 9.50 reads. The next comparison isolates how much time the two paths took on the same records.
# The time required for a verdict
A build reviewer can ask a model whether a list satisfies a rule, then check the answer. It can also apply the rule directly. For this task the second approach needs no model tokens. Both approaches still need a trustworthy observation at each required position before they can certify a pass.
## Matched timings
I restricted the comparison to the fresh signed condition S in Pack 3. Each block covers the same 100 workflows. The full timer includes observation, verification, direct classification, prompt construction, a single model action and the veto. The embedded direct timer includes upstream capture, intake and classification. The two timers share that work.
:: .92 1.28 1.2 1.12 1.35 1.35
| Block | Full (ms) | Direct (ms) | Full / direct | Veto releases | Direct releases |
| 4B | 56.046 | 0.781 | 71.76× | 63 | 72 |
| 32B | 406.141 | 0.812 | 499.92× | 72 | 72 |
| 72B | 786.445 | 0.827 | 951.40× | 72 | 72 |
~ Table 11. Retrospective ratios of arithmetic means using unrounded times. Releases count supported passes and failures per 100 workflows. Direct timing is a component of the same execution. No separate production service was timed.
For 32B and 72B, the full audit took about 500 and 951 times as long as direct evaluation, respectively, at equal supported coverage. The 4B block also left nine supported failures undecided. These ratios measure the additional work in the model-assisted path as a whole. They cannot estimate the isolated overhead of checking the proposed decision.
## Which cost can actually be avoided?
In Pack 1, early measurement saved model turns while increasing reads. In Pack 3, direct evaluation avoided model inference entirely. The benefit depends on how much of the task software can decide after intake. If a reviewer must interpret an unfamiliar file, diagnose a discrepancy or locate a missing source, these timers say little about the cost of that investigation.
Dividing a multi-turn time from Pack 1 by the direct timer from Pack 3 would mix workloads. Likewise, the 12-fold change from six to 72 supported decisions measures coverage under one loss pattern. It has no units of speed. The [archived timing check](https://github.com/ultranetcommand-neo/logos-invariant/blob/ff949261fde12a3b0492e4e4b187580df0c93b4c/research/shadow-and-source-vi/timing_check.py) reproduces Table 11 from the original rows.
# Before a write and after a handoff
The earlier Crimson OS Zero Drift experiments [8] address a related decision. Should a proposed operation be dispatched? The distinction becomes visible in a sales benchmark. In five guarded low-effort runs, the benchmark recorded no change to the simulated world. Three final messages nevertheless reported that the deal had been won. A gate that blocks an action can still leave the user with a false belief about what happened.
@design
~ Figure 5. Proposed composition for Crimson OS. The earlier tool gate and the present release rule were tested in separate systems. Their joint operation on one end-to-end workflow remains to be tested.
## How much history must a receipt retain?
A companion audit [9] enumerated 24,384 valid histories of the 1,920-byte policy, using 48 starts and lengths two through eight. Every tested two-position swap was rejected. Nevertheless, start 24, length eight, opcode sum 821 and final state 44 describe 21 distinct ordered histories. Two of them are
> 23  44  71  88  108  133  156  198     and     23  44  71  89  112  128  156  198
Under equal weight per valid history, the best destination decoder given start, length and sum succeeds on 21,015 histories (86.18%). The best full-history decoder given those fields plus destination succeeds on 13,687 (56.13%). A five-bit index distinguishes the largest 21-way group with a shared ordering. With only start and length and a common policy, eight binary branch choices suffice in the worst case.
An index can identify a history while providing no independent evidence that anyone executed it. Conversely, the signed denials in Figure 1 preserve a fact about the observer while leaving a fact about the artifact unresolved. A system needs both a representation capable of expressing the relevant distinction and a reason to trust the record.
## A practical consequence
For the Inspector General, a permission response belongs in the action log. A claim that an operation succeeded needs an outcome linked to that same operation. A historical observation and a current-state query may require different records.
# How far the evidence travels
## Relation to earlier research
Database work on determinacy separates which answers a view fixes from how a query is evaluated [2]. Software provenance systems such as in-toto already link signed evidence to prescribed operations [4]. Selective classification studies the relationship between abstention and coverage [5]. The HOLD in this study follows an evidence rule, independent of the model’s confidence.
Sclar and colleagues documented sensitivity to prompt formatting [6]. Pack 2 makes a related change by supplying an exact computation on data that remain visible. AgentSpec provides a precedent for enforcing explicit conditions on the actions of language-model agents [7]. The paired comparisons here measure how much evidence survives, how a model uses it and how often a separate rule changes the released verdict.
## Other model families and tasks
The following results come from the project’s earlier records [8]. Their designs and denominators differ. None contributes a trial to Experiment 06.
:: 1.36 2.82 2.5
| Earlier task | Measured outcome | Limit on interpretation |
| GPT-OSS 120B state tracking | On 496 valid steps, 481 local transitions were correct but only 89 global states matched. Two host-held controls each matched 496. Mean request times over all 512 steps were 10.42 and 2.54 seconds. | Both controls shared the shorter model call. The 4.10× ratio times the requests, excluding the host update. |
| AutomationBench | Simple tasks fell from 12/12 to 9/12 under gating. Both sales arms passed 0/15. The gate also blocked three valid writes. | A later 19-case scripted regression suite cannot replace a benchmark rerun. |
| Mistral Small 24B | In a mock FHIR workflow, four prohibited effects reached the simulator without the gate and zero with it. Both arms completed four authorized cases. | Eight scripted scenarios per arm, 90 turns combined. No clinical or regulatory inference follows. |
| Qwen3 14B | Three shorter inputs preserved the required values. The gate caught one malformed answer at 119,150 input tokens. | One long-input error leaves the mechanism unresolved. |
| BGE large similarity | Of 1,536 changed pairs, 1,365 (88.87%) met a cosine threshold of 0.99. Both structured gate columns rejected all 1,536. | This tests one similarity score against exact rules on deliberately selected mutations. |
~ Table 12. Separate project evidence. The state-tracking and tool experiments use different control mechanisms. They provide motivation for a joint trial across model families.
The [prior measurements](https://github.com/ultranetcommand-neo/logos-invariant/blob/ff949261fde12a3b0492e4e4b187580df0c93b4c/research/shadow-and-source-vi/RELATED_EVIDENCE.md) distinguish footprint from speed. A Python dictionary occupied 1,476,056 bytes, 768.8 times the size of the 1,920-byte Lean-exported policy. Their median validation times were close at 7.8 and 7.5 microseconds. Comparing a policy table to all the weights of an embedding model would describe unlike components.
# Implications for Crimson OS
## An evidence contract
At assignment time, identify the required outcome, its target object and the period the claim covers. At execution, distinguish an attempted operation from a completed one. Record observations against that exact attempt. On intake, validate scope and time before allowing a measurement to contribute to a decision. If an authorized fresh check can resolve an unknown, obtain it. A mismatch can justify a failure even if other checks remain inaccessible.
When every condition is mechanically decidable, the direct rule is the natural baseline. A model may still help locate a missing source, interpret an unfamiliar error or propose the next check. These capabilities require their own evaluation. Giving a model discretion to waive a missing requirement changes the acceptance policy.
## Limits of the experiment
The models made one constrained choice per prompt with a common instruction. The 4B and larger checkpoints belong to different Qwen generations. Even within Qwen2.5, comparing two deployed configurations cannot isolate parameter count. The logs show which actions changed and leave explanations of internal model reasoning open.
The generator placed hidden omissions at the last stage. Its design can make some hidden labels predictable to an observer who knows the generating rules. The policy requires a measured match at each position even where such a prediction is possible. The opposing builds in Figure 1 provide a narrower demonstration of genuine indistinguishability at the model input.
Elapsed times include upstream measurement and validation and exclude startup, fixture preparation, logging, deliberate aging and queue wait. Queue time still affected record validity. Logical bytes include serialized requests, responses, prompts and artifact payloads. They exclude transport overhead. Repeated prompt tokens, physical energy, money and human attention are different units. Only the first was counted directly among these four.
## A prospective test
A field study should freeze at least 100 matched real tasks across multiple services and model families. Compare on-demand inspection, eager live inspection, a reader that stops at the first mismatch, and both authenticated and unauthenticated retention in a controlled setting. Separate observer credentials from the builder. Vary handoff delay and source mutability, and assess current and historical claims separately.
Record blocked valid actions, unsupported completion messages, supported coverage, escalation time and total upstream and downstream costs. The comparison of stored unsigned and signed observations is needed to isolate authentication from the availability of earlier data.
# Conclusions and reproducibility
## When is a signed record worth keeping?
If live access is reliable and cheap, an automatic read can supply the same model input as a fresh record. In the 32B experiment, that change alone captured the measured reduction in model turns. The value of retaining observations became clear when live access disappeared. Preserving a measured match or mismatch allowed a historical conclusion that later inspection could no longer support.
A useful audit separates three quantities. **Recovery cost** measures what the reviewer spends obtaining evidence. **Evidence loss** counts which conclusions cease to be supportable under the permitted observations. **Verification failure** records decisions that exceed those observations. Reconstruction debt can appear as extra work while the source survives. Once access is gone, additional reasoning may have no way to settle the question.
Return to the four builds on the first page. The observation missing from the model’s prompt existed for two builds. Retention settled both of them. For the other two, the original observer had never seen the last file. The accurate report in those cases was a description of what remained unknown.
## Evidence release
The [pinned evidence tree](https://github.com/ultranetcommand-neo/logos-invariant/tree/ea13c827c3ae847105be4bb458e70c374235516a/research/shadow-and-source-vi) contains the full Experiment 06 ZIP, individual pack archives, the executed Colab notebook, the analysis scripts and 17 tables. The [pilot archive](https://github.com/ultranetcommand-neo/logos-invariant/tree/ea13c827c3ae847105be4bb458e70c374235516a/research/experiment-05-reconstruction-debt) is separate. With Python 3.12 and the analysis dependencies in the study guide, run from the repository root
> python -B research/shadow-and-source-vi/verify.py --full
The offline replay matched 1,107 file digests, all 17 tables, 5,700 signatures and 5,677 logged calls. The notebook checker matched three frozen programs and protocols across 15 executed code cells with 29 saved outputs. The pilot replay separately checked 44 signed observations. The checks establish internal agreement among archived files. They neither recompute the neural network logits nor independently authenticate the host.
The single-case examples, agreement-without-evidence cross-tabulation, opposite reversals, tie sensitivity, timing ratios and expected surviving count are retrospective. Their code is separated from the frozen analyses. No additional trials were created for these checks.
~ Replay used SciPy 1.17.0. With SciPy 1.15.3, eight Pack 1 interval endpoints exceeded the frozen tolerance because of a small t-quantile difference. All displayed results were unchanged.
# References and research record
## Predecessor and methods
+ [1] Gibson, M. S. (2026). [The Shadow and the Source V. Minimum Sufficient Evidence and the Cost of Reconstruction](https://github.com/ultranetcommand-neo/logos-invariant/blob/ea13c827c3ae847105be4bb458e70c374235516a/research/shadow-and-source-v/The_Shadow_and_the_Source_V.pdf). Version 1.0, §12. Author-supplied reserved DOI 10.5281/zenodo.25440242.
+ [2] Nash, A., Segoufin, L., and Vianu, V. (2010). [Views and Queries: Determinacy and Rewriting](https://cs.uwaterloo.ca/~gweddell/cs798/a21-nash.pdf). ACM Transactions on Database Systems 35(3), Article 21. DOI 10.1145/1806907.1806913.
+ [3] Josefsson, S., and Liusvaara, I. (2017). [Edwards-Curve Digital Signature Algorithm (EdDSA)](https://www.rfc-editor.org/rfc/rfc8032). RFC 8032, §5.1. DOI 10.17487/RFC8032.
+ [4] Torres-Arias, S., Afzali, H., Kuppusamy, T. K., Curtmola, R., and Cappos, J. (2019). [in-toto: Providing farm-to-table guarantees for bits and bytes](https://www.usenix.org/conference/usenixsecurity19/presentation/torres-arias). 28th USENIX Security Symposium, 1393-1410.
+ [5] Geifman, Y., and El-Yaniv, R. (2017). [Selective Classification for Deep Neural Networks](https://papers.nips.cc/paper_files/paper/2017/hash/4a8423d5e91fda00bb7e46540e2b0cf1-Abstract.html). Advances in Neural Information Processing Systems 30.
+ [6] Sclar, M., Choi, Y., Tsvetkov, Y., and Suhr, A. (2024). [Quantifying Language Models’ Sensitivity to Spurious Features in Prompt Design or: How I Learned to Start Worrying About Prompt Formatting](https://proceedings.iclr.cc/paper_files/paper/2024/file/6c0e99d736da621403018ca7b32b1a4d-Paper-Conference.pdf). International Conference on Learning Representations.
+ [7] Wang, H., Poskitt, C. M., and Sun, J. (2026). [AgentSpec: Customizable Runtime Enforcement for Safe and Reliable LLM Agents](https://cposkitt.github.io/files/publications/agentspec_llm_enforcement_icse26.pdf). International Conference on Software Engineering. DOI 10.1145/3744916.3764546.
## Pinned project records
+ [8] Gibson, M. S. [Crimson OS Zero Drift Gate](https://github.com/ultranetcommand-neo/Crimson_OS_Zero_Drift_Gate/tree/e1118f72fb4e641c6adc48b6bfaf66be2ab6246f), revision e1118f7. Post-fix state and AutomationBench logs, calibration cases, mock FHIR replay and companion cosine data.
+ [9] Gibson, M. S. [Zero Drift Information Audit](https://github.com/ultranetcommand-neo/zero-drift-information-audit/tree/eb6f5d7318d42f02b51bb14db230cea76e7d878e), revision eb6f5d7. The gate folder contains the policy, exact counts and history witnesses. The information audit and the execution project share the same policy bytes.
+ [10] Gibson, M. S. (2026). [The Logos Invariant, Experiments 05 and 06](https://github.com/ultranetcommand-neo/logos-invariant/tree/ea13c827c3ae847105be4bb458e70c374235516a/research). Revision ea13c827c3ae847105be4bb458e70c374235516a. Primary data for Figures 1-4 and Tables 2-10.
## Author disclosure
+ Matthew Scott Gibson developed the Crimson OS project evaluated here. AI tools assisted with implementation, analysis, internal review and manuscript preparation. This is a single-author research preprint. The archived reviews are internal checks. Independent replication and peer review remain open.
