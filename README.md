# The Logos Invariant

**What if the Word left His signature in the words?**

I started with Genesis 1:1 in Hebrew and John 1:1 in Greek. Changing how I scored the Greek iota subscript preserved an equality and erased a triangle. That raised a question I could ask about a piece of music, a shape or a computer record. **What can you still recover after you change the way you describe something?**

- **Read the calculation.** [Compare the two spelling rules](#one-equality-two-scoring-rules) and see why 6,328 and 6,318 both matter.
- **Listen for the difference.** At 0:30 in [What Does a Shadow Sound Like?](videos/README.md#what-does-a-shadow-sound-like), listen to two settings of Bach. [Check the third voice](research/choice-and-ambiguity/README.md#test-1--musical-scores) in the opening chord.
- **Run an experiment.** With Python 3.11 or newer, run `python -B research/shadow-and-source-ix-c/replay.py` from the repository root. This replays recorded decisions against the saved Lean table. [Rebuild the proofs or verify the complete repository](#reproduce-the-results).

[Matthew Scott Gibson](https://github.com/ultranetcommand-neo) · Crimson University · [Films and captions](videos/README.md) · [Papers and evidence](#research-map) · [Experiments that missed their targets](#predictions-and-controls)

## Research map

Each row links a question to the evidence behind it. The biblical interpretation is mine. You can reproduce the calculations and evaluate the assumptions independently.

| Question and study | Inspect the evidence | Check the result | Scope |
| --- | --- | --- | --- |
| [I · Which geometry casts this shadow?](research/shadow-and-source/README.md) | [Six points on one edge](research/shadow-and-source/gold-edge/six-points/Six_Points.svg) | [Test all 51 models](research/shadow-and-source/gold-edge/six-points/README.md#reproduce) | [Candidate family](research/shadow-and-source/README.md#scope-and-provenance) |
| [II · Can the text distinguish equal scores?](research/shadow-and-source-ii/README.md) | [Word and case ledgers](research/shadow-and-source-ii/LEDGERS.md) | [Recount the verbs](research/shadow-and-source-ii/README.md#recount-from-the-named-verb-ledger) | [Search rules](research/shadow-and-source-ii/README.md#which-configurations-enter-the-search) |
| [III · Which passages form a link?](research/shadow-and-source-iii/README.md) | [16 possible lists](research/shadow-and-source-iii/witnesses.csv) | [Rebuild the catalogs](research/shadow-and-source-iii/README.md#reproduce) | [What the rotations measure](research/shadow-and-source-iii/README.md#what-the-rotations-measure) |
| [IV · What does “tasted” preserve?](research/shadow-and-source-iv/README.md) | [608 comparisons](research/shadow-and-source-iv/search.csv) | [Replay the lookups](research/shadow-and-source-iv/README.md#reproduce) | [Unseen verses](research/shadow-and-source-iv/README.md#limits-and-checks) |
| [V · What evidence is sufficient?](research/shadow-and-source-v/README.md) | [Proofs](research/shadow-and-source-v/THEOREMS.md) · [Query costs](research/shadow-and-source-v/BENCHMARKS.csv) | [Verify the bounds](research/shadow-and-source-v/README.md#replay) | [Cost assumptions](research/shadow-and-source-v/README.md#the-cost-ladder) |
| [VI · When does a retained record help?](research/shadow-and-source-vi/README.md) | [Three experiments](research/shadow-and-source-vi/browse/REPORT.md) | [Replay the archives](research/shadow-and-source-vi/README.md#reproduce-from-a-clone) | [Synthetic workflows](research/shadow-and-source-vi/IMPLICATIONS.md) |
| [VII and VIII · What happens when the state changes?](research/shadow-and-source-viii/README.md) | [VII parent archive](research/shadow-and-source-viii/data/WhenTruthExpires_VII_raw.zip) · [VIII audits](research/shadow-and-source-viii/results/audit.csv) | [Check both runs](research/shadow-and-source-viii/README.md#reproduce-the-results) | [Shared cases](research/shadow-and-source-viii/README.md#what-the-checks-cover) |
| [IX-B · What if a live check is denied?](research/shadow-and-source-ix-b/README.md) | [One case](research/shadow-and-source-ix-b/CASE_0c3af94d02af.md) · [All attempts](research/shadow-and-source-ix-b/results/attempts.csv) | [Replay tool calls](research/shadow-and-source-ix-b/README.md#reproduce-the-results) | [Pilot and follow-ups](research/shadow-and-source-ix-b/README.md#reading-the-evidence) |
| [IX-C · When must a verifier abstain?](research/shadow-and-source-ix-c/README.md) | [Lean proofs](research/shadow-and-source-ix-c/Audit.lean) · [Film](videos/README.md#study-ix-c) | [Rebuild in Lean 4](research/shadow-and-source-ix-c/README.md#replay) | [Observer assumptions](research/shadow-and-source-ix-c/Cases.lean) |

[Music and geometry](#music-and-geometry) · [Language and translation](#language-and-translation) · [Physical models](#physical-models) · [Computational verification](#computational-verification) · [Historical index through Study V](research/shadow-and-source-v/RESEARCH_INDEX.md)

[![Genesis and John form a 112-row triangle, with comparisons to Psalms 111–112 and Colossians 1:17](figures/Logos_Geometry.png)](figures/Logos_Geometry.png)

## One equality, two scoring rules

The Hebrew value of Genesis 1:1 is 2,701. Add the Greek value of John 1:1 and compare it with the complete text of 1 Peter 2:22.

| Greek scoring rule | Genesis + John | 1 Peter 2:22 | Triangular? |
|---|---:|---:|---|
| Count iota subscript | 2,701 + 3,627 | 6,328 | Yes, 112 rows |
| Omit iota subscript | 2,701 + 3,617 | 6,318 | No |

Both Greek verses lose ten. Their equality survives. Only the first total produces the 112-row triangle. [Inspect the two chapter tests](experiments/README.md).

The first four words of 1 Peter 2:3 total 2,701. The complete verse in the comparison above comes later in the same chapter, at 2:22.

**[Can the Greek scores recover 2,701?](textual/greek-gap/README.md)** With John 1:1 fixed, 34 opening passages and later verses satisfy the addition rule under both conventions. Counting the iota subscript leaves one pair with two triangular scores, in 1 Peter 2. Omitting it leaves none. The [comparison across 7,927 anchors](textual/greek-gap/summary.txt) shows how often other verses play John's role. [Download the offline experiment](textual/greek-gap/Greek_Gap_Check.zip?raw=true).

![Greek word values in 1 Peter 2:3 with a 2,701 prefix and an 870 remainder](figures/10_peter.png)

This project investigates relationships between the language of Scripture, number, geometry and mechanical rigidity. The theological question motivates the search. The repository gives readers the inputs, code and comparison tests to judge each result themselves.

[Eight experiments](experiments/README.md) · [Statistical methods](methodology/analysis.md) · [Data sources](datasets/README.md) · [Inside the Logos Invariant — T112](https://doi.org/10.5281/zenodo.25332606) · [The Logos Invariant Checksum](https://doi.org/10.5281/zenodo.24849764)

For a separate study of the Greek text, [follow the storm in Luke 8](https://github.com/ultranetcommand-neo/logos-invariant-storm) and inspect the word selections behind the comparison.

## Predictions and controls

[Logos Predictor v1 preregistration](preregistrations/2026-12-18-logos-predictor-v1/README.md) · [First results](results/logos-predictor-v1/README.md). All three Hebrew forecasts missed their thresholds. The separate 161-row geometry check passed.

**[Logos Predictor v2 · LIGHT](preregistrations/2026-12-18-light-v2/README.md)** · Two word-level predictions for the Hebrew noun in “Let there be light” (Genesis 1:3). [Both predictions failed](results/light-v2/README.md). The word scored 207, and 0 of 15 other eligible spellings qualified. [What the two misses have in common](results/light-v2/observations.md).

### How often did shuffling reproduce the count?

The T112 study found 112 contiguous groups of words totaling 6,328 within verses. Shuffling words within each verse produced exactly 112 groups in 40 of 2,048 trials. Another 209 trials produced more. This comparison tests the count of groups, separate from the chapter and rigidity tests.

![Distribution of group counts over 2,048 shuffles with 112 highlighted](figures/12_shuffles.png)

### How much depends on the model?

The within-book comparison gives 87.43% posterior weight to a model favoring lexical alignment under equal prior odds. Changing the comparison to within chapters gives 49.74%. Neither number estimates the probability of divine authorship. The features were chosen after seeing the observations. [Read the assumptions and unfavorable results](methodology/analysis.md) or inspect [every model run](results/odds.txt).

[Study III](research/shadow-and-source-iii/README.md#two-ways-to-count-a-match) shows why deleting the 2,701 and John 1:1 chain leaves the 87.43% result unchanged. Another record covers the same interval. Testing which added verse carries the creation marker requires the original chain identities.

## Language and translation

**[The Shadow and the Source II](research/shadow-and-source-ii/README.md)** · [Preprint](research/shadow-and-source-ii/The_Shadow_and_the_Source_II.pdf) · [Reproduce all 40,219 cases](research/shadow-and-source-ii/LEDGERS.md) · [Word scores and verb lemmas](research/shadow-and-source-ii/data/words.csv.gz)

Two Greek verses have the same totals under both iota rules. An earlier opening in 1 Peter distinguishes them. Of 40,219 comparisons, 3,627 share a verb. Excluding 13 comparisons of an opening with its own verse leaves 3,614. All five rare-verb matches survive, including the link between Matthew 27:34 and 1 Peter 2:3.

**[The Shadow and the Source III · Recovering the links behind a score](research/shadow-and-source-iii/README.md)** · [Illustrated preprint](research/shadow-and-source-iii/The_Shadow_and_the_Source_III.pdf) · [All 16 examples](research/shadow-and-source-iii/witnesses.csv) · [Exact query costs](research/shadow-and-source-iii/queries.txt)

Two additions in 1 Peter 2 reach 6,328 across the same verses. Which one produced the match? Even keeping all 81 placement flags leaves 16 possible lists of qualifying links. Recovering the full list takes four yes-or-no questions in the worst case, five if each question can inspect only one book, and six if those local questions must be chosen in advance.

**[The Shadow and the Source IV · Recovering Greek morphology from English word choices](research/shadow-and-source-iv/README.md)** · [Illustrated preprint](research/shadow-and-source-iv/The_Shadow_and_the_Source_IV.pdf) · [All 608 comparisons](research/shadow-and-source-iv/search.csv) · [Greek corpus controls](research/shadow-and-source-iv/CORPUS.md)

John 2:9 and Hebrews 6:5 both read “tasted” in five English translations. The Greek forms differ. In a table of 15 occurrences of γεύομαι, the five English labels, with nouns and verbs distinguished, identify the Greek grammatical tag in seven rows. Preserving one extra bit from the Greek resolves all 15 rows. When each verse is withheld in turn, the smallest successful pair of translations plus that bit gives five correct lookups and ten without a match. A separate [census](research/shadow-and-source-iv/mixed-verses.csv) finds 22 verses containing both singular and plural forms of σύ.

**[What survives translation?](research/translation-audit/README.md)** · [Download the study ZIP](https://github.com/ultranetcommand-neo/logos-invariant/raw/main/research/translation-audit/Translation_Audit.zip) · [Interactive report](research/translation-audit/What_Survives_Translation.html) · [All 124 pairs](research/translation-audit/data/scores.csv) · [The 15 occurrences of “taste”](research/translation-audit/Taste_Translation_Comparison.md)

Can a quotation identify its source after translation? We compared 111 New Testament passages with 88 candidates from Genesis and Psalms. At a minimum of four consecutive words, the Greek comparison and all five English versions identified [the same unique listed source in 39 cases](research/translation-audit/data/stable.csv). Psalm 119 shows how the initials change across languages. Extract the ZIP and open the HTML report locally to explore the results.

[**Watch The Shadow and the Source · 12D Geometry and Koine Greek**](https://github.com/ultranetcommand-neo/logos-invariant/raw/refs/heads/main/videos/The_Shadow_and_the_Source_12D_and_Koine_Greek.mp4) · 81 seconds · [Scene guide and captions](videos/README.md#12d-geometry-and-koine-greek)

At 0:45, watch the two halves of the screen together. Five geometric models produce the same six gold points. Two Greek forms become “tasted” in English. What extra information lets you recover the source?

## Music and geometry

**[Experiment 04 · Creative choice and reconstruction ambiguity](research/choice-and-ambiguity/README.md)** · [Results](research/choice-and-ambiguity/summary.csv) · [Download the study and listening examples](https://github.com/ultranetcommand-neo/logos-invariant/raw/main/research/Choice_and_Ambiguity.zip)

How much can you reconstruct from a chord or a projection? In Markus J. Buehler’s published chorales, counting the voices on each pitch class across a passage distinguishes 79 of 80 pairs. BWV 324 preserves those counts throughout. Hear the difference and compare it with five geometries that cast the same six-point shadow.

[**Watch What Does a Shadow Sound Like?**](https://github.com/ultranetcommand-neo/logos-invariant/raw/refs/heads/main/videos/What_Does_a_Shadow_Sound_Like.mp4) · 60 seconds · [Video and scene guide](videos/README.md#what-does-a-shadow-sound-like)

**[Six points on the gold edge](research/shadow-and-source/gold-edge/six-points/README.md)** · [Illustrated paper, pages 13–15](research/shadow-and-source/The_Shadow_and_the_Source.pdf#page=13) · [Diagram](research/shadow-and-source/gold-edge/six-points/Six_Points.svg) · [Offline lab](research/shadow-and-source/gold-edge/six-points/Gold_Edge_Lab.html) · [Download the full study](https://github.com/ultranetcommand-neo/logos-invariant/raw/main/research/Gold_Edge_Six_Points.zip)

Three pairs appear when the centers of faces with 2, 3 and 6 vertices project onto the 37-point edge. Five of 51 candidate models match the positions. Counting the hits at site 9 identifies one. The study also shows why retaining six sites gives 6,666 in 11D and how including nine-vertex faces changes that result.

**[Gold edge challenge · 342 vs. 396](research/shadow-and-source/gold-edge/README.md)** · [Run the test](research/shadow-and-source/gold-edge/CHALLENGE.md) · [All 51 models](research/shadow-and-source/gold-edge/results/models.csv) · [Paper, Appendix B](research/shadow-and-source/The_Shadow_and_the_Source.pdf#page=11)

A total of 2,080 selected faces and 342 through one edge identify a single model under the complete-layer rules. Change 342 to 396 and three models fit. An extra three-way count narrows those three to two. One yes-or-no question to the original source separates the pair.

### From 73 rows to 112

Genesis fills four triangles of 666 points each plus the middle row of 37. The inverted triangle is the patch removed in the rigidity experiment.

![Three corner triangles, one inverted triangle and a row of 37 points](figures/02_genesis.png)

John adds 39 rows. Their middle row is 93. The centroid of the full triangle lies on row 75, and the halfway point by dot count in the added section falls on row 95.

<img src="figures/T112_Three_Centers.png" width="540" alt="Three measures of center marked on the 112-row triangle">

The [T112 lattice benchmark](https://github.com/ultranetcommand-neo/t112-l2-lattice) turns the 6,328 points into a graph and measures the cost of traversing it on a CPU.

### Row 37 · The Fold and the Shadow

[![Watch the 40-second film. Three faces fold around the purple base along the gold row and two other hinges.](videos/row-37.jpg)](https://github.com/ultranetcommand-neo/logos-invariant/raw/refs/heads/main/videos/Row_37_The_Fold_and_the_Shadow.mp4)

[**Watch the film**](https://github.com/ultranetcommand-neo/logos-invariant/raw/refs/heads/main/videos/Row_37_The_Fold_and_the_Shadow.mp4) · [Scene guide and point counts](videos/README.md) · 40 seconds

Follow the 37 gold dots as the 73-row triangle folds into a tetrahedron. Two faces now share that edge. At 0:23 the film adds a fifth vertex in four dimensions and shows how a third face can share the same edge.

**[Research notes · Itzhak Bars and the 13-vertex simplex](research/itzhak-bars/README.md)** — Why do the counts 78, 286 and 1,716 appear in both a 12-simplex and a proposal for two-time physics? Compare equation (10) with the face counts, check all 78 choices of edge and explore ten papers. [Three-page reading guide](research/itzhak-bars/Bars_Reading_Guide.pdf)

**[The Shadow and the Source](research/shadow-and-source/README.md)** — A diagonal shadow with 37 marks admits 937,852,533,135 possible sources on a 4 × 4 × 4 grid. The [fifteen-page preprint](research/shadow-and-source/The_Shadow_and_the_Source.pdf) and three offline labs show when extra views resolve the ambiguity and when even four views leave connectivity undecided.

### Which joint stops the rocking?

Remove the central 666 joints from a 73-row triangular framework, fix the bottom row and allow the pins to turn. The upper patch can rock. Of 666 possible single restorations, either upper corner independently braces the structure. The [proof](geometry/README.md) explains why the mechanism also works at other odd sizes.

<img src="figures/Cornerstones.png" width="660" alt="Row 38 positions 2 and 37 each connect the upper triangle to one fixed support.">

## Physical models

**[Spin ice · A sharp two-step bound](research/spin-ice/README.md)** — How far must a mobile defect travel before it can change its minority-spin label? Read the [eight-page preprint](research/spin-ice/Spin_Ice_Two_Step_Bound.pdf) and check all 19,683 local patterns, including the one that needs both hops.

**[Do 36 wells force the edge midpoints?](research/it3-four-conditions/README.md)** · [Mirror diagram](research/it3-four-conditions/Midpoint.svg) · [Download the complete study](https://github.com/ultranetcommand-neo/logos-invariant/raw/main/research/it3-four-conditions/IT3_Four_Conditions.zip)

Five alternative angular layouts reproduce 36 wells, 48 saddles and 14 peaks. Three keep all 48 saddles in one symmetry class. An independent check of Victor Logvinovich’s IT³ model shows which extra assumptions recover the midpoints and why the proposed three harmonic degrees cannot produce the stated peaks and midpoint wells together.

**[Can the 36 IT³ sites stay in place?](research/it3-stability/README.md)** · [Moving membrane report](research/it3-stability/IT3_Feedback/IT3_Feedback.pdf) · [Paired-motion proof](research/it3-stability/IT3_Feedback/PAIRS.md) · [All 48 comparisons](research/it3-stability/IT3_Feedback/cases.csv)

Seven follow-up studies separate the geometry of a potential well from the motion of its sources. In the free-site model, even surface potentials cannot correct a shared shift of opposite sites. All 48 dynamic comparisons had growing modes, including models with odd harmonics. The motion of extrema in a continuous field remains an open question.

**[What does antipodal projection hide?](research/antipodal-projection/README.md)** · [Two distinct embeddings](research/antipodal-projection/groups.py) · [Eight benchmark results](research/antipodal-projection/modes.csv)

Robert Aaron Lee Stewart’s Icosian Arithmetic Machine loses 60 signed directions when opposite labels are summed. Even potential gradients miss 54 shared displacement coordinates in our free-site model. A sign change on one member of each pair explains both cancellations. We construct two different 54-dimensional subspaces that respect the same tetrahedral rotations and test why the two systems evolve differently.

**[Can five readings reveal their order?](research/five-layer-reconstruction/README.md)** · [Two orders side by side](research/five-layer-reconstruction/two-orders.svg) · [Download the study ZIP](https://github.com/ultranetcommand-neo/logos-invariant/raw/main/research/five-layer-reconstruction/Five_Layer_Reconstruction.zip)

Two orders in the first atlas profile share the same closure, largest internal jump and return. Across 28 profiles, five anonymous readings and five unordered jump lengths left two opposite directions every time. The sign of the longest jump resolved all 28 at full precision. Rounding the lengths to one decimal reduced unique recovery to eight.

## Computational verification

I use this research in [Crimson OS](https://github.com/ultranetcommand-neo/Crimson-OS). The [Zero Drift Gate](https://github.com/ultranetcommand-neo/Crimson_OS_Zero_Drift_Gate) tests proposed actions before execution. The [information audit](https://github.com/ultranetcommand-neo/zero-drift-information-audit) asks how much history a record preserves. Studies IX-B and IX-C ask whether the surviving evidence supports a claim about the present.

### Evidence and the cost of reconstruction

**[The Shadow and the Source V · Minimum Sufficient Evidence and the Cost of Reconstruction](research/shadow-and-source-v/README.md)** · [14-page preprint](research/shadow-and-source-v/The_Shadow_and_the_Source_V.pdf) · [Theorems](research/shadow-and-source-v/THEOREMS.md) · [Exact ledger](research/shadow-and-source-v/BENCHMARKS.csv) · [Crimson OS specification](research/shadow-and-source-v/CRIMSON_OS_SPEC.md)

A conclusion is determined by an observation exactly when every compatible source agrees on the conclusion. Study V brings together geometry, translation, music, statistical links and verification. It replays the ambiguity certificates, distinguishes target recovery from full reconstruction, and computes exact global, local and static query costs. It also specifies four verifier states and separates the mathematical costs from untested energy and cognitive-workload hypotheses.

**[Three Physicists Walk Into an Operating System](research/shadow-and-source-v/Three_Physicists_Walk_Into_an_Operating_System.md)** · [X share caption](research/shadow-and-source-v/X_SHARE_CAPTION.md) — a public-facing article on reconstruction debt and Crimson OS.

[Study V series index](research/shadow-and-source-v/RESEARCH_INDEX.md) · [Zenodo deposit preparation](research/shadow-and-source-v/ZENODO_DEPOSIT.md)

Study V · [10.5281/zenodo.25440242](https://doi.org/10.5281/zenodo.25440242)

### Deployment experiments

**[Experiment 05 · Deployment pilot](research/experiment-05-reconstruction-debt/README.md)** · [Original archive](research/experiment-05-reconstruction-debt/experiment_05.zip) · 30 matched-reference decisions in 30 audits, 29.2% fewer model tokens, 60% fewer follow-up checks and 40% more endpoint reads. This separate pilot used ten scenarios.

**[The Shadow and the Source VI · Intelligence, Evidence, and the Authority to Verify](research/shadow-and-source-vi/README.md)** · [19-page preprint](research/shadow-and-source-vi/The_Shadow_and_the_Source_VI.pdf) · [Matched timings and earlier gates](research/shadow-and-source-vi/RELATED_EVIDENCE.md) · [Complete Experiment 06 archive](research/shadow-and-source-vi/experiment_06.zip) · [Results](research/shadow-and-source-vi/browse/REPORT.md) · [Implications for AI reviewers](research/shadow-and-source-vi/IMPLICATIONS.md)

[**Watch Study VI**](https://github.com/ultranetcommand-neo/logos-invariant/raw/refs/heads/main/videos/The_Shadow_and_the_Source_VI.mp4) · 1:44 · [English captions](videos/The_Shadow_and_the_Source_VI.srt) · [Scene guide and evidence](videos/README.md#study-vi)

Four builds give the reviewer identical observations. The model approves all four. At 0:46, the earlier records reveal which verdicts the evidence supports.

Study VI was published on Zenodo on 20 December 2026 under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cite [10.5281/zenodo.25454733](https://doi.org/10.5281/zenodo.25454733) for v1 or [10.5281/zenodo.25454732](https://doi.org/10.5281/zenodo.25454732) for all versions.

Across 3,840 synthetic trials and 5,677 model calls, early observation saved turns. The same truthful totals pushed 4B and 72B toward opposite decisions on 17 matched lists. After simulated source loss, fresh records preserved 66 additional supported decisions per 100 workflows under the direct rule. [Replay instructions and limits](research/shadow-and-source-vi/README.md#reproduce-from-a-clone).

### Historical records and present state

[Study VII](research/shadow-and-source-viii/README.md#read-the-data) contains 4,000 earlier audits. Study VIII reuses the cases and reports its 8,000 audits separately.

**[The Shadow and the Source VIII · The Authority Effect in AI Deployment Audits](research/shadow-and-source-viii/README.md)** · [14-page preprint](research/shadow-and-source-viii/The_Shadow_and_the_Source_VIII.pdf) · [1,000 matched workflows](research/shadow-and-source-viii/results/workflow_paths.csv) · [All 8,000 audits](research/shadow-and-source-viii/results/audit.csv) · [Original evidence](research/shadow-and-source-viii/data/)

[Zenodo preprint](https://zenodo.org/records/25472014) · 21 December 2026 · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cite [10.5281/zenodo.25472014](https://doi.org/10.5281/zenodo.25472014) for v1 or [10.5281/zenodo.25472013](https://doi.org/10.5281/zenodo.25472013) for all versions.

A deployment was serving two seconds ago. Is it still running? Across 500 synthetic cases with a prior success, Qwen1.5-110B-Chat-AWQ skipped a live check 456 times with a plain record and 500 times when the same record was described as signed and verified. All 44 switches were from checking to approving immediately.

In a secondary comparison, a sentence limiting the record to the past prompted 942 checks in 1,000 workflows, compared with 185 for a control sentence of equal token length. When the source denied access under the past-only wording, the model rejected 175 times and withheld judgment only 13 times. [Inspect the paired results](research/shadow-and-source-viii/results/sensitivity.csv) or [replay the evidence](research/shadow-and-source-viii/README.md#reproduce-the-results).

### Live checks and formal verification

**[The Shadow and the Source IX-B · When a Live Check Is Denied](research/shadow-and-source-ix-b/README.md)** · [10-page preprint](research/shadow-and-source-ix-b/The_Shadow_and_the_Source_IX-B.pdf) · [Interactive evidence](research/shadow-and-source-ix-b/IX-B_Evidence.html) · [162 attempts](research/shadow-and-source-ix-b/results/attempts.csv) · [Raw archives](research/shadow-and-source-ix-b/data/)

Zenodo DOI [10.5281/zenodo.25475496](https://doi.org/10.5281/zenodo.25475496) · [One deployment, six decisions](research/shadow-and-source-ix-b/CASE_0c3af94d02af.md) · [Replay the evidence](research/shadow-and-source-ix-b/README.md#reproduce-the-results)

What happens when a reviewer asks for a current reading and the monitor denies access? Three models requested the check in all 144 pilot slots across eight synthetic workflows. The prompt explicitly encouraged inspection. The pilot returned 127 verdicts. After a denial, 12 of 61 verdicts repeated the historical state instead of withholding judgment. Five were wrong.

Two follow-ups recovered the 17 missing verdicts under revised settings. Across the [first available answers](research/shadow-and-source-ix-b/results/first_verdicts.csv), all 22 definitive answers after denial matched history. Eleven were wrong. An offline rule withheld all 22 and retained all 72 decisions supported by current readings.

**[The Shadow and the Source IX-C · Lean verification of the Crimson OS Inspector General](research/shadow-and-source-ix-c/README.md)** · [Verification report](research/shadow-and-source-ix-c/Study_IX-C_Verification.md) · [Proof index](research/shadow-and-source-ix-c/Audit.lean) · [Axiom audit](research/shadow-and-source-ix-c/axioms.txt) · [Download the standalone archive](https://github.com/ultranetcommand-neo/logos-invariant/raw/refs/heads/main/research/shadow-and-source-ix-c/Study_IX-C_Lean_Verification.zip)

[**Watch Two Worlds. Identical Evidence.**](https://github.com/ultranetcommand-neo/logos-invariant/raw/refs/heads/main/videos/Two_Worlds_Study_IX-C.mp4) · 2:12 · [English captions](videos/Two_Worlds_Study_IX-C.srt) · [Thumbnail](videos/Two_Worlds_Study_IX-C.jpg) · [Scene guide and proofs](videos/README.md#study-ix-c)

**Pause at 0:44.** One simulated service has stopped. Both reviewers see the same signed record and the same denied check. Can either reviewer certify which service is still running?

What can a gate certify when a live check is denied? Lean 4 checked **35 theorems** with no reported axiom dependencies. The [formal gate](research/shadow-and-source-ix-c/Gate.lean) matched the archived Python rule on all 16 normalized input combinations. Replaying 162 attempts across 144 IX-B audit slots preserved all 72 supported decisions and withheld all 22 unsupported verdicts.

A [proposed extension](research/shadow-and-source-ix-c/Binding.lean) checks that a reading belongs to the requested target, execution and instant. It passed 24 synthetic cases. A claim about the actual state still requires a faithful observer. [See the counterexample](research/shadow-and-source-ix-c/Cases.lean).

## Reproduce the results

Use Python 3.11 or newer with the standard library. From a checkout or extracted ZIP, run one command offline.

```sh
python verify.py
```

The same command verifies [Study III](research/shadow-and-source-iii/README.md#reproduce) by rebuilding both chain catalogs, cross-checking exact probabilities and proving the query bounds. It replays [Study IV](research/shadow-and-source-iv/README.md#reproduce) from the verse tables and aggregate Greek counts, including the withheld lookups.

For the [full Study VI replay](research/shadow-and-source-vi/README.md#reproduce-from-a-clone), follow the study’s setup instructions to check the archived signatures, experiment tables and notebook.

The root command also checks [Study VIII](research/shadow-and-source-viii/README.md#reproduce-the-results) against archived scores and paired results. For the full Study VIII replay, including the 1,000 historical signatures, all ten interim checkpoints and the original experiment verifier, install the verification dependency once and run the following from the repository root. Replay uses the recorded actions and requires no GPU.

```sh
python -m pip install -r research/shadow-and-source-viii/requirements-verify.txt
python -B research/shadow-and-source-viii/verify.py --full
```

For [Study IX-B](research/shadow-and-source-ix-b/README.md), the root command checks the release hashes. To replay the pilot and both supplements from their archived tool calls, run these commands from the repository root. The replay needs no provider keys or live calls.

```sh
python -m pip install -r research/shadow-and-source-ix-b/requirements-verify.txt
python -B research/shadow-and-source-ix-b/verify.py
```

For [Study IX-C](research/shadow-and-source-ix-c/README.md), the root command checks the standalone archive against the committed files and replays the archived decisions against the saved Lean table. To rebuild the proofs, check axiom dependencies, verify the signed IX-B evidence and run the negative controls, install [Lean 4.24.0](https://github.com/leanprover/lean4/releases/tag/v4.24.0) and run the following from the repository root. The toolchain setting also applies to tests in temporary directories.

```sh
(
cd research/shadow-and-source-ix-c
export ELAN_TOOLCHAIN="$(cat lean-toolchain)"
python -m pip install -r ixb/requirements-verify.txt
python -B verify.py
)
```

The [dedicated workflow](.github/workflows/study-ix-c.yml) runs the full check. The [reference log](research/shadow-and-source-ix-c/verification.log) records the expected results. The archive includes a frozen copy of IX-B so the replay can run offline after installation.

The root verifier also checks hashes, repeats the text and mechanical experiments, runs the [spin-ice checks](research/spin-ice/README.md#check-the-paper), [shadow reconstruction tests](research/shadow-and-source/README.md#reproduce-the-paper), [translation checks](research/translation-audit/README.md#files-and-replay) and [five-layer reconstruction](research/five-layer-reconstruction/README.md#reproduce-offline), rebuilds the ordered chains and checks the Bayesian calculations by two methods. It also checks the [IT³ curvature identity, midpoint geometry and package](research/it3-four-conditions/README.md). The [stability checks](research/it3-stability/README.md#reproduce) verify seven follow-ups and recount both stability spectra. The [music and geometry comparison](research/choice-and-ambiguity/README.md#reproduction) checks the saved musical classes, all 51 models and the offline package. The separate source replay reads the original MusicXML. The [antipodal comparison](research/antipodal-projection/README.md#reproduce) checks Stewart’s clock, the two embeddings, the harmonic ranks and the paired spectrum ledger. Its separate full replay recomputes the eight spectra and exact frequency tests. The [full IT³ simulations](research/it3-four-conditions/METHODS.md#reproduction) run separately with scientific Python packages and C++17. The main verifier writes intermediate files in a temporary directory.

To independently rescore all 137,554 words, regenerate the keyword markers, rebuild the Study II ledgers and check Study IV's Greek annotations and corpus counts, obtain the [pinned Greek source](textual/README.md#reproduce) and run from this directory.

```sh
python verify.py --source ../sblgnt-source
```

## Contribute

To report a discrepancy, include the commit, verse or joint coordinates, normalization rule, expected value and observed value. For new tests, [record predictions](preregistrations/README.md) before computing outcomes. See [citation metadata](CITATION.cff) and [licensing](NOTICE).
