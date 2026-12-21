"""Study VIII offline entry point. Use --full to add the independent and frozen replays."""
import argparse
from hashlib import file_digest
from pathlib import Path, PurePosixPath
import subprocess
import sys
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
ARCHIVE = ROOT / "data" / "Authority_VIII.zip"
FINAL_SHA = "a1e2b1311ea70ba588ee8d3bd5a353c7360b36650c6e024a942d27d0d0992145"


def check_hashes():
    seen = set()
    for row in (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        digest, rel = row.split("  ", 1)
        posix = PurePosixPath(rel)
        path = ROOT / posix
        if (rel in seen or posix.is_absolute() or ".." in posix.parts
                or not path.resolve().is_relative_to(ROOT) or path.is_symlink()):
            raise ValueError("Unexpected manifest path " + rel)
        if path == ARCHIVE and digest != FINAL_SHA:
            raise ValueError("Unexpected final archive hash")
        with path.open("rb") as stream:
            if file_digest(stream, "sha256").hexdigest() != digest:
                raise ValueError("Digest mismatch " + rel)
        seen.add(rel)
    required = {"analysis.py", "Experiment_VIII.py", "validate_raw.py", "verify.py",
                "data/Authority_VIII.zip", "data/WhenTruthExpires_VII_raw.zip",
                "The_Shadow_and_the_Source_VIII.pdf", "manuscript/paper.md"}
    if not required <= seen or sum(s.startswith("data/checkpoints/") for s in seen) != 10:
        raise ValueError("Incomplete manifest")
    with ZipFile(ARCHIVE) as z:
        if z.read("Experiment_VIII.py") != (ROOT / "Experiment_VIII.py").read_bytes():
            raise ValueError("Archived experiment source differs")
    print(f"PASS | Study VIII | {len(seen)} file digests and frozen source", flush=True)


def run(script, *args, stdlib=False):
    flags = ["-S"] if stdlib else []
    subprocess.run([sys.executable, "-X", "utf8", "-B", *flags, str(ROOT / script), *args],
                   cwd=ROOT, check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="Requires cryptography, no GPU or network.")
    args = parser.parse_args()
    check_hashes()
    run("analysis.py", stdlib=True)
    if args.full:
        run("validate_raw.py")
        run("Experiment_VIII.py", ARCHIVE)
    print("PASS | Study VIII | " + ("full evidence replay" if args.full else "standard-library replay"))
