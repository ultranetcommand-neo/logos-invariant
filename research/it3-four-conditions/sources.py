"""Point-source challenge. Same radius and projection for every layout.
The secondary mass is solved separately for angular stationarity."""
import json, sys
from pathlib import Path
import sympy as S
from verify import (a,b,f,g,s,u,v,t,z,H4,H6,H12,F,fu,fv,C4,C6,curve,perms,
                    harmonics,node_tests,local_tests,q,R,root)
if not __debug__:
    raise RuntimeError("Assertions must be enabled.")

radius2=R(9,20)
sigma2=R(3,4)

def source_projection(p,norms):
    # Per unit total mass for one normalized orbit. The addition theorem gives
    # <mean_i P_l(n_i.x), H_l(x)> = H_l(n_0)/(2*l+1) for any invariant H_l.
    # Divide by its norm squared or use the inverse Gram matrix at degree 12.
    def evaluate(expr):
        return expr.subs(s,1).subs(curve).subs(t,p)
    gram=S.hessian(norms[2],(f,g))/2
    h12=gram.inv()*S.Matrix([evaluate(H12.diff(d)) for d in (f,g)])/25
    return -S.Matrix([evaluate(H4)/(9*norms[0]),evaluate(H6)/(13*norms[1]),*h12])

def cloud(p):
    return perms((root(1-2*p),root(p),root(p)))

def raw_slope(p,mass):
    # Differentiate the full attractive point potential in the tangent direction
    # U=(-sqrt(2p),sqrt((1-2p)/2),sqrt((1-2p)/2)) on the same observation sphere.
    # The sources are fixed. Enclose the slope with interval arithmetic.
    r=root(radius2)
    N=S.Matrix([root(1-2*p),root(p),root(p)])
    U=S.Matrix([-root(2*p),root((1-2*p)/2),root((1-2*p)/2)])
    assert N.dot(U)==0 and N.dot(N)==1 and U.dot(U)==1
    terms=[]
    for par,R0,w in [(R(1,2),S.Integer(1),R(1,12)),(p,root(sigma2),mass/12)]:
        for direction in cloud(par):
            y=S.Matrix(direction)
            d2=radius2+R0**2-2*r*R0*N.dot(y)
            terms.append(-w*r*R0*U.dot(y)/(d2*root(d2)))
    import mpmath as mp
    mp.iv.dps=35
    def interval(expr):
        if expr.is_Rational:return mp.iv.mpf(int(expr.p))/int(expr.q)
        if expr.is_Add:return sum(interval(x) for x in expr.args)
        if expr.is_Mul:
            y=mp.iv.mpf(1)
            for x in expr.args:y*=interval(x)
            return y
        if expr.is_Pow and expr.exp.is_Rational:
            e=expr.exp
            assert e.q in (1,2)
            y=interval(expr.base)
            if e.q==2:y=mp.iv.sqrt(y)
            return y**int(e.p)
        raise TypeError(expr)
    slope=sum(interval(x) for x in terms)
    assert slope>0 or slope<0
    return str(slope)

def one(p,norms):
    # Primary total mass=1. Secondary mass per site is mu times each primary.
    # m=2*mu/sigma absorbs the inverse-distance prefactor for the outer orbit
    # of the source expansion. Drop a common factor r^4 from the angular potential.
    w0=source_projection(R(1,2),norms)
    ws=source_projection(p,norms)
    degrees=(4,6,12,12)
    primary=S.Matrix([r*radius2**((l-4)//2) for l,r in zip(degrees,w0)])
    secondary=S.Matrix([r*radius2**((l-4)//2)/sigma2**(l//2) for l,r in zip(degrees,ws)])
    change=S.Matrix([C4,C6,f,g]).jacobian([a,b,f,g]).inv()
    derivative=S.Matrix([q]).jacobian([a,b,f,g]).subs(t,p)*change
    m=-(derivative*primary)[0]/(derivative*secondary)[0]
    mu=m*root(sigma2)/2
    assert 0<mu<1
    dd=dict(zip((a,b,f,g),change*(primary+m*secondary)))
    assert q.subs(dd).subs(t,p)==0
    # Check the projection a second way, by direct summation and the Legendre
    # addition formula at independent directions sufficient to span each subspace.
    samples=[S.Matrix([1,0,0]),S.Matrix([1,1,1])/root(3)]
    mat=[]
    for probe in samples:
        u0=sum(probe[i]**2*probe[(i+1)%3]**2 for i in range(3))
        v0=S.prod(probe)**2
        point={s:1,u:u0,v:v0}
        mat.append([H12.diff(c).subs(point) for c in (f,g)])
        for l,form in zip((4,6,12),(C4*H4,C6*H6,H12)):
            W=S.legendre(l,z)
            value=0
            for par,r2,w in [(R(1,2),S.Integer(1),1),(p,sigma2,m)]:
                directions=cloud(par)
                value-=w*radius2**((l-4)//2)/r2**(l//2)*sum(
                    W.subs(z,probe.dot(S.Matrix(y))) for y in directions)/len(directions)
            assert S.simplify(value-form.subs(dd).subs(point))==0
    assert S.Matrix(mat).det()!=0
    slope=raw_slope(p,mu)
    tests=dict(mass_ratio=mu,mass_ratio_decimal=float(mu),full_angular_slope=slope,
               observation_radius_squared=radius2,secondary_radius_squared=sigma2)
    if p==R(1,6):
        split=(-4*t*(1-3*t)*fv.subs(curve)).subs(dd).subs(t,p)
        meridian=(4*t*(1-2*t)*(1-3*t)*q.diff(t)).subs(dd).subs(t,p)
        assert split<0<meridian
        return dict(**tests,**node_tests(p),secondary_hessian=[split,meridian],type='saddle')
    rec=local_tests(p,dd,norms)
    # Symmetry axes: all maxima. Each mirror with two equal squares has
    # only the specified secondary minimum in its open parameter interval.
    axis=2*dd[a]
    diag=-R(4,3)*q.subs(dd).subs(t,R(1,3))
    assert axis<0 and diag<0
    line=S.Poly(q.subs(dd),t)
    assert line.count_roots(0,R(1,2))==1
    # At zero-coordinate stationary points the two curvatures have signs
    # sign(Fuu) and sign(Fv). Each admissible root represents 24 sites.
    edge=S.Poly(fu.subs(dd).subs(v,0),u)
    assert edge.degree()==2 and edge.count_roots(0,R(1,4))==2
    roots=S.solve(edge.as_expr(),u)
    assert len(roots)==2 and all(0<w<R(1,4) for w in roots)
    for w in roots:
        assert S.simplify((edge.diff().as_expr()*fv.subs(dd).subs(v,0)).subs(u,w))<0
    # Interior sites would require 0<u<1/3 and v>0.
    U=S.solve(fv.subs(dd),v)[0]
    I=S.Poly(fu.subs(dd).subs(v,U),u)
    assert I.degree()==2 and I.count_roots(0,R(1,3))==1
    J=[w for w in S.solve(I.as_expr(),u) if 0<w<R(1,3)]
    assert len(J)==1 and U.subs(u,J[0])<0
    rec.update(**tests,axis_curvature=axis,diagonal_curvature=diag,edge_roots=roots,
               rejected_uv=[J[0],U.subs(u,J[0])],equal_coordinate_polynomial=line.as_expr(),
               critical_counts=dict(minima=36,saddles=48,maxima=14),saddle_orbits=[24,24])
    return rec

if __name__=='__main__':
    norms=harmonics()
    data={name:one(T,norms) for name,T in [('Midpoints',R(1,6)),('D',R(1,50)),('E',R(2,125))]}
    text=json.dumps(data,indent=2,sort_keys=True,default=str)+'\n'
    if '--verify' in sys.argv:
        assert text==Path(__file__).with_name('sources.json').read_text()
        print('PASS  Projected positive mass models, reference saddle, full potential residuals.')
    else:
        print(text,end='')
