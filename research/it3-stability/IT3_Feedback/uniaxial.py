"""Exact all-axis obstruction for a uniaxial membrane plus linear tides.
The axis of rotation need not coincide with the membrane axis.
Use primary-radius units, G and primary mass one.
"""
import sympy as s
from itertools import product, permutations
if not __debug__: raise RuntimeError('Enable assertions')
def orbit(seed):
    return sorted({tuple(p*w for p,w in zip(v,t))
                   for v in permutations(seed) for t in product((1,-1),repeat=3)},reverse=True)
q=s.sqrt
P=[s.Matrix(i)/q(8) for i in orbit((2,2,0))]
S=[s.Matrix(i)/q(8) for i in orbit((2,1,1))]
N=[s.Matrix(i)/q(6) for i in orbit((2,1,1))]
U=[s.Matrix([j if abs(j)==1 else -j//2 for j in i])/q(3) for i in orbit((2,1,1))]
V=[n.cross(u) for n,u in zip(N,U)]
assert all(u.dot(n)==0 and u.dot(u)==1 for u,n in zip(U,N))
assert sum((v*v.T for v in V),s.zeros(3))==8*s.eye(3)
for j in range(3):
    assert sum((v[j]*n*n.T for n,v in zip(N,V)),s.zeros(3))==s.zeros(3)
print('PASS V second moment is I/3. Every V component is orthogonal to all quadratic functions of n.')
a=s.Matrix(s.symbols('a:3',real=True))
a2=a.dot(a)
a4=sum(t**4 for t in a)
def mean(expr):
    return s.expand(sum(expr(n,v) for n,v in zip(N,V))/24)
D=mean(lambda n,v:(a.dot(v))**2*a.cross(n).dot(a.cross(n)))
print('norm squared of the vector witness (averaged)',D)
assert s.expand(D-a2**2/4-a4/36)==0
assert s.expand((5*a2**2/18-D)-sum(a[j]**2*a[k]**2/18
                                    for j in range(3) for k in range(j)))==0
# w_i=(a.v_i)(a cross n_i). Then mean w_i.U_i=1/3 for unit a.
assert s.expand(mean(lambda n,v:(a.dot(v))**2)-a2/3)==0
print('PASS witness norm squared <=5/18, overlap U=1/3. RMS residual >= sqrt(2/5) B.')
B=[]
for points in (P,S):
    z=sum(U[0].dot(d-S[0])/((d-S[0]).dot(d-S[0]))**s.Rational(3,2) for d in points if d!=S[0])
    z=s.simplify(z)
    assert z.is_positive
    B.append(z)
print('B=',s.N(B[0],17),'+ mu *',s.N(B[1],17))
print('mu=.1, simple RMS bound',s.N((B[0]+B[1]/10)/q(3),17))
print('mu=.1, sharper RMS bound',s.N((B[0]+B[1]/10)*q(s.Rational(2,5)),17))
print('previous responsive model B=.8033390209781067, sharper RMS bound',s.N(s.Rational('0.8033390209781067')*q(s.Rational(2,5)),17))
