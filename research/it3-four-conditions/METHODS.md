# Can four IT³ conditions identify the 36 sites?

Independent mathematical experiment • 19 December 2026

Read [the results and conditional midpoint proof](README.md) first. Open IT3_Four_Conditions.html for the interpretation, original links and rotatable geometry. This folder contains the independent code and outputs. It requires no network once dependencies are installed. No manuscript or author software is redistributed.

## Reproduction

Use Python 3.11 or newer with the packages listed in requirements.txt. These match the tested environment. Run in this directory, with assertions enabled.

```sh
python -B check.py
python -B verify.py --verify
python -B sources.py --verify
python -B scan.py --verify
python -B full.py --verify
g++ -O3 -std=c++17 -ffp-contract=off -fno-fast-math cover.cpp -o cover
./cover
```

Without --verify the Python programs print their results as JSON. The C++ run should reproduce the counts in cover.txt. The last digits of interval endpoints and serialized expressions may depend on library and compiler versions. Use ordinary IEEE 754 binary64 arithmetic with correctly rounded square root and default rounding, without fast-math. Optional integrity check on the extracted files is `sha256sum -c SHA256SUMS`.

## What each calculation answers

[check.py](check.py) recomputes the derivative matrix in rational arithmetic using the binomial expansion of even Legendre polynomials. It verifies the rank and relation, the orbit of actual midpoints, the two face inequalities in the [conditional argument](README.md#what-forces-the-midpoints), the five hull exclusions, the study manifest and the contents of the ZIP when present. The ZIP omits itself. The repository manifest covers the ZIP.

1. verify.py produces the data in results.json. This is the exact angular harmonic test. It constructs all invariant modes of degrees 4, 6 and 12, checks the sign obstruction twice, and classifies cases A, B and C. The coefficients are constructed examples. They are free in this step. The sample for the published directions is our own trial with extra minima. The obstruction for those directions is independent of that trial.
2. sources.py produces the data in sources.json. It projects the point potential onto the three degrees on a sphere with radius squared 9/20. The radius choice and fitted mass ratios are exploratory. The secondary weights for D and E place wells at the proposed directions in the projection. Their nonzero slopes in the full potential reject these same parameters. This is a sensitivity check.
3. scan.py produces the data in scan.json. It screens the untruncated mass potential on t = 0.001, 0.002, …, 0.499 at 200 radii from 0.20 through 2.20 spaced by 0.01, skipping the primary shell r=1. The count 732 includes different radii of the same layout. It measures the filtered grid and has no statistical significance. Only the first five examples and cumulative counts are saved. F was among the grid points. G is a nearby rational construction outside the grid.
4. full.py produces the data in full.json. It checks F and G under the untruncated point potential at r=3/4, computes a negative stationarity mass ratio for the paper's direction at that radius, tests the multipole ordering and proves irrational local frequency ratios using algebraic conjugation. Values in this JSON are condensed decimals. The program checks comparisons on intervals before rounding. It imports the point generation and TT tests from the preceding modules.
5. cover.cpp verifies the entire angular critical-point count independently in F and G. It does not use Python or the JSON outputs. The two nontrivial saddle brackets were located numerically and are verified by interval sign changes.

## Model shared by the full-potential calculations

Take the 12 signed permutations of (1,1,0)/√2 with radius one and unit mass per site. Add the 24 signed permutations of (√(1−2t),√t,√t), each with radius σ = √3/2, the actual edge-midpoint radius in those units, and positive mass μ per site. Signed permutations include every independent sign choice, ignoring duplicates. Only t=1/6 gives the edge midpoints. The primaries and their stabilizing symmetry are unchanged. The squared largest secondary coordinate is invariant under the octahedral symmetry of the primary shell. Any rigid equivalence must preserve the centroid and the two radii, then preserve the primary cuboctahedron. Different largest squared coordinates therefore certify distinct layouts.

Use gravitational constant one. For direction n on the unit sphere and observation radius r, the angular potential is

    U(n) = −Σ_p 1/|r n − p| − μ Σ_s 1/|r n − σ s|.

The variables p,s in the sums are unit directions. Central terms are constant at fixed radius. Define A and B as the primary and unit-mass secondary sums, including the minus signs. Reflection makes the gradient at a proposed secondary site parallel to the meridian. Set μ=−A'/B' there using the unit meridional tangent (−√(2t), √((1−2t)/2), √((1−2t)/2)). This solves a constraint separately for every layout. It is not a prediction for μ. For a site at y and tangent h at n, D=|rn−y|², the contributions to first and second derivatives per unit mass on the great circle are

    −r h·y / D^(3/2)
    r n·y / D^(3/2) − 3(r h·y)² / D^(5/2).

Symmetry diagonalizes the two tangent Hessians in the directions coded in full.py. The masses used in interval checks come from the equation above. Rounded entries in full.json are for reading only. The kinetic model is H=|p|²/2+U(n) on the cotangent bundle of the unit sphere with round metric. Constant rescaling of the inertia changes the overall time scale. Constraining the radius is a choice in this experiment. None of these equilibria is asserted to be a stationary three-dimensional orbit.

## Cover proof

Every orbit on the sphere under signed permutations meets the chamber n=(1,x,y)/sqrt(S), S=1+x²+y², 0≤y≤x≤1. The scaled gradient G=sqrt(S) grad_chart(U)/r has the same zeros as the chart gradient. At a source (A,B,C), let h=(A+Bx+Cy)/S. Its contribution is

    −mass × (B−hx,C−hy) / D^(3/2).

The Jacobian is evaluated directly, with outward rounding of elementary operations. The axis, body diagonal and primary have zero gradient by their stabilizers. The secondary is stationary by the mass equation. The two remaining candidate orbits are on x=y and x=1. On either mirror, vanishing of the tested component suffices by reflection. A sign change gives existence, and a negative determinant gives saddle type. Each chamber root is distinct from the others.

Recursive subdivision covers the closed chamber. For each rectangle the code excludes zero by a component bound or a mean-value bound from the center. Otherwise it encloses the rectangle and a verified root in a larger rectangle. If every matrix in the interval Jacobian over this hull is nonsingular, the average Jacobian along a segment joining the two candidate zeros is nonsingular too, so they coincide. A box that cannot be certified is split again. Any remaining ambiguity at depth 30 aborts. Orbit sizes 6, 8, 12, 24, 24 and 24 give 14 peaks, 36 wells and 48 saddles. There are two distinct saddle orbits.

## Frequency proof for F and G

The two eigenvalues of the angular Hessian at each minimum are positive. With round unit inertia these are the squared local oscillation frequencies. Their ratios are algebraic. We prove irrationality without relying on a finite search through integer pairs.

All directions, tangents, radii and squared distances D used to compute the well Hessians and μ lie in K=Q(√2,√3,√5) before adjoining the square roots of the D's. For each ratio, full.py finds a D such that its square root can change sign under a field automorphism fixing the other square roots. The chosen rational prime is unramified in K because only 2, 3 and 5 can ramify there. The leading coefficient of every relevant minimal polynomial is a unit at this prime. The chosen D has a constant term divisible exactly once by the prime. Its norm has valuation one in its generating field, so some prime above it gives D odd valuation, still odd on extending to K. All other distances have valuation zero there. In the sole conjugate exception their sum with D is 21/8, a local unit. Minpoly tests and these exceptions are checked separately for each model.

Thus the chosen square class is independent of the rest. Changing the sign of its square root alone defines an automorphism over K of the radical field used at the wells. The code recomputes μ with this sign choice, then verifies by disjoint intervals that the squared frequency ratio changes. A rational number could not change. The frequency ratio is therefore algebraic irrational. The same conclusion for A–E follows directly from nonsquare rational squared ratios.

For an algebraic irrational ratio α of degree d, the integer minimal polynomial evaluated at a rational p/q gives |qα−p| ≥ c/|q|^(d−1) with c>0 by the mean-value theorem near α. Away from α the bound is easier. Thus the pair satisfies a Diophantine inequality with exponent max(2,d−1), which exceeds 1. In the analytic two-degree-of-freedom system the two possible nondegeneracy cases are covered by Eliasson, Fayad and Krikorian, Theorems 1.3–1.4, https://arxiv.org/pdf/1401.5748#page=4. This is a local KAM statement at each well. It says nothing about global transport, individual catalog orbits, or a simultaneous 36-frequency nonresonance condition.

## Multipoles and stress

Each orbit is inversion symmetric with isotropic second moment. Hence all odd multipoles and the quadrupole vanish. The angle-averaged squared size of degree l is calculated by summing P_l over all ordered site pairs, times the product of the radial mass weights divided by 2l+1. Each inner-shell weight is mass × r^l / R_site^(l+1) for the two full witnesses. See https://dlmf.nist.gov/14.30.E9. Full.py checks all even degrees through 42 and bounds the rest by the triangle inequality, since r is inside both shells. The criterion 4 > 6 > 12 is an explicit interpretation of a qualitative hierarchy. The allowed degrees 8 and 10 also contribute. The paper supplies no quantitative threshold for strong dominance.

For each unit site direction n and Fourier mode perpendicular-plane projector P=I−nnᵀ, take Q=diag(2,−1,−1) and E=PQP−P tr(PQ)/2. The code verifies En=0, tr(E)=0, symmetry and nonzero amplitude exactly. The static spatial sum Σ E cos(n·x) with zero time components is divergence-free in flat space. A constant isotropic vacuum term can be added separately. This illustrates admissibility of nonzero TT data in the linearized limit in the manuscripts. The direction-to-mode association is ours. No coupled metric sourcing these point masses was established.

## Provenance

Victor Logvinovich, July 27, 2026. The Micro–Macro Bridge, Zenodo record 21627201 v3, sections IV, V and VIII. Source Alen_v5.tex, lines 201–299, 329–363, 440–485, Zenodo MD5 649a41a9b41a6e710a8a901e894d9576. https://zenodo.org/records/21627201

Victor Logvinovich, July 27, 2026. Integration of the IT3 Framework with Einstein's Field Equations, record 21625774 v5, sections 1, 2, 4 and 6. Source enstein_v7.tex.tex, lines 49–84, 100–119, 144–190, 249–303, Zenodo MD5 ae69e8797f4fe2c0afff4b579382fd76. https://zenodo.org/records/21625774

The two source files were read directly and checked against these digests. The companion paper uses the wave operator on Q in the TT expression. Its weak-field interpretation is used here. The cuboctahedral drawing was independently generated using the midpoint rule in the GitHub coordinate construction at https://github.com/Dr-Logvinovich/IT3-Solar-System-Quantum-Architecture/blob/8a4aadf1c52041cb5d058ba77221057a7ac8a8ff/it3_master_v23.0.py#L4425-L4453.
