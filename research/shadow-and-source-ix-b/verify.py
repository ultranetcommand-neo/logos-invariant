"""Read-only release verification. Use --hashes-only for the standard library subset."""
import argparse
import hashlib
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
PILOT = "IX-B_pilot_9a93ea59e4c9.zip"
BUNDLE = "IX-B_supplements_d2dea97361c7.zip"
PINNED = {
    f"data/{PILOT}": "93a993dc603fc08ce2aacd7d1cc777f86ecb371daf0a92cab5f460e59a47d446",
    f"data/{BUNDLE}": "3fb7d0c57acb64cf65fb810b0e50a9f7512f08ebfe1dbac21b449e1732abe699",
}
REQUIRED = set(PINNED) | {
    "verify.py", "requirements-verify.txt", "tools/replay.py",
    "results/replay.txt", "results/attempts.csv", "results/first_verdicts.csv",
}


def check_manifest():
    seen = set()
    for line in (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        expected, name = line.split("  ", 1)
        rel = PurePosixPath(name)
        file = ROOT / rel
        if (not re.fullmatch("[0-9a-f]{64}", expected)
                or name in seen or name == "SHA256SUMS" or rel.is_absolute()
                or ".." in rel.parts or rel.as_posix() != name
                or "\\" in name or ":" in name or file.is_symlink()
                or not file.resolve().is_relative_to(ROOT)):
            raise ValueError(f"Invalid manifest line {line!r}")
        if name in PINNED and expected != PINNED[name]:
            raise ValueError(f"Unexpected source archive {name}")
        with file.open("rb") as stream:
            if hashlib.file_digest(stream, "sha256").hexdigest() != expected:
                raise ValueError(f"Digest mismatch {name}")
        seen.add(name)
    if REQUIRED - seen:
        raise ValueError(f"Missing required file(s) from manifest {sorted(REQUIRED - seen)}")
    with ZipFile(ROOT / "data" / BUNDLE) as archive:
        if archive.read("experiment_09b_supplement/" + PILOT) != (ROOT / "data" / PILOT).read_bytes():
            raise ValueError("The embedded pilot differs from the standalone pilot")
    print(f"PASS | IX-B | {len(seen)} release checksums, both pinned archives and pilot identity", flush=True)


def main():
    if sys.version_info < (3, 11):
        raise SystemExit("Python 3.11 or newer is required")
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--hashes-only", action="store_true",
                      help="Check release digests and archive identity only. No packages needed.")
    mode.add_argument("--full", action="store_true", help="Include offline signature and decision replay (default).")
    args = parser.parse_args()
    check_manifest()
    if not args.hashes_only:
        subprocess.run([sys.executable, "-B", "-X", "utf8", str(ROOT / "tools" / "replay.py")],
                       check=True, cwd=ROOT)


if __name__ == "__main__":
    main()
