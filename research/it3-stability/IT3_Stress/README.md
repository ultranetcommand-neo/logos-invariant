# Can wave stress hold the 36 IT³ sites?

Start with IT3_Stress.pdf and METHODS.md. This is an independent calculation. It tests the Einstein contribution to the averaged field and clearly separates it from the missing nonlinear topological response.

## Reproduce

Tested in Python 3.12 with requirements.txt. From this directory, verify the original checksums before rerunning. Install the dependencies in an isolated environment if needed. Once the dependencies are installed the scripts work offline and overwrite the generated outputs.

~~~sh
sha256sum -c SHA256SUMS
python -m pip install -r requirements.txt
python -B run.py
~~~

Use assertions. Runtime and final floating-point digits can vary by system. All matrix calculations are ordinary numerical tests. The exact algebra uses SymPy. No adjustable parameters were optimized. The relaxed-wall wave calculations are responses per unit squared beam amplitude, not predictions of absolute wave power.

| Program | Results |
|---|---|
| background.py | Checks the preceding IT3_Rotation sites.csv snapshot stored as prior_sites.csv and computes the axial force sums in background.txt. |
| scales.py | scales.txt gives inherited reference scales. Only LAMBDA is needed by the tensor calculation. |
| site_constraints.py | Exact 36-site geometry, tangential obstructions, exterior 0/2/4 control and sign checks in site_constraints.txt |
| tensor_rank.py | Angular TT factors and constant-Cartesian single-orbital-degree rank test in tensor_rank.txt |
| modes.py | multipoles.csv, profiles.csv, accelerations.csv, modes_check.txt. E/B stand for electric and magnetic parity. Site IDs 0–11 are primaries and 12–35 secondaries. The spin axis for tabulated individual forces is z. |
| tensor.py | stress.csv has 1,080 rows of the ten independent quadratic Einstein components and two evaluations of the trace-reversed source. tensor_check.txt records the comparison. |
| span.py | subspaces.csv and span_check.txt test the relaxed linear span of angular responses without imposing the positivity of physical powers. |
| axial.py | axial.csv, tail.csv, axial_check.txt and axial_examples.npz test actual quadratic mode combinations. Indexing in each saved 81 × 81 matrix is Cartesian axis first, then the 27 real angular modes ordered by degree 2, 4, 6 and azimuth 0, +1, −1, +2, −2, etc., with + and − denoting cosine and sine basis coefficients. Array index 0 selects the primary orbit and 1 the secondary orbit. |
| crosscheck.py | crosscheck.txt checks the axial matrices against direct integration and finite differences on independent, complex, mixed-parity wavefields. |

The assignment of all field amplitudes, phases and stress units is in METHODS.md. A stability spectrum about this proposed rotating state is undefined in the tested models because the necessary force balance fails.
