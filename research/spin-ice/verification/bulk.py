"""Finite spot checks of the infinite-lattice construction in Section 3.

All formulas apply at arbitrary integer coordinates. The box limits only which
sites are queried. The manuscript proves the extension for every site.
"""

from itertools import permutations, product
from functools import lru_cache


@lru_cache(maxsize=8192)
def a_word(x):
    """The inward spins of A(x), with a negative partner at A(4,0,0)."""
    h = sum(x)
    if h == 0:
        inward = {j for j, c in enumerate(x, 1) if c >= 0}
        if len(inward) == 1:
            inward.add(0)
        return inward
    # Outside the chosen layer, each 0,1 chain fixes one y,z pair.
    a, b, c = x
    if h < 0:
        # Copy the 0 bit of A(-b-c,b,c) down the chain.
        zero_in = 0 in a_word((-b - c, b, c))
    else:
        # Copy the complement of B(1-b-c,b,c)'s 0 bit up the chain.
        zero_in = sum(t > 0 for t in (1 - b - c, b, c)) == 1
    inward = {0 if zero_in else 1, 2}
    # Reverse the semi-infinite directed 2,3 zigzag ending at A(4,0,0).
    if a == 4 and b == -c and b >= 0:
        inward.remove(2)
        if b:
            inward.add(3)
    return inward


def step(x, j, sign):
    return tuple(v + sign * (i == j) for i, v in enumerate(x, 1))


def word(side, x):
    if side == 0:
        return a_word(x)
    return {j for j in range(4) if j not in a_word(step(x, j, -1))}


def check():
    sites = 0
    for x in product(range(-8, 9), repeat=3):
        for side in [0, 1]:
            sites += 1
            actual = word(side, x)
            charge = int((side, x) == (0, (0, 0, 0))) - int((side, x) == (0, (4, 0, 0)))
            assert len(actual) == 2 + charge
            if sum(x) == side:
                for j in [1, 2, 3]:
                    y = step(x, j, 1 - 2 * side)
                    assert (j in actual) == (sum(map(abs, x)) < sum(map(abs, y)))
    for i, j, k in permutations([1, 2, 3]):
        # Two preserving steps and an actual switch at the opposite vertex.
        x = (0, 0, 0)
        for r, label in enumerate((i, j, k)):
            x = step(x, label, (-1) ** r)
            w = word(1 - r % 2, x)
            assert label not in w
            assert {0, 1, 2, 3} - (w | {label}) == ({0} if r < 2 else {i})
        # No repeated site on a ray alternating i and j.
        x = (0, 0, 0)
        for t in range(1, 1001):
            label = i if t % 2 else j
            x = step(x, label, 1 if t % 2 else -1)
            assert sum(map(abs, x)) == t
            assert word(t % 2, x) | {label} == {1, 2, 3}
    print(f"Bulk construction: {sites:,} sites, six switches and six 1,000-hop ray prefixes.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    check()
