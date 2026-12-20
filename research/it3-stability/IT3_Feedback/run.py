"""Replay all numerical and symbolic checks. Run from this directory."""
import os,sys,subprocess
from pathlib import Path
import hashlib
if not __debug__:raise RuntimeError('Run without -O')
for k in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS']:os.environ[k]='1'
assert hashlib.sha256(Path('prior_matrices.npz').read_bytes()).hexdigest()=='04b7dc445dcd66898e4c9ebd5257eb236dc16e57714baa9ac9f2b1d89c0ec75c'
for name in ('impedance','static','moment','modes','response','mirror','feedback_bound','gyro_bound','harmonic_rank','uniaxial','passive'):
    print('Checking',name,flush=True)
    z=subprocess.run([sys.executable,'-B',name+'.py'],capture_output=True,text=True)
    if z.stderr:print(z.stderr,file=sys.stderr)
    z.check_returncode()
    Path(name+'.txt').write_text(z.stdout)
print('PASS')
