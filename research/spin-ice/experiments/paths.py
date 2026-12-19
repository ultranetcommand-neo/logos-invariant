"""Verify the cube, minority-label rule, slow-channel forest and sharpness witness.
Uses Python 3.10+ standard library. Run audit.py before this code for cell CSVs.
"""

from itertools import product, combinations
from collections import Counter, defaultdict, deque
from pathlib import Path
from csv import DictReader, writer
import json

out = Path(__file__).resolve().parent / "results"
labels = range(4)


def cube():
    words = list(product((0, 1), repeat=4))

    def hd(x, y):
        return sum(a != b for a, b in zip(x, y))

    edges = [(x, y) for x, y in combinations(words, 2) if hd(x, y) == 1]
    neutral = [x for x in words if sum(x) == 2]
    octa = [(x, y) for x, y in combinations(neutral, 2) if hd(x, y) == 2]
    assert len(edges) == 32 and len(neutral) == 6 and len(octa) == 12
    assert not any(sum(x) == sum(y) for x, y in edges)
    return dict(
        vertices=len(words), edges=len(edges), neutral=len(neutral), slice_edges=len(octa)
    )


def check_small():
    with (out / "states.csv").open() as f:
        loc = {int(r["state"]): int(r["plus"]) for r in DictReader(f)}
    G = {s: set() for s in loc}

    def minority(s, t):
        ix = [(4 * t + (t ^ j)) if t < 4 else (4 * ((t - 4) ^ j) + t - 4) for j in labels]
        return [int((s >> k) & 1) ^ int(t >= 4) for k in ix].index(0)

    n = 0
    with (out / "translations.csv").open() as f:
        for r in DictReader(f):
            if int(r["sign"]) != 1:
                continue
            s, t = int(r["state"]), int(r["after"])
            a, b = minority(s, loc[s]), minority(t, loc[t])
            assert int(r["Q_cross"]) == 6 * (a != b)
            assert int(r["axis"]) not in [a, b]
            if a == b:
                G[s].add(t)
            n += 1
    # A slow-only connected component has no cycles and no repeated location.
    seen = set()
    sizes = Counter()
    for s in G:
        if s in seen:
            continue
        part = [s]
        seen.add(s)
        for v in part:
            for w in G[v]:
                assert v in G[w]
                if w not in seen:
                    seen.add(w)
                    part.append(w)
        assert len({loc[v] for v in part}) == len(part)
        assert sum(len(G[v]) for v in part) == 2 * (len(part) - 1)
        sizes[len(part)] += 1
    return dict(positive_hops=n, states=len(seen), slow_tree_sizes=dict(sorted(sizes.items())))


# Explicit saturated example. Periodic primitive diamond cell, z fastest.
# Each entry lists the labels of bonds pointing into a given A site.
raw = """123 01 02 03   01 01 13 12   01 01 01 12   13 13 01 13
01 01 03 12   01 01 01 12   01 01 01 12   13 13 12 23
01 01 02 01   01 02 12 01   01 12 01 01   01 13 23 01
12 23 12 01   23 12 12 01   12 12 12 01   12 12 02 01"""


def witness():
    xyz = list(product(labels, repeat=3))
    assert len(raw.split()) == len(xyz)
    init = frozenset((x, int(k)) for x, w in zip(xyz, raw.split()) for k in w)

    def other(site, i):
        s, x = site
        return 1 - s, tuple((x[j] + (1 - 2 * s) * (j + 1 == i)) % 4 for j in range(3))

    def bond(v, i):
        return (v[1] if v[0] == 0 else other(v, i)[1], i)

    def inward(state, v):
        return {i for i in labels if (bond(v, i) in state) != bool(v[0])}

    def charges(state):
        return {
            v: len(inward(state, v)) - 2
            for v in product([0, 1], xyz)
            if len(inward(state, v)) != 2
        }

    root = (0, (0, 0, 0))
    partner = (1, (2, 2, 2))
    assert charges(init) == {root: 1, partner: -1}
    distances = {root: 0}
    sites = [root]
    for v in sites:
        for i in labels:
            w = other(v, i)
            if w not in distances:
                distances[w] = distances[v] + 1
                sites.append(w)
    assert len(sites) == 128 and distances[partner] > 3

    def options(s, v):
        m = next(i for i in labels if i not in inward(s, v))
        for i in sorted(inward(s, v)):
            w = other(v, i)
            if w == partner:
                continue
            t = s ^ {bond(v, i)}
            assert charges(t) == {w: 1, partner: -1}
            j = next(j for j in labels if j not in inward(t, w))
            dif = [int(z in inward(t, v)) - int(z in inward(s, w)) for z in labels]
            assert dif == [int(k == j) - int(k == m) for k in labels]
            yield i, w, t, 6 * (j != m)

    todo = [(root, init, "")]
    seen = {root: init}
    rows = []
    counts = defaultdict(list)
    edges = 0
    for v, s, path in todo:
        ops = list(options(s, v))
        nf = sum(q == 6 for i, w, t, q in ops)
        counts[len(path)].append(nf)
        rows.append(
            [
                path or "-",
                str("AB"[v[0]]) + "".join(map(str, v[1])),
                "".join(str(i) for i, w, t, q in ops if not q),
                "".join(str(i) for i, w, t, q in ops if q),
            ]
        )
        for i, w, t, q in ops:
            if q:
                continue
            edges += 1
            if w not in seen:
                seen[w] = t
                todo.append((w, t, path + str(i)))
            else:
                assert seen[w] == t
    assert edges == 2 * (len(seen) - 1)
    assert (
        counts[0] == [0] and counts[1] == [0, 0, 0] and sorted(counts[2]) == [1, 1, 1, 2, 2, 2]
    )
    with (out / "witness.csv").open("w", newline="") as f:
        w = writer(f, lineterminator="\n")
        w.writerow(["slow_path", "position", "Q0_exits", "Q6_exits"])
        w.writerows(rows)
    return dict(
        spins=256,
        partner_distance=distances[partner],
        tree_sites=len(seen),
        min_slow_steps_to_fast=min(d for d in counts if any(counts[d])),
        fast_choices_by_depth={d: sorted(v) for d, v in counts.items()},
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Do not use -O")
    res = dict(cube=cube(), small_cell=check_small(), witness=witness())
    value = json.dumps(res, indent=2) + "\n"
    (out / "paths.json").write_text(value)
    print(value)
