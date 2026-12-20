"""Reconstruct chain catalogs and the projected placement model from repository inputs."""
import csv
import gzip
import hashlib
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import accumulate
from math import isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HASHES = {
    "textual/scores.csv.gz": "2baa2b7a4c3b73e87e2ca49beadd6907a3ab0b90cc043c9c42f85142703e0cb9",
    "datasets/markers.txt": "2658edc7ba4cfab15a81f731d5b4c48019748dbd7ccd12d3c5b9e6a87aa1202c",
}
for name, expected in HASHES.items():
    if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != expected:
        raise ValueError(f"Input differs from fc81c89: {name}")

with gzip.open(ROOT / "textual/scores.csv.gz", "rt", encoding="utf8") as f:
    rows = {row["bcv"]: row for row in csv.DictReader(f)}
lemmas = defaultdict(set)
for line in (ROOT / "datasets/markers.txt").read_text(encoding="utf8").splitlines():
    key, *parts = line.split()
    lemmas[key].update(parts)
books, chapters = defaultdict(list), defaultdict(list)
for v in sorted(rows):
    books[rows[v]["book"]].append(v)
    chapters[v[:4]].append(v)


def label(v):
    return f"{rows[v]['book']} {int(v[2:4])}:{int(v[4:])}"


def triangle(x):
    k = isqrt(1 + 8 * x)
    return (k - 1) // 2 if k * k == 1 + 8 * x else 0


def genesis_score():
    letters = "אבגדהוזחטיכלמנסעפצקרשת"
    value = {c: (j % 9 + 1) * 10**(j // 9) for j, c in enumerate(letters)}
    verse = "בראשית ברא אלהים את השמים ואת הארץ"
    normalized = verse.replace(" ", "").translate(str.maketrans("ךםןףץ", "כמנפצ"))
    return sum(value[c] for c in normalized)


G = genesis_score()
creation, cohesion, corner = set(), set(), set()
for v, forms in lemmas.items():
    if forms & {"κτίζω", "κτίσις", "κτίσμα", "κτίστης"} or {"λόγος", "ἀρχή"} <= forms:
        creation.add(v)
    if forms & {"συνίστημι", "συνέχω", "συνδέω", "σύνδεσμος", "συμβιβάζω", "συναρμολογέω"}:
        cohesion.add(v)
    if "ἀκρογωνιαῖος" in forms or {"λίθος", "γωνία"} <= forms:
        corner.add(v)


def build_chains(prefixes, sums):
    # Traverse each chapter backwards. Index only later triangular verses.
    anchors = defaultdict(set)
    for v, score in sums.items():
        anchors[score].add(v)
    chains = []
    for chapter in chapters.values():
        later = []
        for a in reversed(chapter):
            for p in prefixes[a]:
                m = triangle(p)
                if m < 5 or m % 2 == 0:
                    continue
                for b in later:
                    if sums[b] > p:
                        for x in sorted(anchors.get(sums[b] - p, set()) - {a, b}):
                            chains.append((a, p, x, b))
            if triangle(sums[a]):
                later.append(a)
    return chains


def span_sites(chains):
    return {v for a, _, _, b in chains for v in chapters[a[:4]] if a < v < b}


def rotation_model(groups, tracks):
    # Compute exactly which offsets match by subtracting marker positions
    # from target positions. Each track scores at most once per unit.
    model = {}
    for name, ids in groups.items():
        loc = {v: j for j, v in enumerate(ids)}
        n = len(ids)
        allowed = set(range(n))
        if "210206" in loc:
            pos = loc["210206"]
            if ids[pos + 1] != "210207":
                raise ValueError("Unexpected verse order")
            allowed = {(j - pos) % n for j in range(n - 1)
                       if ids[j][:4] == ids[j + 1][:4]}
        good = []
        for markers, sites in tracks:
            offsets = {(loc[t] - loc[m]) % n for m in markers & loc.keys()
                       for t in sites & loc.keys()}
            good.append(offsets & allowed)
        observed = sum(0 in offsets for offsets in good)
        hist = Counter(sum(d in offsets for offsets in good) for d in allowed)
        model[name] = (observed, hist)
    return model


def distribution(model, fixed=()):
    # Integer polynomial multiplication counts every allowable joint placement.
    # Fixed books contribute their observed scores deterministically.
    mass = Counter({0: 1})
    observed = 0
    for name, (score, hist) in model.items():
        observed += score
        weights = {score: 1} if name in fixed else hist
        nxt = Counter()
        for i, a in mass.items():
            for j, b in weights.items():
                nxt[i + j] += a * b
        mass = nxt
    return observed, {k: Fraction(count, sum(mass.values())) for k, count in mass.items()}
