# IT³ | A coupled test of the 36 sites

Read IT3_Coupled_Model.pdf for the findings and METHODS.md for the definitions, proofs and limits. This is an independent calculation. It distinguishes a field extremum from a gravitating particle. The papers do not supply a closed dynamical system for 36 mobile sources.

## Reproduce

Tested in Python 3.12.16 with the packages pinned in requirements.txt. From this directory, optionally verify the original archive first with the first command below. Install dependencies in an isolated environment if needed. The five scripts run offline and overwrite their own outputs. Use ordinary Python with assertions enabled.

~~~sh
sha256sum -c SHA256SUMS
python -m pip install -r requirements.txt
python -B metric.py > metric_check.txt
python -B independent_metric.py > independent_metric.txt
python -B certify.py > certificate.txt
python -B coupled.py
python -B response.py
~~~

## Output guide

| Script | Artifacts | Purpose |
|---|---|---|
| metric.py | metric_intervals.json, metric_check.txt | Directed interval elimination for the July static metric at two radii. |
| independent_metric.py | independent_metric.txt | Independent Cartesian derivatives and interval elimination by row reduction. |
| certify.py | certificate.txt, wave_scan.csv | Symbolic angular identity, degree-8 projection, bonds, solid harmonics, wave recurrence and scan. |
| coupled.py | results.json, trajectory.csv, positions.npz | Reciprocal field relaxation and free-site motion. The CSV and NPZ are for the 128-step reference run. |
| response.py | field_response.json, field_response.npz, pairs.csv | Full harmonic tangent space at the symmetric state. Includes all 288 primary-secondary blocks, excluding direct gravity and added springs. |

Coordinates are Cartesian. Site IDs 0–11 are primary and 12–35 secondary. The arrays t and x in positions.npz contain 129 time samples and the 129 × 36 × 3 positions. The response array in field_response.npz is 108 × 108 in site order, three Cartesian coordinates per site. Compare floating-point results to numerical precision. Binary output or last digits may vary by system. The manifest covers the distributed files before rerunning.

No experimental data were used and no parameters were adjusted to make the sites stable. The benchmark parameters are assumptions. Neither stability in a rotating frame nor nonlinear general-relativistic time evolution was simulated.
