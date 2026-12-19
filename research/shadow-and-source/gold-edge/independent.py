"""Independently enumerate the complete-layer models and print CSV to stdout.

Python 3.11+, standard library. Only the total is used to generate candidates.
The search groups complementary layers by cost. Label incidences are measured
by double counting and the deletion check operates on integer bit masks.
"""
import csv
from collections import Counter
from math import comb
import sys
from typing import NamedTuple

TOTAL = 2080


def check(condition, message):
    if not condition:
        raise ValueError(message)


class Record(NamedTuple):
    vertices: int
    ranks: tuple
    total: int
    c_only: int
    both: int
    neither: int
    d_only: int
    neutral: int
    triangle: int
    edge_selected: int


def models():
    # Every nonempty proper layer has at least n faces. Build the left
    # half of each Pascal row by recurrence. Costs increase to the middle.
    for n in range(2, TOTAL + 1):
        groups = []
        cost = 1
        for r in range(1, n // 2 + 1):
            cost = cost * (n - r + 1) // r
            if cost > TOTAL:
                break
            groups.append((cost, r, n - r))

        def visit(i, remaining, ranks):
            if remaining == 0:
                yield n, tuple(sorted(ranks))
                return
            if i < 0:
                return
            weight, lo, hi = groups[i]
            # Choose zero, either one, or both layers. A central layer
            # is self-complementary and can only be selected once.
            yield from visit(i - 1, remaining, ranks)
            if remaining >= weight:
                yield from visit(i - 1, remaining - weight, ranks + (lo,))
                if hi != lo:
                    yield from visit(i - 1, remaining - weight, ranks + (hi,))
                    if remaining >= 2 * weight:
                        yield from visit(i - 1, remaining - 2 * weight, ranks + (lo, hi))

        yield from visit(len(groups) - 1, TOTAL, ())


def measure(n, ranks):
    check(n >= 3 and all(0 < r < n for r in ranks), "invalid model")
    check(len(set(ranks)) == len(ranks), "duplicate layer")

    def containing(k):
        # Each r-face contributes C(r,k) incidences. Symmetry gives the
        # same count for every fixed set of k labels.
        count = sum(comb(n, r) * comb(r, k) for r in ranks)
        value, residue = divmod(count, comb(n, k))
        check(residue == 0, "nonintegral incidence")
        return value

    total, vertex, both, triangle = map(containing, range(4))
    single = vertex - both
    neither = total - 2 * single - both
    check(total == TOTAL and 0 <= triangle <= both <= vertex <= total, "incidence")
    check(neither == sum(comb(n - 2, r) for r in ranks), "neither count")
    return Record(n, ranks, total, single, both, neither, single, both + neither,
                  triangle, int(2 in ranks))


def check_erasure(small, large):
    def masks(row):
        return {m for m in range(1 << row.vertices) if m.bit_count() in row.ranks}

    left, right = masks(small), masks(large)
    check(len(left) == len(right) == TOTAL, "original face count")
    check(3 in left and 3 not in right, "edge membership must distinguish the pair")
    for index in range(13):
        low = (1 << index) - 1
        image = {(m & low) | ((m >> (index + 1)) << index) for m in right}
        # Since the input and target have equal size, equality also rules
        # out two source faces mapping to the same output.
        check(image == left, f"erasing label {index} changed the family")


def verify(rows):
    check(len(set(rows)) == len(rows) == 51, "model count")
    by_n = Counter(row.vertices for row in rows)
    check(by_n == {12: 24, 13: 18, 64: 4, 65: 2, 1040: 1, 2080: 2}, "vertex counts")
    multiplicity = Counter(row.both for row in rows)
    check(Counter(multiplicity.values()) == {1: 16, 2: 8, 3: 5, 4: 1}, "histogram")
    check(min(abs(x - 342) for x in multiplicity if x != 342) == 44, "nearest gap")
    target = Record(13, (2, 3, 6), TOTAL, 528, 342, 682, 528, 1024, 121, 1)
    check([r for r in rows if r.both == 342] == [target], "342 filter")
    check(multiplicity[396] == 3, "396 filter")
    split = [r for r in rows if (r.c_only, r.neutral, r.d_only) == (528, 1024, 528)]
    check(len(split) == 16 and [r for r in split if 6 * r.both < TOTAL] == [target],
          "three-way split and retrospective threshold")
    pair = [r for r in split if r.both == 396]
    check(pair == [
        Record(12, (2, 3, 5, 6, 10, 11), TOTAL, 528, 396, 628, 528, 1024, 166, 1),
        Record(13, (3, 6, 11), TOTAL, 528, 396, 628, 528, 1024, 166, 0),
    ], "ambiguous pair")
    check_erasure(*pair)


def main():
    rows = [measure(n, ranks) for n, ranks in sorted(models())]
    verify(rows)
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(Record._fields)
    for row in rows:
        writer.writerow([row.vertices, " ".join(map(str, row.ranks)), *row[2:]])


if __name__ == "__main__":
    main()
