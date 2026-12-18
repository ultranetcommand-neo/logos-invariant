"""Derive the sparse keyword table from hash-verified MorphGNT files."""
import csv
from collections import defaultdict
from pathlib import Path

KEYS = set("""κτίζω κτίσις κτίσμα κτίστης λόγος ἀρχή συνίστημι συνέχω συνδέω
σύνδεσμος συμβιβάζω συναρμολογέω λίθος ἀκρογωνιαῖος γωνία οἰκοδομέω οἰκοδομή θεμέλιος""".split())


def markers(folder):
    records = defaultdict(set)
    with Path('textual/source_hashes.csv').open(encoding='utf8') as f:
        for row in csv.DictReader(f):
            for line in (folder / row['file']).read_text(encoding='utf8').splitlines():
                key, *_, lemma = line.split()
                if lemma in KEYS:
                    records[key].add(lemma)
    return ''.join(k + ' ' + ' '.join(sorted(v)) + '\n' for k, v in sorted(records.items()))


def load():
    result = defaultdict(set)
    for line in Path('datasets/markers.txt').read_text(encoding='utf8').splitlines():
        key, *words = line.split()
        result[key].update(words)
    return result
