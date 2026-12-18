"""Run through the root verify.py driver. See methodology/analysis.md."""
from collections import defaultdict, Counter
from itertools import accumulate
import sys, csv, gzip, math, subprocess
from pathlib import Path
from markers import load
L = load()
rows = list(csv.DictReader(gzip.open('textual/scores.csv.gz', 'rt')))
V = {r['bcv']: r for r in rows}
C = sorted(set((i[:4] for i in V)))

def name(i):
    return V[i]['book'] + ' ' + str(int(i[2:4])) + ':' + str(int(i[4:]))

def chapter(c):
    return name(next((i for i in V if i.startswith(c)))).split(':')[0]

def tri(n):
    return n * (n + 1) // 2

def index(x):
    n = math.isqrt(8 * x + 1) // 2
    return n if tri(n) == x else 0

def group(i):
    b = int(i[:2])
    return (0 if b <= 4 else 1 if b == 5 else 2 if b <= 21 else 3 if b <= 26 else 4, (int(V[i]['letters']) - 1) // 20)

def matches(words):
    return {i for i in V if L[i] & set(words.split())}

def cs(S):
    return {i[:4] for i in S}
creation = matches('κτίζω κτίσις κτίσμα κτίστης')
logos = matches('λόγος') & matches('ἀρχή')
cohesion = matches('συνίστημι συνέχω συνδέω σύνδεσμος συμβιβάζω συναρμολογέω')
stone = matches('λίθος ἀκρογωνιαῖος')
corner = matches('ἀκρογωνιαῖος') | matches('λίθος') & matches('γωνία')
building = stone | matches('οἰκοδομέω οἰκοδομή θεμέλιος')
print('Corner verses', list(map(name, sorted(corner))))
ex = {'040101', '120117'} | {i for i in V if i.startswith('2102')}
for mode in ['counted', 'omitted']:
    P = {i: list(accumulate(map(int, r[mode].split()))) for i, r in V.items()}
    W = {i: v[-1] for i, v in P.items()}
    print('\n', mode)
    for x in [2701, 3627, 6328, 6666]:
        print(x, [name(i) for i in V if W[i] == x])
    A = {i for i in V if 2701 in P[i][:-1]}
    B = {i for i in V if W[i] == 6328}
    J = cs(A) & cs(B)
    print('Chapter intersection', list(map(chapter, J)))
    for label, S in [('corner', corner), ('stone', stone), ('building', building)]:
        print(label, 'chapters, A, B, both', len(cs(S)), len(cs(S) & cs(A)), len(cs(S) & cs(B)), len(cs(S) & J))
    print('Any triangular verse', sum((bool(index(x)) for x in W.values())))
    complete = {i for i in V if index(W[i] + 2701)}
    rep = {i for i in V if len(str(W[i])) == 4 and len(set(str(W[i]))) == 1}
    print('Completers', [(name(i), W[i], index(W[i] + 2701)) for i in sorted(complete)])
    print('Repdigits', [(name(i), W[i]) for i in sorted(rep)])
    for drop in [set(), ex]:
        D = set(V) - drop
        print('Excluded', len(drop), 'verses. Test, hits, size, others hits, others size, expected hits from matched others')
        for label, S, H in [('creation', creation, complete), ('beginning+word', logos, complete), ('combined', creation | logos, complete), ('cohesion', cohesion, rep), ('stone', stone, complete), ('building', building, complete)]:
            I = S & D
            O = D - I
            N = Counter(map(group, O))
            K = Counter(map(group, O & H))
            print(label, len(I & H), len(I), len(O & H), len(O), round(math.fsum((K[group(i)] / N[group(i)] for i in I if N[group(i)])), 3), 'unmatched', sum((not N[group(i)] for i in I)))
    pairs = set()
    for c in C:
        ids = [i for i in V if i[:4] == c]
        for j in ids:
            n = index(W[j])
            if not n:
                continue
            for i in ids:
                if i == j:
                    continue
                for a in P[i][:-1]:
                    m = index(a)
                    if 5 <= m < n and m % 2:
                        pairs.add((c, m, n))
    print('general chapter matches', len(pairs), 'distinct chapters', len({c for c, m, n in pairs}), 'corner chapters', [(chapter(c), m, n) for c, m, n in sorted(pairs) if c in cs(corner)])
    p = 1 - math.comb(len(C) - len(cs(A)), len(cs(B))) / math.comb(len(C), len(cs(B)))
    print('Uniform overlap benchmark', p)
    print('B strata', [(name(j), sum((group(i) == group(j) for i in V)), sum((group(i) == group(j) and i[:4] in cs(A) for i in V))) for j in sorted(B)])
    if mode == 'counted':
        print('A hits', [(name(i), P[i].index(2701) + 1) for i in sorted(A)])

        def test(i, t):
            if t == 0:
                return i[:4] in cs(A)
            if t == 1:
                return i[:4] in cs(A) & cs(corner)
            return any((a[:4] == i[:4] and a < k < i and (k[:4] == i[:4]) for a in A for k in corner))
        for label, fun in [('section and length', group), ('book and length', lambda i: (i[:2], group(i)[1])), ('section and word count', lambda i: (group(i)[0], len(P[i])))]:
            assert len(set(map(fun, B))) == len(B)
            for t in range(3):
                ratios = []
                for j in sorted(B):
                    pool = [i for i in V if fun(i) == fun(j)]
                    ratios.append((sum((test(i, t) for i in pool)), len(pool)))
                print(label, ['any', 'corner chapter', 'in sequence'][t], ratios, 1 - math.prod((1 - a / b for a, b in ratios)))
        for i in sorted(corner):
            print(name(i), 'whole', W[i], 'prefix 2701?', i in A)
        for c in sorted(cs(corner)):
            print(chapter(c), 'prefixes', [(name(i), P[i].index(2701) + 1) for i in sorted(A) if i.startswith(c)], 'whole triangular', [(name(i), index(W[i])) for i in V if i.startswith(c) and index(W[i])])
        for j in ['040101', '120117']:
            print(name(j), 'length controls', [(sum((W[i] == W[j] for i in V if fn(i) == fn(j))), sum((fn(i) == fn(j) for i in V))) for fn in [group, lambda i: (i[:2], group(i)[1])]])
        print('cohesion terms', [(name(i), W[i]) for i in sorted(cohesion)])
        print('logos', [(name(i), W[i]) for i in sorted(logos)])
    bysum = defaultdict(list)
    for i, v in W.items():
        bysum[v].append(i)

    def links(m, n, c):
        return [(a, j, z) for j in V if j.startswith(c) and W[j] == tri(n) for a in V if a.startswith(c) and a < j and (tri(m) in P[a][:-1]) for z in bysum[tri(n) - tri(m)] if z not in (a, j)]
    triples = [(m, n, c, a, j, z) for c, m, n in sorted(pairs) for a, j, z in links(m, n, c)]
    for label, items in [('all', triples), ('fixed 73', [r for r in triples if r[0] == 73])]:
        print(label, 'ordered linked triples', len(items), 'chapters', len({r[2] for r in items}), 'increments', len({r[-1] for r in items}))
        for m, n, c, a, j, z in items:
            if any((a < k < j for k in corner)) or label == 'fixed 73':
                print('case', m, n, name(a), name(j), name(z), 'corner inside', any((a < k < j for k in corner)))
    print('all ordered spans including a corner', [(name(a), name(j), name(z)) for m, n, c, a, j, z in triples if any((a < k < j for k in corner))])
    for label, S in [('building', building), ('stone', stone), ('corner', corner)]:
        Q = [(m, n, c, a, j, z) for m, n, c, a, j, z in triples if any((a < k < j for k in S))]
        print(label, 'triples', len(Q), 'chapters', sorted(map(chapter, {q[2] for q in Q})), 'increment with creation or word+beginning', [name(q[-1]) for q in Q if q[-1] in creation | logos])
    if mode == 'counted': print('verse candidates in section-length control', [(name(i), W[i]) for i in sorted(V) if test(i, 2) and group(i) in set(map(group, B))])
    with open('chains_' + mode + '.csv', 'w', encoding='utf8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['start_row', 'end_row', 'opening', 'words', 'start_value', 'added_verse', 'added_value', 'ending', 'end_value', 'corner_between', 'building_between', 'creation_or_logos_added'])
        for m, n, c, a, j, z in triples:
            writer.writerow([m, n, name(a), P[a].index(tri(m)) + 1, tri(m), name(z), W[z], name(j), W[j], ' '.join((name(k) for k in sorted(corner) if a < k < j)), ' '.join((name(k) for k in sorted(building) if a < k < j)), z in creation | logos])
