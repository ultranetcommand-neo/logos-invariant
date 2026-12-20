# Research series and reproducibility index

Study V is the capstone synthesis, not a replacement for the earlier studies. All paths below refer to the same repository snapshot.

| Study | Contribution | Evidence |
|---|---|---|
| [I — The Shadow and the Source](../shadow-and-source/) | Projection ambiguity and lattice reconstruction | 937,852,533,135 diagonal-support states; four-view connectivity counterexample |
| [II — Textual reconstruction](../shadow-and-source-ii/) | Greek numerical and lexical comparisons | 40,219 comparisons; exact ledgers and controls |
| [III — Recovering links behind a score](../shadow-and-source-iii/) | Coupled predicates, statistical fibers, decision trees | 16 possible link lists; 4/5/6 worst-case binary query bounds |
| [IV — Recovering Greek morphology](../shadow-and-source-iv/) | Closed-panel grammatical recovery | 15 occurrences, 608 comparisons, 137,554-token source census; withheld-row limitations |
| [V — Minimum Sufficient Evidence](README.md) | Task-relative factorization and reconstruction debt | Exact global/local costs and four-state verifier |
| [Gold edge](../shadow-and-source/gold-edge/six-points/) | Five models share six positions | One count identifies the 12D candidate versus the others |
| [Music](../choice-and-ambiguity/) | Creative choice and inverse ambiguity | 79/80 pairs distinguished by counts; BWV 324 collision |
| [Five-layer order](../five-layer-reconstruction/) | Direction recovery | One sign bit in 28 full-precision profiles |
| [Translation](../translation-audit/) | Source retrieval across translations | 39 stable unique listed sources under the stated threshold |
| [IT³ geometry](../it3-four-conditions/) and [stability](../it3-stability/) | Separate angular identification from dynamical stability | Alternative layouts and 48 dynamic comparisons |
| [IAM / antipodal projection](../antipodal-projection/) | Hidden paired directions | Scoped linearized observability results |
| [Spin ice](../spin-ice/) | Local transition bounds | Exhaustive finite local checks |
| [Bars comparison](../itzhak-bars/) | Simplex combinatorial comparison | Exact face counts, no implied physical equivalence |
| [Crimson OS](CRIMSON_OS_SPEC.md) | Proposed operational evidence contract | Archived playback replay, 27 valid trials; future A/B protocol |

## Reproduce

From the complete repository snapshot, run Python 3.11+:

```sh
python -B verify.py
python -B research/shadow-and-source-v/verify.py
```

For the pinned Greek source replay, follow [source instructions](../../textual/README.md) and use `python -B verify.py --source /path/to/sblgnt`. Separate scientific simulations and original music replay have their own dependencies and instructions. The root manifest covers the listed files, not every possible external source. Preserve [NOTICE](../../NOTICE) and upstream licenses.

The original Study V and public article snapshot passed GitHub CI at [c5b5077](https://github.com/ultranetcommand-neo/logos-invariant/commit/c5b5077b46447b67994d41fa84cf3f087b6becee). The publication-preparation commit adds documentation and metadata, not new experimental results.

## Interpretation

The factorization and coding theorems are established mathematics. Original contributions are the scoped experimental comparisons, exact finite query costs and proposed verification architecture. The statistical rotations are retrospective, not authorship probabilities. No measured energy, token or cognitive savings are claimed. The Greek panel is not a general-purpose decoder. See [theorems](THEOREMS.md), [cost ledger](RECONSTRUCTION_DEBT.md) and [historical sources](WHEELER_SHANNON_LANDAUER.md).
