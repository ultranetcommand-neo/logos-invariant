"""Integer check of regular-solid-harmonic gradient ranks. No dependencies."""
from math import gcd
from itertools import permutations, product

X = sorted({tuple(i*j for i,j in zip(t,p))
            for seed in [(2,2,0),(2,1,1)] for p in permutations(seed)
            for t in product((-1,1),repeat=3)})
pairs = [x for x in X if x > tuple(-i for i in x)]
assert len(pairs) == 18

def rows(l):
    # Null linear forms L = (1-t²)x+2ty+i(1+t²)z. Their powers are harmonic.
    # These 2l+1 samples span by interpolation. Substitute (x,y,z) =
    # (1-s²,2s,i(1+s²)) so L^l=(-2)^l(t-s)^(2l), a Vandermonde basis.
    for t in range(2*l+1):
        a,b,c = 1-t*t,2*t,1+t*t
        re,im=[],[]
        for x,y,z in pairs:
            r,s = a*x+b*y,c*z
            u,v = 1,0
            for _ in range(l-1):
                u,v = r*u-s*v,r*v+s*u
            re.extend([a*u,b*u,-c*v])
            im.extend([a*v,b*v,c*u])
        yield re
        yield im

def add(row,basis):
    for k in sorted(basis):
        if row[k]:
            pivot = basis[k]
            row = [pivot[k]*v-row[k]*w for v,w in zip(row,pivot)]
            g = gcd(*row)
            if not g: return
            row = [v//g for v in row]
    if any(row):
        basis[next(k for k,v in enumerate(row) if v)] = row

if __name__ == "__main__":
    for first in [2,1]:
        basis = {}
        for l in range(first,12,2):
            for row in rows(l): add(row, basis)
            print(l,len(basis))
