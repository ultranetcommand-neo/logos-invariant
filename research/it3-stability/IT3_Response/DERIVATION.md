# Generating the field and testing the carriers

This is a conditional Newtonian calculation. A mobile source is a separate hypothesis from a field-pattern node. The calculation does not assert that IT³ requires its nodes to be Newtonian particles. The four operational checks in the [prior study](https://github.com/ultranetcommand-neo/logos-invariant/tree/601d0ab4e1fd1ef379dde4f79dde13a2c019400d/research/it3-four-conditions) supplied no constitutive law for a shell.

## Fixed conventions

Set $G=1$. The 12 unit-mass primaries are signed permutations of $P=(1,1,0)/\sqrt2$. The 24 secondaries are signed permutations of $\sigma M$, where $\sigma=\sqrt3/2$ and $M=(2,1,1)/\sqrt6$. Each has mass $\mu=0.1$ unless expressly varied. The probe radius is $r=3/4$. Use $U=(-1,1,1)/\sqrt3$ and $V=(0,1,-1)/\sqrt2$. Angular derivatives are along the unit-speed great circle $M\cos t+h\sin t$. They are derivatives of potential with respect to angle. To convert the negative slope to tangential acceleration divide it by the evaluation radius.

Write $Z_\ell(n)=\sum_i P_\ell(n_i)$ for Legendre polynomials $P_\ell$ with $P_\ell(1)=1$. The cubic invariant space at each of degrees 4, 6 and 8 is one-dimensional. The generating function and spherical harmonic addition theorem give the radial kernel

$$
g_\ell(r,a)=\frac{\min(r,a)^\ell}{\max(r,a)^{\ell+1}},\quad
\langle Z_\ell^2\rangle=\frac{3 Z_\ell(1,0,0)}{2\ell+1}.
$$

Angles are averaged with $d\Omega/(4\pi)$. The corresponding coefficient of the bare potential is

$$
b_\ell(r)=-\frac{12Z_\ell(P) g_\ell(r,1)+24\mu Z_\ell(M)g_\ell(r,\sigma)}
{3 Z_\ell(1,0,0)}.
$$

This uses [NIST 18.12.11](https://dlmf.nist.gov/18.12.E11) and [NIST 14.30.9](https://dlmf.nist.gov/14.30.E9). The earlier correction was $+\lambda Z_8$ with $\lambda=-D_U W(M)/D_U Z_8(M)$ for the negative point potential $W$. The pinned [companion manuscript, p. 7, eqs. 7–8](https://github.com/Dr-Logvinovich/IT3-Solar-System-Quantum-Architecture/blob/8a4aadf1c52041cb5d058ba77221057a7ac8a8ff/Solar_v16.pdf) labels the midpoints and describes separate bowl spacing. Its literal single-axis $m=6,12$ pattern is invariant under a 60-degree rotation about that axis. A unique symmetry-preserving response to that pattern alone shares this invariance. In the stated axes $Z_8$ changes from $99/64$ at $(1,0,0)$ to $-2277/16384$ after that rotation. A cubic degree-4 driver, as used below, already exists in the point model. The [published coordinate routine](https://github.com/Dr-Logvinovich/IT3-Solar-System-Quantum-Architecture/blob/8a4aadf1c52041cb5d058ba77221057a7ac8a8ff/it3_master_v23.0.py#L4437-L4443) explicitly averages adjacent vertices.

## Three candidate mechanisms

**Single passive density mode.** At any shell radius $a>0$, $g_8(a,\sigma)/g_8(a,1)\le\sigma^{-9}$. With the benchmark masses, $Z_8(P)=891/1024$ and $Z_8(M)=-1903/3072$ imply $b_8(a)<0$. A freely relaxing density mode $dM/d\Omega=C+q Z_8$ with energy $Kq^2/2+b_8(a)q$ after factoring out the positive angular normalization and with effective $K>0$ chooses $q=-b_8/K>0$. Its potential coefficient is $-4\pi q g_8(r,a)/17<0$. This rules out that simple stable response. Other couplings, other signs and driven modes require separate models.

**Quadratic coupling.** Direct expansion on the unit sphere gives

$$
Z_4^2=\frac7{12}+\frac{63}{143}Z_4+\frac{140}{99}Z_6+\frac{980}{1287}Z_8.
$$

A model postulating only $\kappa\Pi_8[(b_4 Z_4)^2]$ predicts $\lambda=\kappa(980/1287)b_4^2$. In the stated primary potential units, $\kappa=1$ gives 0.151677402300 against the fitted 0.148520339913. The difference is 2.13%. A dimensional coupling has inverse potential units. The value 0.979185677371 is obtained by matching, and the projection that removes lower degrees is a separate assumption.

**A shell carrying the angular gradient energy.** Suppose mass per solid angle on a thin sphere of radius $a$ follows the angular strain energy of a prescribed scalar shape $Z_4$. This is an extra constitutive assumption. All normalization and stiffness information is in its total mass $m_s$. It does not imply that gravitational field energy is a freely available positive mass. For a field $F=Z_4$, $\Delta_S F=-20 F$ and $|\nabla_S F|^2=(\Delta_S/2+20)F^2$. Consequently

$$
\frac{dM_s}{d\Omega}=\frac{m_s}{4\pi}\frac{3}{35}|\nabla_S Z_4|^2
=\frac{m_s}{4\pi}\left(1+\frac{54}{143}Z_4-\frac4{33}Z_6-\frac{448}{429}Z_8\right).
$$

This is nonnegative by construction and integrates to $m_s$. Write $L=\max(a,r)$ and $q=\min(a,r)/L$. The shifts, after subtraction of the bare point field, are

$$
(\delta_4,\delta_6,\delta_8)=\frac{m_s}{L}
\left(-\frac6{143}q^4,\frac4{429}q^6,\frac{448}{7293}q^8\right).
$$

The exact prediction is $\delta_4\delta_8=-(504/17)\delta_6^2$. It requires one shell of the specified shape with no other residual fields. Check also $q^2=-(9/2)\delta_6/\delta_4\in(0,1]$. Independent inputs could be either the mass and radius or the signed lower shifts. RMS magnitudes without signs do not suffice. The same pair of shifts is compatible with radial inversion if neither side of the shell is specified. This relationship has not been tested against observations.

## Two radii and the movable-source check

Call $T(r)=-D_U W_r(M)>0$ the required correcting slope. On the source sphere omit the site itself. For a source at $y$ of mass $m$, $d=|rM-y|$, the first two derivatives of the individual term are

$$
-\frac{mr(h\cdot y)}{d^3},\qquad
\frac{mr(M\cdot y)}{d^3}-\frac{3mr^2(h\cdot y)^2}{d^5}.
$$

The same self term is angularly aligned at the probe sphere and has zero slope there, but contributes to its Hessian. A pure degree-8 field generated entirely outside both radii grows as $r^8$ inside. For the amplitudes and mismatch see results.txt. More generally the bare small-radius slope has a nonzero term of order $r^4$, so no regular source-free pure degree-8 addition can pin the direction throughout an open radial interval inside the secondary shell.

For the gradient-energy example, solve $m_s \sum_j f_j g_j(r,a) D_U Z_j(M)=T(r)$ at $r=3/4$ and at $r=\sigma$, where $f_j$ are the three weights above. Each factor $f_jD_U Z_j(M)>0$. Between the two radii, the mass required by the inner equation strictly increases with $a$, and the mass required by the outer one strictly decreases. Their crossing is unique in that interval. The interval calculation brackets the common radius and mass. This fit uses both targets. It gives no independent estimate of either parameter. The monopole is constant on each evaluation sphere and is omitted from angular tests.

For the free source, let $C,E$ denote the two angular curvatures of the self-excluded potential along $U,V$. Their signs are necessary tests for stability when an individual site may move and the other sites and imposed field are held fixed. With the local pure degree-8 coefficient set by stationarity, direct interval arithmetic gives, per unit test mass,

$$
C=8.727432620148-5.503171851248\mu,\qquad
E=-23.200621919457+11.642295118187\mu
$$

where printed coefficients are rounded. Positivity would require $\mu<1.585892$ and $\mu>1.992787$ simultaneously. Even nonnegative signs cannot coincide. This includes arbitrary radial profiles for the imposed pure mode. Central forces do not change these angular derivatives.

The same obstruction holds for any added mixture with $\delta_j D_U Z_j(M)\ge0$ for $j=4,6,8$ only. At fixed correcting slope the added curvatures per unit slope are convex combinations of the single-mode values. Their two maxima both occur at degree 8, as verified exactly by check.py. Thus pure 8 already gives the most favorable two curvatures among those mixtures. This argument does not cover sign-opposed contributions, additional degrees, fields that rearrange when one site moves, independent mechanical supports, time-dependent motion or stress fields in a coupled metric.

## A radius from a different mechanical assumption

Let a freely located point $x$ interact elastically with the nearest two distinct primaries. Its energy is $k/2$ times the minimum of $|x-a|^2+|x-b|^2$ over all distinct pairs. For a specified pair this is $k|x-(a+b)/2|^2+k|a-b|^2/4$ after the prefactor. The least squared separation is one for 24 of the 66 pairs. Hence the global minimum $k/4$ occurs precisely at the 24 edge midpoints. All lie in the hull with radius $\sqrt3/2$. Occupancy of every well requires distinct sites. The local two-neighbor law replaces the positional energy in this example. It is not a derivation of that law from gravitational attraction. See edge_proof.md for a separate constrained mechanical example that can coexist with the imposed external degree-8 field.
