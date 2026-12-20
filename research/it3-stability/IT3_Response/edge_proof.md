# Would the sources stay on the edges?

The previous angular calculation holds the sources fixed and tests a particle on the observation sphere of radius $r=3/4$. Here we release the 24 secondary sources, keeping the 12 primary vertices fixed. The force on a secondary omits its self-field. We test static equilibrium without centrifugal or other inertial terms. A physical hard wall, whenever invoked, is a new assumption.

## A missing displacement

At $m=(2,1,1)/\sqrt8=\sigma M$, $\sigma=\sqrt3/2$, let $V=(0,1,-1)/\sqrt2$ point along the edge. Both signs of $t$ are feasible for $x=m+tV$ at small $t$. Then

$$|x|^2=3/4+t^2.$$

Thus $m$ minimizes radius along its own edge. It maximizes contained radius only on the specified mirror arc. Any strictly decreasing energy of radius alone decreases on sliding away in either direction. A mirror constraint or another restoring force is necessary for this proposed radius-maximization mechanism.

The active facets are $x_1\le1/\sqrt2$ and $x_1+x_2+x_3\le\sqrt2$. A frictionless wall can supply an inward reaction only. Before the reaction the force must be an outward normal combination $F=\alpha(1,0,0)+\gamma(1,1,1)$ with $\alpha,\gamma\ge0$. For a force $(p,q,q)$ this is $p\ge q\ge0$.

## The original gravitational sources

Write the gravitational acceleration of the mobile mass as $-(a,b,b)$ at $m$. For unit primary masses and positive secondary mass $\mu$,

$$
(a,b)=(3.175399904,1.246995521)+\mu(12.572551577,2.862174942),
$$

rounded. These are direct sums of $(m-y)/|m-y|^3$ on the two orbits. In particular $a>b>0$. With $\mu=1/10$, adding outward acceleration $\kappa x$ requires $\kappa\ge\sqrt8\max(a-b,b)\approx8.200861$ just for wall support. At every such value the potential curvature along the edge with all other sites fixed is $-29.498397-\kappa<0$.

## Reuse the field tuned to the probe

For a monopole plus degree-8 shell outside the sources, write $Z_8(n)=\sum_i P_8(n_i)$ and $W(x)=\lambda |x|^8 Z_8(x/|x|)/r^8$ up to a constant. Differentiating the solid harmonic gives

$$
\nabla W(m)=\lambda c(-6116,407,407),\qquad c=\frac{\sigma^7\sqrt6}{2304r^8}.
$$

Any positive $\lambda$ makes the total second and third components strictly negative. A negative $\lambda$ makes the first component strictly negative. Thus no amplitude in this realization holds a static midpoint, even with a hard hull. The field normalization at the probe is exactly that of the prior calculation.

For $U=(-1,1,1)/\sqrt3$, the total acceleration projected on $U$ vanishes at $\lambda=(a-2b)/(6930c)$, whereas its radial component vanishes at $\lambda=(a+b)/(5709c)$. At $\mu=1/10$ the numbers are $0.050812763$ and $0.269337074$, respectively. The probe amplitude $0.148520340$ gives radial and $U$ accelerations of $-2.185038$ and $-1.516765$.

If the additional shell radius $R_0$ lies between $r$ and $\sigma$, its degree-8 potential outside decays as the inverse ninth power of radius. At the mobile source the radial acceleration is $9\lambda(R_0/r)^8(R_0/\sigma)^9 Z_8(M)/\sigma<0$ for the positive probe amplitude because $Z_8(M)=-1903/3072$. A positive monopole adds inward acceleration. A shell exactly at the mobile radius needs a surface force convention.

## An optional countermodel with an additional interaction

Consider a hard hull and a net repulsive potential $+1/d$ between the sources with their original weights. The energy divided by the secondary mass is

$$
E=\sum_{i,p}|x_i-p|^{-1}+\mu\sum_{i<j}|x_i-x_j|^{-1}.
$$

A possible idealization is like-charged sources with fixed charge-to-mass ratio and a neutral gravitational probe. This is an added interaction. No observational support for this model is assumed.

The force $(a,b,b)$ is strictly inside the outward normal cone. Any first-order displacement entering the hull at one or more sites increases $E$ unless every mobile site moves along its own edge. Restricted to the 24 unit edge tangents, the diagonal of the Hessian is $A+\mu B$ and the absolute off-diagonal row sum is $\mu C$. Every row has the same bounds by symmetry. The script sums the pair Hessian $3dd^T/|d|^5-I/|d|^3$, where $d$ is a separation vector. The results are $A=29.628128$, $B=-1.297310$ and $C=38.064200$. Therefore the smallest restricted eigenvalue is at least $A+\mu(B-C)>0$ for $0<\mu\le0.75$. The inequality follows directly by bounding each off-diagonal product via $2|uv|\le u^2+v^2$.

These strict first-order normal signs and positive edge curvatures imply a strict constrained local minimum. To see this, suppose a sequence of feasible perturbations approached zero without raising the energy. Normalize the perturbations and take a convergent subsequence. Its limit would have to be tangent to every edge by the first-order signs. The quadratic term would then be strictly positive near this limit, and the linear term is always nonnegative, a contradiction.

For $\mu=1/10$ the bound exceeds $25.69$. Even with the external probe-tuned shell retained and $E$ multiplied by a net repulsion coefficient $\beta$, the normal conditions hold strictly for $\beta>407c\lambda/b\approx0.15296614$. The external field adds positive curvature $\lambda\sigma^6(8393/384)/r^8\approx13.67935$ along every edge. Thus one can construct a local mechanism that leaves the neutral-probe angular field unchanged and selects the midpoints without prescribing their radius. It requires extra physics, does not prove global uniqueness and does not predict the field amplitude.
