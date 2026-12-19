"""Reproduce a retrospective score comparison from the logos-invariant checkout.

SPDX-License-Identifier: Apache-2.0
Run: python Greek_Gap_Check.py [path/to/scores.csv.gz]
Uses Python 3.10+ standard library. No network. Prints CSV to stdout and
summary statistics to stderr. Counts verse anchors individually, even at tied
scores. This is a sensitivity analysis with post hoc design, not a prediction.

Data: M. S. Gibson, Inside the Logos Invariant T112 (2026),
https://doi.org/10.5281/zenodo.25332606 and
https://github.com/ultranetcommand-neo/logos-invariant/tree/e822ca9e3d6dac2b4ba4916d07b5dd389d2ad92e/textual
The project's numeric tables are CC BY 4.0. This program derives new comparisons
from the two printed-word score columns, not a new transcription of the texts.
"""

import csv
import gzip
import hashlib
import io
from collections import defaultdict
from itertools import accumulate
from math import isqrt
from pathlib import Path
import sys


def triangular(n):
    r = isqrt(8 * n + 1)
    return (r - 1) // 2 if r * r == 8 * n + 1 else None


def load(path):
    data = gzip.decompress(path.read_bytes())
    if (
        hashlib.sha256(data).hexdigest()
        != "4e819995725ee2399a38a72e5bc922f1eb632f3b2e0da5ba904cc65d1b6b7add"
    ):
        raise ValueError("Unexpected score snapshot")
    refs, prefixes, anchors, chapters = {}, {}, defaultdict(list), defaultdict(list)
    for row in csv.DictReader(io.StringIO(data.decode("utf8"))):
        key = row["bcv"]
        refs[key] = f'{row["book"]} {int(key[2:4])}:{int(key[4:])}'
        chapters[key[:4]].append(key)
        series = [
            list(accumulate(map(int, row[col].split()))) for col in ("counted", "omitted")
        ]
        prefixes[key] = list(zip(*series, strict=True))
        anchors[prefixes[key][-1]].append(key)
    return refs, prefixes, anchors, chapters


def scan(path):
    refs, prefixes, anchors, chapters = load(path)
    john = "040101"
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(
        [
            "anchor",
            "opening_verse",
            "words",
            "later_verse",
            "opening_counted",
            "opening_omitted",
            "whole_counted",
            "whole_omitted",
            "both_triangular_counted",
            "both_triangular_omitted",
        ]
    )
    counts = defaultdict(int)
    distinct = defaultdict(set)
    candidates = []
    for seq in chapters.values():
        seq = sorted(seq)
        for i, source in enumerate(seq):
            for k, (p, q) in enumerate(prefixes[source][:-1], 1):
                for dest in seq[i + 1 :]:
                    a, b = prefixes[dest][-1]
                    hits = anchors.get((a - p, b - q))
                    if not hits:
                        continue
                    t = bool(triangular(p) and triangular(a))
                    u = bool(triangular(q) and triangular(b))
                    for label, ok in [
                        ("both sums agree", True),
                        ("triangular counted", t),
                        ("triangular omitted", u),
                        ("triangular both", t and u),
                    ]:
                        if ok:
                            counts[label] += len(hits)
                            distinct[label].update(hits)
                            counts["John " + label] += int(john in hits)
                    for hit in hits:
                        if hit == john or t or u:
                            out.writerow(
                                [
                                    refs[hit],
                                    refs[source],
                                    k,
                                    refs[dest],
                                    p,
                                    q,
                                    a,
                                    b,
                                    int(t),
                                    int(u),
                                ]
                            )
                        if hit == john and t:
                            candidates.append((refs[source], k, refs[dest], p, q, a, b))
    print("Anchors:", len(refs), "chapters:", len(chapters), file=sys.stderr)
    for label in distinct:
        print(
            label,
            "triples",
            counts[label],
            "distinct anchors",
            len(distinct[label]),
            "John 1:1 triples",
            counts["John " + label],
            file=sys.stderr,
        )
    print("John 1:1 counted-triangle matches:", candidates, file=sys.stderr)
    return candidates


def hebrew_comparison():
    alphabet = "אבגדהוזחטיכלמנסעפצקרשת"
    values = dict(
        zip(alphabet, [*range(1, 10), *range(10, 100, 10), 100, 200, 300, 400], strict=True)
    )
    text = "בראשית ברא אלהים את השמים ואת הארץ".translate(str.maketrans("ךםןףץ", "כמנפצ"))
    return sum(values[c] for c in text if c != " ")


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    scores = here / "textual" / "scores.csv.gz"
    if not scores.exists():
        scores = here.parent / "scores.csv.gz"
    matches = scan(Path(sys.argv[1]) if len(sys.argv) > 1 else scores)
    comparison = hebrew_comparison()
    print("Hebrew Genesis 1:1 scored after search:", comparison, file=sys.stderr)
    print(
        "Matches with that opening score:",
        [m for m in matches if m[3] == m[4] == comparison],
        file=sys.stderr,
    )
