#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
# KiCad 10, standard footprint/symbol tables installed and system pcbnew Python.
mkdir -p checks fab drawings
python3 generate_schematic.py
kicad-cli sch export netlist --format kicadxml -o checks/netlist.xml SGI004_RevA.kicad_sch
kicad-cli sch erc --exit-code-violations -o checks/erc.rpt SGI004_RevA.kicad_sch
/usr/bin/python3 generate_board.py
kicad-cli pcb drc --refill-zones --save-board --exit-code-violations --schematic-parity --format json -o checks/drc.json SGI004_RevA.kicad_pcb
kicad-cli pcb export gerbers -o fab/ --layers F.Cu,B.Cu,F.Paste,F.Mask,B.Mask,F.Silkscreen,B.Silkscreen,Edge.Cuts --subtract-soldermask SGI004_RevA.kicad_pcb
kicad-cli pcb export drill --format excellon --excellon-separate-th --generate-report --report-path checks/drill-report.txt -o fab/ SGI004_RevA.kicad_pcb
kicad-cli pcb export pos --side front --format csv --units mm --smd-only -o fab/placement.csv SGI004_RevA.kicad_pcb
kicad-cli pcb export svg --mode-single --layers F.Cu,F.Silkscreen,Edge.Cuts --fit-page-to-board --exclude-drawing-sheet --subtract-soldermask -o drawings/top-copper.svg SGI004_RevA.kicad_pcb
kicad-cli pcb export svg --mode-single --layers B.Cu,Edge.Cuts --fit-page-to-board --exclude-drawing-sheet -o drawings/bottom-copper.svg SGI004_RevA.kicad_pcb
kicad-cli sch export svg -o drawings/ SGI004_RevA.kicad_sch
python3 predict.py
python3 -m unittest -v test_design 2>&1 | tee checks/tests.txt
python3 package_fab.py
