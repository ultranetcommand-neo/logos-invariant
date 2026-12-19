01   /   Research question

TITLE

FIG diagonal

:: Figure 1. Two exact diagonal images. On the left, only the nearest site on each ray is occupied. On the right, the entire cube is occupied. Each dot records the presence of at least one site.

## Abstract

Which features of a discrete object can an observer recover from its shadows? We study binary occupancy on a known cubic lattice. A fully lit diagonal image of a cube with four sites per edge admits 937,852,533,135 sources. Measuring the size and endpoints of every stack still leaves 125,047,004,418 sources in indistinguishable pairs. A second camera directed along (4, 2, 3) distinguishes all sites through side four. On side five, both images together can admit 729 sources. On side six we construct two 215-point sources that also agree in all three stack measurements.

For a square-pixel version of the second camera, we prove a sharp pitch bound for recovery at every sensor alignment on sides three and four. We exhaust 5,103 sources at 192 settings. At pitch 0.5, a half-pixel vertical shift raises the number of uniquely determined sources from 162 to 5,103. A separate four-view experiment gives two sources with identical line counts and different connectivity. Appendix B recovers a unique simplex model from 2,080 selected faces and 342 containing a fixed edge. A control admits two vertex counts. In Appendix C, projecting the centers of faces with two, three or six vertices selects six off-center sites on a 37-point edge. Five of the 51 models share those sites. One multiplicity resolves the ambiguity.

## What the observer knows

In the lattice experiments, a source is a subset of a labelled grid. Each site holds at most one point. Orientation, scale, grid origin and camera geometry are known except in the offset test on page 10. All primary rays are occupied. We impose no shape, connectivity or symmetry constraint. The same geometric object at a different set of coordinates counts separately. Unless explicitly stated, the observer has no point total.

We call a source **identifiable** if it is the only admissible source that could have produced the observations. A property is identifiable if it takes the same value on every compatible source. The distinction matters when a decision depends on only part of a reconstruction.

---
02   /   Diagonal geometry

# Counting the originals behind a shadow

Write the grid as d coordinates, each an integer from 0 to n − 1. The first camera looks along the vector of all ones. Two sites share a ray precisely when the differences between their first d − 1 coordinates and their last coordinate agree. In three dimensions the label is (x − z, y − z). These integer pairs identify coincidences. The plotted distances use orthogonal screen axes.

Subtract the smallest coordinate from each coordinate of a site. This gives the unique first site of its ray. At least one coordinate is zero. Counting these sites counts all marks in a full shadow.

> H(n, d) = nᵈ − (n − 1)ᵈ,     H(0, d) = 0.

For side four in three dimensions, the first sites form the union of the three faces touching the origin. There are 64 − 27 = 37. Adding any of the 27 remaining sites behind those first sites leaves the same image. The first sites themselves need not be occupied when reconstructing the source. An occupied site farther along the same ray can produce its mark.

## How many choices does one mark hide?

A ray has at least k sites if its first site lies in the smaller grid of side n − k + 1. Subtracting consecutive counts gives the number of rays of exactly length k.

> g(k) = H(n − k + 1, d) − H(n − k, d),     1 ≤ k ≤ n.

|0.21|0.17|0.19|0.23|0.20|
|Ray length k|Rays g(k)|Sites|Options per ray|Factor|
|1|18|18|1|1|
|2|12|24|3|3¹²|
|3|6|18|7|7⁶|
|4|1|4|15|15|

:: Table 1. The side-four diagonal partitions all 64 sites. Every ray must contain a point. Each factor counts independent choices across the rays of a given length.

Among the binary assignments to k sites, exactly one is empty. Each visible mark therefore permits 2 to the power k minus one assignments. Choices on different rays are independent in the combinatorial sense that every combination is admissible. Multiplying the factors gives

> C = 3¹² × 7⁶ × 15 = 937,852,533,135.

The minimum population is 37 and the maximum is 64. The smallest fixed-length binary index for all C alternatives uses 40 bits, the smallest b with 2 to the power b at least C. That figure describes an index once the alternatives are known. Sensor bandwidth, average code length and physical memory depend on other assumptions.

## A check across dimensions

We checked all 33 pairs of side and dimension by tracking the running minimum and maximum as each coordinate is appended. Only strings with minimum zero are ray bases. Their maximum fixes the length. Appendix A reports the full comparison. The interactive higher-dimensional task offers two candidates, so one distinguishing site suffices for that restricted choice.

---
03   /   The four recorded trials

# A correct reconstruction can still be a guess

The lab offers four measurements. Three return the occupied count and first and last occupied depths on each primary ray. The fourth records a new binary image. Depth starts at zero. The solver tests every nonempty mask on each ray and multiplies the surviving counts. This factorization applies to the supported grids because each exact second-camera coordinate identifies a single site.

|0.36|0.12|0.26|0.13|0.13|
|Trial and final evidence|Sites|Sources left|Match?|Unique?|
|01   Shadow only|64|937,852,533,135|No|No|
|02   All stack readings|39|2|No|No|
|03   Add second view|39|1|Yes|Yes|
|04   Shadow only|37|937,852,533,135|Yes|No|

:: Table 2. The four supplied records are constructed examples. Match compares the final proposal with the hidden source. Unique depends only on the observations and grid assumptions.

## Where the last bit hides

Trials 02 and 03 use the same object. On each of 36 noncentral rays only the first site is occupied. The central ray has three points in four slots. The two possible registers after all stack readings are shown below. Bit zero denotes the nearest site.

FIG center

:: Figure 2. Both masks have count three, first depth zero and last depth three. A direct reading of (1, 1, 1) separates them. In trial 03 the second camera supplies that answer along with other readings.

The stack counts leave 2¹² × 3⁶ × 4 = 11,943,936 arrangements. The first depths fix the outer stacks and leave three central choices. The last depths leave two. Thus the successive index lengths are 40, 24, 2, 1 and 0 bits. The second camera alone suffices on this grid. Its use last illustrates the changing evidence.

## Exactly how often can the stack readings fail?

On a ray of at most three sites, count and endpoints fix every bit. On the sole length-four ray, only the two masks above remain ambiguous. Of 15 nonempty central masks, two belong to this pair. Multiplication by the 62,523,502,209 choices elsewhere gives **125,047,004,418 ambiguous sources**, each with exactly one alternative. One interior probe resolves any remaining pair.

For side three, all 5,103 admissible sources were grouped under each subset of stack instruments. The shadow alone gives one group. Each single instrument gives 192, each pair 4,374, and all three together 5,103. The sum of 18,802 counts groups across eight experiments. A source participates once in each experiment.

---
04   /   Exact cameras

# When the second camera stops working

Let A look along (1, 1, 1) and B along (4, 2, 3). Camera B records the set of occupied integer keys

> P = 7x − 11y − 2z,       Q = x + y − 2z.

The two coefficient vectors are perpendicular to one another and to B. Coincident keys require a displacement parallel to B. Since 4, 2 and 3 have greatest common divisor one, any integer displacement in that direction is an integer multiple of B. A nonzero multiple changes x by at least four. This proves injectivity through side four, independently of the first image.

## What can the angle alone guarantee?

The exact polar angle is arccos(9 / √87), approximately 15.225157°. Any nonzero integer displacement v at this angle or its supplement must satisfy

> 29(v₁ + v₂ + v₃)² = 81(v₁² + v₂² + v₃²).

Thus its squared length is divisible by 29. The largest squared displacement on side four is 27. **Every azimuth at the exact angle separates these sites.** Reconstructing coordinates still requires calibration. A rounded display angle does not specify that calibration. At side five, B collides while (24, 26, 13), at the same angle, is injective. Its primitive step exceeds the available span. There is no smallest positive successful tilt, since directions (m + 1, m, m) approach A while their primitive steps grow.

## Three deletion tests

Start with a full cube. Remove just the left site in one source and just the right site in the other. All three pairs retain both complete binary images. The remaining columns report agreement of the primary stack measurements.

|0.10|0.14|0.17|0.17|0.13|0.14|0.15|
|Side|Sites|Omit left|Omit right|Counts|First|Last|
|5|124|(0, 0, 0)|(4, 2, 3)|No|No|No|
|5|124|(0, 0, 0)|(4, 4, 4)|Yes|No|No|
|6|215|(1, 1, 1)|(4, 4, 4)|Yes|Yes|Yes|

:: Table 3. The first row reproduces the supplied boundary case. The other rows hold more observations fixed. In the last row the surviving partners in camera B are (5, 3, 4) and (0, 2, 1).

At side five, the six double rays of B each allow three nonempty patterns. Its 113 singleton rays together meet every primary ray, as checked by enumeration. Both full images therefore admit exactly 3⁶ = 729 sources. At side six, 24 double rays give 3²⁴ = 282,429,536,481 by the same test.

On side five every B collision involves x = 0 and x = 4. Each such site is a possible first or last site on its primary ray. The two endpoint readings therefore determine its occupancy. Together with B they give uniqueness for every admissible side-five source. At side six the last row leaves exactly two sources even with all four instruments. This is the first size where the complete instrument set fails.

---
05   /   Finite resolution

# A sharp bound on pixel width

We retain the exact, fully lit primary image. For the second camera use the perpendicular screen coordinates u = P / √174 and v = Q / √6 in lattice units. A square pixel has pitch s. Let a and b specify the calibrated horizontal and vertical offsets in fractions of a pixel. Lower edges are included and upper edges excluded. A pixel reports one if any site in it is occupied.

> Pixel(u, v) = (floor(u / s + a), floor(v / s + b)).

This specifies a synthetic sensor. No brightness, blur, occlusion, sensor noise or perspective enters the calculation. The origin is the projection of (0, 0, 0) before applying the offsets. The drawings in the browser illustrate the exact geometry and do not supply measurements to this experiment.

## Proposition 1. A uniform resolution guarantee

On sides three and four, every source is recoverable for every calibrated offset if and only if

> 0 < s ≤ 1 / √6  ≈  0.408248 lattice units.

**Proof.** For two distinct sites let the integer displacement be (i, j, k). If the difference in Q is nonzero, the vertical separation is at least 1 / √6. If it is zero, write i = k + t and j = k − t. Then the difference in P is 6(3t − k). It cannot vanish because the exact camera separates the sites. The horizontal separation is therefore at least 6 / √174, which exceeds 1 / √6. In either case a half-open pixel of width at most the bound cannot contain both sites.

For any larger pitch set a = b = 0. The sites (0, 0, 0) and (2, 1, 1) project to (0, 0) and (1 / √174, 1 / √6). Both now fall in pixel (0, 0). Remove one or the other from the full cube. Both primary rays retain another point and both secondary images coincide. The two sources even have equal size. This proves sharpness for a guarantee over offsets. A particular offset can work above the bound.

## Proposition 2. A test for a unique answer

For binary images with no size constraint, discard every site seen by a dark pixel in either view. Call the remaining sites D. If some lit pixel contains no site of D, the observation is inconsistent. Otherwise D itself is the largest compatible source. It is unique exactly when every member is the sole remaining site of some lit pixel.

**Proof.** A sole remaining site is forced. If a site has no such pixel, deleting it from D leaves all lit pixels lit, giving two solutions. This adapts elimination and definite-item tests from noiseless group testing [2]. It remains valid when a pixel couples several primary rays. Extra constraints such as a known total or exact stack counts require a separate feasibility test.


## Consequence for a whole family

With every primary ray lit, recovery of every admissible source requires and suffices that each site on a primary ray of length greater than one occupy a secondary pixel by itself. A collision involving such a site hides its deletion from the full cube. Conversely, length-one primary rays already force their sole sites, and isolated secondary pixels read every other site directly.

---
06   /   Sensor experiment

# A half-pixel shift changes the answer

We enumerated all 5,103 side-three sources for 12 pitches and 16 offsets per pitch. A class contains all sources giving the same pair of binary images. The first image is fixed, so the second alone indexes these classes. We report uniqueness only for a class of size one. All counts are unweighted, and the settings form an exploratory sweep.

FIG pixel_table

:: Table 4. Zero offset on both axes. Pixels counts the distinct locations available to the full 27-site grid. Images counts the different observed patterns. Unique and ambiguous count sources. The final column gives the largest number of sources sharing an image.

## Calibration is part of the observation

FIG pixels

:: Figure 3. Number of uniquely recoverable sources. Horizontal and vertical offsets run from 0 to 3/4 of a pixel in quarter steps, increasing rightward and downward. Dark teal means all 5,103 are identifiable. Peach means none are. The first cell of each square agrees with Table 4.

At pitch 0.5, zero offset resolves 162 sources. A vertical half-pixel shift resolves all 5,103. A horizontal quarter-pixel shift alone resolves none. The number of distinct site pixels is 24 in both the first and third settings. Where a collision occurs matters as much as how many sites collide.

The increase from zero unique sources at pitch 0.49 to 162 at 0.5 is possible because the bins are not nested. At 0.49 the entire ray through (0, 1, 1) and (1, 2, 2) occupies pixel (−3, −1). At 0.5 the first point moves to (−2, −1). Under nested coarsening, identical fine images must remain identical after merging pixels.

A duplicate first camera gave a single class. At pitch 1 and zero offset, every secondary pixel is also forced on. Across all 979,776 source and setting pairs, the test in Proposition 2 agreed with exhaustive grouping. A second implementation reproduced every table entry with certified pixel floors.

---
07   /   Four views and connectivity

# Can the observer infer a path?

Here the grid has side four and the source has exactly 37 points. We use four directions, the body diagonal followed by the z, y and x axes. The tilted camera B is absent. Each ray now reports its exact point count, as in discrete tomography [1]. We construct two objects that agree on every line but disagree on which points can reach one another by unit steps.

FIG networks

:: Figure 4. Occupied sites by horizontal layer. Consecutive layers also connect at common occupied coordinates. The orange sites in A are isolated. Source B is connected. Both sources have the same 37 diagonal marks, with one point behind each.

## How to build the pair

Take the eight corners (x, y, z) with x and y equal to 0 or 1 and z equal to 0 or 2. These corners lie on eight distinct diagonal rays. For A, shift the corners with odd x + y + z/2 by (1, 1, 1). For B, shift the even corners instead. Place one shared point at the first site of each of the 29 remaining diagonal rays.

The shifts preserve the diagonal counts. Each line parallel to a coordinate axis through one box meets two corners of opposite parity. Each source therefore contributes one point from that box to the line. The same holds in the translated box. The 29 shared sites complete a switching construction [1].

|0.40|0.30|0.30|
|Cumulative views|Binary marks|Line counts|
|Diagonal|11,943,936|11,943,936|
|Add z|6,422,528|63|
|Add y|3,583,104|5|
|Add x|2,113,064|2|

:: Table 5. Each entry under a measurement type counts all sources consistent with that version of the observed data. The binary case retains the prior total of 37. A search assigns one point per diagonal ray, pruning partial assignments that exceed a target count.

Exactly two sources survive all line counts. A single occupancy reading at the origin identifies which. The three near faces provide a control. For that object, the diagonal and z line counts already give a unique answer. The ambiguity therefore depends on the object as well as the instrument.

---
08   /   The Logos Invariant and Crimson OS

# What survives a transformation?

An invariant can be useful even if it cannot identify an object. The diagonal mark count remains 37 while the site population can vary from 37 to 64. In Figure 4, four sets of line counts preserve the total population and the sums of individual coordinates. They do not preserve connectedness across compatible sources. A system verifying a task must specify which property its decision actually needs.

## The numerical motivation

For triangular numbers T(m) = m(m + 1)/2, the following identities hold exactly. They connect the diagonal image sizes to the arithmetic that motivated the Logos Invariant project [4].

> H(3, 3) = 19,     H(4, 3) = 37,     19 × 37 = 703 = T(37).

> 7 × 37 + 6 × 19 = 373 = 37 + 3 × 112.

> 37 × 73 = 2,701 = T(73) = 4 × 666 + 37,     T(112) = 6,328.

The triangular identities follow directly from the formula. For instance, T(2m − 1) = m(2m − 1) explains both products. For the proposed Logos Star, summing the component sizes assumes that the counted points are disjoint. A tiling claim requires a coordinate list, a rule for coincident points and a coverage check.

In the earlier study [4], Genesis 1:1 and John 1:1 give 2,701 + 3,627 = 6,328 when Greek iota subscript counts. Omitting it gives 6,318. This convention affects the textual total. It has no role in the projection proofs. The lab tests no predictions on unseen texts and supplies no probability of authorial intent or method of inferring a name, date or historical event from an image.

Appendix C tests a different question about the original 37-point edge. Which sites can distinguish its two ends when we project face centers onto it? The resulting six-site selection depends on the face sizes and the sampling grid.

## A decision rule for Q

Suppose Q receives “prepare the draft” through a summary that has dropped a spending limit. Two permissible source records set limits of $0 and $30. For this simplified test the other instructions are identical and permit drafting. Preparing a free local draft is permitted by both. A proposed $12 purchase is permitted by only one.

**Evaluate the proposed action across all compatible records.** If every record authorizes the action, this particular missing field makes no difference. If all reject it, decline it. If they disagree, retrieve the authoritative limit or request the missing approval before spending. If no record fits, flag the inconsistent evidence. A guessed limit cannot establish permission.

This is a design proposal for Zero Drift. Its reliability depends on representing every relevant alternative and validating the source record. The example does not measure deployed agent behavior. In a software trial, withhold essential constraints, include irrelevant omissions and record both unauthorized actions and unnecessary deferrals.

---
09   /   Appendix A

# All 33 size and dimension checks

At each side n and dimension d, the full grid has n to the power d sites. Hidden counts the sites lost as distinct marks for a full grid. The columns g1 through g4 give ray counts by length. Bits is the shortest fixed-length index for the entire family with every primary ray lit.

FIG dimension_table

:: Table 6. Values from examples/dimensions.csv, independently checked by counting coordinate strings. The largest row was calculated by exact integer arithmetic. No enumeration of all 12-dimensional sources is required. The interactive two-choice challenge has a different prior and needs one bit.

---
10   /   Methods and references

# Reproducing and challenging the result

## Independent checks

The supplied JavaScript suite covers 48 exhaustive side-two cases and 1,152 structured cases. Repeated inputs are possible. Regeneration reproduced the four JSON trials and all 33 dimension rows. The supplied Python check and a separate implementation recovered the stage counts from observations. The second implementation compared the source and guess after inference and checked the shortest instrument sets retrospectively.

The lab can update a proposal to remain consistent with new evidence. A final match is therefore a property of the recorded proposal. It cannot measure unaided human performance. Likewise, a shortest set minimizes the number of offered instruments for an already known source. An instrument may return an entire image.

For the pixel sweep, one implementation uses integer square roots and disjoint bit masks. A second constructs explicit sets of lit coordinate pairs at two decimal precisions, then checks every floor by integer inequalities. The four-view experiment uses a separate combinatorial search for line counts and a dynamic program over the three binary masks. No trial estimates a frequency in natural scenes.

## What if the sensor offset is unknown?

We expected at least one uniquely solvable trial at pitch 0.5 to become ambiguous when the offset was hidden. We pooled compatible sources across all 16 offsets for each set of signed pixel addresses, counting each source once per image. Of 81,648 source and offset pairs, 16,065 had a unique source at the true offset. **All 16,065 stayed unique.** Across the 32,859 distinct images, 81 occurred at multiple offsets. At all 12 pitches the loss of unique solutions was zero. This exploratory result only covers the sampled offsets.

Assuming zero offset at pitch 0.5 instead gave 162 correct unique answers, 4,941 ambiguous readings and 76,545 inconsistent readings. No incorrect unique answers occurred. The full comparison is in results/phases.csv.

**Next test.** Allow one lit secondary pixel to go missing. Compare recovery with the clean baseline at each setting. Require agreement across every compatible loss location and offset before returning a source. Record abstentions and any incorrect unique answers.

## Sources and scope

REF |[1] L. Hajdu and R. Tijdeman. Algebraic discrete tomography. In Advances in Discrete Tomography and Its Applications, chapter 4, pp. 55–81 (2007). Switching configurations and line sums.|https://doi.org/10.1007/978-0-8176-4543-4_4

REF |[2] M. Aldridge, O. Johnson and J. Scarlett. Group Testing: An Information Theory Perspective. Foundations and Trends in Communications and Information Theory 15 (2019), §§2.3–2.4.|https://doi.org/10.1561/0100000101

REF |[3] A. Laurentini. The visual hull concept for silhouette-based image understanding. IEEE Transactions on Pattern Analysis and Machine Intelligence 16, 150–162 (1994).|https://doi.org/10.1109/34.273735

REF |[4] M. S. Gibson. Inside the Logos Invariant — T112. Zenodo. Prior project and numerical motivation.|https://doi.org/10.5281/zenodo.25332606

:: Research disclosure. The binary feasible set is related to silhouette intersection [3]. This paper presents specific constructions and finite tests within established fields. It makes no claim of priority. OpenAI ChatGPT assisted with analysis, programs, checks, figures and drafting. The computations are reproducibility checks within one project. Independent peer review and physical tests remain open.

---
11   /   Appendix B     •     The gold edge

# Which simplex produced these counts?

Suppose an observer knows how many faces were selected and how many contain a particular edge. Can the observer recover the number of vertices and the selected face sizes? Here the number of vertices is unknown. The data are incidence counts on sets of labels.

## The rules of the search

Choose n vertices and a set R of distinct sizes from 1 through n − 1. Selecting size r includes every r-element subset exactly once. Such a face has dimension r − 1. Selecting a triangle does not require selecting its edges. Each pair (n, R) is one model. Mark two distinct vertices C and D. Symmetry makes every choice of edge equivalent. Let B be the number of selected faces containing both C and D.

> Total = Σ C(n, r)        B = Σ C(n − 2, r − 2)        C only = Σ C(n − 2, r − 1)

Here C(a, b) counts b-element subsets of a labels, with zero for an invalid size. Sum over r in R. There are as many D-only faces as C-only faces. The three-way split groups together faces containing both or neither endpoint in the middle.

## Reconstructing a known example

Bars, Deliduman and Minic [5] use antisymmetric tensors with 2, 3 and 6 indices in 13 dimensions. Each set of distinct indices labels an independent component. Using these sets as faces gives 78 + 286 + 1,716 = 2,080. Fixing both endpoints leaves 1 + 11 + 330 = 342. We computed this extra reading from the known example, then withheld n and R during the search.

|0.48|0.19|0.33|
|Readings supplied|Models left|Vertex counts|
|2,080 total|51|12, 13, 64, 65, 1,040, 2,080|
|Total and split (528, 1,024, 528)|16|12, 13|
|Total and B = 342|1|13|
|Total and B = 396|3|12, 13|
|Total, split and B = 396|2|12, 13|

:: Table 7. Each row starts from the full search space. The third row omits the split entirely. Only R = {2, 3, 6} survives. Its four counts, in the order C only, both, neither and D only, are 528, 342, 682 and 528. Combining the middle entries recovers the omitted split.

**Why the search ends.** Each nonempty proper layer costs at least n faces, so 2 ≤ n ≤ 2,080. For n ≥ 66 even the two-label layer exceeds the total. Only the singletons and their complements can fit. For smaller n, enumerate every combination of affordable layers. Independent enumeration grouped complementary layers of equal size and reproduced all 51 models.

**A weaker reading.** Among the 16 models with the specified split, only one has fewer than one sixth of its selected faces through the edge. We chose this threshold after seeing the results. The test needs the split. With only the total, even the model consisting of 2,080 singletons satisfies the threshold.

REF |[5] I. Bars, C. Deliduman and D. Minic. Lifting M-theory to Two-Time Physics (1999), pp. 4–5, equations (10), (11), (13) and (15). The inverse search and edge test are our constructions.|https://arxiv.org/pdf/hep-th/9904063#page=4

---
12   /   Appendix B     •     The ambiguity control

# When one more bit is necessary

Keeping the total and three-way split fixed, change the number of faces containing both endpoints from 342 to 396. Two models remain. Both give the four readings (528, 396, 628, 528). Even counting the faces through a fixed triangle gives 166 in either model.

FIG edge_pair

:: Table 8. R lists the number of vertices in each selected layer. The last column asks whether the two-label face {C, D} itself was selected. A larger face containing both labels also contributes to B.

## How two different sources give the same observation

In the 13-vertex model hide any one label. Remove it wherever it appears and retain every resulting subset. A size-r layer gives all size-r subsets on the remaining labels from faces that lacked the hidden label. It also gives all size-(r − 1) subsets from faces that contained it.

FIG erasure

:: Figure 5. Each original layer splits in two. The numbers in parentheses count faces after the label is erased. The six output layers are disjoint and together contain 2,080 distinct subsets.

The observer receives exactly the 12-vertex family. We verified this equality with multiplicities for all 13 choices of hidden label after renumbering. The operation forgets a label. It differs from the camera projections on pages 1–7.

**Ask the source whether the marked edge itself was selected.** The 12-vertex model includes all 66 edges. The 13-vertex model includes none. No computation on the shared observation can distinguish them. For this pair, one truthful yes-or-no answer from the original source is necessary and sufficient.

## How often is one edge count enough?

The 51 models yield 30 distinct values of B. Sixteen values identify one model each. Eight values occur twice, five occur three times and one occurs four times. The nearest competing value to 342 is 386. The 396 case was chosen after enumeration to test ambiguity. These are exact comparisons in the stated family. They establish no spacetime signature, dynamics or performance of deployed AI systems.

**Application to Q.** A solver given only the total and B = 396 should return three possibilities. With the split, it should return two and request the original edge reading. If the source is unavailable, the answer remains ambiguous. This is a test a caller can score without trusting a model’s confidence.

:: Reproduce Appendix B with python -B gold-edge/verify.py from the study directory. The file gold-edge/results/models.csv lists all candidates. The 342 test followed a suggestion by Grok in discussion with the author. The executable checks provide the evidence.

---
13   /   Appendix C     •     Six points on the gold edge

# Where do the face centers land?

Mark 37 equally spaced sites on edge CD of a regular simplex, numbered 0 through 36. Project the centers of all faces with 2, 3 or 6 vertices perpendicularly onto CD.

FIG projection

:: Figure 6. The green midpoints of CA and DA project onto the gold edge at 9 and 27.

## The projection rule

For a face S with k vertices, set c = 1 if C belongs to S and 0 otherwise. Define d similarly for D. Every vertex except C and D is equidistant from both and projects to 18. Projection preserves averages.

> x(S) = [36d + 18(k − c − d)] / k = 18 + 18(d − c) / k.

Both endpoints or neither give 18. Exactly one gives a displacement of 18/k. Exchanging C and D reflects the result about 18. Count each distinct off-center position once.

FIG pair_positions

:: Figure 7. Each bracket joins one pair. Counting from 1 gives sites 10, 13, 16, 22, 25 and 28.

## Counting the faces that share a site

Per size k, each side gets C(n − 2, k − 1) faces and the center gets C(n − 2, k) + C(n − 2, k − 2).

FIG masses

:: Table 9. The left, center and right totals are 307, 596, 307 in 11D and 528, 1,024, 528 in 12D. All 66 and 78 edges respectively agreed by enumeration, as symmetry predicts.

---
14   /   Appendix C     •     The sampling rule

# What makes the answer six?

For a face with k vertices and exactly one marked endpoint, landing on the 37-point grid requires 18/k to be an integer. The relevant divisors are 2, 3, 6 and 9 when we take all proper faces with at least two vertices in either simplex. We exclude single vertices because they supply only endpoints or the center.

FIG control_pairs

:: Figure 8. Central portion of CD in 11D. Orange squares show the extra pair from nine-vertex faces. The result is the same in 12D. Off-grid positions are never rounded onto a site.

## Changing the rules

**Face sizes.** Limiting k to at most half the vertices gives k = 2 through 6 for both simplices. Only 2, 3 and 6 divide 18 in that range. This alternative convention reproduces the six positions but changes their surrounding data. In 11D it raises the central count to 1,223 and leaves 660 projections off the grid. We selected the convention after seeing the target.

**Grid spacing.** On an edge with m intervals the side positions are m(k ± 1)/(2k). All six for sizes 2, 3 and 6 land on sites precisely when m is divisible by 12. In particular, 5m/12 from k = 6 requires this, and substitution proves sufficiency. At 35 or 37 intervals none of these six positions lands on a site. At 72 all six return at twice the original coordinates.

## What was counted in the 11-dimensional example?

Each of the ten other vertices gives a triangle through CD. A triangular grid with 37 sites per side contains 37 × 38 / 2 = 703 points. Two such triangles intersect exactly along CD. Each contributes 703 − 37 = 666 points outside the shared edge. Before filtering there are 6,697 distinct samples.

> 10 × 666 + 37 = 6,697      •      10 × 666 + 6 = 6,666

**The extra choice.** Keep every off-edge sample and retain just the six off-center sites on CD. This removes 31 sites, including the midpoint. The face centers are used to choose sites and are never added to the sample population. Retaining the extra rank-9 pair gives 6,668. In 12D the same six-site rule gives 11 × 666 + 6 = 7,332.

The project had already recorded 6,666 for Colossians 1:17 with iota subscript counted and 6,656 with it omitted [4]. The agreement is retrospective. Neither the text nor the tensor counts in [5] prescribe this filter. The geometry determines the sites once the inputs and the filter have been chosen.

---
15   /   Appendix C     •     Reversing the projection

# Can six sites identify the source?

Each of the 51 models in Appendix B contains 2,080 faces. Record distinct interior grid sites away from the midpoint. Ignore endpoint hits, off-grid projections and initially the counts at each site.

FIG filters

:: Figure 9. Surviving models after each successive observation. Ten models yield six positions. Five have the specific set {9, 12, 15, 21, 24, 27}. Counting the faces at just one of those sites selects the 13-vertex model.

FIG candidate_table

:: Table 10. All five models give 1,024 hits at the midpoint. Endpoint hits combine C and D.

## A short proof for the last observation

A face center at position 9 requires 18 − 18/k = 9, hence k = 2. Each such face joins C to one of the n − 2 vertices other than C and D. Exactly eleven hits at 9 therefore imply n = 13. Positions 12 and 15 require sizes 3 and 6 respectively. Together these three complete layers exhaust the observed total.

> C(13, 2) + C(13, 3) + C(13, 6) = 78 + 286 + 1,716 = 2,080

No other layer can fit. The four competitors give ten hits at 9. Once the six positions are known, one yes-or-no question suffices. Does the count at 9 exceed ten? We chose that threshold after comparing the candidates. The proof assumes complete layers, the 37-point grid and the specified total.

**Two different uses of dimension.** The 12-vertex example on page 14 has 1,210 selected faces. It lies outside this 2,080-face comparison. Its six locations agree, even though its multiplicities differ. The 13-vertex example uses the index sizes of equation (10) in [5]. Our Euclidean projection is an additional construction and implies no physical dynamics.

## Reproduce Appendix C

From the study directory, run python -B gold-edge/verify.py. The six-points folder includes an integer projection check, a separate binomial calculation, the sampled triangle unions, a ledger of all 144 edges and all 51 model comparisons. Open Gold_Edge_Lab.html in that folder to change the face sizes and inspect the counts offline.

:: Revision 1.2 adds Appendix C. The centroid rule and the inverse controls were developed after the score was known. These examples test identifiability under declared observation rules.
