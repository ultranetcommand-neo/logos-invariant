"""All-axis instability of a force-balanced rotating 36-body harmonic control.
Gravity + central mass + arbitrary regular axial quadrupole and cubic degrees
4,6. No separate links. SymPy compilation and directed interval bounds.
"""
import itertools as it
import sympy as s
import numpy as np
from mpmath import iv
from functools import lru_cache
if not __debug__:raise RuntimeError('Assertions required')
iv.dps=50
I=iv.mpf
@lru_cache(None)
def en(e):
    if e.is_Rational:return I(int(e.p))/I(int(e.q))
    if e.is_Add:return sum(en(a) for a in e.args)
    if e.is_Mul:
        t=I(1)
        for a in e.args:t*=en(a)
        return t
    if e.is_Pow and e.exp==s.S.Half:return iv.sqrt(en(e.base))
    raise ValueError(e)
def orb(t):
    return [s.Matrix(v)/s.sqrt(8) for v in sorted({tuple(u*w for u,w in zip(p,h))
                for p in it.permutations(t) for h in it.product((1,-1),repeat=3)},reverse=True)]
X=orb((2,2,0))+orb((2,1,1))
N=len(X);d=3*N
p,m=X[0],X[12]
h=s.Matrix([-1,1,1])/2
x=s.Matrix(s.symbols('x y z'))
r2=x.dot(x)
t=s.Symbol('t')
def solid(l):
    return s.expand(sum(c*a**j*r2**((l-j)//2) for a in x
                for (j,),c in s.Poly(s.legendre(l,t),t).terms()))
bases=[solid(4),solid(6),-r2/3]
G=[s.Matrix([f.diff(a) for a in x]) for f in bases]
H=[s.hessian(f,list(x)) for f in bases[:2]]
def at(F,y):return F.xreplace(dict(zip(x,y)))
def source(y,a,b):
    diff=y-a
    v=diff.dot(diff)
    return diff.dot(b)/v**s.Rational(3,2)
dirs=[(p,p),(m,m),(m,h)]
M=s.Matrix([[at(F,y).dot(b) for F in G] for y,b in dirs])
rhs=s.Matrix([[sum(source(y,a,b) for a in cloud if a!=y) for cloud in
               [X[:12],X[12:],[s.zeros(3,1)]]] for y,b in dirs])
sol=(-M.inv()*rhs).applyfunc(s.expand)
print('Columns 1, mu, s. Rows c4, c6, omega squared')
print(sol.evalf(12))
w=[en(v) for v in sol[2,:]]
assert all(v>0 for v in w)
# Per-unit-mass Hessian H=A0+mu A1+s A2 is similar to symmetric mass-normalized form.
# Bound each coefficient matrix entry by scaled integer +/- one.
D=10**25
@lru_cache(None)
def mid(e):
    v=en(e)*D
    a=int(v.mid)
    assert v>a-1 and v<a+1
    return a
@lru_cache(None)
def tidal(y):
    z=s.Matrix(y)
    v=z.dot(z)
    return ((s.eye(3)-3*z*z.T/v)/v**s.Rational(3,2)).applyfunc(s.expand)
A=np.zeros((3,d,d),dtype=object)
for i,y in enumerate(X):
    ii=slice(3*i,3*i+3)
    hh=[at(F,y) for F in H]
    diag=[hh[0]*sol[0,j]+hh[1]*sol[1,j] for j in range(3)]
    diag[2]+=tidal(tuple(y))
    for j,z in enumerate(X):
        if j==i:continue
        term=tidal(tuple(y-z))
        k=int(j>=12)
        diag[k]+=term
        A[k,ii,3*j:3*j+3]=np.array([mid(-a) for a in term],dtype=object).reshape(3,3)
    for j in range(3):
        A[j,ii,ii]=np.array([mid(a.expand()) for a in diag[j]],dtype=object).reshape(3,3)
# A product of r entries differs from its integer center product by
# at most r*maxabs**(r-1) in scaled units, by telescoping.
L=int(abs(A).max())+1
def trbound(value,r):
    err=d**r*r*L**(r-1)
    return I([int(value)-err,int(value)+err])/I(D)**r
T={};U={}
for i,j in it.product(range(3),repeat=2):
    B=A[i]@A[j]
    T[i,j]=trbound(B.trace(),2)
    for k in range(3):U[i,j,k]=trbound((B*A[k].T).sum(),3)
coef={(i,j):I(0) for i in range(5) for j in range(5-i)}
for i,j,k,l in it.product(range(3),repeat=4):
    ind=(i,j,k,l)
    coef[ind.count(1),ind.count(2)]+=T[i,j]*T[k,l]+I(16)*N/3*T[i,j]*w[k]*w[l]+I(128)*N*N/9*w[i]*w[j]*w[k]*w[l]-2*N*U[i,j,k]*w[l]
for key,a in coef.items():
    print('power (mu,s)',key,'coefficient',float(a.mid))
    assert a.delta<I('1e-9')
    if key not in ((0,1),(0,3)):assert a>0
for i in [0,2]:
    # a0 + a1*s + .5*a2*s² and s²(.5*a2 + a3*s + a4*s²).
    assert coef[0,i+1]**2 < 2*coef[0,i]*coef[0,i+2]
print('PASS squared-frequency moments violate Cauchy-Schwarz for every mu>0, s>=0 and every spin axis.')
