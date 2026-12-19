# The Shadow and the Source
**Matt Gibson · Crimson University · Logos Invariant · CU-SHADOW-01**
December 18, 2026 · Computational experiment · Version 1

## The question Matt wanted to test

A picture shows 37 points. Can you tell how many points were in the object that cast it? If several different objects would give you the same picture, what else would you need to measure to identify the original?

This experiment grew out of a conversation about the Logos Star, the numbers 19 and 37, and how higher-dimensional objects look when projected into fewer dimensions. A picture of a 4 × 4 × 4 lattice viewed corner-on suggested a way to turn the idea into a reproducible test. The experiment starts with the shadow and asks the observer to work backwards.

**The headline result** is that a completely lit 37-mark diagonal image is compatible with **937,852,533,135** different occupied-site patterns on the specified grid. The smallest contains 37 points and the largest 64. The image alone cannot decide between them. The instrument called **Second view** measures the hidden object along a different, specifically chosen direction. In the ideal model this identifies every occupied site.

## Try it in two minutes

1. Extract the ZIP and open [The-Shadow-and-the-Source.html](The-Shadow-and-the-Source.html) in a browser. Everything runs locally. Leave the grid set to four sites along each edge.
2. Decide what you can prove from the 37 marks. Choose an answer to unlock the tools.
3. Try **Model A · 37**, then **Shadow**. Try **Model B · 64**, then **Shadow** again. Both return to the same 37 marks. Each model is a possible reconstruction.
4. **Tilt model** rotates your current proposal. It shows the consequences of your guess without collecting evidence. **Second view** measures the hidden source. Watch what happens to the number of compatible sources when you use it.
5. Start a new mystery. Try **Stack sizes**, **First depths** and **Last depths** before using the second camera. Watch the point count and number of possible arrangements separately. Results vary with the hidden object.
6. **Reveal the source** compares your current proposal with the answer and reports the shortest successful measurement set for that particular trial. Save its JSON to keep a record. **Replay a saved trial** checks a file and reports its result without restoring the original interactive session.

If you cannot run the browser, compare [the initial shadow](views/01-Blind.png), [37 points tilted](views/02-Model-A.png) and [64 points tilted](views/03-Model-B.png). The tilted pictures illustrate two proposals before taking a new measurement.

## The example worth discussing first

Open [trial 02](examples/02-same-depths.json) and [trial 03](examples/03-second-view.json). Both use the same hidden 39-point source. Each of 36 outer rays has one point at its first site. The central ray has three points in four sites. Read the following patterns from the nearest site to the farthest.

| Possibility | Depth 0 | Depth 1 | Depth 2 | Depth 3 | Count |
|---|---|---|---|---|---:|
| Hidden source | Filled | Filled | Empty | Filled | 3 |
| Other reconstruction | Filled | Empty | Filled | Filled | 3 |

Both have the same first point, last point and total. The unresolved question is which interior site is empty. A single targeted yes/no question would distinguish them. The second camera also resolves the ambiguity, with many more readings.

| Evidence accumulated in this example | Possible sources | Total points | Bits for a fixed-length index |
|---|---:|---:|---:|
| Original shadow | 937,852,533,135 | 37–64 | 40 |
| Add stack sizes | 11,943,936 | 39 | 24 |
| Add first depths | 3 | 39 | 2 |
| Add last depths | 2 | 39 | 1 |
| Add second image | 1 | 39 | 0 |

[Trial 01](examples/01-shadow-only.json) shows how the full grid and the 37 nearest sites can be confused. [Trial 04](examples/04-correct-guess.json) makes a subtler point. The guess happened to be right while the evidence still allowed every one of the original alternatives. The software records a correct guess and a unique inference separately.

## Why this matters to Crimson OS

Imagine Q receives a summary of two jobs that both say “prepare the draft.” One job has a spending limit of zero and the other allows 30 dollars. If the summary omits the limit, Q cannot recover it from those words. The useful response is to retrieve the original assignment or ask for the missing constraint. The same principle applies when two photos might show the same loaf of bread.

The lab gives a small, exact example of how to detect an ambiguity, show two competing explanations, and ask a question that separates them. Applying that idea to real software or photographs would require a separate model and tests. This package makes no claim that text, identity, a birth date or theological meaning can be decoded from an image.

## Further reading

Read [the math and assumptions](MATH_AND_METHOD.md) next. [Verification](VERIFICATION.md) identifies which claims were checked and how to repeat them. The examples are deliberately constructed test cases. No personal records are needed.

| Files | Use |
|---|---|
| `The-Shadow-and-the-Source.html` | Complete offline experiment, including its styles and logic |
| `site/university/bricks/shadow/` | Original model, lab interface and stylesheet |
| `site/university/bricks/core/brick-export.mjs` | Shared download helper used in the modular version |
| `verify_python.py` | Independent calculation in standard Python |
| `verify-shadow.mjs` and `examples.mjs` | Original JavaScript checks and reproducible example generator |
| `examples/` | Four compatible JSON trials and a CSV covering 33 grid and dimension combinations |
| `views/` | Three screenshots from the offline lab |
| `CHECK_RESULTS.txt` and `SHA256SUMS.txt` | Test output and file integrity information |

This is a portable research copy. See the [paper and extended experiments](../README.md) for the resolution sweep and the larger grids. The University portal, network addresses, administrative tools, server backups and unrelated materials are omitted.
