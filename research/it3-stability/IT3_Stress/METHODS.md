# Quadratic wave stress and the force needed at 36 sites

## 1. What the field equations supply

We use the two July source texts from the preceding investigation, with the same versions and length ratios.

- V. Logvinovich, [Integration of the IT3 Framework with Einstein’s Field Equations](https://zenodo.org/records/21625774), July 2026, v5. See §1, Remark 1 and Eqs. (4)–(6), the potential in §4 and the wave equation and boundary data in §5. [TeX](https://zenodo.org/records/21625774/files/enstein_v7.tex.tex?download=1), MD5 ae69e8797f4fe2c0afff4b579382fd76.
- V. Logvinovich, [The Micro–Macro Bridge](https://zenodo.org/records/21627201), July 27, 2026, v3, §§II–V and VII. [TeX](https://zenodo.org/records/21627201/files/Alen_v5.tex?download=1), MD5 649a41a9b41a6e710a8a901e894d9576.
- [JPL scales](https://ssd.jpl.nasa.gov/astro_par.html) are used for SI conversions in scales.py. The force sign and modal tests use dimensionless coordinates.

Write $g=g_0+\epsilon h+\epsilon^2 k+\cdots$ and $Q=Q_0+\epsilon q+\epsilon^2 b+\cdots$. Superscript $[2]$ denotes the quadratic coefficient in the first-order fields only, including the Taylor factor. The mean of a periodic quantity is over a complete clock period. With $\kappa=8\pi G/c^4$ the expansion of $G_{\mu\nu}+\Lambda_{\rm cos}g_{\mu\nu}=\kappa T_{\mu\nu}$ gives

$$
\mathcal L(\langle k\rangle,\langle b\rangle,\ldots)
=\kappa\langle T_{\rm matter}^{[2]}+T_{\rm top}^{[2]}\rangle
-\langle G^{[2]}[h,h]\rangle .
$$

All terms linear in the second-order fields are on the left. The cosmological constant term is linear in the metric. For the paper's $T_{\rm top}=\rho_{\rm vac}g+P_{\rm TT}\Box_g Q$, put $P=P_0+\epsilon P_1+\epsilon^2P_2+\cdots$, $D=\Box_g=D_0+\epsilon D_1+\epsilon^2D_2+\cdots$. With fixed vacuum density the required bilinear terms include

$$
P_0D_1q+P_1D_0q+(P_0D_2+P_1D_1+P_2D_0)Q_0 .
$$

The paper limits the projector to first order or the asymptotic boundary regime. The nonlinear bulk projection, dynamics of $q$, matter and wall response, and normalization of the waves are unspecified. The linear homogeneous equation also permits a rescaling of any solution. Its eigenfrequency cannot fix its power. Thus the full averaged source and its action on sites cannot be deduced from the given invariants.

**Why a nonzero wave requires a separate test.** Let $R=R_{\rm out}$, $L=\sqrt3(3+2\sqrt2)$ and $\Omega_L=cL/R$. The homogeneous regular radial branch has $k_nR=L\sqrt{n^2-1}$ and is required to vanish at the outer wall. For $n\ge2$ this argument is nonzero algebraic. The spherical Bessel recurrence gives $j_l(x)=A\sin x+B\cos x$ with algebraic $A,B$ not both zero at such $x$. The determinant of the initial coefficient pair is $-1/x^2$ and the recurrence preserves it. A zero would make $e^{2ix}=(A-iB)/(A+iB)$ algebraic, contradicting Hermite–Lindemann. See [NIST 10.49](https://dlmf.nist.gov/10.49), [10.51](https://dlmf.nist.gov/10.51) and [Lindemann theorem](https://encyclopediaofmath.org/wiki/Lindemann_theorem). Thus the stated exact homogeneous modes contribute no stress. This does not set a driven solution to zero.

## 2. The computed part of the mean stress

We deliberately lift the zero boundary value of the oscillatory field for the main numerical test. We retain the prescribed clock and massive dispersion. Consider flat-background, spatial transverse-traceless (TT) first-order fields with $h_{0\mu}=0$, signature $(-,+,+,+)$, $x^0=ct/R$ and spatial coordinates in units of $R$. This is a well-defined test of the quadratic Einstein term alone. It is not a solution of the missing matter and boundary equations. We neglect curvature of the mean background when generating the waves. We use a stationary weak mean potential for the slow mechanical response. Effects such as velocity-dependent forces, trajectory averaging, motion of the wall, or a prescribed additional stationary tide would require separate terms.

Let $g_{ij}=\gamma_{ij}=\delta_{ij}+\epsilon h_{ij}$ at first order. The exact geometric identity in synchronous coordinates is

$$
R_{00}=-\tfrac12 {\rm tr}(\gamma^{-1}\ddot\gamma)
+\tfrac14 {\rm tr}(\gamma^{-1}\dot\gamma\gamma^{-1}\dot\gamma).
$$

A dot differentiates with respect to $ct/R$. Periodicity gives $\langle h:\ddot h\rangle=-\langle\dot h:\dot h\rangle$. For $h={\rm Re}\sum_{n} H_n(x)e^{-inLx^0}$,

$$
-\langle R_{00}^{[2]}\rangle
=\tfrac14\langle\dot h:\dot h\rangle
=\tfrac18\sum_n (nL)^2 H_n:H_n^* .
$$

The same-frequency terms are combined coherently before squaring. Different integer frequencies have vanishing time-averaged cross terms. This formula requires no short-wavelength averaging. It is the geometric contribution to the trace-reversed equation in this gauge. The complete gravitational-wave stress in a modified theory cannot be replaced by a local Isaacson energy density without further conditions. See [Stein and Yunes, §§II–III](https://arxiv.org/abs/1012.3144). For example the $n=2$ spatial wavelength is about $0.359R$.

**All ten components.** tensor.py directly differentiates the plane-wave integral twice. It forms $\Gamma_1$ from first derivatives of $h$ with the background metric, $\Gamma_2{}^a{}_{bc}=-h^a{}_d\Gamma_1{}^d{}_{bc}$ and then

$$
R_{bc}^{[2]}=\partial_a\Gamma_2{}^a{}_{bc}-\partial_c\Gamma_2{}^a{}_{ba}
+\Gamma_1{}^a{}_{ae}\Gamma_1{}^e{}_{bc}
-\Gamma_1{}^a{}_{ce}\Gamma_1{}^e{}_{ba}.
$$

Subtract $\eta_{bc}(\eta:R^{[2]}-h:R^{[1]})/2+h_{bc}(\eta:R^{[1]})/2$ to form $G_{bc}^{[2]}$. In stress.csv, t00 through t33 are $-\langle G_{bc}^{[2]}\rangle$ in units of $c^4\epsilon^2/(8\pi G R^2)$ for the corresponding effective source. This isolated term is gauge dependent and need not be conserved by itself. The massive linear dispersion gives $R_{ij}^{[1]}=-L^2 h_{ij}/2$ in the flat test, so a vacuum trace simplification would be incorrect. The last two columns independently compute $-\langle R_{00}^{[2]}\rangle$. The largest absolute difference was below $1.1\times10^{-15}$.

## 3. Constructing tensor waves

For each propagation direction $p$, use its unit tangent basis. The electric-parity beam is the trace-free angular Hessian of $Y_{jm}(p)$ as a Cartesian tensor tangent to the sphere. The magnetic beam rotates one tangent index by 90 degrees. Both are symmetric, traceless and transverse to $p$. Normalize to $\int A:A^*\,d\Omega_p/(4\pi)=1$. Then

$$
H_n(x)=\int A(p)\exp(iL\sqrt{n^2-1}\,p\cdot x)\,\frac{d\Omega_p}{4\pi}.
$$

These regular TT fields solve the flat spatial Helmholtz equation. A coefficient scales the strain linearly and the stress quadratically. We interpret the listed degrees 2, 4 and 6 as total angular momenta $j$ for this extension. A constant Cartesian polarization times a pure scalar orbital degree is generally not transverse. tensor_rank.py tests this by imposing transversality on a trace-free matrix of harmonic homogeneous polynomials in the wave vector. The pure-degree systems have full column rank 30, 75 and 140. This test concerns only that restricted spatial TT reading.

True electric modes mix orbital orders $j-2,j,j+2$ and magnetic modes mix $j-1,j+1$. This is also the structure of [Dai, Kamionkowski and Jeong, Eq. (74)](https://arxiv.org/pdf/1209.0761). We use the [plane-wave expansion, DLMF 10.60.7](https://dlmf.nist.gov/10.60.E7). Thus the scalar intensity of an isolated $j$ mode has angular degrees through $2j$. As a direction-space check, the normalized electric $j=m=2$ beam intensity is $1+(10/7)P_2+(1/14)P_4$. The sign of its $P_2$ term is opposite to that of scalar $|Y_{22}|^2$. We compute the **spatial** intensity from the integral, which has distinct radial profiles.

## 4. From the geometric source to acceleration

Set $g_{00}=-(1+2\Phi/c^2)$ for the stationary correction. Define $\phi=\Phi/(c^2\epsilon^2)$ per unit squared amplitude. In the test we use $\Delta_x\phi=-\langle R^{[2]}_{00}\rangle$ inside the unit ball. We assume no other active mean source, a decaying exterior solution, continuous potential and radial derivative, and no additional wall stress. These hypotheses define a particular response. They cannot be inferred from a driven wave at the wall. For intensity coefficients $I_l(x)$ multiplying Legendre polynomials about an axis,

$$
\phi_l(x)=-\frac{(nL)^2}{8(2l+1)}
\left[x^{-l-1}\int_0^x t^{l+2}I_l(t)\,dt+
x^l\int_x^1 t^{1-l}I_l(t)\,dt\right].
$$

Here $x$ is the dimensionless radius. In accelerations.csv the dimensionless vector is $-\nabla_x\phi$, with physical unit $c^2\epsilon^2/R$. The degree-2 target for material angular velocity $\omega$ is $\Phi_2=-\omega^2R^2x^2P_2/3$, the traceless part of the required centripetal potential. Define $A=-3\phi_2/x^2$ and $B=-3\phi_2'/(2x)$. A pure compensating tide requires $\epsilon^2 A=\epsilon^2 B=(\omega R/c)^2$ at both radii. These coefficients diagnose the angular and radial forces. They do not by themselves exclude compensation by other harmonics. At $j=m=n=2$ in electric parity, $A_P=0.052861$, $B_P=-0.036813$, $A_S=0.078858$ and $B_S=-0.030954$. The angle has the desired sign, while the radial derivative has the opposite sign. Equal incoherent power in every $m$ at fixed $j$ gives zero quadrupole by rotational invariance. The original clock need not be a material rotation rate. Indeed it gives superluminal material speeds at at least 34 sites for every axis under the previous weak-field test.

## 5. All-axis test including arbitrary coherent combinations

For rigid corotation about unit vector $u$, every required acceleration is perpendicular to $u$. A necessary scalar condition on **each** orbit of sites is

$$
D=-\sum_{i\in\mathrm{orbit}}(u\cdot x_i)(u\cdot a_i)=0.
$$

Positive $D$ measures a weighted inward tendency along the spin axis. It does not mean every site's force points inward or that the total vector force is nonzero. Neither the centrifugal acceleration nor the Coriolis acceleration of a stationary site contributes. For the previous six mechanical backgrounds, background.py evaluates the smallest eigenvalue of $-\mathrm{sym}\sum_i x_i a_i^\top$ on each orbit. All are positive. The input snapshot is the preceding IT3_Rotation/sites.csv, verified against its original SHA-256. It contains point gravity with secondary mass ratio 0.1, variants with the adiabatic scalar layer and optional unit links, and controls with a fixed Sun. Only signs are compared across units. For point attraction alone the combined mass-weighted sum is strictly positive at any positive masses since each pair contributes $Gm_im_j[u\cdot(x_i-x_j)]^2/|x_i-x_j|^3$. Within either orbit the wave result below has the same sign, so weighting each orbit by its common positive mass preserves the conclusion.

At one frequency there are 27 real angular basis elements per parity, from $5+9+13$. The coefficients $b$ can be complex. We calculate the real symmetric matrix $M$ of size 81 such that $D_{\rm wave}=(u\otimes b)^\dagger M(u\otimes b)$ in units of $c^2$. The amplitude is absorbed into $b$. Since $D$ is computed separately on each inversion-symmetric orbit, the odd spatial part of the intensity, including all electric–magnetic cross terms, cancels. Different integer frequencies add after time averaging. Within each parity all interference among different angular orders at a given frequency is retained. A positive lower eigenvalue for the whole 81-dimensional space suffices even though the physical vector is separable. This avoids a parameter search.

For reproducibility, let $p$ now be a spatial source direction, $d$ a unit site direction, $z=d\cdot p$, $x$ its radius. The addition theorem replaces the Legendre coefficients in §4 with an angular average against $P_l(z)$. For each degree $l$ the matrix-valued angular derivative weights for interior and exterior sources are respectively

$$
(l+1)P_l(z)dd^\top-P_l'(z)\,\mathrm{sym}[d(p-zd)^\top],
\qquad
-lP_l(z)dd^\top-P_l'(z)\,\mathrm{sym}[d(p-zd)^\top].
$$

Sum over the orbit. Contract these weights with every pair of tensor beam coefficients after expansion in the orbital basis. Their product has no angular degrees above 12, by addition of total angular momenta. The matrices include all even degrees through 12. Multiplying the two radial moments by $(nL)^2/8$ gives the full response. The standard calculation uses 16 Gaussian latitudes and 32 equal azimuths, repeated at 19 and 38. The highest polynomial degree in the angular integrands is at most 28. The radial calculation uses 32 and 40 Gaussian points per interval between sorted endpoints after the change of variable below. The largest absolute matrix change was below $5\times10^{-15}$. Direct integration of unexpanded waves in crosscheck.py tests six orbit sums for independent complex mixtures with different axes. Centered finite differences of the total potential under $x\mapsto x+\delta u(u\cdot x)$ agreed to $2.6\times10^{-11}$.

| Orbital group | Parity | Minimum over $n=2,\ldots,1000$ | Where | Conservative high-order estimate |
|---|---|---:|---:|---:|
| Primary | Electric | 0.120102 | 18 | 0.109567 |
| Primary | Magnetic | 0.119074 | 11 | 0.109699 |
| Secondary | Electric | 0.230708 | 2 | 0.227495 |
| Secondary | Magnetic | 0.236040 | 3 | 0.227781 |

Thus the geometric contribution in this particular response model increases $D$ for every nonzero superposition in the scanned range. Adding it to any of the six fixed backgrounds fails a necessary condition for equilibrium. This conclusion needs no fitted normalization. A more general action can produce additional forces of either sign. A background that is independently outward along the axis, an additional wall source, or a time-dependent orbit is outside this exclusion.

### High-frequency remainder

The last column is a mathematical tail estimate evaluated in floating point, not a formal interval certificate. Write $K=xL\sqrt{n^2-1}$ and $f_a(z)=zj_a(z)$ for orbital order $a\le8$. After factoring out $n^2/[8(n^2-1)]$ the radial factors are

$$
K^{-l-1}\int_0^K z^l f_a f_b\,dz,\qquad
K^{l}\int_K^{K/x}z^{-l-1} f_a f_b\,dz .
$$

The exterior $l=0$ angular weight vanishes. The finite [spherical Bessel expansions](https://dlmf.nist.gov/10.49) have coefficients $c_{am}=(a+m)!/[2^m m!(a-m)!]$. For same-parity orders the product has constant leading term $(-1)^{(a-b)/2}/2$, a cosine of amplitude $1/2$, a sine coefficient bounded by $d_1/(2z)$ and remainder at most $C/z^2$ for $z\ge Z=64$. Here $d$ is the convolution of the two coefficient lists and $C=\sum_{m\ge2}d_m Z^{2-m}$. The limiting moments multiply the constant by $1/(l+1)$ and $(1-x^l)/l$ respectively. For the inner range through $Z$, Cauchy–Schwarz and the diagonal identity $\int_0^Z f_a^2 dz=Z^3[j_a^2-j_{a-1}j_{a+1}]/2$ at $Z$ give an absolute bound of 34, before subtracting the constant approximation.

Integrating oscillatory terms against monotone powers by parts and bounding the remainder absolutely gives the following errors. For the interior use

$$
(34+Z/2)(Z/K)^l/K + 1/(2K) +
\begin{cases}d_1/(2ZK)+C/(ZK),&l=0,\\
d_1/(2K^2)+C/[(l-1)K^2],&l\ge2.\end{cases}
$$

For the exterior use $1/(2K)+d_1/(2K^2)+C/[(l+2)K^2]$. axial.py sums these bounds times the angular block norms divided by eight at the conservative cutoff $n=1000$. For all larger $n$ the errors decrease. The common factor $n^2/(n^2-1)>1$ only improves a positive lower bound. See tail.csv for the limiting values and subtractions.

## 6. Independent geometry and scope checks

For the secondary orbit, let $S=(2,1,1)/\sqrt8$ and $U=(-1,1,1)/\sqrt3$, extended together by signed permutations. In primary-radius units $\sum_i U_i S_i^\top=0$. Therefore the average of $U_i\cdot a_i$ annihilates any monopole or pure scalar quadrupole, even if its orientation changes with radius. Its tangential force on the common radius is the tangential projection of one linear matrix. The same test kills centrifugal acceleration. The direct gravitational contribution in the earlier model is $0.39341159+3.95381109\mu>0$ for secondary mass ratio $\mu>0$. Two equal links cancel at each midpoint. Thus even a perfectly supplied quadrupole alone leaves a tangential force. The exact script also checks an azimuthal bound for axisymmetric fields and the exterior solid-harmonic control.

The span.py test grants independent signed coefficients to the $l=2,4$ force responses from a single total $j=2$ sector, plus arbitrary cubic background forces on the two orbits. Each parity has a single radial response per $l$ at fixed frequency because each $l$ occurs once in the tensor product of two degree-2 representations. The odd part cannot cancel an odd-in-position target force, since an odd potential gives even acceleration. At $n=2$ adding five traceless linear target fields raises rank 29 to 34. The smallest relative component outside the allowed force space is 0.5165. At two frequencies the relaxed signed span becomes sufficient to represent the target. These independent signed coefficients need not be realizable by a physical squared field. The positive axial test uses the actual quadratic products and a fixed, inward mechanical background. These are different tests.

The exact paper conditions, the conditional Einstein calculation and the geometry checks have different scopes. None determines the missing nonlinear functional. No stationary solution of the specified material model was obtained, so a perturbation spectrum about such a solution would be unjustified.
