# IT³ shell radius and angular harmonics

Independent follow-up to The Logos Invariant · 19 December 2026

Open [the illustrated report](IT3_Shell_and_Harmonics.html) locally. Its figures use embedded data and work without network access. [Field_proof.md](Field_proof.md) derives the full point-source obstruction and studies an independent degree-8 field. Each result concerns a scalar angular potential on a specified sphere.

## Findings

- At fixed observation radius, inverting a source shell and rescaling its mass preserves the entire angular potential. Applied to the prior Model F, it reverses containment. As an additional control, radii 0.82 and 0.86 both exceed the observation radius 0.75. They give opposite containment with two different positive mass fits and pass the prior angular tests. Their 48 saddles split into two orbits of 24.
- On the square-to-triangle mirror arc, maximizing the radius inside the primary hull gives the published midpoint and its radius. The maximization and containment assumptions are extra inputs.
- With adjustable lower coefficients, admitting degree 8 or 10 separately fixes the curvature signs and entire census. With the prior stationary trial held fixed, the two terms in a specified ratio preserve stationarity. The chosen amplitude provides an exact example. All three have a single 48-saddle orbit.
- For equal positive masses within each of the 12-site and 24-site orbits, both point-source sums have the same sign of angular derivative at a projected edge midpoint. No positive shell radii can cancel it. An independently imposed degree-8 field with a fitted amplitude restores the topology and multipole hierarchy in one example.

## Reproduction

Use Python 3.11 or newer with SymPy 1.14.0 and mpmath 1.3.0. The compiled checks require a C++17 compiler, IEEE binary64 with round-to-nearest, correctly rounded square root and no fast-math, implicit FMA contraction or flush to zero. The radius script invokes g++. The included scripts need no network. From the extracted directory run the following in a shell.

~~~sh
python -B verify_harmonics.py
python -B verify_radii.py
g++ -O3 -std=c++17 -ffp-contract=off -fno-fast-math field.cpp -o field
./field
~~~

For the original comparison cases F and G, run these commands.

~~~sh
python -B base/full.py
g++ -O3 -std=c++17 -ffp-contract=off -fno-fast-math base/cover.cpp -o cover
./cover
~~~

Check the package files with `sha256sum -c SHA256SUMS` on a system with GNU coreutils. The programs print their results. A failure raises an error. Last printed digits of interval endpoints can vary with compiler and hardware.

## What to inspect

| File | What it verifies |
| --- | --- |
| verify_harmonics.py | Inversion identity, geometric bounds, transverse sums, the old obstruction, exact spectral projections, unit-speed curvatures, depth gap, frequency ratios and global stationary-point classification. |
| harmonic_results.txt | Exact outputs for both refits and the paired addition with fixed old coefficients. Coordinates u,v parameterize the saddle orbit. |
| verify_radii.py | Checks the pinned source files and runs modified temporary copies. The observation radius and Model F directions stay fixed. Each secondary radius gets its own mass and frequency certificates. |
| radii.json | Interval cover and local checks for both radii. The second independent prime used for the algebraic conjugation is 2467 or 18181. |
| field.cpp | Interval proof for the full point potential plus one independent term. The degree-4 and degree-6 control runs retain the census and reverse the desired amplitude ordering. Only the degree-8 run checks the requested hierarchy. |
| field_results.txt | Computed coefficients, angular curvatures, depths, spectral bounds and certified boxes for the three external fields. |
| base/ | Pinned prior study inputs. Original dependencies are recorded in base/requirements.txt. The prior scan used NumPy, which is unnecessary for the commands here. |
| reference.json and reference_cover.txt | Rerun of the original two full angular examples. |

## Scope and provenance

The [prior study](https://github.com/ultranetcommand-neo/logos-invariant/tree/601d0ab4e1fd1ef379dde4f79dde13a2c019400d/research/it3-four-conditions) supplies the four operational tests, starting angular example and source conventions. Its [methods](https://github.com/ultranetcommand-neo/logos-invariant/blob/601d0ab4e1fd1ef379dde4f79dde13a2c019400d/research/it3-four-conditions/METHODS.md) identify the versions of Victor Logvinovich’s [field-equations manuscript](https://zenodo.org/records/21625774) and [Micro–Macro Bridge](https://zenodo.org/records/21627201). These two records were unavailable for an independent reread in this follow-up. The [coordinate implementation](https://github.com/Dr-Logvinovich/IT3-Solar-System-Quantum-Architecture/blob/8a4aadf1c52041cb5d058ba77221057a7ac8a8ff/it3_master_v23.0.py#L4425-L4453) was inspected directly.

The prior directional stress test constructs transverse, traceless Fourier tensors independently of the potential. Its multipole test uses spherical root-mean-square amplitudes. Angular nonresonance concerns the constrained Hamiltonian with round kinetic energy. The scalar ratio uses fixed constants. We do not infer a self-consistent metric, a measured physical shell or three-dimensional orbital stability from these checks.
