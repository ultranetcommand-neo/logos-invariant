<!-- Question and findings -->

# The Shadow and the Source II

## Relational Reconstruction, Numerical Invariance and Lexical Correspondence in the Greek New Testament

Matthew Scott Gibson · Crimson University · Crimson Symphony Media LLC

## Abstract

Two verses in the SBL Greek New Testament have the same numerical value under two ways of scoring the iota subscript. Matthew 27:34 and 1 Peter 2:22 each score 6,328 with that mark counted and 6,318 with it omitted. A reader given only those totals cannot distinguish them. We ask whether one question about the surrounding text can select one of the two.

Subtracting John 1:1 leaves 2,701 under either rule. An earlier verse in 1 Peter 2 begins with four words totaling 2,701. No earlier verse in Matthew 27 has such an opening. The opening and the rejected numerical candidate share the verb γεύομαι, “to taste.” The verb occurs 15 times in this edition.

<!-- figure: split -->

We generalized this comparison to every possible anchor verse. Of 40,219 eligible comparisons, 3,627 shared a verb, five shared a verb occurring at most 15 times, and one shared γεύομαι. Thirteen comparisons involved an opening and its own parent verse. Excluding them reduces the shared-verb count to 3,614 and leaves all five rare matches intact. The observed frequencies describe a retrospective search whose rules were informed by the example.

## Scope

The result identifies one candidate under a defined selection rule. It does not recover the original wording from numbers alone. The accompanying ledgers expose every word score and every comparison, including the thirteen cases that change the aggregate count.

---

<!-- 01  /  The two measurements -->

# Why the difference stays fixed

A projected lattice can hide the positions of points along a line of sight [1]. Here the observation is a pair of sums. Summation loses word order, and different words can produce the same total. We retain book and chapter membership, verse order and word boundaries as separate information. Those data make the chapter question possible.

## One change to a fixed Greek text

For a passage X, let B(X) be its letter sum when the iota subscript contributes zero. Let m(X) count the subscripts. If each receives a common weight w, the score is linear in that weight.

> S(X, w) = B(X) + w × m(X)

| Passage | B(X) | m(X) | w = 10 | w = 0 |
|---|---:|---:|---:|---:|
| John 1:1 | 3,617 | 1 | 3,627 | 3,617 |
| Matthew 27:34 | 6,318 | 1 | 6,328 | 6,318 |
| 1 Peter 2:22 | 6,318 | 1 | 6,328 | 6,318 |
| 1 Peter 2:3, words 1–4 | 2,701 | 0 | 2,701 | 2,701 |

For either candidate C, the difference S(C, w) − S(John 1:1, w) is 6,318 − 3,617 = 2,701 for every common w. Conversely, if the difference has the same value at two distinct weights, linearity forces its slope to vanish. Each equality across the two rules therefore reflects matching subscript counts. The rules are algebraically linked.

## Where the Hebrew comparison enters

The project’s transcription of Genesis 1:1 gives seven Hebrew word scores in reading order [2]. Standard values with final letters mapped to ordinary forms yield the sum below. The Greek search can compute its difference before consulting this number.

> 913 + 203 + 86 + 401 + 395 + 407 + 296 = 2,701

The triangular number T(n) equals n(n + 1)/2. Here T(73) = 2,701 and T(112) = 6,328. The second identity disappears when the subscript is omitted because 6,318 lies strictly between T(111) and T(112). The gap survives. The triangle depends on the choice of weight.

The comparison concerns these texts, boundaries and letter values. It gives no general invariance under translation, rearrangement of chapters or arbitrary changes to the scoring alphabet.

---

<!-- 02  /  Selection and interpretation -->

# A question with two possible answers

Suppose a reader knows the two candidate verses, the anchor John 1:1 and a rule for choosing between candidates. The reader can ask whether any strictly earlier verse of the candidate’s own chapter has a proper opening with both scores equal to the gap. A proper opening starts at word one and ends before the last word.

<!-- figure: prefix -->

The first four words of 1 Peter 2:3 meet this condition. The two remaining words contribute 870, so the whole verse scores 3,571. The cutoff falls between the adjective “good” and its subject “the Lord.” It is a word boundary, and the search imposes no requirement that it end a clause.

## What one bit can resolve

For this pair the chapter predicate is true for 1 Peter 2:22 and false for Matthew 27:34. One yes-or-no answer can therefore select a member of the pair, given the rule and the supporting text. That bit cannot specify a verse among all 7,927 verses without the prior restriction. The experiment also does not establish that a particular candidate was originally intended.

## What the rule leaves open

A different question would also distinguish this pair. Matthew 27:34 contains twelve words and 1 Peter 2:22 contains eleven. Word count alone separates them. The chapter rule is of interest here because it reuses the difference obtained from John. Its success does not make it the only possible discriminator.

## A verb in the other candidate

The opening has ἐγεύσασθε, “you have tasted,” at position two. Matthew 27:34 has γευσάμενος, “having tasted,” at position nine. MorphGNT assigns both forms to γεύομαι [3, 4]. Peter speaks of experiencing the Lord’s goodness. In Matthew, Jesus tastes a drink mixed with gall and declines to drink it. The two forms have different grammar and occur in different narrative settings.

The shared verb links **the opening to Matthew**, the alternative that failed the chapter question. The later verse, 1 Peter 2:22, supplies the matching total. Confusing those two roles changes the test.

Between the two passages in 1 Peter lie the images of living stones, the rejected stone and the cornerstone in 2:4–7. Those images motivate the theological reading. They were never a filter in the numerical enumeration. The shared verb became a research question after inspection of the selected texts.

---

<!-- 03  /  Corpus and enumeration -->

# What counts as one comparison?

We used the 27 books of MorphGNT’s SBLGNT edition at a fixed revision [3, 4]. The 7,927 verses in 260 chapters contain 137,554 printed words. Of these, 28,056 have the verb tag V-, representing 1,853 distinct dictionary headwords, or lemmas. We compare exact lemmas, without grouping synonyms.

## From words to pairs

Use printed field 5, decompose to Unicode NFD and lowercase. Sum alphabetic characters using the three conventional numeral rows below. Final sigma scores 200. Count combining U+0345 separately at weights ten and zero. Written ordinary iota scores ten in both. Use fields 2 and 7 for part of speech and lemma.

| Greek sequence | First value | Step | Last value |
|---|---:|---:|---:|
| α β γ δ ε ϛ ζ η θ | 1 | 1 | 9 |
| ι κ λ μ ν ξ ο π ϟ | 10 | 10 | 90 |
| ρ σ τ υ φ χ ψ ω ϡ | 100 | 100 | 900 |

Let F(X) be the ordered pair of scores with the subscript counted and omitted. The 7,927 whole verses give 7,172 distinct F values. Exactly 616 values belong to two verses each. We examine both orientations of each such pair. Across the corpus there are 137,554 − 7,927 = 129,627 proper opening positions.

## Eligibility rules

**1. Pair.** Take distinct complete verses V and W with F(V) = F(W). Require that no third whole verse has this pair of scores.

**2. Opening.** Take a verse U strictly earlier than V in the same book and chapter. Take the first k words of U, where 1 ≤ k < length(U). Call this opening P.

**3. Anchor.** Require at least one whole verse A anywhere in the corpus with F(A) = F(V) − F(P). A may coincide with another passage. Save every qualifying A and count the key (U, k, V, W) once.

**4. Chapter test.** Reject the key if any proper opening earlier than W in W’s own chapter has the same pair of scores as P. An equal score is enough to reject it, even if the words differ.

**5. Lexical test.** Intersect verb lemmas in P with those in W. Record whether the set is nonempty, whether it contains a lemma with at most 15 corpus tokens, and whether it contains γεύομαι. Repetition within one passage does not add another hit to that key.

---

<!-- 04  /  Results and sensitivity -->

# The count changes with the question

The main rule yields 40,219 keys from 612 unordered pairs of whole verses. The table changes one counting convention or restriction at a time. Each outcome column counts cases with at least one qualifying verb. A case can appear in all three columns.

| Counting rule or restriction | Cases | Any verb | Rare | Taste |
|---|---:|---:|---:|---:|
| All eligible cutoffs | 40,219 | 3,627 | 5 | 1 |
| Exclude U = W | 40,206 | 3,614 | 5 | 1 |
| Each eligible anchor counted separately | 47,376 | 4,292 | 5 | 1 |
| Pool cutoffs within each (U, V, W) | 16,642 | 1,590 | 4 | 1 |
| Pool all openings within each (V, W) | 1,160 | 457 | 4 | 1 |
| U and W in different books | 37,018 | 3,038 | 3 | 1 |
| Four words in P and twelve in W | 426 | 18 | 2 | 1 |
| John 1:1 among the anchors | 7 | 1 | 1 | 1 |
| P and V triangular at weight ten | 6 | 2 | 1 | 1 |
| John 1:1 and both triangles | 1 | 1 | 1 | 1 |

For a pooled row, any qualifying cutoff gives the group a hit. The two triangle tests use the positive-integer criterion that 8n + 1 be a perfect square. No particular triangular order is required.

## Why 3,627 needs a qualification

The original rule allows U to equal W. For example, Matthew 25:16 supplies both the opening and the alternative whole verse when V is Matthew 25:46 and A is Mark 4:40. The opening word is already inside the passage it is compared with. All thirteen such openings contain a verb, guaranteeing a match.

Excluding those rows changes the common-verb count from 3,627 to 3,614. The original count happened to equal John 1:1’s score under one convention. That equality fails a simple restriction to distinct passages. For claims about vocabulary shared across passages, **3,614 of 40,206** is the more informative figure.

## A change of comparison partner

Holding the 40,219 openings fixed but comparing each with V instead of W gives 5,255 shared-verb cases, 66 rare cases and zero γεύομαι cases. U and V always share a chapter by design. Proximity and repeated subject matter make these two comparison partners systematically different.

---

<!-- 05  /  The rare cases -->

# Five rows, four passage combinations

The rare threshold uses corpus token frequency. A verb with exactly 15 occurrences qualifies. The five rows below list each opening, its length k, the selected candidate V, the alternative W, the shared verb and its frequency across the 27 books.

<!-- table: rare -->

Acts 15:1 contributes twice because both the four-word and five-word openings pass. Counting once per ordered pair of candidates leaves four matches in 1,160 pairs. Only the final row links the two passages through γεύομαι.

## Holding John 1:1 fixed

The earlier Greek gap search [2] yielded 34 openings paired with later verses under both scoring rules for this anchor. Requiring exactly two whole-verse candidates and a chapter test that separates them leaves seven. Here P and V show the counted scores.

<!-- table: john -->

The two Luke openings worth 62 come from different verses. Their shared candidate pair illustrates why seven rows need not describe seven independent tests. The only row with a shared verb is also the only one satisfying both counted triangle tests. Imposing both constraints leaves no second John case for estimating a background rate.

## How common is “taste”?

The fifteen occurrences span eight books. Matthew 16:28, Mark 9:1 and Luke 9:27 are parallel sayings. Hebrews 6:4–5 contains two adjacent uses. These dependencies matter when choosing a comparison model. The supplement lists all fifteen forms, positions and verse totals.

---

<!-- 06  /  Interpretation and replication -->

# What can the frequencies tell us?

If a researcher declared γεύομαι in advance and sampled two distinct whole verses uniformly, 105 of 31,414,701 possible unordered pairs would contain the verb in both verses. That fraction describes a hypothetical draw. Our comparison used a selected opening, a numerical collision and a chapter constraint. The target verb was noticed afterward.

The observed rare-match rate is 5/40,219, or 0.0124%. Pooling by candidate pair gives 4/1,160, or 0.345%. Fixing John gives one match among seven rows. Each fraction is exact for its rule. None measures the probability of authorial intent or the chance that some striking pattern would emerge from an open-ended search.

## Conclusion

The chapter rule separates the two candidate verses on this edition. Their identical response to the iota rule follows from their letter counts. The shared verb survives the distinct-passage control, while the equality between the aggregate count and John’s score does not. These are separable claims that a reader can check from the ledgers.

## A prospective test

A follow-up could freeze the corpus revision, exclude self-comparisons, specify the rarity threshold independently, pool by candidate pair and declare a single statistic before opening a held-out corpus. The protocol should preserve dependence within books and address parallel texts. Reanalyzing the already inspected New Testament cannot supply that holdout.

## Replication and attribution

Run **python verify.py** from the extracted supplement with Python 3.10 or later. The quick recount reads verb headwords from the word ledger. The full checks rebuild the cases, compare reference files and verify a separate enumeration based on the symmetric difference of earlier opening scores. The implementations share one corpus. The source option checks all 27 book digests and reconstructs both ledgers.

The study is an exploratory preprint. Matthew Scott Gibson developed the research question. ChatGPT assisted with analysis, implementation, writing and verification. The material is offered for independent replication. See RIGHTS.md for software, data and font terms.

## References and data

[1] Gibson, M. S. (2026). The Shadow and the Source. Lattice projections and recoverability, version 1.1. [Project and preprint](https://github.com/ultranetcommand-neo/logos-invariant/tree/main/research/shadow-and-source)

[2] Gibson, M. S. (2026). Inside the Logos Invariant. [Computational supplement](https://doi.org/10.5281/zenodo.25332606) and [Greek gap analysis](https://github.com/ultranetcommand-neo/logos-invariant/tree/1f134358c79694a3d7091a8ed9518193d1cdcc66/textual/greek-gap).

[3] Holmes, M. W., ed. (2010). The Greek New Testament, SBL Edition. Society of Biblical Literature and Logos Bible Software. [Text and licensing](https://github.com/Faithlife/SBLGNT)

[4] Tauber, J. K., ed. (2017). MorphGNT, SBLGNT Edition, version 6.12. [Dataset](https://doi.org/10.5281/zenodo.376200) and [pinned revision](https://github.com/morphgnt/sblgnt/tree/aaed91e57c8e4a8dc9a2383e129ca5e75fe6393d).
