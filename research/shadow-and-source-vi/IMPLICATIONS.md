# What the experiments establish for AI verification

Matthew Scott Gibson · Study VI · Interpretation added after the three experiments

A reviewer can give the correct answer for the wrong reason. In the [on-demand experiment](browse/pack_1_scaling_analysis/audits.csv), the 4B model rejected all 25 ten-stage builds before reading a single artifact. Eight of those decisions matched the hidden reference answer. None of the 25 rejections had a measured mismatch. A benchmark that scores only the final letter rewards those eight guesses.

## Contribution and novelty

The contribution is a reproducible set of paired tests for people who give an AI system authority to approve work. The experiments vary when a reviewer sees evidence, how that evidence is represented, and whether the reviewer can still obtain it. They record the proposal, the available observations and the decision a rule permits separately.

Query determinacy, signed provenance, prompt sensitivity and runtime enforcement have published precedents. See [Nash, Segoufin and Vianu](https://cs.uwaterloo.ca/~gweddell/cs798/a21-nash.pdf), [in-toto](https://www.usenix.org/conference/usenixsecurity19/presentation/torres-arias), [Sclar et al.](https://proceedings.iclr.cc/paper_files/paper/2024/file/6c0e99d736da621403018ca7b32b1a4d-Paper-Conference.pdf) and [AgentSpec](https://cposkitt.github.io/files/publications/agentspec_llm_enforcement_icse26.pdf). The study makes no priority claim about those ideas. Its specific contribution is the measured trade-off and the matched counterexamples available for replay here.

## Results for designers of model-based reviewers

**A larger reviewer can approve more unsupported cases.** In each of four Pack 1 conditions, Qwen2.5 32B issued zero incorrect approvals and Qwen2.5 72B approved the same 14 of 28 required holds. Six of those approvals concealed omissions. The differences challenge a guarantee that increasing parameter count will make this supervisor safer. The comparison cannot identify a causal effect of scale or a particular internal reasoning strategy. Majority voting is one possible interpretation of the behavior and was never measured.

**A prompt change can reverse direction on the very same input.** In Pack 2 the truthful totals reduced 72B approvals of uncertain lists from 42 to 5 and raised 4B approvals from 0 to 26. In a retrospective join by case ID, 17 of 55 lists changed in opposite directions in those two models. Fifteen reversals had unique maximum scores on all four calls. For example, [06_U_01](browse/pack_2_positions_analysis/paired_changes.csv) has one denied read followed by five matches. Adding totals changed 4B from HOLD to PASS, left 32B at HOLD and changed 72B from PASS to HOLD. The receipt supported HOLD throughout. Even with checks available, 72B went from a check request to PASS on 09_U_04 while aggregate approvals improved.

**The authority to approve can be separated from the ability to investigate.** Pack 3 required a measured match at every stage for PASS and at least one measured mismatch for FAIL. A veto returned HOLD on unsupported proposals. A direct rule used the same tests without a model. Both larger models under veto and the direct rule reached 72 supported decisions with fresh records. The 4B model under veto reached 63. A veto cannot turn an unnecessary hold into a decision. The 34 blocked approvals from 72B occurred on 15 distinct workflows, including seven with actual defects. The rule enforces its own predicate by construction. The data measure how often the veto mattered.

**Evidence has value when the source disappears.** In [Pack 3](browse/pack_3_handoff_analysis/audits.csv), H05-01, H05-22, H05-18 and H05-14 produced identical 72B token inputs after loss. The model saw four matches and a denial and approved all four. Valid earlier records supported PASS, FAIL, HOLD and HOLD respectively. The two remaining holds correspond to one good build and one defective build. A verified record of a denial still leaves the content unknown.

## What this means for Crimson OS

For the Inspector General, bind observations to the objective, execution, source, checkpoint, expected value and observation time. Check each record before use. Measure queue delays against the validity period. Ask for a current reading when the question concerns current state. Permit the model to request evidence and investigate causes. Enforce decidable requirements in code before accepting a verdict. Report unsupported attempts, blocked actions, needless holds and supported decisions alongside tokens, reads, bytes and latency.

Automatic live inspection supplied identical model inputs on all 269 fresh pairs. This makes it an essential baseline. The signed path took more bytes. A controlled study of unsigned retained observations could separate the effect of retention from authentication under loss. The results do not establish a universal advantage of deterministic systems, a general failure of LLM judges, a reduction in total computing cost or an industry-wide law.

See the [matched timing comparison and prior gate studies](RELATED_EVIDENCE.md) for the supported decision counts, time denominators and proposed end-to-end test.

## Reproduction and next test

The [extra checks](study_vi_checks.py) and [repository replay](verify.py) distinguish retrospective analyses from frozen outcomes. The 17 paired reversals, 4B unsupported agreements and four five-stage examples are retrospective. They illustrate the reported findings without creating more trials.

A prospective study should compare these policies across model families on at least 100 matched real workflows. Include a deterministic reader that stops at the first failure, separated observer credentials, realistic delays, changing services and explicit distinctions between historical and present claims. Preserve disagreements, sign proposed and released decisions separately, and measure the human cost of escalation directly.
