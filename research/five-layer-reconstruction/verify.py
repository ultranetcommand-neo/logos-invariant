"""Verify the offline study from an extracted copy or a repository checkout."""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile

root = Path(__file__).resolve().parent
files = {'SHA256SUMS'}
for line in (root/'SHA256SUMS').read_text(encoding='utf8').splitlines():
    digest, name = line.split('  ', 1)
    if sha256((root/name).read_bytes()).hexdigest() != digest:
        raise ValueError('Digest mismatch for '+name)
    files.add(name)
archive = root/'Five_Layer_Reconstruction.zip'
if archive.exists():
    with ZipFile(archive) as z:
        if sorted(z.namelist()) != sorted(files):
            raise ValueError('Unexpected archive contents')
        for name in files:
            if z.read(name) != (root/name).read_bytes():
                raise ValueError('Archive mismatch for '+name)
for script in ('audit.py', 'decode.py'):
    subprocess.run([sys.executable, '-E', '-X', 'utf8', '-B', root/script], cwd=root, check=True)
