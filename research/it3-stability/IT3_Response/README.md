# IT³ field generation and source stability

Read IT3_Field_and_Radius.pdf first, then DERIVATION.md for the proof and conventions. The separate edge_proof.md explores hard confinement with a repulsive source interaction. Both added mechanisms are conditional models.

## Reproduce the calculations

Use Python 3.11 or newer, SymPy 1.14.0, mpmath 1.3.0 and a C++17 compiler. Once installed the checks run offline. From the extracted folder run the commands below without Python optimization.

~~~sh
python -B check.py
python -B edge_balance.py
g++ -std=c++17 -O3 -fno-fast-math -ffp-contract=off cover.cpp -o cover
./cover
~~~

The three saved outputs are results.txt, edge_results.txt and cover_results.txt. Last printed digits may vary. To check the files on a system with GNU coreutils run `sha256sum -c SHA256SUMS`.

## How to audit the result

1. check.py verifies the spherical polynomial identities symbolically. It calculates the angular force and Hessian sums by intervals, with the coincident source omitted from the source test. It checks the incompatible mass bounds, the surface layer's two balance equations and all 66 pairs of primaries.
2. cover.cpp adapts the preceding study’s interval verifier for the fitted gradient-energy layer. The three intervals in weight() contain the exact shifts bracketed in results.txt. Their endpoints are widened relative to the Python results. At the exact joint solution the midpoint is stationary by construction. The angularly constant potential of the shell is dropped. Values V(P) and V(M) have the same additive offset.
3. The program covers the signed-permutation chamber of directions proportional to (1,a,b), with 0 ≤ b ≤ a ≤ 1. It uses outward rounding on IEEE binary64, round-to-nearest and a correctly rounded square root. Direct and mean-value bounds exclude root-free boxes. A contraction test gives one critical point per isolated box. The four symmetric critical directions have multiplicities 6, 8, 12 and 24. One interior root gives 48 saddles. These counts concern a fixed-radius probe. They do not imply that the source sites stay in place.
4. edge_balance.py tests the actual source accelerations and the independent mechanical alternative in edge_proof.md. In that alternative a repulsive interaction acts between sources while the probe feels only gravity and the imposed field. The force law and hard confinement are additional hypotheses.

The primary source and the prior project are linked in DERIVATION.md. No observed masses, layer shape or spectral residuals were used to fix the new parameters. The fitted example deliberately uses two angular balance conditions to demonstrate what is possible. Mobile point sources and prescribed mathematical nodes are different physical interpretations.
