"""Certified sites in the full (untruncated) angular point potential.
All underlying expressions are algebraic. Signs use outward interval arithmetic.
Only the condensed summaries are rounded. See README for the sign-change argument.
"""
from collections import defaultdict
from itertools import combinations
from pathlib import Path
import sys, json
import mpmath as mp
import sympy as S
from verify import R, root, z, node_tests
from sources import cloud
if not __debug__:raise RuntimeError('Assertions must be enabled.')
iv=mp.iv
iv.dps=38
def enc(x):
    if x.is_Rational:return iv.mpf(int(x.p))/int(x.q)
    if x.is_Add:return sum(enc(y) for y in x.args)
    if x.is_Mul:
        y=iv.mpf(1)
        for term in x.args:y*=enc(term)
        return y
    if x.is_Pow and x.exp==R(1,2):return iv.sqrt(enc(x.base))
    raise TypeError(x)
def brief(x):
    assert x.delta < iv.mpf('1e-18')
    return round(float(x.mid),11)

def setup(p):
    O=S.Integer(0)
    I=S.Integer(1)
    a=root(1-2*p)
    b=root(p)
    N=[(I,O,O),(I/root(3),)*3,(I/root(2),I/root(2),O),(a,b,b)]
    T=[[(O,I,O)],[(O,I/root(2),-I/root(2))],
       [(I/root(2),-I/root(2),O),(O,O,I)],
       [(-root(2)*b,a/root(2),a/root(2)),(O,I/root(2),-I/root(2))]]
    sigma=root(3)/2
    r=R(3,4)
    P,Q=cloud(R(1,2)),cloud(p)
    radicands=set()
    entries=[]
    for j,(n,tangents) in enumerate(zip(N,T)):
        n=S.Matrix(n)
        for tau in tangents:
            tau=S.Matrix(tau)
            assert n.dot(tau)==0 and n.dot(n)==tau.dot(tau)==1
            components=[]
            for L,rho in [(P,I),(Q,sigma)]:
                data=[]
                for point in L:
                    v=rho*S.Matrix(point)
                    w=(r*n.dot(v)).expand()
                    h=(r*tau.dot(v)).expand()
                    d=(r*r+rho*rho-2*w).expand()
                    if j>=2:radicands.add(d)
                    data.append((d,enc(d),enc(w),enc(h)))
                components.append(data)
            entries.append(components)
    return entries,radicands

def compute(entries,flipped=None):
    # On n(theta)=n cos(theta)+tau sin(theta), use the first two derivatives of -1/distance.
    def terms(data):
        E,G,H=[iv.mpf(0) for _ in range(3)]
        for key,d,w,h in data:
            inv=(-1 if key==flipped else 1)/iv.sqrt(d)
            E-=inv
            G-=h*inv/d
            H+=inv*(w/d-3*h*h/(d*d))
        return E,G,H
    A=[terms(j) for j,k in entries]
    B=[terms(k) for j,k in entries]
    assert abs(B[4][1])>0
    m=-A[4][1]/B[4][1]
    values=[[a+m*b for a,b in zip(j,k)] for j,k in zip(A,B)]
    H=[v[2] for v in values]
    assert abs(H[3])>0 and abs(H[5])>0
    return (m,H,values[4][0]-values[2][0],[H[2]/H[3],H[4]/H[5]])

def flip_check(distances,chosen,prime):
    # Only the roots appearing in the well Hessians and mass ratio matter.
    # K=Q(sqrt(2),sqrt(3),sqrt(5)) is unramified outside 2,3,5.
    assert S.isprime(prime) and prime>5 and chosen in distances
    for d in distances:
        poly=S.Poly(S.minpoly(d))
        assert int(poly.LC())%prime
        val=abs(int(poly.TC()))
        if d==chosen:
            assert val%prime==0 and val%(prime*prime)!=0
        elif val%prime==0:
            # The only other possible factor is the opposite quadratic conjugate.
            # Its sum with d is a local unit. It cannot vanish at the same prime.
            assert d+chosen==R(21,8) and prime not in (3,7)
    return 'odd valuation established'

def power_test(p,m):
    P,Q=cloud(R(1,2)),cloud(p)
    r=enc(R(3,4)); sigma=enc(root(3)/2)
    # Sum P_l over all pairs. Every member of an orbit has the same row sum.
    table=[]
    for a,b in [(P,P),(P,Q),(Q,Q)]:
        dist=defaultdict(int)
        for w in b:
            dist[(S.Matrix(a[0]).dot(S.Matrix(w))).expand()]+=len(a)
        table.append([(enc(k),v) for k,v in dist.items()])
    def leg(d,x):
        a=iv.mpf(1); b=x
        for i in range(1,d):a,b=b,((2*i+1)*x*b-i*a)/(i+1)
        return b
    rms={}
    for l in range(4,43,2):
        A,B,C=[sum(k*leg(l,x) for x,k in dist) for dist in table]
        weight=m/sigma**(l+1)
        value=r**(2*l)*(A+2*weight*B+weight**2*C)/(2*l+1)
        assert value>0
        rms[l]=iv.sqrt(value)
    assert rms[4]>rms[6]>rms[12]>0
    assert all(v<rms[6] for l,v in rms.items() if l>=8)
    # Minkowski bound from the norm of a single zonal Legendre polynomial.
    bound=(12*r**44+24*m/sigma*(r/sigma)**44)/iv.sqrt(89)
    assert bound<rms[6]
    return {str(l):brief(rms[l]) for l in range(4,17,2)},brief(bound)

def check(p,prime):
    entries,dist=setup(p)
    m,H,gap,sq=compute(entries)
    assert 0<m<1 and gap>0 and H[0]<0 and H[1]<0 and min(H[2:])>0
    flips=[]
    for i,(key,l) in enumerate([(R(37,16),37),(R(21,16)+3*root(3)*p/4,prime)]):
        flip_check(dist,key,l)
        new=compute(entries,key)[-1][i]
        assert abs(new-sq[i])>0
        flips.append(dict(prime=l,distance_squared=str(key),original=brief(sq[i]),conjugate=brief(new)))
    rms,tail=power_test(p,m)
    return dict(t=str(p),radius='3/4',secondary_radius='sqrt(3)/2',secondary_per_site=brief(m),
                hessian_axis_diagonal_primary2_secondary2=list(map(brief,H)),
                secondary_minus_primary=brief(gap),frequency_ratio_squared_checks=flips,
                rms=rms,tail_bound_from_degree_44=tail,geometry=node_tests(p))
if __name__=='__main__':
    result={'F':check(R(2,5),1033),'G':check(R(5,12),61)}
    # Comparison at the published t=1/6. A positive mass cannot make it stationary here.
    ref=setup(R(1,6))[0]
    m=compute(ref)[0]
    assert m<0
    result['midpoint_stationarity_mass_ratio_at_same_radius']=brief(m)
    text=json.dumps(result,indent=2,sort_keys=True,default=str)+'\n'
    if '--verify' in sys.argv:
        assert text==Path(__file__).with_name('full.json').read_text()
        print('PASS  Full potential, angular minima, irrationality witnesses, multipoles and reference.')
    else:print(text,end='')
