"""Build or check the offline companion to The Shadow and the Source v1.2."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
STUDY = Path("research/shadow-and-source")
ZIP = ROOT / "research/Gold_Edge_Six_Points.zip"
INTRO = """# Six points on the gold edge

Matthew Scott Gibson · Crimson University · 19 December 2026 · The Shadow and the Source v1.2

1. Read [the illustrated paper](research/shadow-and-source/The_Shadow_and_the_Source.pdf) starting on page 13.
2. Open [the lab](research/shadow-and-source/gold-edge/six-points/Gold_Edge_Lab.html) in a browser. Switch the face sizes and compare 11D to 12D.
3. See the [diagram](research/shadow-and-source/gold-edge/six-points/Six_Points.svg), [proof and data guide](research/shadow-and-source/gold-edge/six-points/README.md) and [Bars reading guide](research/itzhak-bars/Bars_Reading_Guide.pdf).

The specified face centers pick out three reflected pairs on 37 sites. Including size 9 adds two positions. The 11D result of 6,666 depends on the choice of which sites to keep. It was compared with an already known score.

## Check the files and rerun the experiments

Extract the entire ZIP first. With Python 3.11 or later, run from this folder.

```sh
python -B research/package_gold_edge.py --offline
```

This checks all file digests, replays the paper, checks the Bars counts and recomputes the Colossians comparison from the included word scores. No network or third-party Python packages are required. To run the two gold-edge appendices alone, use `python -B research/shadow-and-source/gold-edge/verify.py`.

For the optional second sensor implementation and JavaScript tests, run `python -B research/shadow-and-source/verify.py --full` with Node.js installed. The [study notes](research/shadow-and-source/README.md) describe typesetting and sources. Rebuilding the PDFs requires ReportLab. The input scores and source hashes are bundled. Checking the original Greek words also requires the pinned MorphGNT checkout described in [the textual notes](textual/README.md).

This archive includes the full projection study and supporting extracts from [The Logos Invariant](https://github.com/ultranetcommand-neo/logos-invariant). Some references in the notes lead to other studies in the full repository. See LICENSE, NOTICE and datasets/README.md for terms and attribution.
"""


def files():
    # Only the study manifest and explicitly named supporting files enter the ZIP.
    manifest = STUDY / "SHA256SUMS"
    paths = [manifest]
    for line in (ROOT / manifest).read_text(encoding="utf8").splitlines():
        digest, name = line.split("  ", 1)
        if Path(name).is_absolute() or ".." in Path(name).parts:
            raise ValueError(name)
        path = STUDY / name
        if sha256((ROOT / path).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Study checksum mismatch for {name}")
        paths.append(path)
    paths.extend(map(Path, (
        "LICENSE", "NOTICE", "research/package_gold_edge.py",
        "research/itzhak-bars/Bars_Reading_Guide.pdf", "research/itzhak-bars/build_guide.py",
        "research/itzhak-bars/Check_Simplex_Counts.py", "research/itzhak-bars/Sources.csv",
        "datasets/README.md", "datasets/psalms.csv", "experiments/audit.py", "results/audit.json",
        "textual/README.md", "textual/verify.py", "textual/source_hashes.csv",
        "textual/results.json", "textual/scores.csv.gz",
    )))
    data = {p.as_posix(): (ROOT / p).read_bytes() for p in paths}
    data["README.md"] = INTRO.encode("utf8")
    data["SHA256SUMS"] = "".join(
        f"{sha256(data[name]).hexdigest()}  {name}\n" for name in sorted(data)
    ).encode("utf8")
    return data


def offline(data):
    for name, content in data.items():
        if (ROOT / name).read_bytes() != content:
            raise ValueError(f"Changed archive entry {name}")
    print(f"PASS {len(data)} unpacked files", flush=True)
    for script in ("research/shadow-and-source/verify.py", "research/itzhak-bars/Check_Simplex_Counts.py"):
        subprocess.run([sys.executable, "-X", "utf8", "-B", script], cwd=ROOT, check=True)
    sys.path.insert(0, str(ROOT))
    from experiments.audit import compute
    from textual.verify import verify
    os.chdir(ROOT)
    verify()
    result = json.loads(json.dumps(compute()))
    if result != json.loads(Path("results/audit.json").read_text(encoding="utf8")):
        raise ValueError("Text totals changed")
    scores = tuple(result[key]["colossians"] for key in ("counted", "omitted"))
    if scores != (6666, 6656):
        raise ValueError(scores)
    print("PASS Colossians 1:17 word scores with and without iota subscript", scores)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    choice = parser.add_mutually_exclusive_group()
    choice.add_argument("--write", action="store_true", help="build the ZIP from the repository")
    choice.add_argument("--offline", action="store_true", help="verify the extracted ZIP and replay the study")
    args = parser.parse_args()
    data = files()
    if args.offline:
        offline(data)
        return
    if args.write:
        with ZipFile(ZIP, "w") as package:
            for name, content in sorted(data.items()):
                info = ZipInfo(name, date_time=(2026, 12, 19, 0, 0, 0))
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                package.writestr(info, content, compress_type=ZIP_DEFLATED, compresslevel=9)
    with ZipFile(ZIP) as package:
        if package.namelist() != sorted(data):
            raise ValueError("Archive file list differs")
        for name, expected in data.items():
            if package.read(name) != expected:
                raise ValueError(f"Archive mismatch for {name}")
    print(f"PASS {ZIP.name} matches all {len(data)} expected files")


if __name__ == "__main__":
    main()
