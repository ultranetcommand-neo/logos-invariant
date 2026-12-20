"""Count the subsets of qualifying chains exactly, using independent offsets per unit."""
import json
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import accumulate
from math import prod
from pathlib import Path
import catalog as base

BOOK = lambda key: key[:2]
CHAPTER = lambda key: key[:4]
WITNESS = ('210203', 2701, '040101', '210222')


def require(test, msg):
    if not test:
        raise ValueError(msg)


def assemble(mode):
    w = {v: list(map(int, row[mode].split())) for v, row in base.rows.items()}
    totals = {v:sum(xs) for v, xs in w.items()}
    prefixes = {v:list(accumulate(xs[:-1])) for v, xs in w.items()}
    chains = sorted(base.build_chains(prefixes, totals))
    require(len(chains) == (57 if mode == 'counted' else 74), 'unexpected chain count')
    require(len(chains) == len(set(chains)), 'duplicate chain')
    targets = [{v for v, x in totals.items() if base.triangle(x+base.G)},
               {v for v, x in totals.items() if 1000 <= x <= 9999 and x%1111 == 0},
               base.span_sites(chains)]
    return chains, targets


def prepare(mode, scope):
    key = BOOK if scope == 'books' else CHAPTER
    chains, targets = assemble(mode)
    groups = defaultdict(list)
    for v in sorted(base.rows):
        groups[key(v)].append(v)
    # Every shift of a unit moves all of its creation, cohesion and
    # cornerstone markers together. A target is a verse, not a word.
    factors = {}
    requirements = defaultdict(list)
    for i, (start, p, inc, end) in enumerate(chains):
        requirements[key(inc)].append((i, 0, {inc}))
        requirements[key(start)].append((i, 2, {v for v in base.chapters[CHAPTER(start)] if start < v < end}))
    for g, ids in groups.items():
        n = len(ids)
        idx = {v:j for j, v in enumerate(ids)}
        marks = [[idx[v] for v in sorted(tagset) if v in idx]
               for tagset in (base.creation, base.cohesion, base.corner)]
        # Record the set of failed chain requirements as bits. When a
        # unit contributes both sides, failure of either blocks that chain.
        rows = []
        for d in range(n):
            if '210206' in idx:
                left = (idx['210206']+d)%n
                right = (idx['210207']+d)%n
                if right != left+1 or CHAPTER(ids[left]) != CHAPTER(ids[right]): continue
            shifted = [{ids[(pos+d)%n] for pos in src} for src in marks]
            track = tuple(bool(x&t) for x, t in zip(shifted, targets))
            veto = 0
            for i, which, pool in requirements[g]:
                if not (shifted[which]&pool): veto |= 1 << i
            rows.append((d, veto, track))
        require(rows and rows[0][0] == 0, 'missing actual offset')
        factors[g] = rows
    return chains, factors


def select(factors, scenario):
    for g, rows in factors.items():
        if scenario == 'observed':
            rows = rows[:1]
        elif scenario == 'john_fixed' and g.startswith('04'):
            rows = rows[:1]
        elif scenario == 'john_creation_point' and g == '04':
            rows = [r for r in rows if r[2][0]]
        elif scenario == 'john_and_peter_points':
            if g == '04': rows = [r for r in rows if r[2][0]]
            if g == '21': rows = [r for r in rows if r[2][2]]
        elif scenario == 'all_track_flags':
            rows = [r for r in rows if r[2] == rows[0][2]]
        elif scenario == 'all_book_scores':
            rows = [r for r in rows if sum(r[2]) == sum(rows[0][2])]
        elif scenario == 'john_peter_fixed' and g in ('04', '21'):
            rows = rows[:1]
        require(rows, 'empty conditioning event')
        yield g, Counter(veto for _, veto, _ in rows)


def bitids(x):
    while x:
        b = x&-x
        yield b.bit_length()-1
        x -= b


def solve(chains, factors, scenario):
    rows = dict(select(factors, scenario))
    permitted = prod(sum(h.values()) for h in rows.values())
    # First check: direct single-chain event probabilities, independently
    # across units but always with the same shift for roles in a single unit.
    marginal = []
    for i in range(len(chains)):
        numerator = prod(sum(n for v, n in h.items() if not (v >> i)&1) for h in rows.values())
        marginal.append(Q(numerator, permitted))
    live = sum(1 << i for i, p in enumerate(marginal) if p)
    # Each state is an exact set of still-possible chain identities.
    # The weight is the number of joint placements producing that set.
    hist = Counter({live:1})
    def width(h):
        col = 0
        for mask in h: col |= mask
        return (col&live).bit_count()
    for h in sorted(rows.values(), key=width, reverse=True):
        compact = Counter()
        for v, n in h.items(): compact[v&live] += n
        nxt = Counter()
        for remaining, ways in hist.items():
            for block, mult in compact.items(): nxt[remaining&~block] += ways*mult
        hist = nxt
    require(sum(hist.values()) == permitted, 'lost probability mass')
    # Ensure every identity has its predicted marginal, not just the right count.
    by_chain = Counter()
    counts = Counter()
    for mask, mult in hist.items():
        counts[mask.bit_count()] += mult
        for i in bitids(mask): by_chain[i] += mult
    require(all(Q(by_chain[i], permitted) == p for i, p in enumerate(marginal)), 'marginal check')
    mean = Q(sum(k*v for k, v in counts.items()), permitted)
    require(mean == sum(marginal), 'expectation check')
    tail = 1-Q(counts[0], permitted)
    focus = (1 << chains.index(WITNESS)) if WITNESS in chains else 0
    after = Q(sum(n for m, n in hist.items() if m&~focus), permitted)
    particular = Q(sum(n for m, n in hist.items() if m&focus), permitted)
    return dict(active=live.bit_count(), expected=mean, any=tail, after_deletion=after,
                specific=particular, only_specific=tail-after, placements=permitted,
                pmf={k:Q(v, permitted) for k, v in sorted(counts.items())}, per_chain=marginal)


def frac(q): return f'{q.numerator}/{q.denominator}'


def show(x): return f'{100*float(x):.9f}%'


def case_name(c):
    a, p, x, b = c
    return f'{base.label(a)} [{p}] + {base.label(x)} -> {base.label(b)}'


def compute():
    results = {}
    for mode in ['counted', 'omitted']:
        results[mode] = {}
        for scope in ['books', 'chapters']:
            chains, factors = prepare(mode, scope)
            summary = results[mode][scope] = {}
            observed = solve(chains, factors, 'observed')
            hits = [x for x, p in zip(chains, observed['per_chain']) if p]
            require(hits == ([WITNESS] if mode == 'counted' else []), 'observed chain mismatch')
            print(f'\n{mode} iota, {scope}. {len(chains)} eligible, {len(hits)} observed.')
            summary['observed'] = [case_name(h) for h in hits]
            summary['all_chains'] = [case_name(c) for c in chains]
            scenarios = ['uniform', 'john_fixed']
            if mode == 'counted' and scope == 'books':
                scenarios += ['john_creation_point', 'john_and_peter_points', 'all_book_scores', 'all_track_flags', 'john_peter_fixed']
            for scenario in scenarios:
                r = solve(chains, factors, scenario)
                summary[scenario] = r
                print(f"{scenario:24} active={r['active']:2d} E={float(r['expected']):.9f} any={show(r['any'])} specific={show(r['specific'])} after deletion={show(r['after_deletion'])}")
                if scenario == 'uniform' and scope == 'chapters':
                    for c, p in zip(chains, r['per_chain']):
                        if p: print('  ', case_name(c), frac(p))
                if mode == 'counted' and scope == 'books' and scenario in ('uniform', 'john_creation_point', 'john_and_peter_points', 'all_book_scores', 'all_track_flags'):
                    print('  Exact Pr(any) =', frac(r['any']), 'specific =', frac(r['specific']))
    return results


if __name__ == '__main__':
    results = compute()
    print('\nThe probabilities are for at least one qualifying chain. With zero observed, the observed upper tail is 1.')
    out = Path(__file__).parent/'exact.json'
    data = json.dumps(results, ensure_ascii=False, default=frac, indent=2, sort_keys=True)+'\n'

    require(json.loads(out.read_text(encoding='utf8')) == json.loads(data), 'saved JSON differs')
    print('PASS. Exact results agree with exact.json.')
