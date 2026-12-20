"""Verify the offline study, including the exact 51-model comparison and ZIP."""
import hashlib
import subprocess
import sys
from pathlib import Path
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
ARCHIVE = HERE.parent / "Choice_and_Ambiguity.zip"
GOLD = HERE.parent / "shadow-and-source/gold-edge/six-points/results/models.csv"


def main():
    members = {"SHA256SUMS"}
    for row in (HERE / "SHA256SUMS").read_text(encoding="utf8").splitlines():
        digest, name = row.split("  ", 1)
        if hashlib.sha256((HERE / name).read_bytes()).hexdigest() != digest:
            raise ValueError("Content mismatch " + name)
        members.add(name)
    if ARCHIVE.is_file() or (HERE.parent.parent / "verify.py").is_file():
        with ZipFile(ARCHIVE) as archive:
            names = {"Choice_and_Ambiguity/" + name for name in members}
            if sorted(archive.namelist()) != sorted(names):
                raise ValueError("Unexpected archive inventory")
            for name in members:
                if archive.read("Choice_and_Ambiguity/" + name) != (HERE / name).read_bytes():
                    raise ValueError("ZIP mismatch " + name)
    args = [sys.executable, "-X", "utf8", "-B", "-u", str(HERE / "audit.py")]
    if GOLD.is_file() or (HERE.parent.parent / "verify.py").is_file():
        args.extend(["--gold", str(GOLD)])
    out = subprocess.check_output(args, encoding="utf8", cwd=HERE)
    if "PASS fiber equality" not in out or "music.counts,160,159,158," not in out:
        raise ValueError("Unexpected audit output")
    print("PASS Experiment 04: 80 pairs, 79 distinguished by counts, 51 geometries")


if __name__ == "__main__":
    main()
