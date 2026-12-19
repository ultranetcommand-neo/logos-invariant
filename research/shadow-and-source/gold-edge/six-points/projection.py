"""Regenerate Appendix C from exact counts. Use --write to replace the tables."""
import argparse
import csv
import io
import json
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path

from verify_gold_edge import enumerate_edges

HERE = Path(__file__).resolve().parent
RANKS = (2, 3, 6)
TARGET = (9, 12, 15, 21, 24, 27)


def require(ok, label):
    if not ok:
        raise ValueError(label)


def csv_text(rows):
    out = io.StringIO()
    w = csv.DictWriter(out, rows[0].keys(), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return out.getvalue()


def image(n, k, intervals=36):
    """Project one complete layer. Keep even the off-grid rational positions."""
    if not 1 <= k < n or intervals <= 0:
        raise ValueError((n, k, intervals))
    midpoint = Fraction(intervals, 2)
    distance = midpoint / k
    flank = comb(n - 2, k - 1)
    center = comb(n - 2, k) + (comb(n - 2, k - 2) if k >= 2 else 0)
    mass = Counter({midpoint - distance: flank, midpoint + distance: flank})
    if center:
        mass[midpoint] = center
    require(mass.total() == comb(n, k), (n, k))
    return mass


def project(n, sizes, intervals=36):
    return sum((image(n, k, intervals) for k in sizes), Counter())


def hits(mass):
    return Counter({int(x): count for x, count in mass.items() if x.denominator == 1})


def interior(mass, intervals=36):
    return tuple(sorted(x for x in hits(mass) if 0 < x < intervals and 2*x != intervals))


def join(numbers):
    return " ".join(map(str, numbers))


def triangle_union(n, steps=36):
    # Each point has integer barycentric weights on C, D and one further vertex.
    union = set()
    for j in range(2, n):
        patch = set()
        for c in range(steps + 1):
            for d in range(steps + 1 - c):
                weights = [c, d] + [0] * (n - 2)
                weights[j] = steps - c - d
                patch.add(tuple(weights))
        require(len(patch) == comb(steps + 2, 2), "patch")
        union.update(patch)
    edge = {v[1] for v in union if sum(v[2:]) == 0}
    require(edge == set(range(steps + 1)), "incomplete edge")
    outside = len(union) - len(edge)
    require(outside == (n - 2) * comb(steps + 1, 2), "patch intersections")
    choices = interior(project(n, RANKS, steps), steps)
    return dict(vertices=n, triangles=n-2, sampled_union=len(union), outside_edge=outside,
                distinct_retained=len(edge.intersection(choices)),
                filtered_total=outside + len(edge.intersection(choices)))


def audit_candidates():
    """Restrict the original 51 models by interior sites, then by multiplicity."""
    rows = []
    with (HERE.parent / "results/models.csv").open(encoding="utf8") as f:
        for row in csv.DictReader(f):
            n = int(row["vertices"])
            sizes = tuple(map(int, row["ranks"].split()))
            mass = project(n, sizes)
            exact = hits(mass)
            points = interior(mass)
            require(mass.total() == 2080 and exact[18] == int(row["neutral"]), row)
            require(sum(v for x, v in mass.items() if x < 18) == int(row["c_only"]), row)
            rows.append(dict(vertices=n, ranks=join(sizes), interior_sites=join(points),
                             distinct=len(points), matches_sites=int(points == TARGET),
                             count_at_9=exact[9], at_endpoints=exact[0] + exact[36],
                             off_grid=mass.total()-exact.total(), at_center=exact[18]))
    require(len({(r['vertices'], r['ranks']) for r in rows}) == len(rows) == 51, "models")
    return rows


def tables():
    edges, layers, controls, fans = [], [], [], []
    for n in (12, 13):
        fans.append(triangle_union(n))
        actual = enumerate_edges(n)
        require(len(actual) == comb(n, 2), "edge total")
        by_rank = {k: image(n, k) for k in range(2, n)}
        for k, mass in by_rank.items():
            a, mid, b = sorted(mass)
            layers.append(dict(vertices=n, rank=k, faces=mass.total(), left=a,
                               right=b, at_each_side=mass[a], at_center=mass[mid],
                               off_grid=mass.total()-hits(mass).total()))
        for (c, d), data in actual.items():
            for k, mass in by_rank.items():
                require(data[k] == hits(mass), (n, k, c, d))
            selected = sum((data[k] for k in RANKS), Counter())
            require(selected == hits(project(n, RANKS)), "counts")
            require(interior(selected) == TARGET, "locations")
            edges.append(dict(vertices=n, C=c, D=d, **{f"site_{i}":selected[i] for i in sorted(selected)},
                              total=selected.total()))
        for name, sizes in [
            ("specified", RANKS), ("half", range(2, n//2 + 1)), ("all", range(2, n))
        ]:
            for steps in (35, 36, 37, 72):
                mass = project(n, sizes, steps)
                points = interior(mass, steps)
                controls.append(dict(vertices=n, rule=name, ranks=join(sizes), intervals=steps,
                                     off_center_interior=join(points), distinct=len(points),
                                     center_hits=hits(mass)[Fraction(steps, 2)],
                                     off_grid=mass.total()-hits(mass).total()))
                if steps == 36:
                    expected = tuple(sorted(TARGET + (16, 20))) if name == "all" else TARGET
                    require(points == expected, (name, n))
    models = audit_candidates()
    same_count = [m for m in models if m["distinct"] == len(TARGET)]
    same_sites = [m for m in same_count if m["matches_sites"]]
    same_9 = [m for m in same_sites if m["count_at_9"] == 11]
    require([len(same_count), len(same_sites), len(same_9)] == [10, 5, 1], "model filters")
    require((same_9[0]["vertices"], same_9[0]["ranks"]) == (13, "2 3 6"), "identified model")
    require([f["filtered_total"] for f in fans] == [6666, 7332], "fan totals")
    summary = dict(edges=len(edges), grid_sites=37, coordinates=TARGET, fans=fans,
                   models=dict(total=len(models), six_sites=len(same_count),
                               same_six=len(same_sites), same_six_and_eleven_at_9=len(same_9)))
    return {"edges.csv":csv_text(edges), "layers.csv":csv_text(layers),
            "controls.csv":csv_text(controls), "models.csv":csv_text(models),
            "summary.json":json.dumps(summary, indent=2) + "\n"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    opts = parser.parse_args()
    for name, result in tables().items():
        path = HERE / "results" / name
        if opts.write:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(result.encode("utf8"))
        require(path.read_text(encoding="utf8") == result, "changed " + name)
    print("PASS Appendix C: 144 edges, exact projections, triangle unions, 24 controls, 51 -> 10 -> 5 -> 1")


if __name__ == "__main__":
    main()
