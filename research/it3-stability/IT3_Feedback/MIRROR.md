# Testing odd membrane harmonics by reflection

Even membrane harmonics leave the displacements that are equal at opposite sites untouched. Odd harmonics couple to these displacements, so a separate test is needed. This calculation uses the gravity and fixed-Sun benchmarks at mass ratio 0.1 from the previous equilibrium calculation. It keeps the same equilibrium and the same site Hessian **with the other coordinates held fixed**.

## Conditions

Use mass-normalized coordinates. Spatial inversion acts on a displacement field by $v(r)\mapsto-v(-r)$. Assume the linearized system preserves inversion. In its odd sector, $v(-r)=v(r)$, there are 54 independent site coordinates. Surface potentials from odd regular solid harmonics of degree $l$ couple here because the gradient of an odd polynomial is even. Each column of the sampling matrix $M$ is a site vector with entries $\sqrt{m_i}\nabla H_l(x_i)$ in these reduced coordinates. Scalar normalizations of the harmonics do not affect the result.

Take an axis in a symmetry plane of the sites. Let $Q$ represent that mirror on the reduced site displacements, reflecting both the vector and the site. Here $Q$ denotes a reflection, distinct from the physical anisotropy tensor. The frozen site stiffness $E$ commutes with $Q$, while the spin cross product $J$ anticommutes with $Q$ because a mirror reverses handedness and the spin direction lies in the plane. Let $Q_w$ be the corresponding reflection on the additional odd coordinates. Require that the full stiffness $K$ commute with $R=\operatorname{diag}(Q,Q_w)$ and any full skew gyroscopic matrix $G$ anticommute with $R$. Reciprocal stiffness coupling, positive inertia and a positive fixed-site stiffness $D$ of the additional coordinates are assumed. In mass coordinates

$$
K=\begin{pmatrix}E&B\\ B^\top&D\end{pmatrix},\qquad D\succ0,\qquad \operatorname{im}B\subseteq\operatorname{im}M .
$$

This allows arbitrary coupling strengths, inertias, and mixing among the allowed modes subject to these symmetries. Additional even degrees of freedom can coexist in the other inversion sector. Damping on the wall alone is also allowed if it is symmetric and commutes with its mirror. The argument uses a finite number of auxiliary coordinates.

## Why a real growing exponent is forced

For real growth exponent $s$, the pencil $R(s^2 I+sG+K)$ is real symmetric. Its number of negative eigenvalues tends to $n_-(Q)+n_-(Q_w)$ as $s\to+\infty$. At zero the Schur complement of $Q_wD$ gives exactly

$$
n_-(RK)= n_-(Q_w)+n_-\!\left[Q(E-BD^{-1}B^\top)\right].
$$

The correction $-QBD^{-1}B^\top$ is nonpositive in the mirror-plus sector and nonnegative in the mirror-minus sector. Its positive part acts only within the columns of $Z=(I-Q)M/2$. Let the columns of $W$ be an orthonormal basis of $\ker Z^\top$. On their span the correction is nonpositive. Consequently

$$
n_-(RK)\ \ge\ n_-(Q_w)+ n_-(W^\top QE W).
$$

Whenever the restricted count on the right exceeds $n_-(Q)$, some eigenvalue crosses zero at strictly positive real $s$, giving an exponentially growing solution of the full coupled equations. This still holds if a different eigenvalue vanishes at $s=0$, since the strictly negative subspace persists for small positive $s$.

## Numerical evaluation

The code mirror.py builds the sampling matrix by polynomial recurrence and forms the restricted subspace by singular value decomposition. The following are numerical inertia counts at the inherited balanced benchmarks. Each column headed by a cutoff includes **all odd degrees** up to that cutoff. The count in the last column must be exceeded for the test to certify growth.

| Background | Mirror plane | Through 3 | Through 5 | Through 7 | Large-$s$ site count |
|---|---|---:|---:|---:|---:|
| Gravity | $z=0$ | 30 | 27 | 20 | 26 |
| Gravity | $y=z$ | 25 | 23 | 16 | 25 |
| Fixed Sun | $z=0$ | 28 | 28 | 27 | 26 |
| Fixed Sun | $y=z$ | 31 | 31 | 30 | 25 |

The smallest absolute eigenvalue in the restricted tests is above 0.057 in squared-spin units. These are floating-point checks with a clear margin. They have not been interval-certified. Symmetry-equivalent planes give the same counts. The first plane covers axes $(1,0,0)$ and $(1,1,0)$. The second covers $(1,0,0)$ and $(1,1,1)$. The axis $(1,2,3)$ is outside these mirror tests. A count at or below the threshold is inconclusive. The proof makes no claim about general higher odd degrees, responses that change the equilibrium Hessian, broken inversion or mirror symmetries, directed nonreciprocal forces, or other velocity couplings that break the symmetric pencil.
