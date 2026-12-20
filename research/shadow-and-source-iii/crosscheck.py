"""Cross-check the union probability by recursive conditioning from the two published CSVs.
No imports from catalog.py, coupled.py, or conditioning.py. Standard library only.
"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import groupby
from math import prod
from pathlib import Path
import csv, gzip, json
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
with gzip.open(ROOT/'textual/scores.csv.gz', 'rt', encoding='utf8') as f:
    verses = {r['bcv']:r for r in csv.DictReader(f)}
ref = {f"{r['book']} {int(k[2:4])}:{int(k[4:])}":k for k, r in verses.items()}
voc = {}
for row in (ROOT/'datasets/markers.txt').read_text(encoding='utf8').splitlines():
    k, *words = row.split()
    voc[k] = set(words)
creation = {k for k, w in voc.items() if w&set('κτίζω κτίσις κτίσμα κτίστης'.split()) or {'λόγος', 'ἀρχή'} <= w}
corner = {k for k, w in voc.items() if 'ἀκρογωνιαῖος' in w or {'γωνία', 'λίθος'} <= w}
saved = json.loads((HERE/'exact.json').read_text(encoding='utf8'))


def check(mode, scope, fixed):
    width = 2 if scope == 'books' else 4
    label = 'john_fixed' if fixed else 'uniform'
    wanted = saved[mode][scope][label]
    units = {g:list(it) for g, it in groupby(verses, key=lambda v:v[:width])}
    ix = {v:j for ids in units.values() for j, v in enumerate(ids)}
    def allowed(g):
        vs = units[g]
        if fixed and g.startswith('04'): return {0}
        if '210206' not in vs: return set(range(len(vs)))
        return {(j-ix['210206'])%len(vs) for j in range(len(vs)-1) if vs[j][:4] == vs[j+1][:4]}
    offsets = {g:allowed(g) for g in units}
    events = []
    sides = 0
    with (ROOT/'results'/f'chains_{mode}.csv').open(encoding='utf8') as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        a, b, c = (ref[r[t]] for t in ('opening', 'added_verse', 'ending'))
        def value(key, n=None): return sum(map(int, verses[key][mode].split()[:n]))
        if (value(a, int(r['words'])) != int(r['start_value']) or value(b) != int(r['added_value'])
            or value(c) != int(r['end_value']) or value(c)-value(b) != int(r['start_value'])
            or a[:4] != c[:4] or a >= c): raise ValueError(r)
        g, h = a[:width], b[:width]
        left = offsets[g]&{(j-ix[t])%len(units[g]) for t in corner.intersection(units[g])
                         for j in range(ix[a]+1, ix[c])}
        right = offsets[h]&{(ix[b]-ix[t])%len(units[h]) for t in creation.intersection(units[h])}
        if left and right: sides += 1
        need = {g:left}
        need[h] = need.get(h, right)&right
        if all(need.values()): events.append((need, b == '040101' and a == '210203' and c == '210222' and int(r['start_value']) == 2701))
    @lru_cache(None)
    def union(active, assigned):
        if not active: return F(0)
        if any(set(events[i][0]) <= assigned for i in active): return F(1)
        use = Counter(g for i in active for g in events[i][0] if g not in assigned)
        g = max(use, key=use.get)
        outcomes = Counter(tuple(i for i in active if g not in events[i][0] or shift in events[i][0][g])
                         for shift in offsets[g])
        return sum(m*union(sub, assigned|{g}) for sub, m in outcomes.items())/len(offsets[g])
    all_events = tuple(range(len(events)))
    p = union(all_events, frozenset())
    after = union(tuple(i for i in all_events if not events[i][1]), frozenset())
    e = sum(prod(F(len(v), len(offsets[g])) for g, v in opts.items()) for opts, _ in events)
    obs = sum(all(0 in v for v in opts.values()) for opts, _ in events)
    if not (p == F(wanted['any']) and after == F(wanted['after_deletion']) and
            e == F(wanted['expected']) and len(events) == wanted['active'] and obs == int(mode == 'counted')):
        raise ValueError((mode, scope, label))
    print(mode, scope, label, '| eligible', len(rows), '| sides separately possible', sides,
          '| jointly possible', len(events), '| observed', obs, '| PASS')


if __name__ == '__main__':
    for m in ('counted', 'omitted'):
        for s in ('books', 'chapters'):
            for freeze in (False, True): check(m, s, freeze)
