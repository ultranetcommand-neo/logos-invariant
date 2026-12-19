"""Replay every gold-edge calculation and compare all 51 models across methods."""

import csv
from pathlib import Path
import subprocess
import sys

from Gold_Edge_51_to_1 import models, read_faces
from Recover_the_Gold_Edge import enumerate_models, observe
from solve import solve

ROOT = Path(__file__).resolve().parent


def require(value, reason):
    if not value:
        raise ValueError(reason)


def main():
    if not __debug__:
        raise RuntimeError("Use ordinary Python with assertions enabled.")
    for file, *command in (
        ("recovery.txt", "Recover_the_Gold_Edge.py"),
        ("all_models.txt", "Gold_Edge_51_to_1.py", "--all"),
        ("control.txt", "Gold_Edge_342_vs_396.py"),
        ("models.csv", "independent.py"),
    ):
        output = subprocess.check_output(
            [sys.executable, "-X", "utf8", "-B", *command], cwd=ROOT, text=True, encoding="utf8"
        )
        require(output == (ROOT / "results" / file).read_text(encoding="utf8"), file)
    with (ROOT / "results" / "models.csv").open(encoding="utf8", newline="") as src:
        rows = list(csv.DictReader(src))
    keys = [(int(row["vertices"]), tuple(map(int, row["ranks"].split()))) for row in rows]
    require(len(keys) == len(set(keys)) == 51, "duplicate or missing candidate")
    require(keys == sorted(enumerate_models()) == sorted(models(2080)), "candidate space")
    for key, row in zip(keys, rows, strict=True):
        counts = tuple(int(row[field]) for field in ("c_only", "both", "neither", "d_only"))
        require(counts == read_faces(*key), f"direct counts {key}")
        c, b, neither, d = counts
        require(observe(*key) == ((c, b + neither, d), b, neither), f"split {key}")

    split = [528, 1024, 528]
    require(solve()["count"] == 51 and solve(split=split)["count"] == 16, "baseline")
    target = solve(342)
    require(target["status"] == "unique" and target["models"][0]["split"] == split, "342")
    require(solve(396)["count"] == 3, "396 without split")
    pair = solve(396, split)
    require(pair["status"] == "ambiguous" and pair["count"] == 2, "396 with split")
    for selected, n in ((True, 12), (False, 13)):
        one = solve(396, split, selected)
        require(one["status"] == "unique" and one["models"][0]["vertices"] == n, "edge query")
    require(solve(343)["status"] == "inconsistent", "impossible edge count")
    require(solve(342, split, False)["status"] == "inconsistent", "conflicting readings")
    print(subprocess.check_output(
        [sys.executable, "-X", "utf8", "-B", "six-points/verify.py"],
        cwd=ROOT, text=True, encoding="utf8"
    ).strip())
    print(
        "PASS Gold edge: 51 models, 342 identifies one, 396 leaves three or two "
        "depending on the split, all 13 label erasures verified"
    )


if __name__ == "__main__":
    main()
