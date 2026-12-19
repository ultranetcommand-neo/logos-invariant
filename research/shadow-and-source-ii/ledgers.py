"""Recompute the CSV ledgers for The Shadow and the Source II. Python 3.10+."""
import argparse
import csv
import gzip
from collections import Counter, defaultdict
from hashlib import sha256
from io import StringIO
from math import isqrt
from pathlib import Path
import unicodedata

ROOT = Path(__file__).resolve().parent
WORDS = ROOT / 'data/words.csv.gz'
CASES = ROOT / 'data/cases.csv.gz'
WORD_HEADER = 'bcv book position counted omitted pos verb'.split()
CASE_HEADER = ('opening k v w p10 p0 v10 v0 a10 a0 anchors verbs frequencies '
               'share_any share_rare share_taste john triangles').split()
TASTE = 'γεύομαι'
# Match the labels in the archived numerical extract. The case search uses names.
INITIAL = (TASTE, 'κατάγω', 'ἐνδυναμόω', 'κατέρχομαι')
WEIGHTS = dict(zip('αβγδεϛζηθικλμνξοπϟρστυφχψωϡ',
                   [*range(1, 10), *range(10, 100, 10), *range(100, 1000, 100)]))
WEIGHTS['ς'] = 200


def require(ok, message):
    if not ok:
        raise ValueError(message)


def encode(header, rows):
    out = StringIO()
    writer = csv.writer(out, lineterminator='\n')
    writer.writerow(header)
    writer.writerows(rows)
    return out.getvalue().encode('utf8')


def source_rows(folder):
    with (ROOT/'source_hashes.csv').open(encoding='utf8') as manifest:
        books = list(csv.DictReader(manifest))
    require(len(books) == 27, 'Expected 27 book files')
    for book in books:
        name = book['file']
        raw = (folder/name).read_bytes()
        require(sha256(raw).hexdigest() == book['sha256'], 'Wrong source file ' + name)
        positions = Counter()
        for line in raw.decode('utf8').splitlines():
            key, pos, _, _, token, _, lemma = line.split()
            positions[key] += 1
            norm = unicodedata.normalize('NFD', token).lower()
            n = sum(WEIGHTS[c] for c in norm if c.isalpha())
            yield (key, name.split('-')[1], positions[key], n + 10*norm.count('\u0345'),
                   n, pos, lemma if pos == 'V-' else '')


def read_words(data):
    """Check every reference, score and verb identifier against the compact input."""
    names = {s: i for i, s in enumerate(INITIAL, 1)}
    rows = csv.reader(StringIO(data.decode('utf8')))
    require(next(rows) == WORD_HEADER, 'Wrong word columns')
    verses = {}
    with gzip.open(ROOT/'scores_verbs.txt.gz', 'rt', encoding='utf8') as packed:
        for line in packed:
            key, book, *tokens = line.split()
            require(key not in verses and tokens, 'Invalid verse in compact input')
            verses[key] = []
            for i, token in enumerate(tokens, 1):
                k, label, j, a, b, pos, verb = next(rows)
                require((k, label, j) == (key, book, str(i)), 'Word order mismatch ' + key)
                require((pos == 'V-') == bool(verb), 'Verb tag mismatch ' + key)
                code = names.setdefault(verb, len(names)+1) if verb else 0
                u, v, ident, form = token.split(',')
                require((a, b, str(code)) == (u, v, ident) and bool(form) == (verb == TASTE),
                        f'Score or verb mismatch at {key} word {i}')
                verses[key].append((int(a), int(b), verb))
    require(next(rows, None) is None, 'Extra word rows')
    require(len(verses) == 7927 and sum(map(len, verses.values())) == 137554,
            'Wrong number of verses or words')
    return verses


def triangular(n):
    return isqrt(8*n + 1)**2 == 8*n + 1


def case_rows(verses):
    """For each ordered twin pair, test every eligible opening in V's chapter."""
    full = defaultdict(list)
    starts = defaultdict(list)
    first = {}
    counts = Counter()
    for key, words in sorted(verses.items()):
        a = b = 0
        for i, (x, y, verb) in enumerate(words, 1):
            a += x
            b += y
            if verb:
                counts[verb] += 1
            if i < len(words):
                starts[key[:4]].append((key, i, a, b))
                first.setdefault((key[:4], a, b), key)
        full[a, b].append(key)
    require(counts[TASTE] == 15, 'Unexpected number of occurrences of taste')
    for (x, y), pair in sorted(full.items()):
        if len(pair) != 2:
            continue
        for v, w in (pair, pair[::-1]):
            other = {verb for _, _, verb in verses[w] if verb}
            for p, k, a, b in starts[v[:4]]:
                if p >= v:
                    break
                anchors = full.get((x-a, y-b))
                if not anchors or first.get((w[:4], a, b), w) < w:
                    continue
                common = sorted(other.intersection(word[2] for word in verses[p][:k]))
                freq = [counts[s] for s in common]
                yield (p, k, v, w, a, b, x, y, x-a, y-b, ' '.join(anchors),
                       ' '.join(common), ' '.join(map(str, freq)),
                       int(bool(common)), int(any(n <= 15 for n in freq)), int(TASTE in common),
                       int('040101' in anchors), int(triangular(a) and triangular(x)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, help='Folder with the 27 pinned MorphGNT books')
    parser.add_argument('--build', action='store_true', help='Regenerate both ledgers from --source')
    args = parser.parse_args()
    if args.build and not args.source:
        parser.error('--build requires --source')
    if args.source:
        raw = encode(WORD_HEADER, source_rows(args.source))
        if not args.build:
            require(raw == gzip.decompress(WORDS.read_bytes()), 'Word ledger differs from books')
    else:
        raw = gzip.decompress(WORDS.read_bytes())
    verses = read_words(raw)
    rows = list(case_rows(verses))
    totals = [len(rows)] + [sum(row[i] for row in rows) for i in range(-5, 0)]
    require(totals == [40219, 3627, 5, 1, 7, 6], f'Unexpected counts {totals}')
    cases = encode(CASE_HEADER, rows)
    if args.build:
        WORDS.parent.mkdir(parents=True, exist_ok=True)
        for path, content in ((WORDS, raw), (CASES, cases)):
            path.write_bytes(gzip.compress(content, compresslevel=9, mtime=0))
    else:
        require(cases == gzip.decompress(CASES.read_bytes()), 'Case ledger differs from recomputation')
    print('PASS 137554 words, 7927 verses. Cases, any, rare, taste, John, triangles:', *totals)


if __name__ == '__main__':
    main()
