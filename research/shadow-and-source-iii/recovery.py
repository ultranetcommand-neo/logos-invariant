"""Recovery on the counted, within-book observation fiber. Python 3.11+."""
import csv
import gzip
import hashlib
import io
import json
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import isqrt, log2, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
HASHES = {
    'textual/scores.csv.gz': '2baa2b7a4c3b73e87e2ca49beadd6907a3ab0b90cc043c9c42f85142703e0cb9',
    'datasets/markers.txt': '2658edc7ba4cfab15a81f731d5b4c48019748dbd7ccd12d3c5b9e6a87aa1202c',
    'results/chains_counted.csv': 'f683f97c6da4296ac4b59866ac039cda26a041ce927f7cee815615d8be873380',
}


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def files():
    for name, sha in HASHES.items():
        check(hashlib.sha256((ROOT/name).read_bytes()).hexdigest() == sha, name)
    scores, labels = {}, {}
    with gzip.open(ROOT/'textual/scores.csv.gz', 'rt', encoding='utf8') as src:
        for row in csv.DictReader(src):
            key = row['bcv']
            scores[key] = list(map(int, row['counted'].split()))
            labels[key] = f"{row['book']} {int(key[2:4])}:{int(key[4:])}"
    ref = {v:k for k, v in labels.items()}
    markers = {}
    for line in (ROOT/'datasets/markers.txt').read_text(encoding='utf8').splitlines():
        k, *terms = line.split()
        markers[k] = set(terms)
    with (ROOT/'results/chains_counted.csv').open(encoding='utf8') as src:
        records = list(csv.DictReader(src))
    chains = []
    for r in records:
        s, x, e = (ref[r[k]] for k in ('opening', 'added_verse', 'ending'))
        n = int(r['words'])
        p = sum(scores[s][:n])
        check(0 < n < len(scores[s]) and s[:4] == e[:4] and s < e and x not in (s, e), 'chain bounds')
        check(p == int(r['start_value']) and p+sum(scores[x]) == sum(scores[e]), 'chain sum')
        chains.append((s, p, x, e))
    check(len(set(chains)) == len(chains) == 57, 'catalog')
    return scores, labels, markers, chains


def compute():
    scores, labels, markers, chains = files()
    names = {k[:2]:v.split()[0] for k, v in labels.items()}
    books = {n:sorted(k for k in scores if k[:2] == n) for n in names}
    check(len(books) == 27 and len(scores) == 7927, 'corpus')
    creation = {k for k, m in markers.items() if m&set('κτίζω κτίσις κτίσμα κτίστης'.split()) or {'λόγος', 'ἀρχή'} <= m}
    cohesion = {k for k, m in markers.items() if m&set('συνίστημι συνέχω συνδέω σύνδεσμος συμβιβάζω συναρμολογέω'.split())}
    corner = {k for k, m in markers.items() if 'ἀκρογωνιαῖος' in m or {'λίθος', 'γωνία'} <= m}
    tri = {k:isqrt(8*(2701+sum(w))+1)//2 for k, w in scores.items()
         if isqrt(8*(2701+sum(w))+1)**2 == 8*(2701+sum(w))+1}
    repeat = {k for k, w in scores.items() if sum(w) in range(1111, 10000, 1111)}
    intervals = [{k for k in books[s[:2]] if s < k < e} for s, _, _, e in chains]
    union = set.union(*intervals)
    check(len(union) == 412, 'union size')
    # One independent offset per book. All three marker types share that offset.
    factors = {}
    for g, ids in books.items():
        pos = [[j for j, k in enumerate(ids) if k in group] for group in (creation, cohesion, corner)]
        choices = {}
        for d in range(len(ids)):
            moved = [{ids[(j+d)%len(ids)] for j in group} for group in pos]
            c, h, p = moved
            if g == '21':
                left, right = sorted(p)
                if left[:4] != right[:4] or int(right[-2:]) != int(left[-2:])+1: continue
            flags = (bool(c&tri.keys()), bool(h&repeat), bool(p&union))
            choices[d] = (flags, c, p)
        factors[g] = choices
    # Compare offset sets directly, book by book. Equality of sizes alone would
    # not establish equality of arbitrary populations.
    F = {}; equiv_fail = []; score_poly = Counter({0:1})
    for g, choices in factors.items():
        observed = choices[0][0]
        F[g] = {d for d, (flags, c, p) in choices.items() if flags == observed}
        check(F[g] == {d for d, (flags, c, p) in choices.items() if sum(flags) == sum(observed)}, 'fiber equality')
        flags = {r[0] for r in choices.values()}
        if len(flags) > len({sum(v) for v in flags}): equiv_fail.append(names[g])
        hist = Counter(sum(v[0]) for v in choices.values())
        nxt = Counter()
        for k, a in score_poly.items():
            for j, b in hist.items(): nxt[k+j] += a*b
        score_poly = nxt
    total = prod(map(len, factors.values()))
    N = prod(map(len, F.values()))
    check(sum(score_poly.values()) == total, 'score distribution')
    candidates = {}
    for i, (s, p, x, e) in enumerate(chains):
        g, t = x[:2], s[:2]
        left = {d for d in F[g] if x in factors[g][d][1]}
        right = {d for d in F[t] if factors[t][d][2]&intervals[i]}
        if not left or not right or (g == t and not left&right): continue
        check(t == '21' and g != t and g not in candidates, 'candidate structure')
        candidates[g] = (i, left, right)
    order = ['04', '01', '03', '15']
    check(set(candidates) == set(order), 'four possible chains')
    ix, jon, pet = candidates['04']
    check(chains[ix] == ('210203', 2701, '040101', '210222'), 'target')
    # Independently evaluate the two existential index measurements, then
    # replace them with structural predicates using no numerical indices.
    john112 = {d for d in F['04'] if any(tri.get(v) == 112 for v in factors['04'][d][1])}
    peter73 = {d for d in F['21'] if any(p == 2701 and factors['21'][d][2]&intervals[i]
                                      for i, (_, p, _, _) in enumerate(chains))}
    added = {x for s, p, x, e in chains}
    reused = {d for d in F['04'] if factors['04'][d][1]&tri.keys()&added}
    multiple = {d for d in F['21'] if len({s for i, (s, _, _, _) in enumerate(chains)
                                          if factors['21'][d][2]&intervals[i]}) >= 2}
    check(john112 == jon == reused and peter73 == pet == multiple, 'binary refinements')
    check(len(jon) == 1 and len(pet) == 19, 'target offsets')
    # Show the full truth table for possible per-book behaviors. Every class
    # can be independently selected, with its integer number of offsets.
    def group(g):
        if g == '21':
            return Counter(tuple(int(d in candidates[k][2]) for k in order) for d in F[g])
        return Counter(int(d in candidates[g][1]) for d in F[g])
    stats = [group(g) for g in order+['21']]
    check(list(map(len, stats)) == [2, 2, 2, 2, 3], 'local class counts')
    check(set(stats[-1]) == {(0, 1, 0, 0), (1, 1, 0, 0), (1, 1, 1, 1)}, 'Peter masks')
    scale = prod(len(F[g]) for g in F if g not in order+['21'])
    distribution = Counter(); refined = Counter(); queries = Counter()
    for entries in product(*(h.items() for h in stats)):
        values = [k for k, n in entries]
        n = prod(n for k, n in entries)*scale
        j, m, l, t, P = values
        truth = tuple(b*p for b, p in zip(values[:4], P))
        signature = ''.join(map(str, truth))
        distribution[signature] += n
        if j and P[0]: refined[signature] += n
        # One adaptive Peter test, one Matthew test, then at most three more.
        if P[2]: out = (j, m, l, t); cost = 5
        else: out = (j*P[0], m, 0, 0); cost = 4
        check(out == truth, 'adaptive decision tree')
        queries[cost] += n
    check(len(distribution) == 16 and sum(distribution.values()) == N, 'all 16 subsets')
    check(len(refined) == 8 and all(x[0] == '1' for x in refined), 'presence vs exclusivity')
    check(Q(sum(refined.values()), N) == Q(19, 147), 'conditional survival')
    check(1-Q(distribution['0000'], N) == Q(382715863, 2869752375), 'union')
    # Independent constructive certificate. Re-evaluate all 57 records from
    # the shifted marker locations, without referring to the reduced formulas.
    cert = io.StringIO()
    w = csv.writer(cert, lineterminator='\n')
    w.writerow(['Jn_Mt_Lk_1Ti', 'Jn_offset', 'Mt_offset', 'Lk_offset', '1Ti_offset', '1Pe_offset',
                'John_target_present', 'qualifying_added_verses', 'states_with_this_list'])
    for bits in product((0, 1), repeat=4):
        offsets = dict(zip(order, [pair[b] for b, pair in zip(bits, [(24, 0), (0, 215), (0, 550), (0, 90)])]))
        offsets['21'] = 13
        C = set(); P = set()
        for g in books:
            d = offsets.get(g, 0)
            check(d in F[g], 'offset left fiber')
            _, c, p = factors[g][d]
            C.update(c); P.update(p)
        matched = [i for i, (_, _, x, _) in enumerate(chains) if x in C and P&intervals[i]]
        check(set(matched) == {candidates[g][0] for g, b in zip(order, bits) if b}, 'certificate failed')
        sig = ''.join(map(str, bits))
        w.writerow([sig, *[offsets[g] for g in order+['21']], bits[0],
                    ' | '.join(labels[chains[i][2]] for i in matched) or 'none', distribution[sig]])
    job = {labels[next(iter(factors['04'][d][1]))]:tri[next(iter(factors['04'][d][1]))] for d in sorted(F['04'])}
    def size(k):
        return dict(count=k, residual_log2=round(log2(k), 9), observed_surprisal_bits=round(log2(total/k), 9))
    summary = dict(placements=size(total), K3=size(score_poly[3]), observed_27_and_81=size(N),
                 with_john_index=size(N//7), with_both=size(sum(refined.values())),
                 john_completions=job, global_exceptions=equiv_fail,
                 signature_order=[labels[chains[candidates[g][0]][2]] for g in order],
                 lists=dict(sorted(distribution.items())), refined_lists=dict(sorted(refined.items())),
                 target_only_given_both=str(Q(refined['1000'], sum(refined.values()))),
                 local_patterns={''.join(map(str, bits)):n for bits, n in stats[-1].items()},
                 initial_tree_depths=dict(queries),
                 local_weights=[[h[0], h[1]] for h in stats[:4]]+[[stats[-1][m] for m in sorted(stats[-1])]])
    return json.dumps(summary, indent=2, ensure_ascii=False, sort_keys=True)+'\n', cert.getvalue()


if __name__ == '__main__':
    res, wit = compute()
    for name, text in [('results.json', res), ('witnesses.csv', wit)]:
        check((HERE/name).read_text(encoding='utf8') == text, name+' differs')
    print('PASS. 27-score and 81-flag offset sets match for the observed vector.')
    print('PASS. All 16 chain lists constructed. Eight lists remain after both index checks.')
    print('PASS. Both index tests have equivalent local structural tests on this fiber.')
    print('PASS. All 48 local combinations verified against the adaptive decision tree.')
