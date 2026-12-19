# The Shadow and the Source

**When can a finite lattice be recovered from its projections?**

Matthew Scott Gibson · Crimson University · Crimson Symphony Media LLC · CU-SHADOW-01 · Research preprint · 19 December 2026 · v1.2

[Read the fifteen-page paper](The_Shadow_and_the_Source.pdf) · [Start the experiment](lab/START_HERE.md) · [Inspect the results](results/) · [Cite this study](CITATION.cff)

A camera looking along the body diagonal of a labelled 4 × 4 × 4 lattice sees 37 marks. The nearest three faces could be occupied, the whole cube could be full, or the camera could be looking at one of **937,852,533,135** compatible sources. The lab asks which measurement would tell you what was actually there.

## Six points on the gold edge

[Illustrated Appendix C](The_Shadow_and_the_Source.pdf#page=13) · [Diagram](gold-edge/six-points/Six_Points.svg) · [Proof and controls](gold-edge/six-points/README.md) · [Download the study ZIP](https://github.com/ultranetcommand-neo/logos-invariant/raw/main/research/Gold_Edge_Six_Points.zip)

Projecting the centers of faces with 2, 3 and 6 vertices onto the 37-point edge gives three pairs around 18. Five of the 51 models with 2,080 faces reproduce the same positions. Only one also puts eleven centers at site 9. Page 14 explains the additional choice behind 6,660 + 6 and shows what changes when nine-vertex faces are included.

## Gold edge challenge

[Start with the question](gold-edge/CHALLENGE.md) · [Explanation and commands](gold-edge/README.md) · [All 51 candidates](gold-edge/results/models.csv)

Pages 11–12 reverse the simplex face counts. With 2,080 selected faces, a count of 342 containing both endpoints of a marked edge uniquely identifies 13 vertices and the sizes 2, 3 and 6. At 396 the solver reports three alternatives. Adding the split (528, 1,024, 528) leaves two. The downloadable scripts test every admissible vertex count and all 13 label erasures for the ambiguous pair.

## Try the three offline experiments

Download the raw HTML file from GitHub and open it locally in a modern browser. Each works offline on its own.

1. **[Blind reconstruction](lab/The-Shadow-and-the-Source.html)**. Choose an answer and compare the 37-site and 64-site models. Tilting your proposal changes what you see. Taking a second image measures the hidden object. Save a trial and replay it, or start with [the four synthetic records](lab/examples/).
2. **[Four views](four-views/The_Shadow_and_the_Source.html)**. Compare two 37-point objects with identical line counts along all four directions. One has three connected components and the other has one. Checking the origin settles the question.
3. **[Six points on the gold edge](gold-edge/six-points/Gold_Edge_Lab.html)**. Switch the number of vertices, the allowed face sizes and the numbering convention. Inspect every projected count and the extra pair at 16 and 20.

[Initial image](lab/views/01-Blind.png) · [Tilted 37-site proposal](lab/views/02-Model-A.png) · [Tilted 64-site proposal](lab/views/03-Model-B.png)

## Results in the paper

| Pages | Finding | Reproducible evidence |
|---|---|---|
| 1–3, 9 | The 39-site trial goes from 937,852,533,135 alternatives to 11,943,936, then 3, 2 and 1. A different trial guesses correctly while every alternative is still possible. | [Audit](results/audit.json) · [33 grid checks, 2D through 12D](lab/examples/dimensions.csv) |
| 3 | Stack sizes and both endpoint depths leave 125,047,004,418 side-four sources in pairs. One interior reading separates each pair. | [Recount](verify.py) · [Trial 02](lab/examples/02-same-depths.json) |
| 4 | The exact (4, 2, 3) camera separates sites through side four. Both full binary views admit 729 sources at side five. At side six two 215-point objects also agree in counts and both endpoints on every primary ray. | [Coordinates and deletion tests](results/cameras.json) |
| 5–6 | The sharp uniform square-pixel pitch bound is 1/√6 for sides three and four in this camera frame. The sweep groups all 5,103 side-three sources at 192 settings. | [All calibrated results](results/pixels.csv) |
| 7 | Four directions admit 2,113,064 solutions given binary images and the total of 37. Exact line counts reduce this to two sources with different connectivity. | [Coordinates, edges and components](results/four_views.txt) |
| 8 | The arithmetic motivating the study and a proposed decision rule for Q are separated from the reconstruction results. | [Derivation](lab/MATH_AND_METHOD.md) · [Manuscript](paper/manuscript.md) |
| 10 | Pooling all 16 offsets lost zero previously unique trials at every sampled pitch. Assuming zero offset instead made 76,545 of 81,648 trials inconsistent at pitch 0.5. | [Unknown and assumed offsets](results/phases.csv) |
| 11 | The 342 count identifies one of 51 models. The omitted split follows from the recovered model. | [All ranks and endpoint counts](gold-edge/results/models.csv) |
| 12 | Two different vertex counts fit the 396 case with the split. One additional bit from the source resolves the tie. | [Erasure check](gold-edge/results/control.txt) |
| 13–15 | Six sites match on all 144 edges. Five complete-layer models share them and one matches the count at site 9. | [Edges](gold-edge/six-points/results/edges.csv) · [Controls](gold-edge/six-points/results/controls.csv) · [Inverse comparison](gold-edge/six-points/results/models.csv) |

**What the sensor reads.** The primary diagonal image is fully lit. The secondary camera uses half-open square pixels with a binary occupancy reading. The two offset columns in pixels.csv are integers in quarter-pixel units. At pitch 0.5 the settings (0, 0), (0, 2) and (1, 0) identify 162, 5,103 and 0 sources respectively. The sweep is synthetic and exhaustive for these settings. The clean exact-camera lab does not simulate this sensor.

**What the offset test counts.** In phases.csv a trial is a source and a true offset. A distinct image is a set of signed pixel addresses. A shared image occurs at more than one offset. The hidden-offset decoder pools distinct source identities compatible with those addresses. The four zero_* columns classify trials when the decoder always assumes the first offset. No result here covers arbitrary phase, noise or physical cameras.

## Reproduce the paper

Run from this directory with Python 3.11 or later. The default check uses only the standard library. The repository's top-level verification command includes this check.

```sh
python -B verify.py
```

For the second sensor implementation and the JavaScript tests, install Node.js (tested on v24) and run

```sh
python -B verify.py --full
```

The checks read both checksum lists and regenerate the result files in memory. The [gold edge verifier](gold-edge/verify.py) also compares independent enumerations and checks the solver on unique, ambiguous and inconsistent readings. [audit_lab.py](audit_lab.py) checks 18,802 observation groups and the four trials. [cameras.py](cameras.py) tests exact directions and the three deletion pairs. [verify_shadows.py](four-views/verify_shadows.py) checks the four-view construction. [pixels.py](pixels.py) and [phases.py](phases.py) use integer arithmetic. [pixel_reference.py](pixel_reference.py) generates explicit signed images and checks every floor by integer inequalities. The JavaScript checks compare regenerated examples, test 1,200 cases and reject altered records. See [the lab verification notes](lab/VERIFICATION.md) for the trial format.

To typeset the PDF in a working copy, use the bundled fonts and the pinned ReportLab version. The builder writes the PDF in this directory. Run the file checks before rebuilding, since PDF bytes can vary across environments.

```sh
python -m pip install -r paper/requirements.txt
python -B paper/build.py
```

The [manuscript source](paper/manuscript.md) uses page separators, figure directives and table width rows interpreted by [build.py](paper/build.py). The builder draws vector figures from the geometry and result tables, including the simplex comparisons in Appendices B and C. Preserve the study folder layout for offline replication.

## Scope and provenance

The source family has binary occupancy, a known grid and a fixed primary image. The proof of the resolution bound applies to calibrated offsets. The offset experiment uses a finite set. The four-view experiment has different cameras and a known population. The paper proposes checking whether all compatible task records authorize an action before Q proceeds. Deployed agent performance, real sensors and predictions from textual patterns remain untested here.

The original lab HTML, modules, screenshots, records and verification programs are retained. The two introductory notes clarify the scope of the camera results. The private review prompt is omitted and the public lab manifest has been regenerated. The four-view demonstration and the independent reproduction scripts are alongside the original lab. ChatGPT assisted with analysis, drafting, code and checks. This preprint has not undergone peer review.

Use the [repository licence](https://github.com/ultranetcommand-neo/logos-invariant/blob/main/LICENSE) and [notice](https://github.com/ultranetcommand-neo/logos-invariant/blob/main/NOTICE) for the applicable terms. The [font directory](paper/fonts/) includes the Inter and Lora licence texts. Cite the preprint and record the Git commit for the exact files used.

## Revision history

- **19 December 2026 · v1.2** adds the illustrated centroid rule, the grid and face-size controls, the 51-model comparison, a third offline lab and verification code. The abstract and page 8 point to Appendix C.
- [19 December 2026 · v1.1](https://github.com/ultranetcommand-neo/logos-invariant/tree/2366971c2275b40688d3d571f854b69a7f07adb5/research/shadow-and-source) adds the gold edge experiments, Appendix B, all 51 models, a solver and automatic replication checks. Pages 1–10 retain the previous lattice results.
- [18 December 2026 · v1.0](https://github.com/ultranetcommand-neo/logos-invariant/tree/0fc6be3f0d09af52a28fa103a1197428b4a2d8ab/research/shadow-and-source) contains the original lattice study and two offline browser labs.
