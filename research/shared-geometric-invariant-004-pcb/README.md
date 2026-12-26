# SGI-004 — 13-node passive coupling PCB, Rev A

**Crimson University | Matthew Scott Gibson | 2026-12-25**

**Status:** routed experimental prototype; schematic ERC, PCB DRC and schematic parity pass in KiCad 10.0.8. Manufacturing files generated from the final board. No PCB has been fabricated, assembled or measured. This is not physical qualification.

SGI-004 implements the capacitor-bus circuit derived in [SGI-003](../shared-geometric-invariant-003/README.md), without tuning individual pairwise couplings. It implements the *effective coupling graph* of the regular 12-simplex, not a literal Euclidean 12-dimensional embedding. The planar layout is rotationally repeated for parasitic consistency. The result does not uniquely recover the geometric embedding, and it does not establish a new physical law.

![Routed top copper and silkscreen](drawings/top-copper.svg)

## Hardware

- Circular 64 mm nominal routed diameter; two copper layers, nominal 1.6 mm FR-4, 1 oz outer copper, standard solder mask, lead-free HASL or ENIG (ENIG preferred for flat probe pads). No components on bottom; continuous bottom GND reference plane.
- Thirteen identical 1 uH / 1 nF LC tank sites (L1–L13, C1–C13); 13 independent 1 nF coupling capacitors C14–C26 to a common top-copper bus; C27 is its 1 nF shunt to GND. Exactly 40 populated passive components.
- 28 exposed 2.0 mm pads, no paste or connectors: 13 SIG/GND pairs and one BUS/GND pair. For site i, TPi is signal and TP(i+13) is GND. TP27 is BUS and TP28 is GND. The board has no supply, firmware, active electronics or permanent 50-ohm load.
- 0.35 mm signal/ground traces; 0.45 mm bus routing; design rules: >=0.20 mm copper clearance, >=0.25 mm track, >=0.40 mm copper-to-edge, 0.65 mm vias with 0.30 mm plated drill. 41 PTH vias, no mechanical holes. Support with insulating edge fixture; do not drill the board.
- The coupling bus is a closed top-copper 13-gon with equal nominal radial spokes. Each branch has the same intended radial/tangential layout (footprint angle rounded to 0.001 degree). Central C27 + BUS probe pads introduce non-repeated common-node structures. No EM extraction or inductor mutual-coupling model has been claimed. The plane, trace parasitics, coil-to-coil coupling, component tolerances, and probe loading may break exact behavior.

## Design and manufacturing package

| Artifact | Purpose |
|---|---|
| [KiCad project](SGI004_RevA.kicad_pro) / [schematic](SGI004_RevA.kicad_sch) / [PCB layout](SGI004_RevA.kicad_pcb) | Editable native sources; open project in KiCad 10 |
| [Local footprint library](SGI004.pretty/) / [fp-lib-table](fp-lib-table) | Coilcraft 1008CS land pattern; not the generic 1008 footprint |
| [Schematic drawing](drawings/SGI004_RevA.svg) / [top copper](drawings/top-copper.svg) / [bottom copper](drawings/bottom-copper.svg) | Review exports, not fabrication data |
| [Fabrication ZIP](SGI004_RevA_Fabrication.zip) / [individual Gerbers and drill](fab/) | Bare-board fabrication input; zip contains only layer plots, job and drill files |
| [BOM](BOM.csv) / [placement](fab/placement.csv) | 40 top-side placements; measurement pads are copper features only |
| [Bench protocol](BENCH_PROTOCOL.md) / [data template](measurement_template.csv) | Pre-measurement experiment, controls and reporting |
| [Nominal prediction](checks/prediction/summary.json) / [complex AC sweep](checks/prediction/ac_sweep.csv) | 14-node loaded circuit simulation, not measurements |
| [ERC](checks/erc.rpt) / [DRC + parity](checks/drc.json) / [netlist](checks/netlist.xml) / [test log](checks/tests.txt) | Design verification evidence |
| [Rebuild](rebuild.sh) / [schematic generator](generate_schematic.py) / [board generator](generate_board.py) / [prediction](predict.py) | Reproducibility; generated KiCad UUIDs and timestamps may differ |
| [SHA256SUMS](SHA256SUMS.txt) | Frozen artifact integrity, not proof of physical behavior |

To fabricate: review the Gerbers in the PCB vendor's viewer, verify the circular profile and 41 plated holes, select 2-layer 1.6 mm FR-4 1 oz, verify the fabricator's clearance/drill/silk capabilities, and confirm the finished diameter is 64 mm (centerline; KiCad Gerber-job bounding size includes the 0.05 mm outline stroke). The blank NPTH file contains no holes. Choose soldermask both sides. The paste plot is supplied for an optional stencil; bare-board vendors may ignore it. Do not send the whole repo as a fabrication zip. No vendor DFM, quote, component availability or order is asserted.

For assembly, use the BOM and front placement CSV; XY are KiCad absolute mm coordinates with negative Y, not a vendor-specific panel datum. Have the assembler verify rotation/origin and the manufacturer's land pattern, even though all components are non-polarized. C1–C13 and L1–L13 are tank elements; C14–C26 are common-bus couplers. Hand assembly: stencil/reflow or fine soldering equipment; inspect for opens/bridges before attaching instruments. The solderability of the exact parts/finish remains untested.

## Part provenance and constraints

- Coilcraft 1008CS-102X family: 1 uH, 1/2/5% options, minimum SRF 290 MHz, minimum Q 35 **at 50 MHz**, manufacturer current web table max DCR 1.8 ohm (2022 PDF has 1.75 ohm). F is 1% tolerance, R termination, C packaging code per datasheet. Confirm exact ordering suffix and availability before purchase. Custom footprint based on document 101-1 recommended two 1.02 x 2.54 mm pads, edge gap 1.27 mm; maximum body 2.92 x 2.79 mm. Sources: [series table](https://www.coilcraft.com/en-us/products/rf/ceramic-core-chip-inductors/1008-(2520)/1008cs/), [manufacturer land drawing / datasheet](https://www.coilcraft.com/getmedia/9b59774c-05d4-40c5-99c9-417bb8e881ea/1008cs.pdf).
- Murata GRM1885C1H102JA01: 1000 pF, 50 V, C0G, ±5%, 0603. [Manufacturer catalog](https://www.murata.com/-/media/webrenewal/tool/library/common-pdf/static-model/component-list-s-mlcc-2608.ashx) and [SimSurfing](https://ds.murata.com/simsurfing/mlcc.html?partnumbers=%5B%22GRM1885C1H102JA01%22%5D). Standard KiCad 0603 footprint; validate the assembly process with supplier. Component suggestions are not stock claims. Measure each part before assembly, especially inductors at experiment frequencies. Use 13 inductors and 27 caps per board plus spares; additional 10 nF C0G 0603 for the C27 perturbation control (confirm fit and availability).

## Fixed predictions (lossless lumped model)

For identical branches, with J the 13 x 13 all-ones matrix:

    Ceff = (C0 + Cc) I - Cc² J / (Cb + 13 Cc)
    Cdark = 2 nF        (multiplicity 12)
    Cbright = 15/14 nF  (multiplicity 1)
    fdark = 3.558812717 MHz
    fbright = 4.862263826 MHz
    delta_f = 1.303451109 MHz
    first ideal exchange-envelope maximum = 383.597 ns

Catalog-corner **lossless** frequency bounds for L ±1%, all C ±5%: dark 3.455810–3.669659 MHz, bright 4.721535–5.013709 MHz. Bounds follow from matrix energy order and are not guarantees for lossy/probed boards. Changing only C27 to 10 nF predicts bright 4.201720 MHz, dark unchanged. L-series 1.8 ohm in AC file is an illustrative model value, not independently measured RF loss. Initial localized voltage ideal envelope differs from a charge impulse or a real measured voltage; compare experiment with its actual input and probe model rather than assuming a 383.6 ns pulse equals perfect transfer.

The physical experiment is decisive only about the pre-specified passive circuit and its control predictions. The existence of a real matching planar implementation would **not** establish that a simplex is physically present or uniquely inferred. Report negative results, observed symmetry breaking and uncertainty without post-hoc fitting.

## Verification status

- KiCad 10.0.8: 0 ERC messages; 0 DRC violations, 0 unconnected items, 0 schematic parity issues under the checked-in project constraints.
- 6/6 named deterministic tests (netlist connectivity against independently constructed expected model, population count, check receipt parsing, nominal frequencies, rotated loaded response, open coupler negative control).
- Gerbers and Excellon emitted and inspected for layer/outline/hole/population counts. No vendor CAM/DFM validation, electromagnetic extraction, soldering, metrology or measured outcomes. A first article and independent inspection are required before any qualification claim.
