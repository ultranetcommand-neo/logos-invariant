"""Logos Predictor v2, LIGHT. Python 3.11+, standard library only.
Checking the registration never opens the source repository.
"""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
import json
from math import isqrt
from pathlib import Path
import re
import subprocess
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent
LOCKED = ('engine.py', 'inputs.json', 'protocol.md', 'test_engine.py')
ANCHOR = 'Gen.1.3'
LEMMA = 216
SPELLING = 'אור'
LETTERS = dict(zip('אבגדהוזחטיכלמנסעפצקרשת',
                   [*range(1, 10), *range(10, 100, 10), 100, 200, 300, 400]))
FINALS = str.maketrans('ךםןףץ', 'כמנפצ')


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def digest(raw):
    return sha256(raw).hexdigest()


def check_lock(expected):
    data = (ROOT / 'forecast.json').read_bytes()
    require(digest(data) == expected, 'Wrong external registration digest')
    plan = json.loads(data)
    require(set(plan['sha256']) == set(LOCKED), 'Incomplete lock')
    for name, value in plan['sha256'].items():
        require(digest((ROOT / name).read_bytes()) == value, 'Changed file ' + name)
    return plan


def normalize(text):
    return ''.join(x for x in text.translate(FINALS) if x in LETTERS)


def measure(form):
    value = sum(LETTERS[x] for x in form)
    root = isqrt(8 * value + 1)
    index = (root - 1) // 2 if root * root == 8 * value + 1 else None
    hit = index is not None and index >= 5 and index % 2 == 1
    return dict(form=form, value=value, triangular_index=index, hit=hit)


def noun(word):
    """One numeric lemma, Hebrew common noun with optional bound parts."""
    ids = re.findall(r'[0-9]+', word.get('lemma', ''))
    morph = word.get('morph', '')
    if len(ids) != 1 or not morph.startswith('H'):
        return None
    parts = morph[1:].split('/')
    if sum(p.startswith('Nc') for p in parts) != 1:
        return None
    if not all(p.startswith(('Nc', 'C', 'R', 'T', 'S')) for p in parts):
        return None
    return int(ids[0]), len(parts) > 1


def verses(raw):
    for v in ET.fromstring(raw).iterfind('.//{*}verse'):
        yield v.attrib['osisID'], v.findall('./{*}w')


def find_anchor(raw, lemma=LEMMA, spelling=SPELLING):
    records = [ws for key, ws in verses(raw) if key == ANCHOR]
    require(len(records) == 1, 'Expected one anchor verse')
    for pos, w in enumerate(records[0], 1):
        tag = noun(w)
        if tag and tag[0] == lemma:
            form = normalize(''.join(w.itertext()))
            require(form == spelling and not tag[1], 'Anchor mismatch')
            return dict(verse=ANCHOR, position=pos, **measure(form))
    raise ValueError('Anchor noun absent')


def collect(books, excluded=SPELLING):
    families = defaultdict(Counter)
    witnesses = defaultdict(list)
    seen, counts = set(), Counter()
    for book, raw in books:
        before = len(seen)
        for ref, words in verses(raw):
            require(ref not in seen and ref.split('.')[0] == book, 'Verse mismatch ' + ref)
            seen.add(ref)
            for pos, w in enumerate(words, 1):
                tag = noun(w)
                if tag is None:
                    counts['outside_noun_rule'] += 1
                    continue
                lemma, attached = tag
                form = normalize(''.join(w.itertext()))
                if not attached or not form or form == excluded:
                    counts['unsegmented_empty_or_anchor'] += 1
                    continue
                counts['eligible_tokens'] += 1
                families[lemma][form] += 1
                if lemma == LEMMA:
                    witnesses[form].append([ref, pos])
        require(len(seen) > before, 'Empty book ' + book)
    return families, witnesses, len(seen), dict(counts)


def stratum(forms):
    lengths = sorted(map(len, forms))
    return lengths[(len(lengths) - 1) // 2], len(lengths).bit_length() - 1


def decision(hits, size, peers):
    """Each peer contributes a single exact rate. Ties count against LIGHT."""
    require(0 <= hits <= size and size > 0, 'Bad counts')
    rate = Fraction(hits, size)
    m = len(peers)
    mean = sum(peers, Fraction()) / m if m else None
    g = sum(v > rate for v in peers)
    ties = sum(v == rate for v in peers)
    tail = Fraction(1 + g + ties, 1 + m)
    ok = m >= 19 and hits >= 2 and rate >= 2 * mean and tail <= Fraction(1, 20)
    return dict(status='insufficient_controls' if m < 19 else 'pass' if ok else 'fail',
                hits=hits, size=size, rate=str(rate), controls=m, higher=g, ties=ties,
                control_mean=str(mean) if m else None, rank_tail=str(tail) if m else None)


def compare(families, witnesses):
    target = families.get(LEMMA)
    if not target:
        return dict(status='target_absent', hits=0, size=0, forms=[], controls=0, matched_nouns=[])
    matched = stratum(target)
    forms = [dict(**measure(f), occurrences=target[f], locations=witnesses[f])
             for f in sorted(target)]
    controls, rates = [], []
    for lemma, bag in sorted(families.items()):
        if lemma == LEMMA or stratum(bag) != matched:
            continue
        details = [dict(**measure(f), occurrences=bag[f]) for f in sorted(bag)]
        hits = sum(t['hit'] for t in details)
        rates.append(Fraction(hits, len(bag)))
        controls.append(dict(lemma=lemma, size=len(bag), hits=hits, forms=details))
    d = decision(sum(f['hit'] for f in forms), len(forms), rates)
    return dict(**d, stratum=matched, forms=forms, matched_nouns=controls)


def git(source, *args):
    return subprocess.check_output(['git', '--no-replace-objects', '-C', str(source), *args])


def load_books(source, manifest):
    rev, files = manifest['revision'], manifest['files']
    require(len(files) == 38 and 'wlc/Gen.xml' in files and
            not {'wlc/Ps.xml', 'wlc/VerseMap.xml'}.intersection(files), 'Manifest')
    books, hashes = {}, {}
    for path, pin in sorted(files.items()):
        spec = rev + ':' + path
        require(git(source, 'rev-parse', spec).decode().strip() == pin['blob'], path)
        raw = git(source, 'show', spec)
        hashes[path] = digest(raw)
        if path != 'wlc/Gen.xml':
            require(hashes[path] == pin['sha256'], 'Source mismatch ' + path)
        books[Path(path).stem] = raw
    return books, hashes


def evaluate(books):
    anchor = find_anchor(books['Gen'])
    subset = ((k, v) for k, v in books.items() if k != 'Gen')
    families, witnesses, n, counts = collect(subset)
    require(n == 19153, 'Unexpected comparison verse count')
    second = compare(families, witnesses)
    return dict(P1=anchor, P2=second, comparison_verses=n, tokens=counts,
                eligible_nouns=len(families),
                joint_pass=anchor['hit'] and second['status'] == 'pass')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('check', 'score'))
    parser.add_argument('lock_sha256')
    parser.add_argument('--source', type=Path)
    parser.add_argument('--output', type=Path)
    a = parser.parse_args()
    plan = check_lock(a.lock_sha256)
    if a.action == 'check':
        print('Registration verified. No corpus opened.')
        return
    require(a.source and a.output and not a.output.exists(), 'Need source and fresh output path')
    inputs = json.loads((ROOT / 'inputs.json').read_bytes())
    books, hashes = load_books(a.source, inputs)
    result = evaluate(books)
    report = dict(registration=a.lock_sha256, plan=plan, source=inputs['revision'],
                  sha256=hashes, **result)
    with a.output.open('x', encoding='utf8', newline='\n') as fp:
        json.dump(report, fp, indent=2, ensure_ascii=False, sort_keys=True)
        fp.write('\n')
    print('P1', result['P1']['hit'], 'P2', result['P2']['status'],
          'joint pass', result['joint_pass'])


if __name__ == '__main__':
    main()
