"""Static equilibrium of the 24 secondary *sources*. Python 3.11+, mpmath and SymPy.
The 12 unit primaries stay fixed. Each secondary omits its own force. The edge
Hessian includes collective motion of all 24 secondaries. No network or file I/O.
"""
from itertools import permutations, product
import mpmath as mp
import sympy as sp
if not __debug__:
    raise RuntimeError('Run without -O.')
iv = mp.iv
iv.dps = 40

def orbit(w):
    return sorted({tuple(s*x for s,x in zip(d,p))
                   for d in product([-1,1], repeat=3) for p in permutations(w)}, reverse=True)

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def diff(a,b):
    return tuple(x-y for x,y in zip(a,b))

def brief(x):
    assert x.delta < iv.mpf('1e-10')
    return round(float(x.mid), 9)

# All integer positions are divided by sqrt(8). All edge tangents by sqrt(2).
P,S = orbit((2,2,0)),orbit((2,1,1))
assert len(P)==12 and len(S)==24
p0 = S[0]
assert p0==(2,1,1)
# The actual Cartesian point m is p0 / sqrt(8).
def edge(s):
    a,b = [p for p in P if dot(diff(s,p),diff(s,p))==2]
    assert all(2*x==y+z for x,y,z in zip(s,a,b))
    t = tuple(x//2 for x in diff(a,b))
    assert dot(t,t)==2 and dot(t,s)==0
    return t

T = list(map(edge,S))
assert T[0]==(0,1,-1)
def repulsion(points):
    # Force for a repulsive potential +1/d, opposite of gravitational acceleration.
    force = [iv.mpf(0) for _ in range(3)]
    for p in points:
        d=diff(p0,p)
        n=dot(d,d)
        for i in range(3):
            force[i]+=8*d[i]/(n*iv.sqrt(n))
    a,b,c = force
    assert a>b>0 and abs(b-c)<iv.mpf('1e-30')   # b=c by y,z symmetry
    return a,b

def curvature(i,p,tangent):
    # T_i^T Hessian(1/d) tangent in physical unit edge coordinates.
    d=diff(S[i],p)
    n=dot(d,d)
    return 8*iv.sqrt(2)*(3*dot(d,T[i])*dot(d,tangent)-n*dot(T[i],tangent))/(n*n*iv.sqrt(n))

FA,FB=repulsion(P),repulsion(S[1:])
AA=sum(curvature(0,p,T[0]) for p in P)
BB=sum(curvature(0,p,T[0]) for p in S[1:])
CC=sum(abs(curvature(0,S[j],T[j])) for j in range(1,24))
# Group transitivity makes these values identical on every row.
mu=iv.mpf(1)/10
a,b=(j+mu*k for j,k in zip(FA,FB))
print('Repulsive force (x,y,y) per unit weight, y=z by reflection.')
for name,L in [('unit primaries',FA), ('unit secondaries',FB), ('combined with mu=.1',(a,b))]:
    print(name, 'x,y =', *(brief(x) for x in L))
print('Hessian of repulsive energy divided by secondary weight')
print('diagonal A+mu B and off-diagonal absolute row sum mu C. A, B, C =', *map(brief,(AA,BB,CC)))
lower = AA+mu*(BB-CC)
crit = AA/(CC-BB)
assert lower>25 and crit>iv.mpf('.75')
print('Gershgorin bound at mu=.1 =', brief(lower), 'sufficient upper limit on mu =',brief(crit))
kmin = iv.sqrt(8)*max(a-b,b)
print('Gravity plus outward k x. Minimum k for first-order hard-wall condition =',brief(kmin))
assert -(AA+mu*BB)-kmin<0
print('One-body edge curvature of gravitational energy at that k =',brief(-(AA+mu*BB)-kmin))

# Exact solid harmonic and its gradient on the unit direction.
x,y,z=xyz=sp.symbols('x y z', real=True)
N=sp.Matrix([2,1,1])/sp.sqrt(6)
U=sp.Matrix([-1,1,1])/sp.sqrt(3)
R=sp.sqrt(x*x+y*y+z*z)
W=sp.expand(sum(c*t**k*R**(8-k) for t in xyz for (k,),c in sp.Poly(sp.legendre(8,x),x).terms()))
assert sum(W.diff(t,2) for t in xyz).expand()==0
at=dict(zip(xyz,N))
grad=sp.Matrix([W.diff(t).subs(at) for t in xyz])
assert W.subs(at)==-sp.Rational(1903,3072)
assert grad==sp.sqrt(6)/2304*sp.Matrix([-6116,407,407])
assert U.dot(grad)==sp.Rational(385,128)*sp.sqrt(2)
print('Solid Z8 value and gradient at M =',W.subs(at),grad.T)

# Exterior-shell realization from the baseline field.cpp. The enclosing
# monopole has zero interior gradient. Numerical bounds round outwards.
lam=iv.mpf(['0.1485203399130','0.1485203399139'])
r=iv.mpf(3)/4
sigma=iv.sqrt(3)/2
c=sigma**7/r**8*iv.sqrt(6)/2304
Fx,Fy=-a+6116*c*lam,-b-407*c*lam
print('Gravity plus baseline shell, acceleration (x,y,y). x,y =',brief(Fx),brief(Fy))
assert Fy<0
print('Total radial, angular U =',brief((2*Fx+2*Fy)/iv.sqrt(6)),brief((-Fx+2*Fy)/iv.sqrt(3)))
tangential=(a-2*b)/(6930*c)
radial=(a+b)/(5709*c)
assert tangential<lam<radial
print('Separate lambda values required for tangential and radial equilibrium at the sources =',brief(tangential),brief(radial))
print('PASS static source force test and conditional repulsive local stability')
# Extension: the same independently imposed shell can coexist with net
# repulsive source interactions. A neutral angular probe does not feel these.
edge=sp.Matrix([0,1,-1])/sp.sqrt(2)
curv=(edge.T*sp.hessian(W,xyz).subs(at)*edge)[0]
assert curv==sp.Rational(8393,384)
extra=lam*sigma**6/r**8*8393/384
beta_min=407*c*lam/b
assert 0<beta_min<iv.mpf('.153')
print('Net repulsion coefficient required with external shell >',brief(beta_min),'(rounded)')
print('Extra edge curvature from the external shell =',brief(extra))
print('With unit net repulsion plus shell, collective Hessian lower bound =',brief(lower+extra))
