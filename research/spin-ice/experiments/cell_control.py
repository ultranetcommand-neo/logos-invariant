"""Exhaust the conventional 16-spin periodic diamond cell (Python 3.11+).

Run `python cell_control.py` to write one JSON document to standard output.
No inputs, randomness or third-party packages are used.

Sites A_i and B_j are numbered i and 4+j, respectively, for i,j in 0..3.
Bit 4*i+j, counted from the least significant bit, points into A_i when
set. Its label at both ends is i XOR j. Charge is inward degree minus two.

Positive and negative controllers may translate only the named charge.
Either may choose the charge anew at each step. The first-hop experiment
excludes annihilation. Success means switching the moving charge's minority
label (Q_cross = 6, the ideal fast class). An informed controller chooses
a switch whenever available. The random controller samples uniformly among
the distinct allowed translations of a uniformly sampled starting state.

The separate annihilation experiment permits both classes of translation
and counts the final return to any ice state as one flip. The bond shared
by two defects counts once even when either charge is mobile. No physical
rates or thermal weights enter these finite-cell comparisons.
"""

from collections import Counter, deque
from fractions import Fraction
import json
from typing import NamedTuple


SITES = range(8)
LABELS = range(4)
N_STATES = 1 << 16
CONTROLS = {"positive": (0,), "negative": (1,), "either": (0, 1)}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def bond(site, label):
    """Return the bit index of the unique incident bond of this label."""
    i = site % 4
    return 4 * i + (i ^ label) if site < 4 else 4 * (i ^ label) + i


MASKS = tuple(sum(1 << bond(v, k) for k in LABELS) for v in SITES)


def inward(state, site):
    return tuple(((state >> bond(site, k)) & 1) ^ int(site >= 4) for k in LABELS)


def enumerate_states():
    ice, pairs = set(), {}
    for s in range(N_STATES):
        q = [
            ((s & mask).bit_count() - 2) * (1 if v < 4 else -1) for v, mask in enumerate(MASKS)
        ]
        if not any(q):
            ice.add(s)
        elif sum(x * x for x in q) == 2:
            pairs[s] = (q.index(1), q.index(-1))

    # Each preparation consists of one ice state and one bond choice.
    preparations = Counter(s ^ (1 << bit) for s in ice for bit in range(16))
    check(set(preparations) <= pairs.keys(), "preparation did not create a pair")
    check(set(preparations.values()) == {1}, "ambiguous one-flip preparation")
    kinds = {}
    for s, (positive, negative) in pairs.items():
        shared = MASKS[positive] & MASKS[negative]
        if not shared:
            kinds[s] = "nonadjacent"
        elif (s ^ shared) in ice:
            kinds[s] = "adjacent_ready"
        else:
            kinds[s] = "adjacent_blocked"
    seeds = set(preparations)
    check(
        seeds == {s for s in pairs if kinds[s] == "adjacent_ready"},
        "seeds and directly annihilable pairs disagree",
    )
    return ice, pairs, seeds, kinds


class Move(NamedTuple):
    after: int
    channel: str
    outer_words: tuple = ()


def graph(ice, pairs, mobile):
    """Construct all legal single flips and verify two channel tests."""
    moves = {s: [] for s in pairs}
    for s, sites in pairs.items():
        for bit in range(16):
            t = s ^ (1 << bit)
            if t in ice:
                moves[s].append(Move(t, "annihilate"))
                continue
            if t not in pairs:
                continue
            changed = [i for i in (0, 1) if sites[i] != pairs[t][i]]
            check(len(changed) == 1, "a translation must move one defect")
            sign = changed[0]
            if sign not in mobile:
                continue
            source, target = sites[sign], pairs[t][sign]
            axis = (bit // 4) ^ (bit % 4)
            check(
                bond(source, axis) == bond(target, axis) == bit and target not in sites,
                "flip did not reach a neutral neighbor",
            )
            x, y = inward(s, source), inward(s, target)
            # Compare the unflipped labels at the two ends before the hop.
            words = tuple(tuple(w[k] for k in LABELS if k != axis) for w in (x, y))
            switch = words[0] != words[1]
            # A positive defect has one outward (0) bit, a negative one
            # has one inward (1) bit. Reconstruct both minority labels.
            old = x.index(sign)
            new = inward(t, target).index(sign)
            check(
                switch == (old != new) and axis not in (old, new),
                "outer words and minority labels disagree",
            )
            moves[s].append(Move(t, "switch" if switch else "preserve", words))
    for s, choices in moves.items():
        for move in choices:
            if move.after not in ice:
                check(
                    any(
                        back.after == s and back.channel == move.channel
                        for back in moves[move.after]
                    ),
                    "missing reverse translation",
                )
    return moves


def translation_summary(moves, population):
    """Average first over legal choices within each state, then over states."""
    channels, choices, words = Counter(), Counter(), Counter()
    for s in population:
        hops = [m for m in moves[s] if m.channel != "annihilate"]
        check(hops, "no translation available")
        channels.update(m.channel for m in hops)
        words.update(m.outer_words for m in hops)
        choices[len(hops), sum(m.channel == "switch" for m in hops)] += 1
    success = sum(n for (degree, fast), n in choices.items() if fast)
    random = sum(Fraction(n * fast, degree) for (degree, fast), n in choices.items())
    return {
        "states": len(population),
        "directed_translations": channels.total(),
        "preserve_Q0": channels["preserve"],
        "switch_Q6": channels["switch"],
        "ordered_outer_word_pairs": len(words),
        "occurrences_per_word_pair_histogram": Counter(words.values()),
        "choice_histogram": [
            {"translations": degree, "switches": fast, "states": n}
            for (degree, fast), n in sorted(choices.items())
        ],
        "states_with_switch": success,
        "informed_switch_probability": str(Fraction(success, len(population))),
        "uniform_switch_probability": str(random / len(population)),
    }


def annihilation_summary(moves, ice, seeds, kinds):
    """Breadth-first distances through reversible translations to any ice state.

    For random legal flips, let T_s be the expected remaining count and d_s
    the degree including annihilation. Then d_s T_s = d_s + sum(T_t) over
    nonabsorbing neighbors t. Summing over s cancels every internal term.
    Each seed has one absorbing edge, so sum(T_s over seeds) = sum(d_s).
    """
    roots = Counter(s for s in moves for m in moves[s] if m.after in ice)
    check(roots == Counter(seeds), "expected one absorbing edge per seed")
    distance = dict.fromkeys(ice, 0)
    distance.update(dict.fromkeys(roots, 1))
    queue = deque(roots)
    while queue:
        s = queue.popleft()
        for move in moves[s]:
            if move.after not in distance:
                distance[move.after] = distance[s] + 1
                queue.append(move.after)
    check(moves.keys() <= distance.keys(), "some pair cannot reach ice")
    signatures = Counter()
    for s, choices in moves.items():
        next_distances = tuple(sorted(distance[m.after] for m in choices))
        check(distance[s] == 1 + min(next_distances), "shortest path inconsistency")
        signatures[kinds[s], distance[s], next_distances] += 1
    return {
        "shortest_flip_histogram": Counter(distance[s] for s in moves),
        "by_type_and_successor_distances": [
            {"type": kind, "distance": d, "successor_distances": ds, "states": n}
            for (kind, d, ds), n in sorted(signatures.items())
        ],
        "uniform_seed_mean_shortest_flips": str(
            Fraction(sum(distance[s] for s in seeds), len(seeds))
        ),
        "uniform_seed_mean_random_flips": str(
            Fraction(sum(map(len, moves.values())), len(seeds))
        ),
    }


def report():
    ice, pairs, seeds, kinds = enumerate_states()
    controls = {}
    for name, mobile in CONTROLS.items():
        moves = graph(ice, pairs, mobile)
        controls[name] = {
            "translations_from_seeds": translation_summary(moves, seeds),
            "translations_from_all_pairs": translation_summary(moves, pairs),
            "annihilation": annihilation_summary(moves, ice, seeds, kinds),
        }
    check(controls["positive"] == controls["negative"], "spin reversal check failed")
    return {
        "spin_states": N_STATES,
        "ice_states": len(ice),
        "one_flip_seeds": len(seeds),
        "pair_states": len(pairs),
        "pair_types": Counter(kinds.values()),
        "states_per_ordered_site_pair_histogram": Counter(Counter(pairs.values()).values()),
        "controllers": controls,
    }


if __name__ == "__main__":
    print(json.dumps(report(), indent=2, sort_keys=True))
