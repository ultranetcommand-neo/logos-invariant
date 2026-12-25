# SGI-002 · Geometry-Enforced Coupling

**2026-12-25 · Crimson University / Logos Invariant research · Computational development experiment**

Continuation of [SGI-001](../shared-geometric-invariant/README.md), following the public exchange with Roger Douglas Ware and Grok. The [protocol](PROTOCOL.md) was committed to this branch **before** numerical execution at [bee98a8](https://github.com/ultranetcommand-neo/logos-invariant/commit/bee98a8fdccd3bab061fbc207bbf373270d7ff12). All primary assertions passed. No independently measured coupling law or physical device was supplied; this is not a physical qualification or independent IG review.

## Principal result

Under a common, strictly injective distance-only interaction law, **13 distinct Euclidean sites with exactly equal passive pair couplings require affine dimension 12.** Lower-dimensional layouts can reproduce the same effective coupling matrix using pair-specific corrections, but those corrections can incur a rate penalty and need not remain valid when geometry changes.

This is a conditional geometric statement, not proof that physical reality is 12-dimensional. The result assumes all 78 pair couplings are governed by the same injective scalar law, with identical sites and no additional interaction mechanism. A flat, saturating, orientation-dependent, mediated or engineered coupling law is outside that theorem.

## 1. An exact obstruction, not just a simulation

Let n=13, let the rows of X be centered coordinates in R^d, and G=XXᵀ. Scale the geometry so the mean of the 78 squared pair distances is 1. Thus tr(G)=(n−1)/2=6. Write D_ij=||x_i−x_j||².

If every pair distance is one, double-centering gives G=(I−11ᵀ/n)/2, which has rank n−1=12. Therefore no Euclidean embedding of all 13 distinct equal-distance points exists in dimension less than 12.

There is also a quantitative lower bound for *any* normalized configuration of rank at most d:

    Σ_ij D_ij² = 2n Σ_i G_ii² + 2(tr G)² + 4 tr(G²)
    Σ_i G_ii² ≥ (tr G)²/n
    tr(G²) ≥ (tr G)²/d

The first line follows by expanding D_ij=G_ii+G_jj−2G_ij and using G1=0. Dividing the lower bound by n(n−1), then subtracting the squared mean of D_ij, gives

    Var(r²) ≥ (n−1−d)/(nd) = (12−d)/(13d).

Here the variance is of squared distances across unordered distinct pairs, not the variance of distances or couplings. Equality requires equal row norms and equal nonzero Gram eigenvalues. At d=12 the bound is zero; the regular simplex attains it. A regular 13-gon attains the d=2 bound of 5/13. This is a derivation of an elementary geometric constraint, not a claim of mathematical priority.

## 2. Baseline computational experiment

Construct the rank-12 unit-edge simplex. Project it using 32 seeded Haar-orthogonal bases per dimension; rescale projections globally to preserve RMS pair distance. Include a regular 13-gon and a 13-point line as controls. All 78 pairs participate. Primary dimensionless coupling function w(r)=exp(−2(r−1)); β=1 and β=4 are sensitivity controls in w(r)=exp(−β(r−1)). None of these β values is measured or fitted. The common reference unit is the original simplex edge.

**259 geometries, 2,325 baseline arm/law rows**, and **11,008 perturbation rows** (three jitter levels × 2,048, two bond-disorder levels × 2,048, six dilation levels × 128). Repeated arms, levels and seeds are not independent experimental subjects. Every variance bound passed.

Median results at β=2, across 32 projections per lower dimension:

| Dimension | Theoretical minimum Var(r²) | Observed median Var(r²) | Median coupling CV |
|---:|---:|---:|---:|
| 1 | 0.846154 | 1.482991 | 82.723% |
| 2 | 0.384615 | 0.689209 | 79.093% |
| 3 | 0.230769 | 0.413605 | 68.233% |
| 4 | 0.153846 | 0.267318 | 58.293% |
| 6 | 0.076923 | 0.138981 | 44.266% |
| 8 | 0.038462 | 0.068168 | 31.104% |
| 10 | 0.015385 | 0.027562 | 20.271% |
| 11 | 0.006993 | 0.012368 | 13.229% |
| 12 | 0 | 0 (numerical precision) | 0 (numerical precision) |

Coupling CV = population standard deviation divided by mean across the 78 coupling strengths. The theoretical bound concerns squared distances, not directly CV. These are sampled projections, **not** optimized embeddings or lower bounds on coupling CV. The fixed RMS scale does not also equalize physical footprint, maximum diameter or fabrication complexity.

The 3D passive median CV was 33.55%, 68.23% and 142.83% for β=1,2,4 respectively. Absolute values are sensitive to the specified law. In the primary comparison the median lower-12 normalized spectral spread is 0.5395 for passive 3D versus numerical zero for the simplex. The maximum non-origin destination spread at the SGI-001 peak phase point is 0.1972 versus numerical zero.

## 3. Cost of restoring the invariant by tuning

For each projected layout, compare fixed pair-specific ideal gains a=1/w and attenuation-only controls a=min(w)/w. The second can only decrease coupling rates; its highest common rate is the weakest raw bond. This is an abstract independent-control model — it does not establish the physical feasibility of arbitrary edge gains/attenuators.

| Primary β=2 | Passive 12D simplex | Passive 3D projection | Active equalization in 3D | Attenuation-only equalization in 3D |
|---|---:|---:|---:|---:|
| Coupling CV | ≈0 | 68.23% | ≈0 | ≈0 |
| Edges adjusted > log(1.01), median | 0 | 0 (no tuning) | 78 of 78 | 77 of 78 |
| Max/min gain ratio, median | 1 | 1 (no tuning) | 21.01× | 21.01× |
| RMS log gain, median | ≈0 | 0 | 0.6754 | 1.6596 |
| Common relative rate after equalization, median | 1 | Not equal | 1 | 0.24824 |
| Mean transferred population at raw reference τ*, median | 0.2840 | see data | 0.2840 | 0.0410 |

The active gain count varied from 76 to 78 edges in the 32 projections; no assertion that 78 *independent physical knobs* are necessary. Gain count measures this particular target-rate construction, not a minimum-control architecture. Attenuation-only maintains the same normalized evolution shape but with a median relative common rate of 24.82% (a 75.18% reduction in coupling rate, or about 4.03× longer evolution time to reach the same phase, in the median layout). This is not an optical loss budget, energy cost, or measured hardware performance.

## 4. Perturbations: where the advantage exists, and where it vanishes

Fixed gains determined at baseline; no retuning. Coordinates are perturbed with centered isotropic Gaussian vectors scaled to the same exact RMS per-site displacement (as a fraction of the original unit edge). The two dimensions have different directional projections of the displacement vectors; this is **not** matched per-bond radial noise. There are 512 cases per arm per jitter level. Each 3D projection shares exactly the same perturbation across its passive and tuned arms.

Median coupling CV:

| RMS positional perturbation | Passive 12D simplex | Tuned 3D projection | Passive 3D projection |
|---:|---:|---:|---:|
| 1% | 0.809% | 1.630% | 68.154% |
| 3% | 2.427% | 4.896% | 68.380% |
| 10% | 8.057% | 16.274% | 69.148% |

The 12D reference had about half the CV of tuned 3D for this noise model. Higher-dimensional isotropic motion generally projects less onto any particular bond at fixed displacement norm. This dimensional difference is a confound for claims of universal geometric robustness; it is not a physical hardware comparison.

### Common dilation

At ±10% common dilation, the simplex retains exact coupling uniformity to numerical precision, although its overall coupling rate changes (at +10%, e^(−0.2)=0.81873 of the original rate). The tuned 3D arms have median coupling CV of 6.668% at −10% and 6.674% at +10%. Algebra explains this: with frozen active gains, w(sr)/w(r)=exp(−β(s−1)r); this is common only when all original distances are equal (or s=1). The attenuation-only model multiplies this ratio by a common constant.

### Negative control: independent bond uncertainty

Apply identical independent centered log-coupling perturbations of 1% or 5% RMS per case; do not move the sites. The three equalized-baseline arms (simplex, active 3D, attenuation 3D) have the same coupling CV within 8.33e−17:

| Bond log-noise RMS | Passive 12D simplex CV | Tuned 3D CV |
|---:|---:|---:|
| 1% | 1.000% | 1.000% |
| 5% | 5.003% | 5.003% |

Thus geometry protects the modeled equal-coupling property against common Euclidean dilation, but does not remove disorder in the interaction law itself. The normalized dynamics of the three homogeneous baseline arms are identical under the matched bond errors. This negative control prevents overstating the potential benefit.

## 5. What has and has not been established

- **Established conditionally:** exact passive equality for 13 distinct sites under the stipulated radial law requires affine dimension ≥12. The squared-distance variance bound follows from positive semidefinite Gram matrices.
- **Demonstrated computationally:** a numerical geometry-to-coupling-to-dynamics pipeline, projection degradation, restoration by ideal pair-specific controls, rate penalty of attenuation-only equalization, and conditional robustness to displacement/dilation.
- **Not established:** a unique physical embedding from measured transport; actual 12-dimensional physical space; a real device coupling law; engineering cost, power or fabrication advantage; a universal noise advantage. No physical photonic or quantum experiment was performed.
- **Next physical test:** independently calibrate coupling versus spacing and orientation on a real 13-mode device, specify reachable graph and manufacturing error, freeze unadjusted pair measurements, then compare passive output versus blind tuning controls. A 12D simplex cannot literally be placed in 3D; a synthetic dimension or mediator must have a separately validated encoded-distance interaction. Check coupling matrix before transport, use held-out displacement/dilation, quantify rate and correction effort. A synthetic implementation with edge-specific hidden tuning is not evidence for passive geometry enforcement.

## Reproduce and inspect
Use Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0. From this directory:

    python -m pip install -r requirements.txt
    sha256sum -c SHA256SUMS.txt
    python -B run.py
    python -B -m unittest -v test_run

The runner replaces CSV/JSON outputs. Floating point results can vary slightly across linear algebra implementations; compare numerical tolerances. [results.json](results.json) contains full summary statistics and paired differences; all scalar case records are in the 14 CSVs indexed below (CSV values printed to 12 significant digits). [tests.txt](tests.txt) records four additional development implementation tests added after the primary protocol, all passed. These are not independent verification.

- Baseline: [β=1](baseline_beta1.csv), [β=2](baseline_beta2.csv), [β=4](baseline_beta4.csv)
- Position: [1%](jitter_0p01.csv), [3%](jitter_0p03.csv), [10%](jitter_0p10.csv)
- Dilation: [−10%](dilation_0p90.csv), [−5%](dilation_0p95.csv), [−1%](dilation_0p99.csv), [+1%](dilation_1p01.csv), [+5%](dilation_1p05.csv), [+10%](dilation_1p10.csv)
- Independent bond uncertainty: [1%](bond_0p01.csv), [5%](bond_0p05.csv)

Status: scoped mathematical derivation and computational assertions supported; physical validation not performed, independent qualification pending.
