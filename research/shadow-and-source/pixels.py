"""Exact finite-pixel experiment. Python 3.11+. No external data or packages.

The first binary image has every diagonal lit. Only camera B is quantized.
A pitch p/q and a phase of h/4 give floor(q*t/(p*sqrt(D)) + h/4).
All floors below use integer arithmetic, including negative coordinates.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import isqrt
import csv
import sys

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
GRID = list(product(range(3), repeat=3))
ALL = (1 << len(GRID)) - 1


def check(test, description):
    if not test:
        raise ValueError(description)


def groups(keys):
    out = defaultdict(int)
    for i, key in enumerate(keys):
        out[key] |= 1 << i
    return list(out.values())


DIAGONAL = groups((x - z, y - z) for x, y, z in GRID)


def enumerate_sources():
    masks = [0]
    for ray in DIAGONAL:
        part, options = ray, []
        while part:
            options.append(part)
            part = (part - 1) & ray
        masks = [v | w for v in masks for w in options]
    return masks


def pixel(t, D, pitch, phase):
    p, q = pitch.numerator, pitch.denominator
    a, b = 4 * q * t, D * p * p
    root = isqrt(a * a // b)
    # floor(-u) = -ceil(u), including the exact zero case.
    if a < 0:
        root = -root - int(root * root * b != a * a)
    return (root + phase) // 4


def camera(pitch, u, v):
    return groups(
        (pixel(7 * x - 11 * y - 2 * z, 174, pitch, u), pixel(x + y - 2 * z, 6, pitch, v))
        for x, y, z in GRID
    )


def private_pixels(lit, dark):
    """Largest feasible set and uniqueness for binary OR data only."""
    candidate = ALL & ~dark
    forced = 0
    for mask in lit:
        cover = candidate & mask
        if not cover:
            return None, False
        if not (cover & (cover - 1)):
            forced |= cover
    return candidate, forced == candidate


def partition(sources, second):
    # Primary support is identical for every source. Encode the full binary
    # secondary image by the union of its dark cells (a disjoint partition).
    classes = Counter()
    for source in sources:
        dark = 0
        for mask in second:
            if not source & mask:
                dark |= mask
        classes[dark] += 1
    sizes = Counter(classes.values())
    # Independent recovery test, run once per image, no true source as input.
    for dark, population in classes.items():
        lit = DIAGONAL + [m for m in second if not m & dark]
        candidate, unique = private_pixels(lit, dark)
        check(candidate is not None and unique == (population == 1), "uniqueness dispute")
    return len(classes), sizes[1], max(sizes)


def main():
    sources = enumerate_sources()
    check(len(set(sources)) == len(sources) == 5103, "source enumeration")
    check(private_pixels([1], 1) == (None, False), "inconsistent reading")
    check(partition(sources, DIAGONAL) == (1, 0, 5103), "duplicate camera")
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(
        [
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
        ]
    )
    cache = {}
    for label in PITCHES:
        pitch = Fraction(label)
        for u, v in product(range(4), repeat=2):
            second = camera(pitch, u, v)
            key = tuple(sorted(second))
            if key not in cache:
                cache[key] = partition(sources, second)
            classes, unique, biggest = cache[key]
            if 6 * pitch**2 <= 1:
                check(len(second) == 27 and unique == 5103, "below cutoff")
            if u == v == 0 and 6 * pitch**2 > 1:
                a = (1 << GRID.index((0, 0, 0))) | (1 << GRID.index((2, 1, 1)))
                check(any(m & a == a for m in second) and unique < 5103, "above cutoff")
            # Nonzero error counts terminate partition() before any row is emitted.
            writer.writerow(
                [label, u, v, len(second), classes, unique, 5103 - unique, biggest, 0, 0]
            )


if __name__ == "__main__":
    main()
