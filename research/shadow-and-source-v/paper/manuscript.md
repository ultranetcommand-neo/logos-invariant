The Shadow and the Source V

## Abstract

How many further observations are needed to answer a question when the original record admits several explanations? The answer depends on which distinctions the question requires and which measurements the observer can make. This study applies a standard factorization criterion to a finite reconstruction problem drawn from the Greek New Testament. Approximately 6.565391 × `10⁵³` simulated marker placements agree on 81 recorded indicators yet produce 16 different lists of links between books. Recovering the list takes four unrestricted binary questions in the worst case. If each question can inspect only one book, the minimum rises to five for an adaptive procedure and six for a fixed checklist. Under uniform weighting of compatible placements, allowing a sixth question reduces the optimal adaptive mean from 514/147 to 503/147. At a common limit of five questions, local access costs 2.49 times the optimal global mean. A separate replay of 27 valid playback receipts illustrates why an exact verifier sometimes has to withhold judgment. These results quantify the cost of resolving specific questions under declared observation rules. They leave the costs of acquiring, authenticating and processing the evidence open to measurement.

## What did the player actually play?

An audio player reports success after a click. In one trial the requested recording played to completion. In another the clock advanced for the same two seconds while the output remained silent. The receipt can answer whether the page signaled success. Can it also establish that the requested sound reached the monitor?

@trace

~ **Figure 1.** Three archived playback cases share the two page-level fields shown. The decision also uses identity, duration and monitor checks. Active time alone cannot certify the recording.

The distinction runs through the five studies in this series. A reader may know the answer to one question while the evidence leaves another open. This paper calls the extra work of recovering an omitted distinction **reconstruction debt**.

# When does a record settle a question?

Let X be a finite set of permitted states. Let I map a state to its recorded observation and Q map the same state to the required answer. For a received value y, define the fiber F(y) as the set of all x in X for which I(x) = y. Write Q(F(y)) for the set of answers taken on this fiber. An empty fiber indicates that the record and the model are incompatible. All identification claims below require a nonempty fiber.

**Theorem 1. Target sufficiency.** The observation determines the answer on every permitted state if and only if states with the same observation always have the same answer. Equivalently, there is a unique function q on the image I(X) such that `Q = q ∘ I`.

> I(x₁) = I(x₂)   ⇒   Q(x₁) = Q(x₂)        for all x₁, x₂ in X

**Proof.** If the observer can determine the answer from the record, two states that present the same record must receive the same answer. Conversely, suppose every such pair agrees. For each observed value y in I(X), choose any state x with observation y and set q(y) = Q(x). Pairwise agreement makes the choice immaterial. The chosen state forces the value of q at y, which proves uniqueness on I(X). Finally, composing q with I gives the correct answer at every state. No value outside I(X) is required.

For a particular receipt, test whether the set of possible answers has exactly one member. A single pair of compatible states with different answers refutes identification. A pair that agrees cannot establish sufficiency without an argument covering all remaining states.

::24 27 49
|Possible answers|Verdict|What the observer can establish|
|True only|Verified|Every compatible state satisfies the claim.|
|False only|Failed|Every compatible state contradicts it.|
|True and false|Underdetermined|A decision would require more evidence.|
|None|Inconsistent|The evidence and model cannot both hold.|

~ **Table 1.** Boolean decisions. Check for an empty fiber first. Otherwise a contradictory record could count as proof of either answer by vacuous truth.

## Why the probability model matters

On a finite state space with positive mass on every state, the theorem is equivalent to zero conditional entropy of the answer given the observation. Conditional entropy averages nonnegative entropies over observations. Each term vanishes exactly when a single answer has all the mass. With zero-weight states the entropy statement applies only almost surely. A safety check covering every allowed case must still account for such states.

This is a deterministic identification criterion. It makes no appeal to likelihood, historical intent or a statistical parameter. A conclusion can be certain within a model even when the model itself needs independent justification.

# Which measurements can resolve a tie?

Fix a family of permitted binary measurements. Each measurement is a deterministic function of the same unchanged state. Every reply costs one query, and a procedure must give the correct answer for every permitted state. An adaptive procedure selects a measurement using the replies received so far. A static checklist chooses all its measurements in advance and charges for every item. After a sequence of replies, retain precisely those states in F(y) that would have given every reply to the questions asked.

**Theorem 2. Separation and the query lower bound.** Exact recovery on a nonempty finite fiber is possible if and only if every pair with different target values is separated by at least one permitted measurement. If r distinct answers remain, any exact binary procedure needs at least `⌈log₂ r⌉` questions in the worst case. Arbitrary binary questions about the answer attain this bound.

**Proof.** Consider two states with different answers that agree on every permitted measurement. They begin with the same record. If their transcripts agree through a given step, an adaptive procedure chooses the same next measurement and receives the same reply. Induction gives identical transcripts up to any stopping time. A common answer must be wrong for one of the two states. Independent random choices cannot give probability-one correctness on both, since identical choices produce identical transcripts.

Conversely, select one separating measurement for each pair with different answers. There are finitely many pairs. Querying the resulting checklist leaves only states with the same answer in each attainable reply class. This proves existence, with no promise that the checklist is economical.

A binary tree of depth d has at most `2ᵈ` leaves. Each reachable leaf of an exact procedure carries one answer, so at least r leaves are required. If arbitrary answer predicates are available, assign a distinct binary identifier of length `⌈log₂ r⌉` to each answer and ask for its successive digits. This attains the bound.

## What one bit buys

An encoder that already knows the answer and shares the codebook with the reader can store that identifier alongside the receipt. When the answer is Boolean, a single trusted bit can suffice. By contrast, choosing one verse from 7,927 requires 13 bits in a fixed-width identifier. A verse reference can support later questions that an answer bit cannot.

The last construction places a strong condition on the instruments. An observer might know how to encode an answer in four bits and still lack a single instrument capable of returning any of those bits directly. A measurement with several possible outcomes also requires separate accounting before it can be compared to a binary question.

The quantifiers matter. Two sensors may each leave a different pair unresolved and together distinguish every answer. Impossibility requires the **same disagreeing pair** to survive every admissible sensor. For an infinite domain even pairwise separation need not give a finite uniform checklist. Equality tests for individual integers distinguish every pair, yet finitely many such tests cannot identify an arbitrary integer.

# The missing link in an 81-indicator record

Study III [6] builds a catalog of numerical relationships in 7,927 Greek New Testament verses [7]. Scores sum conventional Greek letter values, with the subscript iota worth ten. A record starts with a nonempty proper verse prefix whose score is triangular with odd index at least five. Adding a whole verse distinct from both endpoints must reach the larger triangular total of a later verse in the opening chapter. The interval excludes both endpoints. This gives 57 records.

Two calculations reach the same endpoint. The first four words of 1 Peter 2:3 contribute 2,701 and John 1:1 contributes 3,627. The first word alone contributes 15 and John 16:10 contributes 6,313. Each sum is 6,328, the score at 1 Peter 2:22. Both intervals contain verses 4 through 21. A record of the verses covered by either interval can therefore survive the deletion of one calculation without changing a single entry.

In the original placement model, deleting the John 1:1 record alone leaves all 412 eligible sites and the reported 87.43% weight for the alignment model unchanged. The same set survives 38 of the 57 individual deletions. A coupled match instead requires a creation marker at the added verse and a cornerstone marker inside **that same record’s interval**. One record passes in the observed text. Removing it leaves none.

## A controlled change of witness

Each marker records a lexical rule. John 1:1 qualifies through the pair `λόγος` and `ἀρχή`. The two cornerstone markers occur at 1 Peter 2:6–7. Hold the catalog fixed. Rotate the three marker types together by one offset per book. Each book records whether a creation marker completes 2,701 to a triangle, a cohesion marker lands on a four-digit repeated number, and a cornerstone marker falls inside any eligible interval. Of the 81 observed flags, three are true. Hold the other 26 books fixed and try all 866 offsets of John. Seven reproduce the entire vector.

::13 20 16 22 15 14
|Offset|Marker at|Score|With 2,701|Index|Link|
|0|John 1:1|3,627|6,328|112|Yes|
|24|John 1:25|10,665|13,366|163|No|
|172|John 5:8|5,427|8,128|127|No|
|203|John 5:39|9,860|12,561|158|No|
|250|John 6:39|12,177|14,878|172|No|
|347|John 8:24|10,502|13,203|162|No|
|546|John 12:24|9,234|11,935|154|No|

~ **Table 2.** The Genesis 1:1 score is 2,701. Index n means that n(n + 1)/2 equals the combined score. The marker moves in this simulation. The verse scores and words stay fixed.

Offsets 0 and 24 are a certificate of ambiguity. The original flags agree exactly. The answer to the John 1:1 question changes.

# From seven offsets to sixteen answers

Now vary all 27 books independently and uniformly over permitted circular offsets. The two cornerstone markers in 1 Peter must stay adjacent, in order and inside one chapter. Condition on each book reproducing its three observed flags. The restrictions act separately, so multiplying the surviving counts gives approximately 6.565391 × `10⁵³` placements. The observed 27 per-book sums happen to select the same offsets here. Other score vectors can behave differently.

For the complete link list, four binary variables J, M, L and T record eligible markers at John 1:1, Matthew 24:25, Luke 11:40 and 1 Timothy 2:12. A fifth variable p describes where the shifted marker pair begins in 1 Peter 2. Starts at verses 1–2, 3–17 and 18–21 form zones 0, 1 and 2 respectively. Matthew is eligible in every zone. John requires zone 1 or 2. Luke and 1 Timothy require zone 2. Using brackets for indicators gives the following answer map.

> Q(J, M, L, T, p) = ( J [p > 0],   M,   L [p = 2],   T [p = 2] )

The numbers of permitted offsets, in increasing order of class value, are (6, 1) for J, (1004, 1) for M, (1048, 2) for L, (109, 2) for T and (2, 15, 4) for p. The restrictions are imposed book by book, so the mass of each of the 48 tuples is proportional to the product of its five multiplicities. The other books contribute a common factor that cancels from every mean. All tuples are possible.

@grid

~ **Figure 2.** Each cell is one equally weighted pair of John and 1 Peter offsets. Each of the seven John rows spans 21 possible starts of the Peter pair. Teal marks the specific link. The two amber columns miss the relevant interval in every row.

## A much smaller question

The first coordinate alone is a conjunction. Ask whether J = 1. A negative reply ends the inquiry. Otherwise ask whether p > 0. This costs two questions in the worst case and 1 + 1/7 = 8/7 on average. Testing Peter first would require the second question on 19 of 21 placements of its marker pair. A single local question cannot decide the conjunction because changing either book alone can change the result while holding the other fixed.

The probability of two positive replies is (1/7)(19/21) = 19/147. On that branch approximately 8.485879 × `10⁵²` placements remain. Here the tests can ask whether John completes the 112th triangular number and the Peter marker intersects a span with the 73rd as prefix. Taking p = 2 and varying M, L and T realizes all eight lists whose first bit is one. The evidence is complete for the John link and leaves every combination of the other three links possible.

# Four, five or six questions

**Proposition 3.** For the full link list on the observed fiber, the minimum worst-case number of binary queries is four with global access, five with adaptive one-book access and six with a predetermined one-book checklist. The following constructions and lower bounds establish all three claims.

**Four unrestricted questions.** Set p = 2. The four independent flags now give all 16 lists, so the binary lower bound is four. Asking directly about each link attains it. At a depth limit of four, all 16 leaves must be at depth four. Even the empty list, which occurs in about 86.66% of placements, costs four questions under that limit.

**Five adaptive local questions.** Consider the state (1, 1, 1, 1, 2). Changing any one flag to zero changes the answer. Moving Peter alone to zone 1 changes the answer as well. If a path for this state omitted any one book, the corresponding altered state would follow that same path. Thus at least five local questions are needed on this path.

For a matching procedure, first ask whether p = 2. If so, read the four flags. Otherwise Luke and 1 Timothy are already excluded. Read M and J. If J = 1, ask whether p = 1. If J = 0, the distinction between the two remaining zones has no bearing on the list. The longest path has five questions.

**Six predetermined local questions.** Each of the four flags must be inspected because each can matter when p = 2. Now fix all four flags at one. In increasing order of p the resulting lists are 0100, 1100 and 1111. Questions about the other books give identical replies in these three cases. Two predetermined Peter questions are therefore necessary. Asking whether p = 0 and whether p = 2, together with the four flags, suffices.

The extra question in the checklist has a precise explanation. On the branch where all four flags matter, a single positive answer about zone 2 already settles Peter. On the branch where a second Peter question might be needed, two of the flags have ceased to matter. Adaptation lets the observer spend those questions on different branches.

## Why the reduction to 48 cases is exact

This reduction preserves optimal local costs even if an instrument can ask about individual offsets. Within each local class, changing the representative leaves the answer unchanged for every choice of the other books. Independently draw one representative per class from its conditional distribution. Simulate any offset procedure on these representatives. Averaging over the draws recovers its original mean by independence, so some fixed choice attains at most that mean without increasing the maximum depth. With that choice fixed, every simulated question depends on one local class only. Conversely, any class question can be asked of the underlying offset.

An explicit enumeration checks all 16 lists against the 57 records. For example, set the 1 Peter offset to +13. The shifted pair occupies verses 19 and 20, so all four intervals are eligible. Setting the John, Matthew, Luke and 1 Timothy offsets to 24, 0, 0 and 0 yields the empty list. Changing John alone to 0 switches on the first link. The supplement gives a corresponding witness for every list.

# Why a longer deadline can lower the mean

The depth-five procedure takes three, four and five questions on respective shares 102/147, 17/147 and 28/147 of the placements. Its mean is 514/147. To see how an extra permitted question can lower that mean, begin a second procedure by reading M and J. When J = 0, ask whether p = 2 and inspect L and T only if it is. When J = 1, ask first whether p = 1. If so, the list is complete. Otherwise distinguish zones 0 and 2 and inspect L and T only in zone 2.

Two groups account for the entire difference between the procedures.

::35 21 22 22
|Placement class|Share|Cap of five|Cap of six|
|J = 0, any zone|126/147|3 or 5|Same as cap five|
|J = 1, early zone|2/147|4|4|
|J = 1, middle zone|15/147|4|3|
|J = 1, late zone|4/147|5|6|

~ **Table 3.** Cost of the two procedures on the same placements. When John is negative, the late zone costs five questions and the other zones cost three.

For example, keep all four flags at one. With the Peter pair beginning at verse 12, the second procedure learns the list 1100 from M, J and a positive reply about the middle zone. Move the pair to verse 19. The same first two replies now lead to a negative middle-zone test, another Peter question and both remaining flags. The list is 1111 and the procedure uses all six questions.

A saving of one question on 15/147 of placements outweighs an extra question on 4/147. The net saving is 11/147, giving a mean of 503/147. The six-question limit matters precisely because it permits a different first question about Peter when John is positive. An observer with a strict five-query deadline cannot make that exchange.

## Certifying the optimum

The constructions give upper bounds. To certify optimality, let C(S,d) be the minimum weighted sum of additional path lengths on a nonempty set S with d questions left. Write W(S) for its total mass. A constant answer costs zero. A nonconstant answer with no remaining questions costs infinity. Otherwise, for each permitted test m that splits S into two nonempty sets `S₀` and `S₁`, compute

> C(S,d) = W(S) + minₘ { C(S₀,d − 1) + C(S₁,d − 1) }.

An empty minimum is infinite. Each state pays once for the first question. Given its reply, the corresponding subtree can be optimized independently. Induction on d therefore proves the recurrence. The only informative splits, up to exchanging replies, are the four binary flags and the three singleton tests on Peter. Evaluating the recurrence and dividing by the initial mass gives exactly 514/147 and 503/147 at depths five and six. Every informative local question removes at least one remaining class value from a single coordinate along the path. Starting from domain sizes 2, 2, 2, 2 and 3, at most six such reductions are possible. A greater depth allowance cannot improve the local mean.

# The cost of access at a fixed deadline

Sum the weights of tuples with the same answer, then divide by the total mass to obtain the probability of each list. The empty list has probability 2,487,036,512 / 2,869,752,375, or 86.6638%. This is the share of compatible placements with no link. The conditional entropy of the full list is 0.604437558 bits, rounded from the weighted sum of the negative binary logarithms of the probabilities.

@chart

~ **Figure 3.** Mean binary questions per audit. Under a five-question deadline, local adaptive access costs 2.49 times the global mean. At six questions the ratio is 2.98. Both comparisons hold the target, distribution and deadline fixed.

::41 33 16 10
|Access and policy|Exact mean queries|Decimal|Max.|
|Trusted four-bit answer retained|0|0.000000|0|
|Global, balanced|4|4.000000|4|
|Global, limited to five|96,758,785 / 68,874,057|1.404865|5|
|Global, limited to six|9,889,313,654 / 8,609,257,125|1.148684|6|
|Global, unrestricted Huffman|37,951,657 / 33,240,375|1.141734|15|
|Local, adaptive, limited to five|514 / 147|3.496599|5|
|Local, adaptive, limited to six|503 / 147|3.421769|6|
|Local, predetermined|6|6.000000|6|

~ **Table 4.** Zero queries assumes a correct, fresh answer is already available. Recording, authenticating and reading it still cost resources. With only the 81 flags and no new evidence, exact recovery is impossible.

For arbitrary global predicates, an optimal tree is a binary prefix code [2]. For each answer use its shallowest leaf, then discard redundant branches. A full tree suffices. Sort masses from largest to smallest since exchanging a heavier deep leaf with a lighter shallow leaf never increases cost. Begin with two slots at depth one. Assign k of s slots to the next k masses and pass 2(s − k) slots to the next level. Enumerating feasible allocations under the cap gives the global means above.

# What geometry and music preserve

Mark the gold edge CD of a regular simplex from 0 to 36. Every other vertex lies equally far from C and D and projects to 18. Orthogonal projection preserves averages. A face with k vertices therefore projects its centroid to 18 if it contains both endpoints or neither. With one endpoint, the centroid shifts 18/k toward it. Faces with two, three and six vertices give the pairs (9, 27), (12, 24) and (15, 21).

@edge

~ **Figure 4.** A 37-site grid on edge CD. Color marks the six interior, off-center integer positions. Four 11-dimensional models and one 12-dimensional model agree on these sites. Multiplicity at 9 separates the dimensions.

Of 51 ways to select complete face layers totaling 2,080 faces, five yield exactly these off-center interior grid sites. Only edges from C to vertices other than D contribute at 9. Eleven hits imply thirteen vertices, identifying the twelve-dimensional simplex. Ten leave four candidates. The 13-vertex candidate exhausts the budget with 78 edges, 286 triangles and 1,716 six-vertex faces. The four alternatives agree on the count of ten at 9, so that count cannot recover their full identities. Three unrestricted binary questions suffice for all five models [6].

A diagonal view of a 4 × 4 × 4 lattice illustrates how much a count can still conceal. Requiring all 37 rays to be occupied admits 937,852,533,135 binary configurations. Even exact counts along the diagonal and three axes agree for two 37-point configurations with one and three connected components respectively. The disconnected one alone contains the origin. A single occupancy bit settles connectivity in this four-view example [6].

## A chord with two histories

In a chorale, the corresponding question is who sings each note. Pitch-class counts separated 79 of 80 Bach passages from their revoicings in Buehler’s collection [8]. In BWV 324 the counts and each voice’s rhythm agree across eight measures. The opening chord suffices once the third voice is identified. It sings A3 in one setting and G3 in the other.

@voices

~ **Figure 5.** The opening of BWV 324, passage 80. A and G exchange voices with an octave change. Both settings have one occurrence of each pitch class B, D, A and G.

With the same admissible scores and the same constraint, a composer’s available choices and an observer’s possible sources are literally the same set. If a composer follows extra rules unknown to the listener, that identity can fail. Geometry and music instantiate the same construction without requiring a mapping from individual faces to notes.

# What survives translation

Two singers can exchange notes without changing a chord. Two Greek inflections can likewise produce the same English word. The question arose from a numerical comparison in Study II. Matthew 27:34 and 1 Peter 2:22 both score 6,328 when the iota subscript counts. Subtracting the score of John 1:1 leaves 2,701, the value of the first four words of 1 Peter 2:3. Of 40,219 comparisons, only this opening and its Matthew alternative shared the verb `γεύομαι`, “to taste.”

Removing 13 comparisons of an opening with its own verse changes the total number of shared-verb matches from 3,627 to 3,614. The five rows with a shared verb occurring at most 15 times survive. The focal example motivated that cutoff. These overlapping rows are retrospective comparisons [6].

Study III showed how two different additions could reach the same total at 1 Peter 2:22. Study IV followed the verb itself through all fifteen occurrences in the Greek corpus. The KJV, NASB 1995, ESV, NIV and NLT give “tasted” in both John 2:9 and Hebrews 6:5. John uses a singular indicative and Hebrews a plural participle.

::23 25 28 24
|Passage|Greek form|Grammatical reading|English labels|
|John 2:9|`ἐγεύσατο`|Singular indicative|tasted, five times|
|Hebrews 6:5|`γευσαμένους`|Plural participle|tasted, five times|

~ **Table 5.** The observation contains only the five aligned labels. Syntax, reference and neighboring words could provide other evidence. No claim is made about complete translated sentences.

Distinguishing noun from verb in the five English labels resolved the full grammatical tag for seven of fifteen rows. Adding a Greek singular flag resolved all fifteen. The smaller lookup using NIV and NLT labels with that flag also succeeded throughout the known panel. Withholding each verse in turn left ten without a matching entry. The five remaining answers were correct. The extra bit tests whether the Greek tag marks singular. An infinitive with no grammatical number therefore receives zero.

The panel contains nine distinct tags. An omission or paraphrase can distinguish entries in this small table without expressing the relevant grammar. Even the 137,554 Greek tokens in the wider corpus retain 0.206296 bits of empirical uncertainty about part of speech and parse given the isolated normalized form [7]. Context matters in the source language too.

## Direction and an invisible displacement

Direction presents a similar ambiguity. Reversing a circuit preserves every jump length. Across 28 five-layer profiles at full precision, the five readings and unordered jump lengths left the direction undecided. Adding the sign of the longest jump recovered the directed order in every case.

The paired-site model [6] gives a limit case. Equal displacements at opposite sites cancel in the linear reading of an even potential because the gradients have opposite signs. Eighteen pairs leave 54 shared position coordinates. In the linearized IT³ free-site model a growing paired mode and zero motion agree on these readings and all their time derivatives. A similar sign cancellation in the Icosian Arithmetic Machine does not transfer the instability. Its label evolution preserves norm.

# A playback test for Crimson OS

Experiment 03 asked a narrow question. Did the specified two-second synthetic recording reach an independent digital monitor and finish inside the observation window? The archive contains four randomized blocks of seven conditions. One interrupted fixture never began, leaving 27 valid cases. The replay supplies the decision rule with eleven observation fields and withholds the scenario, row ID, expected answer and block.

::42 13 23 22
|Fixture|Valid|Decision|Count correct|
|Requested recording|4|Verified|4|
|Other recording|4|Failed|4|
|Clock advances in silence|4|Failed|4|
|Missing source, HTTP 404|4|Failed|4|
|Simulated success|4|Failed|4|
|Interrupted playback|3|Failed|3|
|Output evidence withheld|4|Underdetermined|4|

~ **Table 6.** Agreement with the archived contract on 27 valid receipts. The expected answer for missing evidence is abstention. The original scaffold assigned the same score, 4.6, to all 28 records.

The gate checks source availability, the recording identity and completion. The positive path requires a valid pilot, observation times of at least 3,000 ms for the page and 3,300 ms for the monitor, at least 1,800 ms each of clock progress and active output, a completion event, reference similarity of at least 0.90 and a confirmed source transaction. These are fixture-specific acceptance thresholds.

The archive records four verified cases, 19 failures and four abstentions. The four withheld receipts present identical input fields. Two came from the target recording, one from a simulated success signal and one from a different recording. Any deterministic yes-or-no decision on these fields alone must be wrong twice. Abstention acknowledges exactly what the receipt leaves unresolved.

## From the prototype to a four-state verifier

The prototype routes conflicting evidence to underdetermined. The proposed Inspector General separates inconsistency as a fourth outcome, as in Table 1. The finite test exercises that rule separately. The replay neither reacquires audio nor verifies what a person heard. Agreement on a designed fixture set cannot establish the error rate on future installations.

# What reconstruction debt measures

A practical interpretation of reconstruction debt is the work a later observer must perform because the retained record omitted a distinction the observer needs. For a known target, an authenticated four-bit list could remove all later list queries on this fiber. Retaining only the John decision would suffice for a narrower use. Neither choice establishes who produced the record, whether it refers to the requested object, or whether it still describes the current state. Those properties require their own evidence. If the question changes after the source is discarded, the retained answer may have little value.

## Three distinct questions about information

**Shannon.** The correction-channel result [1] concerns reducing the fraction of errors arbitrarily far through coding. For the fixed receipt here, any exact auxiliary message C determines the answer Q. The chain rule gives the following identity, with all quantities conditioned on that receipt.

> H(C) = H(Q, C) = H(Q) + H(C | Q)  ≥  H(Q)

For a prefix code, Kraft’s inequality and nonnegative relative entropy give a mean length at least H(Q). Rounding each negative log probability upward gives a feasible mean below H(Q) + 1. Coding independent blocks of n lists reduces this overhead below 1/n per list. Huffman coding minimizes the unrestricted single-list mean [2]. An average information rate and a hard query deadline answer different design questions.

**Landauer.** A many-to-one logical operation has no unique inverse [3]. A monitor may still retain the original trace even after a dashboard drops most of it. The heat bound for ideal erasure of an unbiased bit concerns a physical reset under specified conditions. A missing link in a receipt alone gives no measurement of heat or electrical work.

**Wheeler.** In ordinary Twenty Questions, a word is chosen before questioning. In the surprise version, each answer must leave a possible word consistent with previous answers [4, 5]. This is a useful analogy for a generator supplying a plausible history. An auditor must distinguish what actually occurred from what could have occurred. No result here derives a theory of hallucination or quantum measurement.

## The engineering comparison

For a fixed workload, charge the extra cost of recording and maintaining evidence once, then compare it with the expected savings per audit in the same units. If those costs are w and b, respectively, and the savings are constant, n audits yield a net saving exactly when nb exceeds w. The present trees count binary replies. They provide no direct conversion to token use, elapsed time, energy or human workload.

# An evidence contract and a testable claim

The proposed Crimson OS Inspector General binds the authorized objective to a resource identity, execution ID, observation window and independent outcome. A valid reference to the right file on the wrong execution cannot certify the target. A human instruction defines the outcome that matters. A status message is evidence for that outcome only to the extent the two are connected.

## A decision rule for the Inspector General

At entry, LOGOS records the objective and its version. CHRONOS defines the deadline, SOMA the operating context and KINETIC the execution trace. At exit, the verifier checks that the observation refers to the same object and execution. It intersects the permitted states with each trusted measurement, tests for inconsistency and then applies the answer rule in Table 1.

When both answers remain possible, obtain an authorized measurement that separates them. Choose it against the remaining candidate states and the costs of later questions. Escalate to human judgment only when a material ambiguity of intent, authority or evidence cannot be resolved within the permitted workflow. An incomplete search warrants a qualified hold. It cannot establish that the claim is false.

## Proposed paired study

Predeclare a workload, objective, sensors, cost units and ground truth. Replay identical initial states in randomized order. Condition A supplies a summary and authorized access to the source. Condition B adds a trusted record sufficient for the target while preserving the same access. Introduce stale or mismatched records in a separate control. Keep the task labels hidden from the decision procedure.

Count upstream bytes, follow-up calls, data read, tokens, latency, abstentions, incorrect approvals and incorrect rejections. Report paired differences and uncertainty. A shorter audit that approves the wrong recording has not achieved the objective. Energy and workload need separate instrumentation. The prediction that better receipts reduce these costs remains untested.

## Conclusion

The useful stopping rule is exact. Once every compatible state gives the same answer, further investigation can refine the description of the source without improving that answer. Conversely, when two states disagree on the target and agree on every permitted reading, another pass through the same evidence cannot resolve the question. The witness pair identifies the distinction a new measurement must be capable of making. In the worked example two local answers fix the John link while leaving eight lists possible. Defining the intended question before compressing a record determines which of those remaining differences matter.

# References and reproducibility

## Primary literature

+ **[1]** Shannon, C. E. (1948). [A Mathematical Theory of Communication](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf#page=20). Bell System Technical Journal 27, 379–423 and 623–656. Part II, §12, Theorem 10 and Fig. 8, reprint pp. 20–21.

+ **[2]** Huffman, D. A. (1952). [A Method for the Construction of Minimum-Redundancy Codes](https://doi.org/10.1109/JRPROC.1952.273898). Proceedings of the IRE 40(9), 1098–1101. DOI 10.1109/JRPROC.1952.273898.

+ **[3]** Landauer, R. (1961). [Irreversibility and Heat Generation in the Computing Process](https://doi.org/10.1147/rd.53.0183). IBM Journal of Research and Development 5(3), 183–191. See §§3–4. DOI 10.1147/rd.53.0183.

+ **[4]** Wheeler, J. A. (1983). [Law Without Law](https://gwern.net/doc/science/physics/1983-wheeler.pdf#page=20). In J. A. Wheeler and W. H. Zurek (eds.), Quantum Theory and Measurement, Princeton University Press, 182–213. See pp. 201–202.

+ **[5]** Wheeler, J. A. (1990). [Information, Physics, Quantum: The Search for Links](https://scienceplusplus.org/visions/assets/Wheeler1989.pdf). In W. H. Zurek (ed.), Complexity, Entropy, and the Physics of Information, Addison-Wesley, 309–336. See pp. 315–316.

## Data and companion studies

+ **[6]** Gibson, M. S. (2026). [The Logos Invariant](https://github.com/ultranetcommand-neo/logos-invariant). [Pinned study index](https://github.com/ultranetcommand-neo/logos-invariant/blob/c2e59ee7122c9ec5c4098a236bea63ab4f3bf891/research/shadow-and-source-v/RESEARCH_INDEX.md), revision c2e59ee. Studies I–IV, the prior numerical results for V, cyclic order, antipodal motion and Experiment 03 receipts. The index also identifies the separate translation, spin-ice and simplex studies. The root repository includes the structural rigidity study.

+ **[7]** Holmes, M. W. (ed.). The Greek New Testament, SBL Edition (2010). Tauber, J. K. (ed.). [MorphGNT segmentation, lemmas and morphology](https://github.com/morphgnt/sblgnt/tree/aaed91e57c8e4a8dc9a2383e129ca5e75fe6393d), revision aaed91e. English labels and the 15-row panel are documented in Study IV.

+ **[8]** Buehler, M. J. [Chorales and revoicings](https://github.com/lamm-mit/Protein-Music-Listening/tree/7332dd317cbb10dab6e51f2bd7e53392d7865681/site/Chorales), revision 7332dd3. The comparison here uses the musical scores and the paired results of Experiment 04 [6].

## Reproduce the results

+ From the supplement root, run **python -B research/shadow-and-source-v/verify.py** for the finite evidence tests. Run **python -B verify.py** for the repository checks, or add **--source /path/to/sblgnt** for the pinned Greek text. The checks use Python 3.11 or later. Simulation reruns and PDF typesetting have separate requirements. Study III supplies the exact list masses and witnesses. Study V supplies the code, benchmark ledger and receipts.

+ **Contribution and disclosure.** The factorization criterion, prefix-code bounds and decision-tree methods are established mathematics. The project contributes the finite examples, matched-depth comparisons and proposed evidence contract. The retrospective rotation frequencies describe the model alone. They assign no probabilities to authorship. This single-author preprint used AI assistance for drafting, calculation and code. It has not undergone peer review. The supplement documents the rights attached to its source materials.
