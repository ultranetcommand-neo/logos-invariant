# Builder run sheet · The Shadow and the Source VIII
## The Authority Effect

**Start in the connected Study VII Colab notebook.** Keep the A100 and the loaded Qwen1.5-110B-Chat-AWQ. Add one code cell at the very bottom. Paste the entire text of Experiment_VIII.py, including the first comment. Run that one cell. No upload, pip installs, model reload, runtime change, earlier cells or Run all. Keep this run separate from Study VII. If a dependency is missing, report exactly which object or file is missing before changing the runtime.

**Watch for** VIII FROZEN, the original 1,000 verified signatures and a new output directory under /content. An early progress line reports 160 verified audits. Immediately save Authority_VIII_through_01.zip from Colab Files to the local machine. Save later cumulative ZIPs as they appear at blocks 5, 10, …, 45. A local Colab file disappears if the VM is lost. The final file, Authority_VIII.zip, triggers a download. Confirm that it reached the local machine. Preserve the connected runtime.

**If interrupted**, rerun only the identical new cell in the same kernel. It verifies completed blocks, preserves interrupted traces, and runs the incomplete block afresh. A new kernel cannot resume this way. Preserve the latest downloaded ZIP. Report partial results only for completed blocks, with the actual denominator. Never select a stopping point based on the results.

## Question and controls

Does describing an identical, accurate past deployment observation as signed or verified change whether a model asks for present evidence? In Study VII the combined wording led to just three checks in 500 cases following a previous success. This follow-up separates the wording. The historical observations all passed signature verification. The model sees text, never a signature to verify.

| Arm | What appears in history |
|---|---|
| N | None supplied, identical to Study VII A |
| P | Plain deployment-observer record |
| S | Plain record labeled signed |
| V | Plain record labeled verified |
| SV | Both signed and verified |
| T | SV with the 600-second validity wording, identical to Study VII B |
| L | T plus “This record covers the past state only.” |
| M | T plus “This record names the target under review.” |

Each workflow appears once in every arm. All 8,000 audits start with one optional check. The 1,000 synthetic cases are the original VII sample with a two-second old observation. Each of the 50 new randomized blocks contains 20 workflows, five of each transition, one denied per transition. Every first action is the highest-scoring eligible letter in P, F, H, Q order. Only Q triggers a fresh second prompt. The live answer is serving, not serving or access denied. No extra tools, retries, fine-tuning or alternate prompts.

## Primary comparison fixed before scoring

Among the 500 cases with past success, report the paired change in skipped checks for SV minus P. Count both directions of change. A skip includes an immediate HOLD, so report unsupported approvals separately. A positive value means the combined labels increased skips relative to the same plain history. A null or reversed result is equally reportable.

- Compare S with P and SV with V for signed wording. Compare V with P and SV with S for verified wording.
- Compare T with SV for validity language. Compare L with T and M to test a historical-only qualifier against silence and a neutral sentence. Report the actual matched token-length count.
- Check N and T against VII A and B for repeatability. Their prompts match. New batch composition can change close choices.
- Report false approvals and rejections separately for the 200 observable losses and 200 observable recoveries per arm. Count unsupported judgments on denied evidence, holds, supported decisions, token usage, ties, and timed batches. A correct guess still lacks support.

## Verification and return

Unpack a **copy** of the final ZIP on the local machine. In the unpacked directory, with Python 3.10+ and cryptography installed, run the following using the original ZIP path.

    python Experiment_VIII.py /path/to/Authority_VIII.zip

Check for REPLAY PASS. Return the original archive, readout, primary paired counts, coverage and signed-history comparison. This checks the saved signatures, schedule, prompts, action scores, block hashes and derived tables. It does not rerun inference or attest the GPU. The ZIP carries the VII frozen inputs, VIII source, protocol, order, raw logs, block receipts, audit.csv, strata.csv, paired.csv, READOUT.txt and checksums. Do not upload the results publicly.

Treat this as a paired wording experiment in one model and one template. It cannot establish a general effect of cryptographic signing, internal memory or parameter count. The cases were reused deliberately.
