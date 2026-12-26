# SGI-003 · A passive circuit realization of the shared invariant

**Crimson University / Logos Invariant · 2026-12-25 · Computational hardware-design experiment**

Continues [SGI-001](../shared-geometric-invariant/README.md) and [SGI-002](../shared-geometric-invariant-002/README.md). The [protocol and nominal BOM values](PROTOCOL.md) were committed **before numerical execution** at [242c296](https://github.com/ultranetcommand-neo/logos-invariant/commit/242c29609e157fea695cdd0f077275f10fb58101). All primary model assertions and five post-protocol implementation tests passed. The 512 declared tolerance trials include failures. No physical board has been built or measured.

## Core result

A passive **common capacitive bus** connects thirteen identical electrical resonators with only thirteen hub edges. Eliminating the charge-conserving bus yields the effective coupling matrix of K13. A classical ideal circuit realizes precisely the positive-frequency generator previously derived for the regular 12-simplex, after subtraction of a common phase and an analytically predetermined time scale. No individual pair-coupling fit or weak-coupling approximation is necessary.

**This is a constructive alternative to a literal 12-dimensional spatial embedding.** It implements uniform *effective* mediated interactions using ordinary circuit topology, not a strictly injective distance-only interaction between all pairs of sites. It therefore does not evade or disprove SGI-002's obstruction within its assumptions. It shows that observing K13 dynamics cannot establish spatial dimension; a commuting permutation symmetry can arise from mediation instead.

## 1. Hardware concept and frozen component values

Repeat the same tank branch thirteen times:

    common bus ─────── Cc = 1 nF ─────── node i
          │                               │
          │                         ┌─────┴─────┐
     Cbus = 1 nF               C0 = 1 nF     L = 1 µH
          │                         │           │
         GND                       GND         GND

Only one Cbus in the complete circuit. The inductor may have series loss R (model parameter). Each Cc connects its own tank node to the shared bus. Ground symbols refer to one reference plane. There is no conductive shunt on the ideal bus, no active coupler or hidden controller, no individual direct pair edge, and no external drive after initial excitation. During AC characterization an external small-signal current drive supplies energy.

Nominal physical BOM: 13 inductors, 27 capacitors (13 grounded tank, 13 coupling, one bus), **40 passive reactive components**, excluding PCB, connectors, instrumentation and intrinsic losses. See [BOM.csv](BOM.csv) and [sgi003_ac.cir](sgi003_ac.cir). The SPICE-compatible file adds an explicit 1 TΩ bus-to-ground leakage for DC operating-point anchoring; that 1 pS shunt is absent from the analytic exact-charge model (and negligible at MHz in the ideal netlist). SPICE execution was not available; the full nodal equations were simulated independently in SciPy.

Candidate inductors: Coilcraft 1008CS-102 family, 1 µH, 1% option, minimum SRF 290 MHz, published max DCR 1.8 Ω. The manufacturer's Q specification is at 50 MHz, not the operating frequencies calculated below. Candidate capacitors: Murata GRM1885C1H102JA01, nominal 1 nF, C0G, 50 V, ±5%. No components have been procured; actual impedance, tolerances at operating frequency, mutual inductance, layout parasitics, and loading remain unmeasured. The modeled 1.8 Ω loss scenario uses a DCR-scale assumption, NOT a measured RF resistance or guaranteed loss bound. A 5 Ω sensitivity case is also reported.

## 2. Derive coupling, spectrum, and clock analytically

Let V be the thirteen tank voltages and Vb the shared bus voltage. With zero conserved bus charge,

    Vb = Cc Σ_i V_i / (Cb + N Cc)

where N=13. Eliminating Vb from the exact capacitor matrix gives

    C_eff = (C0 + Cc) I − [Cc²/(Cb + N Cc)] J,

where J is the all-ones matrix. The all-ones direction has capacitance

    C_bright = C0 + Cc Cb/(Cb + N Cc) = (15/14) nF,

and the perpendicular 12-dimensional subspace has C_dark=C0+Cc=2 nF.

For identical grounded inductors, C_eff V'' + L⁻¹ V=0. The angular frequencies are fixed before execution:

    ω_dark = 1/√(L C_dark),     ω_bright = 1/√(L C_bright).
    Δ = ω_bright − ω_dark > 0.

Define P=J/N. The positive-frequency classical voltage generator is exactly

    Ω = ω_dark I + Δ P.
    (Ω − (ω_dark + Δ/N) I) / ((N−1) Δ/N) = (J − I)/(N−1).

This is SGI-001's dimensionless Hamiltonian. With phase omitted and τ=((N−1)Δ/N)t, it yields the same normalized envelope power from an ideal localized-voltage preparation:

    |V⁺_j(t)|² / |V_initial|² = (4/169) sin²(Δt/2), j≠i.
    t* = π/Δ.

No adjustable parameter is inferred from the resulting spectrum or trace.

| Predicted target (nominal lossless) | Value |
|---|---:|
| Dark frequency (multiplicity 12) | 3.558812717 MHz |
| Bright frequency (multiplicity 1) | 4.862263826 MHz |
| Splitting | 1.303451109 MHz |
| First transfer-envelope maximum | 383.597050 ns |
| Each remote voltage-envelope power ratio at maximum | 0.023668639 |
| Sum of 12 remote voltage-envelope power ratios | 0.284023669 |

Envelope power is a normalized squared complex analytic voltage, not a single-photon probability, physical local stored energy, or proof of quantum entanglement. Actual voltages are real oscillations; capacitor energy includes the shared effective capacitance matrix, and magnetic energy includes the inductor currents.

## 3. Independent computational checks (not hardware measurements)

The full circuit was stamped with all 14 voltage nodes and 13 inductor currents. A separate first-order circuit ODE preserves the explicit bus; its lossless and lossy voltage traces were compared with exact closed-form normal-mode solutions. Separately solve the full 14-node generalized eigenproblem, with its one zero-charge mode; independently evaluate the 13-node effective generator. Source is [run.py](run.py).

| Check | Maximum numerical difference |
|---|---:|
| Full versus predicted nonzero mode frequencies, relative | 1.17e−15 |
| Effective versus full-capacitance Schur complement, scaled | 0 |
| SGI-001 envelope probability formula, all sources and 121 times | 2.88e−15 |
| Explicit full nodal versus analytic lossless voltage, 1001 times | 6.52e−15 V |
| Full versus reduced AC current-drive solution, relative to peak | 1.82e−15 |
| Remote AC voltages, relative spread against peak voltage | 5.56e−16 |

**Negative controls:** An algebraic direct mesh uses 78 pair coupling capacitors of 71.428571 pF (Cc²/(Cb+13Cc)) plus 13 grounding capacitors of 1.071428571 nF and 13 inductors. Its effective capacitance matrix and spectrum equal the star bus (relative frequency discrepancy 2.17e−15). This control uses analytically specified nonstandard values, not a claim about stock components. Disconnected bus (Cc=0) gives zero cross-site transfer. Thus the mediator provides an exact reduction in independently specified physical inter-resonator link count (78 → 13), not proof of the simplex embedding and not a universal comparison of fabrication complexity.

The ideal initial voltage state has nonzero shared bus voltage and no initial currents. One actual ideal injected charge pulse on a single site, with q=C0×1 V, instead initializes V=C_eff⁻¹ q e_i: 0.533333 V on the driven site and 0.033333 V on each other site. This preparation is explicitly distinguished from a localized voltage state. Its separate full nodal/analytic transient agreed within 3.14e−15 V. The bench validation should use a calibrated AC current source or predict the injected-charge response, not silently assume the easier initial state is physically prepared.

The fixed 501-point 3.0–5.5 MHz AC sweep with 1 µA ideal current at site 1 and the illustrative R=1.8 Ω model gives maxima on the sampled frequency grid at 3.555 MHz (input magnitude) and 4.855 MHz (remote magnitude). These are grid-sampled voltage response maxima, not fitted eigenfrequencies or measured poles. All 12 remote traces match within numerical precision.

## 4. Nonidealities and rejection results retained

### Series loss

| R per tank (model) | Total circuit energy remaining at lossless t* | Each remote analytic envelope power at t* |
|---:|---:|---:|
| 0 Ω | 100.00% | 0.023669 |
| 1.8 Ω | 48.25% | 0.011880 |
| 5 Ω | 13.32% | 0.003509 |

Symmetric series loss preserves equal remote responses but diminishes absolute amplitude. The stored-energy values were computed from explicit capacitor/inductor states; R is not calibrated to real components. The damped analytic and explicit nodal waveforms agree in each model. No claim of efficient long-time transport under the nominal component model.

### No-trim component tolerance stress

Each case draws independent uniform errors within its declared bounds, using 256 fixed seeds per scenario. These are hypothetical distributions, not physical production statistics. The joint predeclared gates (dark-band spread at most 10% of nominal splitting, absolute bright frequency error at most 2%, worst remote envelope power spread at most 0.01) are illustrative numerical targets, not experimental acceptance limits established by metrology. The envelope spread metric uses the fixed nominal t* and voltage-localized inputs for all sites; it is not a fidelity claim.

| Scenario | Joint passes | Median dark spread / nominal splitting | 95th percentile dark spread | Median remote spread |
|---|---:|---:|---:|---:|
| L ±1%, all Cs ±5% | 185/256 (72.27%) | 8.959% | 11.628% | 0.005305 |
| All components ±1% sensitivity | 256/256 (100%) | 2.962% | 3.783% | 0.002131 |

All 71 catalog-tolerance failures were dark-band-splitting failures. The precision scenario does not imply a real matching/yield guarantee or verified ±1% BOM. All bright and remote spread gates passed in both modeled scenarios.

### Loading and shared shifts

Symmetric loading/dilation preserve mode degeneracy while shifting absolute frequencies. A ±5% common capacitance change failed the fixed 2% bright-frequency gate (despite preserving symmetry), with shifts +2.598% and −2.410%. All sites equally loaded by 10 pF preserve numerical dark degeneracy, while a single 10 pF site probe splits it by 0.6284% of nominal splitting. A 10 pF stray capacitor between one pair produces 1.3550% splitting. A common 10 pF bus parasitic shifts the bright frequency while preserving degeneracy. Each is a modeled element, not a measured parasitic.

## 5. Physical realization and bench protocol (next step)

1. Construct a low-signal 13-tank PCB or use a lab fixture with an electrically compact common reference plane and common bus. Route symmetric nominal branches, avoid unintended mutual inductance, characterize interconnect and probe loading rather than asserting that equal traces imply equal components. The graph does not require equal 3D positions. Use no per-edge trimming.
2. Measure each chosen component's complex impedance around the fixed 3–5.5 MHz sweep independently before assembling or inspecting the network response. Estimate fixture/probe loading using independent open/short/load or known standards. Verify actual source amplitude/admittance. Freeze an updated linear circuit prediction made only from these independently measured component properties and their uncertainties before acquiring assembled-network data; archive nominal prediction as-is.
3. Inject a calibrated small AC current through a known high-impedance source network (which must be included in the prediction). Measure complex voltages on driven and remote nodes with well-characterized, matched high-impedance probes or a calibrated switching fixture. A single probe changes symmetry; balance or account for its loading before testing. Use different preselected drive nodes and held-out frequencies to test predictive generalization. Real measurement thresholds should be declared from instrument/component uncertainty before network measurements.
4. Compare measured mode frequencies, splitting, relative response amplitudes and phases, and independently calibrated loss against the frozen prediction. Verify mutual calibration on the direct-capacitor control or disconnected control. No adjusting per-pair couplings or extracting component values from the full-network result. A failure outside propagated uncertainty rejects the specified physical mapping; any successor model must be predeclared and evaluated on new measurements.

**Scope verdict:** ideal passive mediator is a feasible circuit topology in ordinary Euclidean space, and its lumped-element equations realize the target effective generator exactly. A PCB-level electromagnetic layout, circuit measurement, and validated RF component model are not delivered. No claim of 12D physical space, quantum coherence, photonic fabrication, or prior-art novelty. The architectural benefit is topology/symmetry-mediated equal effective interactions, not uniquely higher-dimensional geometry. No independent IG qualification.

## Reproduce
Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0.

    python -m pip install -r requirements.txt
    sha256sum -c SHA256SUMS.txt
    python -B run.py
    python -B -m unittest -v test_run

The runner replaces data files. Floating-point discrepancies may differ between numerical libraries; use protocol tolerances. A repeated run in this environment reproduced the numerical data byte-for-byte. Five additional tests were added post-primary protocol. [results.json](results.json), [transient.csv](transient.csv), [ac.csv](ac.csv), and [tolerances.csv](tolerances.csv) preserve the results. [tests.txt](tests.txt) and [run_receipt.txt](run_receipt.txt) preserve the development receipts.

Component references (not measured at target frequency): [Coilcraft 1008CS-102](https://www.coilcraft.com/en-us/products/rf/ceramic-core-chip-inductors/1008-(2520)/1008cs/1008cs-102/); [Murata GRM1885C1H102JA01](https://ds.murata.com/simsurfing/mlcc.html?partnumbers=%5B%22GRM1885C1H102JA01%22%5D).

