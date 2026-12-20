"""Exact symbolic checks and a diagnostic Bessel scan. Python, NumPy, SymPy, SciPy."""
from itertools import permutations, product
from pathlib import Path
import sympy as s
import numpy as np
from scipy.special import spherical_jn
import csv
if not __debug__:raise RuntimeError("Enable assertions")
q=s.sqrt
Q=s.Rational
def orb(a):
    return [s.Matrix(o)/q(8) for o in sorted({tuple(x*y for x,y in zip(p,t))
        for p in permutations(a) for t in product([-1,1],repeat=3)},reverse=True)]
pr,sec=orb((2,2,0)),orb((2,1,1))
p,m=pr[0],sec[0]
T=s.Matrix((1,-1,0))/q(2)
U=s.Matrix((-1,1,1))/q(3)
V=s.Matrix((0,1,-1))/q(2)
r=q(3)/2
mu,k=s.symbols('mu k',positive=True)
t=s.Symbol('t')
modes=[4,6,8]
near={i:[j for j,a in enumerate(pr) if (a-b).dot(a-b)==Q(1,4)] for i,b in enumerate(sec)}
assert len(near)==24
for i,(j,h) in near.items():
    assert pr[j]+pr[h]==2*sec[i]
    assert min((b-sec[i]).dot(b-sec[i]) for z,b in enumerate(pr) if z not in (j,h))>Q(1,4)
for j in range(12):
    assert sum((pr[j]-sec[i] for i,b in near.items() if j in b),s.zeros(3,1))==pr[j]
print('PASS 48 bonds. Gradients per unit stiffness are zero at secondaries and +P at primaries.')
def solid(l,x):
    sq=x.dot(x)
    return s.expand(sum(c*a**j*sq**((l-j)//2) for a in x
                        for (j,),c in s.Poly(s.legendre(l,t),t).terms()))
def deriv(l,x,v,n):
    return solid(l,x+t*v).diff(t,n).subs(t,0).expand()
def gravity(x,h,cloud):
    # Potential derivatives per unit test and cloud mass.
    d=e=s.S.Zero
    for a in cloud:
        if x==a:continue
        y=x-a
        b=y.dot(y).expand()
        w=y.dot(h)
        d+=w/b**Q(3,2)
        e+=h.dot(h)/b**Q(3,2)-3*w*w/b**Q(5,2)
    return d.expand(),e.expand()
def grav(x,h,n=1):
    return (gravity(x,h,pr)[n-1]+mu*gravity(x,h,sec)[n-1]).expand()
# Stationarity for an arbitrary regular exterior field c4 H4+c6 H6+c8 H8.
# Derivatives are along p, m and rU (not along a rescaled non-unit coordinate).
forces=s.Matrix([grav(p,p)+k,grav(m,m),grav(m,r*U)])
mat=s.Matrix([[deriv(l,x,h,1) for l in modes] for x,h in [(p,p),(m,m),(m,r*U)]])
assert mat.det()!=0
assert all(mat[2,j].is_positive for j in (1,2))
print('3x3 balance matrix',mat,'determinant',s.factor(mat.det()))
coeff=(-mat.inv()*forces).applyfunc(s.expand)
print('Eliminated amplitudes, affine coefficients in 1, mu, k:',coeff.evalf(10).applyfunc(lambda x:x.subs({mu:0,k:0})),coeff.diff(mu).evalf(9),coeff.diff(k).evalf(9))
# A necessary test uses three center-preserving perturbations. When the
# field is variational, it is legitimate to hold it fixed as a trial direction.
A=12*grav(p,p)+24*mu*grav(m,m)
B=6*k
amp=[12*solid(l,p)+24*mu*solid(l,m) for l in modes]
F=[c*a for a,c in zip(amp,coeff)]
assert s.expand(A+2*B+sum(l*v for l,v in zip(modes,F)))==0
D=-2*A+2*B+sum(l*(l-1)*v for l,v in zip(modes,F))
# Move the antipodal pair by +h, -h. Half the pair second derivative
# equals the one-site value plus mass^2 / (2 radius)^3 for h tangent.
H_P=grav(p,T,2)+4*k+sum(c*deriv(l,p,T,2) for c,l in zip(coeff,modes))+Q(1,8)
H_S=mu*grav(m,V,2)+2*k+mu*sum(c*deriv(l,m,V,2) for c,l in zip(coeff,modes))+mu**2/(2*r)**3
def terms(f):
    return s.Poly(s.expand(f),mu,k).terms()
for name,f in [('D',D),('H_P',H_P),('H_S',H_S),('D+3 H_P+2 H_S',D+3*H_P+2*H_S)]:
    print(name,'[mu,k exponents] =',[(j,float(a)) for j,a in terms(f)])
# Rational upper bounds for every coefficient. Enclose each square root by
# flooring its integer square root after multiplying the radicand by 10^60.
def enclose(e):
    if e.is_Rational:return e,e
    if e.is_Add:
        pieces=[enclose(t) for t in e.args]
        return tuple(sum(row) for row in zip(*pieces))
    if e.is_Mul:
        out=(1,1)
        for t0 in e.args:
            vals=[a*b for a in out for b in enclose(t0)]
            out=(min(vals),max(vals))
        return out
    if e.is_Pow and e.exp==s.S.Half and e.base.is_Integer:
        from math import isqrt
        b=10**30
        n=isqrt(int(e.base)*b*b)
        return Q(n,b),Q(n+1,b)
    raise TypeError(e)
bounds={(0,0):-11,(1,0):-820,(2,0):-2100,(0,1):-18,(1,1):-1}
check=dict(terms(D+3*H_P+2*H_S))
assert set(check)==set(bounds)
for j,a in check.items():
    assert enclose(a)[1]<bounds[j],(j,float(a),bounds[j])
print('PASS simultaneous minimum excluded for regular degrees 4,6,8 for every mu>0, k>=0.')
# Pure degree-8 dilation check
a,b,c,u=s.symbols('a b c u')
energy=-a/u+b*u**2+c*u**8
stat=s.solve(energy.diff(u).subs(u,1),c)[0]
assert (energy.diff(u,2).subs({u:1,c:stat})+9*a+12*b).expand()==0
print('PASS pure 8 dilation curvature -9A-12B at stationarity.')
# Exact recurrence proof that nonzero algebraic arguments cannot be zeros:
# the two initial sine/cosine coefficient rows have determinant -1/x^2.
z=s.Symbol('z',positive=True)
rows=s.Matrix([[1/z,0],[1/z**2,-1/z]])
assert rows.det()==-1/z**2
l=s.Symbol('l',integer=True,positive=True)
assert s.Matrix([[0,1],[-1,(2*l+1)/z]]).det()==1
# See METHODS for the last step (Hermite-Lindemann). The finite scan is illustrative.
N=np.arange(2,1001)
xx=np.sqrt(3)*(3+2*np.sqrt(2))*np.sqrt(N*N-1)
values=np.array([spherical_jn(l,xx) for l in [2,4,6]]).T
assert np.all(abs(values)>1e-13)
with open('wave_scan.csv','w',newline='') as fo:
    w=csv.writer(fo);w.writerow(['n','x','j2','j4','j6','x_j2','x_j4','x_j6'])
    for i,z0,js in zip(N,xx,values):
        w.writerow([i,z0,*js,*(z0*js)])
print('n=2:',xx[0],values[0])
arg=np.unravel_index(np.argmin(abs(values*xx[:,None])),values.shape)
print('Smallest scaled |x j_l(x)| among 2997 tests:',abs(values[arg]*xx[arg[0]]),'n,ell',N[arg[0]],[2,4,6][arg[1]])
# June GL mode projection at second order about a constant real state.
X,Y,Z=s.symbols('X Y Z')
def zonal(d):return sum(s.legendre(d,i) for i in (X,Y,Z))
identity=zonal(4)**2-Q(7,12)-Q(63,143)*zonal(4)-Q(140,99)*zonal(6)-Q(980,1287)*zonal(8)
assert s.expand(identity.subs(Z,q(1-X**2-Y**2)))==0
print('PASS coefficient of Z8 in Z4 squared is 980/1287.')
# July Bridge IV uses the 4,6,12 band. This independently checks the earlier
# obstruction using zonal Legendre sums in a different basis.
X=s.Matrix([1,0,0]);Y=s.Matrix([0,1,0]);D=s.ones(3,1)/q(3);M=m/r
Bdy=[x/q(3) for x in (s.Matrix(v) for v in product((-1,1),repeat=3) if v[0]==1)]
rows=[]
for l,axes in [(4,s.eye(3).columnspace()),(6,s.eye(3).columnspace()),
               (12,s.eye(3).columnspace()),(12,Bdy)]:
    def geo(x,h,n):
        L=s.legendre(l,t)
        assert x.dot(h)==0 and x.dot(x)==h.dot(h)==1
        v=0
        for a in axes:
            u,w=x.dot(a),h.dot(a)
            y=L.diff(t).subs(t,u)
            v+=w*y if n==1 else w*w*L.diff(t,2).subs(t,u)-u*y
        return s.simplify(v)
    rows.append([s.simplify(geo(M,U,1)/q(2)),geo(X,Y,2),geo(D,V,2),geo(M,U,2),geo(M,V,2)])
J=s.Matrix(rows)
assert J.rank()==4 and J*s.Matrix([-2394,-342,-1305,258,1384])==s.zeros(4,1)
print('PASS 342 A + 1305 B = 258 C + 1384 E at stationary M for the full 4,6,12 space.')
