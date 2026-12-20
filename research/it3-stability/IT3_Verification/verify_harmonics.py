"""Reproduce the shell identity, spectral projections, critical points and torque signs.
Python 3.11+ and SymPy 1.14. Run without -O. No network or other data required.
"""
import itertools as it
from collections import Counter
import sympy as s
if not __debug__:
    raise RuntimeError("Run without -O")
R = s.Rational
u, v, t, z = s.symbols('u v t z')
mirror = {u:2*t-3*t*t, v:t*t*(1-2*t)}
m = R(1,6)
P = {u:R(1,4), v:0}
M = {u:R(1,4), v:R(1,54)}
degrees = [0,4,6,8,10,12]

def sphere_laplacian(F):
    # Chain rule on the unit sphere for u=sum x²y², v=x²y²z².
    return s.expand((4-20*u)*F.diff(u)+(2*u-42*v)*F.diff(v)
          +(4*u+12*v-16*u*u)*F.diff(u,2)+2*(8*v-24*u*v)*F.diff(u,v)
          +(4*u*v-36*v*v)*F.diff(v,2))

def project(F,k):
    G=F
    for j in degrees:
        if j!=k:
            G=s.expand((sphere_laplacian(G)+j*(j+1)*G)/(j*(j+1)-k*(k+1)))
    assert s.expand(sphere_laplacian(G)+k*(k+1)*G)==0
    return G

def mean(G):
    a,b,c=s.symbols('a b c')
    poly=G.subs({u:a*b+b*c+c*a,v:a*b*c}).as_poly(a,b,c)
    return s.factor(sum(d*s.prod(s.factorial2(2*x-1) for x in alpha)
                         /s.factorial2(2*sum(alpha)+1) for alpha,d in poly.terms()))

def Q(F):
    return s.factor((F.diff(u)+t*F.diff(v)).subs(mirror))

def measurements(F):
    fu,fv,q=F.diff(u),F.diff(v),Q(F)
    # Entries C and E below are valid at a stationary midpoint.
    return (q.subs(t,m),2*fu.subs({u:0,v:0}),-4*q.subs(t,R(1,3))/3,
            2*q.diff(t).subs(t,m)/9,-fv.subs(M)/3,-2*fu.subs(P),q.subs(t,R(1,2)),
            F.subs(M)-F.subs(P))

def geodesic_check(F,values):
    # Independent chain rule along n cos(theta)+h sin(theta), evaluated at 0.
    x,y,w=s.symbols('x y w')
    V=F.subs({u:x*x*y*y+y*y*w*w+w*w*x*x,v:x*x*y*y*w*w})
    grad=s.Matrix([V.diff(i) for i in (x,y,w)])
    H=s.hessian(V,(x,y,w))
    for k,(a,b) in enumerate([((1,0,0),(0,1,0)),((1,1,1),(0,1,-1)),
                    ((2,1,1),(-1,1,1)),((2,1,1),(0,1,-1)),
                    ((1,1,0),(1,-1,0)),((1,1,0),(0,0,1))]):
        n,h=s.Matrix(a).normalized(),s.Matrix(b).normalized()
        sub=dict(zip((x,y,w),n))
        g=grad.subs(sub)
        assert g==n*n.dot(g)
        assert h.dot(H.subs(sub)*h)-n.dot(g)==values[k+1]

def classify(F,added):
    L,A,B,C,E,J,W,gap=values=measurements(F)
    assert L==0 and max(A,B)<0 and min(C,E,J,W,gap)>0
    assert max(C,E)<min(J,W)
    assert all(s.sqrt(x).is_irrational for x in (C/E,J/W))
    geodesic_check(F,values)
    fields={k:project(F,k) for k in degrees}
    assert s.expand(sum(fields.values())-F)==0
    assert {k for k,G in fields.items() if k and G!=0}=={4,6,12}|set(added)
    power={k:mean(G*G) for k,G in fields.items() if k}
    assert power[4]>power[6]>max(power[8],power[10],power[12]) and power[12]>0
    fu,fv,q=F.diff(u),F.diff(v),Q(F)
    # Coordinate plane. The endpoints X and P are checked separately.
    edge=fu.subs(v,0)
    assert s.Poly(edge,u).count_roots(0,R(1,4))==0
    # Equal squares. The derivative is 2(1-3t)Q(t).
    assert s.Poly(q,t).count_roots(0,R(1,2))==1 and q.subs(t,m)==0
    # Nonzero distinct squares. The invariant coordinates are regular there.
    assert s.Poly(fv,v).degree()==1 and fv.diff(v).is_number
    line=s.solve(fv,v)[0]
    g=s.Poly(fu.subs(v,line),u)
    assert g.degree()==2 and g.count_roots(0,R(1,3))==1
    U,=[a for a in s.solve(g.as_expr(),u) if 0<a<R(1,3)]
    V=line.subs(u,U)
    D=s.factor(s.discriminant(z**3-z*z+U*z-V,z))
    det=s.simplify(s.hessian(F,(u,v)).det().subs({u:U,v:V}))
    # Distinct positive roots since sum=1, U>0, V>0 and D>0.
    assert V>0 and D>0 and det<0
    print("Added degrees",added)
    print("  F =",F)
    print("  X D M1 M2 P1 P2 gap =",*values[1:])
    print("  RMS 4 6 8 10 12 =",*(round(float(s.sqrt(power[k])),10) for k in degrees[1:]))
    print("  Edge derivative =",edge,"  Q =",q)
    print("  Saddle u,v =",U,V,"  discriminant,det =",D,det)
    print("  PASS 36 minima, 48 saddles in one orbit, 14 maxima")

# Exact normalizations of the two independent added modes.
H8=65*u*u-18*u-52*v+1
H10=187*u*u-3553*u*v-55*u+979*v+2
F8=-6*u-25*v+12*u*u+180*u*v-16*u**3-594*v*v
F10=-u-118*v+648*u*v-48*u**3-1512*v*v
# Trial 'origin' from logos-invariant at 601d0ab, verify.py, not an author fit.
F0=-R(1189,23184)*u-v+R(45,161)*u*u+R(144,23)*u*v-u**3-18*v*v
Fpair=F0-R(1,1000)*(H8+R(1260,2629)*H10)

def baseline():
    a,b,f,g=s.symbols('a b f g')
    G=a*u+b*v+(g-63*f)*u*u/161-(36*f+6*g)*u*v/23+f*u**3+g*v*v
    assert project(G,8)==project(G,10)==0
    # Four free coefficients span the nonconstant 4,6,12 subspace.
    A0=s.solve(Q(G).subs(t,m),a)[0]
    _,A,B,C,E,*_=measurements(G.subs(a,A0))
    assert s.expand(342*A+1305*B-258*C-1384*E)==0
    assert G.subs({a:-R(1189,23184),b:-1,f:-1,g:-18})==F0
    assert measurements(F0)[0]==0 and measurements(F0)[2]==R(125,1932)
    assert project(H8,8)==H8 and project(H10,10)==H10
    assert Q(H8).subs(t,m)==R(35,6) and Q(H10).subs(t,m)==-R(2629,216)
    for k in [4,6,12]:
        assert project(F0,k)==project(Fpair,k)
    assert project(F8,8)==s.expand(R(66,455)*H8)
    assert project(F10,10)==s.expand(-R(216,4301)*H10)
    print('PASS old obstruction, stationary pairing and preservation of 4, 6, 12')

def radius_and_torque():
    r,R0,w=s.symbols('r R0 w',positive=True)
    d2=lambda a:r*r+a*a-2*r*a*w
    assert s.simplify(d2(r*r/R0)-(r/R0)**2*d2(R0))==0
    assert s.simplify((r*r-R0*R0)/d2(R0)**R(3,2) -
               ((r-R0*w)-(R0/r)**2*(r-r*r*w/R0))*r/d2(R0)**R(3,2))==0
    rho=s.sqrt(3)/2
    inner=s.simplify(R(9,16)/rho)
    cap=s.sqrt(10)/(1+2*s.sqrt(2))
    assert inner==3*s.sqrt(3)/8 and inner<1/s.sqrt(2)<R(41,50)<cap<R(43,50)<rho
    q=s.symbols("q",positive=True)
    left=s.sqrt(1+2*q*q)/s.sqrt(2)
    right=s.sqrt(2)*s.sqrt(1+2*q*q)/(1+2*q)
    assert left.subs(q,R(1,2))==right.subs(q,R(1,2))==rho
    assert s.simplify(right.diff(q)/right-2*(q-1)/((1+2*q*q)*(1+2*q)))==0
    print("PASS inversion, radius bounds, Model F containment change")
    for p,expected in [((1,1,0),[-4,2,0]),((2,1,1),[4,-4,0,-4,4,0])]:
        cloud={tuple(x*y for x,y in zip(a,b)) for a in it.permutations(p)
                 for b in it.product((-1,1),repeat=3)}
        bins=Counter()
        for x,y,z0 in cloud:
            bins[2*x+y+z0]+=-x+y+z0
        assert max(bins)==len(expected) and bins[0]==0
        assert all(bins[k]==-bins[-k]==i for k,i in enumerate(expected,1))
        print("  orbit",len(cloud),"positive-dot transverse sums",expected)
    a,b,k=s.symbols('a b k',positive=True)
    h=(a-b*k)**(-R(3,2))-(a+b*k)**(-R(3,2))
    assert s.simplify(h.diff(k,2)-R(15,4)*b*b*((a-b*k)**(-R(7,2))-(a+b*k)**(-R(7,2))))==0
    print("PASS projection bins and convexity formula. See report for sign proof.")

if __name__=='__main__':
    radius_and_torque()
    baseline()
    for F,extra in [(F8,[8]),(F10,[10]),(Fpair,[8,10])]:
        classify(F,extra)
