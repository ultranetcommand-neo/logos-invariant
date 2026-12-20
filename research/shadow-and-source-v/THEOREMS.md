# Task-relative sufficiency

Let X be the permitted states, I:X→Y the observation, Q:X→Z the target, and M the available deterministic measurements of a fixed state. For y in I(X), F(y)={x:I(x)=y}. These definitions apply independently of any probability distribution. An empty fiber represents evidence inconsistent with the model.

## 1. Factorization (established mathematics)

The following are equivalent.

1. I(x₁)=I(x₂) implies Q(x₁)=Q(x₂) for every pair in X.
2. Q is constant on every nonempty fiber of I.
3. There exists a unique q:I(X)→Z such that Q=q∘I.

Proof. (1) and (2) are the same condition. For (2)⇒(3), define q(y) as Q(x) for any x in F(y). Constancy makes that choice well-defined and every image value forces q(y). Composition proves (3)⇒(1). Values outside I(X) are unconstrained. For a finite random X with full support, these conditions are equivalent to H(Q(X)|I(X))=0. With zero-probability states the entropy criterion only holds almost surely and cannot certify every permitted state.

For a single observation use the restricted domain F(y). Q may be determined even where I is non-injective. If Q is Boolean, the image of the fiber is {true}, {false}, {true,false}, or empty. These are VERIFIED, FAILED, UNDERDETERMINED and INCONSISTENT respectively. Test emptiness first. A certificate of ambiguity is a pair in the same fiber with different Q values. A pair is sufficient to refute identification but cannot certify that the rest of the modeled state space was exhaustively searched.

## Creative choice and inverse ambiguity

When a generator can choose any permitted state subject to I(x)=y, its choices are precisely the fiber F(y). The observer receiving y has the same set of possible source states under the identical constraints. Additional generator rules must also be included in X; otherwise the two sets can differ. This is the identity between creative freedom and inverse ambiguity in the [Buehler score comparison](../choice-and-ambiguity/). There is no implied bijection between the musical and geometric populations.

## 2. Measurement sufficiency and impossibility

For a transcript t of follow-up readings let S(y,t) be the intersection of F(y) with their inverse images. A verifier may conclude Q=z only when S is nonempty and every member has Q=z. If there exist x₁,x₂ in F(y) with Q(x₁)≠Q(x₂) and m(x₁)=m(x₂) for every m in M, every deterministic adaptive strategy receives identical answers on the pair. Induction on the transcript proves that no such strategy separates them. Randomization independent of x cannot make exact discrimination possible.

Conversely, for finite X, if every differing-Q pair can be separated by some permitted measurement, selecting one measure per such pair gives a finite static sufficient set. For infinite X, pair separation need not give a finite uniform bound. If the source changes during measurement, the state must include its trajectory and all time-indexed measurement semantics. Sensor noise, adversarial provenance and misspecified models require their own compatible-state definitions.

## 3. Query bounds

At a fixed nonempty fiber let r=|Q(F(y))|. For binary queries, a depth-d tree has at most 2^d leaves. Hence ceil(log₂ r) ≤ d_adaptive ≤ d_static, with infinity allowed. With arbitrary binary membership questions about Q, encode the r answers in fixed-length binary identifiers, attaining the lower bound. This does not make computing those predicates free. If a measurement has b possible outcomes it can distinguish at most b states at one node; a multi-valued count must not be charged as one binary bit without checking its range.

For finite candidate sets, define D(S)=0 when Q is constant, otherwise D(S)=1+min_m max_a D(S∩m⁻¹(a)), restricting to nontrivial splits and returning infinity where no split suffices. Induction over the shrinking state set proves optimality. Under positive integer masses w(x), the minimum weighted path length with depth cap d is zero for a constant target, impossible at d=0 for a nonconstant target, and otherwise W(S)+min_m sum_a C(S∩m⁻¹(a),d−1), where W(S)=sum w(x). Dividing by W(F) gives the expected query cost. Static minimization searches subsets of tests whose joint outcome distinguishes every differing-Q pair.

A fixed-length correction sidecar conditional on y requires at least ceil(log₂ r) bits in the worst case, achieved by indexing Q(F(y)). Such a code assumes an agreed codebook and a trusted encoder that knows Q. An identifier from a universe of N possible records requires ceil(log₂ N) fixed-width bits, before authentication, framing, and source access costs. Storing a pointer is not proof that its referenced object is correct.

## 4. Shannon and coding

For a random X within a fiber, any exact auxiliary message C determines Q jointly with y, so H(Q|y)≤H(C|y). Indeed H(Q,C|y)=H(C|y)=H(Q|y)+H(C|Q,y). For binary prefix trees the Kraft inequality and the entropy inequality give expected length at least H(Q|y). Huffman coding attains the optimal unrestricted expected prefix length, which is less than H+1 for a nontrivial finite distribution. Block codes approach entropy per trial for independent repetitions with the same distribution. This is an average bit bound and is distinct from the worst-case number of questions. Repeated measurements or arbitrary global questions may have unequal work costs.

## 5. Specialization to Study III

The previous recovery code checks equality of the observed 27-score and 81-flag fibers, 16 realizable link lists, and an exact reduction to 48 local class combinations. Four increment books have binary flags J,M,L,T and Peter has three zones p=0,1,2. The four-answer map is (J·[p>0], M, L·[p=2], T·[p=2]). All 48 combinations have positive weight. Each local raw offset belongs to a class with identical effect for all settings of the other books. A raw-offset question procedure can be averaged over independently sampled class representatives, then one deterministic representative choice achieves no greater average cost and no greater depth. Thus optimizing on the quotient is sufficient for the stated local query model.

For the target first link alone, global worst-case 1 is necessary (both answers occur) and sufficient. Local worst-case 2 is necessary because neither J nor Peter alone decides the conjunction, and sufficient by asking J then, only if positive, whether p>0. Its mean is 8/7. The two positive bits establish the link with 8.4858791746474×10^52 placements still possible, covering eight distinct full lists.

For the full list, all 16 outputs occur (choose p=2 and vary four flags), so global worst-case depth 4. Local depth 4 fails: at the all-ones state each of the five books can separately change an answer, so every path to that answer must inspect all five books. The existing adaptive depth-5 policy attains the bound. For a static checklist, each increment book needs one binary question and Peter needs two, since with J=L=T=1 the three zones give distinct output. Six suffice. The exact weighted recurrence in evidence.py independently confirms optimal means 514/147 with cap 5 and 503/147 with cap 6. All informative local binary questions on a two- or three-class domain are covered by the singleton-versus-rest tests, including their complements. No empirical fitted parameters enter these proofs.

## 6. What these results do and do not establish

The factorization and decision-tree principles are standard mathematics, and application-specific finite enumeration, exact costs, and cross-domain witness comparisons are this project's contributions. A mathematical fiber is relative to a model and measurement set. Source uncertainty can persist after a target is determined. Relational information is not invariably the first lost, and complementary measurements may suffice without returning to the original representation. No result here assigns a probability to divine authorship, proves a quantum interpretation, or establishes energy or human-effort savings.
