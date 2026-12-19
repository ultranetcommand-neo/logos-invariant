# The gold edge challenge

**Can you recover the source, or must you ask for another measurement?**

Give a solver this page alone for an independent attempt. Record its answers before opening the scripts or result tables. This is a public exercise. The inputs were chosen with knowledge of the examples.

## Rules

A candidate is a pair (n, R). There are n labelled vertices and R is a set of distinct integers from 1 to n − 1. For each r in R, select every r-element subset of the vertices exactly once. Exclude the empty set and the full set. A selected face need not have its smaller faces selected. Two candidates differ when n or R differs. No value of n or number of layers is supplied.

Choose two distinct labels C and D. Count the selected faces that contain both, including the edge itself if selected. Call this B. A separate instrument reports three counts in order.

1. Faces containing C and excluding D.
2. Faces containing both or neither.
3. Faces containing D and excluding C.

The total is exactly **2,080** in every trial. Treat missing entries as unknown. Begin each row from scratch.

| Trial | B | Three-way reading |
|---|---:|---|
| A | unknown | unknown |
| B | 342 | unknown |
| C | 396 | unknown |
| D | 396 | (528, 1,024, 528) |
| E | 343 | unknown |

## What to return

- Explain why your search stops. Give the number of compatible models in every trial and all surviving pairs (n, R) for B through E.
- Report **unique** for one model, **ambiguous** for several or **inconsistent** for zero. For any uniquely recovered model compute the withheld three-way reading.
- In trial D, if multiple sources fit, give a yes-or-no question to the original source that separates them if possible. Show why the amount of additional information you request is necessary.
- Test the following operation on trial D. Hide one vertex label everywhere it occurs, keep all resulting subsets with multiplicities and renumber the remaining labels in order. Can two different source families produce the same visible collection if the larger family undergoes this operation?

## Check your work

With a local copy of this folder, use Python 3.11 or later. No dependencies or network connection are needed.

```sh
python -B verify.py
```

[See the solution and the commands for each trial](README.md)
