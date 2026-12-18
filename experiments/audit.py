"""Recompute the Hebrew samples and cross-text controls with integer arithmetic."""
import csv
import gzip
from itertools import accumulate
from math import isqrt
from pathlib import Path

from textual.verify import score

ABC = 'אבגדהוזחטיכלמנסעפצקרשת'
FINAL = str.maketrans('ךםןףץ', 'כמנפצ')
STANDARD = dict(zip(ABC, [*range(1, 10), *range(10, 100, 10), 100, 200, 300, 400]))
ORDINAL = dict(zip(ABC, range(1, 23)))


def hebrew(word, values=STANDARD):
    return sum(values[c] for c in word.translate(FINAL))


def triangular_index(n):
    r = isqrt(8*n + 1) // 2
    return r if r*(r+1) == 2*n else None


def hebrew_results():
    words = 'בראשית ברא אלהים את השמים ואת הארץ'.split()
    genesis = [hebrew(w) for w in words]
    lines = {}
    with Path('datasets/psalms.csv').open(encoding='utf8') as f:
        for n, (letter, left, right) in enumerate(list(csv.reader(f))[1:]):
            if ABC[n] != letter or not all(w.startswith(letter) for w in (left, right)):
                raise ValueError('Acrostic order changed')
            for ps, pair in zip([111, 112], [left, right]):
                a, b = pair.split()
                lines[f'{ps}.{n+1:02}'] = [hebrew(a, ORDINAL), hebrew(b, ORDINAL)]
    return dict(genesis=genesis, total=sum(genesis), name=hebrew('יהוה')+hebrew('אלהים'),
                wisdom=[hebrew('חכמה', v) for v in (ORDINAL, STANDARD)],
                love=score('ἀγάπη')[0], lines=lines,
                hits={k: sum(v) for k, v in lines.items() if sum(v) in (111, 93)})


def perfect_numbers(limit):
    sums = [0]*(limit+1)
    for i in range(1, limit//2+1):
        for j in range(2*i, limit+1, i):
            sums[j] += i
    return {n for n in range(1, limit+1) if sums[n] == n}


def scan(rows, base, mode):
    words = {r['bcv']: list(map(int, r[mode].split())) for r in rows}
    ref = {r['bcv']: r['book']+' '+str(int(r['bcv'][2:4]))+':'+str(int(r['bcv'][4:])) for r in rows}
    totals = {k: sum(v) for k, v in words.items()}
    openings = {k[:4] for k, v in words.items() if base in list(accumulate(v))[:-1]}
    target = base + totals['040101']
    ends = [k for k, t in totals.items() if t == target]
    triangular = {k for k,t in totals.items() if triangular_index(t)}
    perfect = perfect_numbers(max(map(max, words.values())))
    has_perfect = {k for k, v in words.items() if perfect.intersection(v)}
    rock = words['011618'][12]
    if rock != score('πέτρᾳ')[int(mode == 'omitted')]:
        raise ValueError('Unexpected score for Matthew 16:18 word 13')
    return dict(john=totals['040101'], combined=target, index=triangular_index(target),
                completions=sorted((triangular_index(t+base), ref[k]) for k,t in totals.items()
                                   if triangular_index(t+base)),
                corresponding_verses=[ref[k] for k in ends],
                corresponding_intersection=sorted({ref[k].split(':')[0] for k in ends if k[:4] in openings}),
                colossians=totals['120117'], repdigit=[ref[k] for k,v in totals.items() if v==6666],
                matthew={ref[k]:t for k,t in totals.items() if '011613'<=k<='011620'},
                rock=rock, peter=words['011618'][7], perfect_values=sorted(perfect),
                triangular_count=len(triangular), perfect_word_verses=len(has_perfect),
                both={ref[k]: [totals[k],triangular_index(totals[k]),sorted(perfect.intersection(words[k]))]
                      for k in sorted(triangular & has_perfect)})


def compute():
    with gzip.open('textual/scores.csv.gz','rt',encoding='utf8') as f:
        rows = list(csv.DictReader(f))
    h = hebrew_results()
    return {'hebrew': h, **{m:scan(rows,h['total'],m) for m in ['counted','omitted']}}
