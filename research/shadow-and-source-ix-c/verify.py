"""Verify from a clean Lean build directory with no API, network or GPU access."""
from pathlib import Path
import hashlib
import os
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
LEAN = os.environ.get('LEAN', 'lean')
FLAGS = ['--trust=0', '-DwarningAsError=true']
MODULES = ['Gate', 'Binding', 'Cases', 'Rows', 'Ledger']

def require(ok, message):
    if not ok:
        raise SystemExit(message)

def run(*args, env=None, cwd=ROOT, fail=False):
    proc = subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                          encoding='utf-8', cwd=cwd, env=env)
    if (proc.returncode != 0) != fail:
        raise SystemExit(f"Unexpected exit {proc.returncode} running {args[0]} {args[-1]}\n{proc.stdout}")
    return proc.stdout

def hashes():
    seen=set()
    for line in (ROOT/'SHA256SUMS').read_text(encoding='utf-8').splitlines():
        digest, name=line.split('  ',1)
        p=ROOT/name
        require(name not in seen and p.resolve().is_relative_to(ROOT) and not p.is_symlink(), name)
        require(hashlib.sha256(p.read_bytes()).hexdigest()==digest, 'Changed file '+name)
        seen.add(name)
    require(set(p.name for p in ROOT.glob('*.lean'))<=seen and 'verify.py' in seen,
            'Incomplete manifest')
    print(f'PASS | {len(seen)} release hashes')

def negative_controls(folder, env):
    # Corrupt a copy of the gate in a temporary directory. Both faulty gates
    # must actually fail a kernel-reduced proposition, not just fail to parse.
    source = (ROOT/'Gate.lean').read_text(encoding='utf-8')
    controls=[
        ('PASS on denial', '  | .pass, .serving   => .pass',
         '  | .pass, .denied    => .pass\n  | .pass, .serving   => .pass'),
        ('discard a supported PASS', '  | .pass, .serving   => .pass',
         '  | .pass, .serving   => .hold')]
    for name, old, new in controls:
        require(source.count(old)==1, 'Control source pattern not unique')
        (folder/'Fault.lean').write_text(source.replace(old,new), encoding='utf-8')
        out=run(LEAN, *FLAGS, 'Fault.lean', cwd=folder, env=env, fail=True)
        require('decide' in out and 'false' in out.lower(), 'Control did not fail a proposition\n'+out[:600])
        print('PASS | proof rejected mutation: '+name)

def main():
    require(sys.version_info>=(3,11),'Python 3.11 or newer required')
    hashes()
    version=run(LEAN, '--version').strip()
    print(version)
    require('version 4.24.0,' in version,'Use Lean 4.24.0 from lean-toolchain')
    print(run(sys.executable,'-B','ixb/verify.py','--full').strip().splitlines()[-1])
    project=run(sys.executable,'-B','-X','utf8','extract_rows.py')
    require(project==(ROOT/'Rows.lean').read_text(encoding='utf-8'),'CSV projection changed')
    print('PASS | Rows.lean regenerated from 162 attempts')
    with tempfile.TemporaryDirectory() as temp:
        folder=Path(temp)
        env=dict(os.environ, LEAN_PATH=str(folder))
        for mod in MODULES:
            src=(ROOT/(mod+'.lean')).read_text(encoding='utf-8')
            require(not re.search(r'\b(sorry|admit|axiom|native_decide|unsafe)\b',src),mod)
            run(LEAN,*FLAGS,'-o',str(folder/(mod+'.olean')),mod+'.lean',env=env)
            print('PASS | '+mod+'.lean')
        audit=run(LEAN,*FLAGS,'Audit.lean',env=env)
        names=[n for m in MODULES for n in re.findall(r'^theorem (\w+)',(ROOT/(m+'.lean')).read_text(encoding='utf-8'),re.M)]
        checked=re.findall(r"^'Crimson\.(?:\w+\.)?(\w+)' does not depend on any axioms$",audit,re.M)
        require(len(checked)==len(set(checked))==len(audit.splitlines())==35 and sorted(checked)==sorted(names),audit)
        require(audit==(ROOT/'axioms.txt').read_text(encoding='utf-8'),'Audit transcript changed')
        print(f'PASS | {len(checked)} named theorems. No axiom dependencies reported.')
        for exporter, name, script in [('Export','table.tsv','replay.py'),('ExportBound','bound.tsv','bound_demo.py')]:
            text=run(LEAN,*FLAGS,'--run',exporter+'.lean',env=env)
            require(text==(ROOT/name).read_text(encoding='utf-8'),name+' differs from Lean output')
            (folder/name).write_bytes(text.encode('utf-8'))
            log=run(sys.executable,'-B',script,'--table',str(folder/name))
            print(log.rstrip())
        negative_controls(folder,env)
    print('PASS | Study IX-C. All verification stages completed.')

if __name__=='__main__':
    main()
