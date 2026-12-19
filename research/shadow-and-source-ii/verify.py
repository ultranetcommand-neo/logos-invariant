"""Check the complete paper supplement locally with Python 3.10+."""
import argparse
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, help='Optional pinned MorphGNT directory')
    args = parser.parse_args()
    extra = ['--source', str(args.source.resolve())] if args.source else []
    for line in (HERE/'SHA256SUMS').read_text(encoding='utf8').splitlines():
        digest, name = line.split('  ',1)
        if sha256((HERE/name).read_bytes()).hexdigest() != digest:
            raise ValueError(f'Digest mismatch for {name}')
    for name in ('recount','focal','ledgers','independent','overlap_control','check'):
        command = [sys.executable, '-B','-X','utf8',name+'.py']
        if name in ('ledgers','check'):
            command += extra
        subprocess.run(command,check=True,cwd=HERE)
    print('PASS The Shadow and the Source II')


if __name__ == '__main__':
    main()
