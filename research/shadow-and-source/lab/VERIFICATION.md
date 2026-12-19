# Verification and file guide

## Quick checks

Use the package root as the working directory. These checks require no network or additional packages. The Python and Node commands are independent. A reader with access only to Python can reproduce the main results.

    python verify_python.py
    node verify-shadow.mjs
    node examples.mjs

The first command works with Python 3.9 or later. It independently groups grid points by coordinate differences, enumerates nonempty subsets on each ray, and filters them using the recorded observations before checking the answer key. It checks the dimension table and the side-five counterexample in the math guide. It does not import the JavaScript implementation.

The second runs the original JavaScript suite. There are 48 small exhaustive cases (three admissible side-two patterns × 16 instrument subsets) and 1,152 structured cases (three sizes × 24 iterations × 16 subsets). The latter can revisit a pattern. The 1,200 checks are not 1,200 statistically independent observations.

The third compares the four supplied examples and CSV with fresh outputs from the original solver. It also checks that an edited verdict fails. Use `node examples.mjs --write` only to regenerate the supplied example files in a working copy. The JavaScript was tested with Node 24.

[CHECK_RESULTS.txt](CHECK_RESULTS.txt) records the packaging run. The [checksum file](SHA256SUMS.txt) lists SHA-256 digests for every other file. Recompute them to check for copying errors. Anyone who can replace the files can also replace that list.

## Reading the trial files

| Field | Meaning |
|---|---|
| `version`, `n`, `direction`, `tiltedDirection` | Format, grid side and camera directions |
| `source`, `attempt` | Lists of bit masks, one per ray, for the answer and the investigator's final model |
| `pick` | Initial answer. Low or high is an exact-count claim. Unknown means the image alone cannot decide. |
| `order`, `data` | Measurements in order and their readings. Depths start at zero. Tilt is a set of projected integer coordinate pairs represented as strings. |
| `stages` | Remaining possibilities, permitted point range and index bits before and after each measurement. Counts are decimal strings. |
| `points` | Hidden source as a coordinate list |
| `trialMatch` | Whether the proposed masks equal the hidden masks |
| `recovered` | Solver's unique answer, or null while alternatives remain |
| `minimumFromStart`, `depthOnlyFromStart`, `minimumExtra` | One shortest measurement set from scratch, one excluding tilt, and one from the final state. Null means impossible with that instrument set. An empty list means already resolved. |

Ray order runs through z, then y, then x with x changing fastest, keeping bases with at least one zero coordinate. Bit zero represents the first site. Mask 11 = 1 + 2 + 8 fills depths 0, 1 and 3. Mask 13 = 1 + 4 + 8 fills depths 0, 2 and 3. The first ray is the central diagonal.

For a blind independent reconstruction, supply only the grid rules, `n`, `order` and `data`. Withhold the source, points, trial, stages and verdicts until after inference. A saved trial contains the answer. Its JSON replay checks internal consistency with the current implementation. It cannot authenticate the observer or prove when a trial took place. Preserve the original property order for JavaScript replay because version 1 compares reserialized JSON.

## What was verified and when

The original private review of the 3D lab independently enumerated all 5,103 admissible side-three sources and checked 18,802 observation groups summed across the eight subsets of the three depth instruments. It also checked separation of all 64 side-four sites by the second camera and the two-pattern ambiguity. Those figures describe the earlier review. The portable checks above have their own narrower scopes.

The working lab was tested at desktop widths of 1,380 pixels and phone widths of 390 and 320 pixels. The site and the single-file version were each tested. The three UI screenshots in this packet were taken separately from the offline lab. The accompanying examples are reproducible synthetic records. They contain no personal observations.

## Source map

- `model.mjs` generates the grid, observes the chosen instruments, counts alternatives, searches instrument subsets, records trials and replays them. The solver accepts rays and measurements without the answer key.
- `lab.mjs` renders the SVG views, controls the blind trial, animates the tilt and manages the file chooser. The browser holds the answer in memory to simulate the experiment. This provides an educational blind trial, with no adversarial secrecy guarantee.
- `lab.css` controls the layout. `brick-export.mjs` handles downloads in the modular version.
- The standalone HTML embeds the lab with a local download helper. It omits the portal navigation. No server, account, login or live site is needed.

Original module hashes are included in the checksum list. The portable wrapper, Python cross-check, examples, reference images and documentation are separate from the deployed lab.
