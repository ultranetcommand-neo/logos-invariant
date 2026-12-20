# Which maps respect the shared rotations?

This comparison starts with the 60-dimensional space of **all** odd scalar functions on IAM vertices. The rank-eight projector studied in 017 selects a proper subspace of this space. It cannot encode 54 independent coordinates by itself.

Write an IAM quaternion as a real coordinate and an imaginary triple. Identify the three spatial axes of the IT³ sites with the imaginary axes. Cyclic rotations of the three coordinates and an even number of sign changes generate the 12-element tetrahedral rotation group. These rotations preserve the 600-cell, its nearest-neighbor graph and the 36-site configuration. On the latter they permute the 18 unoriented pairs and rotate each displacement as a vector.

For a group element with spatial matrix $R$, the two representation characters are

$$
a(R)=\tfrac12(\#\{q:Rq=q\}-\#\{q:Rq=-q\}),\qquad
b(R)=\operatorname{tr}(R)\,\#\{[x]:[Rx]=[x]\}.
$$

The first equality follows because a fixed oriented representative contributes +1 and a reversed representative contributes −1. In the second, reversing a pair's representative does not change its common displacement. The dimension of the space of compatible linear maps is $|G|^{-1}\sum_R a(R)b(R)$. This is the trace of the group average on the space of matrices $L$ under $L\mapsto A_R L B_R^T$, where $A_R,B_R$ are the two orthogonal representations.

| Rotation type | Count | IAM odd | IT³ shared |
|---|---:|---:|---:|
| Identity | 1 | 60 | 54 |
| Coordinate half-turn | 3 | 0 | −2 |
| Body-diagonal third-turn | 8 | 3 | 0 |
| Edge half-turn, extended only | 6 | 0 | −4 |
| Coordinate quarter-turn, extended only | 6 | 2 | 0 |

The first three rows yield a **270-dimensional real space of linear maps**. A separate extension takes all 24 proper cube rotations. If the underlying coordinate permutation is odd, first apply $\phi\mapsto1-\phi$ to all four quaternion coordinates. Conjugation commutes with sign and permutation, so this is a group action. It returns the carrier to itself and preserves the sum of the original and conjugate frame Grams. It exchanges the nearest and shadow edge classes, so it need not preserve the original adjacency dynamics. This is an extra mathematical convention.

All five rows yield a **135-dimensional space** for this extension. In the order trivial, sign, two-dimensional, standard three-dimensional and vector three-dimensional, the real irreducible multiplicities are $(4,3,4,7,8)$ and $(1,3,4,6,8)$. The excess is three trivial lines and one standard triple.

## Two different images

[groups.py](groups.py) constructs the allowable matrix entries by following each row and column index under all rotations. If a rotation returns to an entry with reversed sign, that entry is zero. Otherwise the signs on that orbit leave one free coefficient. Counting these orbits independently gives 270 and 135.

For each group the script fills successive free orbits with factorials. This is an arbitrary reproducible witness, with no input from measured data or computed growth rates. The resulting matrix $L$ has rank 54 modulo the prime 1009, hence also over the reals.

Let $D_0$ preserve a row if its quaternion has zero scalar component and negate it otherwise. Every rotation used here preserves that distinction, so $D_0L$ is another compatible map. Both maps have rank 54. The concatenated matrix $[L, D_0L]$ has rank at least 58 for the tetrahedral group and at least 57 for the extension, by the same modular test. If the images agreed, that rank would be 54. This establishes nonuniqueness of the **subspace itself**.

Each map can be made isometric by replacing $L$ with $L(L^TL)^{-1/2}$. Its Gram matrix commutes with the domain rotations, so the replacement preserves both the image and the rotation condition. These calculations impose no time evolution. In particular, turning the configuration while holding a spin axis fixed need not be a symmetry of the equations.
