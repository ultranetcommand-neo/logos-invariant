"""Recompute the published tables. Requires Python 3.11+."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from zipfile import ZipFile

from controls.markers import markers
from experiments.audit import compute
from textual.verify import verify as verify_text

ROOT = Path(__file__).resolve().parent


def run(script, directory, *args):
    return subprocess.check_output([sys.executable, '-X', 'utf8', '-B', ROOT/script, *args],
                                   cwd=directory, text=True, encoding='utf8')


def verify_ixc():
    study = ROOT / 'research/shadow-and-source-ix-c'
    files = {line.split('  ', 1)[1] for line in (study / 'SHA256SUMS').read_text().splitlines()}
    files.add('SHA256SUMS')
    with ZipFile(study / 'Study_IX-C_Lean_Verification.zip') as archive:
        if sorted(archive.namelist()) != sorted('Study_IX-C/' + name for name in files):
            raise ValueError('IX-C standalone archive inventory differs')
        for name in sorted(files):
            if archive.read('Study_IX-C/' + name) != (study / name).read_bytes():
                raise ValueError('IX-C standalone archive differs at ' + name)
    print(f'PASS IX-C standalone archive matches all {len(files)} files')
    print(run('research/shadow-and-source-ix-c/replay.py', ROOT).strip())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, help='Pinned MorphGNT checkout')
    args = parser.parse_args()
    source = args.source.resolve() if args.source else None
    os.chdir(ROOT)
    for line in Path('SHA256SUMS').read_text().splitlines():
        digest, path = line.split('  ', 1)
        if hashlib.sha256(Path(path).read_bytes()).hexdigest() != digest:
            raise ValueError('Digest mismatch: '+path)
    verify_text(source)
    print(run('textual/greek-gap/verify.py', ROOT).strip())
    if source and markers(source) != Path('datasets/markers.txt').read_text(encoding='utf8'):
        raise ValueError('Marker extraction differs')
    print('PASS Greek scores and chapter controls' + (' including 27 sources and markers' if source else ''))
    result = json.loads(json.dumps(compute()))
    if result != json.loads(Path('results/audit.json').read_text(encoding='utf8')):
        raise ValueError('Text or geometry totals differ')
    print('PASS Hebrew samples, iota comparison and Matthew controls')
    print(run('geometry/verify.py', ROOT).strip())
    print(run('research/spin-ice/verify.py', ROOT).strip())
    if (result['counted']['colossians'], result['omitted']['colossians']) != (6666, 6656):
        raise ValueError('Colossians 1:17 comparison changed')
    print(run('research/itzhak-bars/Check_Simplex_Counts.py', ROOT).strip().splitlines()[-1])
    print(run('research/package_gold_edge.py', ROOT).strip())
    print(run('research/shadow-and-source/verify.py', ROOT).strip())
    source_args = ('--source', str(source)) if source else ()
    print(run('research/shadow-and-source-ii/verify.py', ROOT, *source_args).strip())
    print(run('research/shadow-and-source-iii/verify.py', ROOT).strip())
    print(run('research/shadow-and-source-iv/verify.py', ROOT, *source_args).strip())
    print(run('research/translation-audit/verify.py', ROOT).strip())
    print(run('research/five-layer-reconstruction/verify.py', ROOT).strip())
    print(run('research/it3-four-conditions/check.py', ROOT).strip())
    print(run('research/it3-stability/check.py', ROOT).strip())
    print(run('research/antipodal-projection/check.py', ROOT).strip())
    print(run('research/choice-and-ambiguity/check.py', ROOT).strip())
    print(run('research/shadow-and-source-v/verify.py', ROOT).strip())
    print(run('research/shadow-and-source-vi/verify.py', ROOT).strip())
    print(run('research/shadow-and-source-viii/verify.py', ROOT).strip())
    print(run('research/shadow-and-source-ix-b/verify.py', ROOT, '--hashes-only').strip())
    verify_ixc()
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        for path in ('textual','datasets'):
            shutil.copytree(path,tmp/path)
        for script in ('compare','odds','check'):
            output = run('controls/'+script+'.py',tmp)
            (tmp/(script+'.txt')).write_text(output,encoding='utf8')
        for path in ('chains_counted.csv','chains_omitted.csv','check.txt','compare.txt'):
            if (tmp/path).read_text(encoding='utf8') != (ROOT/'results'/path).read_text(encoding='utf8'):
                raise ValueError('Changed output: '+path)
    print('PASS chains, placement controls and exact model comparisons')


if __name__ == '__main__':
    main()
