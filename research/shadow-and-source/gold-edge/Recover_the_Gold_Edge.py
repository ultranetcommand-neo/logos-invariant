"""The gold edge, in reverse. Run with Python 3.9+ and no dependencies.

Reference: I. Bars, C. Deliduman and D. Minic, Lifting M-theory to Two-Time
Physics, arXiv:hep-th/9904063, pp. 4-5, Eqs. (10), (11), (13) and (15).
https://arxiv.org/pdf/hep-th/9904063#page=4

Model: choose n labels and a set R of distinct sizes from 1 through n-1.
For each size r in R include every r-subset exactly once. Count labelled
faces, not just orbits, and count candidate models as pairs (n,R).
No empty or full face, variable multiplicity or partial layer is allowed.
For a fixed ordered edge CD, record C only, both or neither, D only.
Every ordered edge gives the same counts by symmetry.

The model and additional measurement were chosen after seeing the target.
This is an inverse counting test. It establishes no spacetime signature,
field equations, physical mechanism or independent prediction.
"""
from itertools import combinations, product
from math import comb

TOTAL = 2080
OBSERVED = (528, 1024, 528)
BOTH = 342  # extra observation computed from the known reference construction


def layers(n):
    # For nonempty proper layers comb(n,r) >= n. By symmetry and monotonicity
    # up to the middle we may omit all individually oversized layers.
    allowed = []
    for r in range(1, n // 2 + 1):
        size = comb(n, r)
        if size > TOTAL:
            break
        allowed.append((r, size))
        if 2*r != n:
            allowed.append((n-r, size))
    return allowed


def enumerate_models():
    # Generate every subset of eligible layers without a prescribed rank count.
    for n in range(2, TOTAL + 1):
        choices = layers(n)
        for flags in product((0, 1), repeat=len(choices)):
            if sum(f*w for f, (_, w) in zip(flags, choices)) == TOTAL:
                yield n, tuple(sorted(r for f, (r, _) in zip(flags, choices) if f))


def second_count():
    # Independent total-only check via coefficients of product(1 + x^C(n,r)).
    # For n >= 66 even the size-two layer exceeds the budget. The only
    # possible sizes there are 1 and n-1, counted as distinct choices.
    count = 0
    for n in range(2, TOTAL + 1):
        ranks = range(1, n) if comb(n, 2) <= TOTAL else (1, n-1)
        ways = {0: 1}
        for r in ranks:
            w = comb(n, r)
            for subtotal, number in list(ways.items()):
                if subtotal + w <= TOTAL:
                    ways[subtotal+w] = ways.get(subtotal+w, 0) + number
        count += ways.get(TOTAL, 0)
    return count


def observe(n, ranks):
    # Independent enumeration of actual subsets. Labels C and D are 0 and 1.
    buckets = [0, 0, 0, 0]  # neither, C only, D only, both
    for r in ranks:
        for face in combinations(range(n), r):
            buckets[(0 in face) + 2*(1 in face)] += 1
    neither, c, d, both = buckets
    # Compare direct counting to the binomial formulas.
    assert c == d == sum(comb(n-2, r-1) for r in ranks)
    assert both == sum(comb(n-2, r-2) for r in ranks if r >= 2)
    assert neither == sum(comb(n-2, r) for r in ranks)
    assert sum(buckets) == TOTAL
    return (c, both + neither, d), both, neither


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so the cross-checks execute.")
    models = sorted(enumerate_models())
    assert len(models) == len(set(models)) == second_count() == 51
    matches = []
    for n, ranks in models:
        observed, both, neither = observe(n, ranks)
        if observed == OBSERVED:
            matches.append((n, ranks, both, neither))
    assert len(matches) == 16
    print("Total-only models:", len(models))
    print("Models matching the three counts:", len(matches))
    print(" n   sizes                   both   neither")
    for n, ranks, both, neither in sorted(matches, key=lambda x: x[2]):
        print(f"{n:2}   {str(ranks):23} {both:4}   {neither:5}")
    answer = [x for x in matches if x[2] == BOTH]
    # Exploratory target-specific one-bit test, selected after inspecting results.
    one_bit = [x for x in matches if 6*x[2] < TOTAL]
    assert answer == one_bit == [(13, (2, 3, 6), 342, 682)]
    print("Refined observation (C only, both, neither, D only): 528 342 682 528")
    print("Only survivor:", answer[0])
    print("Same survivor if we only reveal that fewer than 1/6 contain both.")
    print("PASS. This distinguishes this target within the declared family.")


if __name__ == "__main__":
    main()
