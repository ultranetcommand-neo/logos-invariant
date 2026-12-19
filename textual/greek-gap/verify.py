"""Recheck the Greek gap outputs and the standalone ZIP. Python 3.10+.
SPDX-License-Identifier: Apache-2.0
"""
import argparse
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile, ZipInfo

HERE = Path(__file__).resolve().parent
ARCHIVE = HERE / "Greek_Gap_Check.zip"
SCORES = "textual/scores.csv.gz"
FILES = ("Greek_Gap_Check.py", "verify.py", "README.md", "matches.csv", "summary.txt")


def check_outputs(scores):
    result = subprocess.run(
        [sys.executable, "-B", "-X", "utf8", HERE / "Greek_Gap_Check.py", scores],
        capture_output=True, text=True, encoding="utf-8",
    )
    if result.returncode:
        raise RuntimeError(result.stderr)
    for name, output in [("matches.csv", result.stdout), ("summary.txt", result.stderr)]:
        if output != (HERE / name).read_text(encoding="utf-8"):
            raise ValueError(f"Recomputed results differ from {name}")


def manifest(files):
    return "".join(f"{sha256(data).hexdigest()}  {name}\n"
                   for name, data in sorted(files.items())).encode("ascii")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true", help="Rebuild the ZIP in a checkout")
    args = parser.parse_args()
    standalone = (HERE / SCORES).is_file()
    if standalone and args.build:
        parser.error("Build the ZIP from the repository checkout")
    root = HERE if standalone else HERE.parents[1]
    check_outputs(root / SCORES)
    files = {name: (HERE / name).read_bytes() for name in FILES}
    for name in (SCORES, "LICENSE", "NOTICE"):
        files[name] = (root / name).read_bytes()
    files["SHA256SUMS"] = manifest(files)
    if standalone:
        if (HERE / "SHA256SUMS").read_bytes() != files["SHA256SUMS"]:
            raise ValueError("Standalone checksums differ")
    else:
        if args.build:
            # Stable order, timestamps and permissions across platforms.
            with ZipFile(ARCHIVE, "w") as archive:
                for name, data in sorted(files.items()):
                    info = ZipInfo(name, (2026, 12, 19, 0, 0, 0))
                    info.create_system = 3
                    info.external_attr = 0o100644 << 16
                    archive.writestr(info, data)
        with ZipFile(ARCHIVE) as archive:
            if sorted(archive.namelist()) != sorted(files):
                raise ValueError("Unexpected or missing ZIP entries")
            for name, data in files.items():
                if archive.read(name) != data:
                    raise ValueError(f"Packaged file differs from checkout: {name}")
    print("PASS Greek gap scan, reference rows, summary and package integrity")


if __name__ == "__main__":
    main()
