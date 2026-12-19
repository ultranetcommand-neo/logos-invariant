"""Exact lattice checks. Run python3 cameras.py for one JSON report on stdout."""

from collections import defaultdict
from itertools import permutations, product
from math import prod
import json


B = (4, 2, 3)
C = (24, 26, 13)


def check(condition):
    if not condition:
        raise ValueError("camera invariant failed")


def diagonal(p):
    x, y, z = p
    return x - z, y - z


def second(p):
    x, y, z = p
    return 7 * x - 11 * y - 2 * z, x + y - 2 * z


def cross_key(p, v):
    """Two independent components of a cross product when v[0] != 0."""
    x, y, z = p
    a, b, c = v
    return a * y - b * x, a * z - c * x


def same_angle(v):
    # Positive sum chooses the forward orientation. Compare squared cosines.
    return sum(v) > 0 and 29 * sum(v) ** 2 == 81 * sum(x * x for x in v)


def rays(points, key):
    groups = defaultdict(list)
    for p in points:
        groups[key(p)].append(p)
    return groups


def grid(n):
    return set(product(range(n), repeat=3))


def inspect_grid(n):
    points = grid(n)
    a, b = rays(points, diagonal), rays(points, second)
    independent = rays(points, lambda p: cross_key(p, B))
    check(set(map(frozenset, b.values())) == set(map(frozenset, independent.values())))
    c_pixels = len({cross_key(p, C) for p in points})
    check(len(a) == n**3 - (n - 1) ** 3 and c_pixels == n**3)
    pairs = sum(len(line) == 2 for line in b.values())
    check(pairs == prod(max(0, n - j) for j in B) and len(b) == n**3 - pairs)

    # Every diagonal contains a site forced by a singleton in the full B image.
    # Hence any nonempty choice per B ray also gives the full diagonal image.
    forced = {line[0] for line in b.values() if len(line) == 1}
    check(set(map(diagonal, forced)) == set(a))
    interior = {p for p in points - forced if min(p) > 0 and max(p) < n - 1}
    check(bool(interior) == (n == 6))

    displacements = [v for v in product(range(1 - n, n), repeat=3) if same_angle(v)]
    check(set(displacements) == (set(permutations(B)) if n >= 5 else set()))
    return dict(
        n=n,
        sites=n**3,
        diagonal_pixels=len(a),
        B_pixels=len(b),
        C_pixels=c_pixels,
        B_double_rays=pairs,
        B_ambiguous_sites_in_diagonal_interiors=len(interior),
        full_diagonal_sources=str(prod(2 ** len(r) - 1 for r in a.values())),
        both_full_images_sources=str(3**pairs),
        nonzero_displacements_tested=(2 * n - 1) ** 3 - 1,
        forward_displacements_at_exact_angle=displacements,
    )


def observations(points):
    a = rays(points, diagonal)
    return dict(
        diagonal=set(a),
        B=set(map(second, points)),
        counts={k: len(r) for k, r in a.items()},
        first={k: min(map(min, r)) for k, r in a.items()},
        last={k: max(map(min, r)) for k, r in a.items()},
    )


def witness(n, p, q, expected):
    full = grid(n)
    left, right = (observations(full - {v}) for v in (p, q))
    equal = {k: left[k] == right[k] for k in left}
    check(p != q and {p, q} <= full and list(equal.values()) == [True, True, *expected])
    for k in ("diagonal", "B"):
        check(left[k] == observations(full)[k])

    # Fixing counts implies exactly one omission. Enumerating those omissions
    # therefore exhausts the sources matching the left-hand observations.
    choices = []
    for v in sorted(full):
        data = observations(full - {v})
        if all(data[k] == left[k] for k in ("diagonal", "B", "counts")):
            choices.append((v, data == left))
    return dict(
        n=n,
        occupied=n**3 - 1,
        omitted_left=p,
        omitted_right=q,
        equal=equal,
        omissions_matching_left_images_and_counts=[v for v, _ in choices],
        omissions_matching_all_left_data=[v for v, ok in choices if ok],
    )


def main():
    check(same_angle(B) and same_angle(C))
    output = dict(
        diagonal=(1, 1, 1),
        B=B,
        C=C,
        grids=[inspect_grid(n) for n in range(2, 7)],
        witnesses=[
            witness(5, (0, 0, 0), B, [False, False, False]),
            witness(5, (0, 0, 0), (4, 4, 4), [True, False, False]),
            witness(6, (1, 1, 1), (4, 4, 4), [True, True, True]),
        ],
    )
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
