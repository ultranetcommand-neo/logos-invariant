"""Verify the files, reproduce the experiments and check the reported values."""

import argparse
import csv
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
PYTHON = [sys.executable, "-X", "utf8", "-B"]


def check(ok, why):
    if not ok:
        raise ValueError(why)


def verify_files(manifest):
    rows = manifest.read_text(encoding="utf8").splitlines()
    for row in rows:
        digest, path = row.split("  ", 1)
        file = manifest.parent / path
        check(
            hashlib.sha256(file.read_bytes()).hexdigest() == digest, "Digest mismatch " + path
        )
    print("PASS", manifest.relative_to(ROOT), len(rows), "files")


def run(*args):
    return subprocess.check_output(args, cwd=ROOT, text=True, encoding="utf8")


def compare(script, target):
    value = run(*PYTHON, script)
    check(value == (ROOT / "results" / target).read_text(encoding="utf8"), "Changed " + target)
    print("PASS", target)


def read_csv(name):
    with (ROOT / "results" / name).open(encoding="utf8", newline="") as src:
        return list(csv.DictReader(src))


def check_paper():
    # Counts on the unique four-site ray, with endpoints and cardinality reported.
    stacks = {}
    for mask in range(1, 16):
        occupied = [i for i in range(4) if mask & (1 << i)]
        key = (len(occupied), min(occupied), max(occupied))
        stacks.setdefault(key, []).append(mask)
    check([v for v in stacks.values() if len(v) > 1] == [[11, 13]], "central pair")
    other = 3**12 * 7**6
    check(2 * other == 125_047_004_418 and 15 * other == 937_852_533_135, "side four")
    triangular = lambda m: m * (m + 1) // 2
    check(19 * 37 == triangular(37) and 7 * 37 + 6 * 19 == 373 == 37 + 3 * 112, "grouping")
    check(37 * 73 == triangular(73) == 4 * 666 + 37 == 2701, "triangle 73")
    check(2701 + 3627 == triangular(112) == 6328, "triangle 112")
    pixels = read_csv("pixels.csv")
    phases = read_csv("phases.csv")
    check((len(pixels), len(phases)) == (192, 12), "sweep length")
    known = {
        (r["pitch"], int(r["phase_u_quarters"]), int(r["phase_v_quarters"])): int(
            r["singleton_sources"]
        )
        for r in pixels
    }
    check(
        [known["0.5", u, v] for u, v in [(0, 0), (0, 2), (1, 0)]] == [162, 5103, 0],
        "half pitch",
    )
    for row in phases:
        pitch = row["pitch"]
        total = sum(known[pitch, u, v] for u in range(4) for v in range(4))
        check(total == int(row["known_unique"]) == int(row["hidden_unique"]), "phase " + pitch)
        if pitch == "0.5":
            check(
                [
                    int(row[k])
                    for k in (
                        "trials",
                        "distinct_images",
                        "shared_images",
                        "hidden_unique",
                        "zero_correct",
                        "zero_wrong",
                        "zero_ambiguous",
                        "zero_inconsistent",
                    )
                ]
                == [81648, 32859, 81, 16065, 162, 0, 4941, 76545],
                "phase follow-up",
            )
    print("PASS stack ambiguity, triangular identities and 979,776 sensor trials")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--full",
        action="store_true",
        help="also run the independent sensor model and Node tests",
    )
    args = parser.parse_args()
    if not __debug__ or sys.flags.optimize:
        raise RuntimeError("Checks require Python assertions. Run without -O.")
    verify_files(ROOT / "SHA256SUMS")
    verify_files(ROOT / "lab" / "SHA256SUMS.txt")
    print(run(*PYTHON, "lab/verify_python.py").strip())
    for pair in (
        ("audit_lab.py", "audit.json"),
        ("cameras.py", "cameras.json"),
        ("four-views/verify_shadows.py", "four_views.txt"),
        ("pixels.py", "pixels.csv"),
        ("phases.py", "phases.csv"),
    ):
        compare(*pair)
    check_paper()
    print(run(*PYTHON, "gold-edge/verify.py").strip())
    if args.full:
        node = shutil.which("node")
        if not node:
            raise RuntimeError("The JavaScript checks require Node.js")
        print(
            run(
                *PYTHON, "pixel_reference.py", "results/pixels.csv", "results/phases.csv"
            ).strip()
        )
        for script in ("lab/verify-shadow.mjs", "lab/examples.mjs"):
            print(run(node, script).strip())
    print("PASS The Shadow and the Source")


if __name__ == "__main__":
    main()
