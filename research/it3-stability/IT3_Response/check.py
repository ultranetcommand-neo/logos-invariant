"""Independent formulas, exact projections and interval tests. Run python -B check.py.
Requires Python >=3.11, SymPy and mpmath. No network, file changes or prior checkout.
"""
from itertools import permutations, product, combinations
import sympy as s
from mpmath import iv
if not __debug__:
    raise RuntimeError('Run without -O')
iv.dps=42
R,root=s.Rational,s.sqrt
x,y,z=s.symbols('x y z',real=True)
xyz=(x,y,z)
n=s.Matrix(xyz)
Z={l:sum(s.legendre(l,t) for t in xyz) for l in [4,6,8]}
def on_sphere(expr):
    return s.expand(expr.subs(z,root(1-x*x-y*y)))
def orb(w):
    return sorted(set(tuple(a*b for a,b in zip(p,e)) for p in permutations(w)
                      for e in product((-1,1),repeat=3)),reverse=True)
# Represent Cartesian positions as integers in units 1/sqrt(8).
p,S=orb((2,2,0)),orb((2,1,1))
dot=lambda a,b:sum(i*j for i,j in zip(a,b))
P=s.Matrix([1,1,0])/root(2)
M=s.Matrix([2,1,1])/root(6)
U=s.Matrix([-1,1,1])/root(3)
V=s.Matrix([0,1,-1])/root(2)
def val(expr,a=M):
    return s.simplify(expr.subs(dict(zip(xyz,a))))
def deriv(F):
    g=s.Matrix([F.diff(i) for i in xyz])
    h=s.hessian(F,xyz)
    return [val(g.dot(U))]+[val(d.dot(h*d)-M.dot(g)) for d in (U,V)]
A,B,C=zip(*(deriv(zl) for zl in Z.values()))
print('Z4, Z6, Z8 slopes at M and great-circle curvatures along U, V:',A,B,C)
assert A==(-35*root(2)/12,35*root(2)/32,385*root(2)/128)
assert all(s.simplify(d[2]/A[2]-d[j]/A[j])>0 for d in (B,C) for j in (0,1))
assert on_sphere(Z[4]**2-R(7,12)-R(63,143)*Z[4]-R(140,99)*Z[6]-R(980,1287)*Z[8])==0
# Direct calculation of the angular gradient squared.
g=s.Matrix([Z[4].diff(i) for i in xyz])
density=R(3,35)*(g.dot(g)-g.dot(n)**2)
parts=[R(54,143),-R(4,33),-R(448,429)]
assert on_sphere(density-1-sum(parts[j]*Z[l] for j,l in enumerate(Z)))==0
f=[-coef/(2*l+1) for l,coef in zip(Z,parts)]
assert f==[-R(6,143),R(4,429),R(448,7293)]
assert f[0]*f[2]/f[1]**2==-R(504,17)
assert all(c*a>0 for c,a in zip(f,A))
assert val(Z[8],s.Matrix([1,0,0]))==R(99,64)
assert val(Z[8],s.Matrix([R(1,2),root(3)/2,0]))==-R(2277,16384)
print('Normalized angular density coefficients',parts,'potential weights',f)
print('PASS direct quadratic and gradient identities, 4/6/8 relation, single-axis test')
# Area-normalized addition theorem. Distinct directions on one orbit give
# a projection proportional to Z_l for l = 4,6,8 (multiplicity one).
rho=root(3)/2
mu=R(1,10)
X=s.Matrix([1,0,0])
def coeff(l,r):
    return s.simplify(-r**l*(12*val(Z[l],P)+24*mu*val(Z[l])/rho**(l+1))/(3*val(Z[l],X)))
b4,b8=(coeff(l,R(3,4)) for l in (4,8))
assert b4==R(81,256)+3*root(3)/40
assert b8==-R(59049,262144)+173*root(3)/2560
assert 12*val(Z[8],P)+24*mu*val(Z[8])/rho**9>0
print('Bare b4, b8',b4,b8,'=',float(b4),float(b8))
print('PASS single freely relaxing stable shell has wrong response sign')
def enc(t):
    if t.is_Rational: return iv.mpf(int(t.p))/int(t.q)
    if t.is_Add: return sum(enc(v) for v in t.args)
    if t.is_Mul:
        c=iv.mpf(1)
        for a in t.args: c*=enc(a)
        return c
    if t.is_Pow and t.exp.is_Integer: return enc(t.base)**int(t.exp)
    if t.is_Pow and t.exp==R(1,2): return iv.sqrt(enc(t.base))
    raise TypeError(t)
def show(t):
    assert t.delta<iv.mpf('1e-17')
    return f'{float(t.mid):.12f}'
def numbers(ts):return ' '.join(show(t) for t in ts)
def point(cloud,r,omit=False):
    # Angular derivatives of -1/|r n - Y| at n=M.
    # A single source at the evaluation point is excluded from its own field.
    res=[iv.mpf(0) for _ in range(3)]
    for w in cloud:
        if omit and w==S[0]: continue
        y=s.Matrix(w)/root(8)
        a=enc(s.expand(r*M.dot(y)))
        b=enc(s.expand(r*U.dot(y)))
        c=enc(s.expand(r*V.dot(y)))
        d=enc(s.expand(r*r+y.dot(y)-2*r*M.dot(y)))
        assert d>0
        k=1/(d*iv.sqrt(d))
        res[0]-=b*k
        res[1]+=(a-3*b*b/d)*k
        res[2]+=(a-3*c*c/d)*k
    return res
def total(r):
    return [a+enc(mu)*b for a,b in zip(point(p,r),point(S,r,r==rho))]
A8=enc(A[2])
def need(r):return -total(r)[0]/A8
r0=R(3,4)
for r in (R(7,10),r0,R(4,5),rho):
    ext=need(r0)*enc(s.expand((r/r0)**8))
    print('radius, required lambda, prediction from exterior regular mode:',numbers([enc(r),need(r),ext]))
    if r==rho:assert ext>2*need(r)
pure=need(r0)
print('Pure effective fit and total b8:',numbers([pure,enc(b8)+pure]))
print('Unit projected coupling, fitted coupling:',numbers([enc(R(980,1287)*b4**2),pure/enc(R(980,1287)*b4**2)]))
print('Probe coefficient predicted by tangential balance of free source:',show(need(rho)*enc((r0/rho)**8)))
def tr(curvs):
    lam=-curvs[0]/A8
    return [curvs[1]+lam*enc(B[2]),curvs[2]+lam*enc(C[2])]
c1,e1=tr(point(p,rho));c2,e2=tr(point(S,rho,True))
assert c1>0 and c2<0 and e1<0 and e2>0 and -c1/c2<-e1/e2
print('Curvature intercepts, coefficients (C1,C2,E1,E2):',numbers([c1,c2,e1,e2]))
print('Disjoint limits for secondary mass per primary:',numbers([-c1/c2,-e1/e2]))
print('Source at mu=.1, pure 8, C and E:',numbers([c1+c2/10,e1+e2/10]))
# Each shell's own slope is negative, which makes a nonnegative slope
# mixture a convex combination of the Hessian contributions per unit slope.
assert point(p,rho)[0]<0 and point(S,rho,True)[0]<0
print('PASS no positive mass ratio supports a free angular minimum under co-directed 4,6,8')
# A shell between the probe and secondary radius. Eliminate its mass by
# requiring both tangential slopes to vanish. Strict monotonicity follows
# since f_l*A_l>0 and inner and outer radial kernels move in opposite ways.
ri,ro=enc(r0),enc(rho)
def factors(t,inside):
    if inside: return [enc(j)*(ri/t)**l/t for j,l in zip(f,Z)]
    return [enc(j)*(t/ro)**l/ro for j,l in zip(f,Z)]
def shell_mass(t,inside):
    slope=total(r0 if inside else rho)[0]
    return -slope/sum(k*enc(a) for a,k in zip(A,factors(t,inside)))
def error(t):return shell_mass(t,True)-shell_mass(t,False)
# Endpoints are rational, to more precision than the constants passed to C++.
lo=iv.mpf('0.8151144717179');hi=iv.mpf('0.8151144717181')
assert error(lo)<0 and error(hi)>0
t=iv.mpf([lo.a,hi.b])
ms=shell_mass(t,True)
assert ms>iv.mpf('1.92839960755') and ms<iv.mpf('1.92839960757')
print('Simultaneously fitted radius and mass:',t,ms)
for inside,r in [(True,r0),(False,rho)]:
    D=[ms*e for e in factors(t,inside)]
    print('Probe' if inside else 'Source','delta 4,6,8:',*[str(q) for q in D])
    assert abs(D[0]*D[2]+enc(R(504,17))*D[1]**2)<iv.mpf('1e-11')
    vals=[w+sum(u*enc(v) for u,v in zip(D,a)) for w,a in zip(total(r),(A,B,C))]
    assert abs(vals[0])<iv.mpf('1e-10')
    assert vals[1]>0 and (vals[2]>0 if inside else vals[2]<0)
    print('Slope and curvatures:',*[str(j) for j in vals])
# Total energy of an optional two-nearest-primary model. A nearest pair gives
# the global lower bound, attained at precisely its midpoint.
ds={(a,b):sum((i-j)**2 for i,j in zip(a,b)) for a,b in combinations(p,2)}
assert min(ds.values())==8
midpoints={tuple((i+j)//2 for i,j in zip(a,b)) for (a,b),d in ds.items() if d==8}
assert len(midpoints)==24 and midpoints==set(S)
assert all(dot(m,m)==6 for m in midpoints)
assert all(sum(dot(tuple(i-j for i,j in zip(m,a)),tuple(i-j for i,j in zip(m,a)))==2 for a in p)==2 for m in midpoints)
print('PASS 66 pairs, 24 nearest pairs, 24 distinct contained minima at sqrt(3)/2')
