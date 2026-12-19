"""Compile the manuscript and its five vector figures. Run from any directory."""
from pathlib import Path
import subprocess
import sys
import typst

here = Path(__file__).resolve().parent
subprocess.run([sys.executable, '-B', str(here/'figures.py')], check=True)
destination = here.parent / 'Spin_Ice_Two_Step_Bound.pdf'
try:
    pdf = typst.compile(str(here/'paper.typ'), font_paths=[str(here)],
                        ignore_system_fonts=True, timestamp=1797552000)
except typst.TypstError as error:
    print(error.diagnostic)
    raise SystemExit(1)
destination.write_bytes(pdf)
print('Built', destination.name)
