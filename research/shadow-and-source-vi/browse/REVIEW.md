# Evidence review for Experiment 06

An independent Inspector General review used a separate Codex context and local, read-only evidence. The review covered the original result archives and pre-run records. It did not re-run the GPU or attest the host. The offline checker performs an additional replay on the extracted deliverable.

## Pack 1

The reviewer reconstructed 475 artifact checkpoints, 1,200 audit records and 3,037 action choices. All 2,850 signatures verified. The 150 injected expired records and 150 injected misbound records were rejected. Beyond the injected controls, 149 ordinary S records expired across 31 trials and 105 ordinary C records expired across 22 trials. All of those queue expirations occurred in the 72B block.

All 269 fresh automatic-versus-signed pairs had identical prompts, input IDs, actions and token counts. Only the 32B model cleared the six engineering targets. The 72B model made the same 14 unsupported approvals per condition, including six hidden omissions. The reviewer detected an altered signed denial in an in-memory negative test.

## Pack 2

The reviewer reproduced the 1,440 first actions and confirmed all reported unknown-approval counts. Case 03_X_01 changed from HOLD to PASS for 4B after adding the correct totals. Case 09_U_04 changed from a check request to PASS for 72B, despite an aggregate improvement with totals. An in-memory change to a logged 4B action was detected.

## Pack 3

The reviewer reconstructed 475 artifact checkpoints, 1,200 audits, 2,850 signatures, all 60 mean rows and 2,700 paired intervals. The full set of 1,425 expired records was rejected. All 1,425 fresh records passed. S matched P and E matched L for all 300 pairs in each contrast, including prompts, input IDs, raw and guarded actions. Expiration doubled read attempts relative to live access after loss.

The 4B model with the veto recovered 59 supported decisions. Both larger models with the veto recovered 66, as did the direct rule. The 72B model issued 34 unsupported approvals spanning 15 workflows. Sixteen of these involved seven actually broken builds. All 34 became holds. An in-memory modification of the signed denial to a match failed verification. The independent reviewer checked the underlying data and tables before this final narrative was drafted.

## Disposition

The independent review accepted the finite findings in all three sealed packs. Only 32B met all Pack 1 targets. Only 72B met the strict improvement criterion for adding totals in Pack 2, with residual errors. Every guarded configuration met the Pack 3 criteria. None of these observations licenses a blanket performance or safety claim.

The offline checker also challenges a future issue time, the exact validity boundary, expiration one nanosecond later, a changed checkpoint and a rewritten observation. The original saved Colab notebook has 15 executed cells, 29 persisted outputs and no recorded cell errors. The archived source strings for the three programs and protocols and all three launch digests match their frozen copies.

## Interpretation and limits

- Each pack was frozen before its own scored calls. Packs 2 and 3 were designed after seeing earlier results. They test follow-up questions. They are not independent replications of Pack 1.
- The observer read real generated files separately from the builder function. Both lived inside one trusted process. Signing with local ephemeral keys makes record checking testable but does not establish independent control of the host.
- Logs contain prompts, input IDs, eligible logits, outputs and timestamps. The replay checks the exact rendered text, lengths and greedy choice. It cannot reproduce neural logits or authenticate the execution environment independently. The model loader preflight compared sampled columns in 14 projections per model against dense arithmetic and checked P and F outputs. This is a partial implementation check.
- The models saw compact, already categorized status symbols. This makes direct deterministic evaluation possible and limits claims about autonomous agents. The 4B configuration comes from another model family. No causal effect of parameter count is established.
- The GPU was shared sequentially across blocks. Raw durations are machine-specific. Recorded timing includes upstream observations in the relevant arms and excludes waiting in the batch queue. Artifact sizes, failed access attempts and logical interface payloads are reported separately. No energy, vendor invoice or live deployment measurement was made.
- These checks accept finite experimental observations only. There is no production qualification, installation, release approval or deployment safety guarantee.

## Identifying the reviewed data

The environment archive SHA-256 is `f34ded9629b9426013b9540d248baf5c85c8b7298318b80c4b7091d17b0188d4`. The historical pilot ZIP SHA-256 is `4ef7de720a40eb3ebe0b4bf1884ae6c2ce7e171c333e4b5674c40c72e6dd505c`. The complete file inventory is [MANIFEST.sha256](MANIFEST.sha256).

All recorded times below are UTC on 20 December 2026. Each pre-run manifest predates its scored start.

| Pack | Frozen | Started | Closed |
|---|---|---|---|
| 1 | 06:54:48 | 06:55:28 | 07:22:01 |
| 2 | 07:23:14 | 07:23:38 | 07:34:43 |
| 3 | 07:37:28 | 07:37:56 | 07:46:30 |

### Pack 1 SHA-256

- Manifest `0dcbef5ff182d73878c7a58d15b5c56eb5bc299b9d69f2fbc01bbdb30bcef37e`
- Pre-run archive `a2caafd969ba5ba101c4eb19b553b124357b150b6092056fc09f95e1e89f94e4`
- Result archive `4450141bd56829ce286ad95c83519e30205a0a1b40e62cffdf70537efb83cee8`

### Pack 2 SHA-256

- Manifest `ce4993726e799dadc709f3a347a91d54bdb9c053d6b9744b7481375cec69c282`
- Pre-run archive `ea503674658338afacb9cac7d4f3aa3bfde36418f896d8c00d5578a021882391`
- Result archive `8ffbcd6863ce65882f77b1dcc3c654556f1cbc5f2a6a4a3eaf6b817f89417526`

### Pack 3 SHA-256

- Manifest `824a7df494aa7a5877c6d7f56c78e93e66b2de8cd6b519f33b5c8f61fc2c24fa`
- Pre-run archive `6e7203aed000e7a8c08b2298b5c442d2173689b518540ab79fbf90c364f46fca`
- Result archive `f687c06a1d2c8d275852dba3359c1ce1b78471fc613dffe966c2fa182fbc727c`
