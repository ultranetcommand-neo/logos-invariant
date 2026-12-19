"""Can a single edge count replace the three-way split? Python 3.9+, offline.

A model is (n, R) with R a subset of {1,...,n-1}. For each r in R select
all r-subsets of the n labels once. Empty and full faces are excluded.
Fix two distinct labels C and D. Model identity includes n and R only.
No dimensionality or list of ranks is supplied to the inverse search.

The value 342 was computed from the known target, so this is a retrospective
check of identifiability, not a blind prediction or a physical test.
Background: Bars, Deliduman and Minic, https://arxiv.org/pdf/hep-th/9904063
equations (10), (11), (13) and (15). Face counts are our comparison.
"""

from itertools import combinations
from math import comb
import sys

TOTAL, BOTH = 2080, 342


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


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to enable checks.")
    candidates = list(models(TOTAL))
    edge = {m: both_count(*m) for m in candidates}
    # This is the entire filter. No value of the three-way split enters.
    survivors = [m for m in candidates if edge[m] == BOTH]
    assert len(candidates) == len(edge) == 51
    assert survivors == [(13, (2, 3, 6))]
    print("Total-only models:", len(candidates))
    print("Survivors after the edge count:", survivors)
    records = {m: read_faces(*m) for m in candidates}
    for m, values in records.items():
        assert sum(values) == TOTAL and values[1] == edge[m] and values[0] == values[3]
    merged = {m: (c, b + neither, d) for m, (c, b, neither, d) in records.items()}
    print("Recovered split:", merged[survivors[0]])
    assert merged[survivors[0]] == (528, 1024, 528)
    assert sum(x == (528, 1024, 528) for x in merged.values()) == 16
    gap = min(abs(k - BOTH) for k in edge.values() if k != BOTH)
    print("Distance to nearest competing edge count:", gap)
    assert gap == 44
    if "--all" in sys.argv:
        print("vertices  ranks  C-only/both/neither/D-only")
        for m in sorted(candidates, key=lambda m: (edge[m], m)):
            print(*m, records[m])


if __name__ == "__main__":
    main()
