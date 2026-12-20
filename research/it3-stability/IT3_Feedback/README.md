# IT³ | Dynamic membrane feedback

Read IT3_Feedback.pdf first. The main outcome is conditional. An absolute material inertia and a unique site-to-wall response are absent from the examined inputs. Conditional dynamic tests fail to stabilize the 36 sites. No trajectory or target frequency was used to fit a coupling. The baseline equilibrium was granted by solving inverse force equations.

## Reproduce

Tested with Python 3.12.16. Run from the extracted folder. The computational checks are offline after installing dependencies. Use a fresh environment if needed.

~~~sh
sha256sum -c SHA256SUMS
python -m pip install -r requirements.txt
python -B run.py
~~~

The scripts overwrite their generated data and text transcripts. Leave assertions on. Eigenvalue ordering and the last few digits can vary with the linear algebra library. Compare eigenvalue sets, root counts and signs. Time-domain data represent **linearized** motion. The exact radial check retains the full scalar frequency dependence, without solving the missing nonlinear tensor theory.

| Document | Contents |
|---|---|
| RADIAL.md | Original sources, pulsation, Green identity, boundary transfer and induced inertia |
| METHODS.md | Site model, force law, two tests, all numerical choices, limitations |
| PAIRS.md | Analytic obstruction for any even potential feedback and any spin axis in the specified class |
| MIRROR.md | Tests including odd harmonics at arbitrary strength under mirror symmetry |
| BOUND.md | Transfer bound allowing odd and even modes, damping, gyroscopic terms and arbitrary positive inertia |
| PREVIOUS.md, FROZEN.md | Prior background derivations of static constraints and the equilibrium theorem |

| Calculation | Main products |
|---|---|
| impedance.py | Multiprecision derivative, integral and unit bulk-source checks in impedance.txt |
| model.py, scales.py | Site geometry, harmonics, tensor coupling, equilibrium Hessian and choice of units |
| static.py | Six unforced and unit-probe results in static.csv and site_forces.csv |
| modes.py | 48 configurations in cases.csv, 16,896 eigenvalues in roots.csv and the independent sector in pair_sector.csv |
| response.py | Four unexpanded radial root checks in exact_response.csv and four linear perturbation histories in evolution.csv |
| mirror.py | Mirror subspace dimensions and inertia gaps in mirror.txt |
| feedback_bound.py, gyro_bound.py | Reciprocal passive wall limits with an analytic harmonic tail and continuous line coverage in their text transcripts |
| moment.py, harmonic_rank.py, uniaxial.py, passive.py | Exact identities, rational ranks, projection tests and partial_sums.csv |

The only imported numerical inputs are prior_matrices.npz and balance.csv, unmodified from the earlier IT3_Membrane archive. The code reconstructs the point positions, both relevant point-mass Hessians and all three equilibrium coefficients for each case independently before comparing them with these inputs. Historical cases in the input files are unused here. The mass ratio, reference tensor, central mass and geometry are retained for comparability. No procedure infers a new physical constant.

Axis codes are direction vectors, for example 123 means the unit vector parallel to (1,2,3). A fixed_sun value of 1 adds the fixed central source. Growth rates are in units of the magnitude of the mechanical spin. The neutral column counts roots with absolute real part at most 1e-6 in those units and makes no statement about nonlinear stability. A positive real part is enough to disprove spectral stability.
