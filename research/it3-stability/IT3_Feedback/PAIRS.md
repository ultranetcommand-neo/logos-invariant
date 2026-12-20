# A growing motion that even surface modes cannot correct

## Claim

Suppose that the 36 points of FROZEN.md are in a steady, uniformly rotating equilibrium. Their frozen interactions consist of point gravity, an optional fixed central mass, and a regular harmonic exterior potential. As in that note, allow all degrees through eight and every higher term invariant under the full cubic group. Each orbit has equal positive masses. The additional moving surface and tensor variables act on the sites through gradients of spatially even scalar perturbations. Assume a fixed equilibrium Hessian when these auxiliary variables are held fixed and no additional direct velocity or self-interaction term on the sites.

**Then the linearized site dynamics have a growing solution for every spin axis, independent of the auxiliary inertia, coupling strength or response time.** This statement concerns the perturbative field seen by the sites. Keeping only even labels on auxiliary variables would be insufficient if a force law could still output an odd potential.

## Separation by inversion

Pair sites $r_i$ and $-r_i$ and take the same Cartesian displacement at each member. This gives 18 independent displacement vectors, or 54 coordinates. Let $P$ be the isometric inclusion, with entries $1/\sqrt2$ on the paired components. An even perturbation of the potential has opposite gradients at opposite points. Therefore $P^\top B=0$ for every column of that force map. The reciprocal source also satisfies $B^\top P=0$.

The frozen operator preserves the equal-displacement subspace. The direct pair Hessian is inversion invariant, as are the central term and the equilibrium exterior field. The equilibrium gradient rank argument in FROZEN.md excludes odd symmetry breaking in the stated class. The spin acts identically on both partners. It follows that the paired displacements evolve autonomously. In the reciprocal case a pure paired perturbation with the wall initially at rest never excites the wall to first order. Because the projected force itself is zero, even a different law for sensing the sites cannot change this subsystem if the output potential stays even.

## A sign contradiction for the paired subsystem

Let $H$ be the mass-weighted Hessian of gravity plus the cubic part of the exterior potential, as defined in FROZEN.md. At nonzero spin put $C=P^\top H P/\omega^2$. Each $3\times3$ block remains real symmetric and traceless because it is a scalar-weighted sum of such blocks. The block action is still cubic-equivariant. Every symmetry permutes the 18 antipodal pairs, and commuting with the spin projections works exactly as for the 36 sites.

With $J_{18}=I_{18}\otimes[u]_\times$ the 108-dimensional generator is
$$
A_p=\begin{pmatrix}0&I\\-(C-2I/3)&-2J_{18}\end{pmatrix}.
$$
The characteristic polynomial is even by transposition of the quadratic pencil. If no root grew, they would all be imaginary. Put $S_k=(-1)^k\operatorname{tr}(A_p^{2k})/2$. These would be the sums of powers $\nu_j^{2k}$ of 54 real frequencies. Cauchy–Schwarz requires $S_2^2\le S_1S_3$.

Apply the trace identities and the block inequality in FROZEN.md, now to 18 rather than 36 vector coordinates. For $T=\operatorname{tr}C^2$, $U=\operatorname{tr}C^3$ one gets
$$
S_1=36,\qquad S_2=T+120,\qquad S_3=U+4T+272,\qquad |U|\le T^{3/2}/\sqrt6.
$$
Writing $x=\sqrt{T/6}$ gives
$$
\frac{S_2^2-S_1S_3}{36}
=\frac{T^2+96T+4608-36U}{36}
\ge x^2[(x-3)^2+7]+128>0.
$$
The necessary inequality fails strictly. Opposite pairing ensures positive growth. The program moment.py verifies the symbolic reduction. The program modes.py computes all 108 eigenvalues of this subspace at each benchmark and matches them to the full even-wall spectra.

At zero spin the projected Hessian has zero trace and is nonzero. In particular an off-diagonal block for distinct antipodal pairs is proportional to a sum of the two Newtonian tidal matrices for the vectors $r_i-r_j$ and $r_i+r_j$. In a direction perpendicular to both, their quadratic forms have the same nonzero sign. A nonzero symmetric traceless Hessian has a negative eigenvalue, hence a growing mode.

## Scope

With fixed-Sun and no-Sun benchmarks the x-axis paired subspace alone contains 30 and 22 growing roots, respectively. The coordinate restriction is not a rigid translation of the array. Each antipodal pair can move differently from every other pair. The calculation treats all translational coordinates as free within an externally specified field.

The theorem does not assume a particular value for the anisotropy coefficient. It does require that direct even-potential output and the specified site Hessian. Odd potentials, new velocity forces, changing interior density, geometry-dependent contact terms and genuinely time-periodic equilibria are different problems. MIRROR.md and BOUND.md extend the numerical and analytic analysis to specified odd-mode classes. An arbitrary odd field, an actively driven wall or a field pattern in place of free point masses is not excluded.
