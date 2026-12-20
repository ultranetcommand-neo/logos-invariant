"""Optimal exact local recovery. Python 3.11+, standard library."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import prod
from heapq import heapify, heappop, heappush
from pathlib import Path
import json
from recovery import compute, check

ROOT = Path(__file__).resolve().parent

# J, M, L, T are the local increment flags. P is the Peter interval class.
W = ((6, 1), (1004, 1), (1048, 2), (109, 2), (2, 15, 4))
X = tuple(product(*(range(len(w)) for w in W)))
freq = tuple(prod(w[z] for w, z in zip(W, x)) for x in X)


def answer(j, m, l, t, p):
    return (j*int(p > 0), m, l*int(p == 2), t*int(p == 2))
answers = tuple(answer(*x) for x in X)
ALL = frozenset(range(len(X)))
# Any binary partition of two or three labels separates one label from the rest.
tests = [frozenset(i for i, x in enumerate(X) if x[k] == v)
         for k, w in enumerate(W) for v in (range(3) if len(w) == 3 else [1])]


@cache
def optimum(S, d):
    """Minimum total weighted path length at remaining depth d. None = impossible."""
    out = {answers[i] for i in S}
    if len(out) == 1: return 0
    if len(out) > 2**d: return None
    best = None
    for A in tests:
        left, right = S&A, S-A
        if not left or not right: continue
        u = optimum(left, d-1)
        if u is None: continue
        v = optimum(right, d-1)
        if v is not None and (best is None or u+v < best): best = u+v
    return None if best is None else best+sum(freq[i] for i in S)


def run_tree(x, policy):
    # Only calls to ask() can inspect x. Each returns one bit from one book.
    path = []
    def ask(i, v=1):
        b = int(x[i] == v)
        path.append((i, v, b))
        return b
    m = ask(1)
    if policy in ('fixed', 'initial', 'Peter-first', 'cap5'):
        late = ask(4, 2)
        if policy == 'fixed':
            mid = ask(4, 1)
            return (ask(0)*(late or mid), m, ask(2)*late, ask(3)*late), path
        if late: return (ask(0), m, ask(2), ask(3)), path
        if policy == 'Peter-first':
            j = ask(4, 1) and ask(0)
        elif policy == 'cap5':
            j = ask(0) and ask(4, 1)
        else:
            j = ask(0)*ask(4, 1)
        return (j, m, 0, 0), path
    j = ask(0)
    if j and ask(4, 1): return (1, m, 0, 0), path
    if ask(4, 2): return (j, m, ask(2), ask(3)), path
    return (0, m, 0, 0), path


def report():
    res, cert = compute()
    for name, data in [('results.json', res), ('witnesses.csv', cert)]:
        check((ROOT/name).read_text(encoding='utf8') == data, name)
    ref = json.loads(res)
    check(tuple(map(tuple, ref['local_weights'])) == W, 'local weights must follow from the observed flags')
    raw = ref['lists']
    mult, rem = divmod(sum(raw.values()), sum(freq))
    hist = Counter()
    for out, n in zip(answers, freq): hist[''.join(map(str, out))] += mult*n
    check(rem == 0 and hist == raw and len(hist) == 16, 'cross-check 16 exact masses')
    check(ref['local_patterns'] == {'0100':2, '1100':15, '1111':4}, 'Peter classes')
    print('All 16 integer masses and witnesses replayed. Total offsets in F81', sum(raw.values()))
    print('After both positive index tests', sum(ref['refined_lists'].values()),
          'placements in', len(ref['refined_lists']), 'answer classes')
    check(optimum(ALL, 4) is None, 'depth four')
    print('Depth 4 local impossible')
    for policy in ['fixed', 'initial', 'Peter-first', 'cap5', 'cap6']:
        h = Counter()
        for x, y, n in zip(X, answers, freq):
            out, path = run_tree(x, policy)
            check(y == out, str((x, y, path)))
            h[len(path)] += n
        cost = sum(k*v for k, v in h.items())
        if policy.startswith('cap'):
            d = int(policy[-1])
            check(max(h) == d and cost == optimum(ALL, d), 'optimality')
        avg = Q(cost, sum(freq))
        print(policy, 'mean', avg, '=', f'{float(avg):.9f}', 'depth probabilities',
              {k:str(Q(v, sum(freq))) for k, v in sorted(h.items())})
    # Arbitrary binary questions can implement any prefix tree on the answer set.
    heap = list(raw.values())
    heapify(heap)
    cost = 0
    while len(heap) > 1:
        z = heappop(heap)+heappop(heap)
        cost += z
        heappush(heap, z)
    print('Arbitrary global questions, no depth cap, Huffman mean',
          f'{float(Q(cost, heap[0])):.9f}')


if __name__ == '__main__': report()
