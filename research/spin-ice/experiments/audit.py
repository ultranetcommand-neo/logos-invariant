"""Marked-edge grading on ideal pyrochlore spin ice. Python 3.10+, NumPy.
Enumerates discrete configurations, no random draws. All outputs in ./results.
Indices 0..3 label the diamond-bond directions. See README.md for conventions.
"""

from pathlib import Path
import csv, json, math, itertools as it
from collections import Counter
import numpy as np

OUT = Path(__file__).resolve().parent / "results"
OUT.mkdir(exist_ok=True)
V = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]], dtype=float)
U = V / math.sqrt(3)
P = range(4)
D = math.sqrt(8 / 3)
TRI = list(it.combinations(P, 3))
THRESHOLD = math.sqrt(8 / 3) / 2  # midpoint of ideal amplitudes, in field units


def save(name, cols, rows):
    with (OUT / (name + ".csv")).open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(cols)
        w.writerows(rows)


def bits(x):
    return "".join(map(str, x))


def qscore(delta):
    """Calculate squared jumps explicitly from the 12 flag incidences."""

    def g(face):
        return sum(delta[i] for i in face)

    return sum((g(t) - g(e)) ** 2 for t in TRI for e in it.combinations(t, 2))


def field(r, m):
    # r points from observation site to a dipole, measured in NN units.
    r2 = r @ r
    return (3 * r * (r @ m) / r2 - m) / r2**1.5


def transverse(B, u):
    return B - np.expand_dims(B @ u, axis=-1) * u


def nn(x, y, k=0, stretch=1.0):
    # Inward occupancies in the two local frames. No contribution from site k.
    scale = np.array([1, 1, stretch])
    u = U * scale
    u = u / np.linalg.norm(u, axis=1, keepdims=True)
    B = np.zeros(3)
    for sign, side in [(1, x), (-1, y)]:
        for j in P:
            if j != k:
                r = sign * (U[j] - U[k]) * scale / D
                B += field(r, sign * (1 - 2 * side[j]) * u[j])
    return B, u


def local():
    cases = []
    checks = []
    # Enumerate all 128 physical seven-spin orientations with A source, B destination.
    for w in it.product([0, 1], repeat=7):
        x = w[:4]
        y = (1 - w[0],) + w[4:]
        a = (1 - x[0],) + x[1:]
        b = (1 - y[0],) + y[1:]
        if sum(a) != 2 or sum(y) != 2 or abs(sum(x) - 2) != 1 or sum(x) != sum(b):
            continue
        delta = tuple(i - j for i, j in zip(a, y))
        Q = qscore(delta)
        assert Q == 3 * sum(i * i for i in delta) and Q in (0, 6)
        B, u = nn(x, y)
        assert np.linalg.norm(B + np.array(delta) @ u) < 1e-12
        assert abs(B @ u[0]) < 1e-12 and abs(B @ B - 4 * Q / 9) < 1e-12
        qt = qscore([i - j for i, j in zip(a, x)]) + qscore([i - j for i, j in zip(b, y)])
        assert qt == 6
        cases.append((x, y, delta, Q, B))
    assert len(cases) == 18
    save(
        "local",
        [
            "A_before_in",
            "B_before_in",
            "d0",
            "d1",
            "d2",
            "d3",
            "Q_time",
            "Q_cross",
            "Bx",
            "By",
            "Bz",
            "B2",
        ],
        [(bits(x), bits(y), *d, 6, Q, *B, float(B @ B)) for x, y, d, Q, B in cases],
    )
    for s in [0.90, 0.95, 1, 1.05, 1.10]:
        for q in [0, 6]:
            vals = []
            errors = []
            for x, y, d, Q, _ in cases:
                if Q != q:
                    continue
                B, u = nn(x, y, stretch=s)
                v = np.linalg.norm(transverse(B, u[0]))
                vals.append(v)
                errors.append(abs(v * v - 4 * q / 9))
            checks.append([s, q, min(vals), max(vals), max(errors)])
    save(
        "axial_distortion",
        ["z_scale", "Q_cross", "min_perp", "max_perp", "max_abs_error_squared_law"],
        checks,
    )
    # Misalign B by each of the six possible permutations of its three other labels.
    controls = []
    for perm in it.permutations((1, 2, 3)):
        hit = Counter()
        for x, y, d, Q, B in cases:
            a = (1 - x[0],) + x[1:]
            score = qscore([i - y[j] for i, j in zip(a, (0,) + perm)])
            hit[bool(score), bool(B @ B > 1e-12)] += 1
        controls.append(
            [bits(perm), hit[False, False], hit[True, True], hit[True, False], hit[False, True]]
        )
    save(
        "pairing_control",
        ["order", "true_zero", "true_nonzero", "false_nonzero", "false_zero"],
        controls,
    )
    return cases


def shell(cases):
    # Six attached neutral tetrahedra, 3 possible completions per tetrahedron.
    # Each side has three leaves. Incoming bit at leaf's shared corner is 1-side[i].
    leaves = []
    coords = set()
    outer = []
    for s in (1, -1):
        for i in (1, 2, 3):
            components = []
            for j in P:
                if j == i:
                    continue
                v = s * (-V[0] + 2 * V[i] - V[j])
                assert tuple(v) not in coords
                coords.add(tuple(v))
                components.append(field(v / math.sqrt(8), -s * U[j]))
            outer.extend(components)
            leaves.append(np.array(components))
    assert len(coords) == 18
    combinations = np.array(list(it.product(range(3), repeat=6)))
    rows = []
    summary = {}
    for x, y, d, q, B in cases:
        contributions = []
        for leaf, i in zip(leaves, x[1:] + y[1:]):
            # Other inward bits on each leaf must total 1+i.
            patterns = [p for p in it.product([0, 1], repeat=3) if sum(p) == 1 + i]
            assert len(patterns) == 3
            contributions.append((1 - 2 * np.array(patterns)) @ leaf)
        total = B + sum(C[combinations[:, j]] for j, C in enumerate(contributions))
        amps = np.linalg.norm(transverse(total, U[0]), axis=1)
        rows.extend(
            [
                [bits(x), bits(y), k, q, float(v), float(z)]
                for k, (v, z) in enumerate(zip(amps, total @ U[0]))
            ]
        )
    save(
        "shell",
        ["A_before_in", "B_before_in", "leaf_index", "Q_cross", "amp_perp", "B_parallel"],
        rows,
    )

    def stats(arr, q):
        return dict(
            n=len(arr),
            minimum=float(arr.min()),
            maximum=float(arr.max()),
            mean=float(arr.mean()),
            errors=int(np.sum((arr > THRESHOLD) != (q == 6))),
        )

    for q in [0, 6]:
        arr = np.array([row[4] for row in rows if row[3] == q])
        summary[str(q)] = stats(arr, q)
    # Stress test. Free all 18 outer bits and allow extra charged tetrahedra.
    signs = 1 - 2 * ((np.arange(1 << 18)[:, None] >> np.arange(18)) & 1)
    H = transverse(signs @ np.array(outer), U[0])
    arbitrary = {}
    for q in [0, 6]:
        arr = np.concatenate(
            [
                np.linalg.norm(H + transverse(B, U[0]), axis=1)
                for x, y, d, Q, B in cases
                if Q == q
            ]
        )
        arbitrary[str(q)] = stats(arr, q)
    return summary, arbitrary


def lattice():
    # Conventional one-cell periodic diamond graph. Bits 1 point into A.
    # Color = i XOR j in the four FCC cosets. Verify from actual bond displacements.
    A = np.array([[0, 0, 0], [0, 2, 2], [2, 0, 2], [2, 2, 0]])
    B = (A + 1) % 4
    for i, j in it.product(P, P):
        assert np.all((A[i] + V[i ^ j]) % 4 == B[j])
    L = []
    for t in range(8):
        i = t % 4
        L.append(tuple(4 * i + (i ^ k) if t < 4 else 4 * (i ^ k) + i for k in P))
    masks = [sum(1 << m for m in ix) for ix in L]

    def occ(s, t):
        return tuple(((s >> m) & 1) ^ (t >= 4) for m in L[t])

    ice = set()
    pairs = {}
    for s in range(1 << 16):
        ch = [
            ((s & mask).bit_count() - 2) * (1 if t < 4 else -1) for t, mask in enumerate(masks)
        ]
        if not any(ch):
            ice.add(s)
        if sum(abs(v) for v in ch) == 2:
            pairs[s] = (ch.index(1), ch.index(-1))
    assert len(ice) == 90 and len(pairs) == 2784
    seeds = {s ^ (1 << m) for s in ice for m in range(16)}
    assert len(seeds) == 1440 and seeds.issubset(pairs)
    flips = []
    counts = Counter()
    choices = Counter()
    graphs = [{s: set() for s in pairs} for _ in range(2)]
    for s, (p, n) in pairs.items():
        for sign, t in enumerate([p, n]):
            x = occ(s, t)
            eligible = []
            for k, m in enumerate(L[t]):
                v = 4 + m % 4 if t < 4 else m // 4
                after = s ^ (1 << m)
                if v in (p, n) or after not in pairs or pairs[after][sign] != v:
                    continue
                y = occ(s, v)
                a = occ(after, t)
                b = occ(after, v)
                assert sum(a) == sum(y) == 2
                d = tuple(i - j for i, j in zip(a, y))
                q = qscore(d)
                qt = qscore([i - j for i, j in zip(a, x)]) + qscore(
                    [i - j for i, j in zip(b, y)]
                )
                f, u = nn(x, y, k)
                assert abs(f @ f - 4 * q / 9) < 1e-12 and qt == 6
                counts[q] += 1
                eligible.append(q)
                flips.append((s, t, v, 1 - 2 * sign, after, k, qt, q))
                if sign == 0:
                    graphs[0][s].add(after)
                    if q:
                        graphs[1][s].add(after)
            if sign == 0:
                choices[len(eligible), eligible.count(6)] += 1
    save(
        "translations",
        ["state", "source", "target", "sign", "after", "axis", "Q_time", "Q_cross"],
        flips,
    )

    def reach(graph):
        assert all(s in graph[r] for s, edges in graph.items() for r in edges)
        positions = {}
        sizes = Counter()
        for s in graph:
            if s in positions:
                continue
            queue = [s]
            seen = {s}
            for t in queue:
                for v in graph[t] - seen:
                    queue.append(v)
                    seen.add(v)
            assert len({pairs[t][1] for t in seen}) == 1
            reachable = len({pairs[t][0] for t in seen})
            sizes[len(seen)] += 1
            positions.update(dict.fromkeys(seen, reachable))
        return positions, dict(sorted(sizes.items()))

    allmoves, comp = reach(graphs[0])
    high, comp6 = reach(graphs[1])
    save(
        "states",
        [
            "state",
            "plus",
            "minus",
            "one_flip_seed",
            "n_plus_hops",
            "n_Q6_plus_hops",
            "positions_all",
            "positions_Q6",
        ],
        [
            (
                s,
                p,
                n,
                int(s in seeds),
                len(graphs[0][s]),
                len(graphs[1][s]),
                allmoves[s],
                high[s],
            )
            for s, (p, n) in pairs.items()
        ],
    )

    def hist(nums, initial):
        return dict(sorted(Counter(nums[s] for s in initial).items()))

    return dict(
        ice=len(ice),
        pair_states=len(pairs),
        seeds=len(seeds),
        hops_both_signs=dict(counts),
        choices_plus={str(k): v for k, v in sorted(choices.items())},
        all_positions=hist(allmoves, pairs),
        fast_positions=hist(high, pairs),
        seeds_fast_positions=hist(high, seeds),
        components_all=comp,
        components_fast=comp6,
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable the checks")
    states = local()
    ice, free = shell(states)
    out = dict(
        local_Q=dict(Counter(s[3] for s in states)),
        threshold=THRESHOLD,
        outer_ice=ice,
        outer_free=free,
        periodic=lattice(),
    )
    payload = json.dumps(out, indent=2, sort_keys=True) + "\n"
    (OUT / "summary.json").write_text(payload)
    print(payload)
