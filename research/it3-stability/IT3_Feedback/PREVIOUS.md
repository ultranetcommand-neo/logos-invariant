> Background reproduced from the previous calculation. The earlier static tests use their own response functions. The current dynamic tests and data are described in METHODS.md. References to other programs in this background note refer to the earlier archive.

# What the vacuum invariants determine

## Sources and scales

This analysis uses the July source texts examined in the preceding studies, with the same versions and reference geometry.

- V. Logvinovich, [Integration of the IT3 Framework with Einstein’s Field Equations](https://zenodo.org/records/21625774), July 2026, v5, §1, Remark 1, Eqs. (4)–(6), §§3–5. [TeX](https://zenodo.org/records/21625774/files/enstein_v7.tex.tex?download=1), MD5 ae69e8797f4fe2c0afff4b579382fd76.
- V. Logvinovich, [The Micro–Macro Bridge](https://zenodo.org/records/21627201), July 27, 2026, v3, §§II–V and VII. [TeX](https://zenodo.org/records/21627201/files/Alen_v5.tex?download=1), MD5 649a41a9b41a6e710a8a901e894d9576.
- [JPL scales](https://ssd.jpl.nasa.gov/astro_par.html) and [NIST DLMF 18.12.11](https://dlmf.nist.gov/18.12.E11) and [14.30.9](https://dlmf.nist.gov/14.30.E9) for the gravitational kernel.

The dimensionless numbers are $\Lambda_1=\sqrt3(3+2\sqrt2)$, $\Lambda_3=\sqrt3\,\varphi^2$ with $\varphi$ the golden ratio, and $N_{\rm twist}=103$. They enter the cited theory through scales, spectral relations and a radial modulation. None specifies the functional dependence of anisotropy energy on strain or curvature. The field paper gives a symbolic $S_{\rm top}[Q,g]$ and a projected metric variation $\rho_{\rm vac}g+P_{\rm TT}\Box_g Q$. It limits the projection to first order or the boundary regime and identifies the anisotropy entries, node mass and harmonic amplitudes as inputs. The clock is a phase constraint. It cannot be identified with a matter speed by assumption. We do not require the impossible rigid spin at the previous boundary clock.

Use $G=M_p=R_p=1$, outer radius $R=\sqrt{3/2}$ and secondary radius $r_s=\sqrt3/2$. The point sets are signed permutations of $(2,2,0)/\sqrt8$ and $(2,1,1)/\sqrt8$. Secondary mass is $\mu$ and fixed central mass is $s$. Numerical controls retain $\mu=0.1$. The Sun control has $s=GM_\odot/(31.6 GM_\oplus)$. Accelerations are in $GM_p/R_p^2$. This treats sites as mobile point sources, a separate physical assumption from the interpretation as extrema of a field.

## 1. The inverse action problem

In a local linear TT sector one can represent the indicated mixing by $\tfrac12\int h^{\mu\nu}(P_{\rm TT}\Box q)_{\mu\nu}\,d^4x$ using variation with respect to the covariant metric and a fixed background operator. This only reconstructs a bilinear term. The nonlinear changes in $P_{\rm TT}$, wave operator and $Q$ are not determined by this expression. A spectral invariant is not a substitute for those variations.

**Bulk ambiguity.** Take a reference configuration with $I_0=Q_{0\,\mu\nu}Q_0^{\mu\nu}\ne0$ constant. Write $X=Q_{\mu\nu}Q^{\mu\nu}/I_0-1$. The following addition is allowed by the reference symmetries if norm fluctuations are permitted.

$$
\Delta S=-V_*\int\sqrt{-g}\,(\lambda X^3+\beta X^4)\,d^4x,\qquad \beta>0.
$$

At $X=0$ the term, first variation and second variation all vanish. Both signs of $\lambda$ therefore give the same unperturbed fields and linearized equations. With the covariant components of $Q$ independent in metric variation and $F=\lambda X^3+\beta X^4$, the added stress is

$$
\Delta T_{\mu\nu}=V_*\left[-F g_{\mu\nu}+4 F' Q_{\mu\alpha}Q_\nu{}^\alpha/I_0\right].
$$

For a spatial reference proportional to diag$(2,-1,-1)$ and $X=\epsilon X_1+\cdots$, the coefficient of $\epsilon^2$ in the **direct** mean stress is $\lambda V_*\langle X_1^2\rangle\,{\rm diag}(0,8,2,2)$ in a local orthonormal frame. Its normal stress contains $4\lambda V_*\langle X_1^2\rangle(1+P_2)$. Changing the sign changes the quadrupole. This is a constitutive ambiguity. A self-consistent solution would also include the induced changes of the other fields. If the norm were exactly constrained this particular term would vanish, so the example makes the norm assumption explicit.

**Wall ambiguity.** For a static round wall in flat space, let $Y=R K-2$ with $K$ its outward trace of extrinsic curvature. An alternative addition is $-\sigma_*\int_\Sigma\sqrt{-\gamma}[\lambda X^2Y+\beta(X^2+Y^2)^2]$. Its first two variations vanish at $X=Y=0$. For a normal displacement $f$, $\delta Y=-(\Delta_\Omega+2)f/R$. On a test perturbation $X_1=A P_2(\cos\theta)\cos(\nu t)$, integration by parts gives the direct quadratic normal traction in units of $\sigma_*/R$:

$$
\lambda A^2\left(\frac15-\frac47P_2-\frac{162}{35}P_4\right).
$$

Here the wall is allowed to fluctuate and $X$ is held fixed in the shape derivative. Its traction is not itself a gravitational acceleration at an interior site. These two counterexamples demonstrate why even the sign is missing. They do not assert the existence of a nonzero exactly locked homogeneous wave.

## 2. A reciprocal surface response that can push outward

Consider a fixed round surface with a mean-zero active mass redistribution $b(n)$ in primary-mass units per normalized angular measure. A sufficiently large uniform component can be added without affecting the interior field. The test specifies a weak-field constitutive model and omits independent bulk forces and dynamical surface inertia. It is deliberately different from the shape-variation example in §1.

For a unit vector $n$ on the wall, let $f(n)=\sum_i m_i/|Rn-x_i|$, $\langle\cdot\rangle=\int d\Omega/(4\pi)$. Use the signed printed tensor after removing its rounding trace. With principal axis $a=e_x$,

$$
Q_0=3.5764(aa^\top-I/3),\qquad n^\top Q_0 n=qP_2(a\cdot n),\quad q=2.38426666\ldots .
$$

Use a possible oscillation $\delta Q=\epsilon Q_0\cos\nu t$ as a unit response probe. Write $y=n^\top\delta Qn$. The energy and the corresponding auxiliary-field term in the action are

$$
E_b=\tfrac12\langle b\,\mathcal K b\rangle-\langle b(f+\lambda\overline{y^2})\rangle,\qquad S_b=-\int E_b\,dt.
$$

The interaction of the sites and $b$ appears once. The same term generates the force on the sites and the response to the sites. The coupling $b y^2$ is cubic in the fluctuating fields. The amplitude $\epsilon$, signed coupling $\lambda$ and positive stiffness operator $\mathcal K$ are not given by the invariants. This is a test of the leading response. Higher-order terms may be needed to model large displacements.

Minimize on the mean-zero subspace. With $\chi_l=1/\mathcal K_l$ and $g=\lambda\epsilon^2$,

$$
b_l=\chi_l\left[f_l+gq^2\left(\frac{\delta_{l2}}7P_2+\frac{9\delta_{l4}}{35}P_4\right)\right]\quad (l\ge1).
$$

A wall coefficient $b_l(n)$ produces the regular interior potential $-(r/R)^l b_l(n)/[(2l+1)R]$. The induced quadrupole for $g>0$ attracts toward the poles. Its acceleration along the wall axis is outward from the equatorial plane. The opposite sign gives the opposite response. The actual wave power is unknown. The output is a derivative per unit $g$, not a measurement.

Define $D=-\sum (a\cdot x_i)(a\cdot a_i)$ on each orbit, where $a_i$ is acceleration. In the unit, degree-independent susceptibility control, direct gravity gives $D_P=23.14648,\ D_S=33.74805$. The induced passive response to the point fields gives $-0.67646,+0.01952$. The derivative of the additional anisotropy response gives $-0.47152,-0.79570$. Negative values help counter axial pull. In this example even canceling just the two axial sums would require different $g$ values. The stronger obstruction below needs no normalization.

shell.py also evaluates $\chi_l=(1+L/6)^{-1}$ and $(1+(L/6)^2)^{-1}$, $L=l(l+1)$, representing illustrative gradient and bending costs. They normalize the angular scale by $L_2=6$. They are controls, not values inferred from the papers. We tested degrees 80 and 100 and checked the first law against direct surface integration with a 200 by 400 rule.

### Axial sign resolved by site

For the principal axis $a=e_x$ in the printed coordinate system, the driven term alone is particularly simple. The gradient along $x$ of $r^2 P_2(x/r)$ is $2x$. The corresponding derivative of $r^4P_4(x/r)$ is $x(10x^2-6r^2)$. Thus

$$
a_x^{(Q)}=\frac{g q^2 x}{35R^5}\left[3\chi_2+(10x^2-6r^2)\chi_4\right].
$$

For $g>0$, $\chi_2>0$ and $\chi_4\ge0$, the 8 off-plane primaries have bracket $3\chi_2-\chi_4$. Eight secondaries have $3\chi_2+\chi_4/2$. The other 16 have $3\chi_2-13\chi_4/4$. The remaining four primaries are in the plane $x=0$. Hence an outward contribution at every off-plane site is equivalent to $\chi_4/\chi_2<12/13$. Equality leaves 16 of those sites with zero axial contribution. For the flat, gradient and bending laws the ratios are $1,6/13,18/109$, respectively. This is a directional test on the driven contribution, with no adjustment to the unknown overall scale. The full force includes gravity and the wall's response to the sites. See axial.csv.

## 3. An obstruction for any response strength

Use outward unit secondary directions $n_i$ and a tangent $U_i$ generated by the same signed permutations as $n=(2,1,1)/\sqrt6$ and $U=(-1,1,1)/\sqrt3$. The common cubic background acceleration on this orbit is radial plus $B U_i$. For the point field,

$$
B=0.393411589802801+3.95381109076116\,\mu>0.
$$

A central mass gives no tangential term. Equal central bonds to the two endpoints cancel at a midpoint. The earlier responsive layer gives $B=0.80333902$ at the benchmark mass ratio.

Any uniaxial scalar potential built only from the isotropic metric, the single tensor $Q_0$ and a radial direction is axisymmetric. For example $Q_0^2=(3.5764/3)Q_0+2(3.5764)^2I/9$. Its conservative force is in the span of $a$ and $n_i$, even for complicated radial profiles. This assumes an equivariant branch without spontaneous symmetry breaking. Define $V_i=n_i\times U_i$ and $w_i=(a\cdot V_i)(a\times n_i)$. Exact signed-orbit sums in uniaxial.py give

$$
\langle w_i\cdot U_i\rangle_i=1/3,\quad
\langle |w_i|^2\rangle_i=1/4+\sum_j a_j^4/36\le5/18,\quad
\langle V_i\otimes n_i\otimes n_i\rangle_i=0 .
$$

The weighted average kills every force in that meridional plane. The final identity kills every linear field on the orbit, including centrifugal acceleration about any other axis and an independent linear tide. Cauchy–Schwarz therefore gives the following bound on the 24-site RMS acceleration residual:

$$
{\rm RMS}_{S}\ \ge\ \sqrt{2/5}\,|B|.
$$

For gravity at $\mu=0.1$ this is 0.49887631 in the selected units. The previous responsive layer gives 0.50807621. These are acceleration bounds, not percentages. They do not rule out a non-axisymmetric mixed interaction.

### Passive response cannot erase B in the model of §2

The gravitationally induced wall field adds a cubic contribution to $B$. For a source at direction $n_j$ and radius $r_j$, its term per unit source mass and unit susceptibility at even degree $l$ is

$$
b_{lj}=\frac{(r_s r_j/R^2)^l}{(2l+1)R^2 r_s}
      (U\cdot n_j)P_l'(n\cdot n_j).
$$

For each source orbit separately, passive.py evaluates $\sqrt6\sum_j b_{lj}$ as a rational number. The degree-2 term vanishes. Every partial sum starting at 4 through 24 is strictly positive. For the remaining degrees the angular derivative of $P_l$ has magnitude at most $\sqrt{l(l+1)/2}\le l$, by the addition theorem and Cauchy–Schwarz on normalized spherical harmonics. Thus the scaled absolute tail is bounded by $N_j y^{13}/(1-y)$ with $y=1/3$ or $1/4$ for the two source groups. This is smaller than either corresponding partial sum through 24. All later partial sums stay positive. Summation by parts gives a nonnegative induced contribution for every nonnegative nonincreasing sequence $\chi_4,\chi_6,\ldots$. This proves the residual bound throughout that family. A preferential enhancement of a higher degree or a nonlocal anisotropic susceptibility would require its own test.
