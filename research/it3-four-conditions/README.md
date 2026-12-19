# Do the 36 wells have to sit at vertices and edge midpoints?

**The Logos Invariant · Matthew Scott Gibson · Crimson University · 19 December 2026**

Take Victor Logvinovich’s 12 fixed vertices. Move the remaining 24 sites. Can the counts of wells, saddles and peaks tell us where they started?

**The counts alone leave several answers.** We found five alternative layouts across two angular models, each with 36 wells, 48 saddles and 14 peaks. Three even keep all 48 saddles in one symmetry class. There is also a short geometric argument that recovers the exact midpoints once we impose additional constraints.

[Interactive comparison](IT3_Four_Conditions.html) · [Download the complete study](https://github.com/ultranetcommand-neo/logos-invariant/raw/main/research/it3-four-conditions/IT3_Four_Conditions.zip) · [Methods and reproduction](METHODS.md) · [Exact calculation](verify.py) · [Interval verification](cover.cpp)

To rotate the layouts, extract the ZIP and open **IT3_Four_Conditions.html** locally. All calculations and figures work offline after installing the dependencies.

## What forces the midpoints?

![The mirror arc meets the cuboctahedron only at the midpoint under the stated constraints.](Midpoint.svg)

Start with the critical-point table in [The Micro–Macro Bridge, §IV](https://zenodo.org/records/21627201). Assume a smooth angular potential invariant under all 48 signed coordinate permutations. Its only critical points are 12 vertex wells, 24 secondary wells, 14 face-center peaks and **one orbit of 48 saddles**. An orbit is the set of distinct positions the symmetry operations generate from one point.

1. **Find a well on a mirror.** The shorter arc from the square-face direction $X=(1,0,0)$ to the triangular-face direction $D=(1,1,1)/\sqrt{3}$ lies in the mirror $y=z$. Both endpoints are strict maxima. A minimum along the arc lies in its interior. Reflection makes the transverse derivative vanish there, so it is a critical point of the whole sphere.
2. **Use the saddle class.** A mirror fixes every point on that arc. At most 24 distinct images remain under the 48 symmetries. This excludes a saddle from the stipulated 48-point orbit. No vertex lies in the open arc. The critical point must be a secondary well. Its direction is proportional to $(1,q,q)$ with $0<q<1$, so it generates all 24 secondary directions.
3. **Add two geometric assumptions.** Set the primary radius to one. Require the secondary sites to lie on or inside the convex hull of the primary vertices, at radius $\sqrt{3}/2$. This radius comes from the published midpoint construction. These assumptions have to be justified independently if the aim is to predict the positions from physics.

The candidate position is

$$
(x,y,z)=\frac{\sqrt{3}}{2\sqrt{1+2q^2}}(1,q,q).
$$

The square face requires $x\leq 1/\sqrt{2}$, giving $4q^2\geq1$. The triangular face requires $x+y+z\leq\sqrt{2}$, giving $(2q-1)(2q-5)\geq0$. Together these imply **$q=1/2$**. The point is $(2,1,1)/(2\sqrt{2})$, exactly halfway between $(1,1,0)/\sqrt{2}$ and $(1,0,1)/\sqrt{2}$.

This proves a necessary location under those premises. It leaves a second question. Can the proposed potential actually make those points wells?

## An exact sign test

Section IV assigns the critical points above to an angular potential with only octahedrally invariant harmonics of degrees 4, 6 and 12. Allow arbitrary real coefficients, both independent degree-12 modes and an optional constant. Let $A$ and $B$ be unit-speed curvatures at the square and triangular face centers. Let $C$ and $E$ be the two perpendicular curvatures at the radial projection of an edge midpoint.

**Whenever the midpoint is stationary**, exact differentiation gives

$$
342A+1305B=258C+1384E.
$$

The proposed nondegenerate peaks make the left side negative. A nondegenerate midpoint well makes the right side positive. Those signs cannot coexist in this restricted potential. Adding angular degrees changes the calculation. The argument does not extend automatically to a full point potential.

[The derivative matrix](results.json) and [an exact rational check](check.py) make the identity easy to inspect. We use the face-center directions above and $M=(2,1,1)/\sqrt{6}$. At $X$ use tangent $(0,1,0)$, at $D$ use $V=(0,1,-1)/\sqrt{2}$, and at $M$ use $U=(-1,1,1)/\sqrt{3}$ and $V$, in that order. Evaluate the second derivative along $n\cos\theta+h\sin\theta$ at zero. The matrix includes the first derivative at $M$ along $U$ divided by $\sqrt{2}$ as its first column. [verify.py](verify.py) also derives the relation in symmetric polynomial coordinates.

## What the alternatives reproduce

Every row uses the same 12 primary directions. The other 24 come from all distinct sign changes and permutations of $(\sqrt{1-2t},\sqrt t,\sqrt t)$. The published direction has $t=1/6$. All five alternatives lie outside the primary convex hull when placed at the published midpoint radius. None satisfies all premises of the midpoint argument.

| Test | Secondary parameter t | Wells / saddles / peaks | Saddle orbit sizes | What we varied |
|---|---|---|---|---|
| [A, B, C](results.json) · three harmonic degrees | 1/4, 3/10, 25/98 | 36 / 48 / 14 each | 48 | Free angular coefficients. A and C share the degree-6 and degree-12 terms. |
| [D, E](sources.json) · projected point sources | 1/50, 2/125 | 36 / 48 / 14 each | 24 + 24 | Both lose stationarity at the target directions when the omitted terms return. |
| [F](full.json) · full point potential | 2/5 | 36 / 48 / 14 | 24 + 24 | Secondary mass per site ≈ 0.065436 of one primary |
| [G](full.json) · full point potential | 5/12 | 36 / 48 / 14 | 24 + 24 | Secondary mass per site ≈ 0.139931 of one primary |

For A–C, an exact root count locates a saddle with three distinct, nonzero squared coordinates. Its symmetry orbit contains all 48 saddles. For F and G, [interval bounds over the whole sphere](cover.txt) identify two distinct groups of 24. Counting saddles alone misses that difference.

For F and G we used the untruncated point potential in [Integration of the IT3 Framework with Einstein’s Field Equations, §4.1](https://zenodo.org/records/21625774). We constrained motion to radius 0.75 and solved separately for each mass ratio. The [numerical screen](scan.json) retained 732 of 99,800 layout–radius pairs. F came from the grid. G is a separate example. This count includes repeated layouts at different radii and has no statistical interpretation.

## How far do the four physical tests go?

| Test | Evidence for F and G | Limit |
|---|---|---|
| Transverse-traceless conservation | Each site direction admits a nonzero divergence-free, traceless Fourier stress in flat space. | These are separate linearized constructions. A metric coupling this stress to the masses has yet to be derived. |
| Multipole suppression | Degrees 1–3 vanish. Degree 4 dominates. Degree 6 exceeds 12 in spherical root-mean-square amplitude. | Degrees 8 and 10 also occur. We chose the amplitude measure. |
| Local KAM stability | Each well has two nonresonant angular frequencies in an analytic Hamiltonian constrained to the sphere. | This leaves radial motion, the proposed slower secondary frequency hierarchy and real orbits untested. |
| Cosmological ratio | Holding the two constants fixed gives the same 0.6900436818 for every layout. | No site coordinates enter that expression. |

The author distinguishes a known compatible configuration from a proof of uniqueness in §VIII of the Bridge. Our calculations address how much information the angular conditions retain. **We have no alternative solution to the coupled Einstein and orbital equations.** The next discriminating inputs would be an independent reason for the shell radius and containment, and the explicit potential that produces the proposed wells.

## Reproduce the study

With Python 3.11 or newer, run the following from this folder for the exact curvature, midpoint and integrity checks. No third-party packages are required for this step.

```sh
python -B check.py
```

For the full calculation, see the [replay commands, proofs and source versions](METHODS.md#reproduction). The complete run also needs the [pinned Python packages](requirements.txt) and a C++17 compiler. The [original drawing code](https://github.com/Dr-Logvinovich/IT3-Solar-System-Quantum-Architecture/blob/8a4aadf1c52041cb5d058ba77221057a7ac8a8ff/it3_master_v23.0.py#L4425-L4453) explicitly averages adjacent vertices to place the secondary sites. This study independently tests whether those positions can be inferred.
