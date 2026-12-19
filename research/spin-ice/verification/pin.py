"""Two counterexamples to extending the neutral-layer mean to a layer with a pin.

A positive defect starts at A000 and B100 is pinned. Work in scaled time s*t.
One hexadecimal digit per A site, in increasing lexicographic site order.
This convention lists A000 FIRST. The 256-spin CSV instead lists it LAST.
"""

from fractions import Fraction
from itertools import product

WORDS = {
    3: "".join(
        format(sum(1 << int(j) for j in word), "x")
        for word in """123 01 23  01 01 12  03 13 12
          01 01 03  01 02 01  01 13 23
          12 23 12  23 12 12  12 12 02""".split()
    ),
    5: "e336a9c6c63666536a663a3666365ac5a69663c36a663636a655353333c33333333333333533355335633566336663366a536c636c66366663c6665666c66",
}
ROOT = (0, 0, 0, 0)
PIN = (1, 1, 0, 0)


def example(n):
    sites = list(product(range(2), range(n), range(n), range(n)))

    def across(site, j):
        side, *x = site
        if j:
            x[j - 1] = (x[j - 1] + 1 - 2 * side) % n
        return (1 - side, *x)

    def bond(v, j):
        return (across(v, j) if v[0] else v, j)

    def inward(s, v):
        return {j for j in range(4) if ((bond(v, j) in s) != bool(v[0]))}

    def check_charges(s, root):
        q = {v: len(inward(s, v)) - 2 for v in sites}
        assert {v: x for v, x in q.items() if x} == {root: 1, PIN: -1}

    def moves(s, v):
        check_charges(s, v)
        assert inward(s, v) == {1, 2, 3}
        for j in (1, 2, 3):
            u = across(v, j)
            if u == PIN:
                continue
            t = s ^ {bond(v, j)}
            check_charges(t, u)
            yield u, t, 0 in inward(t, u)

    a = [v for v in sites if not v[0]]
    assert len(a) == len(WORDS[n]) == n**3
    init = frozenset(
        (v, j) for v, w in zip(a, WORDS[n]) for j in range(4) if int(w, 16) & (1 << j)
    )
    frontier = [(ROOT, init)]
    seen = {ROOT: init}
    rates = {}
    for v, s in frontier:
        options = list(moves(s, v))
        if any(switch for _, _, switch in options):
            continue
        rates[v] = set()
        for u, t, _ in options:
            rates[v].add(u)
            if u not in seen:
                seen[u] = t
                frontier.append((u, t))
            else:
                assert seen[u] == t
    assert len(rates[ROOT]) == 2 and rates[ROOT] <= rates.keys()
    assert any(rates[w] - rates.keys() for w in rates[ROOT])
    # Solve d_v t_v - sum_{w blocked neighbor} t_w = 1. An enabled
    # neighbor contributes zero. d_v excludes the pinned position.
    rows = [
        [Fraction(len(rates[v]) * (v == w) - (w in rates[v])) for w in rates] + [Fraction(1)]
        for v in rates
    ]
    for i in range(len(rows)):
        assert rows[i][i] > 0
        rows[i] = [x / rows[i][i] for x in rows[i]]
        for j in range(len(rows)):
            if i != j:
                rows[j] = [a - rows[j][i] * b for a, b in zip(rows[j], rows[i])]
    t = dict(zip(rates, [row[-1] for row in rows]))
    for v, neighbors in rates.items():
        assert sum(t[v] - t.get(w, 0) for w in neighbors) == 1
    if n == 3:
        assert len(rates) == 3 and t[ROOT] == Fraction(5, 4)
        assert all(t[w] == Fraction(3, 4) for w in rates[ROOT])
    if n == 5:
        assert t[ROOT] == Fraction(213, 106)
    print(
        f"B100 pinned, L={n}, D=2, {len(rates)} blocked sites, scaled mean {t[ROOT]} at A000."
    )
    return rates, t


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    for n in WORDS:
        example(n)
