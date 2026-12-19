"""Audit the saved LIGHT report only. No source access or further experiment."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
from statistics import median_low

ROOT = Path(__file__).resolve().parent


def require(valid, what):
    if not valid:
        raise ValueError(what)


def check(f):
    # Direct enumeration by repeated addition, independent of the scorer's root test.
    abc = 'אבגדהוזחטיכלמנסעפצקרשת'
    value = sum((abc.index(x) % 9 + 1) * 10 ** (abc.index(x) // 9) for x in f['form'])
    total, row = 0, 0
    while total < value:
        row += 1
        total += row
    hit = total == value and row >= 5 and row % 2 == 1
    require(value == f['value'], 'Word score')
    require(f['triangular_index'] == (row if total == value else None), 'Triangle')
    require(hit == f['hit'], 'Hit')
    return hit


def rate(r):
    forms = r['forms']
    require(len(forms) == len({t['form'] for t in forms}) == r['size'], 'Distinct forms')
    require(8 <= len(forms) < 16 and median_low([len(t['form']) for t in forms]) == 4,
            'Matched length and count')
    require(all(t['form'] != 'אור' and t['occurrences'] >= 1 for t in forms), 'Eligibility')
    hits = sum(map(check, forms))
    require(hits == r['hits'], 'Hit count')
    return Fraction(hits, len(forms))


def main():
    data = (ROOT / 'light-v2-result.json').read_bytes()
    require(sha256(data).hexdigest() ==
            '1e89d55de9276a904e1668ad4a647d464a61f5e6ed0ff4843a1ad1c2a256e29e', 'Report hash')
    result = json.loads(data)
    start = json.loads((ROOT / 'start.json').read_bytes())
    require(result['registration'] == start['forecast_sha256'], 'Forecast hash')
    require(len(result['sha256']) == 38 and result['comparison_verses'] == 19153, 'Coverage')
    a, b = result['P1'], result['P2']
    require([a['verse'], a['position'], a['form']] == ['Gen.1.3', 4, 'אור'], 'Anchor')
    require(not check(a) and a['value'] == 207, 'P1')
    q = rate(b)
    locations = [tuple(t) for f in b['forms'] for t in f['locations']]
    require(all(f['occurrences'] == len(f['locations']) for f in b['forms']), 'Occurrences')
    require(len(locations) == len(set(locations)) == 54, 'Positions')
    peers = b['matched_nouns']
    require(len(peers) == len({v['lemma'] for v in peers}) == b['controls'] == 73, 'Peers')
    require(all(v['lemma'] != 216 for v in peers), 'Target exclusion')
    rates = [rate(r) for r in peers]
    higher, ties = sum(x > q for x in rates), sum(x == q for x in rates)
    mean = sum(rates) / len(peers)
    tail = Fraction(sum(x >= q for x in rates + [q]), len(peers) + 1)
    require([higher, ties] == [b['higher'], b['ties']], 'Rank')
    require([str(x) for x in (q, mean, tail)] ==
            [b['rate'], b['control_mean'], b['rank_tail']], 'Exact output')
    require(q == 0 and b['status'] == 'fail' and result['joint_pass'] is False, 'Decision')
    print('Report verified. Both predictions failed.')
    print('P2', b['hits'], 'of', b['size'], 'forms.', len(locations), 'occurrences.')
    print('Numbers of controls by hit count', dict(sorted(Counter(r['hits'] for r in peers).items())))
    print('Mean', mean, 'Higher', higher, 'Ties', ties, 'Inclusive upper rank', tail)


if __name__ == '__main__':
    main()
