"""Verify the downloadable snapshot against the unpacked study and replay the tables."""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent


def main():
    manifest = 'SHA256SUMS'
    records = (HERE / manifest).read_text(encoding='utf-8').splitlines()
    hashes = {name: digest for digest, name in (row.split('  ', 1) for row in records)}
    with ZipFile(HERE / 'Translation_Audit.zip') as package:
        expected = set(hashes) | {manifest}
        if len(package.namelist()) != len(expected) or set(package.namelist()) != expected:
            raise ValueError('The ZIP and manifest have different file lists')
        for name in sorted(expected):
            content = package.read(name)
            if content != (HERE / name).read_bytes():
                raise ValueError('ZIP differs from checkout for ' + name)
            if name in hashes and sha256(content).hexdigest() != hashes[name]:
                raise ValueError('Study digest mismatch for ' + name)
    result = subprocess.check_output(
        [sys.executable, '-E', '-X', 'utf8', '-B', str(HERE / 'check.py')],
        cwd=HERE, text=True, encoding='utf-8'
    )
    if not result.startswith('PASS:'):
        raise ValueError('Translation table replay did not pass')
    print('PASS translation ZIP, checksums and offline comparison tables')


if __name__ == '__main__':
    main()
