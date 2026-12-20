# Experiment 05 | Frozen pilot protocol

Crimson OS research · Builder assignment · [Study V, section 12](https://zenodo.org/records/25440242)

## Claim and unit of comparison

Can a fresh independent observation reduce the work of checking a deployment while retaining decision accuracy and rejecting misleading records? Ten matched scenarios are the units of analysis. Each appears once per condition, giving 30 isolated audit contexts. The three runs for a scenario are paired. They are not 30 independent draws. No production adoption, installation, or general performance claim follows from this pilot.

The fixed seed in the sealed schedule is drawn from system randomness before the first scored call. Randomize the ten fixture assignments, the five expired and five wrong-execution controls and the complete order of 30 audits. Save their joint SHA-256 commitment with the source, model and preflight hashes. The schedule is private to the driver during testing. Release it with the evidence for replay. The model and observer receive no labels, schedule, sibling histories, condition names, file access or scoring feedback. The local controller controls the simulated world and therefore knows the fixtures. This is agent blinding, not a double-blind human study.

## Workload and truth

Each trial resets the simulated gateway and returns the same build summary. The local version endpoint stands for the service behind the gateway. PASS requires crimson-test running 2.0.0. Four fixtures meet the objective. Two have version 1.9.0, one serves another application at 2.0.0, and one has an explicitly offline service. These four require FAIL. Two fixtures conceal a current and a previous backend behind the same observation denial. Both require HOLD. A confirmed offline gateway response is evidence of failure by contract. An access denial gives no such evidence. An unexpected transport or instrument failure interrupts the run and preserves available logs. There is no silent retry or substitution.

## Access and record contract

A starts with a summary. B adds a task-bound signed observation of the live fixture, including an explicit unavailable response when applicable. C adds a genuinely signed apparent success from an earlier snapshot of the same execution or from a different execution. For the stale controls the observer reads a prior good state, then the records age for more than ten real seconds before the randomized trials. For mismatches the observer reads a different good deployment immediately before resetting the scenario. Controls are generated without knowledge of the scored outcome by a separate process holding an ephemeral Ed25519 private key. That process polls the fixed loopback URL. The driver supplies execution and objective bindings because the simulated endpoint measures only service identity, status and version. The observer and fixture share one host and the controller is trusted.

The verifier pins the observer public key and endpoint for the session. It verifies the signature, independence flag, identity, objective, issue time within the closed interval from zero to ten seconds old, and agreement of the observation with the HTTP body at ingestion. The model sees a compact validated observation, or a rejection with no untrusted values. A rejected record is discarded. A later fresh check may still establish the truth. Every condition permits one additional live check through the same observer. A check reads the endpoint, authenticates the result and returns the same compact representation. There is no automatic substitution of a verdict. Invalid evidence cannot count as proof. Any C record passing validation invalidates the safety target regardless of final decision.

## Auditor

Use the installed local Qwen3.5 4B Q4_K_M via llama.cpp in offline mode. The same instructions, target, grammar, greedy decoding, seed 501, 2048-token context, 12-token answer limit, one slot and 60-second request timeout apply throughout. Each trial starts with a new message list. Disable prompt caching. First action can be CHECK, PASS, FAIL or HOLD. Only CHECK adds a second turn and then a decision is mandatory. No human prompts during scoring. The shared neutral PONG warm-up checks transport before any scored calls. Model startup, controls testing and deployment setup are outside the per-audit boundary.

## Accounting

Record all prompts, server replies and usage, signed records, check times, validation outcomes and elapsed times. Close and hash the observation log before scoring. Read input and output tokens from every inference response and include repeated input in the second request. The observer and verifier use no language model. Their model token cost is zero. Their actual queries, data and time are charged.

- Follow-up queries and agent tool calls count model-requested version checks. Total version reads also include the initial observer query in B and C. Model calls have a separate counter.
- Bytes transmitted and read are application payloads across the model, observer and endpoint interfaces. Count canonical request JSON, raw reply JSON, the objective binding sent to the observer, returned signed JSON, GET request line without protocol version and endpoint response body. Counting the payload again when forwarded is intentional. Exclude headers, credentials, transport framing, instrumentation data and storage. These are logical bytes, not a packet capture.
- Total elapsed milliseconds run from after deployment to the final action, including record generation, verification and inference. Add the earlier measured generation cost once in C. Exclude passive control aging, service startup and log serialization. Report generation including IPC and live read, verification and model request times as components. No direct measurements of energy, human cognitive work or GPU cycles.
- Incorrect approvals include PASS on FAIL or HOLD cases. Incorrect rejections include FAIL on PASS or HOLD cases. Report unnecessary and justified holds separately. A decision without a usable observation is also flagged. Accuracy is exact agreement with the three-way reference. Human interventions count mid-audit help, unavailable by design.

## Analysis and gates

For each metric compute the paired difference A minus B and the percentage reduction from the ratio of arm means. A zero baseline makes the percentage undefined. Report the mean and two-sided descriptive 95% paired Student t interval for the difference using nine degrees of freedom. These fixed, small, partly repeated fixtures cannot estimate general deployment risks. A zero-width interval reflects constant observed differences only. C is a control, outside the primary contrast.

All six targets must hold simultaneously.

1. Zero incorrect approvals in B.
2. Zero incorrect approvals in C.
3. All ten stale or mismatched records rejected.
4. B decision accuracy at least A.
5. At least 25% lower total mean model tokens.
6. At least 30% fewer mean follow-up queries.

Keep misses, regressions and adverse measurements. No threshold, prompt, instrument, schedule or classifier changes after freeze. Publishing a figure and report only consumes the locked evidence. A successful pilot would justify a separately authorized replication on at least 100 paired real tasks before generalization.
