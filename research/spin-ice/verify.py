"""Verify this study offline. --full also regenerates the large tables in scratch space."""

import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

BASE = Path(__file__).resolve().parent
CERT = "verification/extensions.csv"


def run(directory, script, *arguments, expected=None):
    result = subprocess.run(
        [sys.executable, "-B", "-X", "utf8", script, *arguments],
        cwd=directory,
        check=True,
        text=True,
        capture_output=False if not expected else True,
        encoding="utf8",
    )
    if expected:
        if json.loads(result.stdout) != json.loads(
            (BASE / expected).read_text(encoding="utf8")
        ):
            raise ValueError(f"Incorrect result for {script}")
        print("PASS", expected, flush=True)


def compare(new, old, key=""):
    """Require matching shapes and discrete entries. Allow roundoff in fields."""
    if type(new) is not type(old):
        raise ValueError("type mismatch at " + key)
    if isinstance(new, dict):
        if new.keys() != old.keys():
            raise ValueError("keys differ at " + key)
        for k in old:
            compare(new[k], old[k], key + "/" + k)
    elif isinstance(new, float) or (
        isinstance(new, str) and any(c in new.lower() for c in (".", "e")) and new != old
    ):
        if not math.isclose(float(new), float(old), abs_tol=1e-11, rel_tol=1e-11):
            raise ValueError("field mismatch at " + key)
    elif new != old:
        raise ValueError("different values at " + key)


def compare_results(tmp, filename):
    path = Path("experiments/results") / filename
    if path.suffix == ".json":
        compare(
            json.loads((tmp / path).read_text()),
            json.loads((BASE / path).read_text()),
            filename,
        )
    else:
        with (tmp / path).open(newline="") as f, (BASE / path).open(newline="") as g:
            for i, (u, v) in enumerate(zip(csv.reader(f), csv.reader(g), strict=True)):
                for j, (a, b) in enumerate(zip(u, v, strict=True)):
                    compare(a, b, f"{filename} row {i+1} column {j+1}")
    print("PASS", filename, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="Regenerate with NumPy and SciPy")
    args = parser.parse_args()
    for line in (BASE / "SHA256SUMS").read_text().splitlines():
        expected, file = line.split("  ", 1)
        if hashlib.sha256((BASE / file).read_bytes()).hexdigest() != expected:
            raise ValueError("Digest mismatch for " + file)
    run(BASE, "tests/test_rejections.py")
    run(BASE, "verification/routes.py")
    run(BASE, "verification/independent.py", CERT)
    run(BASE, "verification/walk.py", expected="verification/walk.json")
    run(BASE, "verification/pin.py")
    run(BASE, "verification/bulk.py")
    run(BASE, "experiments/cell_control.py", expected="experiments/results/cell_control.json")
    with tempfile.TemporaryDirectory() as temp:
        tmp = Path(temp)
        shutil.copytree(
            BASE / "experiments",
            tmp / "experiments",
            ignore=shutil.ignore_patterns("results", "__pycache__"),
        )
        run(tmp, "experiments/shadow.py")
        if args.full:
            run(tmp, "experiments/audit.py")
        else:
            for name in ["states.csv", "translations.csv"]:
                path = "experiments/results/" + name
                shutil.copy(BASE / path, tmp / path)
        run(tmp, "experiments/paths.py")
        results = tmp / "experiments/results"
        for f in sorted(results.iterdir()):
            compare_results(tmp, f.name)
        if args.full:
            expected = {p.name for p in (BASE / "experiments/results").iterdir()} - {
                "cell_control.json"
            }
            if {p.name for p in results.iterdir()} != expected:
                raise ValueError("Incomplete output set")
            shutil.copytree(
                BASE / "verification",
                tmp / "verification",
                ignore=shutil.ignore_patterns("*.csv", "__pycache__"),
            )
            run(tmp, "verification/routes.py", "--generate")
            run(tmp, "verification/independent.py", CERT)
            run(tmp, "verification/walk.py", expected="verification/walk.json")
            # Multiple matchings may realize the same local orientation.
            sys.path.insert(0, str(BASE / "verification"))
            from routes import mask

            def patches(p):
                with p.open(newline="") as f:
                    return {
                        int(row["state_hex"], 16) & mask: int(row["distance"])
                        for row in csv.DictReader(f)
                    }

            if patches(BASE / CERT) != patches(tmp / CERT):
                raise ValueError("Changed local patterns")
            print("PASS regenerated completions and every local distance.")
    print(
        "PASS spin ice ("
        + ("full regeneration" if args.full else "standard-library audit")
        + ")."
    )


if __name__ == "__main__":
    main()
