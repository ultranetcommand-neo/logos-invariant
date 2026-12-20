"""Exact geometry checks for the 36-site single-axis rotation test."""
import itertools as it
import sympy as sp
if not __debug__:raise RuntimeError('Enable assertions')

def orbit(t):
    return [sp.Matrix(x)/sp.sqrt(8) for x in sorted({tuple(u*v for u,v in zip(sig,p))
            for p in it.permutations(t) for sig in it.product((-1,1),repeat=3)})]

P,S=orbit((2,2,0)),orbit((2,1,1))
L=sp.sqrt(3)*(3+2*sp.sqrt(2))
assert (len(P),len(S))==(12,24)
for arr,sq in ((P,1),(S,sp.Rational(3,4))):
    cov=sum((p*p.T for p in arr),sp.zeros(3))/len(arr)
    assert cov==sp.eye(3)*sq/3
unit=[x/x.norm() for x in P+S]
dots=set(sp.simplify(a.dot(b)) for a,b in it.combinations(unit,2))
assert max(dots,key=float)==sp.sqrt(3)/2
assert sp.sqrt(2)/L < sp.sin(sp.pi/12)
assert 2*L/9 > 1
print("Minimum angular separation (deg):",sp.acos(max(dots,key=float))*180/sp.pi)
print("Largest half-angle of light-cylinder cap (deg):",sp.N(180/sp.pi*sp.asin(sp.sqrt(2)/L)))
print("At least 34 sites outside the light cylinder for every material spin axis at Omega_latt.")
print("Primary RMS speed in units of c:",sp.N(2*L/3))
print("Secondary RMS speed in units of c:",sp.N(L/sp.sqrt(3)))
a,s=sp.symbols('a s',real=True)
# a is inward acceleration per radius. s is squared angular speed.
rho=sp.diag(s-a,s-a,-a)
expected=(a-2*s/3)**2+2*s**2/9
assert sp.expand(sp.trace(rho.T*rho)/3-expected)==0
print("Primary squared residual, divided by primary radius squared:",expected)
x=sp.symbols('M',real=True)
assert sp.integrate(sp.cos(4*x),(x,0,2*sp.pi))==0
print("Mean-anomaly average of cos(4 M): 0")
u=sp.Matrix(sp.symbols('u1 u2 u3',real=True))
q=u.dot(u)
four=sum(x**4 for x in u)
avg=sum((u.dot(p))**4 for p in P)/12
assert sp.expand(avg-q**2/4+four/12)==0
assert sp.expand(q**2/3-avg-(q**2+four)/12)==0
assert sp.expand(3*four-q**2-sum((a**2-b**2)**2 for a,b in it.combinations(u,2)))==0
print("For a unit spin axis the squared tangential residual in units Omega^4 Rmid^2 is at least 1/9.")
W=sp.Matrix([[0,-u[2],u[1]],[u[2],0,-u[0]],[-u[1],u[0],0]])
D=W*W-sp.trace(W*W)*sp.eye(3)/3
assert sp.expand(D-u*u.T+q*sp.eye(3)/3)==sp.zeros(3)
assert sp.expand(sp.trace(D.T*D)-2*q**2/3)==0
print("Squared Frobenius norm of the traceless symmetric rotation contribution is 2 |omega|^4 / 3.")
# At a pole where Z4 and its angular gradient both vanish, the normalized
# sum of fourth powers must be 3/5 as well as 1/j for j=1,2 or 3.
assert all(sp.Rational(1,j)!=sp.Rational(3,5) for j in (1,2,3))
print('A scalar rigid Z4 needs a zeroth or first azimuthal harmonic on every axis.')

# Exact integer frequency lock versus the displayed nonresonance condition.
n1,n2=sp.symbols('n_1 n_2',integer=True,positive=True)
assert sp.Matrix([n1,n2]).dot(sp.Matrix([n2,-n1]))==0
print('Two integer clock harmonics have an integer resonance vector (n2,-n1).')
y=sp.Symbol('y',positive=True)
rows=sp.Matrix([[1/y,0],[1/y**2,-1/y]])
assert rows.det()==-1/y**2
ell=sp.Symbol('ell',positive=True,integer=True)
assert sp.Matrix([[0,1],[-1,(2*ell+1)/y]]).det()==1
print('Sine and cosine coefficient pairs have nonzero determinant throughout the Bessel recurrence.')
# Necessary linear force on the spanning primary orbit. Decompose it into
# its smooth isotropic part and the remaining traceless quadratic potential.
rvec=sp.Matrix(sp.symbols('x y z',real=True))
phi2=-s*((u.dot(rvec))**2-q*rvec.dot(rvec)/3)/2
a2=-sp.Matrix([phi2.diff(v) for v in rvec])
assert sp.expand(a2-2*s*q*rvec/3-s*(W**2)*rvec)==sp.zeros(3,1)
assert sp.expand(sum(phi2.diff(v,2) for v in rvec))==0
print('Required linear traceless acceleration is omega^2 (u u^T - I/3) x for unit u.')
# Scalar illustration only. Azimuthal m=2 intensity for ell=2.
v=sp.Symbol('v',real=True)
assert sp.expand(sp.Rational(15,8)*(1-v*v)**2-1+sp.Rational(10,7)*sp.legendre(2,v)-sp.Rational(3,7)*sp.legendre(4,v))==0
print('Normalized angular intensity of scalar Y22 contains -10/7 P2 and 3/7 P4.')
