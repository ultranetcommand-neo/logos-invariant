"""Zonal force balance at a coordinate spin axis through polynomial degree ten."""
if not __debug__:raise RuntimeError("Enable assertions")
import sympy as s
from itertools import permutations,product
def orbit(t):
    return [s.Matrix(v) for v in sorted({tuple(a*b for a,b in zip(p,w))
        for p in permutations(t) for w in product((1,-1), repeat=3)},reverse=True)]
P=orbit((2,2,0));S=orbit((2,1,1))
v=s.Matrix(s.symbols('x y z'))
t=s.Symbol('t')
r2=v.dot(v)
def solid(l):
    return s.expand(sum(c*v[0]**j*r2**((l-j)//2) for (j,),c in s.Poly(s.legendre(l,t),t).terms()))
def acc(l):
    f=solid(l)
    return s.Matrix.vstack(*[(-s.Matrix([f.diff(y) for y in v])).xreplace(dict(zip(v,b))) for b in P+S])
Z=s.zeros(36*3,3)
for i,a in enumerate(P+S):
    Z[3*i:3*i+3,int(i>=12)]=a
    if i>=12:
        Z[3*i:3*i+3,2]=s.Matrix([(1 if abs(b)==1 else -1)*s.sign(b) for b in a])
for l in range(2,15,2):
    A=Z.row_join(s.Matrix.hstack(*[acc(t) for t in range(2,l+1,2)]))
    print(l,A.shape,A.rank())
A=Z.row_join(s.Matrix.hstack(*[acc(t) for t in range(2,11,2)]))
rows=list(A.T.rref()[1])
d=A[rows,:].det()
assert d!=0
print('rows',rows,'det',d)
# Also include every D4h-invariant harmonic through degree six.
# The complementary functions at 4 and 6 are the cubic polynomials.
def cubic(l):
    p=s.Poly(s.legendre(l,t),t)
    f=s.expand(sum(c*b**j*r2**((l-j)//2) for b in v for (j,),c in p.terms()))
    assert s.expand(sum(f.diff(b,2) for b in v))==0
    return s.Matrix.vstack(*[(-s.Matrix([f.diff(y) for y in v])).xreplace(dict(zip(v,b))) for b in P+S])
assert A.row_join(cubic(4)).row_join(cubic(6)).rank()==8
assert s.Matrix.hstack(*[acc(l) for l in [2,4,6]],cubic(4),cubic(6)).rank()==5
print('Full degree 2,4,6 D4h test: only the compensating quadrupole can be noncubic at balance.')
