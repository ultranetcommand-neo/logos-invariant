"""How often is information about coupling recoverable from the old score?"""
from fractions import Fraction as Q
from collections import Counter
from math import prod
from coupled import prepare, solve, require, show, frac, WITNESS


def joint(chains, factors):
    # Compute the joint distribution of K (old three-track total) and
    # indicators for any coupled chain and for the specific John chain.
    live = sum(1 << i for i, x in enumerate(solve(chains, factors, 'uniform')['per_chain']) if x)
    focus = 1 << chains.index(WITNESS)
    def blocks(rows):
        return Counter((veto&live, sum(flags)) for _, veto, flags in rows)
    def size(block):
        u = 0
        for m, k in block:
            u |= m
        return u.bit_count()
    mass = Counter({(live, 0):1})
    for block in sorted(map(blocks, factors.values()), key=size, reverse=True):
        new = Counter()
        for (left, k), w in mass.items():
            for (v, s), n in block.items():
                new[left&~v, k+s] += w*n
        mass = new
    require(sum(mass.values()) == prod(map(len, factors.values())), 'joint mass')
    return mass, focus


def stats():
    chains, units = prepare('counted', 'books')
    mass, focus = joint(chains, units)
    num = sum(mass.values())
    base = solve(chains, units, 'uniform')
    print('Counted spelling, uniform within-book shifts. K is the original three-track score.')
    for title, condition in [('All', lambda k:True), ('K=3', lambda k:k == 3), ('K>=3', lambda k:k >= 3)]:
        n = sum(count for (mask, k), count in mass.items() if condition(k))
        any_chain = Q(sum(count for (mask, k), count in mass.items() if condition(k) and mask), n)
        original = Q(sum(count for (mask, k), count in mass.items() if condition(k) and mask&focus), n)
        print(title, 'population', show(Q(n, num)), 'any', show(any_chain), 'specific', show(original))
        print('  Exact, any', frac(any_chain), 'specific', frac(original))
        if title == 'All':
            require(any_chain == base['any'] and original == base['specific'], 'marginal event mismatch')
        if title == 'K>=3':
            require(abs(n/num-.029106576559170566) < 1e-14, 'old score tail')
    print('Book / permitted shifts / shifts keeping observed track flags / shifts also matching the witness')
    ix = chains.index(WITNESS)
    for code in ('04', '21'):
        rows = units[code]
        flags = [r for r in rows if r[2] == rows[0][2]]
        print(code, len(rows), len(flags), sum(not (veto >> ix)&1 for _, veto, _ in flags))
    # With three scoring books fixed by track, surviving candidate events are
    # all in 1 Peter and use four distinct increment books. Given its offset,
    # those four event probabilities combine independently.
    r = solve(chains, units, 'all_track_flags')
    live = [i for i, p in enumerate(r['per_chain']) if p]
    sources = [chains[i][2][:2] for i in live]
    require(len(set(sources)) == len(live) == 4 and '21' not in sources and
        all(chains[i][0][:2] == '21' for i in live), 'conditional structure')
    keep = {g:[d for _, d, f in rows if f == rows[0][2]] for g, rows in units.items()}
    def avoid(i, g):
        return Q(sum((v >> i)&1 for v in keep[g]), len(keep[g]))
    cond = 1-sum(prod(avoid(i, g) for i, g in zip(live, sources) if not (v >> i)&1)
               for v in keep['21'])/len(keep['21'])
    require(cond == r['any'] and r['specific'] == Q(19, 147), 'conditional check')
    print('Given the entire observed book-by-track pattern, any', show(cond), 'specific', show(r['specific']))
    print('PASS. Independent conditional calculation over 21 allowed scoring positions in 1 Peter.')


if __name__ == '__main__': stats()
