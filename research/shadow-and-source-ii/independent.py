"""Check the frozen verb extract by symmetric differences of opening scores.
Run python independent.py [directory containing scores_verbs.txt.gz and CSVs].
SPDX-License-Identifier: Apache-2.0
"""
from collections import Counter, defaultdict
import csv
import gzip
from hashlib import sha256
from itertools import count
from pathlib import Path
import sys

DIGEST = 'a0168e3cdab2489e5ccdac902165362075ed099c2122a8e4b5f4850be6220d9b'


def check(ok, message):
    if not ok:
        raise ValueError(message)


def verify(folder):
    data = gzip.decompress((folder / 'scores_verbs.txt.gz').read_bytes())
    check(sha256(data).hexdigest() == DIGEST, 'Unexpected verb extract')

    def table(name):
        with (folder / name).open(encoding='utf-8', newline='') as f:
            return list(csv.reader(f))[1:]

    refs, totals, verbs, chapters, sizes = {}, {}, {}, defaultdict(list), {}
    anchors, prior = defaultdict(list), defaultdict(lambda: defaultdict(list))
    freq, concordance = Counter(), []
    for row in data.decode().splitlines():
        k, book, *words = row.split()
        refs[k] = f'{book} {int(k[2:4])}:{int(k[4:])}'
        chapters[k[:4]].append(k)
        sizes[k] = len(words)
        a = b = 0
        seen, tastes = set(), []
        for i, token in enumerate(words, 1):
            x, y, code, form = token.split(',')
            a, b, verb = a + int(x), b + int(y), int(code)
            if verb:
                seen.add(verb)
                freq[verb] += 1
            if verb == 1:
                tastes.append((str(i), form))
            if i < len(words):
                prior[k[:4]][a,b].append((k, i, frozenset(seen)))
        verbs[k], totals[k] = seen, (a,b)
        anchors[a,b].append(k)
        for i, form in tastes:
            concordance.append([refs[k], i, form, str(len(words)), str(a), str(b)])
    census = (len(refs), len(chapters), sum(sizes.values()), freq[1],
              len({r[0] for r in concordance}), len({r[0].split()[0] for r in concordance}))
    check(census == (7927, 260, 137554, 15, 15, 8), 'Corpus counts changed')
    check(concordance == table('concordance.csv'), 'Concordance differs')
    triangles = set()
    max_score = max(anchors)[0]
    for n in count(1):
        t = n*(n+1)//2
        if t > max_score:
            break
        triangles.add(t)

    def openings(end):
        return {s: rows for s, rows in prior[end[:4]].items() if rows[0][0] < end}

    def metrics(shared):
        return 1, int(bool(shared)), int(any(freq[v] <= 15 for v in shared)), int(1 in shared)

    def report(label, outcomes, expected):
        actual = tuple(map(sum, zip(*outcomes)))
        check(actual == expected, f'{label} totals differ: {actual}')
        print(label, *actual)

    cases, joint, john, rare, weighted = [], [], [], [], []
    pairs, passages = defaultdict(set), defaultdict(set)
    for (x,y), candidates in anchors.items():
        if len(candidates) != 2:
            continue
        left, right = candidates
        first, second = openings(left), openings(right)
        for a,b in first.keys() ^ second.keys():
            possible = anchors.get((x-a,y-b))
            if not possible:
                continue
            v,w,index = (left,right,first) if (a,b) in first else (right,left,second)
            for p,i,prefix in index[a,b]:
                if p >= v:
                    break
                overlap = prefix & verbs[w]
                passages[p,v,w].update(overlap)
                pairs[v,w].update(overlap)
                result = metrics(overlap)
                is_john = '040101' in possible
                triangle = a in triangles and x in triangles
                cases.append(result)
                weighted.extend([result] * len(possible))
                if triangle:
                    joint.append(result)
                key = [refs[p], str(i), refs[v], refs[w]]
                if is_john:
                    john.append(key + list(map(str,[a,b,x,y,int(triangle)])) +
                                [' '.join(map(str,sorted(freq[r] for r in overlap))), str(result[3])])
                if result[2]:
                    rare.append(key + list(map(str,[len(possible),int(is_john),int(triangle)])) +
                                [' '.join(map(str,sorted(freq[r] for r in overlap if freq[r]<=15))),str(result[3])])
    print('Sample / cases / any shared verb / rare / taste')
    report('All cutoffs', cases, (40219,3627,5,1))
    report('Count each anchor', weighted, (47376,4292,5,1))
    report('Both triangular', joint, (6,2,1,1))
    report('Pooled cutoffs', map(metrics,passages.values()), (16642,1590,4,1))
    report('Ordered pairs', map(metrics,pairs.values()), (1160,457,4,1))
    check(len(rare) == 5 and sorted(rare) == sorted(r[:-1] for r in table('rare_matches.csv')), 'Rare cases differ')
    check(len(john) == 7 and sorted(john) == sorted(table('john_cases.csv')), 'John cases differ')
    check([r[:4] for r in john if r[8]=='1'] == [['1Pe 2:3','4','1Pe 2:22','Mt 27:34']], 'John filter')
    print('PASS. Concordance, seven John cases and five rare matches verified.')


if __name__ == '__main__':
    if len(sys.argv) > 2:
        sys.exit('Usage: python independent.py [data directory]')
    try:
        verify(Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).resolve().parent)
    except (OSError, ValueError, EOFError, csv.Error) as error:
        sys.exit(f'Verification failed: {error}')
