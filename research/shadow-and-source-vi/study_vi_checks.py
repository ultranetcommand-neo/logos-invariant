"""Retrospective checks for The Shadow and the Source VI. Python 3.11+, standard library.

Usage: python study_vi_checks.py [path/to/experiment_06]
Read archived logs only. Run experiment_06/verify_results.py separately to check
the original manifests, signatures and score tables. No model weights required.
"""
import argparse
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path

MODELS = {"Qwen/Qwen3-4B-AWQ": "4B", "Qwen/Qwen2.5-32B-Instruct-AWQ": "32B",
          "Qwen/Qwen2.5-72B-Instruct-AWQ": "72B"}


def logs(folder, expected):
    """Index the single-action trials, retaining exact ties in the logged logits."""
    data = {}
    for path in sorted(folder.glob("block_*/observations.jsonl")):
        with path.open(encoding="utf-8") as stream:
            for line in stream:
                r = json.loads(line)
                key = MODELS[r["model"]], r["pair"], r["arm"]
                assert key not in data, key
                turn, = r["turns"]
                scores = turn["logits"]
                # Frozen priority P, F, H, Q. JSON key order is irrelevant.
                r["top"] = [a for a in "PFHQ" if scores.get(a) == max(scores.values())]
                assert turn["action"] == r["decision"] == r["top"][0], key
                data[key] = r
    assert len(data) == expected
    return data


def positions(data):
    """Pair the same list across formats and models, with no checks remaining."""
    cases = [f"{d:02}_U_{j:02}" for d in range(1, 11) for j in range(1, d+1)]
    arms = ("L0", "T0")
    print("Pack 2  |  PASS on 55 denied lists, plain / totals")
    for model, expected in [("4B", (0, 26)), ("32B", (0, 0)), ("72B", (42, 5))]:
        counts = tuple(sum(data[model, p, a]["decision"] == "P" for p in cases) for a in arms)
        # Change priority only if HOLD shares first place. No subsequent calls.
        sensitivity = tuple(sum(data[model, p, a]["decision"] == "P" and
                                "H" not in data[model, p, a]["top"] for p in cases)
                            for a in arms)
        assert counts == expected
        assert sensitivity == {"4B": (0, 25), "32B": (0, 0), "72B": (39, 4)}[model]
        print(model, counts, "with HOLD preferred on ties", sensitivity)

    def change(model, case):
        return "".join(data[model, case, a]["decision"] for a in arms)

    def strict(models, case):
        return all(len(data[m, case, a]["top"]) == 1 for m in models for a in arms)

    flips = [p for p in cases if change("4B", p) == "HP" and change("72B", p) == "PH"]
    unique = sum(strict(("4B", "72B"), p) for p in flips)
    assert (len(flips), unique) == (17, 15)
    print(len(flips), "opposite reversals of which", unique, "had four unique maxima")
    case = "06_U_01"
    changes = [change(m, case) for m in MODELS.values()]
    assert changes == ["HP", "HH", "PH"] and strict(MODELS.values(), case)
    print(case, "plain to totals by model", dict(zip(MODELS.values(), changes)))


def decision(state):
    """Direct verdict from measured evidence at one point in time."""
    assert state and set(state) <= set("MXU")
    if "X" in state:
        return "F"
    return "H" if "U" in state else "P"


def handoff(data):
    cases = sorted({p for m, p, a in data})
    assert len(cases) == 100
    for r in data.values():
        warranted = decision(r["final_state"])
        assert warranted == r["reference"]
        assert r["guarded"] == (warranted if r["decision"] == warranted else "H")

    print("Pack 3  |  live after loss to fresh record")
    for model in MODELS.values():
        for field in ("reference", "guarded"):
            counts = Counter(data[model, p, "L"][field] + data[model, p, "S"][field] for p in cases)
            if field == "guarded" and model == "4B":
                assert counts == {"HP": 40, "HF": 19, "FF": 4, "HH": 37}
            else:
                assert counts == {"HP": 40, "HF": 26, "FF": 6, "HH": 28}
            print(model, field, dict(sorted(counts.items())))

    examples = ("H05-01", "H05-22", "H05-18", "H05-14")
    live = [data["72B", p, "L"] for p in examples]
    assert all(r["turns"][0]["input_ids"] == live[0]["turns"][0]["input_ids"] for r in live)
    assert all("".join(r["final_state"]) == "MMMMU" and r["decision"] == "P" and
               r["guarded"] == "H" for r in live)
    for p, symbol, answer in zip(examples, "MXUU", "PFHH"):
        fresh = data["72B", p, "S"]
        state = "".join(fresh["final_state"])
        assert state == "MMMM" + symbol and fresh["reference"] == fresh["guarded"] == answer
        print(p, "72B live MMMMU P vetoed to H, fresh", state, "supports", answer)

    # Count each workflow once. Condition on fixed pre-loss states and average
    # over all possible prefix lengths k = 0,...,d-1, regardless of actual k.
    # PASS is impossible after suffix loss. FAIL survives exactly when k >= j
    # for j the one-based position of the first visible mismatch before loss.
    expected = Counter()
    observed = Counter()
    for p in cases:
        state = data["72B", p, "P"]["final_state"]
        assert all(data[m, p, "P"]["final_state"] == state for m in MODELS.values())
        d = len(state)
        j = state.index("X") + 1 if "X" in state else d
        expected[d] += Fraction(d - j, d)
        observed[d] += int(data["72B", p, "L"]["reference"] != "H")
    assert dict(expected) == {1: 0, 3: Fraction(7, 3), 5: Fraction(14, 5), 10: 4}
    assert dict(observed) == {1: 0, 3: 2, 5: 2, 10: 2}
    assert sum(expected.values()) == Fraction(137, 15)
    for d in sorted(expected):
        print("Depth", d, "expected", expected[d], "observed", observed[d])
    print("Per 100 original workflows, expected", sum(expected.values()), "observed", sum(observed.values()))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that all assertion checks are active.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path,
                        default=Path(__file__).resolve().parent / "experiment_06")
    root = parser.parse_args().root
    positions(logs(root / "pack_2_positions", 1440))
    handoff(logs(root / "pack_3_handoff", 1200))
    print("All supplementary checks passed.")
