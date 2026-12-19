"""Gold edge challenge: when does the same inverse search have two answers?

Run python Gold_Edge_342_vs_396.py with Python 3.9+ and no dependencies.
For n labels and a set R of sizes in 1,...,n-1, select every subset of
each size in R exactly once. No empty or full face. Fix edge labels 0,1.
In addition to the total and the number containing both labels, require
528 containing only 0, 1024 both or neither, 528 containing only 1.

342 comes from the 13-label (2,3,6) example. 396 is a deliberately selected
control from the enumeration. These are synthetic tests of identifiability.
A shadow here erases a label in every selected subset. This is a restriction
of incidence data, not a spatial photograph or an assertion about physics.
"""
from collections import Counter
from itertools import combinations
from math import comb

TOTAL = 2080


def models(total):
    # Each nonempty proper layer costs at least n. Above 65 vertices
    # even a two-subset layer exceeds 2,080 and so do all interior layers.
    for n in range(2, total + 1):
        sizes = range(1, n) if comb(n, 2) <= total else (1, n-1)
        partial = [(0, ())]
        for r in sizes:
            cost = comb(n, r)
            partial += [(a + cost, R + (r,)) for a, R in partial if a + cost <= total]
        for a, R in partial:
            if a == total:
                yield n, R


def both_count(n, ranks):
    return sum(comb(n-2, r-2) for r in ranks if r >= 2)


def read_faces(n, ranks):
    # Enumerate actual faces independently of the binomial edge calculation.
    counts = [0, 0, 0, 0]
    for r in ranks:
        for f in combinations(range(n), r):
            counts[(0 in f) + 2*(1 in f)] += 1
    neither, c, d, both = counts
    return c, both, neither, d


def faces(n, ranks):
    return [f for r in ranks for f in combinations(range(n), r)]


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to enable checks.")
    cases = {m: read_faces(*m) for m in models(TOTAL)}
    assert len(cases) == 51
    for m, row in cases.items():
        assert sum(row) == TOTAL and both_count(*m) == row[1]
    split = {m: b for m, (c, b, neither, d) in cases.items()
             if (c, b + neither, d) == (528, 1024, 528)}
    assert len(split) == 16
    print("Models giving 2080 faces:", len(cases))
    print("Models also giving the fixed three-way split:", len(split))
    for k in (342, 396):
        loose = [m for m, row in cases.items() if row[1] == k]
        matches = [m for m, b in split.items() if b == k]
        print("Both endpoints:", k, "| total and both only:", len(loose))
        print("With the three-way split:", matches)
        if k == 342:
            assert loose == matches == [(13, (2, 3, 6))]
        else:
            assert len(loose) == 3
            assert matches == [(12, (2, 3, 5, 6, 10, 11)), (13, (3, 6, 11))]

    small, large = [faces(*m) for m in matches]
    assert len(large) == len(small) == len(set(small)) == TOTAL
    # A size-r layer becomes layers r and r-1 on deleting any one label.
    # The three resulting pairs of sizes are disjoint. Count multiplicities.
    for hidden in range(13):
        projected = Counter(
            tuple(i - int(i > hidden) for i in f if i != hidden) for f in large
        )
        assert projected == Counter(small)
    print("All 13 erasures give exactly the same 2080 subsets after relabelling.")
    # Ask the original source whether the two-label subset {0,1} itself
    # was selected. This is additional information outside the projection.
    assert (0, 1) in small and (0, 1) not in large
    print("Was the edge itself selected? 12 labels: yes. 13 labels: no.")
    print("PASS")


if __name__ == "__main__":
    main()
