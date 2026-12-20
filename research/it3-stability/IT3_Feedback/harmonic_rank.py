"""Exact sampling rank of regular solid harmonics on all site directions."""
if not __debug__: raise RuntimeError("Assertions required")
import sympy as s
from itertools import product,permutations
def orbit(seed):
    return sorted({tuple(i*j for i,j in zip(t,p)) for t in product((-1,1),repeat=3)
                    for p in permutations(seed)},reverse=True)
X=orbit((2,2,0))+orbit((2,1,1))
x,y,z=s.symbols('x y z')
def solids(l):
    for k in [0,1]:
        for i in range(l-k+1):
            term=x**i*y**(l-k-i)
            h=term*z**k
            for m in range(k+2,l+1,2):
                term=-(term.diff(x,2)+term.diff(y,2))/(m*(m-1))
                h+=term*z**m
            assert s.expand(sum(h.diff(j,2) for j in [x,y,z]))==0
            yield s.Poly(h,x,y,z)
def sampled(h):
    return s.Matrix([v for i in X for v in [h.diff(j).eval(dict(zip([x,y,z],i))) for j in [x,y,z]]])
if __name__=='__main__':
    from sympy.polys.matrices import DomainMatrix
    for parity in [0,1]:
        A=s.zeros(108,0)
        for l in range(2-parity,11,2):
            A=A.row_join(s.Matrix.hstack(*[sampled(h) for h in solids(l)]))
            rows=DomainMatrix.from_Matrix(A.T).to_field().rref()[1]
            print(l,A.shape,len(rows))
            expected={1:3,2:5,3:10,4:14,5:21,6:27,7:36,8:44,9:52,10:54}
            assert len(rows)==expected[l]
            if l in [7,8]:
                # Record a nonzero rational minor at each cutoff.
                D=DomainMatrix.from_Matrix(A[list(rows),:]).to_field().det()
                assert D!=0
                print('pivot rows',rows,'minor',D)
