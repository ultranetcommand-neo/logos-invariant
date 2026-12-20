# Historical foundations

The following original papers were consulted for this study. Their claims are paraphrased. The connection to the finite reconstruction problems is the present study's interpretation.

## Claude E. Shannon (1948)

C. E. Shannon, “A Mathematical Theory of Communication,” Bell System Technical Journal 27, 379–423 and 623–656. [Original paper (Harvard-hosted reprint)](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf). Part I, §12, Fig. 8 and Theorem 10 (PDF p. 20) treat equivocation and an auxiliary correction channel. A channel with capacity equal to the conditional entropy rate can correct all but an arbitrarily small fraction of errors with suitable coding. A lower capacity cannot. This is an asymptotic communication result, rather than a guarantee of exact one-shot recovery. For the finite deterministic model here, the separate entropy and prefix-code arguments in THEOREMS.md establish the exact statements we need. Greek grammar, the direction bit of a cycle, and the gold-edge count are examples of supplemental evidence. A correction channel can carry just the target information when the goal is narrower than full reconstruction.

## Rolf Landauer (1961)

R. Landauer, “Irreversibility and Heat Generation in the Computing Process,” IBM Journal of Research and Development 5(3), 183–191. [DOI 10.1147/rd.53.0183](https://doi.org/10.1147/rd.53.0183); [original text, university-hosted reprint](https://www.cpt.univ-mrs.fr/~verga/pdfs/Landauer-1961uq.pdf), §§3–4. A device is logically irreversible when its output does not uniquely specify its input. This is precisely non-injectivity of a fully specified logical state transition. An observation with a multiple-element fiber has the same mathematical property, but reading a lossy projection while retaining the source is not necessarily thermodynamic erasure. For ideal resetting of an equiprobable bit in contact with a bath at T, the conventional bound is k_B T ln 2 = about 2.871×10⁻²¹ J at 300 K. Correlations, bias, and the physical implementation matter. We do not equate that lower bound with CPU energy, queries, entropy of a target, file deletion, or measured computational cost. No energy measurements were made in this study.

## John Archibald Wheeler (1989 workshop; 1990 publication)

J. A. Wheeler, “Information, Physics, Quantum: The Search for Links,” in W. H. Zurek (ed.), Complexity, Entropy, and the Physics of Information, Addison-Wesley (1990), pp. 309–336. [Original chapter scan](https://scienceplusplus.org/visions/assets/Wheeler1989.pdf), especially pp. 315–317. Wheeler discusses the ordinary fixed-word and surprise variants of Twenty Questions in motivating his view of quantum observation. In the surprise variant the answers are constructed subject to consistency rather than read from a preselected word. The distinction inspires a useful comparison between an auditor of a fixed source and an unconstrained generator supplying plausible completions of a partial receipt. The comparison is an analogy, not a derivation of LLM hallucinations or quantum mechanics. Our adaptive-query optimality follows from finite decision trees, not Wheeler's physical interpretation.

## Coding reference

D. A. Huffman, “A Method for the Construction of Minimum-Redundancy Codes,” Proceedings of the IRE 40(9), 1098–1101 (1952), [DOI 10.1109/JRPROC.1952.273898](https://doi.org/10.1109/JRPROC.1952.273898). Standard optimal binary prefix coding underlies the unrestricted mean in the exact ledger. The depth-limited code calculation here enumerates possible leaf allocations.
