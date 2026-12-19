# Minority-preserving paths in spin ice and a sharp two-step bound

Matthew Scott Gibson · Crimson Symphony Media LLC · 18 December 2026 · Preprint v1

[Read the eight-page paper](Spin_Ice_Two_Step_Bound.pdf) · [Manuscript source](paper/paper.typ) · [Computational data](experiments/results/) · [All 19,683 spin configurations](verification/extensions.csv)

How far must a mobile charge in spin ice travel before it can change its minority-spin label? If one hexagon of the corresponding honeycomb layer passes through that charge and its other five sites are neutral, **at most two preserving hops suffice**. The switch can be the third hop. The proof uses a tree of allowed moves. Section 3 gives infinite and finite examples that attain the bound.

![A path from A000 through B100 and A130 to a switch at B131](paper/witness.svg)

In this example the minority labels along the route are **0, 0, 0, 1**. A walker can ignore an available switch or backtrack. With an otherwise neutral layer and uniform choices among preserving moves, the expected number of hops until the first opportunity is at most three. Section 5 studies a nearby fixed charge that changes the waiting time.

## Check the paper

Run these commands from this directory. The default check needs only Python 3.11 or newer and no network. Leave Python assertions enabled.

```sh
python -B verify.py
```

The check validates the file manifest, runs five rejection tests, examines every full configuration twice, checks exact first-passage means and replays finite and bulk examples. It also recomputes the 16-spin control and the projection, then checks the paths against the stored transition tables. To run the second implementation alone, use the following command.

```sh
python -B verification/independent.py verification/extensions.csv
```

To regenerate the large tables and solve the matching problems, use a Python 3.12 environment with the pinned packages. Installation is the only step that may require a network connection.

```sh
python -m pip install -r requirements.txt
python -B verify.py --full
```

The full run uses temporary directories. It compares discrete results exactly and floating-point fields with relative and absolute tolerances of 1e-11. Several global matchings can realize the same local pattern. The check validates every regenerated charge vector and compares the full mapping from local orientations to distances. Both modes leave the tracked data unchanged.

To regenerate all five SVG figures and overwrite the PDF, run `python -B paper/build.py` with the pinned Typst package. Build in a copy if you want to compare platform-dependent PDF bytes. For a standalone audit of the distributed files on Linux, run `sha256sum -c SHA256SUMS`.

## What is counted

Fix a positive charge at A000 with minority label 0. Each of its three first neighbors and six second neighbors in the honeycomb layer is neutral. Once the parent spin is fixed, each site has three choices. All 3⁹ local assignments extend to the periodic 256-spin sample with a fixed negative charge at B222, seven bonds away.

| Minimum preserving hops to an available switch | Labelled patterns |
| --- | ---: |
| 0 | 18,954 |
| 1 | 728 |
| 2 | 1 |
| **Total** | **19,683** |

Each row of the CSV supplies one complete configuration per local pattern. These counts give every local pattern equal weight. A thermal sample would depend on the global completions, energies and dynamical rules. No material measurements or fitted rates enter the study.

## Reproducibility map

| Question | Program and evidence |
| --- | --- |
| Does every patch extend, and what is the shortest route? | [Bipartite matching and breadth-first search by spin flips](verification/routes.py) and [a separate reconstruction from local words](verification/independent.py) |
| Does the sharp example extend beyond periodic boundaries? | [Integer-coordinate construction](verification/bulk.py) checks 9,826 sites and six long paths. Section 3 proves the infinite case. |
| What does a random walker see? | [Exact rational equations and symmetry checks](verification/walk.py) with [expected results](verification/walk.json). [One-pin examples](verification/pin.py) solve the two finite cases in Section 5. |
| Can errors be detected? | [Five corruption tests](tests/test_rejections.py) reject missing and duplicate patches, malformed words, a flipped bond and a false distance. |
| How does the local field depend on the model? | [Local dipoles, 25-spin shells, axial distortions and label permutations](experiments/audit.py) with [summary statistics](experiments/results/summary.json) |
| What happens in a small periodic cell? | [Exact 16-spin enumeration and annihilation controls](experiments/cell_control.py), [results](experiments/results/cell_control.json) and [component reconstruction](experiments/paths.py) |
| How does the four-cube project to moments? | [Projection and hull tests](experiments/shadow.py) and [all 16 inputs](experiments/results/shadow.csv) |

[Data conventions](DATA.md) cover bit order, labels, units and the additional controls. The paper references prior work and states the model assumptions. This is an analytical and computational preprint awaiting peer review.

## Citation and reuse

Cite Matthew Scott Gibson, *Minority-preserving paths in spin ice and a sharp two-step bound*, The Logos Invariant, research/spin-ice, version 1 (2026). Include the commit used for replication. [Citation metadata](CITATION.cff) · [Author profile](https://www.mattgibson.net)

The [repository notice](https://github.com/ultranetcommand-neo/logos-invariant/blob/main/NOTICE) covers the Python software (Apache-2.0), original numeric data and derived tables (CC BY 4.0), and writings and artwork. The bundled Inter fonts carry their [own license](paper/inter-OFL.txt).
