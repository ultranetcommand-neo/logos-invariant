# Arbitrary passive wall inertia, with odd and even modes

Run `python -B feedback_bound.py` and `python -B gyro_bound.py` in the directory containing the original `prior_matrices.npz` and `balance.csv`. Both need NumPy and SciPy. The second imports definitions from the first. This calculation fixes the **total equilibrium field** to the previously solved degree 2, 4, 6 controls. Only its incremental coupling is varied. The result is conditional on this equilibrium and the assumed site-to-wall interaction.

## The matrix test

Measure time in radians of rotation, mass-normalize site displacements and let $P(z)=z^2 I+2zJ+K$ be the previous site pencil. The wall variables may include tensor perturbations. Suppose their pencil is $W(z)=z^2 M+z(D+G)+S$, with real symmetric $M,S>0$, $D\ge0$ and real skew $G$. The off-diagonal blocks in the total pencil are $-B,-B^T$, constant in frequency. This describes reciprocal potential coupling. The only size assumption is
$$
 B S^{-1} B^T\ \preceq\ \eta LL^T .
$$
Here $LL^T$ bounds the static feedback for unit susceptibility in *every* surface mass harmonic, in spin-scaled units. The bound is a matrix inequality, allowing mixed modes, differing frequencies and any finite number of wall and tensor variables. The parameter $\eta$ scales static **feedback**, hence scales squared coupling at fixed stiffness. Neither unit susceptibility nor any other value of $\eta$ is asserted as an IT³ prediction.

For $z=a+ib$ with $a>0$ the Hermitian part of $W(z)/z$ is $aM+D+(a/|z|^2)S$. Thus $W$ is invertible and $\|S^{1/2}W^{-1}S^{1/2}\|_2\le |z|/a$. Writing $B S^{-1/2}=L F$ gives $\|F\|_2^2\le\eta$. By the Schur complement and cycling factors in the determinant, the coupled pencil has no zeros wherever $P$ is invertible and
$$
 \eta\frac{|z|}{a}\,\|L^T P(z)^{-1}L\|_2 < 1.
$$
Apply this on the entire vertical line at $a$. The same strict bound holds while scaling $B$ continuously from zero to its full value. Leading masses stay nonsingular, so roots cannot escape through infinity along this finite-dimensional deformation. No wall roots are in the open right half-plane when decoupled. Therefore the coupled system retains exactly the frozen-site count of roots to the right of the line.

If $G=0$, the imaginary part of the full pencil contracted with a mode $(u,v)$ is $2ab(\|u\|^2+v^*Mv)+b v^*Dv+2a\operatorname{Im}(u^*Ju)=0$. Because $\|J\|=1$, every growing root satisfies $|b|\le1$. On $a\ge1$, $|b|\le1$, the Hermitian part of $W$ is at least $S$. The first script uses this shorter segment and replaces $|z|/a$ by 1. The second allows arbitrary $G$ and refines the intervals further, explaining why its upper bounds can be numerically tighter.

## The wall kernel and numerical checks

For wall radius $R=\sqrt{3/2}$, the mixed derivatives with respect to $x_i,x_j$ of
$$
 \sqrt{m_i m_j}\sum_{l\ge1}
 \frac{(r_i r_j/R^2)^l P_l(n_i\cdot n_j)}{(2l+1)R^2}
$$
give the unit-response static matrix before division by $\omega^2$. This follows by expanding the two Newtonian site-to-surface kernels in harmonics orthonormal under $d\Omega/(4\pi)$ and integrating their product. The two arguments remain independent for the diagonal derivatives. Each degree gives a positive semidefinite Gram matrix. Its trace is $\sum_i m_i l(r_i/R)^{2l-2}/R^4$. The omitted trace after 64 degrees is less than $5.76\times 10^{-9}$, so adding this tail bound times the identity, plus a numerical margin, majorizes the full sum. A Cholesky factor after division by $\omega^2$ gives $L$. Any subset of harmonics is allowed.

The line tests cover whole intervals. For a midpoint $z$ and half-width $h$ the change in $P$ is at most $\delta=h(2|z|+2+h)$. With $U=P(z)^{-1}$ and $\delta\|U\|<1$, the change in $L^T U L$ is bounded by
$$
 \delta\|L^TU\|\,\|UL\|/(1-\delta\|U\|).
$$
For $G\ne0$ the integration-free check runs through $0\le b\le6$. Beyond that endpoint use $\|P^{-1}\|\le 1/(|z|^2-2|z|-\|K\|)$, with the positive denominator checked. After multiplication by $|z|/a$ this upper bound decreases. Complex conjugation covers $b<0$. The bounds use analytic remainders, ordinary floating-point inverses, singular values and eigenvalue counts. This is a numerical exclusion test, not a directed-rounding proof.

| Spin axis | No Sun, cut | Roots beyond cut | Fixed Sun, cut | Roots beyond cut |
|---|---:|---:|---:|---:|
| 100 | 1.57 | 16 | 1.17 | 8 |
| 110 | 1.97 | 4 | 1.25 | 8 |
| 111 | 1.81 | 12 | 1.33 | 6 |
| 123 | 1.89 | 4 | 1.33 | 4 |

With arbitrary gyroscopic wall terms the largest numerical upper bounds before multiplication by $\eta$ were 0.247629 and 0.000232400, respectively. Thus $\eta\le 3$ without the Sun and $\eta\le 4000$ with it conservatively pass for these axes. No special inertia or damping is selected. Changes of the equilibrium Hessian, larger static response, cross-velocity coupling, active feedback, indefinite wall energy, untested axes and continuum spectral limits require their own analysis.
