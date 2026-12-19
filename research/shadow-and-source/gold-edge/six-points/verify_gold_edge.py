"""Run with Python 3.10+. Rank k means a face with k vertices."""
from collections import Counter
from itertools import combinations

STEPS = 36  # The 37 sites include both endpoints.
RANKS = (2, 3, 6)


def enumerate_edges(n):
    """Count exact site hits for every proper face of rank >= 2 on each edge."""
    vertices = range(n)
    edges = list(combinations(vertices, 2))
    by_edge = {edge: {k: Counter() for k in range(2, n)} for edge in edges}
    for k in range(2, n):
        for face in combinations(vertices, k):
            # Vertices are unit vectors e_i. The centroid is x / k.
            x = [0] * n
            for i in face:
                x[i] = 1
            for c, d in edges:
                # Edge parameter = (x/k - e_c) dot (e_d - e_c) / 2.
                site, remainder = divmod(STEPS * (k + x[d] - x[c]), 2 * k)
                if remainder == 0:
                    by_edge[c, d][k][site] += 1
    return by_edge


def report(n, expected):
    by_edge = enumerate_edges(n)
    counts = by_edge[0, 1]
    for edge, table in by_edge.items():
        if table != counts:
            raise AssertionError(f"Rank counts differ on edge {edge}")

    selected = sum((counts[k] for k in RANKS), Counter())
    if selected != Counter(dict(zip(range(9, 28, 3), expected, strict=True))):
        raise AssertionError(f"Unexpected counts for n={n}: {selected}")

    print(f"\n{n} vertices | {len(by_edge)} edges agree | counts per edge")
    print("site " + "".join(f"{'k=' + str(k):>7}" for k in RANKS) + "  total")
    for site in sorted(selected):
        row = "".join(f"{counts[k][site]:7}" for k in RANKS)
        print(f"{site:4} {row}{selected[site]:7}")
    print("Off-center sites for k=2,3,6:", sorted(set(selected) - {STEPS // 2}))
    for limit in (n - 1, n // 2):
        sites = set().union(*(counts[k] for k in range(2, limit + 1)))
        extra = {s: [k for k in range(2, limit + 1) if s in counts[k]]
                 for s in sorted(sites - selected.keys())}
        print(f"k=2..{limit}: sites {sorted(sites)}, extra sites -> ranks {extra or 'none'}")


if __name__ == "__main__":
    report(12, [10, 45, 252, 596, 252, 45, 10])
    report(13, [11, 55, 462, 1024, 462, 55, 11])
