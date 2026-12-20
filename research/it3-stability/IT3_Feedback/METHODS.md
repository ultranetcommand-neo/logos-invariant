# Dynamic feedback at 36 IT³ sites

## What is inferred

RADIAL.md treats the published clock, the rigid-wave limit, and a forced-boundary extension separately. All calculations at the sites assume the same free Newtonian point masses as the prior mechanical test. This is a conditional reduction. If the sites represent extrema of a continuous field, or if a moving surface changes interior sources directly, their stability requires different equations.

The tensor has a nonzero reference quadrupole. One can always add a surface action containing a kinetic term for a new normal coordinate $u$, a quadratic stiffness, and a coupling to the fluctuation $\delta Q$,
$$
\Delta L_\Sigma=\tfrac12\langle \dot u\,M\dot u-u K u\rangle+
\gamma\langle u (n^\top Q_0 n)(n^\top\delta Q n)\rangle .
$$
These terms vanish, with their first variations, at the reference $u=\dot u=\delta Q=0$. They do not change the fixed-wall radial equation with the surface held at rest. They do change the equations of the new surface variables. Positive choices of $M,K$ and different small $\gamma$ make distinct stable isolated wall responses for the same supplied data. Even the frequency and the inertial mass ratio discussed in the source do not separately fix the surface force per displacement. Frequency determines a ratio of stiffness to inertia for an isolated oscillator. The examined equations leave the dynamical boundary law underdetermined.

## Geometry, response and normalization

Use $G=M_p=R_p=1$, $R=\sqrt{3/2}$. Primaries are signed permutations of $(2,2,0)/\sqrt8$. Secondaries are the permutations with signs of $(2,1,1)/\sqrt8$ and mass 0.1. Mass-weighted displacements are $x_i=\sqrt{m_i}\,\delta r_i$. Time unit $t_*=\sqrt{R_p^3/(G M_p)}$ uses $R_p=243\sqrt2$ au and the previous 31.6 Earth-mass scale. The optional fixed central mass is $GM_\odot/(31.6GM_\oplus)$. The phase clock $c\Lambda_1/R_{\rm out}$, breathing rate $\omega_b$ and assumed mechanical spin $\omega$ are distinct.

Take real harmonics with $\langle Y_iY_j\rangle=\delta_{ij}$ under normalized solid angle. Let $b_0$ be the fractional uniform breathing coordinate. For each degree $l\ge1$, $b_{lm}$ is an active surface mass variation in primary mass units. The gravitational potential per unit mass it generates is $-b_{lm}F_{lm}(r)$ with
$$
F_{lm}(r)=\frac{(|r|/R)^l}{(2l+1)R}Y_{lm}(\hat r).
$$
This is the interior expansion of a surface mass kernel. Set $F_0=0$ for gradients and for the static tests, since the uniform component is treated separately. Site loads are $f_{lm}=\sum_i m_iF_{lm}(r_i)$. Thus $B_{i,lm}=\sqrt{m_i}\nabla F_{lm}(r_i)$ maps wall amplitudes to mass-weighted site acceleration and $B^\top$ gives the reciprocal perturbation of the load. Calculations use the exact angular derivatives with a centered finite difference cross-check. See [DLMF 18.12.11](https://dlmf.nist.gov/18.12.E11) and [14.30.9](https://dlmf.nist.gov/14.30.E9).

Let $q$ denote all five independent components of a symmetric trace-free spatial tensor, in the basis $n^\top\delta Qn=\sum_j q_jY_{2j}(n)$. Use $y_0=n^\top Q_0 n=3.5764(n_x^2-1/3)$ after removal of the printed rounding trace. In the previous trial action a term proportional to $b(n)(n^\top Qn)^2$ was allowed. The derivative in the reference tensor direction gives
$$
W_{lm,j}=2\langle Y_{lm} y_0 Y_{2j}\rangle .
$$
Only degrees 0, 2 and 4 occur. This is one explicit tensor coupling consistent with the symmetries. A bilinear $b\, n^\top\delta Q n$ is another possibility. The action selection and coefficient are unknown. All mixing integrals use a 20 by 40 angular rule. The energy used here is the local quadratic expansion around a reference. Any prescribed mean loads are accounted for separately from its derivatives.

### A stationarity test before the spectra

At each site the inertial and Coriolis terms vanish for a static configuration in the rotating frame. Eliminating wall variables at zero frequency gives their static response. For the unbalanced test in static.py we use only the reciprocal load $(f,0)$, without the optional axial drive. Separately we apply a unit probe corresponding to $\tfrac12 y_0^2$ with its mean removed. We compute the two responses from the static stiffness $S$ defined below. Neither experiment infers the wave amplitude.

With secondary unit normal $n_i$, tangent $U_i$ and axis $a=e_x$, define $Z_i=(a\cdot(n_i\times U_i))(a\times n_i)$ as in PREVIOUS.md. Its average pairing with any linear field, including the centrifugal acceleration, vanishes. Its pairing with every meridional field about $a$ vanishes pointwise. The bound
$$
{\rm RMS}_{24}\ge\frac{|\langle Z_i\cdot a_i\rangle|}{\sqrt{\langle |Z_i|^2\rangle}}
$$
gives 0.50064168 in units of $GM_p/R_p^2$ for all six tested surface responses. The unit probe pairs to zero, so an arbitrary multiple leaves this obstruction intact. A central force also drops out. By comparison gravity alone gives 0.49887631. Inversion symmetry forces the odd coefficients of the static load to vanish, even though odd perturbations can appear when sites move. Uniform-sphere quadrature at the same sites checks both the acceleration and its derivative with respect to radius.

## Conditional equilibria

To make the perturbation test well defined, separately grant the previous exactly balanced fields. This deliberately solves an inverse problem. It is not an equilibrium derived from the action. For $H_l=r^l\sum_{j=1}^3P_l(x_j/r)$, use the exterior potential
$$
-\tfrac12\omega^2[(u\cdot x)^2-r^2/3]+c_4 H_4+c_6 H_6 .
$$
The first term and the centrifugal potential sum to $-\omega^2 r^2/3$. Three independent stationarity components determine $c_4,c_6,w=\omega^2$. All 108 components are checked and the point-gravity Hessian is independently reconstructed. The largest residual is below $4.3\times10^{-12}$. FROZEN.md derives these equations. To leave the total equilibrium field unchanged we measure all auxiliary variables from that equilibrium, so the wall is loaded by $f(r)-f(r_0)$, equivalent to subtracting its reference load. This explicitly grants the wall its required equilibrium support.

### Dynamic equations and input choices

Use unscaled model time $t/t_*$. Write $v=(b,q)$ and append five zero columns to $B$. The coupled local equations with stationary reference are
$$
\ddot x+2|\omega|J\dot x+wKx=Bv,\qquad M\ddot v+Sv=B^\top x .
$$
Here $J=I_{36}\otimes [u]_\times$ and $K$ is the frozen mass-weighted site stiffness including centrifugal acceleration divided by $w$. In the numerical comparisons set $D_{ll}=d_l$ from RADIAL.md for each $l\ge1$ and $D_{00}=1$. The same radial scalar law is continued to other degrees for the tests. The degree-zero coordinate is independent of that extension. Define
$$
A=g\,W/\|D^{-1/2}W\|_2,\qquad
S=\begin{pmatrix}D&-A\\-A^\top&I_5\end{pmatrix}.
$$
The definition normalizes the off-diagonal block so the isolated static energy stays positive for $|g|<1$. The selected tensor stiffness is a unit convention for the comparison. The dimensionless breathing rate is $\hat\omega_b=\omega_b t_*$. The breathing mass is $1/\hat\omega_b^2$. Use diagonal masses $M_{ll}=\tau^2+(R_{\rm out}/ct_*)^2 a_l$ for shape modes and $M_{qq}=\tau^2 I_5$. The second term on the shape modes is the induced field contribution with unit transfer. The bare inertia choices below are diagnostics. No observed trajectory or stability target is used to tune them.

| Case | $g$ | $\tau$ | Breathing to tensor channel |
|---|---:|---:|---|
| uncoupled_Q | 0 | $1/\hat\omega_b$ | off |
| pulse | 1/2 | $1/\hat\omega_b$ | off |
| slow_mixed | 1/2 | $1/|\omega|$ | on |

Off means the row of $W$ for degree zero is set to zero before normalization. The mixed case lets the anisotropic reference couple uniform radius to $q$, so the bare breathing frequency need not equal a normal frequency. The pulse case uses the breathing clock as an inertia scale. It does not assert that every mode has that frequency. Each case runs both with degrees $0,2,4,6,8$ and with all degrees from 0 through 8. There are 45 or 81 membrane coordinates, 5 tensor coordinates and 108 site coordinates. Each case uses four axes and two gravitational backgrounds. These are 48 coupled systems with 316 or 388 first-order roots each.

### The exact dynamic response in this conditional completion

With a mode proportional to $\exp(z|\omega|t/t_*)$ in physical time $t$, the site pencil is
$$
P_{\rm eff}(z)=z^2 I+2zJ+K-\frac1w B[S+wz^2M]^{-1}B^\top .
$$
For the unexpanded radial response remove the $a_l$ part of $M$ and add $D_l(z|\omega|R_{\rm out}/ct_*)-d_l$ to the corresponding diagonal of $S$. On the real positive axis these parameter choices give positive wall stiffness, with no intervening wall pole. At zero frequency the Schur correction is negative semidefinite. It softens the site stiffness, but this alone would not prove gyroscopic instability.

response.py evaluates the unexpanded expression separately in four x-axis cases containing all degrees through eight. A determinant sign change brackets a positive real root. Bisection and the smallest singular value verify it. The roots agree with their finite-mass counterparts within $10^{-8}$ and have nonzero wall and tensor responses. The complete finite spectra are for the derivative expansion. The unexpanded check certifies growth without purporting to enumerate an infinite bulk spectrum.

For time evolution use the spatial site component of this real root, normalize the largest site displacement to one, and set all velocities, wall displacement and tensor perturbations to zero. Matrix exponentials advance the finite linearized system by half a turn. Repeated short steps are checked against a single full step and the quadratic energy. The pulse controls give 162.51 and 31.20 times the initial maximum displacement without and with a fixed Sun, respectively. The numbers depend on the initial state. They are not generic ejection times. The previous imposed-field study initialized velocities along an eigenvector, so the two amplification factors are not a measure of improvement over that study.
