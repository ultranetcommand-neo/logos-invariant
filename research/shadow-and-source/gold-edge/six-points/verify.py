"""Verify Appendix C from the saved report, exact projections and direct face counts."""

import csv
import subprocess
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "results"
TARGET = (9, 12, 15, 21, 24, 27)


def run(script):
    return subprocess.check_output(
        [sys.executable, "-X", "utf8", "-B", script], cwd=HERE, text=True, encoding="utf8"
    )


def count_faces(n, ranks, intervals):
    """Average projected vertex coordinates on one edge, keeping exact hits."""
    # In half-edge units the endpoints are 0 and 2. Each other vertex maps to 1.
    coordinates = (0, 2) + (1,) * (n - 2)
    whole = sum(coordinates)
    counts = Counter()
    off_grid = 0
    for k in ranks:
        # For large faces, subtract the omitted vertices from the full sum.
        # combinations distinguishes equal coordinate values by vertex position.
        for subset in combinations(coordinates, min(k, n - k)):
            weight = sum(subset)
            if k > n - k:
                weight = whole - weight
            site, remainder = divmod(intervals * weight, 2 * k)
            if remainder:
                off_grid += 1
            else:
                counts[site] += 1
    return counts, off_grid


def check_models():
    with (HERE.parent / "results" / "models.csv").open(encoding="utf8", newline="") as src:
        models = [(int(r["vertices"]), tuple(map(int, r["ranks"].split()))) for r in csv.DictReader(src)]
    if len(models) != 51 or len(set(models)) != 51:
        raise ValueError("Expected 51 distinct source models")
    with (RESULTS / "models.csv").open(encoding="utf8", newline="") as src:
        for (n, ranks), row in zip(models, csv.DictReader(src), strict=True):
            counts, off_grid = count_faces(n, ranks, 36)
            if counts.total() + off_grid != 2080:
                raise ValueError(f"Wrong face total for {n}, {ranks}")
            sites = tuple(sorted(set(counts) - {0, 18, 36}))
            expected = {
                "vertices": str(n),
                "ranks": " ".join(map(str, ranks)),
                "interior_sites": " ".join(map(str, sites)),
                "distinct": str(len(sites)),
                "matches_sites": str(int(sites == TARGET)),
                "count_at_9": str(counts[9]),
                "at_endpoints": str(counts[0] + counts[36]),
                "off_grid": str(off_grid),
                "at_center": str(counts[18]),
            }
            if row != expected:
                raise ValueError(f"Model mismatch for {n}, {ranks}. Expected {expected}, found {row}")


def check_grids():
    for n in (12, 13):
        for m in range(1, 145):
            counts, off_grid = count_faces(n, (2, 3, 6), m)
            interior = [i for i in counts if 0 < i < m and 2 * i != m]
            if (len(interior) == 6) != (m % 12 == 0):
                raise ValueError(f"Six-site rule failed for {n} vertices and {m} intervals")
            if (off_grid == 0) != (m % 12 == 0):
                raise ValueError(f"Grid alignment failed for {n} vertices and {m} intervals")


def main():
    if run("verify_gold_edge.py") != (RESULTS / "verification.txt").read_text(encoding="utf8"):
        raise ValueError("Saved verification.txt differs from verify_gold_edge.py output")
    print(run("projection.py"), end="")
    print(run("illustrate.py"), end="")
    check_models()
    check_grids()
    print("PASS Saved report, direct enumeration of 51 models, grid rule for 1 to 144 intervals on both simplices")


if __name__ == "__main__":
    main()
