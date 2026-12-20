# What does antipodal projection hide?

**The two systems share an exact cancellation rule. Their hidden motions behave differently.** Robert Aaron Lee Stewart’s Icosian Arithmetic Machine (IAM) has a clock that preserves the length of every label vector. The IT³ free-site model has growing motions that an even potential cannot correct. The shared symmetry explains which coordinates disappear from a measurement. The forces determine whether they grow.

**Question for Stewart.** What additional invariant of the IAM carrier, if any, selects a particular 54-dimensional subspace of its 60 odd directions? We exhibit two different choices that both respect the shared tetrahedral rotations.

[How to reproduce](#reproduce) · [Rotation test](GROUPS.md) · [Eight spectra summarized](modes.csv) · [Exact frequency test](FREQUENCIES.md)

## One pair explains the sign

Let two opposite sites move by the same small vector $v$. An even scalar potential has gradients $b$ and $-b$ there. The pair contributes $b^T v-b^T v=0$ to the linear measurement. In the reciprocal model, the same cancellation keeps the force from acting along this displacement.

In the IAM, the ray read adds opposite label amplitudes. The pair $(a,-a)$ also reads zero. Change the sign of the second IT³ entry and the two cancellation rules agree exactly.

| Quantity | IAM labels | IT³ site displacements |
| --- | --- | --- |
| Inputs | 120 scalars on 60 opposite pairs | 36 vectors on 18 opposite pairs |
| Physical inversion | Swap the two labels | Swap the sites and negate both polar vectors |
| Full pair read | Sum of amplitudes | Difference of displacements |
| Invisible pair | $(a,-a)$ | $(v,v)$ |
| Dimension hidden by this read | 60 | $18\times3=54$ |

These are dimensions of coordinate spaces. The number 54 does **not** count growing eigenvalues.

## The map and its freedom

Write $S$ for label exchange and $J$ for physical inversion of site displacements. On one scalar pair, $J(x,y)=(-y,-x)$. For $F(x,y)=(x,-y)$ one has $SF=FJ$. If $R$ adds paired amplitudes and $D$ subtracts paired displacements, $RF=D$ on that pair.

For the whole array, choose any injection of the 54 scalar pairs into the 60 rays, represented by a coordinate inclusion $H$. Apply $F$ on each pair and fill the six unused pairs with zeros. The resulting $120\times108$ matrix $T$ obeys

$$
ST=TJ,\qquad T^T T=I_{108},\qquad RT=HD.
$$

No physical parameter enters this calculation. The injection is a choice. With only inversion imposed, any linear map between the two odd sectors respects inversion, giving $60\times54=3240$ independent coefficients. Requiring the common tetrahedral rotations leaves a **270-dimensional real space of linear maps**. This last count concerns geometry. A fixed spin axis or a fixed clock can break rotational symmetry.

The [rotation calculation](GROUPS.md) goes further. Two rank-54 examples have combined rank at least 58. Their images must differ. A change of basis in the domain could never produce that result.

### Which IAM observation?

Stewart distinguishes the ray sum $R$ from the rank-eight frame projection $E$. The latter annihilates all 60 even directions and 52 of the 60 odd ones. Its full kernel has dimension 112. The comparison above uses $R$. On **any** 54-dimensional subspace of the odd sector, $E$ loses at least 46 dimensions. It cannot encode the full paired IT³ sector.

## What happens over time?

In IAM preprint 018 the permutation $U$ consists of four 30-cycles. Its fifteenth power exchanges antipodes. The odd sector stays invisible to $R$, and $U$ preserves norms.

In IT³ the 54 shared coordinates and their 54 velocities form an autonomous subsystem under the assumptions of the [paired-motion theorem](../it3-stability/IT3_Feedback/PAIRS.md). The theorem uses point gravity, a specified equilibrium Hessian and even scalar output from the auxiliary variables. Its trace inequality forces growth. It does not address 36 extrema of a continuous field.

| Spin axis | Growing roots without a central mass | Growing roots with the fixed central mass |
| --- | ---: | ---: |
| [100] | 22 | 30 |
| [110] | 26 | 30 |
| [111] | 26 | 30 |
| [123] | 26 | 30 |

Each entry counts roots with real part above $10^{-7}$ out of 108 paired phase-space roots, in units of the spin rate. The [numerical replay](mapping.py) uses the previously published [model and benchmark inputs](../it3-stability/IT3_Feedback/model.py) unchanged.

**Could a choice of clock rate carry the growing modes?** If a linear map $L$ obeys $L\exp(tA_p)=UL$ and $A_p v=\lambda v$ with positive real part, then $U(Lv)=\exp(t\lambda)Lv$. For every $t>0$ the multiplier has modulus greater than one. An orthogonal clock has no such eigenvalue, so $Lv=0$. An exact [additional test](FREQUENCIES.md) excludes even a nonzero partial linear intertwiner in either direction at any nonzero rational number of spin turns per tick for these eight benchmarks.

### One reading versus repeated readings

Through degree eight the even harmonic gradient matrix has rank 44 on 108 position coordinates. A single reading therefore misses 64 positions. Ten of those are outside the shared sector. Through degree ten the rank reaches 54 and the instantaneous kernel is exactly the shared sector.

For the degree-eight truncation, restrict the free site generator to opposite displacements and velocities, calling that $Z$. Let $Y$ read those positions through the transpose of the even force matrix. Stacking $Y$, $YZ$, then $YZ^2$ gives numerical ranks 44, 88 and 108 in all eight benchmarks. Thus the output and its first two time derivatives recover that complementary phase space in the linear model. The 54 shared positions and their velocities remain invisible. Observability alone says nothing about stabilization.

## Reproduce

From the repository root, using Python 3.11 or newer with assertions enabled, run the standard-library checks.

```sh
python -B research/antipodal-projection/check.py
```

This rebuilds the 120 vertices, the clock and the integral frame, checks the pair maps, constructs distinct rotation-compatible images, computes exact harmonic gradient ranks and compares the eight rows against the existing IT³ ledger. The root verifier runs these checks too.

To recompute the matrix identities, all eight numerical spectra and observability ranks, and the exact frequency certificates, use a Python 3.12 environment with the same dependencies as the IT³ study.

```sh
python -m pip install -r research/it3-stability/IT3_Feedback/requirements.txt
python -B research/antipodal-projection/check.py --full
```

The full check compares results against [modes.csv](modes.csv) and [resonance.txt](resonance.txt) without rewriting them. In the CSV, known_0 to known_2 are the stacked ranks, using a relative singular-value cutoff of $10^{-10}$. The final ratio is the smallest singular value divided by the largest. Numerical comparisons use relative tolerance $10^{-7}$ and absolute tolerance $10^{-12}$.

## Sources and scope

The IAM definitions come from Robert Aaron Lee Stewart (KromeMint), [preprint 017, section 6](https://github.com/KromeMint/Published-For-Public-Review/blob/14679d17309055d6178889051117e88f33480c4b/017_The_Prime_Framework_Foundational_Axioms_Mathematical_Architecture_and_Six_Bridges.md#L238-L292) and [preprint 018, sections 1–3](https://github.com/KromeMint/Published-For-Public-Review/blob/14679d17309055d6178889051117e88f33480c4b/018_Native_Quantum_Transport_and_Exact_Spectral_Anatomy.md#L13-L77). We independently implemented the relevant finite calculations. This comparison makes no claim of endorsement or of physical equivalence.

The [IT³ benchmark](https://github.com/ultranetcommand-neo/logos-invariant/tree/6f5b8cbbb510ac8d429d568e817c66e51931c28d/research/it3-stability/IT3_Feedback) is the Logos Invariant project's reconstruction of a free-site interpretation of Victor Logvinovich’s proposal. The cross-model map, nonuniqueness examples and clock comparison are this study's additions.
