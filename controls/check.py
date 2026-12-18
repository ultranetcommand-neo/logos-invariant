"""Independent likelihood check by convolving the exact count distributions."""
from fractions import Fraction as F
import ast, math
s = open('odds.txt').read()
for chunk in s.split('JOINT ')[1:]:
    head, tail = chunk.split('observed ')
    dist = [F(1)]
    for row in head.strip().splitlines()[1:]:
        data = ast.literal_eval(row.split(' ', 1)[1].rsplit(' ', 1)[0])
        tmp = [F(0)] * (len(dist) + max(data))
        for x, p in enumerate(dist):
            for y, n in data.items():
                tmp[x + y] += p * F(n, sum(data.values()))
        dist = tmp
    if sum(dist) != 1: raise ArithmeticError("Distribution is not normalized")
    k = sum((x[1] for x in ast.literal_eval(tail.split(' expected')[0])))
    bf = sum((w ** k / sum((p * w ** x for x, p in enumerate(dist))) for w in [2, 5, 10])) / 3
    expected = float(tail.split('(1, 2, 3) L0')[1].split(' BF ')[1].split()[0])
    if not math.isclose(expected, float(bf), rel_tol=1e-10): raise ArithmeticError(head)
    print(head.splitlines()[0], k, 'null P(K>=k)', float(sum(dist[k:])), 'BF', float(bf), 'posterior', float(bf / (1 + bf)))
