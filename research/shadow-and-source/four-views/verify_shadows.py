"""Four views of two 37-point lattice sources. Run with Python 3.10+.

No input, randomness, dependencies or network. The grid and the projection
frames are fixed. Occupancy is binary. Each projection is an exact line count.
For the support-only experiment, all positive counts become 1.
"""
from collections import Counter, defaultdict
from itertools import product
from math import prod

CUBE = set(product(range(4), repeat=3))
FACES = {p for p in CUBE if min(p) == 0}


def project(p):
    """Integer keys of rays along (111), z, y and x, respectively."""
    x, y, z = p
    return (x-z, y-z), (x, y), (x, z), (y, z)


def views(source):
    return tuple(Counter(project(p)[k] for p in source) for k in range(4))


def ray_groups():
    groups = defaultdict(list)
    for p in sorted(CUBE):
        groups[project(p)[0]].append(p)
    return sorted(groups.values(), key=len)


RAYS = ray_groups()


def sources():
    """Choose alternating corners from a 2 x 2 x 3 box of lattice sites.

    On the eight rays through those corners pick either the corner or its
    translate by (1,1,1). Interchanging the two parity classes preserves
    the diagonal counts by construction. Each axial line through either
    box has a pair of opposite parities, so its count also stays fixed.
    """
    base = set(product((0, 1), (0, 1), (0, 2)))
    special = {project(p)[0] for p in base}
    shared = {p for p in FACES if project(p)[0] not in special}
    for phase in (0, 1):
        source = shared.copy()
        for x, y, z in base:
            shift = (x + y + z//2 + phase) % 2
            source.add((x + shift, y + shift, z + shift))
        yield frozenset(source)


def network(source):
    """Return edge count, component sizes, and singletons under unit steps."""
    adj = {p: {q for q in source if sum(abs(i-j) for i, j in zip(p,q)) == 1}
           for p in source}
    unseen, sizes = set(source), []
    while unseen:
        start = unseen.pop()
        todo, size = [start], 0
        while todo:
            p = todo.pop()
            size += 1
            new = adj[p] & unseen
            unseen -= new
            todo.extend(new)
        sizes.append(size)
    return (sum(map(len, adj.values()))//2, sorted(sizes, reverse=True),
            sorted(p for p in adj if not adj[p]))


def support_counts():
    """One point per diagonal ray, full axial silhouettes added in order.

    Store one 16-bit mask per axial view. Each update merges partial
    sources with identical masks by adding the numbers of realizations.
    """
    def mask(p):
        return sum(1 << (16*i + 4*a + b)
                   for i, (a,b) in enumerate(project(p)[1:]))
    dp = {0: 1}
    for ray in RAYS:
        nxt = Counter()
        for p in ray:
            bitset = mask(p)
            for occupied, count in dp.items():
                nxt[occupied | bitset] += count
        dp = nxt
    return [sum(count for m, count in dp.items() if m & full == full)
            for full in ((1 << (16*k))-1 for k in range(4))]


def solve(target, axes):
    """All solutions for the given all-ones diagonal and 1 to 3 axial views.

    Choose one point per diagonal line. If any projected count is exhausted,
    prune that branch. At depth 37 all remaining counts must be zero, since
    each view has total 37. There is no restriction to the two sample sources.
    """
    require(target[0] == views(FACES)[0], "expected one point per diagonal")
    remaining = [c.copy() for c in target[1:1+axes]]
    chosen = []

    def visit(i):
        if i == len(RAYS):
            candidate = frozenset(chosen)
            require(views(candidate)[:1+axes] == target[:1+axes], "bad candidate")
            yield candidate
            return
        for p in RAYS[i]:
            lines = list(zip(remaining, project(p)[1:]))
            if all(c[key] > 0 for c, key in lines):
                for c, key in lines:
                    c[key] -= 1
                chosen.append(p)
                yield from visit(i+1)
                chosen.pop()
                for c, key in lines:
                    c[key] += 1

    yield from visit(0)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    a, b = sources()
    require(len(a) == len(b) == 37 and len(a & b) == 29, "sizes")
    require(a <= CUBE and b <= CUBE, "outside the cube")
    require(views(a) == views(b), "different line counts")
    require(all(set(v) == set(w) for v, w in zip(views(a), views(CUBE))), "support")
    require(network(a) == (54, [35, 1, 1], [(0,0,0), (2,2,3)]), "network A")
    require(network(b) == (51, [37], []), "network B")
    require((0,0,0) in a and (0,0,0) not in b, "corner test")
    print("Diagonal ray lengths:", dict(Counter(map(len, RAYS))))
    print("Full diagonal support, unknown size:", prod(2**len(r)-1 for r in RAYS))
    counts = support_counts()
    require(counts == [11943936, 6422528, 3583104, 2113064], "support counts")
    print("37 points, support only, diagonal then +z, +y, +x:", counts)
    target = views(a)
    exact = [prod(map(len, RAYS))]
    for k in range(1,4):
        matches = set(solve(target, k))
        exact.append(len(matches))
    require(exact == [11943936, 63, 5, 2] and matches == {a,b}, "tomography")
    require(set(solve(views(FACES), 1)) == {frozenset(FACES)}, "three-face control")
    print("Exact line counts for the constructed pair:", exact)
    print("Three-face control, exact diagonal and z counts: 1")
    print("Source A and B below use xyz coordinates in the range 0 to 3.")
    for name, source in zip("AB", (a,b)):
        print(name, "edges, component sizes, isolated points:", network(source))
        print(name, " ".join("".join(map(str,p)) for p in sorted(source)))
    print("PASS. Of the two solutions only A occupies (0,0,0).")


if __name__ == "__main__":
    main()
