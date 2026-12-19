"""Audit the spin-ice certificates with Python 3.10+ and no dependencies.

Run: python independent.py extensions.csv

Each hexadecimal digit gives the four inward-arrow bits at one A site.
We reconstruct B from its four A neighbors, encode local patterns by the
partners of nine parent spins, and find the first switch from the shells.
Only the sharp case needs an explicit third hop. We replay all six orders.
"""

import argparse
import csv
from collections import Counter
from itertools import permutations, product
from pathlib import Path
import re


def check(condition, message):
    """Keep every check active even if Python runs with optimization."""
    if not condition:
        raise ValueError(message)


ROOT = ("A", 0, 0, 0)
PIN = ("B", 2, 2, 2)
DIRECTIONS = (1, 2, 3)
ORDERS = tuple(permutations(DIRECTIONS))
A_SITES = [("A", *xyz) for xyz in product(range(4), repeat=3)]
B_SITES = [("B", *xyz) for xyz in product(range(4), repeat=3)]


def across(site, label):
    """Step across a bond on the periodic lattice, irrespective of its arrow."""
    side, *xyz = site
    if label:
        change = 1 if side == "A" else -1
        xyz[label - 1] = (xyz[label - 1] + change) % 4
    return ("B" if side == "A" else "A", *xyz)


# A B-site word is the complement of the four selected bits at its A neighbors.
NEIGHBORS = {b: tuple(across(b, j) for j in range(4)) for b in B_SITES}
FIRST = [(across(ROOT, i), i) for i in DIRECTIONS]
SECOND = [(across(across(ROOT, i), j), j) for i, j, k in ORDERS]
PATCH = FIRST + SECOND


def check_geometry():
    """Check the patch and a shortest route to the pinned charge."""
    sites = {ROOT} | {site for site, parent in PATCH}
    # Identify each bond by its A endpoint and its label.
    bonds = {(v if v[0] == "A" else across(v, j), j) for v in sites for j in range(4)}
    check(
        len(sites) == 10 and len(bonds) == 31 and PIN not in sites, "incorrect patch geometry"
    )
    # Each of three coordinates needs at least two unit shifts. A to B
    # requires odd length, so seven is a lower bound. This walk attains it.
    site = ROOT
    for label in (1, 3, 1, 3, 2, 0, 2):
        site = across(site, label)
    check(site == PIN, "the seven-bond walk missed the pinned charge")


def decode(text):
    """Rebuild all 128 local inward words and verify the full charge vector."""
    check(re.fullmatch("[0-9a-fA-F]{64}", text), "expected 64 hex digits")
    words = {a: int(digit, 16) for a, digit in zip(A_SITES, reversed(text))}
    for b, (a0, a1, a2, a3) in NEIGHBORS.items():
        selected = (words[a0] & 1) | (words[a1] & 2) | (words[a2] & 4) | (words[a3] & 8)
        words[b] = 15 ^ selected
    charges = {v: w.bit_count() - 2 for v, w in words.items() if w.bit_count() != 2}
    check(charges == {ROOT: 1, PIN: -1}, f"incorrect charges {charges}")
    check(words[ROOT] == 0b1110, "root must have minority label 0")
    return words


def partner_index(word, parent):
    """At a neutral site one other label has the parent's arrow sense.

    Return its position among the three nonparent labels. With the parent
    arrow fixed this index determines all remaining arrows unambiguously.
    """
    labels = [j for j in range(4) if j != parent]
    for index, j in enumerate(labels):
        if bool(word & (1 << j)) == bool(word & (1 << parent)):
            return index
    raise ValueError("neutral site has no same-sense partner")


def first_switch(words):
    """Test inward label 0 at untouched destinations, shell by shell.

    Every initial label 1, 2, 3 is legal. If all three preserve label 0,
    both nonreturning moves from each new site are legal too. A return
    would merely undo a preserving move. The untouched destination changes
    its minority precisely when its 0 spin already points inward.
    """
    if any(words[v] & 1 for v, parent in FIRST):
        return 0
    if any(words[v] & 1 for v, parent in SECOND):
        return 1
    check_sharp_routes(words)
    return 2


def check_sharp_routes(words):
    """Replay six paths, including A000 --1--> B100 --2--> A130 --3--> B131."""
    for order in ORDERS:
        active = ROOT
        state = words.copy()
        path = [ROOT]
        minorities = [0]
        for label in order:
            dest = across(active, label)
            bit = 1 << label
            check(
                state[active].bit_count() == 3 and state[active] & bit,
                f"illegal departure on route {order}",
            )
            check(
                state[dest].bit_count() == 2 and not (state[dest] & bit),
                f"illegal arrival on route {order}",
            )
            # Reverse one shared arrow in both local words.
            state[active] ^= bit
            state[dest] ^= bit
            check(
                state[active].bit_count() == 2 and state[dest].bit_count() == 3,
                f"failed charge transfer on route {order}",
            )
            active = dest
            path.append(active)
            minorities.append(next(j for j in range(4) if not (state[active] & (1 << j))))
        check(minorities == [0, 0, 0, order[0]], f"wrong minorities on route {order}")
        if order == (1, 2, 3):
            check(
                path == [ROOT, ("B", 1, 0, 0), ("A", 1, 3, 0), ("B", 1, 3, 1)],
                "unexpected sites on the explicit sharp route",
            )


def audit(path):
    check_geometry()
    # Each ordered site has three possible partners. The fixed root fixes
    # every parent arrow in turn, so these tuples index the entire patch.
    remaining = set(product(range(3), repeat=9))
    counts = Counter()
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.reader(stream, strict=True)
        check(next(rows, None) == ["state_hex", "distance"], "unexpected CSV header")
        for line, row in enumerate(rows, start=2):
            try:
                check(len(row) == 2, "expected two fields")
                words = decode(row[0])
                key = tuple(partner_index(words[v], parent) for v, parent in PATCH)
                check(key in remaining, f"repeated local pattern {key}")
                remaining.remove(key)
                distance = first_switch(words)
                check(row[1] == str(distance), f"expected distance {distance}")
                counts[distance] += 1
            except ValueError as error:
                raise ValueError(f"CSV line {line}: {error}") from error
    check(not remaining, f"{len(remaining)} missing patterns")
    check(counts == {0: 18954, 1: 728, 2: 1}, f"unexpected counts {counts}")
    print(f"Checked {sum(counts.values()):,} full configurations, one per local pattern.")
    print("Minimum preserving hops:", dict(sorted(counts.items())))
    print("All six orders verified. Example: A000 --1--> B100 --2--> A130 --3--> B131")
    print("Minority labels: 0, 0, 0, 1. The last hop switches.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    try:
        audit(parser.parse_args().csv_file)
    except (OSError, csv.Error, ValueError) as error:
        parser.error(str(error))
