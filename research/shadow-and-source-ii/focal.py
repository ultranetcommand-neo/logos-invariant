"""Rebuild the focal comparison and John's broader denominator from the word ledger."""
import csv
import gzip
from collections import defaultdict
from pathlib import Path
from itertools import accumulate

ROOT = Path(__file__).resolve().parent


def require(value, expected):
    if value != expected:
        raise ValueError(f'Found {value!r}, expected {expected!r}')


def main():
    text = 'בראשית ברא אלהים את השמים ואת הארץ'
    values = dict(zip('אבגדהוזחטיכלמנסעפצקרשת', [*range(1,10),*range(10,100,10),*range(100,500,100)]))
    normalized = text.translate(str.maketrans('ךםןףץ','כמנפצ'))
    hebrew = [sum(values[c] for c in word) for word in normalized.split()]
    require(hebrew, [913,203,86,401,395,407,296])
    words = defaultdict(list)
    with gzip.open(ROOT/'data/words.csv.gz','rt',encoding='utf8') as f:
        for r in csv.DictReader(f):
            words[r['bcv']].append((int(r['counted']),int(r['omitted']),r['verb']))
    past = defaultdict(list)
    whole = {}
    history = defaultdict(list)
    for verse, tokens in sorted(words.items()):
        sums = list(zip(*(accumulate([t[i] for t in tokens]) for i in (0,1))))
        whole[verse] = sums.pop()
        history[verse] = past[verse[:4]].copy()
        past[verse[:4]].extend((verse,i,score) for i,score in enumerate(sums,1))
    require(len(set(whole.values())),7172)
    anchor = whole['040101']
    require(anchor,(3627,3617))
    gap = (sum(hebrew),)*2
    total = tuple(x+y for x,y in zip(anchor,gap))
    require(total,(6328,6318))
    require([k for k,v in whole.items() if v==total],['012734','210222'])
    require([u for u in history['012734'] if u[2]==gap],[])
    require([u for u in history['210222'] if u[2]==gap],[('210203',4,gap)])
    require([r[0] for r in words['210203']],[15,828,380,1478,70,800])
    require(words['210203'][1][2], 'γεύομαι')
    require(words['012734'][8][2], 'γεύομαι')
    broad = [(u,i,v) for v,(x,y) in whole.items() for u,i,s in history[v]
             if (x-anchor[0], y-anchor[1])==s]
    require(len(broad),34)
    with gzip.open(ROOT/'data/cases.csv.gz','rt',encoding='utf8') as f:
        rows = list(csv.DictReader(f))
    require(len({tuple(sorted((r['v'],r['w']))) for r in rows}),612)
    require(sum(r['john']=='1' for r in rows),7)
    require(all((r['opening'],int(r['k']),r['v']) in broad for r in rows if r['john']=='1'), True)
    print('PASS Genesis, John, both candidates, the two verb positions, 34 openings and 7 filtered cases')


if __name__=='__main__':
    main()
