> Background reproduced from the previous calculation. The present study reruns the harmonic and moment checks and independently reconstructs the two gravity equilibria. The other scripts cited in this background note belong to the previous archive.

# A conditional instability theorem for the 36 sites

## Statement and scope

Use the two point sets in PREVIOUS.md, the 12 signed permutations of $(2,2,0)/\sqrt8$ and the 24 of $(2,1,1)/\sqrt8$. Take primary mass 1 and secondary mass $\mu>0$. Each site has three free displacement coordinates. Include all Newtonian pair attractions and optionally a central mass $s\ge0$ held at the origin. Allow a prescribed exterior source whose potential per unit mass $\Phi$ is regular and harmonic throughout the interior. It is constant in the uniformly rotating frame, even when the sites move. Take any spin and any axis.

The field may contain **every** regular solid harmonic through degree 8 and arbitrarily high terms invariant under all signed permutations of the three coordinates. Below, “cubic symmetry” means this group symmetry, irrespective of polynomial degree. The higher terms must have well-defined second derivatives at the sites.

**Result.** If the 36 sites are stationary in that frame, the linearized equations have a mode with strictly positive exponential growth rate. Neither a choice of the field coefficients within this class nor a change of the spin axis can stabilize the configuration.

The proof concerns free point masses and a prescribed field. It does not cover elastic links, a surface that reacts to displacements, a volume density between the sites, a radially modulated nonharmonic interior potential, velocity-dependent vacuum forces, or unrestricted higher-degree symmetry breaking. Extrema of a continuous field would need a separate stability analysis of that field.

## 1. The only allowed breaking of cubic symmetry

Write $w=\omega^2$, let $u$ be the spin axis and let $r=|x|$. Define

$$
\Phi_2(x)=-\frac w2\left[(u\cdot x)^2-r^2/3\right],\qquad
\Phi_{\rm cf}(x)=-\frac w2\left[r^2-(u\cdot x)^2\right].
$$

The first term is harmonic. Their sum is $-wr^2/3$. The point forces, the central force and the gradient of this sum transform equivariantly under the full cubic group. Equilibrium then requires the sampled gradient of $F=\Phi-\Phi_2$ to be equivariant too.

Let $\Pi F$ denote the average of $F$ over the group. At each site $x$, the gradient of every rotated copy $F(Ox)$ is $O^\top\nabla F(Ox)=\nabla F(x)$. Thus $\nabla(F-\Pi F)$ vanishes on all sites. Only terms through degree 8 remain in this difference.

**Exact rank check.** The map from a regular harmonic polynomial to the list of its three gradient components at each of the 36 sites is injective, excluding constants, through degree 8. Under inversion, odd and even polynomials have gradients of opposite parity. They can be checked separately.

| Degrees | Columns | Rank |
|---|---:|---:|
| 1, 3, 5, 7 | 36 | 36 |
| 2, 4, 6, 8 | 44 | 44 |
| 1, 3, 5, 7, 9 | 55 | 52 |
| 2, 4, 6, 8, 10 | 65 | 54 |

For reproducibility, harmonic_rank.py constructs polynomials $\sum_k h_k(x,y)z^k$ by choosing each monomial of degree $l$ in $h_0$ or degree $l-1$ in $h_1$ with the other datum zero. It recurses by $h_{k+2}=-\Delta_{xy}h_k/[(k+2)(k+1)]$. These $2l+1$ independent solutions span degree $l$. Scaling all coordinates by $\sqrt8$ multiplies each degree's columns by a nonzero factor. Exact rational elimination and two nonzero minors in harmonic_rank.txt certify the ranks. The last rows explain why higher noncubic terms require further analysis.

It follows that $F=\Pi F$ identically. The only noncubic term compatible with equilibrium is precisely $\Phi_2$. The effective field is now the sum of the cubic background and $-wr^2/3$.

## 2. Rotating perturbations and the required moment inequality

Let $H=M^{-1/2}D^2V M^{-1/2}$, where $M$ is the diagonal mass matrix with three entries per site. The energy $V$ includes gravity, the fixed central source and the cubic part of $\Phi$ with the relevant site masses. It excludes the tide and centrifugal potential. Each Cartesian $3\times3$ block of $H$ is symmetric and traceless. For the pair potential this follows from the block being a scalar multiple of the Hessian of $1/|x_i-x_j|$. For the external terms it follows from Laplace's equation. The site permutation together with the Cartesian group action preserves $H$.

At $w=0$, $H$ has zero trace and is nonzero because of its pair blocks. Its symmetry then gives a negative eigenvalue and exponential growth. For $w>0$, use $\theta=|\omega|t$ and absorb the sign of spin into $u$. With $N=36$, define

$$
C=H/w,\qquad K=C-\tfrac23 I,\qquad J=I_N\otimes [u]_\times,\qquad
A=\begin{pmatrix}0&I\\-K&-2J\end{pmatrix}.
$$

Here $[u]_\times v=u\times v$. The 216 roots of the generator occur in opposite pairs because transposition changes the pencil $z^2 I+2zJ+K$ into its value at $-z$. If none grew, all would be imaginary, including possible zeros. For roots $\pm i\nu_j$ the three moments

$$
S_k=\frac{(-1)^k}{2}\operatorname{tr} A^{2k}=\sum_{j=1}^{108}\nu_j^{2k}
$$

must satisfy $S_2^2\le S_1 S_3$ by Cauchy–Schwarz on the lists $\nu_j$ and $\nu_j^3$. This necessary condition does not assume diagonalizability.

The determinant identity $\det(I-tA)=\det(I+2tJ+t^2K)$ and the power series of its logarithm give

$$
S_1=\operatorname{tr}(K-2J^2),\qquad
S_2=\operatorname{tr}(K^2-8J^2K+8J^4),
$$
$$
S_3=\operatorname{tr}(K^3-12J^2K^2-6JKJK+48J^4K-32J^6).
$$

Use $J^3=-J$. Each remaining spin-dependent contraction is quadratic in the unit axis, so cubic invariance makes it equal to its average over the three coordinate axes. For the three Cartesian cross-product matrices $J_i$, $\sum_i J_i^2=-2I$ and $\sum_i J_i B J_i=B^\top-\operatorname{tr}(B)I$. Consequently $\operatorname{tr}(J^2C^p)=-2\operatorname{tr}(C^p)/3$ and $\operatorname{tr}(JCJC)=\operatorname{tr}(C^2)/3$. Writing $T=\operatorname{tr}C^2$ and $U=\operatorname{tr}C^3$ gives

$$
S_1=72,\qquad S_2=T+240,\qquad S_3=U+4T+544.
$$

## 3. Why every such equilibrium fails

For a real traceless symmetric $3\times3$ block $B$, Cayley–Hamilton gives $\operatorname{tr}B^4=(\operatorname{tr}B^2)^2/2$. With TF denoting removal of the trace and $\|\cdot\|_F$ the Frobenius norm,

$$
\|(B^2)_{\rm TF}\|_F=\|B\|_F^2/\sqrt6.
$$

For two such blocks $D,E$ of unit norm, polarize using $[(D+E)^2-(D-E)^2]/4$. The triangle inequality and $\|D+E\|_F^2+\|D-E\|_F^2=4$ give $\|[(DE+ED)/2]_{\rm TF}\|_F\le1/\sqrt6$. Contraction with a third symmetric traceless block $F$ discards the antisymmetric and trace parts. By homogeneity,

$$
|\operatorname{tr}DEF|\le\|D\|_F\|E\|_F\|F\|_F/\sqrt6.
$$

Let $L_{ij}=\|C_{ij}\|_F$. The real symmetric matrix $L$ has $\operatorname{tr}L^2=T$. Sum the block bound over triples $i,j,k$. The sum of products of the norms is $\operatorname{tr}L^3$. Bounding the sum of cubes of its eigenvalues by the cube of their Euclidean norm gives $|U|\le T^{3/2}/\sqrt6$.

Put $x=\sqrt{T/6}$. Then

$$
\begin{aligned}
\frac{S_2^2-S_1S_3}{36}
&=\frac{T^2+192T+18432-72U}{36}\\
&\ge x^4-12x^3+32x^2+512\\
&=(x^2-6x-4)^2+4(x-6)^2+352>0 .
\end{aligned}
$$

This contradicts the necessary inequality for imaginary roots. Opposite pairing guarantees a growing root. The result uses no fitted parameters. moment.py verifies the polynomial identities and the trace coefficients with symbolic arithmetic.

## 4. A balanced example and a nonlinear check

Take $H_l(x)=r^l\sum_{j=1}^3 P_l(x_j/r)$ and $\Phi=\Phi_2+c_4H_4+c_6H_6$. For primary $p=(2,2,0)/\sqrt8$ and secondary $m=(2,1,1)/\sqrt8$, project the effective potential gradient along $p$ at $p$ and along $m,(-1,1,1)/2$ at $m$. The matrix on $(c_4,c_6,w)$ is

$$
\begin{pmatrix}
-7/4 & -117/32 & -2/3\\
-63/64 & 999/2048 & -1/2\\
-105\sqrt2/64 & 945\sqrt2/2048 & 0
\end{pmatrix}.
$$

The right side is the corresponding projection of the gravity acceleration, with self-forces omitted. The solution gives $w\simeq6.54393524+25.00409137\mu+2.25801053s$. At $\mu=0.1,s=0$ this requires $c_4=-0.2759606444$, $c_6=0.0656378019$ and $w=9.0443443811$. These coefficients are inferred from stationarity solely to test stability. An independent calculation in gyro_proof.py bounds the corresponding moment difference multiplied by $w^4$ with interval arithmetic.

spectrum.py solves three equivalent Cartesian equations, then tests **all 108** components independently. Six backgrounds and four spin axes give 24 complete spectra. In addition to the two point-gravity cases, four backgrounds carry over the previous relaxed scalar field with or without links and with or without a central mass. These four are numerical controls outside the theorem. Counts use a real-part tolerance of $10^{-7}$ in scaled time. Check balance.csv for residuals and pairing counts.

For spin along $(1,0,0)$, trajectories.py integrates the full pair forces with the prescribed field in the two gravity cases. It perturbs the positions and velocities along the fastest growing real eigenvector, normalizing the maximum site displacement to $\epsilon R_p$. Both signs are evolved from $\epsilon=10^{-7}$ and $10^{-8}$ by DOP853 over $0\le\theta\le\pi$. The reported factor is $\max_i|x_i^+-x_i^-|/(2\epsilon R_p)$. Individual signs are also in trajectories.csv. The factors 264.17 and 56.78 are early growth in the fastest directions, not universal growth factors or a prediction of a disruption time.
