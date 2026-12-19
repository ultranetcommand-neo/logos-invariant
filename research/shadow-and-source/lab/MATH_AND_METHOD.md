# What the shadow preserves

## 1. Fix the rules before counting

The 3D grid has coordinates from 0 through n−1 on each axis, with n equal to 2, 3 or 4. Each site is empty or occupied by one point. The grid position, orientation and scale are known. Each occupied site matters individually. Two patterns related by a rotation count separately if they occupy different coordinates. There are no connectivity, symmetry or solid-object constraints.

A camera with parallel lines of sight looks along (1,1,1). It returns a set of marks, without brightness or multiplicity. For the trial, every possible ray contains at least one occupied site. The generator chooses a nonempty pattern on each ray. This deliberate restriction keeps the initial picture fixed for each grid size. The result does not describe all possible pictures or arbitrary 3D objects.

## 2. Why 64 sites project to 37 marks

The pair (x−z, y−z) labels a ray. Moving by (1,1,1) leaves both differences unchanged. Conversely, equality of both differences means two points differ by a multiple of that diagonal direction. These coordinates identify coincidences. The drawn image uses perpendicular screen axes for the visual spacing.

Subtract the smallest coordinate from x, y and z. The result is the unique first site on that ray. At least one of its coordinates is zero. The number of first sites is the whole grid minus the sites for which every coordinate is positive.

    H(n,3) = n³ − (n−1)³
    H(4,3) = 64 − 27 = 37
    H(3,3) = 27 − 8 = 19

Filling only those first sites produces the same image as filling the whole cube. A conventional axis-aligned view of the full 4 × 4 × 4 grid would instead have 16 marks. The viewing direction matters.

## 3. Count the possible originals exactly

From a first site (x,y,z), a ray contains n − max(x,y,z) grid sites. Each of k sites has two choices. Exclude the all-empty pattern because the mark is visible. That leaves 2^k − 1 options.

| Sites on one ray | Rays in the 4³ cube | Sites accounted for | Options per ray |
|---:|---:|---:|---:|
| 1 | 18 | 18 | 1 |
| 2 | 12 | 24 | 3 |
| 3 | 6 | 18 | 7 |
| 4 | 1 | 4 | 15 |
| Total | 37 | 64 | |

The rays partition the sites. Every choice on one ray may be paired with every choice on the others. The product is

    1^18 × 3^12 × 7^6 × 15 = 937,852,533,135.

Thus a fixed-length binary label needs 40 bits to specify any member of this family, since 2^39 < 937,852,533,135 ≤ 2^40. In general the minimum is ceil(log₂ C) for C possibilities, zero when C = 1. This is an indexing result. It does not establish a particular sensor cost, expected compressed length or physical storage requirement. The lab reports the shortest successful subset of the four offered instruments separately. It searches using the known source after reveal. That is a retrospective result for that trial, not a prediction of which instrument will work best before observing the scene.

## 4. Why the four measurements differ

**Stack sizes** report the number of occupied sites on each ray. If a ray has k sites and t points, that leaves C(k,t) arrangements. In the 39-point example the outer stacks have size one. The central stack has size three.

    1^18 × 2^12 × 3^6 × C(4,3) = 11,943,936.

**First depths** identify the occupied site nearest the chosen end of each ray. In this example they resolve the outer stacks. The center has its first site filled and needs two more of the three sites remaining, so there are three possibilities.

**Last depths** force the other endpoint to be filled too. Now only the choice of one of the two middle sites remains.

**Second view** returns occupied image coordinates from a second direction. On these grids the solver can read the occupied sites uniquely. The second view is sufficient on its own. The sequence in trial 03 is designed to show successive information gain.

## 5. Why that second camera works and where it fails

The first direction is a = (1,1,1) and the second is b = (4,2,3). Their angle is

    arccos((a · b) / (|a| |b|)) = arccos(9 / √87) ≈ 15.225157°.

The second camera labels a site with the integer pair (7x−11y−2z, x+y−2z). Both coefficient vectors are perpendicular to b. They are independent, so two sites share the same pair exactly when their difference lies along b. For integer coordinates the difference must be an integer multiple of (4,2,3), because the three components have no common divisor above one.

A nonzero multiple changes the x coordinate by at least four. The largest possible change in this lab is three. Thus no two of the 64 sites collide in the second image. The decoder uses exact integer coordinates, independently of display pixels. The stated angle describes one working camera direction. For n ≤ 4, any orientation at this exact angle separates the sites. Indeed a nonzero integer collision vector v would have 29 times its squared coordinate sum equal to 81 times its squared norm, forcing the squared norm to be divisible by 29, while the maximum is 27. This is not a minimum angle. At side five the azimuth matters. The equally tilted direction (24,26,13) separates all sites there. Identifying the coordinates still requires calibration.

**A counterexample at side length five.** Sites (0,0,0) and (4,2,3) now share the second image coordinate (0,0). Both are on different first-camera rays. To show failure of the combined observations, begin with all 125 sites occupied and compare two versions, each missing just one of those sites. Each of the affected original rays has another point, so every first-camera mark survives. Each second image also retains its shared mark. Both images agree for the two different sources. This illustrates the importance of the grid bound.

## 6. What changes in higher dimensions

For d coordinates the diagonal has all entries equal to one. Subtract the last coordinate from each of the others to label a ray. Its representative with minimum coordinate zero is unique. Write H(n,d) = n^d − (n−1)^d and set H(0,d) = 0. A ray with at least k sites must start inside the smaller grid of side n−k+1. The number with exactly k sites is therefore

    g(k) = H(n−k+1,d) − H(n−k,d).

Multiply (2^k − 1)^g(k) over k from 1 to n to obtain the full family size. The CSV records the ray counts and the number of bits for a fixed-length index. For four sites per edge in 12 dimensions, 16,777,216 available sites produce 16,245,775 diagonal marks. Distinguishing all compatible sources by such an index would require 840,829 bits.

The interactive 2D–12D challenge restricts the hidden source to two possibilities, a full grid or only its near faces. The central ray's first site is occupied in both. Its second site is occupied only in the full grid. One well-chosen bit is sufficient and necessary for this pair. The wider family is counted analytically. The lab only reconstructs general site patterns in 3D.

## 7. The Logos connection and its limits

The supplied Logos Star illustration motivates the grouping 7 × 37 + 6 × 19 = 373. The lab takes that description as context and checks arithmetic. A proof of a specific geometric tiling would require coordinates and a check for gaps and overlaps. The cube calculation is independent of any such tiling.

For the triangular numbers T(m) = m(m+1)/2, the related identities include

    19 × 37 = 703 = T(37)
    37 × 73 = 2,701 = T(73) = 4 × 666 + 37
    T(112) = 6,328.

These identities explain the connection to Matt's prior Genesis and Logos T112 work. No textual corpus, translation, gematria convention or verse selection is evaluated here. The experiment establishes an ambiguity under a stated measurement rule. It does not establish a hidden scriptural code, a holographic universe, authorial intent or a method of extracting private facts from an image.

## 8. A next test with finite pixels

A proposed extension would first define physical screen axes, for example divide each integer projection coordinate by the length of its coefficient vector. Keep camera alignment and pixel origin fixed. Quantize both coordinates into square pixels of side s using floor division. Keep a binary mark per occupied pixel. Sweep s over a declared range and record collisions, distinct visible positions and wrong claims of uniqueness. Include a fine-grid control, a coarse control and the side-five counterexample.

The current per-ray solver relies on the exact second view being injective. Rounded pixels can couple several rays. A first test could enumerate all 5,103 admissible side-three sources and group them by identical quantized image pairs. Report a unique recovery only for singleton groups. The companion paper and [pixel experiment](../pixels.py) carry this out separately from the interactive lab. They use the exact first image and quantize the second view along the two perpendicular unit screen axes in Section 5.
