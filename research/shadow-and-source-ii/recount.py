"""Recount verb overlaps from named word tags. Run ledgers.py to rebuild case selection."""
import csv
import gzip
from collections import Counter, defaultdict
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"


def rows(name):
    with gzip.open(DATA / name, "rt", encoding="utf-8", newline="") as stream:
        yield from csv.DictReader(stream)


def main():
    words = defaultdict(list)
    scores = defaultdict(lambda: [0, 0])
    freq = Counter()
    for row in rows("words.csv.gz"):
        key, lemma = row["bcv"], row["verb"]
        if int(row["position"]) != len(words[key]) + 1 or bool(lemma) != (row["pos"] == "V-"):
            raise ValueError(f"Bad position or verb tag at {key}")
        words[key].append(lemma)
        scores[key][0] += int(row["counted"])
        scores[key][1] += int(row["omitted"])
        if lemma:
            freq[lemma] += 1

    sizes = Counter(map(tuple, scores.values()))
    n = sum(map(len, words.values()))
    census = (n, sum(freq.values()), len(freq), len(words), len({k[:4] for k in words}),
              len(sizes), sum(m == 2 for m in sizes.values()), n - len(words))
    print("Words, verb tokens, verb lemmas, verses, chapters, score pairs, twins, prefixes")
    print(*census)
    if census != (137554, 28056, 1853, 7927, 260, 7172, 616, 129627):
        raise ValueError("Unexpected word census")

    seen = set()
    total, distinct = Counter(), Counter()
    for row in rows("cases.csv.gz"):
        p, k, v, w = row["opening"], int(row["k"]), row["v"], row["w"]
        case = (p, k, v, w)
        if case in seen or not 0 < k < len(words[p]) or w not in words or v not in words:
            raise ValueError(f"Invalid case {case}")
        seen.add(case)
        shared = set(words[p][:k]).intersection(words[w]) - {""}
        flags = dict(share_any=bool(shared), share_rare=any(freq[t] <= 15 for t in shared),
                     share_taste="γεύομαι" in shared)
        if any(int(row[name]) != value for name, value in flags.items()):
            raise ValueError(f"Incorrect overlap flag at {case}")
        total.update(cases=1, **flags)
        if p != w:
            distinct.update(cases=1, **flags)

    print("Cases, any verb, rare verb, taste")
    for counts, label in ((total, "all rows"), (distinct, "opening verse differs from W")):
        print(*(counts[k] for k in ("cases", "share_any", "share_rare", "share_taste")), label)
    if len(seen) != 40219 or total["cases"] - distinct["cases"] != 13:
        raise ValueError("Unexpected total or self-match count")


if __name__ == "__main__":
    main()
