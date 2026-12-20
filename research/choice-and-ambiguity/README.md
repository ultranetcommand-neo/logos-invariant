# Experiment 04 · Creative choice and reconstruction ambiguity

Matthew Scott Gibson · Crimson University · The Logos Invariant

[**Watch What Does a Shadow Sound Like?**](https://github.com/ultranetcommand-neo/logos-invariant/raw/refs/heads/main/videos/What_Does_a_Shadow_Sound_Like.mp4) · 60 seconds · [View on GitHub](https://github.com/ultranetcommand-neo/logos-invariant/blob/main/videos/What_Does_a_Shadow_Sound_Like.mp4)

Listen to the two settings of BWV 324 at 0:30. At 0:41, compare the four note names that stay fixed with the six points on the gold edge.

**How much of a four-part score can you reconstruct from its harmony?** I compared the 80 Bach passages and their 80 revoicings in [Markus J. Buehler’s published collection](https://github.com/lamm-mit/Protein-Music-Listening/tree/7332dd317cbb10dab6e51f2bd7e53392d7865681/site/Chorales). All 80 pairs preserved the rhythm of each voice and the set of pitch classes sounding at each instant. Counting how many voices carried each pitch class distinguished **79 of the 80 pairs**.

**BWV 324 was the exception.** The counts match throughout the eight measures. In the opening chord, the third voice moves from A3 in one setting to G3 in the other. Preserving voice assignment distinguishes every pair in this sample.

[Download the study and listening examples](https://github.com/ultranetcommand-neo/logos-invariant/raw/main/research/Choice_and_Ambiguity.zip) · [Results](summary.csv) · [Source replay](replay.log) · [Reproduce the analysis](#reproduction)

Extract the ZIP and open **Choice_and_Ambiguity.html** locally to hear the synthesized chord illustrations from BWV 334 and BWV 324 and test the gold-edge example.

### What the two experiments share

For a composer, every score satisfying the constraints is an option. For a listener who observes only those constraints, every such score is a possible source. The same reasoning applies to the [51 models of the gold edge](https://github.com/ultranetcommand-neo/logos-invariant/tree/01584f32c881881fbf4739b11d0f8be7211b0d72/research/shadow-and-source/gold-edge/six-points). Five give the same six visible positions. A count at one position singles out the 12-dimensional example. A direct pairing of individual compositions with geometries would require additional structure.

### The map, derived without fitting

Let X contain the permitted states, I be the observation and y an observed value. Write F(y) = {x in X | I(x) = y}, the fiber over y. A maker can choose any member of F(y) if the observation is the entire constraint. An observer who only receives y must allow every member of F(y). The identification is the identity map x ↦ x. If a maker has additional rules, include those rules in X on both sides. Otherwise the creative set may be a proper subset of the inverse set.

Both experiments apply the following steps to a table of nonnegative integer counts.

1. **Count.** In music, M(t,p) counts voices carrying pitch class p at time t. For the gold edge, M(j) counts face centers at site j.
2. **Forget multiplicity.** Replace each positive count by one. Keep the rhythm in the musical observation. In geometry use the same off-center interior integer sites as Appendix C.
3. **Group by equal observations.** Compare full records for equality. No distance, fitted tolerance, matching of musical pitches to vertices or class label enters the grouping.

A finer observation splits each coarse fiber into disjoint smaller fibers. Fix an ordering within each fiber and let r be the index of x there. Then x ↔ (I(x),r) is a lossless coordinate system. Forgetting r creates the ambiguity. The ordering is conventional. The set, its cardinality and the split into subgroups are independent of that choice.

For a reversible translation T, preservation of the chosen observation has an exact criterion. If T is bijective and J(T(x)) = I(x), its restriction maps I⁻¹(y) bijectively onto J⁻¹(y). To prove surjectivity, take any z with J(z) = y and use x = T⁻¹(z). This also proves why exact recovery from a complete score can coexist with ambiguity after keeping only the harmony. Our calculation tests the coarser musical observations. It does not replay Buehler's Lean proofs or attempt to reconstruct any biological sequence.

For a given observation the log of the number of choices, log₂ |F(y)|, is the maximum possible Shannon entropy on that finite set. Equality holds for a uniform conditional distribution. For nonuniform weights use the actual conditional probabilities. When X is uniform on N candidates the **average** residual is Σᵧ |F(y)| log₂ |F(y)| / N. The script checks H(X) = H(I(X)) + H(X | I(X)) in every row. The set equality and integer counts need no probability assumption. Here, freedom refers to the number of discrete choices.

### Test 1 · Musical scores

Eight original and eight revoiced medleys contain ten passages per file, each eight measures long. The extraction uses 24 ticks per quarter note and 768 ticks per passage. Names and identifiers are excluded from the grouping keys. It preserves the per-voice note durations and tie boundaries. One implementation compares every tick, the other compares sounding spans between note boundaries. Both give the same results over 3,966 aligned spans per edition.

| Retained data | Distinct observations in 160 passages | Ambiguous pairs | Average bits, uniform |
| --- | ---: | ---: | ---: |
| Per-voice rhythm alone | 80 | 80 | 1 |
| Rhythm + pitch-class presence | 80 | 80 | 1 |
| Rhythm + pitch-class counts | 159 | 1 | 0.0125 |
| Rhythm + pitch class by voice | 160 | 0 | 0 |

**BWV 334, passage 1, three seconds in.** D5–G4–D4–B♭3 becomes B♭4–G4–D4–B♭3. The pitch classes are the same. D is doubled in the first version and B♭ in the second.

**BWV 324, passage 80, opening.** B4–D4–A3–G3 becomes B4–D4–G3–A2. The lower voices exchange the roles of A and G, with an octave change. Pitch-class counts agree throughout this pair. The voice assignment already separates the scores at the opening.

The collection supplies two settings per passage. Its empirical one bit per pair is a property of the supplied examples. Rhythm alone already produces those pairs. It would be incorrect to infer that the general musical system has only two allowable settings per pattern, or that these measurements verify a generative distribution.

### Test 2 · The Logos Invariant gold edge

A model is (n,K). Select every face whose number of vertices k belongs to K, a subset of 1 through n−1. Require Σₖ C(n,k) = 2,080. Every layer costs at least n, giving a finite exhaustive search. For each selected k there are C(n−2,k−1) centers at each of 18 ± 18/k. Other centers land at 18.

| Retained data | Classes among 51 models | Uniquely recovered models | Average bits, uniform |
| --- | ---: | ---: | ---: |
| Off-center interior integer sites | 13 | 5 | 2.311521 |
| Same sites + multiplicity at 9 | 18 | 8 | 1.890267 |
| Counts on the same 34 possible interior sites | 20 | 9 | 1.711455 |
| All 37 integer counts, including center and endpoints | 34 | 17 | 0.666667 |
| Exact off-center rational locations including endpoints | 51 | 51 | 0 |

The particular support {9,12,15,21,24,27} has five models. Four have 12 vertices (11D) and ten hits at 9. One has 13 vertices (12D) and eleven hits there. Under a uniform prior over these five, the initial ambiguity is log₂ 5 ≈ 2.321928 bits. After reading the count it averages (4/5) log₂ 4 + (1/5) log₂ 1 = 1.6 bits. For the specific outcome 11 it is zero. The number 11 at site 9 **alone** admits nine models among the full 51.

**Why exact positions suffice.** Each occupied position x strictly left of center gives k = 18/(18−x), including k = 1 at the endpoint. Thus we recover K directly. For fixed nonempty K, Σₖ C(n,k) increases strictly with n on the allowed range. The budget therefore fixes at most one n, and the observed source supplies existence. This statement assumes exact positions and the stated complete-layer model family.

### What the experiment rules out

A global one-to-one match of the two sampled populations cannot exist. There are 160 score records and 51 geometries. Even among individual coarse observations, a two-setting musical pair cannot map bijectively onto the five models of the six-site shadow. The common object is the inverse image under a specified observation. The two applications use different underlying sets. The test provides no evidence about physical equivalence, intentional design or scientific priority.

### Reproduction

Run these commands from this study’s directory using Python 3.11 or newer and the standard library. No external packages or network are needed for the default replay.

~~~sh
python -B audit.py
~~~

The offline run enumerates the geometries afresh and recomputes all partitions, round trips and entropy results from the supplied musical equality table. To extract the classes from the original MusicXML scores, use either of the following commands. The second also runs the independent event-based implementation.

~~~sh
python -B audit.py --fetch
python -B audit.py --scores /path/to/Scores.zip
~~~

To compare the independently generated geometry against the original appendix as well, append the following argument.

~~~sh
--gold /path/to/logos-invariant/research/shadow-and-source/gold-edge/six-points/results/models.csv
~~~

The source replay checks SHA-256 before comparing outputs. The archive here contains derived equality IDs, mathematical results, code and two synthesized chord comparisons. The original score collection remains with its author. Equality IDs in music_classes.csv are meaningful only within each column. The IDs reflect first occurrence. The 34 interior counts run from 1 to 35 excluding 18. The 37 grid counts include 0 to 36. All locations in geometry.csv are exact. The summary checks use floating-point logarithms only after exact partitions have been constructed.

### Primary materials

- Markus J. Buehler, [listening guide and four-part examples](https://github.com/lamm-mit/Protein-Music-Listening/tree/7332dd317cbb10dab6e51f2bd7e53392d7865681), [original score archive](https://github.com/lamm-mit/Protein-Music-Listening/raw/7332dd317cbb10dab6e51f2bd7e53392d7865681/site/Chorales/Scores.zip), [passage list](https://github.com/lamm-mit/Protein-Music-Listening/blob/7332dd317cbb10dab6e51f2bd7e53392d7865681/site/Chorales/tracklist.csv). The archive matches the lab's [published checksum](https://github.com/lamm-mit/Protein-Music-Listening/blob/7332dd317cbb10dab6e51f2bd7e53392d7865681/SHA256SUMS).
- Matthew Scott Gibson, Crimson University, [Six points on the gold edge](https://github.com/ultranetcommand-neo/logos-invariant/tree/01584f32c881881fbf4739b11d0f8be7211b0d72/research/shadow-and-source/gold-edge/six-points), [51-model table](https://github.com/ultranetcommand-neo/logos-invariant/blob/01584f32c881881fbf4739b11d0f8be7211b0d72/research/shadow-and-source/gold-edge/six-points/results/models.csv).
- [Stanford EE376B lecture 2](https://isl.stanford.edu/~abbas/ee376b/lect02.pdf), conditional entropy and the entropy chain rule.
