"""Run through the root verify.py driver. See methodology/analysis.md."""
from pathlib import Path
import csv, math, gzip, sys
from collections import defaultdict
from fractions import Fraction as F
from markers import load
L = load()
V = {r['bcv']: r for r in csv.DictReader(gzip.open('textual/scores.csv.gz', 'rt'))}
ref = {r['book'] + ' ' + str(int(i[2:4])) + ':' + str(int(i[4:])): i for i, r in V.items()}
corner = sorted((i for i in V if 'ἀκρογωνιαῖος' in L[i] or {'λίθος', 'γωνία'} <= L[i]))

def results(data):

    def likelihood(w):
        return math.prod((F(w * a if h else n - a, n - a + w * a) for a, n, h in data))
    p = likelihood(1)
    out = []
    for weights in [[1], [2], [5], [10], [2, 5, 10], [2, 5, 10, 20, 50, 100]]:
        q = sum(map(likelihood, weights)) / len(weights)
        out.append((str(weights), float(q), float(q / p), 100 * float(q / (p + q))))
        print('%s   likelihood %.7f   BF %.5f   posterior %.3f%%' % out[-1])
    return out
for mode in ['counted', 'omitted']:
    chains = list(csv.DictReader(open('chains_' + mode + '.csv')))
    for method in ['book', 'chapter', 'book_exclude_1Pe2', 'exact_73_112']:
        print(mode, method)
        S = set()
        for row in chains:
            if method == 'exact_73_112' and (row['start_row'], row['end_row']) != ('73', '112'):
                continue
            S.update((i for i in V if ref[row['opening']] < i < ref[row['ending']]))
        data = []
        for b in sorted(set((i[:2] for i in corner))):
            block = [i for i in corner if i.startswith(b)]
            if method == 'book_exclude_1Pe2' and b == '21':
                continue
            pool = [i for i in V if i.startswith(block[0][:4] if method == 'chapter' else b)]
            k = len(block)
            positions = [pool[x:x + k] for x in range(len(pool) - k + 1) if pool[x][:4] == pool[x + k - 1][:4]]
            assert block in positions
            a = sum((bool(S.intersection(pos)) for pos in positions))
            h = bool(S.intersection(block))
            print(V[block[0]]['book'], a, len(positions), int(h))
            data.append((a, len(positions), h))
        print('expected hits', sum((a / n for a, n, h in data)), 'chance >=1', 1 - math.prod((1 - a / n for a, n, h in data)))
        results(data)

def matches(words):
    return {i for i in V if L[i] & set(words.split())}
creation = matches('κτίζω κτίσις κτίσμα κτίστης') | matches('λόγος') & matches('ἀρχή')
cohesion = matches('συνίστημι συνέχω συνδέω σύνδεσμος συμβιβάζω συναρμολογέω')

def istri(x):
    return math.isqrt(8 * x + 1) ** 2 == 8 * x + 1
from collections import Counter
for mode in ['counted', 'omitted']:
    W = {i: sum(map(int, r[mode].split())) for i, r in V.items()}
    chains = list(csv.DictReader(open('chains_' + mode + '.csv')))
    for scope in ['general', 'exclude_discovery_books', 'exact', 'chapter', 'no_cohesion', 'no_creation', 'no_corner']:
        exact = scope == 'exact'
        S = set()
        for row in chains:
            if exact and (row['start_row'], row['end_row']) != ('73', '112'):
                continue
            S.update((i for i in V if ref[row['opening']] < i < ref[row['ending']]))
        A = {i for i, v in W.items() if (v == 3627 if exact else istri(v + 2701))}
        B = {i for i, v in W.items() if (v == 6666 if exact else len(str(v)) == 4 and len(set(str(v))) == 1)}
        tracks = [(creation, A), (cohesion, B), (set(corner), S)]
        if scope.startswith('no_'):
            tracks.pop(['no_creation', 'no_cohesion', 'no_corner'].index(scope))
        probs = [1.0] * 6
        hits = []
        exp = 0
        print('JOINT', mode, scope)
        unit = 4 if scope == 'chapter' else 2
        for b in sorted(set((i[:unit] for i in V))):
            if scope == 'exclude_discovery_books' and b in {'04', '12', '21'}:
                continue
            ids = [i for i in V if i.startswith(b)]
            n = len(ids)
            loc = {v: j for j, v in enumerate(ids)}
            marks = [({loc[i] for i in loc.keys() & M}, {loc[i] for i in loc.keys() & H}) for M, H in tracks]
            if not any((M and H for M, H in marks)):
                continue
            outcomes = []
            for shift in range(n):
                if '210206' in loc and scope != 'no_corner' and (ids[(loc['210206'] + shift) % n][:4] != ids[(loc['210207'] + shift) % n][:4]):
                    continue
                if '210206' in loc and scope != 'no_corner' and ((loc['210207'] + shift) % n == 0):
                    continue
                outcomes.append(sum((any(((x + shift) % n in H for x in M)) for M, H in marks)))
            h = outcomes[0]
            counts = Counter(outcomes)
            if h:
                hits.append((b, h))
            exp += sum(outcomes) / len(outcomes)
            for idx, w in enumerate([1, 2, 5, 10, 20, 100]):
                probs[idx] *= counts[h] * w ** h / sum((c * w ** x for x, c in counts.items()))
            print(b, dict(counts), h)
        print('observed', hits, 'expected', exp)
        for idx in [1, 2, 3, (1, 2, 3), (1, 2, 3, 4, 5)]:
            p = probs[0]
            q = probs[idx] if type(idx) == int else sum((probs[j] for j in idx)) / len(idx)
            print(idx, 'L0', p, 'L1', q, 'BF', q / p, 'posterior', q / (p + q))
