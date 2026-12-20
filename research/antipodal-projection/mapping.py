"""Numerical and matrix replay using the original IT³ benchmark implementation."""
import os
import sys
import csv
import math
from pathlib import Path
from groups import qv,neg,modrank
from check import dot,mul

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
HERE = Path(__file__).resolve().parent
MODEL = HERE.parent / "it3-stability" / "IT3_Feedback"
sys.path.insert(0,str(MODEL))
os.chdir(MODEL)  # model.condition uses relative paths for its reference data
from model import np, P, O, inversion, maps, gyro, condition, axes, pencil

I=lambda n:np.eye(n,dtype=int)
V=qv+list(map(neg,qv))
g=((0,-1),(0,0),(1,0),(-1,1))
h=((1,0),)*4
U=I(120)[:,[V.index(mul(mul(g,v),h)) for v in V]]
S=np.roll(I(120),60,axis=0)
R=np.c_[I(60),I(60)]
N=np.array([[2*a+b for w in V for a,b in [dot(v,w)]] for v in V])
eq=np.array_equal
assert eq(N@N,120*N) and np.trace(N)==960 and eq(S@N,-N) and eq(U@N,N@U)
assert eq(U.T@U,I(120)) and eq(np.linalg.matrix_power(U,15),S)
assert eq(R.T@R,I(120)+S) and not (R@N).any()
assert all(np.trace(np.linalg.matrix_power(U,k))==0 for k in range(1,30))
J=-np.kron(I(36)[inversion],I(3))
p=np.rint(P*np.sqrt(2)).astype(int)
d=np.rint(O.T*np.sqrt(2)).astype(int)
assert eq(d.T@d,I(108)+J) and eq(J@p,-p)
for offset in (0,6):
    H=I(60)[:,offset:offset+54]
    T=np.vstack((H@((p.T+d)//2),H@((d-p.T)//2)))
    assert eq(S@T,T@J) and eq(T.T@T,I(108)) and eq(R@T,H@d)
    assert not (R@T@p).any() and modrank((N@T@p).tolist())==8
print('IAM clock and both embeddings passed. Ray nullity 60, E nullity 112. E retains 8 of 54 in each example.')
ll,B,*_=maps(tuple(range(9)))
even=B[:,ll%2==0]
assert np.linalg.norm(even.T@P)<1e-12
with (HERE/'modes.csv').open(newline='') as f:
    ref = list(csv.reader(f))[1:]
assert len(ref) == 8
for sun in (0,1):
    K=condition(sun)[0]
    for ax in axes:
        G=2*gyro(ax)
        assert max(np.linalg.norm(P.T@M@O) for M in (K,G))<1e-11
        F=pencil(P.T@K@P,P.T@G@P)
        Z=pencil(O.T@K@O,O.T@G@O)
        Y=np.c_[even.T@O,np.zeros((even.shape[1],54))]
        obs=np.vstack([Y,Y@Z,Y@Z@Z])
        ranks=[]
        for k in (1,2,3):
            s=np.linalg.svd(obs[:k*len(Y)],compute_uv=False)
            ranks.append(int(sum(s>1e-10*s[0])))
        assert ranks==[44,88,108] and s[-1]/s[0]>1e-4
        z=np.linalg.eigvals(F)
        a,b,c=[(-1)**k*np.trace(np.linalg.matrix_power(F,2*k))/2 for k in (1,2,3)]
        gap=b*b-a*c
        growing=int(sum(z.real>1e-7))
        assert gap>4608 and growing>0
        print(sun,ax,growing,ranks,'persistent nullity',216-ranks[-1])
        expected = ref.pop(0)
        assert expected[:3] == [str(sun),ax,str(growing)]
        for new,old in zip([max(z.real),gap,*ranks,s[-1]/s[0]],expected[3:],strict=True):
            assert math.isclose(new,float(old),rel_tol=1e-7,abs_tol=1e-12)
assert not ref
