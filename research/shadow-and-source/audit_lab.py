"""Independent Python 3.9+ audit of the CU-SHADOW-01 v1 examples. No imports from the lab."""

import argparse
import csv
import json
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
from math import prod
from pathlib import Path


DEPTH = ("count", "near", "far")
ALL = DEPTH + ("tilt",)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def audit_dimensions(path):
    # Count coordinate strings by their running minimum and maximum. Each string
    # with minimum zero is a ray base, whose maximum fixes the available length.
    expected = {}
    for n in (2, 3, 4):
        states = Counter((x, x) for x in range(n))
        for d in range(2, 13):
            next_states = Counter()
            for (a, b), multiplicity in states.items():
                for x in range(n):
                    next_states[min(a, x), max(b, x)] += multiplicity
            states = next_states
            lengths = [states[0, n - k] for k in range(1, 5)]
            marks = sum(lengths)
            sites = sum(k * g for k, g in enumerate(lengths, 1))
            require(sites == n**d and sites - marks == (n - 1) ** d, "site count")
            family = prod((2**k - 1) ** g for k, g in enumerate(lengths, 1))
            expected[n, d] = [sites, marks, sites - marks, *lengths, (family - 1).bit_length()]
    total = len(expected)
    with path.open(encoding="utf-8", newline="") as f:
        rows = csv.reader(f)
        require(
            next(rows)
            == [
                "edge",
                "dimension",
                "full_points",
                "diagonal_marks",
                "hidden_if_full",
                "rays_length_1",
                "rays_length_2",
                "rays_length_3",
                "rays_length_4",
                "index_bits",
            ],
            "CSV header",
        )
        for row in rows:
            n, d, *actual = map(int, row)
            require(expected.pop((n, d), None) == actual, f"wrong or duplicate row {(n, d)}")
    require(not expected, "missing dimension rows")
    return total


def lines(n):
    buckets = defaultdict(list)
    for x, y, z in product(range(n), repeat=3):
        buckets[x - y, y - z].append((x, y, z))
    # Each bucket is already in order of increasing depth.
    return sorted(buckets.values(), key=lambda line: line[0][::-1])


def project(point):
    x, y, z = point
    return f"{7*x - 11*y - 2*z},{x + y - 2*z}"


@lru_cache(None)
def patterns(k):
    return tuple(s for size in range(1, k + 1) for s in combinations(range(k), size))


def masks(source):
    return [sum(2**i for i in depths) for depths in source]


def observe(rays, source, chosen):
    readings = {}
    for p in chosen:
        if p == "tilt":
            readings[p] = sorted(project(line[i]) for line, s in zip(rays, source) for i in s)
        else:
            readings[p] = [{"count": len, "near": min, "far": max}[p](s) for s in source]
    return readings


@lru_cache(None)
def allowed(k, count, near, far):
    return tuple(
        s
        for s in patterns(k)
        if (count is None or len(s) == count)
        and (near is None or s[0] == near)
        and (far is None or s[-1] == far)
    )


def invert(rays, readings):
    occupied = None
    if "tilt" in readings:
        inverse = {project(p): p for line in rays for p in line}
        require(len(inverse) == sum(map(len, rays)), "tilt is not injective")
        occupied = {inverse[key] for key in readings["tilt"]}
        require(len(occupied) == len(readings["tilt"]), "duplicate tilt mark")
    pools = []
    for j, line in enumerate(rays):
        values = (readings[p][j] if p in readings else None for p in DEPTH)
        choices = allowed(len(line), *values)
        if occupied is not None:
            seen = tuple(i for i, point in enumerate(line) if point in occupied)
            choices = tuple(s for s in choices if s == seen)
        require(choices, "contradictory observations")
        pools.append(choices)
    return pools


def subsets(keys):
    for size in range(len(keys) + 1):
        yield from combinations(keys, size)


def audit_three():
    rays = lines(3)
    sources = list(product(*(patterns(len(r)) for r in rays)))
    require(len(sources) == 5103, "wrong side-three source count")
    counts = {}
    for chosen in subsets(DEPTH):
        groups = defaultdict(set)
        for source in sources:
            obs = observe(rays, source, chosen)
            groups[tuple(tuple(obs[p]) for p in chosen)].add(source)
        for key, members in groups.items():
            pools = invert(rays, dict(zip(chosen, key)))
            require(set(product(*pools)) == members, f"side-three mismatch {chosen} {key}")
        counts["+".join(chosen) or "shadow"] = len(groups)
    total = sum(counts.values())
    require(total == 18802, "group total disagrees with VERIFICATION.md")
    return {"sources": len(sources), "groups": counts, "totalGroups": total}


def shortest(rays, truth, instruments=ALL, already=()):
    # Retrospective, counting instruments. Break ties in v1's subset-mask order.
    candidates = tuple(p for p in instruments if p not in already)
    winners = []
    for extra in subsets(candidates):
        readings = observe(rays, truth, (*already, *extra))
        if all(len(pool) == 1 for pool in invert(rays, readings)):
            winners.append(extra)
    if not winners:
        return None
    return list(min(winners, key=lambda s: (len(s), sum(2 ** ALL.index(p) for p in s))))


def infer(rays, order, data):
    # Inference gets no source, proposal, stage totals, or verdicts.
    stages = []
    for k in range(len(order) + 1):
        pools = invert(rays, {p: data[p] for p in order[:k]})
        count = prod(map(len, pools))
        stages.append(
            {
                "after": order[k - 1] if k else "shadow",
                "count": str(count),
                "min": sum(min(map(len, s)) for s in pools),
                "max": sum(max(map(len, s)) for s in pools),
                "bits": (count - 1).bit_length(),
            }
        )
    unique = masks([s[0] for s in pools]) if count == 1 else None
    return stages, pools, unique


def audit_trial(path):
    rec = json.loads(path.read_text(encoding="utf-8"))
    require(
        rec["version"] == "shadow-source-v1"
        and rec["n"] == 4
        and rec["direction"] == [1, 1, 1]
        and rec["tiltedDirection"] == [4, 2, 3],
        f"{path.name} geometry",
    )
    rays, order, data = lines(rec["n"]), rec["order"], rec["data"]
    require(len(order) == len(data) and set(order) == set(data) <= set(ALL), "instrument list")
    stages, pools, unique = infer(rays, order, data)

    # Reveal only now. Reconstruct ground truth from the point list for the
    # retrospective questions, then compare all computed fields to the record.
    occupied = {tuple(p) for p in rec["points"]}
    truth = [tuple(i for i, p in enumerate(line) if p in occupied) for line in rays]
    require(
        all(truth) and sum(map(len, truth)) == len(occupied) == len(rec["points"]),
        f"{path.name} point list",
    )
    attempt = rec["attempt"]
    require(
        len(attempt) == len(rays)
        and all(type(m) is int and m in masks(pool) for m, pool in zip(attempt, pools)),
        f"{path.name} incompatible proposal",
    )
    verdict = {
        "trialMatch": masks(truth) == attempt,
        "minimumFromStart": shortest(rays, truth),
        "depthOnlyFromStart": shortest(rays, truth, DEPTH),
        "minimumExtra": shortest(rays, truth, already=order),
    }
    expected = {
        "source": masks(truth),
        "data": observe(rays, truth, order),
        "stages": stages,
        "recovered": unique,
        **verdict,
    }
    for field, value in expected.items():
        require(rec[field] == value, f"{path.name} mismatch in {field}")
    return {
        "counts": [int(s["count"]) for s in stages],
        "points": len(occupied),
        "unique": unique is not None,
        **verdict,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lab", type=Path, default=Path(__file__).resolve().parent / "lab")
    examples = parser.parse_args().lab / "examples"
    paths = sorted(examples.glob("0*.json"))
    require(len(paths) == 4, "expected four trials")
    result = {
        "dimensionRows": audit_dimensions(examples / "dimensions.csv"),
        "trials": {path.stem: audit_trial(path) for path in paths},
        "side3": audit_three(),
    }
    print(json.dumps(result, separators=(",", ":")))


if __name__ == "__main__":
    main()
