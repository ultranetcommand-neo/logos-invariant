#!/usr/bin/env python3
"""Bundle manufacturing data only and compute frozen deliverable checksums."""
from pathlib import Path
import hashlib, zipfile
d=Path(__file__).resolve().parent
fab=d/'fab'; zip_path=d/'SGI004_RevA_Fabrication.zip'
files=sorted(p for p in fab.iterdir() if p.is_file() and p.suffix not in {'.csv'})
with zipfile.ZipFile(zip_path,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for p in files:
        info=zipfile.ZipInfo(p.name,date_time=(2026,12,25,0,0,0))
        info.compress_type=zipfile.ZIP_DEFLATED
        z.writestr(info,p.read_bytes())
with zipfile.ZipFile(zip_path) as z:
    assert z.testzip() is None and set(z.namelist())=={p.name for p in files}
paths=sorted(p for p in d.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix not in {'.kicad_prl','.lck','.pyc'} and p.name!='SHA256SUMS.txt')
(d/'SHA256SUMS.txt').write_text(''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(d).as_posix()}\n' for p in paths))
print(len(files),'fab files;',len(paths),'deliverable hashes')
