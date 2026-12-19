"""Exact projection of 16 four-spin states to total moment. Standard library."""

import itertools as it
from pathlib import Path
import csv
from collections import Counter

V = ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))


def shadow(x):
    # Coordinates are (-sqrt(3)/2)*M, where M uses unit single-spin moments.
    return tuple(sum(a * b for a, b in zip(x, c)) for c in zip(*V))


states = list(it.product((0, 1), repeat=4))


def edges():
    return [
        (a, b) for a, b in it.combinations(states, 2) if sum(i != j for i, j in zip(a, b)) == 1
    ]


def check():
    counts = Counter(shadow(x) for x in states)
    assert counts[(0, 0, 0)] == 2 and len(counts) == 15
    for x in states:
        p = shadow(x)
        q = sum(x) - 2
        assert sum(y * y for y in p) + q * q == 4
        assert all(4 * i == q + 2 + sum(a * b for a, b in zip(p, v)) for i, v in zip(x, V))
    # Supporting planes (v_i-v_j).p = 4 for i != j, exposed exactly by x_i=1,x_j=0.
    hull_edges = set()
    for i, j in it.permutations(range(4), 2):

        def support(x):
            return sum((a - b) * z for a, b, z in zip(V[i], V[j], shadow(x)))

        assert max(map(support, states)) == 4
        face = {x for x in states if support(x) == 4}
        assert face == {x for x in states if x[i] == 1 and x[j] == 0}
        for a, b in edges():
            if a in face and b in face:
                hull_edges.add((a, b))
    assert len(hull_edges) == 24 and len(edges()) == 32
    path = Path(__file__).resolve().parent / "results"
    path.mkdir(exist_ok=True)
    with (path / "shadow.csv").open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["inward", "charge", "p_x", "p_y", "p_z", "location"])
        for x in sorted(states, key=sum):
            w.writerow(
                [
                    "".join(map(str, x)),
                    sum(x) - 2,
                    *shadow(x),
                    ("axis", "corner", "center")[abs(sum(x) - 2)],
                ]
            )
    print(
        "16 states, 32 edges, 15 moment locations, 14 hull vertices, 24 hull edges, 12 rhombi"
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    check()
