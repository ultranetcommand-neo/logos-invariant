"""Check the 13-label comparison with equations (10), (11), (13) and (15).

Run with Python 3.11+ and no external dependencies. The three columns
count subsets containing C alone, both or neither, and D alone.
"""

from collections import Counter
from itertools import combinations
from math import comb

LABELS = "ABCDEFGHIJKLM"
DEGREES = (2, 3, 6)
GRADES = (1, 0, -1)


def split(c, d, p):
    subsets = combinations(LABELS, p)
    counts = Counter(int(c in face) - int(d in face) for face in subsets)
    return tuple(counts[grade] for grade in GRADES)


def main():
    checked = 0
    for c, d in combinations(LABELS, 2):
        rows = []
        for p in DEGREES:
            row = split(c, d, p)
            one = comb(11, p - 1)
            neutral = comb(11, p) + comb(11, p - 2)
            if row != (one, neutral, one) or sum(row) != comb(13, p):
                raise ValueError((c, d, p, row))
            rows.append(row)
            if c + d == "CD":
                print(f"p={p}  C only, both or neither, D only = {row}  total={sum(row)}")
        totals = tuple(map(sum, zip(*rows)))
        if totals != (528, 1024, 528) or sum(totals) != 64 * 65 // 2:
            raise ValueError((c, d, totals))
        checked += 1
    if checked != 78:
        raise ValueError(f"Expected 78 edges, checked {checked}")
    print(f"PASS All {checked} edges give 528 + 1024 + 528 = 2080.")


if __name__ == "__main__":
    main()
