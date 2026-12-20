"""Finite, deterministic task-relative evidence model; standard library only."""
from functools import cache
from itertools import combinations
from fractions import Fraction

def verdict(values):
    v = set(values)
    if not v: return "INCONSISTENT"
    if v == {True}: return "VERIFIED"
    if v == {False}: return "FAILED"
    if v == {False, True}: return "UNDERDETERMINED"
    raise ValueError("Boolean claim required")

def witness(states, claim):
    states = tuple(states)
    return next(((a,b) for a in states for b in states if claim[a] != claim[b]), None)

def solver(claim, tests, weights):
    """Optimal weighted binary tree, and exact static minimum over supplied tests."""
    whole = frozenset(range(len(claim)))
    tests = tuple(map(frozenset, tests))
    @cache
    def optimum(S, depth):
        if len({claim[i] for i in S}) <= 1: return 0
        if depth == 0 or len({claim[i] for i in S}) > 2**depth: return None
        costs = []
        for T in tests:
            a,b = S&T,S-T
            if not a or not b: continue
            l,r = optimum(a,depth-1),optimum(b,depth-1)
            if l is not None and r is not None: costs.append(l+r)
        return min(costs)+sum(weights[i] for i in S) if costs else None
    def mean(depth):
        c = optimum(whole,depth)
        return None if c is None else Fraction(c,sum(weights))
    def static():
        for n in range(len(tests)+1):
            for subset in combinations(tests,n):
                groups = {}
                for i,q in enumerate(claim):
                    groups.setdefault(tuple(i in t for t in subset),set()).add(q)
                if all(len(v)==1 for v in groups.values()): return n
        return None
    return mean, static
