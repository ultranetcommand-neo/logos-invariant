# IT³ | Nonlinear anisotropy and membrane forces

The short report is IT3_Membrane.pdf. Read ACTION.md for the identification and surface calculations. PROOF.md derives the instability result. The code is a new independent test of specific weak-field models. It does not supply an unspecified physical term as a prediction.

## Reproduce

Tested with Python 3.12.16. Use an isolated environment if you need to install dependencies. Verify the distributed hashes before rerunning. The computations are offline once the packages in requirements.txt are installed. run.py overwrites the generated data and console transcripts.

~~~sh
sha256sum -c SHA256SUMS
python -m pip install -r requirements.txt
python -B run.py
~~~

Do not disable assertions. Floating-point ordering, last digits and eigenvectors within degenerate eigenspaces can depend on the linear algebra library. Compare eigenvalue sets and signs rather than row order.

| Program | Test and output |
|---|---|
| action_ambiguity.py | Two examples that preserve the background and first-order laws while changing the quadratic stress |
| uniaxial.py | Exact weighted projection on all 24 secondaries for any anisotropy axis, any spin axis and arbitrary linear tides |
| passive.py | Exact Legendre partial sums and analytic tail for the passive membrane. See partial_sums.csv |
| shell.py | Unit responses for three stiffness laws and direct surface quadrature. See forces.csv, responses.csv and prior_bounds.csv |
| axial.py | Exact axial sign threshold for the printed principal axis and independent check of all 108 site and response combinations in axial.csv |
| harmonic_rank.py | Exact rank and nonzero minors for all regular solid harmonics through degree 8 |
| zonal.py | Additional axial-harmonic rank test through degree 10 along a coordinate axis |
| moment.py | Trace expansion, traceless-block identities and positive lower bound for the general instability proof |
| gyro_proof.py | Independent interval calculation for the special degree-4 and degree-6 case, with all positive secondary masses and nonnegative central masses |
| spectrum.py | All 216 roots at each of 24 conditional equilibria. See balance.csv, equilibrium.csv and spectrum.csv |
| trajectories.py | Fully nonlinear evolution for two conditional equilibria, each integrated in both perturbation directions at two amplitudes. See trajectories.csv |
| scales.py | Constants and physical-unit conversion for the inherited model |

Each program run by run.py also has a corresponding text transcript. prior_sites.csv and prior_matrices.npz are direct snapshots of sites.csv and matrices.npz from IT3_Rotation.zip. Their original SHA-256 values are verified in shell.py. They supply the previously computed acceleration and relaxed Hessian in six mechanical controls. The no-layer gravity results are checked separately by explicit sums and interval calculations. Sites 0–11 are primaries. Sites 12–35 are secondaries.

The field coefficients and spin in balance.csv are **necessary equilibrium values** in an intentionally permissive comparison. They were obtained by eliminating the force equations. They are not model predictions, fitted observations or chosen parameters for the nonlinear action. No measured trajectory was used. The report distinguishes this calculation from the surface response experiment.
