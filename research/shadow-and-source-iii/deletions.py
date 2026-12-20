"""Delete chains while keeping marker positions, verses and all other tracks fixed."""
from fractions import Fraction as Q
from itertools import accumulate, combinations
import catalog as a


def factor(model):
    obs, dist = a.distribution(model)
    return sum(Q(w**obs, 1)/sum(p*w**k for k, p in dist.items()) for w in (2, 5, 10))/3


def main():
    values = {k:list(map(int, r['counted'].split())) for k, r in a.rows.items()}
    totals = {k:sum(w) for k, w in values.items()}
    chains = a.build_chains({k:list(accumulate(w[:-1])) for k, w in values.items()}, totals)
    first = [(a.creation, {k for k, v in totals.items() if a.triangle(a.G+v)}),
           (a.cohesion, {k for k, v in totals.items() if 1000 <= v <= 9999 and v%1111 == 0})]
    def model(kept):
        return a.rotation_model(a.books, first+[(a.corner, a.span_sites(kept))])
    def overlaps(chain):
        start, _, _, end = chain
        return any(start < k < end for k in a.corner)
    triple = sorted([c for c in chains if overlaps(c)], key=lambda c:c[1])
    left = [c for c in chains if c not in triple]
    genesis = [c for c in chains if c[1] == a.G]
    marked = [c for c in chains if c[2] in a.creation]
    linked = [c for c in marked if overlaps(c)]
    print('Counted iota. Total chains', len(chains), 'covering cornerstone vocabulary', len(triple))
    print('Starting at 2701', len(genesis), 'with creation/Logos increment', len(marked),
          'with both a marked increment and a cornerstone interval', len(linked))
    if not (genesis == marked == linked == [('210203', 2701, '040101', '210222')]):
        raise ValueError('Unique record differs')
    print('Opening | Prefix | Added verse | Added score | End | Marked increment')
    for start, p, inc, end in triple:
        print(a.label(start), p, a.label(inc), totals[inc], a.label(end), inc in a.creation, sep=' | ')
    if len(triple) != 3 or a.span_sites([triple[0]]) != a.span_sites([triple[1]]):
        raise ValueError("The first two spans should coincide")
    if not a.span_sites([triple[1]]) < a.span_sites([triple[2]]):
        raise ValueError("The third span must strictly contain the first two")
    orig = model(chains)
    full = factor(orig)
    orig_sites = a.span_sites(chains)
    print('Deleted prefixes | 1Pe scoring offsets | score | BF | posterior | eligible sites | all eligible sites unchanged')
    for n in range(4):
        for gone in combinations(triple, n):
            kept = left+[x for x in triple if x not in gone]
            sim = model(kept)
            bf = factor(sim)
            k = sum(h[0] for h in sim.values())
            hits = sim['1Pe'][1]
            print(', '.join(str(x[1]) for x in gone) or 'none',
                  f'{hits[1]}/{sum(hits.values())}', k, f'{float(bf):.8f}',
                  f'{float(bf/(1+bf)):.6%}', len(a.span_sites(kept)), orig_sites == a.span_sites(kept), sep=' | ')
            if sim['1Pe'][0] != int(n < 3): raise ValueError('Unexpected 1 Peter score')
            if 4950 not in [x[1] for x in gone] and sim != orig:
                raise ValueError('Largest interval should contain the other two')
    # If the records themselves are retained the linkage disappears on deletion.
    # Counting the chain from 2701 as an independent, new test would be circular.
    print('Single deletions leaving the entire eligible set unchanged:',
           sum(a.span_sites(chains[:i]+chains[i+1:]) == orig_sites for i in range(len(chains))))
    print('Conditional comparisons for the unmodified catalog')
    for known in [set(), {'Jn', 'Col'}, {'Jn', 'Col', '1Pe'}]:
        sub = {b:v for b, v in orig.items() if b in known}
        obs, dist = a.distribution(orig, known)
        print('Fixed', sorted(known), 'upper tail', f'{float(sum(p for k, p in dist.items() if k >= obs)):.9%}',
              'incremental BF', f'{float(full/factor(sub)):.8f}')
        if len(known) == 3: print('No additional hits', f'{float(dist[obs]):.9%}')
    print('All comparisons are retrospective. No search-wide probability is implied.')


if __name__ == '__main__': main()
