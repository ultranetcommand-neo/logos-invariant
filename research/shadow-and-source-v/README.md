# The Shadow and the Source V

**Minimum Sufficient Evidence and the Cost of Reconstruction**

Matthew Scott Gibson · Crimson University · Crimson Symphony Media LLC

Research preprint · 20 December 2026

Reserved Zenodo DOI: [10.5281/zenodo.25440242](https://doi.org/10.5281/zenodo.25440242) (publication pending).

[14-page preprint](The_Shadow_and_the_Source_V.pdf) · [Manuscript source](paper/manuscript.md) · [Theorems](THEOREMS.md) · [Reconstruction debt](RECONSTRUCTION_DEBT.md) · [Primary references](WHEELER_SHANNON_LANDAUER.md) · [Crimson OS specification](CRIMSON_OS_SPEC.md) · [Exact benchmark ledger](BENCHMARKS.csv) · [Results](results.json)

[Three Physicists Walk Into an Operating System](Three_Physicists_Walk_Into_an_Operating_System.md) · [X share caption](X_SHARE_CAPTION.md)

[Research series index](RESEARCH_INDEX.md) · [Zenodo deposit preparation](ZENODO_DEPOSIT.md)

[Experiment 05 — reported empirical follow-up](../experiment-05-reconstruction-debt/README.md) (raw replay pending).

## The central criterion

For permitted states X, observation I, target Q and allowed measurements M, verify the target when the nonempty fiber F(y) = {x : I(x) = y} lies in one answer class:

$$I(x_1)=I(x_2)\ \Longrightarrow\ Q(x_1)=Q(x_2).$$

The condition says Q factors through I on the relevant domain. It is standard mathematics. The project applies it to concrete, independently replayable examples, with matching and distinguishing witnesses, exact measurement costs, and a proposed software-verification interface. A source can remain highly ambiguous even when a particular conclusion is decided.

| State | Compatible answers to a Boolean claim |
|---|---|
| VERIFIED | True only |
| FAILED | False only |
| UNDERDETERMINED | Both true and false |
| INCONSISTENT | None |

## Results across domains

| Domain | What remains ambiguous | Sufficient additional evidence |
|---|---|---|
| [Lattice tomography](../shadow-and-source/) | Two 37-point grids agree on four exact ray-count views, one connected and one with three components. | One origin-occupancy bit distinguishes the pair. |
| [12D gold edge](../shadow-and-source/gold-edge/six-points/) | Five models have the same six positions. | Site 9 count identifies whether the source is 12D (11 vs 10). Four models remain when the count is 10. |
| [Bach](../choice-and-ambiguity/) | 79 of 80 paired settings separate by pitch-class multiplicity plus rhythm; BWV 324 does not. | One opening-voice distinction identifies the supplied setting of that pair. |
| [Koine Greek](../shadow-and-source-iv/) | Five “tasted” labels cannot distinguish John 2:9 (singular indicative) and Hebrews 6:5 (plural participle). | A Greek singular flag resolves the pair, and all 15 known rows with the annotated labels. Withheld-row test: five correct, ten unanswered with NIV and NLT plus the flag. |
| [Five-layer order](../five-layer-reconstruction/) | Anonymous readings and unordered exact lengths leave two directions in 28 profiles. | One sign bit for the longest jump, given the full-precision readings and lengths. |
| [IT³ / IAM](../antipodal-projection/) | Shared antipodal movements are invisible to linearized even-potential outputs. IAM ray-sum cancellation has the same sign structure but different dynamics. | No number of those linearized even readings and derivatives can distinguish the growing paired perturbation from zero. Other sensors or an altered physical model are needed. |
| [Statistical chains](../shadow-and-source-iii/) | 6.565391×10^53 placements agree on 81 flags and admit 16 possible link lists. | One global or two local binary questions recover the specific John link. Four global, five adaptive local or six static local questions recover the full list, in the worst case. |
| Crimson OS prototype | Four identical withheld receipts came from different underlying playback fixtures. | Independent output and identity evidence, according to the controlled playback contract. |

All claims refer to the explicit families and sensors in the linked studies. An impossibility result for a selected measurement set is not a universal impossibility claim.

## The relational experiment

Genesis 1:1 and John 1:1 add to 6,328 under the counted-iota convention. The first four words of 1 Peter 2:3 also score 2,701. The same endpoint and intervening verses can be reached by adding John 16:10 to a prefix of 15. The older placement score takes a union of eligible intervals and cannot distinguish those links. The new coupled test preserves the identity of the added verse and its relationship to the interval carrying the cornerstone markers. Formally, separate existential matches (∃x A(x)) ∧ (∃y B(y)) do not imply a common witness ∃x (A(x) ∧ B(x)). This is the specific relational information lost in the earlier union-based summary.

With all other books fixed at the original placement, only seven circular John offsets preserve the 81 original indicators. Only the original offset preserves the Genesis–John–Peter link. [Replay all seven offsets and their scores](john.csv). Jointly varying all books within the 81-flag fiber changes the counting problem: the specific link survives in 19/147 of placements, and no qualifying link survives in 86.6638%. Two positive local questions lock the target while leaving 8.485879×10^52 possible placements. They do not determine the other links. These are retrospective marker-rotation calculations using a fixed numerical catalog. They do not estimate authorship probabilities.

## The cost ladder

The previous exact counts imply 0.604437558 bits of conditional Shannon entropy for the full list, 1.141733720 mean globally optimized binary questions (depth 15), 3.496598639 mean adaptive one-book questions (depth cap 5), 3.421768707 with cap 6, and six predetermined local questions. The unrestricted minimum worst-case depth is four, attained by a balanced code with mean four. Study V adds depth-limited global means at depth five and six to ensure like-for-like comparisons. See the [complete ledger](RECONSTRUCTION_DEBT.md).

Shannon's correction channel motivates supplemental source information. Landauer's logical irreversibility characterizes failure of unique inversion, while heat generation requires a physical operation. Wheeler's Twenty Questions discussion motivates distinguishing a fixed underlying state from consistent generated answers. The finite proofs and cost calculations stand independently of a physical or theological interpretation.

There is a direct application to Crimson OS. The original instruction, selected entity, execution, and observed outcome must remain linked. A verifier may need only a small, reliable correction rather than the complete source. The proposed [Inspector General contract](CRIMSON_OS_SPEC.md) specifies the four states, evidence requirements and escalation behavior. An A/B protocol for future agent-cost and workload measurements is included. No deployment change or energy/cognitive-load savings are claimed.

## Replay

From the repository with Python 3.11 or newer and the standard library:

```sh
python -B research/shadow-and-source-v/verify.py
python -B verify.py --source /path/to/pinned/sblgnt
```

The Study V replay exhausts the constructed four-view cube fiber, checks gold-edge, music, morphology and direction tables, computes the exact chain masses and independently solves the finite query optimization, checks the four Boolean decision states, and reclassifies the archived experimental playback receipts. Root verification also replays the upstream calculations and checks the manifest, including the earlier exact harmonic ranks, spectra ledgers, and source-based Greek checks when supplied. Standalone verification relies on prior published datasets. The CSV and JSON can be regenerated with the study verifier's `--write` flag.

The playback ledger and decision code were copied from the author's Experiment 03 on 19 December 2026. The original dataset had four randomized blocks with one invalid fixture. This repository includes the compact classified receipts and decision rule, not raw audio or browser acquisition. The [source baseline](https://github.com/ultranetcommand-neo/Crimson-OS/blob/2c80015f5f19d85ddefcbb2c11713324fdf7082e/runtime/crimsonos/src/crimsonos/ig.py) was the published scaffold then available. The replay tests all valid receipts, not unseen failures or a live installation.

## Authorship, limitations and reuse

The theoretical condition and coding bounds are established mathematics. This preprint synthesizes original project experiments, cross-domain certificates and exact query models. It was prepared with AI-assisted research, code and drafting. It is self-published, not peer-reviewed. All historical sources are specified in the references document. The supplied code is Apache 2.0, with inherited dataset rights as documented in the [repository notice](../../NOTICE). This work preserves the theological motivation of the Logos Invariant and separates it from what the mathematical model establishes.

To rebuild the illustrated PDF, install [the pinned ReportLab version](paper/requirements.txt) and run `python paper/build.py` from this directory. The renderer reuses the original project's Inter, Lora and DejaVu Sans fonts and license files. PDF rendering is separate from the standard-library verification.
