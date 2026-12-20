# What can be inferred from the separated radial equation?

## The two boundary statements

- V. Logvinovich, [Macroscopic String Branes and Topological Magnetic Monopoles](https://www.academia.edu/168186727/Macroscopic_String_Branes_and_Topological_Magnetic_Monopoles_in_the_Outer_Solar_System_The_IT3_Framework), June 1, 2026, §2 Eqs. (1)–(3), describes uniform pulsation $R(t)=R_0[1+\epsilon\cos(\omega_b t)]$, with $T_b=(24.545\ {\rm days})\times1836.15267\simeq123.390465$ Julian years. Section 3 states a proportional torsion force and refers to Casimir pressure. There is no pressure-versus-displacement derivative there. Even for a single uncoupled oscillator the measured quantity would be $K_0/M_0=\omega_b^2$. The cited period is an input to this calculation.
- [The IT³ Unified Framework](https://www.academia.edu/168423616/The_IT_3_Unified_Framework_Topological_Quantum_Vacuum_Mass_Gap_and), §11 Eqs. (36)–(37), links the frequency ratio to an effective mass ratio. Even granting both ratios, a common positive rescaling of all those modal masses and stiffnesses preserves them while changing the response to an imposed force. Neither ratio specifies the separate masses of nonspherical modes.
- [Integration of the IT3 Framework with Einstein's Field Equations](https://www.academia.edu/168186888/Integration_of_the_IT3_Framework_with_Einsteins_Field_Equations_Modified_Gravity_via_a_Topological_Vacuum_Lattice), early version, §5 Eqs. (19)–(21), treats the wave boundary as rigid, with a zero of the spherical Bessel function. At a fixed zero trace the temporal phase statement alone gives no traction law. For a moving zero surface, $\delta h(R_0)=-\delta R\,\partial_r h_0(R_0)$ at first order. This still vanishes for an unexcited wave background. A prescribed nonzero background derivative would require its own specification.

If the area ratio holds instantaneously for two spherical boundaries, the inner radius must undergo the same fractional pulsation. A uniformly distributed Newtonian shell produces $\Phi(x,t)=-GM/R(t)$ at every interior point. The spatial derivative and mixed derivative with respect to the radius vanish at all times, regardless of the oscillation amplitude as long as the sites remain inside. The integral of $n^\mathsf T Qn$ over the unit sphere is proportional to $\operatorname{tr}Q=0$. An isotropic mode cannot be driven by that linear contraction alone in an isotropic background. This argument does not cover spatially structured fields, nonlinear anisotropic backgrounds or a new matter coupling.

## Conditional radial response for nonzero trace

A useful diagnostic changes the homogeneous boundary value to a forced one. Use dimensionless $\rho=r/R$ and $\tau=ct/R$, and $s$ as the Laplace growth rate in $\tau$. Write $L=\Lambda_1$ and $z^2=L^2+s^2$. The regular interior solution of the scalar radial equation at unit boundary value is

$$
f_l(\rho;s)=i_l(z\rho)/i_l(z),\qquad
D_l(s)=\partial_\rho f_l(1;s)=l+z\,i_{l+1}(z)/i_l(z),
$$

where $i_l$ denotes a modified spherical Bessel function. This expression is used away from the poles. It relates a specified trace to its normal derivative. It does not determine which trace a material displacement generates.

Let $d_l=D_l(0)$. Differentiating the radial equation with respect to $s^2$, multiplying by the original solution and subtracting the undifferentiated equation times the differentiated solution gives a total radial derivative. Its origin term is zero by regularity, and $\partial_{s^2}f_l(1;s)=0$. Thus

$$
a_l=\left.\partial_{s^2}D_l\right|_0
=\int_0^1 \rho^2 f_l(\rho;0)^2\,d\rho
=\frac{L^2+l(l+1)-d_l(d_l+1)}{2L^2}>0 .
$$

The last equality follows from the radial equation for the logarithmic derivative. The values from impedance.py are

| degree | $d_l$ | $a_l$ |
|---|---:|---:|
| 2 | 9.42055877450 | 0.04780708678 |
| 4 | 10.13458713799 | 0.04448579356 |
| 6 | 11.15753131299 | 0.04054320007 |

For a positive scalar bulk action $\Gamma\int[(\partial_\tau h)^2-|\nabla h|^2-L^2 h^2]\,d^3x\,d\tau/2$ and an assumed trace map $h_l(1)=\zeta_l b_l$, the boundary variation contributes $-\Gamma\zeta_l^2 D_l(s)b_l$. An independently posited oscillator at the wall would give

$$
[M_l s^2+K_l+\Gamma\zeta_l^2 D_l(s)] b_l=F_l .
$$

The induced inertial and stiffness contributions are $\Gamma\zeta_l^2 a_l$ and $\Gamma\zeta_l^2 d_l$. The surface transfer coefficients, bare constants and forcing from the sites or anisotropy remain free. Only the radial part has been deduced here. This scalar calculation is neither a tensor traction derivation nor a prediction of surface mass.

If one *also* identifies $b_l$ with the active surface redistribution from the preceding test, sets $K_2=K_4=0$ and takes equal trace transfer, $\chi_4/\chi_2=d_2/d_4=0.9295453921$, slightly above the previous $12/13$ criterion. Adding just $K_4/(\Gamma\zeta^2)>0.07101820105$ would reverse the verdict. At the slow frequency $\omega_b R/c=0.000338895585$, evaluating $D_2(i\omega_b R/c)/D_4(i\omega_b R/c)$ gives $0.9295453920$. This last evaluation estimates frequency sensitivity only. The uniform oscillation does not drive these tensor modes by itself.

impedance.py checks both the derivative and integral independently. Additional rows are diagnostic scalar continuations, particularly degree zero, which should not be interpreted as a propagating TT mode. The illustrative degree-zero mass bound in the last three lines of the output assumes a scalar continuation with a free pole at the slow clock and nonnegative bare stiffness. It is not a measurement of the actual membrane mass.

## The source from the field equation

The early field paper's Eqs. (4) and (18) contain the metric source $T_{\rm top}=\rho_{\rm vac}g+P_{\rm TT}\Box_g Q$ and the factor $-16\pi G/c^4$. One must distinguish this **bulk** source from a mechanical traction on the surface. In particular a static, spatially constant $Q$ in a flat Cartesian background has $\Box Q=0$. A varying field can source waves.

In the separated scalar reduction write the dimensionless radial equation as
$$
{\cal L}_l h=\rho^{-2}(\rho^2h')'-[l(l+1)/\rho^2+z^2]h=J_l .
$$
Here $J_l$ is the right hand side after projecting and rescaling the field equation, with the sign convention fixed by this equality. With trace $h(1)=b_h$ the Green identity for regular solutions is
$$
h'(1)=D_l b_h+\int_0^1 \rho^2 f_l(\rho)J_l(\rho)\,d\rho .
$$
It follows by integrating $f_l{\cal L}_lh-h{\cal L}_lf_l$ with weight $\rho^2$. Zero trace therefore permits a nonzero derivative under forcing. It does not turn this derivative into a force on a physical interface. For a unit test source $J_l=\rho^l$, $h=(f_l-\rho^l)/z^2$ at zero trace, and the integral is $(D_l-l)/z^2$. The check in impedance.py gives 0.07281362, 0.06019513 and 0.05060785 at degrees 2, 4 and 6 at zero frequency.

To turn this kernel into a mechanical feedback law one needs the radial profile and evolution of $\delta Q$, the boundary transfer from matter to $h$, the exterior stress or matching rule and the wall action. Projecting a tensor source into regular scalar harmonics does not fix any of them. A homogeneous Dirichlet condition and prescribed oscillating radius cannot independently be assigned as simultaneous conditions on the same unmodified field. We treat them as two distinct limits. See [DLMF 10.47](https://dlmf.nist.gov/10.47) and [10.51](https://dlmf.nist.gov/10.51) for the spherical functions.

The author's [master calculation, lines 2246–2249](https://github.com/Dr-Logvinovich/IT3-Solar-System-Quantum-Architecture/blob/main/it3_master_v23.0.py#L2246-L2249) classifies the boundary area scaling with defect count as a postulate. That relation alone provides no surface mass density, derivative of traction with respect to strain, or rule for mixing with $Q$.

Even if one identifies a wall as a layer of material of total mass $M_s$ with uniform mass per solid angle and normal displacement $R u(n)$, its inertia for a fractional displacement harmonic is $M_s R^2$ with our angular normalization. Expanding the Newtonian kernel to first order in $u$ gives an equivalent active surface-mass coefficient $b_l=-(l+1)M_s u_l$. Thus the inertia expressed in the $b_l$ coordinate would be $R^2/[(l+1)^2 M_s]$. The unknown mass and the mapping of displacement to effective gravitational source are real inputs. The illustrative numerical controls in METHODS.md use the active mass coordinate directly, without identifying it with a uniform material layer.
