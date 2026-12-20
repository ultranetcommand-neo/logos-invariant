"""Run all tests from the extracted directory with the same Python interpreter."""
import sys,subprocess
from pathlib import Path
for script,output in [('scales','scales.txt'),('tensor_rank','tensor_rank.txt'),('background','background.txt'),
                      ('site_constraints','site_constraints.txt'),('modes','modes_check.txt'),
                      ('tensor','tensor_check.txt'),('span','span_check.txt'),
                      ('axial','axial_check.txt'),('crosscheck','crosscheck.txt')]:
    print('Running',script,flush=True)
    result=subprocess.run([sys.executable,'-B',script+'.py'],capture_output=True,text=True)
    if result.stderr:print(result.stderr,file=sys.stderr)
    result.check_returncode()
    Path(output).write_text(result.stdout)
print('All tests passed.')
