"""Rebuild outputs in the current directory. Python assertions enabled."""
from pathlib import Path
import sys,subprocess
for name in ('action_ambiguity','uniaxial','passive','shell','axial','harmonic_rank','zonal','gyro_proof','moment','spectrum','trajectories'):
    print('Checking',name,flush=True)
    ans=subprocess.run([sys.executable,'-B',name+'.py'],capture_output=True,text=True)
    if ans.stderr:print(ans.stderr,file=sys.stderr)
    ans.check_returncode()
    Path(name+'.txt').write_text(ans.stdout)
print('PASS')
