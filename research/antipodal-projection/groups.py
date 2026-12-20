"""600-cell odd functions and 36-site shared displacements. Python standard library."""
from itertools import permutations,product
from collections import Counter
from math import factorial
def sgn(p):
    return (-1)**sum(x>y for i,x in enumerate(p) for y in p[i+1:])
def signs(n):return product((-1,1),repeat=n)
def neg(q):return tuple((-a,-b) for a,b in q)
def inv(v):return tuple(-x for x in v)
def sigma(a):return (a[0]+a[1],-a[1])
# exact doubled coordinates represented by a+b*phi
V={tuple((x,0) for x in v) for v in signs(4)}
for i,s in product(range(4),(-2,2)):
    V.add(tuple((s if j==i else 0,0) for j in range(4)))
for p in permutations(range(4)):
    if sgn(p)<0:continue
    for a,b,c in signs(3):
        z=[(0,0),(a,0),(0,b),(-c,c)]
        V.add(tuple(z[i] for i in p))
X={tuple(a*b for a,b in zip(s,p)) for z in [(2,2,0),(2,1,1)] for p in permutations(z) for s in signs(3)}
qv=sorted(q for q in V if q>neg(q))
xs=sorted(x for x in X if x>inv(x))
assert (len(qv),len(xs))==(60,18)
# Proper rotations of the cube are signed 3-coordinate permutations of determinant 1.
# A4 preserves both the physical embedding and the adjacency. The other coset
# needs coordinatewise golden conjugation and exchanges adjacency with its shadow.
def actions():
    for p in permutations(range(3)):
        for s in signs(3):
            if sgn(p)*s[0]*s[1]*s[2]!=1: continue
            def R(x):return tuple(s[i]*x[p[i]] for i in range(3))
            def T(q):
                if sgn(p)<0:q=tuple(map(sigma,q))
                return (q[0],)+tuple((s[i]*q[p[i]+1][0],s[i]*q[p[i]+1][1]) for i in range(3))
            assert {T(q) for q in V}==V and {R(x) for x in X}==X
            tr=sum(s[i] for i in range(3) if i==p[i])
            label={(1,3):'Id',(1,-1):'axis2',(1,0):'body3',(-1,-1):'edge2',(-1,1):'axis4'}[sgn(p),tr]
            A=[]; B=[]
            for q in qv:
                r=T(q);A.append((qv.index(max(r,neg(r))),1 if r>neg(r) else -1))
            for x in xs:
                i=xs.index(max(R(x),inv(R(x))))
                for j in range(3):
                    a=p.index(j)
                    B.append((3*i+a,s[a]))
            yield label,A,B
def trace(P):return sum(s for i,(j,s) in enumerate(P) if i==j)
def modrank(Z,p=1009):
    # Full rank mod p implies full column rank over the rationals.
    basis={}
    for row in Z:
        z=[v%p for v in row]
        for i in range(len(z)):
            if z[i]==0:continue
            if i not in basis:
                t=pow(z[i],-1,p)
                basis[i]=[v*t%p for v in z];break
            z=[(a-z[i]*b)%p for a,b in zip(z,basis[i])]
    return len(basis)
def sample(G):
    # A reproducible full-rank example, deliberately basis dependent.
    # Each signed orbital is one independent coefficient. Factorials are arbitrary.
    seen=set(); Z=[[0]*54 for _ in range(60)]; n=0
    for i,j in product(range(60),range(54)):
        if (i,j) in seen:continue
        orb={(A[i][0],B[j][0],A[i][1]*B[j][1]) for label,A,B in G}
        seen.update((r,c) for r,c,t in orb)
        if (i,j,-1) in orb:continue
        for r,c,t in orb:Z[r][c]=t*factorial(n+1)
        n+=1
    assert all(Z[r][c]==s*t*Z[i][j] for label,A,B in G for i,(r,s) in enumerate(A) for j,(c,t) in enumerate(B))
    d=sum(trace(A)*trace(B) for label,A,B in G)//len(G)
    assert n==d=={12:270,24:135}[len(G)]
    print('size',len(G),'independent maps',n,'example rank',modrank(Z))
    return Z
def verify_rotations():
    G = list(actions())
    H = [v for v in G if v[0] in ("Id", "axis2", "body3")]
    counts = Counter((name, trace(A), trace(B)) for name, A, B in G)
    assert counts == {("Id",60,54):1, ("axis2",0,-2):3, ("body3",3,0):8,
                      ("edge2",0,-4):6, ("axis4",2,0):6}
    for rotations in (H, G):
        Z = sample(rotations)
        assert modrank(Z) == 54
        # Flip the sign on rows whose scalar part is zero. This commutes with
        # the rotations, preserves injectivity and can change the image.
        signs = [1 if q[0] == (0,0) else -1 for q in qv]
        assert all(signs[i] == signs[r] for _,A,_ in rotations for i,(r,_) in enumerate(A))
        both = [row + [s*x for x in row] for row,s in zip(Z,signs)]
        joint = modrank(both)
        assert joint > 54
        print("Combined rank lower bound for two images", joint)

if __name__ == "__main__":
    if not __debug__: raise RuntimeError("Run with assertions enabled")
    verify_rotations()
