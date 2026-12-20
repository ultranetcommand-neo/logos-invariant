"""Verify a stationary-site curvature identity for the static oscillating multipole ansatz."""
import itertools, math
from mpmath import iv
iv.dps=40
I=iv.mpf
def dot(v,h):
    return sum(t*x for t,x in zip(v,h))
def vec(v,norm2=None):
    return tuple(I(x)/iv.sqrt(norm2 or dot(v,v)) for x in v)
P=vec((1,1,0))
S=vec((2,1,1),8)
sr=vec((2,1,1))
su=vec((-1,1,1))
pz=(I(0),I(0),I(1))
w=2*iv.pi*103/(iv.sqrt(3)*(3+2*iv.sqrt(2))*iv.sqrt(I(3)/2))
axes=[vec(x) for x in [(1,0,0),(0,1,0),(0,0,1)]]
diags=[vec((1,i,j)) for i,j in itertools.product([-1,1],repeat=2)]
jets=[(P,P,1),(S,sr,1),(S,su,1),(P,pz,2),(P,P,2),(S,sr,2)]
def calc(l,x,v,k):
    r=iv.sqrt(dot(x,x))
    a=dot(x,v)
    if not l:
        return a/r**3 if k==1 else 1/r**3-3*a*a/r**5
    # Homogeneous polynomial times cos(w r), differentiated along x+t v.
    H=J=K=I(0)
    d=abs(l)
    for t in diags if l<0 else axes:
        b=dot(x,t)
        c=dot(v,t)
        for j in range(d//2+1):
            m=d-2*j
            p=2*j
            u=I((-1)**j*math.comb(d,j)*math.comb(2*d-2*j,d))/2**d
            H+=u*b**m*r**p
            J+=u*b**m*p*r**(p-2)*a
            K+=u*b**m*p*(r**(p-2)+(p-2)*a*a*r**(p-4))
            if m>=2:
                J+=u*m*b**(m-1)*c*r**p
                K+=u*(m*(m-1)*b**(m-2)*c*c*r**p+2*m*c*b**(m-1)*p*a*r**(p-2))
    F=iv.cos(w*r)
    G=-w*iv.sin(w*r)*a/r
    L=-w*w*F*a*a/r**2-w*iv.sin(w*r)*(1/r-a*a/r**3)
    return F*J+H*G if k==1 else F*K+2*G*J+L*H
def solve(M,rhs):
    a=[row+[I(b)] for row,b in zip(M,rhs)]
    for i in range(len(M)):
        p=a[i][i]
        assert abs(p)>0
        a[i]=[x/p for x in a[i]]
        for j in range(len(M)):
            if j!=i:
                u=a[j][i]
                a[j]=[x-u*y for x,y in zip(a[j],a[i])]
    return [row[-1] for row in a]
M=[[calc(l,*d) for d in jets] for l in (0,4,6,8,12,-12)]
W=solve(M,[-1,0,0,0,0,0])
assert all(x>0 for x in W[3:])
print('w',w)
for h in W: print(h)
def orb(v):
    return [vec(p,8) for p in sorted({tuple(x*y for x,y in zip(a,b)) for a in itertools.permutations(v) for b in itertools.product([-1,1],repeat=3)},reverse=True)]
def pairs(cl,x,v,k):
    total=I(0)
    for y in cl:
        d=tuple(a-b for a,b in zip(x,y))
        if dot(d,d)<I('1e-20'):continue   # same integer-coordinate site only
        total += calc(0,d,v,k)
    return total
for cl in [orb((2,2,0)),orb((2,1,1))]:
    c=dot(W,[pairs(cl,*d) for d in jets])
    assert c<0
    print('pair-gravity coefficient',c)
print('spring k coefficient',W[0]+4*(W[3]+W[4]))
print('spring k/mu coefficient',2*W[5])
