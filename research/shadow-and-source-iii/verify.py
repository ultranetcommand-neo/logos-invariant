"""Replay both counting methods, all deletion checks, witnesses and optimal trees."""
import json
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent


def replay(name):
    output = subprocess.check_output(
        [sys.executable, "-B", "-X", "utf8", str(HERE / (name + ".py"))],
        cwd=HERE, text=True, encoding="utf8",
    )
    if output.strip() != (HERE / (name + ".txt")).read_text(encoding="utf8").strip():
        raise ValueError(f"Unexpected results from {name}.py")


def main():
    for test in ("deletions", "coupled", "crosscheck", "conditioning", "queries"):
        replay(test)
    # The general joint calculation and the four-link reduction should agree.
    model = json.loads((HERE / "exact.json").read_text(encoding="utf8"))
    recovery = json.loads((HERE / "results.json").read_text(encoding="utf8"))
    counts = recovery["lists"]
    total = sum(counts.values())
    flags = model["counted"]["books"]["all_track_flags"]
    for k, p in flags["pmf"].items():
        eligible = sum(n for mask, n in counts.items() if mask.count("1") == int(k))
        if Fraction(eligible, total) != Fraction(p):
            raise ValueError(f"Different probability for {k} links")
    if total != flags["placements"] or Fraction(flags["specific"]) != Fraction(19, 147):
        raise ValueError("Observed class or specific link differs")
    print("PASS The Shadow and the Source III, 57/74 chains, 8 controls, "
          "16 lists, 48 combinations, 4/5/6 worst-case bounds and two optimal means")


if __name__ == "__main__":
    main()
