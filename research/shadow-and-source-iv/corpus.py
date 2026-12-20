"""Replay the Greek-only controls on aggregate counts or pinned MorphGNT.
SPDX-License-Identifier: Apache-2.0
"""
import argparse
import csv
import hashlib
import io
import json
import math
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
MANIFEST = HERE.parents[1] / "textual" / "source_hashes.csv"
LEDGER = HERE / "corpus-counts.json"
IDEAL = {"NS": "thou", "DS": "thee", "AS": "thee",
         "NP": "ye", "DP": "you", "AP": "you"}
ALLOWED = set(IDEAL) | {"GS", "GP"}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def encode(obj):
    return (json.dumps(obj, sort_keys=True, indent=2) + "\n").encode("utf8")


def mixed(tags):
    return {tag[1] for tag in tags} == {"S", "P"}


def extract(source):
    with MANIFEST.open(encoding="utf8") as f:
        books = list(csv.DictReader(f))
    check(len(books) == len({r["file"] for r in books}) == 27, "Expected 27 books")
    labels = Counter()
    forms = {k: defaultdict(Counter) for k in ("normalized", "stripped")}
    pronouns = defaultdict(list)
    for book in books:
        data = (source / book["file"]).read_bytes()
        check(hashlib.sha256(data).hexdigest() == book["sha256"], book["file"])
        name = book["file"].split("-")[1]
        for line in data.decode("utf8").splitlines():
            bcv, pos, tag, _, stripped, normalized, lemma = line.split()
            check(len(pos) == 2 and len(tag) == 8, bcv)
            label = pos + ":" + tag
            labels[label] += 1
            forms["normalized"][normalized][label] += 1
            forms["stripped"][stripped][label] += 1
            if lemma == "σύ":
                check(pos == "RP" and tag[4:6] in ALLOWED, bcv)
                ref = f"{name} {int(bcv[2:4])}:{int(bcv[4:])}"
                pronouns[ref].append(tag[4:6])
    # Histograms of within-form counts suffice for H(label | form).
    result = {"labels": labels}
    for name, table in forms.items():
        result[name] = Counter(" ".join(map(str, sorted(c.values(), reverse=True)))
                               for c in table.values())
    result["single_number_verses"] = Counter(" ".join(sorted(v))
                                             for v in pronouns.values() if not mixed(v))
    result["mixed_number_verses"] = {k: " ".join(v) for k, v in pronouns.items() if mixed(v)}
    return result


def entropy(counts):
    total = sum(counts)
    return math.fsum(n * math.log2(total / n) / total for n in counts)


def profile_stats(profiles, tokens):
    groups = [(tuple(map(int, key.split())), count) for key, count in profiles.items()]
    check(sum(sum(v) * c for v, c in groups) == tokens, "Form histogram total")
    joint = math.fsum(sum(v) * c * entropy(v) for v, c in groups) / tokens
    return {"types": sum(profiles.values()),
            "observed_type_label_pairs": sum(len(v) * c for v, c in groups),
            "ambiguous_types": sum(c for v, c in groups if len(v) > 1),
            "tokens_in_ambiguous_types": sum(sum(v)*c for v, c in groups if len(v) > 1),
            "conditional_label_bits": round(joint, 9)}


def project(counts, fn):
    out = Counter()
    for tag, count in counts.items():
        out[fn(tag)] += count
    return out


def model(counts, labels):
    by_label = defaultdict(Counter)
    for tag, count in counts.items():
        by_label[labels[tag]][tag] += count
    mass = {k: sum(g.values()) for k, g in by_label.items()}
    def conditional(fn):
        return round(math.fsum(mass[k] * entropy(project(v, fn).values())
                               for k, v in by_label.items()) / sum(mass.values()), 9)
    return {"label_counts": mass, "label_bits": round(entropy(mass.values()), 9),
            "conditional_case_number_bits": conditional(lambda tag: tag),
            "conditional_number_bits": conditional(lambda tag: tag[1])}


def summarize(data):
    labels = data["labels"]
    size = sum(labels.values())
    check(size == 137554 and len(labels) == 602, "Token or label inventory")
    report = {"tokens": size, "labels": len(labels),
              "label_bits": round(entropy(labels.values()), 9)}
    for key in ("normalized", "stripped"):
        report[key] = profile_stats(data[key], size)

    # Count every occurrence of the lemma, including repeated pronouns in a verse.
    counts = Counter()
    verses = relevant = 0
    for key, multiple in data["single_number_verses"].items():
        tags = key.split()
        check(not mixed(tags), key)
        for tag in tags:
            counts[tag] += multiple
        verses += multiple
        if any(t in IDEAL for t in tags):
            relevant += multiple
    output = io.StringIO()
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(("verse", "case_number_in_token_order", "mixed_without_genitives"))
    both = data["mixed_number_verses"]
    remain = 0
    for ref, key in sorted(both.items()):
        tags = key.split()
        check(mixed(tags), ref)
        counts.update(tags)
        keep = [t for t in tags if t in IDEAL]
        remain += int(mixed(keep))
        relevant += int(bool(keep))
        writer.writerow((ref, key, int(mixed(keep))))
    check(set(counts) == ALLOWED and sum(counts.values()) == 2894, "Pronoun inventory")
    non_gen = {tag: counts[tag] for tag in IDEAL}
    check(sum(non_gen.values()) == 1857 and len(both) == 22 and remain == 12,
          "Non-genitive tokens or mixed verses differ")
    report["pronoun"] = {
        "tokens": sum(counts.values()), "case_number_counts": counts,
        "verses": verses + len(both), "mixed_verses": len(both),
        "non_genitive_tokens": sum(non_gen.values()), "non_genitive_verses": relevant,
        "mixed_non_genitive_verses": remain,
        "idealized_four_labels": model(non_gen, IDEAL),
        "invariant_you": model(non_gen, {k: "you" for k in IDEAL})}
    return {"corpus-results.json": encode(report), "mixed-verses.csv": output.getvalue().encode()}


def verify_corpus(source=None):
    raw = LEDGER.read_bytes()
    data = json.loads(raw)
    check(encode(data) == raw, "Ledger serialization differs")
    if source is not None:
        check(encode(extract(Path(source))) == raw, "Source counts differ")
    for filename, expected in summarize(data).items():
        check((HERE / filename).read_bytes() == expected, filename + " differs")
    return ("PASS Greek controls, 137554 tokens, 602 labels, 2894 pronouns, 22 mixed verses"
            + (", 27 source files" if source is not None else ""))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, help="Pinned MorphGNT directory")
    print(verify_corpus(parser.parse_args().source))
