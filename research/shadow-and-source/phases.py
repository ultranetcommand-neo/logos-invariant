"""Pool candidate sources over 16 sensor origins, retaining signed pixel addresses."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
import csv
import sys

from pixels import GRID, PITCHES, check, enumerate_sources, pixel


def sweep(label, sources):
    pitch = Fraction(label)
    per_phase, pooled, addresses = [], defaultdict(set), {}
    for a, b in product(range(4), repeat=2):
        bits = []
        for x, y, z in GRID:
            key = (
                pixel(7 * x - 11 * y - 2 * z, 174, pitch, a),
                pixel(x + y - 2 * z, 6, pitch, b),
            )
            # Use one address dictionary for the whole pitch, even for negative pixels.
            bits.append(1 << addresses.setdefault(key, len(addresses)))
        separate = defaultdict(set)
        for source in sources:
            image = 0
            for i, bit in enumerate(bits):
                if source >> i & 1:
                    image |= bit
            separate[image].add(source)
            pooled[image].add(source)
        per_phase.append(separate)
    zero = per_phase[0]
    tally = Counter()
    counts = Counter(key for trial in per_phase for key in trial)
    for trial in per_phase:
        for key, fits in trial.items():
            check(fits <= pooled[key], "lost a feasible source")
            tally["known"] += int(len(fits) == 1)
            tally["hidden"] += int(len(pooled[key]) == 1)
            if key not in zero:
                tally["inconsistent"] += len(fits)
            elif len(zero[key]) == 1:
                tally["correct"] += len(zero[key] & fits)
                tally["wrong"] += len(fits - zero[key])
            else:
                tally["ambiguous"] += len(fits)
    n = len(sources) * len(per_phase)
    check(
        sum(tally[x] for x in ("correct", "wrong", "ambiguous", "inconsistent")) == n, "totals"
    )
    check(tally["known"] >= tally["hidden"], "adding hypotheses cannot improve recovery")
    return [
        label,
        n,
        len(pooled),
        sum(n_phases > 1 for n_phases in counts.values()),
        tally["known"],
        tally["hidden"],
        tally["known"] - tally["hidden"],
        tally["correct"],
        tally["wrong"],
        tally["ambiguous"],
        tally["inconsistent"],
    ]


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(
        "pitch trials distinct_images shared_images known_unique hidden_unique lost_unique zero_correct zero_wrong zero_ambiguous zero_inconsistent".split()
    )
    sources = enumerate_sources()
    for label in PITCHES:
        writer.writerow(sweep(label, sources))


if __name__ == "__main__":
    main()
