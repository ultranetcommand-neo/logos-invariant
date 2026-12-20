"""Check the static g00 ansatz at the two Euclidean radii.
Enclose the coefficients by directed interval arithmetic. No amplitude search.
All H values are straight second derivatives per unit test mass.
"""
from itertools import permutations,product
from math import factorial
from mpmath import iv
from pathlib import Path
import json
if not __debug__: raise RuntimeError("Assertions required")
iv.dps=60
I=iv.mpf
q=iv.sqrt
def vec(v): return [I(x) for x in v]
def scale(v,r): return [x*r for x in v]
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def orbit(v):
    return sorted({tuple(a*b for a,b in zip(w,s)) for w in permutations(v)
                   for s in product((1,-1),repeat=3)},reverse=True)
PP=orbit((2,2,0)); SS=orbit((2,1,1))
r=q(3)/2
p=scale(vec(PP[0]),1/q(8))
m=scale(vec(SS[0]),1/q(6))
u=scale(vec([-1,1,1]),1/q(3))
z=vec([0,0,1])
w=2*iv.pi*103/(q(3)*(3+2*q(2))*q(I(3)/2))
axes=[vec(t) for t in ((1,0,0),(0,1,0),(0,0,1))]
body=[scale(vec([1,i,j]),1/q(3)) for i,j in product((1,-1),repeat=2)]
def L(l,x,d=0):
    out=I(0)
    for k in range(l//2+1):
        j=l-2*k
        if j<d:continue
        a=I((-1)**k*factorial(2*l-2*k))/(2**l*factorial(k)*factorial(l-k)*factorial(j-d))
        out+=a*(x**(j-d) if j>d else 1)
    return out
def jet(l,r,n,h,axes):
    # Unit speed angular path n cos(t)+h sin(t), independent radial variable.
    y=b=c=I(0)
    for a in axes:
        x=dot(n,a);v=dot(h,a)
        y+=L(l,x);b+=L(l,x,1)*v
        c+=L(l,x,2)*v*v-L(l,x,1)*x
    f=r**l*iv.cos(w*r)
    df=l*f/r-w*r**l*iv.sin(w*r)
    ddf=(l*(l-1)/r**2-w*w)*f-2*l*w*r**(l-1)*iv.sin(w*r)
    return df*y,f*b,f*c,ddf*y
def column(l):
    dirs=body if l<0 else axes
    a=jet(abs(l),I(1),p,z,dirs)
    b=jet(abs(l),r,m,u,dirs)
    # P angular second derivative plus radial slope gives straight z Hessian.
    return [a[0],b[0],b[1],a[2]+a[0],a[3],b[3]]
def grav(site,h,cloud):
    d=e=I(0)
    for other in cloud:
        if site==other:continue
        v=scale(vec([a-b for a,b in zip(site,other)]),1/q(8))
        d2=dot(v,v);a=dot(v,h)
        d+=a/(d2*q(d2))
        e+=(dot(h,h)-3*a*a/d2)/(d2*q(d2))
    return d,e
def gcol(cloud):
    dp,hp=grav(PP[0],p,cloud);ds,hs=grav(SS[0],m,cloud)
    return [dp,ds,grav(SS[0],scale(u,r),cloud)[0],grav(PP[0],z,cloud)[1],hp,hs]
def det(A):
    # Laplace expansion with only additions and products of bounded intervals.
    if len(A)==1:return A[0][0]
    return sum((-1)**i*a*det([row[:i]+row[i+1:] for row in A[1:]])
               for i,a in enumerate(A[0]))
sun=[I(1),1/r**2,0,1,-2,-2/r**3]
A=[sun]+[column(l) for l in [4,6,8,12,-12]]
D=det(A)
assert not (0 in D)
# Cramer's rule for A lambda = (1,0,0,0,0,0), rows are input columns.
lam=[(-1)**i*det([row[:i]+row[i+1:] for row in A[1:]])/D for i in range(6)]
for i,row in enumerate(A):assert int(i==0) in dot(lam,row)
geo=[-t for t in lam[3:]]
extras=[dot(lam,gcol(PP)),dot(lam,gcol(SS)),
        -dot(lam,vec([1,0,0,4,4,0])),-dot(lam,vec([0,0,0,0,0,2]))]
for num in geo+extras:assert num>I('0.001') and num.delta<I('1e-45')
assert geo[0]>I('.0664') and geo[1]>I('.00107') and geo[2]>I('.0273')
assert extras[0]>I('1.73') and extras[1]>I('4.40')
assert extras[2]<I('.249') and extras[3]<I('.055')
result={'w':str(w),'determinant':str(D),'elimination_weights':list(map(str,lam)),
        'curvature_weights_Pz_Pr_Sr':list(map(str,geo)),
        'extra_primary_secondary_bondP_bondS':list(map(str,extras)),
        'rows_solar_4_6_8_12axis_12diagonal':[[str(a) for a in row] for row in A]}
Path('metric_intervals.json').write_text(json.dumps(result,indent=2)+'\n')
print('H weights (Pz, Pr, Sr)',*[float(a.mid) for a in geo])
print('Right side = -solar -a -b*mu +c*k +d*k/mu. (a,b,c,d)',*[float(a.mid) for a in extras])
print('PASS static metric with positive solar mass excludes simultaneous minima, even with a free degree 8 in the same radial profile.')
