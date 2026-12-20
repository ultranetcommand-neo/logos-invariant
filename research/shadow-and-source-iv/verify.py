"""Reproduce the finite Greek morphology recovery study. Python 3.11+.
SPDX-License-Identifier: Apache-2.0
"""
import argparse
import csv
import hashlib
import io
import json
import math
import re
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
from typing import NamedTuple

HERE = Path(__file__).resolve().parent
AUDIT = HERE.parent / "translation-audit"
MANIFEST = HERE.parents[1] / "textual" / "source_hashes.csv"
EDITIONS = ("KJV", "NASB1995", "ESV", "NIV", "NLT")
SLOTS = ("person", "tense", "voice", "mood", "case", "number", "gender", "degree")
BOOKS = {1: "Matthew", 2: "Mark", 3: "Luke", 4: "John", 5: "Acts",
         12: "Colossians", 19: "Hebrews", 21: "1 Peter"}
CODE = {"taste": "V", "tasted": "D", "tasting": "G", "taste (n.)": "N", "—": "-"}
POS = {"V": "verb", "D": "verb", "G": "verb", "N": "noun", "-": "absent"}
SG = (SLOTS.index("number"), "S")


class Row(NamedTuple):
    reference: str
    tag: str
    labels: tuple[str, ...]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def greek_rows(source):
    with MANIFEST.open(encoding="utf8") as fp:
        files = list(csv.DictReader(fp))
    require(len(files) == len({f["file"] for f in files}) == 27, "Expected 27 books")
    matches = []
    for entry in files:
        data = (source / entry["file"]).read_bytes()
        require(hashlib.sha256(data).hexdigest() == entry["sha256"], entry["file"])
        for line in data.decode("utf8").splitlines():
            bcv, pos, tag, _, word, _, lemma = line.split()
            if lemma == "γεύομαι":
                require(pos == "V-", bcv)
                matches.append((bcv, tag, word))
    return matches


def load(source):
    """Join on published verse order, checking each independent verse key and form."""
    text = (AUDIT / "Taste_Translation_Comparison.md").read_text(encoding="utf8")
    table = [tuple(cell.strip() for cell in line.strip("|").split("|"))
             for line in text.splitlines() if line.startswith("| ")]
    require(table[0][:2] == ("Passage", "Greek form")
            and tuple(k.replace(" ", "") for k in table[0][2:]) == EDITIONS, "Edition order")
    renderings = [row for row in table if "](https://www.biblegateway.com/" in row[0]]
    with (AUDIT / "data/taste.csv").open(encoding="utf8") as fp:
        ledger = list(csv.DictReader(fp))
    with (HERE / "panel.tsv").open(encoding="utf8") as fp:
        panel = list(csv.reader(fp, delimiter="\t"))
    require(panel.pop(0) == ["reference", "bcv", "tag", *EDITIONS], "Panel columns")
    rows, greek = [], []
    for fields, entry, rendering in zip(panel, ledger, renderings, strict=True):
        ref, bcv, tag, *labels = fields
        name = f"{BOOKS[int(bcv[:2])]} {int(bcv[2:4])}:{int(bcv[4:])}"
        match = re.search(r"\[([^\]]+)\]", rendering[0])
        require(match and name == ref == entry["reference"] == match[1], ref)
        require(rendering[1] == entry["form"] and len(tag) == len(SLOTS), ref)
        require(labels == [CODE[v] for v in rendering[2:]], ref + " English labels")
        require([POS[v] for v in labels] == [entry[ed] for ed in EDITIONS], ref + " POS")
        rows.append(Row(ref, tag, tuple(labels)))
        greek.append((bcv, tag, rendering[1]))
    require(len(rows) == len({r.reference for r in rows}) == 15, "Occurrence count")
    require(len({tag for _, tag, _ in greek}) == len({form for _, _, form in greek})
            == len({(tag, form) for _, tag, form in greek}) == 9, "Forms and tags")
    if source is not None:
        require(greek == greek_rows(source), "MorphGNT occurrences differ")
    return rows


def group(rows, editions, question=None, bare=False):
    groups = defaultdict(list)
    for row in rows:
        key = tuple("V" if bare and row.labels[i] == "N" else row.labels[i] for i in editions)
        if question is not None:
            slot, value = question
            key += (row.tag[slot] == value,)
        groups[key].append(row)
    return list(groups.values())


def ambiguous(groups):
    return [g for g in groups if len({row.tag for row in g}) > 1]


def resolved(groups):
    return sum(map(len, groups)) - sum(map(len, ambiguous(groups)))


def entropy(groups, target=lambda tag: tag):
    total = sum(map(len, groups))
    return math.fsum(n * math.log2(len(g) / n) / total for g in groups
                     for n in Counter(target(row.tag) for row in g).values())


def withheld_lookup(rows, ids):
    """Keep the selected observation fixed and look up each verse in the other 14."""
    def key(row):
        return tuple(row.labels[i] for i in ids) + (row.tag[SG[0]] == SG[1],)

    groups = group(rows, ids, SG)
    lookups = []
    for i, test in enumerate(rows):
        peers = [r for j, r in enumerate(rows) if j != i and key(r) == key(test)]
        tags = {r.tag for r in peers}
        require(len(tags) <= 1, "Ambiguous training match")
        prediction = next(iter(tags), None)
        lookups.append({"reference": test.reference, "training_matches": len(peers),
                        "prediction": prediction, "observed": test.tag})
    correct = sum(r["prediction"] == r["observed"] for r in lookups)
    abstained = sum(r["prediction"] is None for r in lookups)
    return {"group_sizes": dict(sorted(Counter(map(len, groups)).items())),
            "correct": correct, "unseen_key": abstained,
            "incorrect": len(rows) - correct - abstained, "rows": lookups}


def results(rows):
    all_five = tuple(range(len(EDITIONS)))
    questions = [(j, value) for j in range(len(SLOTS))
                 for value in sorted({r.tag[j] for r in rows})]
    subsets = [ids for n in range(6) for ids in combinations(all_five, n)]
    require(len(questions) == 19 and len(subsets) == 32, "Search domain")
    matrix = io.StringIO()
    writer = csv.writer(matrix, lineterminator="\n")
    writer.writerow(["editions", "unassisted", *(SLOTS[j] + "=" + v for j, v in questions)])
    winners = []
    for ids in subsets:
        base = resolved(group(rows, ids))
        require(base < len(rows), "Unexpected unassisted solution")
        scores = [resolved(group(rows, ids, q)) for q in questions]
        writer.writerow(["+".join(EDITIONS[i] for i in ids) or "none", base, *scores])
        winners.extend((ids, q) for q, score in zip(questions, scores) if score == len(rows))
    expected = [(ids, SG) for ids in subsets if {3, 4} <= set(ids) or {0, 1, 4} <= set(ids)]
    require(winners == expected and len(winners) == 10, "Successful combinations")

    summary = {"occurrences": len(rows), "tags": len({r.tag for r in rows}),
               "tested": len(subsets) * len(questions), "successes": len(winners)}
    modes = {}
    for name, ids, bare in (("five_bare", all_five, True), ("five_annotated", all_five, False),
                            ("NIV_NLT_annotated", (3, 4), False)):
        for question in (None, SG):
            groups = group(rows, ids, question, bare)
            key = name + ("_plus_singular" if question else "")
            modes[key] = {"resolved_rows": resolved(groups), "groups": len(groups),
                          "conditional_bits": round(entropy(groups), 8)}
    summary["observations"] = modes
    two = withheld_lookup(rows, (3, 4))
    five = withheld_lookup(rows, all_five)
    require(two["group_sizes"] == {1: 10, 2: 1, 3: 1} and two["correct"] == 5
            and two["unseen_key"] == 10, "Two-edition lookup")
    require(five["group_sizes"] == {1: 12, 3: 1} and five["correct"] == 3
            and five["unseen_key"] == 12, "Five-edition lookup")
    summary["leave_one_out_with_singular"] = {"NIV_NLT": two, "all_five": five}
    summary["ambiguous_five_annotated"] = [
        {r.reference: r.tag for r in g} for g in ambiguous(group(rows, all_five))]
    summary["distinct_tags_per_code"] = {
        ed: {g[0].labels[i]: len({r.tag for r in g}) for g in group(rows, (i,))}
        for i, ed in enumerate(EDITIONS)}
    pairs = [r for r in rows if "-" not in r.labels[1:3]]
    require(len(pairs) == 13, "Matched ESV and NASB1995 rows")
    summary["ESV_minus_NASB1995_conditional_bits_on_13_matches"] = {
        name: round(entropy(group(pairs, (2,)), target) - entropy(group(pairs, (1,)), target), 9)
        for name, target in (("tag", lambda t: t), ("participle", lambda t: t[3] == "P"))}
    return {"results.json": json.dumps(summary, indent=2, sort_keys=True) + "\n",
            "search.csv": matrix.getvalue()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, help="Pinned MorphGNT checkout")
    args = parser.parse_args()
    for filename, expected in results(load(args.source)).items():
        require((HERE / filename).read_text(encoding="utf8") == expected, filename + " differs")
    from corpus import verify_corpus
    print(verify_corpus(args.source))
    print("PASS The Shadow and the Source IV, 15 occurrences, 9 tags, 608 tests, 10 solutions"
          + (", 27 Greek source files" if args.source else ""))


if __name__ == "__main__":
    main()
