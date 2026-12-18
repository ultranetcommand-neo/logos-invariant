# What the 87.43% measures

The question is whether selected word groups coincide with selected numerical features more than under a random circular displacement. Both models condition on the same numerical data. They cannot distinguish a human literary design, theological intent, grammar or discovery effects.

## Observations and search space

[The scan](../controls/compare.py) enumerates every nonempty proper whole-word prefix in a verse. For the ordered comparison the prefix sum must equal T(m) for odd m ≥ 5. A later verse in the same chapter must sum to T(n) for n > m. A third distinct whole verse anywhere in the corpus must supply T(n) − T(m). Count each combination and keep overlapping endpoints. A qualifying marker must lie strictly between the two endpoint verses.

Counting iota gives [57 combinations](../results/chains_counted.csv) across 23 chapters. Three surround cornerstone vocabulary, all in 1 Peter 2 and all ending at verse 22. They start with 15, 2,701 or 4,950. Only 2,701 uses John 1:1 as the increment. Omitting iota gives [74 combinations](../results/chains_omitted.csv) across 24 chapters, none surrounding cornerstone vocabulary.

The [keyword table](../datasets/markers.txt) retains only the selected lemma presences. A dictionary form can have several senses. These are proxies for themes. The three tests each score at most one point per book.

1. A verse containing κτίζω, κτίσις, κτίσμα or κτίστης, or both λόγος and ἀρχή, completes 2,701 to a larger triangular number.
2. A verse containing συνίστημι, συνέχω, συνδέω, σύνδεσμος, συμβιβάζω or συναρμολογέω sums to four identical decimal digits.
3. A verse containing ἀκρογωνιαῖος or both λίθος and γωνία lies inside an ordered span above.

The counted run scores three points, one each in John, Colossians and 1 Peter. The rigidity result is a separate theorem applicable to odd sizes. It contributes no independent likelihood factor.

## Two competing placement models

[Code](../controls/odds.py) enumerates every circular shift of the keyword positions inside each book, leaving numerical positions fixed. All tracks move together. The pair in 1 Peter 2:6–7 must stay adjacent within one chapter without wrapping. No Monte Carlo sampling is needed.

- Under H0 each permitted shift is equally likely and books shift independently.
- Under H1 a placement with K total points receives weight w^K relative to H0, normalized by the H0 mean of w^K. We use the same w across units and average the three likelihoods for w = 2, 5 and 10 with equal weights. These strengths were chosen for exploration.
- With equal prior odds, the Bayes factor B is the mean of w^K / E₀[w^K] over these strengths. The posterior for H1 is B/(1+B). The model estimates a preference for matches by construction. It supplies no probability of divine authorship.

[The second calculation](../controls/check.py) convolves unit histograms using rational arithmetic and checks the product calculation. It shares the histograms. It does not independently validate the modeling assumptions.

| Specification | Observed | H0 probability of at least this many | B | H1 posterior |
|---|---:|---:|---:|---:|
| Shift within books | 3 | 2.91% | 6.956 | 87.43% |
| Shift within chapters, score per chapter | 3 | 28.59% | 0.990 | 49.74% |
| Omit iota, within books | 0 | 100% | 0.286 | 22.24% |
| Remove the three discovery books from scoring | 0 | 100% | 0.282 | 22.00% |
| Fit exact discovered targets | 3 | 0.0028% | 108.629 | 99.09% |

The exact-target test reuses the discoveries and is particularly vulnerable to overfitting. Removing books leaves the catalog of numerical spans fixed. It is a sensitivity check, not a blind replication. [All specifications](../results/check.txt) reuse observations. Do not multiply them. In [raw model output](../results/odds.txt), JOINT indices 1, 2 and 3 mean weights 2, 5 and 10.

## A different placement question

The [comparison log](../results/compare.txt) also holds keywords and 2,701 openings fixed and uniformly relocates each of the two 6,328 labels to a verse in its own matched pool. The observed labels fall in distinct pools. The Matthew pool contributes zero eligible positions to the ordered criterion. For 1 Peter the rates are 3/515 by section and length, 3/142 by section and word count, and 3/14 by book and length. Length bins are 1–20, 21–40, etc. in letters. Sections group MorphGNT books 1–4, 5, 6–21, 22–26 and 27. Word counts are exact.

## Scope limits

These choices followed inspection of the data. The historical number of attempted semantic sets, passage boundaries, number systems and geometric transformations is unknown. There is no search-wide correction. The rotations can separate words from the sums they contribute to, breaking grammar, verse lengths and genre patterns. They are a comparison of positions, not a generator of realistic Greek texts. An external corpus and a held-out protocol remain open work.
