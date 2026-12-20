"""Exact example showing the background and linearized laws do not fix cubic action coefficients."""
if not __debug__:raise RuntimeError('Assertions required')
import sympy as s
e,b,A,y,c,x=s.symbols('epsilon beta A y c X',real=True)
d=s.symbols('d',real=True)
lam=s.symbols('lambda',real=True)
V=lam*x**3+b*x**4
assert all(V.diff(x,i).subs(x,0)==0 for i in range(3))
I0=s.Integer(6)
M=s.diag(0,4,1,1)
eta=s.diag(-1,1,1,1)
# Counterterm per unit V*, holding Q_cov fixed in the metric variation.
T=-V*eta+4*V.diff(x)*M/I0
T2=s.simplify(T.subs(x,e*A*c).diff(e,2).subs(e,0)/2)
assert T2==lam*A**2*c**2*s.diag(0,8,2,2)
P2=s.legendre(2,d);P4=s.legendre(4,d)
assert s.expand(8*d**2+2*(1-d**2)-4*(1+P2))==0
print('Bulk stress per unit V* and <X1^2>:',s.diag(0,8,2,2)*lam)
# Surface energy per unit sigma*, Y=R K-2, X scalar norm deviation
F=lam*x*x*y+b*(x*x+y*y)**2
assert all(F.diff(x,i).diff(y,j).subs({x:0,y:0})==0 for i in range(3) for j in range(3-i))
sq=s.expand(F.diff(y).subs({x:e*A*c*P2,y:0}).coeff(e,2).subs(c**2,s.Rational(1,2)))
assert s.simplify(sq-lam*A**2/2*(s.Rational(1,5)+s.Rational(2,7)*P2+s.Rational(18,35)*P4))==0
# Normal traction is -delta F/delta f with delta Y=-(Delta+2) f/R.
dp=s.diff((1-d**2)*sq.diff(d),d)+2*sq
coeff=[s.simplify((2*l+1)*s.integrate(dp*s.legendre(l,d),(d,-1,1))/2) for l in (0,2,4)]
assert coeff==[lam*A**2*i for i in [s.Rational(1,5),s.Rational(-4,7),s.Rational(-162,35)]]
print('Wall traction coefficients in units sigma*/R for X1=A cos(nu t) P2:',coeff)
