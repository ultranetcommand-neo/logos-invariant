"""All configurations on the starting site and its first two honeycomb shells.
By default check the supplied examples with standard Python. Pass --generate
to overwrite the adjacent CSV using NumPy and SciPy. The study runner invokes
this option only in a temporary directory.
"""

from itertools import product, combinations
from collections import Counter, deque
import argparse, csv
from pathlib import Path

P = Path(__file__).parent / "extensions.csv"
D = list(product(range(4), repeat=3))
# Spin number 4*x+j points into A(x) for bit 1 and into B(x+e_j) otherwise.
# The shift e_0 is zero. The two site blocks are [0,63] and [64,127].
ends = [
    (i, 64 + D.index(tuple((x[t] + (j == t + 1)) % 4 for t in range(3))))
    for i, x in enumerate(D)
    for j in range(4)
]
incident = [
    sorted([k for k, e in enumerate(ends) if a in e], key=lambda k: k % 4) for a in range(128)
]


def other(v, k):
    return sum(ends[k]) - v


root = 0
partner = 64 + D.index((2, 2, 2))


def lattice_distance(start, finish):
    queue = deque([(start, 0)])
    visited = {start}
    while queue:
        v, d = queue.popleft()
        if v == finish:
            return d
        for k in incident[v]:
            u = other(v, k)
            if u not in visited:
                visited.add(u)
                queue.append((u, d + 1))
    raise ValueError("Disconnected lattice")


assert lattice_distance(root, partner) == 7
need = [2] * 128
need[root], need[partner] = 3, 1


def inward(s, v):
    return tuple(j for j, k in enumerate(incident[v]) if ((s >> k) & 1) == int(v < 64))


def neighborhood():
    levels = [[root]]
    for depth in range(2):
        levels.append(
            [
                other(v, k)
                for v in levels[-1]
                for k in incident[v][1:]
                if other(v, k) not in sum(levels, [])
            ]
        )
    assert list(map(len, levels)) == [1, 3, 6]
    return sum(levels, [])


patch = neighborhood()
assert len(set(patch)) == 10 and partner not in patch
mask = sum(1 << k for k in set(k for v in patch for k in incident[v]))
assert mask.bit_count() == 31


def generate():
    def rec(i, fixed, s):
        if i == 10:
            assert fixed == mask
            yield s
            return
        v = patch[i]
        inc = incident[v]
        shared = [k for k in inc if fixed >> k & 1]
        fresh = [k for k in inc if not fixed >> k & 1]
        assert len(shared) == 1
        # neutral tetrahedron: two A-directed bits in either sublattice
        for selected in combinations(fresh, 2 - ((s >> shared[0]) & 1)):
            yield from rec(
                i + 1, fixed + sum(1 << k for k in fresh), s + sum(1 << k for k in selected)
            )

    yield from rec(1, 15, 14)


def complete():
    import numpy as np
    from scipy.sparse import csr_matrix
    from scipy.sparse.csgraph import maximum_bipartite_matching as match

    # Give each unassigned bond to exactly one available inward slot of an endpoint.
    # The assignment is a bipartite matching. Every answer is checked independently.
    un = [k for k in range(256) if not mask >> k & 1]
    fixed = [k for k in range(256) if mask >> k & 1]
    slot = np.repeat(np.arange(128), need)
    columns = [list(np.where((slot == ends[k][0]) | (slot == ends[k][1]))[0]) for k in un]
    jj = np.array(sum(columns, []), dtype=np.int32)
    ii = np.repeat(np.arange(len(un), dtype=np.int32), list(map(len, columns)))
    slots = np.cumsum([0] + need[:-1])
    local_slot = np.arange(256) - slots[slot]
    for p in generate():
        taken = np.bincount([ends[k][1 - ((p >> k) & 1)] for k in fixed], minlength=128)
        use = local_slot[jj] >= taken[slot[jj]]
        c = np.bincount(ii[use], minlength=len(un))
        indices = jj[use]
        graph = csr_matrix(
            (np.ones(len(indices), dtype="b"), indices, np.r_[0, np.cumsum(c)]),
            shape=(len(un), 256),
        )
        a = match(graph, perm_type="column")
        if min(a) < 0:
            raise ValueError("No extension for " + hex(p))
        yield p + sum(1 << k for k, z in zip(un, slot[a]) if z == ends[k][0])


def depth(s):
    # All neutral destinations. Determine if the moved charge keeps its minority
    # label from the actual post-flip occupations, with no tree assumption.
    now = [(s, root)]
    seen = set(now)
    for d in range(3):
        later = []
        switch_sites = 0
        for t, v in now:
            cur = inward(t, v)
            assert cur == (1, 2, 3)
            available = False
            for j in cur:
                k = incident[v][j]
                u = other(v, k)
                assert u != partner and len(inward(t, u)) == 2
                a = t ^ (1 << k)
                nxt = inward(a, u)
                assert len(nxt) == 3 and len(inward(a, v)) == 2
                if 0 in nxt:
                    available = True
                elif (a, u) not in seen:
                    seen.add((a, u))
                    later.append((a, u))
            switch_sites += int(available)
        if switch_sites:
            if d == 2:
                assert switch_sites == len(now) == 6
            return d
        now = later
    raise AssertionError("two-step counterexample")


def checked(s):
    assert 0 <= s < 2**256 and s & 15 == 14
    assert all(len(inward(s, v)) == need[v] for v in range(128))
    return depth(s)


def run(readonly):
    if not readonly:
        with P.open("w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["state_hex", "distance"])
            for s in complete():
                w.writerow([format(s, "064x"), checked(s)])
    # No duplicates among the local words and 3^9 is the maximum possible.
    unique = set()
    tot = Counter()
    with P.open(newline="") as f:
        for row in csv.DictReader(f):
            s = int(row["state_hex"], 16)
            assert s & mask not in unique
            unique.add(s & mask)
            val = checked(s)
            assert val == int(row["distance"])
            tot[val] += 1
    assert len(unique) == 3**9 and tot == {0: 18954, 1: 728, 2: 1}
    print("Distinct local patterns with verified completions:", len(unique))
    print(
        "Preserving hops to first switching opportunity, counts by minimum distance:",
        dict(sorted(tot.items())),
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--generate", action="store_true", help="Replace extensions.csv in this directory."
    )
    run(not parser.parse_args().generate)
