# SGI-001 · Can a shared geometric invariant constrain photonic and quantum dynamics?

**2026-12-25 · Crimson University / Logos Invariant research · Computational development experiment**

Research question motivated by Matthew Scott Gibson's public twelve-dimensional geometry discussion with Roger Douglas Ware and Grok. The [protocol](PROTOCOL.md) was committed before numerical execution on the research branch (commit 3da7d1808455b3368a84229df30aa286501a06fb). This is a new, scoped computational experiment, not a device characterization, a mathematical priority claim, a blinded study, or an independent Inspector General verdict.

## Result in one sentence

An equal-edge regular 12-simplex determines a **conditional normalized coupling model** whose transport signature is reproduced by ideal photonic modes and a full thirteen-qubit XY simulation; the inverse inference to a unique physical geometry fails, and the previously posted GHZ model's collective observables cannot even distinguish coherent GHZ from an incoherent mixture.

## 1. Audit the posted nine-qubit model

The posted Hamiltonian and collapse operators are sums of local terms:

- H(t) = 0.1 Jz + 0.05 Jx [sin(2π·197t) − 0.06 sin(2π·121.6t)].
- Jα = (1/2) Σ_i σα,i; nine independent collapse operators L_i = √0.04 σ⁻_i.
- GHZ+ initial state, 500 output times over 10 s; exactly the same drive, rate and output times for a coherent GHZ and its dephased mixture.
- No explicit pair interaction, spatial lattice, or mean-field coupling term appears. The damping rate is not a signed additive noise sample.

Coherent GHZ has density matrix 1/2 [|0…0><0…0| + |1…1><1…1| + |0…0><1…1| + |1…1><0…0|]. The comparison removes only the last two terms. Both have identical reduced density matrices at every individual site. Since the Liouvillian is a sum of independent identical site Liouvillians, its time-ordered propagator factorizes exactly into nine local channels even for this time-dependent drive. The reduced states remain identical. Expectations of Jx and Jz therefore cannot depend on the initial GHZ coherence. This is an exact observation for the specified model, not a failure of the integrator.

| Measured quantity | Result |
|---|---:|
| max absolute GHZ − mixture, Jx | 0.0 |
| max absolute GHZ − mixture, Jz | 0.0 |
| GHZ+ X⊗9 expectation at t=0 | 1.0 |
| mixture X⊗9 expectation at t=0 | 0.0 |
| short-window integration refinement discrepancy | 3.09e−14 |
| channel trace error | 8.22e−15 |

The numerical method solves a single 2×2 Lindblad channel on four matrix units, then evaluates tensor products exactly. It does not claim a QuTiP rerun or a full nine-qubit density-matrix integration. A separate development test compares a direct three-qubit Lindblad integration against this factorization, including the global observable. The original output sample rate (49.9 Hz) is too low to directly resolve the drive frequencies; adaptive internal integration uses a much finer bounded step. See [ghz.csv](ghz.csv). A nonzero X⊗9 alone is not a general multipartite entanglement witness; here it distinguishes two specified preparations. This result does not imply every possible measurement or interacting extension is uninformative.

## 2. Derive the equal-edge graph and its conditional dynamics

In the zero-sum hyperplane of R^13, define v_i=(e_i−1/13·1)/√2. Each distinct difference is (e_i−e_j)/√2 and has norm one. The affine rank is 12. Counts are 13 vertices, 78 edges, 286 triangular faces, and C(13,6)=1716 five-dimensional faces. Distance thresholding at unit length yields the complete graph K13.

Assumptions needed to go from geometry to dynamics: identical sites, reciprocal real couplings, equal onsite terms (removed as common phase), coupling a function only of distance, lossless evolution, nonzero coupling and an independently set overall scale. Under these assumptions every off-diagonal coupling is the same. Normalize the row sum to 1 and set M=(11ᵀ−I)/12. Its eigenspaces are the uniform vector (eigenvalue 1) and its 12-dimensional orthogonal complement (eigenvalue −1/12). This is a dimensionless graph model; the scale and engineering mapping are not derived from the geometry.

Let τ be dimensionless evolution. The uniform projector is P=11ᵀ/13. Then

    U(τ) = exp(−iτ) P + exp(iτ/12) (I−P)

For localized input i, each other site j has probability

    p(j|i,τ) = 4/169 · sin²(13τ/24), j ≠ i.

The return probability is 1−12 p(j|i,τ). The exact maximum total transferred population is 48/169=0.2840236686, at τ=12π/13 (first maximum). Uniformity is not high-efficiency routing: most population remains at the original site even at maximum transfer.

In an ideal optical coupled-mode system, with dimensionless propagation distance, this matrix generates mode-amplitude evolution. In an XY network H=Σ_{i<j} M_ij (σ⁺_iσ⁻_j+σ⁻_iσ⁺_j), it governs the one-excitation sector. The optical calculation diagonalizes M. The independent bit-basis implementation assembles all 8192 basis states of 13 qubits, 319488 nonzero exchange entries, and exponentiates the sparse Hamiltonian on one initially excited vertex. It does not use the optical solution as an input. Both mathematical models share the assumed matrix by construction; their numerical agreement is an implementation cross-check, not two independent physical observations.

| Scoped test | Measured |
|---|---:|
| All 78 unit edge errors | 0.0 |
| Eigenvalue maximum absolute error | 2.78e−16 |
| Analytic versus numerical probabilities, all 13 inputs × 13 outputs × 121 times | 2.55e−15 |
| Full XY versus mode probability, one input × 13 outputs × 121 times | 1.55e−15 |
| Full XY one-excitation normalization error | 1.11e−15 |

## 3. Matched alternatives and falsification

Each arm uses 13 sites, zero diagonal, real symmetric weights, incident weight sum 1 per vertex, equal input states and the same dimensionless grid and measurement. The ring has 13 links each of weight 1/2. Each of the 16 weighted controls retains all 78 links but changes weights using a fixed seeded mixture of cycles. Normalized Frobenius norms and per-link weights are not matched; the test isolates behavior under row-sum parity, not every possible resource budget.

| Arm | Max spread across the 12 non-origin outputs | Peak total transfer on sampled grid |
|---|---:|---:|
| Uniform simplex | 5.90e−16 | 0.283829 |
| Ring | 0.338110 | 0.999942 |
| 16 nonuniform full-support controls | 0.362825–0.624646 | 0.997681–0.999982 |

The simplex's equal non-origin populations are resolved against all 17 specified controls. This small constructed set is not a population significance claim. All controls transfer more total population at some sampled time; no speed, fidelity or general performance advantage was demonstrated. Every seed and spectral value is in [results.json](results.json); selected time traces are in [transport.csv](transport.csv).

**Negative control disproving uniqueness:** put all 13 sites on a line (affine rank 1), but explicitly engineer equal couplings between every pair. This violates the distance-only assumption but preserves M. The entire probability tensor agrees with the simplex case with zero numerical difference. A complete uniform coupling graph does not uniquely reconstruct the embedding. More precisely, an equal distance geometry gives uniform coupling under the stipulated physical law; observing uniform coupling does not establish the embedding if the law is not independently known. This is a concrete example of the Logos research's task-relative reconstruction sufficiency question.

**Negative control disproving absolute scale recovery:** 2M at half the dimensionless time reproduces M at the original time (zero numerical difference). Equal-edge geometry alone cannot set frequencies in hertz or geometrical lengths in micrometers. A propagation law, material properties, and independent calibration are needed. The values 197 µm, 197 Hz, and 121.6 Hz cannot be equated by their digits.

## 4. Next experiment: an actual physical prediction

Request the documented photonic connectivity and interaction mechanism, independently measured propagation constants, coupling-vs-spacing relation, calibrated loss and physical length/scale. Lock these data and the intended graph before examining held-out measurements. If the die comprises independent GC–WG–PCM–WG–GC test chains, it does not implement K13, and this prediction is inapplicable without a different design.

For a realizable 13-mode network and a 13-qubit XY platform, preregister a localized input, calibrated overall coupling, a withheld time or propagation-length grid, and uncertainty/acceptance limits derived from instrument error rather than these synthetic curves. Measure all output populations (and ideally phases), and compare simplex versus matched alternatives. A failed symmetry or spectral prediction after independently bounded errors would reject the stipulated physical mapping. A matching response would establish an effective model under those constraints, not the uniqueness of 12D physical geometry.

Neither E8 (eight-dimensional) nor the Leech lattice (24-dimensional) is the regular 12-simplex. Nine qubits' dimension 512 does not imply a spatial lattice of 512 sites. No mathematical relation to those lattices, the 250-site object, or the specific AMF die was derived. The physical hypothesis remains unestablished.

## Reproduce
Python 3.12.16; NumPy 2.3.5; SciPy 1.17.0.

    python -m pip install -r requirements.txt
    python -B run.py
    python -B -m unittest -v test_run

Run from this directory. Source, protocol, full scalar metrics, two CSV traces and unit checks are included. Floating-point residuals can differ slightly across platforms; check tolerances rather than demanding bit-identical numbers. Check [SHA256SUMS.txt](SHA256SUMS.txt) against the committed snapshot before running (the runner replaces its numerical outputs). The three unit tests are implementation checks added after the primary protocol; they are not independent review.

## Background references
- M. Viazovska, [Almost impossible E8 and Leech lattices](https://euromathsoc.org/magazine/articles/47), for lattice dimensions.
- M. Christandl et al., [Perfect Transfer of Arbitrary States in Quantum Spin Networks](https://arxiv.org/abs/quant-ph/0411020), for state transfer in qubit networks.
- [Photonic quantum information processing: a review](https://doi.org/10.1088/1361-6633/aad5b2), for continuous-time photonic waveguide quantum walks.
- [Programmable high-dimensional Hamiltonian in a photonic waveguide array](https://pmc.ncbi.nlm.nih.gov/articles/PMC10761861/), for experimentally programmable coupled-mode systems.

Status: scoped computational checks passed. Physical validation not performed. No independent qualification or claim of fundamental physical unification.
