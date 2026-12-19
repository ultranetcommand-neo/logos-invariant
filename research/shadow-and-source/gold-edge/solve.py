"""Inverse problem on 2,080 selected faces. Supply any subset of the readings."""

import argparse
import json

from Gold_Edge_51_to_1 import models
from Gold_Edge_342_vs_396 import read_faces


def solve(both=None, split=None, selected=None):
    fits = []
    for n, ranks in models(2080):
        c, b, neither, d = read_faces(n, ranks)
        if both is not None and b != both:
            continue
        counts = [c, b + neither, d]
        if split is not None and list(split) != counts:
            continue
        if selected is not None and (2 in ranks) != selected:
            continue
        fits.append(
            dict(vertices=n, ranks=list(ranks), both=b, split=counts, edge_selected=2 in ranks)
        )
    status = "inconsistent" if not fits else "unique" if len(fits) == 1 else "ambiguous"
    return dict(status=status, count=len(fits), models=fits)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--both", type=int, help="faces containing both endpoints")
    parser.add_argument("--split", nargs=3, type=int, metavar=("C_ONLY", "NEUTRAL", "D_ONLY"))
    parser.add_argument(
        "--edge-selected",
        choices=["yes", "no"],
        help="is {C,D} itself a selected face of the original source?",
    )
    args = parser.parse_args()
    answer = solve(
        args.both, args.split, {None: None, "yes": True, "no": False}[args.edge_selected]
    )
    print(json.dumps(answer, indent=2))


if __name__ == "__main__":
    main()
