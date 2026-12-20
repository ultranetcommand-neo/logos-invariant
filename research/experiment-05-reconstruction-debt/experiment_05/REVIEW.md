# Independent review of Experiment 05

**Disposition** — The recorded pilot supports all six predeclared targets.

A separate Codex review agent performed the Crimson Inspector General review on 20 December 2026. The implementing agent prepared this summary of its findings. The reviewer had read-only scope and did not make changes to the pilot. This is an internal independent check of the calculations and evidence.

## Reviewed material

| Object | SHA-256 |
|---|---|
| Frozen protocol and source manifest | `931088c44c81841f2c641a8d2c674884d8a78d287902f0bf5575fd809bf7f8d6` |
| Original observation log | `dc051a2b5f10a2d977cc87199c7a9946c6beb73195f2071f6b1fe550e4cdfa73` |

The reviewer checked the nine locked source and protocol files, preflight, randomized schedule, start and closure records. They independently reconstructed the 28 metrics and paired intervals from 54 uncached model responses and 44 distinct signed records. The three CSV exports and scored trials matched.

## Results and challenges

- A, B and C each classified ten out of ten cases correctly. B and C had no wrong approvals.
- Five expired records and five records from another execution were rejected. The C prompts exposed only a rejection notice. All ten then requested fresh checks.
- Total model tokens fell from 3,509 to 2,485. Follow-up requests fell from ten to four. Endpoint reads rose from ten to fourteen.
- In-memory challenges covered the ten-second boundary and rejected future-dated and altered evidence. Simulating an accepted invalid control or a wrong approval caused the relevant target to fail. These challenges are separate from the 30 scored audits.
- B used more tokens in S01, S02, S05 and S06. In S02 the follow-up observation alone took about 1,002 ms to generate.

The reviewer did not repeat the inference calls, start services, externally attest the model binaries or independently establish host isolation. Ten matched simulations on one trusted host provide no production guarantee. This disposition applies to the identified evidence only.
