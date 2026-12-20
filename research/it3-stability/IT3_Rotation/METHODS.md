# Rotation and phase locking of the IT³ sites

## 1. Inputs and limits

The results use three distinct objects: a literal rotating set of sites, a field pattern, and a test particle in a resonant argument. They have different equations of motion. We do not identify a boundary frequency with a material velocity unless making that specific test.

Primary sources read in full-text TeX:

- V. Logvinovich, [Integration of the IT3 Framework with Einstein's Field Equations](https://zenodo.org/records/21625774), July 2026, v5, §§1, 3, 4.1–4.2 and 5. [Source](https://zenodo.org/records/21625774/files/enstein_v7.tex.tex?download=1), MD5 ae69e8797f4fe2c0afff4b579382fd76.
- V. Logvinovich, [The Micro–Macro Bridge](https://zenodo.org/records/21627201), July 27, 2026, v3, §§II–V and VII. [Source](https://zenodo.org/records/21627201/files/Alen_v5.tex?download=1), MD5 649a41a9b41a6e710a8a901e894d9576.
- The earlier conditional layer experiment borrows the form of the Ginzburg–Landau energy from Eq. (1) of [Logvinovich, Perez and Newton, June 17, 2026](https://www.academia.edu/168832893/The_Grand_Unification_of_the_IT_3_Torus_and_the_Perez_Hourglass_Field_Equation_Diophantine_Geometry_Prime_Indexing_and_the_Macroscopic_Resonator). Applying that quantum-fluid energy to a gravitational shell, allowing sources to move and optionally adding links are independent hypotheses.

Write $R_i=243$ au, $R_o=\sqrt3 R_i$, $R_p=\sqrt2 R_i$, $R_s=(\sqrt3/2)R_p$ and $\Lambda=\sqrt3(3+2\sqrt2)$. We use the exact radius ratios with the stated inner scale, avoiding inconsistent rounding of the radii. The two point sets have directions and radii from signed permutations of $(2,2,0)/\sqrt8$ and $(2,1,1)/\sqrt8$ in primary-radius units. They are the 12 vertices and 24 Cartesian edge midpoints. Geometry, not an inferred equilibrium, fixes the starting positions.

The July papers prescribe the clock

$$
\Omega_L=\frac{c\Lambda}{R_o}=\frac{c(3+2\sqrt2)}{R_i}.
$$

This gives $4.80662662696\times 10^{-5}$ rad/s, period 36.31089717 hours. The length scale is an external input. Positivity of $k^2=(n\Omega_L/c)^2-(\Lambda/R_o)^2$ for all integers $n\ge2$ alone would require only $\Omega_L>c\Lambda/(2R_o)$. It does not uniquely select the quoted clock. The paper describes the clock as a kinematic phase condition. It does not supply independent material angular velocities, a torque law or a dynamical field equation for perturbations of all the sources. The bridge's core period and transverse test-particle speed are separate quantities.

## 2. Force balance before eigenvalues

Let $r_i=Q(t)x_i$ with $Q^\top\dot Q=W$, $Wv=\omega u\times v$, and constant unit axis $u$. For physical acceleration $a_i$ in body coordinates, differentiating twice gives

$$
\ddot x_i+2W\dot x_i+W^2x_i=a_i,\qquad
W^2=-\omega^2\Pi,\quad\Pi=I-uu^\top.
$$

A steady shape with fixed sites therefore needs $a_i+\omega^2\Pi x_i=0$ at every point. Coriolis acceleration vanishes in that condition. For variable $W$ add $\dot W x_i$ to the left. Compare [MIT 8.01, Ch. 31](https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/mit8_01scs22_chapter31.pdf).

For the complete cubic configuration, a cubic-equivariant force evaluated at a primary points along its radius. For example the symmetry exchanging the first two coordinates and reflection of the third coordinate fix $(1,1,0)/\sqrt2$ and force this result. All other primaries are related by symmetry, so a scalar $a$ gives $a_i=-aR_pP_i$ for all unit vertices $P_i$. This includes any coefficients of co-rotating cubic scalar multipoles, symmetric mutual gravity, a central mass and equal adjacent links. It assumes no spin-dependent force that breaks the instantaneous symmetry.

The $P_i$ span three-dimensional space. Equilibrium requires $a I=\omega^2\Pi$ on that space, impossible for nonzero $\omega$ since the eigenvalues of $\Pi$ are 1, 1 and 0. More quantitatively, using $\langle PP^\top\rangle=I/3$,

$$
\frac{\langle\|a_i+\omega^2\Pi x_i\|^2\rangle_P}{R_p^2}
=(a-2\omega^2/3)^2+2\omega^4/9 .
$$

This is a lower bound even if one changes the radial force. For any axis the tangential part alone has mean square $\omega^4 R_p^2(1+\sum_j u_j^4)/12\ge\omega^4R_p^2/9$, by the fourth moment of the 12 directions. A different radial force at every primary cannot cure that residual either. Even for $r_i=R(t)Q(t)P_i$, the body-frame acceleration matrix is $\ddot R I+2\dot R W+R\dot W+R W^2$. Its symmetric traceless part is $R(\boldsymbol\omega\boldsymbol\omega^\top-|\boldsymbol\omega|^2 I/3)$. This excludes rigid precession or common breathing with nonzero spin while the primary forces remain cubic and radial. It does not exclude a distorted orbit or an additional anisotropic force.

**Material speed.** At $\omega=\Omega_L$ the weak-field light-cylinder radius is $c/\Omega_L=41.6922$ au. The primary RMS material speed would be $(2\Lambda/3)c=6.73009c$. Each site moving no faster than light must lie in one of the two polar caps with half-angle at most $\arcsin(\sqrt2/\Lambda)=8.053^\circ$, using even the smaller radius. Distinct directions are separated by at least $30^\circ$, so at most one site fits per cap. At least 34 of 36 would exceed $c$ for any axis. The numerical material test at this clock is deliberately formal. A phase pattern alone need not satisfy a material speed limit.

## 3. Field spectrum and phase tests

In the stated regular homogeneous separated problem with $j_\ell(kR_o)=0$, let $\alpha_{\ell p}$ be the $p$th positive zero of $j_\ell$, for $p=1,2,\ldots$ and $\ell=2,4,6$. Relax only the exact integer frequency lock. The full free scalar radial spectrum and its rotating-frame version follow from the displayed dispersion:

$$
\omega_{\ell p}=\Omega_L\sqrt{1+(\alpha_{\ell p}/\Lambda)^2},
\qquad \lambda_{\ell p m}^{\pm}=i(m\omega\pm\omega_{\ell p}),\quad -\ell\le m\le\ell .
$$

This uses $Y_{\ell m}\propto e^{im\varphi}$, $\varphi=\varphi'+\omega t$. It counts scalar angular components and does not assign independent physical tensor polarizations. These purely imaginary exponents describe independent free waves. They say nothing by themselves about a restoring force on a mobile site.

**Exact integer lock.** Enforcing $\omega_{\ell p}=n\Omega_L$ imposes $x=\Lambda\sqrt{n^2-1}$ and $j_\ell(x)=0$. For integer $n\ge2$, $x$ is nonzero algebraic. The rows of sine and cosine coefficients for $j_0,j_1$ are $(1/x,0)$ and $(1/x^2,-1/x)$, with determinant $-1/x^2$. The spherical Bessel recurrence advances the two rows by a matrix of determinant one. Thus $j_\ell(x)=A\sin x+B\cos x$ with real algebraic $A,B$ not both zero. Any zero would imply

$$
e^{2ix}=(A-iB)/(A+iB),
$$

an algebraic value forbidden by Hermite–Lindemann. This rules out every exact integer lock of the given regular homogeneous modes, independently of the scan or the chosen radius. See [NIST DLMF 10.49](https://dlmf.nist.gov/10.49), [10.51](https://dlmf.nist.gov/10.51), [10.58](https://dlmf.nist.gov/10.58) and the [Lindemann theorem](https://encyclopediaofmath.org/wiki/Lindemann_theorem).

The printed time-derivative boundary relation is automatically satisfied when the boundary value vanishes for all time. It then cannot supply a nonzero driver. The bulk wave equation has a source term. A specified driven equation can oscillate at a non-eigenfrequency. The result concerns the stated separated homogeneous expansion and does not exclude a different boundary impedance, a nonlinear shift or a forced response. The papers do not specify the feedback needed to calculate that response from mobile nodes.

**Stationary pattern.** For $Y_{\ell m}e^{-in\Omega_L t}$ to be steady in the rotating frame, $m\omega=n\Omega_L$. With $\omega=\Omega_L$ this requires $m=n$ up to signs. Only $|m|\le6$ need be considered for a stationary pattern in the listed sectors. Even if the eigenfrequency mismatch were removed, a scalar cubic degree-4 pattern built solely from $|m|\ge2$ would vanish with its angular gradient at both poles. In the normalization $Z_4=(35\sum_j u_j^4-21)/8$, zeros require $\sum_j u_j^4=3/5$. Stationarity on the unit sphere instead requires all nonzero components to have the same squared magnitude, giving $1,1/2$ or $1/3$. A complete rigid scalar $Z_4$ therefore needs other components too. An independent static field is a different hypothesis.

**Finite checks.** waves.py brackets the radial zeros on two grids, refines by Brent's method, and independently checks selected roots at 60 decimal digits. It reports 9,633 radial families through $1000\Omega_L$, plus all azimuthal orders and signs for the first 24 radial orders. For each $\ell$, order 25 exceeds $6.1\Omega_L$ so later orders cannot improve the nearest stationary match. That match has $(\ell,p,|m|)=(6,3,2)$, $\omega_{63}/\Omega_L=2.01397301579$. Its relative phase drifts $5.0303^\circ$ per clock cycle, or a full turn in 108.28 days if unforced. This is wave phase, not an angular travel distance of a material site. Higher integer harmonics can come closer in frequency but cannot be stationary in the same frame in these angular sectors when $n>6$.

**Orbital phase.** The displayed angle $\psi=4\lambda-4\varpi$ equals $4M$ by the [JPL definition of mean longitude](https://ssd.jpl.nasa.gov/glossary/l.html). Its unperturbed rate is $4n_{\rm orb}$ and $\langle\cos 4M\rangle=0$ over a full fast cycle. There is no independent lattice phase in this angle. Taken as a separate postulate, $\ddot\psi+\omega_{\rm lib}^2\sin\psi=0$ gives just $\pm i\omega_{\rm lib}$ at zero and $\pm\omega_{\rm lib}$ at $\pi$. This is a test-particle pair. The amplitude, orbital elements and secondary-frequency ratio are not determined by the geometry. Also, a frequency list containing two exact integer clock harmonics $n_1\Omega_L,n_2\Omega_L$ has integer relation $(n_2,-n_1)$. Such a list cannot itself satisfy the bridge's displayed nonresonance condition. Distinct basic frequencies would need their own proof. The radicals $\sqrt2,\sqrt3,\sqrt5$ each satisfy a polynomial over the rationals and are not algebraically independent. This observation does not rule out resonant stability by other arguments.

## 4. Full numerical site spectrum in the explicit extension

The physical time unit is $T=\sqrt{R_p^3/(GM_p)}$ with the paper's input $M_p=31.6M_\oplus$. We take the solar and Earth gravitational parameters, the au and $c$ from [JPL](https://ssd.jpl.nasa.gov/astro_par.html). The reference secondary mass ratio 0.1 is carried over from the preceding calculation, since the July amplitude ratio is unspecified. We use $R_p=G=M_p=1$ internally. The dimensionless clock is about $1.5786941\times10^8$. All controls use that same frequency without optimization.

All six cases include 630 point pairs with potential $-m_i m_j/|x_i-x_j|$ and no self terms. The solar controls add $-s\sum_i m_i/|x_i|$ for a fixed central mass $s=GM_\odot/(GM_p)$. Each added link has energy $k|x_i-x_j|^2/2$, $k=1$, for the 48 nearest primary-secondary pairs. Equal link forces on a midpoint cancel at the target. With $R=\sqrt{3/2}$ and normalized spherical average, the optional instantaneous surface energy is

$$
0.1\langle|\nabla_\Omega\phi|^2\rangle+\tfrac12\langle(\phi^2-1)^2\rangle
-\sum_i m_i\left\langle\frac{\phi^2}{|Rn-x_i|}\right\rangle,\qquad
\langle\phi^2\rangle=1.
$$

This uses unit layer mass and unit energy prefactor. The central mass adds a constant to the interaction with a normalized fixed-radius layer. These choices are conditional, with no parameter fit. The static metric is not added on top of the point forces. The previous static curvature result pertains to a different, prescribed potential.

At the symmetric initial state the field is solved on its cubic branch. Its **entire** real harmonic tangent space through degree 12 is used for the perturbation, including odd and noncubic directions. Of 169 coefficients, normalization leaves 168. Let $H_f$ be the constrained field Hessian and $B$ the mixed derivative. Relaxation changes the Cartesian Hessian by $-B H_f^{-1} B^\top$. The fixed-density part uses a complex-step derivative of the exact projected gravitational kernel. Three generic directional checks re-solve all 169 coefficients with a Lagrange multiplier at displaced positions, confirming the reduced shell Hessian within $3\times10^{-11}$ per component. Latitude quadrature refinement from 25 to 31 changes it by less than $3\times10^{-14}$ per entry. No independent time constants or masses were assigned to field coefficients.

Write $K=M^{-1/2}H_{\rm relaxed}M^{-1/2}$, with $M$ the diagonal mass matrix and $W$ repeated over all sites. For a mass-weighted displacement $q$ from the proposed geometry the linearized dynamics contain the nonzero constant term $M^{1/2}(a-W^2X)$. The homogeneous part has the 108-dimensional quadratic eigenvalue problem

$$
[\lambda^2 I+2\lambda W+W^2+K]q=0 .
$$

Equivalently $p=\dot q+Wq$ gives the 216-dimensional generator

$$
A=\begin{pmatrix}-W&I\\-K&-W\end{pmatrix}.
$$

This form avoids subtracting quantities of order $\Omega_L^2 T^2$. The code scales $p$ by $\sqrt{\|K\|_2}$ for conditioning. With angular velocity along each of [001], [110], [111], the rotation operator has three frequency centers $0,\pm i\Omega_L T$. We compute offsets about each separately. In circular coordinates, after subtracting one center write the block matrix as $[A_0,B_0;C_0,D+F_0]$ with the other two center separations in the diagonal $D$. The invariant graph $[I;Y]$ solves $DY=-C_0-F_0Y+Y(A_0+B_0Y)$. Iteration converges rapidly because the center separations are large. Each offset is an eigenvalue of $A_0+B_0Y$, with a full reconstructed eigenvector residual check. For the free gravity case translation contributes three double roots, one at each center, handled analytically. A direct 216-dimensional canonical solve (210 plus those six when translations are deflated) gives a second check. The maximum discrepancy is below $1.3\times10^{-5}$ model inverse-time units. The largest residual divided by the velocity scale in the centered calculation is below $4.1\times10^{-14}$. Root signs use a $10^{-7}$ threshold on the centered calculation and are cross-checked against the inertia of each projected stiffness.

For the latter check set $t=\|K\|_2$. Every eigenvalue lies within $\sqrt t$ of a center by the quadratic pencil. For offset $\delta$ from that center, eliminating other polarizations gives a distance of $-\delta^2$ from the central projected stiffness spectrum at most $t^2/[(\Omega_LT-\sqrt t)^2-t]$. This bound uses exact arithmetic. The code allows for eigensolver rounding separately. The projected eigenvalues stay far from zero outside the analytic translation sector. summary.json records both diagnostics.

The eigenvalues are **frozen Jacobian diagnostics**. In all cases a nonzero constant term immediately drives the system away from the evaluation point. They are neither normal modes about a solution nor Floquet exponents. Computing the latter would require an actual periodic solution and its variational dynamics along one full cycle.

## 5. Missing force and falsifiable follow-up

The acceleration required on the primaries is

$$
-\omega^2\Pi x=-\frac{2\omega^2}{3}x+
\omega^2(uu^\top-I/3)x .
$$

The first term is radial. The second term is the missing traceless component. Its simplest smooth linear realization comes from the potential per unit mass $\Phi_2=-\omega^2r^2P_2(\cos\theta)/3$, with $\theta$ measured from $u$. This specifies a target on the primary orbit. It does not determine a unique interpolation away from the sites. Both cubic source sets have zero mass quadrupole, consistent with the July papers. A steady axisymmetric quadrupole has $m=0$ and zero frequency in either frame. The printed oscillating $n\ge2$ waves cannot give that steady term at linear order.

A quadratic time average can generate this symmetry in principle. For a scalar $Y_{22}$ example the normalized intensity is $15(1-v^2)^2/8=1-(10/7)P_2(v)+(3/7)P_4(v)$ with $v=\cos\theta$. This angular demonstration supplies neither the sign of mechanical stress nor its radial profile or absolute strength. A predictive extension would have to calculate those from the action, cancel the remaining secondary forces and exhibit a viable equilibrium or periodic orbit. Material spin at the prescribed clock would still violate the speed bound even if a balancing force were supplied.
