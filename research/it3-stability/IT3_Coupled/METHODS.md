# IT³ | Equations, tests and scope

The first test treats the sites as static extrema of the prescribed metric. The second asks what a nonlinear scalar could contribute. The third releases all sources as mobile particles in an explicit conservative model. These are different interpretations. No use is made of orbital data or of a fitted force at a target position.

## 1. Sources and geometry

- Victor Logvinovich, [Integration of the IT3 Framework with Einstein's Field Equations](https://zenodo.org/records/21625774), July 2026, v5. [Source](https://zenodo.org/records/21625774/files/enstein_v7.tex.tex?download=1), MD5 ae69e8797f4fe2c0afff4b579382fd76. See §1, Remark 1 and Eqs. (4)–(6), §3, Eqs. (12)–(14), §4, Eqs. (15) and (19), and §5.
- Victor Logvinovich, [The Micro–Macro Bridge](https://zenodo.org/records/21627201), 27 July 2026, v3. [Source](https://zenodo.org/records/21627201/files/Alen_v5.tex?download=1), MD5 649a41a9b41a6e710a8a901e894d9576. See §§IV and VII, particularly the classification and radial equation.
- V. Logvinovich, J.-C. Perez and E. Newton, [The Grand Unification of the IT³ Torus and the Perez Hourglass Field Equation](https://www.academia.edu/168832893/The_Grand_Unification_of_the_IT_3_Torus_and_the_Perez_Hourglass_Field_Equation_Diophantine_Geometry_Prime_Indexing_and_the_Macroscopic_Resonator), 17 June 2026, Eq. (1) and periodicity in Eq. (4). The June free energy is written for a quantum fluid. The spherical gravitational coupling used below is our test hypothesis.
- [Companion construction](https://github.com/Dr-Logvinovich/IT3-Solar-System-Quantum-Architecture/blob/8a4aadf1c52041cb5d058ba77221057a7ac8a8ff/it3_master_v23.0.py#L4437-L4443) uses Cartesian averages of adjacent primary positions. The July papers define the angular sectors by cubic symmetry, even where earlier terminology suggests azimuthal indices.

Set $R_{\rm mid}=1$, $R=R_{\rm out}=\sqrt{3/2}$, $P=(1,1,0)/\sqrt2$, $M=(2,1,1)/\sqrt6$, $S=\sigma M$, $\sigma=\sqrt3/2$. The orbits under signed coordinate permutations give 12 primary and 24 secondary sites. These are Euclidean edge midpoints. For angular tests use $U=(-1,1,1)/\sqrt3$, $V=(0,1,-1)/\sqrt2$ at $M$. Both are unit tangent vectors. At $P$ use $T=(1,-1,0)/\sqrt2$ and $z=(0,0,1)$. Unit-speed angular paths are $n\cos t+h\sin t$.

The field paper assigns inputs for the two harmonic amplitudes, effective node mass and anisotropy. It gives a metric variation for a symbolic topological action with the transverse-traceless projection restricted to the boundary regime or linear order. It supplies no closed nonlinear equation for the anisotropy with backreaction from displacements of 36 sites. Its point potential prescribes sources. A test-particle libration frequency does not define their mutual dynamics.

## 2. Static test of the actual radial profile

In units $\Phi_0=GM_{\rm node}/R_{\rm mid}$, take $F=c^2(g_{00}-1)/(2\Phi_0)$ for the paper's positive lapse-squared convention and $s=M_\odot/M_{\rm node}>0$. Then

$$
F=-s/r+\cos(wr)\sum_j a_j r^{\ell_j} Z_j(n),\qquad
w=\frac{2\pi\,103}{\sqrt3(3+2\sqrt2)\sqrt{3/2}}.
$$

Use $Z_\ell=\sum_{i=1}^3 P_\ell(n_i)$ with Legendre $P_\ell(1)=1$ for 4, 6, 8 and 12. Add $\sum_{d} P_{12}(d\cdot n)$ over the four unoriented body diagonals. This spans both cubic degree-12 invariants. Cubic invariant polynomials are symmetric in $x^2,y^2,z^2$, with generators of degrees 2, 4 and 6. Removing multiples of radius squared leaves the harmonic multiplicity equal to the number of solutions $4i+6j=\ell$. The two chosen degree-12 polynomials are independent, as also shown by the nonzero determinant below. Grant all five amplitudes arbitrary real values. Degree 8 with the same radial profile is an extra freedom. Setting it to zero recovers the paper's band. Any smooth strictly increasing function of $F$ with positive derivative preserves the signs of its Hessian at stationary points, including the static redshift energy where the lapse is positive.

For a column $f(r)Z(n)$, the relevant rows are

$$
J=(F_r(P), F_r(S), \sigma\, U\cdot\nabla F(S), H_{Pz}, H_{Pr}, H_{Sr}).
$$

Here $H$ is a straight directional second derivative. The third row is the angular derivative at $M$. The fourth is the angular second derivative at $P$ plus $F_r(P)$ because the primary radius is one. For axis $d$, put $a=d\cdot n$, $b=d\cdot h$. Angular derivative and curvature of its Legendre term are $bP'_\ell(a)$ and $b^2P''_\ell(a)-aP'_\ell(a)$. The other two curvatures are radial.

Stack $J$ as rows for the six terms $-1/r$, 4, 6, 8, 12 axes and 12 diagonals to obtain $A$. Solve $A\lambda=e_1$. The determinant is about $2.23948\times10^8$. The first three entries in $J$ vanish at static equilibrium. What remains is

$$
c_z H_{Pz}+c_p H_{Pr}+c_s H_{Sr}=-s,
\quad(c_z,c_p,c_s)\simeq(0.06642656444,0.001078975505,0.02737999753).
$$

The exact weights are $-\lambda_{4:6}$ in one-based indexing. The displayed decimals are rounded. The directed interval determinant calculation in metric.py at 60 decimal digits encloses each weight at width below $10^{-45}$ and verifies positivity. Consequently at least one direction is unstable at any stationary pair of sites. This rules out simultaneous static wells under the stated profile. It covers neither geodesic libration with angular momentum nor an independently specified new radial profile.

**Optional superposition.** For completeness allow additional direct point gravity and the 48 links from §4, with unit primary mass, secondary mass $\mu>0$ and $G=1$. Evaluate each diagonal block of the total positional Hessian per unit mass, holding other sites fixed. The same identity for total derivatives has right side

$$
-s-1.7370586051-4.4036622820\mu+(0.2482412578+0.0547599951/\mu)k .
$$

The exact coefficients are enclosed in metric_intervals.json. Direct attraction worsens the obstruction. A sufficiently large inserted spring can remove this particular necessary obstruction, which by itself never establishes stability. This superposition could count the source contribution twice if the metric already represents those sources. It is a diagnostic only. The numerical shell experiment in §4 uses no such superposition.

**Common angular sphere.** The bridge's classification is a separate statement on a single sphere. For the original degrees 4, 6 and both 12s at a stationary $M$, certify.py checks $342A+1305B=258C+1384E$ exactly. Here $A,B$ are unit angular curvatures at a square-face and triangular-face center, and $C,E$ are the two at $M$ along $U,V$. Strict negative values on the left and positive on the right are incompatible. This excludes that full Morse classification. The two-radius test above does not need the face classification.

The second script independent_metric.py uses straight derivatives of homogeneous polynomials, a unit-length third displacement instead of angular displacement, and 40-digit interval row reduction. It recovers the same three curvature weights. Its overall sign convention takes $-s$ on the right.

## 3. What nonlinearity generates

In the June free energy take a real field, zero gauge field, $\alpha<0$, $\beta,K>0$, $K=\hbar^2/(2m^*)$, $\psi_0^2=-\alpha/\beta$. The normalized amplitude is $\phi=\psi/\psi_0$. Surface reduction onto the sphere with $\chi=K/(R^2\beta\psi_0^2)$ gives the normalized energy in §4. With no forcing both terms are nonnegative and a constant field minimizes them. This calculation assumes no imposed phase winding. Nonzero flux or topological defects would be new data.

For a pure weak additive drive in degree 4, the normalized Euler equation is $-\chi\Delta_\Omega\phi+(\phi^2-1)\phi=\epsilon J_4 Z_4$ up to a possible normalization multiplier starting at second order. Write $\phi=1+\epsilon a Z_4+\epsilon^2 b Z_8+\cdots$, omitting the other second-order modes from the notation. One gets $(20\chi+2)a=J_4$. The exact product identity on the unit sphere is

$$
Z_4^2=7/12+(63/143)Z_4+(140/99)Z_6+(980/1287)Z_8 .
$$

Thus $(72\chi+2)b=-3(980/1287)a^2$. The degree-8 coefficient in the **density** at order $\epsilon^2$ is $(980/1287)a^2(72\chi-4)/(72\chi+2)$. Even its sign depends on the material scale. This shows a possible mechanism. It does not fix the drive, the length scale or how density maps to a gravitational potential. The simulation uses a multiplicative multi-mode gravitational potential, so this additive-drive expression is not its amplitude prediction.

## 4. The conditional coupled experiment

In dimensionless units $G=M_{\rm node}=R_{\rm mid}=1$ and time unit $\sqrt{R_{\rm mid}^3/(G M_{\rm node})}$, let $m_i=1$ for the first 12 and $\mu$ for the other 24. Brackets denote the normalized angular average. We used

$$
E=-\sum_{i<j}\frac{m_i m_j}{|x_i-x_j|}
+\frac{k}{2}\sum_{(i,j)\in L}|x_i-x_j|^2
+\chi\langle|\nabla_\Omega\phi|^2\rangle
+\frac12\langle(\phi^2-1)^2\rangle
-M_L\sum_i m_i\left\langle\frac{\phi^2}{|Rn-x_i|}\right\rangle ,
\qquad \langle\phi^2\rangle=1 .
$$

The GL energy scale is one by choice. Other added assumptions are a rigid exterior layer of mass $M_L$, instantaneous relaxation, reciprocal Newtonian coupling, point-source motion, and optional zero-rest-length springs. There is no central mass in this experiment, no centrifugal support, no containment or anchoring force, no damping and no self-pair. The static July metric test above includes the solar term separately. None of the assigned benchmark parameters was chosen by solving for a target acceleration. The starting geometry is supplied. This tests persistence rather than formation or occupancy.

At each evaluation $L$ joins every secondary to the two closest primaries, with ties within that pair immaterial. Nearest and third-nearest distances are separated, and the links stay unchanged throughout the runs. For every midpoint $S=(P_a+P_b)/2$ the two spring forces sum to zero. Equal central forces to those endpoints also cancel for any shared differentiable radial law. The four links per primary give net force $-kP$. Increasing $k$ cannot cancel a preexisting force at an exact midpoint with fixed endpoints.

The field responds to the changing particle distribution. The very same interaction energy supplies the reaction force on each site. The envelope theorem permits differentiation at fixed field after constrained local relaxation. The retained real field uses all cubic-invariant modes through degree 12 including both 12s, seven coefficients with one norm constraint. We take the branch with positive mean and follow a local minimum by Newton iteration. The density extends through degree 24. Integrating the Legendre expansion up to that degree is exact for these projected integrals by orthogonality. A 25-by-50 Gauss–Legendre and uniform azimuth rule integrates the polynomial products through degree 48. The time integration uses velocity Verlet with all 108 positional coordinates free. Only the field basis is restricted in these trajectories. The separate linear response test below removes this symmetry restriction. The perturbed run is a numerical sensitivity check within the same restricted trajectory basis.

The baseline takes $\mu=0.1,\ \chi=0.1,\ M_L=1,\ k=1$, with $k=0$ the spontaneous-interaction control. Seven runs include the no-layer and no-link limits, factors of ten in $\chi$ and equal masses. All start at rest, and none has a site with acceleration norm below $10^{-9}$. At $t=0.05$, the 128-step baseline maximum relative energy drift was $3.82\times10^{-9}$ or less. Maximum final coordinate changes under 32 to 64 and 64 to 128 steps were $1.37\times10^{-8}$ and $3.44\times10^{-9}$ or less to rounding. Six numerical energy-gradient checks gave a maximum error below $1.4\times10^{-9}$. A 160-by-320 direct, unexpanded shell integral agreed at the representative primary to $10^{-14}$. The layer's signed potential coefficient at the earlier $r=0.75$ probe was about $-0.00010029$ for the initial baseline. The previous pure correction there was $+0.14852034$. This is only a sign and scale comparison since the responding layer changes other degrees as well.

### Does the field mediate only two links?

At the symmetric initial state allow every real spherical harmonic through degree 12, including odd harmonics. Remove the norm direction, leaving 168 field variations. Verify the projected residual and positive field Hessian $H$. With $B$ the mixed position-field derivative, linear relaxation yields $\delta\phi=-H^{-1}B^\top\delta X$ in tangent coordinates. The correction to the positional Hessian is

$$
\Delta H_X=-B H^{-1}B^\top .
$$

The direct particle gravity and optional links are excluded from this correction. At fixed field the external potential is additive over particles. Thus the off-diagonal blocks isolate communication through the field. For each primary-secondary pair use the Frobenius norm of its $3\times3$ block. A nonzero block is a cross response, not evidence of attractive binding. The quadratic two-link law would give $-kI$ at 48 blocks and zero at the other 240.

The baseline has all 288 blocks nonzero, with a clean gap between the two nearest and all the rest in every column. The other ten primary sites per secondary carry 36.4192% of the sum of squared norms over the 288 blocks. This percentage measures neither force nor energy. Even a nearest block differs from its scalar part by 48.59% of its own Frobenius norm. Increasing the quadrature from 25 to 31 latitude nodes changes the full matrix by less than $2.1\times10^{-14}$ per entry. At cutoffs 8, 12, 16 and 20 the corresponding outside shares are 36.277%, 36.419%, 36.400% and 36.398%. Varying $\chi$ from 0.01 to 1 yields 28.45% and 57.48% at the endpoints. All tested cases retain the two-largest pattern. The ordering is a result for these controls, not a theorem for all fields.

## 5. Scope of the static exclusions

**Any exterior Newtonian layer in the free-source experiment.** Suppose a joint local minimum exists. Freeze the layer at this minimum. A common small translation $h$ leaves internal gravity, links and layer energy unchanged. The remainder $\sum_i m_i U(x_i+h)$ is harmonic in $h$ because the frozen layer potential is harmonic throughout the common connected interior. A local minimum of a harmonic function makes it constant near zero. All nearby translated states then have the same minimum energy, so each must be stationary under independent site motions too. The internal forces are unchanged by translation. It follows that $\nabla U$ is constant on an open ball around a site and hence, by analyticity, throughout the interior. Summing all site forces makes this constant zero. With no exterior force, the internal energy along uniform dilation is $-A/t+B t^2$, $A>0$, $B\ge 0$, with positive derivative $A+2B$ at one. This contradicts stationarity. The same trial applies to a smoothly relaxed local-minimum branch because it cannot have greater energy than leaving the field fixed nearby. See [Axler, Bourdon and Ramey, Harmonic Function Theory](https://www.axler.net/HFT.pdf), §§1.8, 1.27–1.29.

This excludes a static local energy minimum for free sites with this coupling at any positive masses, for every $k\ge0$, even with additional exterior multipoles. It does not apply to an imposed center constraint, volume forces that violate harmonicity, the July cosine profile, a rigid support, time-dependent driving or rotating relative equilibria.

**Center-preserving checks for a narrower family.** For an imposed regular solid degree-8 potential the dilation energy is $-A/t+Bt^2+Ct^8$. At stationarity $E''(1)=-9A-12B<0$. For arbitrary regular solid degrees 4, 6, 8 together, eliminate their three amplitudes from stationarity along $P,S,\sigma U$ at the source sites. Their response matrix has determinant $-838907685\sqrt2/67108864$. Use $D$ for total dilation curvature. Use $H_P,H_S$ for half the total second derivative when an antipodal pair of its class moves by opposite unit tangent shifts along $T$ or $V$. Each motion preserves the center of mass. The pair correction to the corresponding one-site curvature is $m_i^2/(2|x_i|)^3$. The code brackets each radical with rational endpoints using integer square roots and obtains

$$
D+3H_P+2H_S < -11-820\mu-2100\mu^2-18k-\mu k < 0 .
$$

Thus at least one of those directions is downhill even if translations are removed in this narrower model. These homogeneous functions differ from the July radial profile.

## 6. Independent test of the proposed wave lock

Combining the bridge's separated homogeneous dispersion with the prescribed integer frequency and the stated zero of the regular spherical Bessel function requires $x=kR=\sqrt3(3+2\sqrt2)\sqrt{n^2-1}$ and $j_\ell(x)=0$ for integer $n\ge2$. This $x$ is nonzero algebraic, independent of the radius.

The sine and cosine coefficients of $j_0,j_1$ form rows $(1/x,0)$ and $(1/x^2,-1/x)$ with determinant $-1/x^2$. The spherical Bessel recurrence advances a pair of rows with determinant one. Thus $j_\ell=A\sin x+B\cos x$ with real algebraic $A,B$ not both zero. A zero would imply $\exp(2ix)=(A-iB)/(A+iB)$ algebraic, contradicting Hermite–Lindemann. This is an all-integer argument. The 2,997 diagnostics in wave_scan.csv only illustrate it for $n=2,\ldots,1000$ and $\ell=2,4,6$. At $n=2$, $j_4(x)\simeq-0.0413230$.

See [NIST DLMF 10.49](https://dlmf.nist.gov/10.49), [10.51](https://dlmf.nist.gov/10.51), and the [Lindemann theorem](https://encyclopediaofmath.org/wiki/Lindemann_theorem). This test requires the displayed zero boundary value, regular branch and exact dispersion simultaneously. A forced inhomogeneous problem, independent eigenfrequencies, changed boundary conditions or nonlinear frequency shifts require their own equations. The result makes no claim about all possible standing waves.

## What would complete the derivation?

An explicit action for the anisotropy or a closed field equation is needed, including the term by which site displacements change it, its reciprocal force or stress, a normalization, boundary and driving conditions, and a rule defining a node. If nodes are moving extrema of a field pattern, the appropriate test is to solve for the pattern and its perturbations. A periodic orbit would require a stability calculation over one period. The particle-release calculation does not stand in for those tests.
