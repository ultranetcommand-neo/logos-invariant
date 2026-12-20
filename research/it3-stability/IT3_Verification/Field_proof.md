# When the harmonic coefficients come from masses

## The exact force test

Use integer source vectors $w$ in the signed permutation orbit of $(1,1,0)$ or $(2,1,1)$. Write $d=|w|$ and place each source at $Rw/d$ with mass $m$. Both $R$ and $m$ may be chosen independently for each orbit. Set $G=1$. The angular potential at observation radius $r$ is the sum of $-m/|rn-Rw/d|$.

Take $M=(2,1,1)/\sqrt6$, $U=(-1,1,1)/\sqrt3$, $k=(2,1,1)\cdot w$ and $b=(-1,1,1)\cdot w$. Let

$$
f(k)=\left(r^2+R^2-\frac{2rRk}{\sqrt6d}\right)^{-3/2},\qquad H(k)=f(k)-f(-k).
$$

The unit-speed derivative along $U$ at $M$ for one orbit is $-mrR/(\sqrt3d)$ times $\sum_w b f(k)$. Grouping opposite values of $k$ gives the following sums.

| Orbit | Sum |
|---|---|
| 110 | $2[H(2)-2H(1)]$ |
| 211 | $4[H(5)-H(4)-H(2)+H(1)]$ |

Both sums are positive. Indeed $H(0)=0$ and $H''(k)=f''(k)-f''(-k)>0$ for positive arguments in range. Each unit increment of $H$ strictly exceeds the preceding increment. Thus both contributions to the slope have the **same strictly negative sign** for all positive radii and masses wherever the potential is smooth at $M$. A secondary source coinciding with the evaluation point makes the potential singular. Central terms have zero angular slope.

The entire positive two-orbit point field therefore fails the midpoint stationarity test. This holds even when the source radii vary freely. It says nothing about additional fields or other kernels.

## A constructive correction on one observation sphere

Let $V$ be the full point potential at $r=3/4$ for source radii $1$ and $\sigma=\sqrt3/2$ and per-site masses $1$ and $1/10$. For $P_\ell$ the Legendre polynomial, put

$$
Z_\ell(n)=\sum_{i=1}^3 P_\ell(n_i),\qquad
\lambda_\ell=-\frac{D_U V(M)}{D_U Z_\ell(M)},\qquad W=V+\lambda_\ell Z_\ell .
$$

Use the derivative ratio at full precision. Rounded values serve only for display. The extra term adjusts a coefficient already present in $V$ and introduces one free amplitude. Reflection across $y=z$ kills the other derivative.

For $\ell=8$ we obtain $\lambda_8\approx0.14852033991345$. The six square and eight triangular peaks have curvatures $-15.209$ and $-10.889$. The twelve primary wells have curvatures $(38.173,37.083)$ and the 24 midpoint wells have $(47.611,29.164)$. The primary wells are deeper. The only other critical points form a single orbit of 48 saddles.

The spherical RMS amplitudes of degrees 4, 6 and 12 are respectively 0.340875, 0.281405 and 0.062588. Every other nonconstant degree has lower amplitude. The adjusted degree-8 amplitude is only 0.021064. These are strict inequalities in the specified RMS convention. Angular frequency ordering is a different condition. In this example one secondary curvature exceeds both primary curvatures.

A separate adjustment of degree 4 alone or degree 6 alone also restores this census in the full field. Those two examples make degree 6 stronger than degree 4. None of these calculations removes the obstruction for a field *truncated* to degrees 4, 6 and 12.

One possible source for the extra term is a shell at $R_0>r$ with mass per unit solid angle

$$
C-\frac{17\lambda_8 R_0}{4\pi}\left(\frac{R_0}{r}\right)^8 Z_8(s).
$$

Since $|Z_8|\le3$, a sufficiently large $C$ makes the density positive. The [spherical harmonic addition theorem](https://dlmf.nist.gov/14.30.E9) gives exactly the required angular potential plus a constant at $r$. This construction introduces an additional source.

## Independent interval check

Compile and run without fast-math on IEEE binary64 hardware with nearest rounding and correctly rounded square root.

~~~sh
g++ -O3 -std=c++17 -ffp-contract=off -fno-fast-math field.cpp -o field
./field
~~~

The code uses outward rounding. It covers the symmetry sector $n=(1,a,b)/\sqrt{1+a^2+b^2}$ with $0\le b\le a\le1$. In an ambient extension of $W$, set $g=(W_y-aW_x,W_z-bW_x)$. This vanishes exactly at angular critical points. Direct interval evaluation and a centered mean-value bound exclude empty boxes. On five disjoint boxes a fixed matrix $B$ gives strict contraction and strict inclusion for $x\mapsto x-Bg(x)$. Each holds one root. The four symmetry roots are fixed by symmetry and calibration. The remaining box lies wholly inside the sector. At a critical point the derivative of $g$ is similar to a positive scalar times the tangent Hessian, so its determinant and trace classify the critical point. A Legendre sum $\sum_j c_j P_\ell(n\cdot d_j)$ has mean square $\sum_{ij} c_i c_jP_\ell(d_i\cdot d_j)/(2\ell+1)$. Beyond degree 16 all odd degrees vanish and each even degree is bounded in RMS by

$$
\frac{12 r^\ell+(2.4/\sigma)(r/\sigma)^\ell}{\sqrt{2\ell+1}}\le 0.04534 .
$$

## Local angular frequencies and variable radius

For the round kinetic energy on the observation sphere the squared frequency ratio at a well equals its curvature ratio. The following sign-change argument proves irrationality of both ratios for the adjusted degree-8 example.

Work over $K=\mathbb Q(\sqrt3)$. At $M$, the primary and secondary squared distances multiplied by 16 are $25-4k\sqrt3$ and $21-2k\sqrt3$. Their square roots generate a multiquadratic extension containing the two curvatures and $\lambda_8$. The grouped slope formula removes the primary terms with $k=\pm3$ and both $k=0$ terms from the calibration coefficient.

The primary radicand $25-12\sqrt3$ has norm 193, a prime. Its prime ideal divides none of the other radicands. The conjugate radicand has sum 50 with it, and the remaining norms are prime to 193. Its square class is therefore independent of all the others. An automorphism can flip that square root alone. The two sources in this group contribute positive curvature along $U$ and negative curvature along $(0,1,-1)/\sqrt2$. This follows by inserting $M\cdot y=\sqrt3/2$ and squared tangent projections $0$ and $1/4$ into the single-source formula $mr(n\cdot y)/d_*^3-3mr^2(h\cdot y)^2/d_*^5$ with $d_*=|rn-y|$. A rational total curvature ratio would equal the ratio of this group alone by subtraction of its conjugate. The total ratio is positive, whereas the group ratio is negative.

At the primary $P=(1,1,0)/\sqrt2$, the radicands are $25-12j$ and $21-6j$, with $j=w_1+w_2$. The only odd valuation over 7 comes from the secondary $j=0$ radicand 21. The primary value 49 is a square. The calibration coefficient has no contributing radicand divisible by a prime above 7. Flipping $\sqrt{21}$ isolates four sources with zero radial projection and squared tangent projections $1/4$ along $(1,-1,0)/\sqrt2$ and $1/2$ along $(0,0,1)$. A rational total ratio would be $1/2$, whereas the interval calculation gives a ratio above one. Both frequency ratios are consequently algebraic irrational and Diophantine. This addresses local angular nonresonance only.

Vary $\sigma$ through $\sqrt3/2$ while recalibrating $\lambda_8(\sigma)$ by the same derivative ratio. Smooth dependence, the implicit function theorem and compactness preserve all critical points and strict amplitude order on an open interval. The midpoint directions remain fixed. On the smaller-radius side the secondary points lie inside the primary hull. On the larger-radius side they lie outside. Almost every radius in this interval retains both Diophantine frequency ratios. Each ratio is analytic and either constant at the verified value or locally invertible off a discrete set, so the exceptional null set of non-Diophantine ratios pulls back to a null set. The family assumes a freely adjustable external field and fixed-radius motion. A dynamical selection rule for that field or for the shell remains a separate question.
