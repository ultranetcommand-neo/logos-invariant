"""Check whether an opening is matched against its own parent verse.

Run beside scores_verbs.txt.gz, or pass the directory containing it.
Only Python 3.10+ standard library modules are needed.
"""
from collections import Counter, defaultdict
import gzip
from itertools import accumulate
from pathlib import Path
import sys


def count(folder):
    by_score, by_chapter = defaultdict(list), defaultdict(list)
    openings, tags, history = {}, {}, {}
    freq = Counter()
    with gzip.open(folder / "scores_verbs.txt.gz", "rt", encoding="utf8") as f:
        for line in f:
            key, book, *words = line.split()
            x, y, verbs, _ = zip(*(w.split(",") for w in words))
            tags[key] = list(map(int, verbs))
            freq.update(tags[key])
            scores = list(zip(accumulate(map(int, x)), accumulate(map(int, y))))
            by_score[scores.pop()].append(key)
            openings[key] = scores
            by_chapter[key[:4]].append(key)
    rare = {v for v in freq if v and freq[v] <= 15}
    for chapter in by_chapter.values():
        seen = set()
        for key in sorted(chapter):
            history[key] = seen.copy()
            seen.update(openings[key])

    counts = defaultdict(Counter)
    for (x, y), pair in by_score.items():
        if len(pair) != 2:
            continue
        for v, w in (pair, pair[::-1]):
            for p in by_chapter[v[:4]]:
                if p >= v:
                    continue
                for j, (a, b) in enumerate(openings[p], 1):
                    if (x-a, y-b) not in by_score or (a, b) in history[w]:
                        continue
                    prefix = set(tags[p][:j]) - {0}
                    for label, verse in (("selected V", v),
                                         ("self W" if p == w else "distinct W", w)):
                        shared = prefix.intersection(tags[verse])
                        counts[label].update(cases=1, any_verb=bool(shared),
                                             rare=bool(shared & rare), taste=1 in shared)
    return counts


if __name__ == "__main__":
    data = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
    observed = count(data)
    expected = {"selected V": (40219, 5255, 66, 0),
                "self W": (13, 13, 0, 0),
                "distinct W": (40206, 3614, 5, 1)}
    print("Comparison | cases | shared verb | rare | taste")
    for label, target in expected.items():
        values = tuple(observed[label][k] for k in ("cases", "any_verb", "rare", "taste"))
        print(label, *values, sep=" | ")
        if values != target:
            raise ValueError(f"Unexpected counts for {label}")
