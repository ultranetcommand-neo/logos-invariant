"""Reconstruct preserving components and solve for the mean time to first opportunity.

Use exact fractions. Every blocked site has three equally likely moves because
the pinned charge is outside the chosen layer. The unit of the linear system
is one hop. To convert to time with rate s per edge, divide by 3s.
"""

from collections import Counter, deque
import csv
from fractions import Fraction
from itertools import permutations, product
import json
from pathlib import Path

from independent import ROOT, PIN, across, decode, check_sharp_routes

HERE = Path(__file__).resolve().parent
REFERENCE = "35663666366c36c63ca3336336533533c6aa633363336933a3aa63336a33953e"


def mean_moves(adj):
    """Solve (3 I - adjacency) h = 3 with zero boundary data."""
    vertices = list(adj)
    n = len(vertices)
    a = [
        [Fraction(3 * (v == w) - (w in adj[v])) for w in vertices] + [Fraction(3)]
        for v in vertices
    ]
    for i in range(n):
        assert a[i][i] > 0
        a[i] = [v / a[i][i] for v in a[i]]
        for j in range(n):
            if j != i and a[j][i]:
                a[j] = [v - a[j][i] * w for v, w in zip(a[j], a[i])]
    h = dict(zip(vertices, (row[-1] for row in a)))
    assert all(3 * h[v] == 3 + sum(h[u] for u in adj[v]) for v in adj)
    return h


def component(words):
    """Traverse all physical preserving moves. Check every re-rooted state."""
    states = {ROOT: words}
    queue = deque([ROOT])
    edges = {}
    targets = set()
    while queue:
        v = queue.popleft()
        state = states[v]
        assert state[v] == 14
        edges[v] = set()
        for j in (1, 2, 3):
            w = across(v, j)
            assert w != PIN and state[w].bit_count() == 2
            assert not state[w] & (1 << j)
            if state[w] & 1:
                targets.add(v)
                continue
            moved = state.copy()
            moved[v] ^= 1 << j
            moved[w] ^= 1 << j
            edges[v].add(w)
            if w in states:
                assert moved == states[w], "a second configuration at one root"
            else:
                states[w] = moved
                queue.append(w)
    assert all(v in edges[u] for v in edges for u in edges[v])
    assert sum(map(len, edges.values())) == 2 * (len(states) - 1)
    assert all((v in targets) == (len(nbr) < 3) for v, nbr in edges.items())
    blocked = {v: nbr - targets for v, nbr in edges.items() if v not in targets}
    for v, nbr in blocked.items():
        if len(nbr) == 3:
            assert all(blocked[u] == {v} for u in nbr)
    h = mean_moves(blocked)
    assert max(h.values(), default=0) <= 3
    return len(states), h.get(ROOT, Fraction(0)), blocked


def symmetric_checks(state):
    """Put the sharp example at both sublattices, both signs and all 24 label orders.

    Permuting labels permutes the four primitive step vectors up to a common
    translation on the B sublattice. The inversion A(x)<->B(-x) swaps the two
    sublattices. Occupancies are local, so spin reversal complements each word.
    """
    labels = range(4)
    e = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)]
    for perm, reflected, reverse in product(permutations(labels), (False, True), (False, True)):

        def transform(site):
            side, *x = site
            y = [
                sum(x[i] * (e[perm[i + 1]][t] - e[perm[0]][t]) for i in range(3))
                + (side == "B") * e[perm[0]][t]
                for t in range(3)
            ]
            if reflected:
                side = "B" if side == "A" else "A"
                y = [-z for z in y]
            return (side, *(z % 4 for z in y))

        words = {
            transform(v): sum(
                1 << perm[j] for j in labels if (bool(word & (1 << j)) != reverse)
            )
            for v, word in state.items()
        }
        assert len(words) == 128
        for v in words:
            assert all(
                bool(words[v] & (1 << j)) != bool(words[across(v, j)] & (1 << j))
                for j in labels
            )
        for order in permutations(perm[1:]):
            work = words.copy()
            v = transform(ROOT)
            for step, j in enumerate(order):
                u = across(v, j)
                assert work[v].bit_count() == (1 if reverse else 3)
                assert bool(work[v] & (1 << j)) != reverse and work[u].bit_count() == 2
                work[v] ^= 1 << j
                work[u] ^= 1 << j
                assert work[v].bit_count() == 2
                v = u
                m = next(k for k in labels if bool(work[v] & (1 << k)) == reverse)
                assert m == (perm[0] if step < 2 else order[0])


def run(path=HERE / "extensions.csv"):
    # Check finite paths using first-step equations with rational arithmetic.
    for n in range(1, 25):
        pathgraph = {i: {i - 1, i + 1} & set(range(n)) for i in range(n)}
        y = mean_moves(pathgraph)
        assert max(y.values()) < 3 and all(y[i] == y[n - 1 - i] for i in y)
    ref = decode(REFERENCE)
    check_sharp_routes(ref)
    symmetric_checks(ref)
    size, mean, block = component(ref)
    assert size == 13 and mean == 3 and len(block) == 4
    summary = Counter()
    with path.open(newline="") as f:
        for row in csv.DictReader(f):
            size, mean, block = component(decode(row["state_hex"]))
            d = 0 if ROOT not in block else (2 if len(block[ROOT]) == 3 else 1)
            assert d == int(row["distance"]) and (mean == 3) == (d == 2)
            summary[d] += 1
    assert summary == {0: 18954, 1: 728, 2: 1}
    return {
        "checks_by_distance": dict(sorted(summary.items())),
        "reference_sites": 13,
        "reference_mean_hops": 3,
        "reference_symmetries": 96,
        "routes_per_symmetry": 6,
        "path_lengths_checked": [1, 24],
    }


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    print(json.dumps(run(), indent=2))
