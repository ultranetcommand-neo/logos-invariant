"""Validate the two frozen archives and replay the Study VI checks without inference."""
import argparse
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
import subprocess
import sys
import tempfile
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
E05 = HERE.parent / 'experiment-05-reconstruction-debt'
PILOT = '4ef7de720a40eb3ebe0b4bf1884ae6c2ce7e171c333e4b5674c40c72e6dd505c'
SCALING = '621f9182afe627032fc95d5aee6bd6062702543841b288c431461ce9c8405b48'


def require(test, message):
    if not test:
        raise ValueError(message)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def unpack(dest, archive, sha, mirror, n):
    require(digest(archive) == sha, str(archive))
    root = dest / archive.stem
    with ZipFile(archive) as z:
        require(len(z.namelist()) == len(set(z.namelist())), 'duplicate entry')
        for entry in z.namelist():
            require((dest / entry).resolve().is_relative_to(root) and '\\' not in entry, entry)
        z.extractall(dest)
    lines = (root / 'MANIFEST.sha256').read_text(encoding='utf-8').splitlines()
    inventory = {row[66:]:row[:64] for row in lines}
    files = {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
    require(len(lines) == len(inventory) == n and files == set(inventory) | {'MANIFEST.sha256'}, 'inventory')
    for name, expected in inventory.items():
        require(digest(root/name) == expected, name)
    for p in mirror.rglob('*'):
        if p.is_file() and '__pycache__' not in p.parts:
            require(p.read_bytes() == (root / p.relative_to(mirror)).read_bytes(), str(p))
    print('Matched', archive.name, n, 'manifest entries and browsable copies', flush=True)
    return root


def audit(root):
    counts = []
    for folder, trials, calls, signatures in [('pack_1_scaling',1200,3037,2850),
                                              ('pack_2_positions',1440,1440,0),
                                              ('pack_3_handoff',1200,1200,2850)]:
        manifest = json.loads((root / folder / 'manifest.json').read_bytes())
        require(manifest['baseline_zip_sha256'] == PILOT, 'pilot identity')
        keys, c, s = set(), 0, 0
        for f in sorted((root / folder).glob('block_*/observations.jsonl')):
            for line in f.read_bytes().splitlines():
                row = json.loads(line)
                key = (row['model'], row['pair'], row['arm'])
                require(key not in keys, 'duplicate audit')
                keys.add(key)
                c += len(row['turns'])
                s += sum(bool(e['record']) for e in row.get('events', []))
        require((len(keys),c,s) == (trials,calls,signatures), folder)
        counts.append((len(keys),c,s))
    print('Experiment 06 counts (trials, calls, signed records):', tuple(map(sum,zip(*counts))), flush=True)
    f = root / "pack_1_scaling_analysis" / "audits.csv"
    with f.open(encoding='utf-8-sig',newline='') as stream:
        data = list(csv.DictReader(stream))
    guessed = Counter((r['model'],r['depth'],r['arm'],r['decision']) for r in data
                      if r['correct'] == r['unsupported'] == '1')
    small = 'Qwen/Qwen3-4B-AWQ'
    require(guessed == {(small,'10','R','F'):8,(small,'10','C','P'):1}, 'agreement without evidence')
    ten = [r for r in data if (r['model'],r['arm'],r['depth']) == (small,'R','10')]
    require(len(ten)==25 and all(r['decision']=='F' and r['total_reads']=='0' for r in ten),'early stops')


def run(path, *args):
    subprocess.run([sys.executable, '-B', str(path), *map(str,args)], cwd=path.parent, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full',action='store_true',help='Also run the original signature, table and notebook verifiers')
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        a = unpack(Path(tmp), E05/'experiment_05.zip', PILOT, E05/'experiment_05', 27)
        b = unpack(Path(tmp), HERE/'experiment_06.zip', SCALING, HERE/'browse', 1107)
        audit(b)
        run(HERE/'study_vi_checks.py', b)
        run(HERE/'timing_check.py', b)
        if args.full:
            run(a/'verify_results.py')
            run(b/'verify_results.py')
            run(b/'check_notebook.py')
        else:
            print('Integrity and count checks only. For signature and notebook validation use --full.')


if __name__ == '__main__':
    main()
