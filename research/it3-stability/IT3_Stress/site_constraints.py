"""Exact site constraints for a time-averaged scalar force.

Lengths use the primary radius. G and primary mass equal one.
The two-body model includes gravitating sources with their own self-term
omitted. Pressure or velocity-dependent forces would need separate inputs.
"""
import sympy as s
from itertools import product, permutations
if not __debug__:
    raise RuntimeError("Run with Python assertions enabled.")
q=s.sqrt
def orbit(t):
    signed={tuple(a*b for a,b in zip(p,w)) for p in permutations(t)
            for w in product((1,-1),repeat=3)}
    return [s.Matrix(y)/q(8) for y in sorted(signed,reverse=True)]

P,S=orbit((2,2,0)),orbit((2,1,1))
p,m=P[0],S[0]
radius=q(3)/2
U=[s.Matrix([s.sign(y)*(1 if abs(y)<s.Rational(1,2) else -1)
             for y in x])/q(3) for x in S]
assert len(P)==12 and len(S)==24 and U[0]==s.Matrix([-1,1,1])/q(3)
assert all(y.dot(x)==0 and y.dot(y)==1 for y,x in zip(U,S))
assert sum((y*x.T for y,x in zip(U,S)),s.zeros(3))==s.zeros(3)
V=[(x/radius).cross(y) for y,x in zip(U,S)]
assert sum((v*v.T for v in V),s.zeros(3))==8*s.eye(3)
print('PASS mean U projection of any linear acceleration equals zero.')
print('PASS V dyad average equals I/3 for azimuth test.')

# The five independent traceless quadratic functions on the secondary orbit.
# Including the constant gives rank six. Thus no genuine quadrupole can
# be constant at all secondaries, including axial P2 for any choice of axis.
x,y,z=s.symbols('x y z')
vars3=s.Matrix([x,y,z])
quad=s.Matrix([1,x*x-y*y,x*x-z*z,x*y,y*z,z*x])
def evaluate(expr,v):
    return expr.subs({x:v[0],y:v[1],z:v[2]})
assert s.Matrix.vstack(*(evaluate(quad,v).T for v in S)).rank()==6
# Homogeneous quartics restrict to the 1+5+9 harmonics of degrees 0,2,4.
polys=s.Matrix([x**i*y**j*z**(4-i-j) for i in range(5) for j in range(5-i)])
grad=polys.jacobian(vars3).T
J=s.Matrix.vstack(*[(s.eye(3)-v*v.T/v.dot(v))*evaluate(grad,v) for v in S])
assert J.rank()==14
print('PASS angular gradient rank 14 of 15 on all scalar even harmonics through 4.')

# The unique cubic degree-4 potential basis and its acceleration.
r2=vars3.dot(vars3)
C=sum(r**4 for r in vars3)-s.Rational(3,5)*r2**2
g=-s.Matrix([C.diff(t) for t in vars3])
assert sum(C.diff(t,2) for t in vars3).expand()==0
for v in P+S:
    force=evaluate(g,v)
    radial=force.dot(v)/v.dot(v)
    assert s.simplify(radial-s.Rational(2,5)*v.dot(v))==0
    tangent=force-radial*v
    if v in P:assert tangent==s.zeros(3,1)
    else:assert s.simplify(tangent-3*U[S.index(v)]/q(24))==s.zeros(3,1)
print('PASS cubic unit field gives secondary tangent 3/sqrt(24) and inward/radius = -2 r^2/5.')

def grav(x,h,cloud):
    return s.simplify(sum((x-y).dot(h)/((x-y).dot(x-y))**s.Rational(3,2)
                          for y in cloud if y!=x))
tangents=[];mismatch=[]
for cloud in (P,S):
    ap=grav(p,p,cloud)
    am=grav(m,m,cloud)/radius**2
    b=-grav(m,U[0],cloud)
    assert b.is_positive
    c=-q(24)*b/3
    diff=s.simplify(ap-am-c/10)
    assert diff.is_positive
    tangents.append(b)
    mismatch.append(diff)
print('Gravity tangent coefficients (1,mu)',*[s.N(a,16) for a in tangents])
print('Gravity tangent at mu=.1',s.N(tangents[0]+tangents[1]/10,16))
print('Azimuth RMS bound at mu=.1',s.N((tangents[0]+tangents[1]/10)/q(3),16))
print('Exterior 0,2,4 mismatch (1,mu,k,solar)',*[s.N(a,16) for a in mismatch+[1,1-1/radius**3]])
# Quadrupole radial potential coefficient f = Phi2 / r^2.
r=s.Symbol('r',positive=True)
h=s.Function('h')(r)
A=s.Function('A')(r)
B=s.Function('B')(r)
f=-s.Rational(4,5)*s.pi*(A/r**5+B)
df=f.diff(r).subs({A.diff(r):r**4*h,B.diff(r):-h/r})
assert s.simplify(df-4*s.pi*A/r**6)==0
print('PASS (Phi2/r^2) derivative is 4 pi G times the interior density moment divided by r^6.')
