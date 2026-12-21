# Study IX-C · Lean verification of the Crimson OS Inspector General

**The Shadow and the Source** · Formal supplement to Study IX-B · 21 December 2026

The archived IX-B gate only releases a proposed PASS on a SERVING observation and a proposed FAIL on a NOT SERVING observation. A missing proposal stays missing. The new model checks an additional condition first. **Does the observation actually answer the question being asked, for this target, execution and instant?**

The release contains the [verification report](Study_IX-C_Verification.md), [axiom audit](axioms.txt), [execution log](verification.log), [35 formal results](Audit.lean), and a copy of the [frozen IX-B study](ixb/README.md). IX-C is a local research supplement. The new evidence checks have not been deployed.

## Replay

Install [Lean 4.24.0](https://github.com/leanprover/lean4/releases/tag/v4.24.0) and Python 3.11 or newer. The package includes the toolchain pin for elan. With elan installed, the first command below selects that toolchain. Alternatively set the LEAN environment variable to the absolute path of the matching lean executable. Use a Python virtual environment for the pinned signature library.

```sh
lean --version
python -m pip install -r ixb/requirements-verify.txt
python -B verify.py
```

On Windows, use `py -3.12` in place of `python` if needed. The verification runs offline after installation. No API key, GPU, mathlib or new model inference is needed. A temporary directory holds all compiled objects. The runner exits unsuccessfully for incomplete tables, a raw record mismatch, a failed proof, a reported axiom dependency, or an unexpectedly successful negative control.

## Inspect

| File | Role |
|---|---|
| [Gate.lean](Gate.lean) | Published veto on normalized inputs. Soundness, abstention, preservation, idempotence and the information limit. |
| [Binding.lean](Binding.lean) | Proposed single-observation validation policy. The proof of factual truth has an explicit faithful-observer premise. |
| [Cases.lean](Cases.lean) | Concrete stale and wrong-execution examples and a counterexample with an unfaithful observer. |
| [Rows.lean](Rows.lean) and [Ledger.lean](Ledger.lean) | Finite projection of 162 attempts and theorems about counts, releases and counterfactual scoring. |
| [Audit.lean](Audit.lean) | Checks axiom dependencies of each named theorem. |
| [Export.lean](Export.lean) and [ExportBound.lean](ExportBound.lean) | Emit [16 gate cells](table.tsv) and [24 proposed-policy cases](bound.tsv). |
| [extract_rows.py](extract_rows.py) | Joins first-turn tool results to the ledger by raw-row SHA-256 and reconstructs the Lean inputs. |
| [replay.py](replay.py) | Checks normalized provider calls and archived Python gate against the full Lean table. |
| [bound_demo.py](bound_demo.py) | Exercises the proposed policy using synthetic records and ephemeral Ed25519 keys. |
| [verify.py](verify.py) | Checks the manifest, runs IX-B verification, builds all proofs, regenerates both tables and runs two negative controls. |

The Lean input order follows [attempts.csv](ixb/results/attempts.csv). The first mathematical result to read is `must_abstain`, the first engineering result is `release_iff`, and the boundary of the claim appears in `observer_counterexample`.

Code is supplied under the [Apache License 2.0](LICENSE). IX-B materials retain [their own terms](ixb/README.md#provenance-and-reuse).
