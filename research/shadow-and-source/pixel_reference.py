"""Independent finite-pixel replication. Run python3 pixel_reference.py PIXELS_CSV [PHASES_CSV].

Uses explicit point sets and illuminated pixel pairs. Decimal projections are
checked at two precisions, then each floor is certified by integer inequalities.
Python 3.11+ standard library only. Input tables are read but never modified.
"""

import argparse
import csv
from collections import Counter
from decimal import Decimal, ROUND_FLOOR, localcontext
from itertools import combinations, product
from pathlib import Path

PITCHES = (
    "0.125",
    "0.25",
    "0.375",
    "0.4",
    "0.408",
    "0.409",
    "0.45",
    "0.49",
    "0.5",
    "0.625",
    "0.75",
    "1",
)
FIELDS = (
    "pitch",
    "phase_u_quarters",
    "phase_v_quarters",
    "site_pixels",
    "classes",
    "singleton_sources",
    "ambiguous_sources",
    "largest_class",
    "false_unique",
    "missed_unique",
)
PHASE_FIELDS = (
    "pitch",
    "trials",
    "distinct_images",
    "shared_images",
    "known_unique",
    "hidden_unique",
    "lost_unique",
    "zero_correct",
    "zero_wrong",
    "zero_ambiguous",
    "zero_inconsistent",
)
GRID = tuple(product(range(3), repeat=3))


def generate_sources():
    # Start at each site touching a near face and walk to the opposite boundary.
    primary, choices = {}, []
    for start in GRID:
        if min(start) != 0:
            continue
        ray = [tuple(t + depth for t in start) for depth in range(3 - max(start))]
        primary.update((p, start) for p in ray)
        choices.append(
            [subset for k in range(1, len(ray) + 1) for subset in combinations(ray, k)]
        )
    sources = [
        frozenset(p for subset in selection for p in subset) for selection in product(*choices)
    ]
    if (
        len(choices) != 19
        or set(primary) != set(GRID)
        or len(set(sources)) != len(sources)
        or len(sources) != 5103
        or any(len({primary[p] for p in src}) != 19 for src in sources)
    ):
        raise ValueError("Incorrect primary coverage or source enumeration")
    return primary, sources


def coordinate(t, d, pitch, phase):
    """Return floor(t / (pitch * sqrt(d)) + phase / 4)."""
    floors = []
    for precision in (50, 80):
        with localcontext() as ctx:
            ctx.prec = precision
            w = Decimal(t) / (pitch * Decimal(d).sqrt()) + Decimal(phase) / 4
            floors.append(int(w.to_integral_value(rounding=ROUND_FLOOR)))
    k = floors[0]
    # Check m <= w exactly via 4*q*t >= p*(4*m - phase)*sqrt(d).
    p, q = pitch.as_integer_ratio()

    def at_least(m):
        a, b = 4 * q * t, p * (4 * m - phase)
        if (a < 0) != (b < 0):
            return a >= 0
        return a * a <= d * b * b if a < 0 else a * a >= d * b * b

    if k != floors[1] or not at_least(k) or at_least(k + 1):
        raise ArithmeticError((t, d, pitch, phase, floors))
    return k


def partition(primary, secondary, sources, pool=None, phase=0):
    # Every source has the same first image. Store each second image directly.
    classes = Counter()
    for source_id, source in enumerate(sources):
        image = frozenset(secondary[p] for p in source)
        classes[image] += 1
        if pool is not None:
            # Keep signed physical addresses across phases, with no recentering.
            pool.setdefault(tuple(sorted(image)), []).append((phase, source_id))
    false_unique = missed_unique = 0
    for image, size in classes.items():
        # The maximal source retains every site with a lit secondary pixel.
        # A site can be deleted iff both its ray and pixel retain another site.
        # Any smaller explanation would permit at least one such deletion.
        maximal = [p for p in GRID if secondary[p] in image]
        rays = Counter(primary[p] for p in maximal)
        pixels = Counter(secondary[p] for p in maximal)
        if len(rays) != 19 or pixels.keys() != image:
            raise ValueError("Observed image has no valid source")
        unique = all(rays[primary[p]] == 1 or pixels[secondary[p]] == 1 for p in maximal)
        if unique and size > 1:
            false_unique += size
        if not unique and size == 1:
            missed_unique += 1
    sizes = Counter(classes.values())
    return (
        len(set(secondary.values())),
        len(classes),
        sizes[1],
        len(sources) - sizes[1],
        max(sizes),
        false_unique,
        missed_unique,
    )


def phase_metrics(pool):
    # Each list contains every (phase, source) trial giving one signed image.
    # A repeated source ID across phases still counts as just one explanation.
    trials = shared = known = hidden = 0
    correct = wrong = ambiguous = inconsistent = 0
    for records in pool.values():
        by_phase = Counter(phase for phase, _ in records)
        shared += len(by_phase) > 1
        trials += len(records)
        known += sum(count == 1 for count in by_phase.values())
        if len({source for _, source in records}) == 1:
            hidden += len(records)
        zero = [source for phase, source in records if phase == 0]
        if not zero:
            inconsistent += len(records)
        elif len(zero) > 1:
            ambiguous += len(records)
        else:
            matches = sum(source == zero[0] for _, source in records)
            correct += matches
            wrong += len(records) - matches
    if trials != 5103 * 16 or correct + wrong + ambiguous + inconsistent != trials:
        raise ValueError("Incorrect phase trial totals")
    return (
        trials,
        len(pool),
        shared,
        known,
        hidden,
        known - hidden,
        correct,
        wrong,
        ambiguous,
        inconsistent,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    parser.add_argument("phase_path", type=Path, nargs="?")
    args = parser.parse_args()
    pool = None
    if args.phase_path is not None:
        with args.phase_path.open(encoding="utf-8", newline="") as handle:
            phase_header, *phase_rows = csv.reader(handle)
        if tuple(phase_header) != PHASE_FIELDS or len(phase_rows) != len(PITCHES):
            raise ValueError("Unexpected phase header or row count")
        pool = {}
    with args.csv_path.open(encoding="utf-8", newline="") as handle:
        header, *rows = csv.reader(handle)
    if tuple(header) != FIELDS or len(rows) != len(PITCHES) * 16:
        raise ValueError(f"Unexpected header or row count: {header}, {len(rows)}")
    primary, sources = generate_sources()
    if partition(primary, primary, sources) != (19, 1, 0, 5103, 5103, 0, 0):
        raise ValueError("Duplicate first camera control failed")
    for i, (label, u, v) in enumerate(product(PITCHES, range(4), range(4))):
        pitch = Decimal(label)
        secondary = {
            (x, y, z): (
                coordinate(7 * x - 11 * y - 2 * z, 174, pitch, u),
                coordinate(x + y - 2 * z, 6, pitch, v),
            )
            for x, y, z in GRID
        }
        stats = partition(primary, secondary, sources, pool, i % 16)
        if stats[-2:] != (0, 0):
            raise ValueError(f"Uniqueness disagreement at {label}, {u}, {v}")
        expected = list(map(str, (label, u, v, *stats)))
        if rows[i] != expected:
            raise ValueError(f"Line {i + 2}: recomputed {expected}, read {rows[i]}")
        if pool is not None and i % 16 == 15:
            expected_phase = list(map(str, (label, *phase_metrics(pool))))
            j = i // 16
            if phase_rows[j] != expected_phase:
                raise ValueError(
                    f"Phase line {j+2}: recomputed {expected_phase}, read {phase_rows[j]}"
                )
            pool.clear()
    if pool is not None:
        print(
            f"PASS: {len(phase_rows)} phase rows, all {len(PHASE_FIELDS)} fields match in order."
        )
    print(f"PASS: {len(rows)} rows, all {len(FIELDS)} fields match in order.")
    print(
        f"{len(sources):,} sources x {len(PITCHES)} pitches x 16 phases"
        f" = {len(sources)*len(rows):,} images. No uniqueness errors."
    )
    print("All Decimal floors certified. Duplicate camera control passed.")


if __name__ == "__main__":
    main()
