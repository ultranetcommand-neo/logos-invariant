# IT³ | Rotation and phase locking

Start with IT3_Rotation.pdf. METHODS.md gives the proofs, modeling choices and references. This is a test of the proposed sites. Nothing was adjusted to obtain equilibrium or a frequency match.

## Run offline

Tested with Python 3.12.16. Check the distributed hashes before rerunning. Install dependencies in an isolated environment if needed. All scripts run without network access once the packages in requirements.txt are installed. Use normal Python with assertions enabled.

~~~sh
sha256sum -c SHA256SUMS
python -m pip install -r requirements.txt
python -B scales.py > scales.txt
python -B geometry.py > geometry_check.txt
python -B waves.py > wave_check.txt
python -B rotation.py > run.txt
~~~

The scripts overwrite the generated results. Last digits, eigenvalue ordering within degenerate groups and binary archive metadata may differ across platforms.

## Files and units

| File | Content |
|---|---|
| scales.py, scales.txt | Boundary clock, dimensionless units and conversions |
| geometry.py, geometry_check.txt | Exact geometric force and speed bounds, symmetry, phases and Bessel recurrence |
| waves.py, wave_check.txt | Free Dirichlet spectrum, comparison with integer harmonics and independent precision checks |
| wave_radial.csv | Each radial family through 1,000 times the boundary frequency, including angular multiplicity |
| wave_rotating.csv | First 24 radial orders, every scalar azimuthal order and both frequency signs |
| wave_lock.csv | All 2,997 comparisons of natural and prescribed frequencies |
| layer.py | Nonlinear layer, its constrained Hessian and independent displacement checks |
| rotation.py, run.txt | Six cases and three axes, rotation equations, 216 eigenvalues per case |
| summary.json | Model settings, positive/negative/zero-real counts, numerical diagnostics |
| matrices.npz | Sites x, field Hessian, mixed and relaxation matrices, and each mass-normalized physical Hessian K and acceleration acc |
| sites.csv | Formal speeds, physical accelerations in model units, residuals at rest in the rotating frame. Site IDs 0–11 are primaries and 12–35 secondaries |
| spectrum.csv | All 3,888 frozen eigenvalues. The column imag_total equals center_in_Omega times the dimensionless clock plus imag_offset. Keep the split to avoid cancellation |

The 36-site eigenvalues use inverse model time, with one time unit about 104,077 Julian years. Angular wave frequencies include SI units. Axis labels 001, 110 and 111 are normalized directions. Field variables in the mobile calculation relax instantaneously. They have no independent inertia. A forced or time-periodic source law for these variables is absent from the papers. No valid stationary base state or closed orbit was found for a Floquet test.
