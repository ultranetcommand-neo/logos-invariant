"""Exact test for rational frequencies in the paired IT3 benchmark generators.

Python >=3.9 with NumPy.  Model is IT3_Feedback/model.py, eqs. in PAIRS.md.
Use per-unit-mass rows, related to mass normalized rows by a similarity.
A nonzero determinant for A^p - A in one prime reduction excludes all rational
frequencies i*r: i = sqrt(-1) is in F_p, and any such rational r must be
p-integral because A has p-integral entries and monic characteristic polynomial.
The calculation uses finite decimals in scales.py as exact rationals.
A is normalized in units of the spin rate. No rational frequency implies no
root-of-unity eigenvalue of exp(2*pi*t*A) for any nonzero rational t. This
excludes all nonzero linear intertwining maps to or from a finite-order
clock sampled at those times, for the eight particular benchmarks only.

For the certificate, all denominators in this algorithm are units at the
chosen reduction. Multiplying a putative rational frequency r=a/b by i,
clear b^108 from det(i*r*I-A)=0 before reducing. If p divides b the remaining
leading term (i*a)^108 is nonzero, a contradiction. Otherwise i*r reduces
into F_p. An eigenvector with that eigenvalue would be killed by A^p-A.
The square roots of -1 and of the distinct positive primes below generate
a multiquadratic field with independent sign choices. Reducing the roots
consistently therefore gives a valid specialization. A zero determinant
in one reduction is inconclusive. One nonzero value suffices per case.
"""
from itertools import permutations,product
import numpy as np
if not __debug__: raise RuntimeError('Run with assertions enabled.')

def orbit(t):
    return sorted({tuple(a*b for a,b in zip(u,v)) for u in permutations(t)
                   for v in product([-1,1], repeat=3)}, reverse=True)
X=np.array(orbit([2,2,0])+orbit([2,1,1]),dtype=np.int64)
neg=np.array([list(map(tuple,X)).index(tuple(-x)) for x in X])
pairs=np.where(np.arange(36)<neg)[0]
axes={'100':[1,0,0],'110':[1,1,0],'111':[1,1,1],'123':[1,2,3]}

def check(p):
    # All radicals are products of square roots of distinct primes listed below.
    # For the specified primes, every unreduced int64 intermediate is <10^14.
    assert p<40000 and all(p%t for t in range(2,int(p**.5)+1))
    primes=(2,3,5,7,11,13)
    roots={q:next(t for t in range(1,p) if (t*t-q)%p==0) for q in (-1,*primes)}
    def root(n):
        assert n>0
        x=1
        for q in primes:
            while n%q==0:
                x=x*roots[q]%p
                n//=q
        assert n==1
        return x
    def inv(t):
        return pow(int(t),-1,p)
    def eliminate(a):
        a=a.copy()%p
        d=1
        for k in range(len(a)):
            j=np.flatnonzero(a[k:,k])
            if not len(j):return 0,None
            if j[0]:
                a[[k,k+j[0]]]=a[[k+j[0],k]]
                d=-d
            d=d*int(a[k,k])%p
            a[k]=a[k]*inv(a[k,k])%p
            b=a[:,k].copy()
            b[k]=0
            a=(a-b[:,None]*a[k])%p
        return d,a
    def frobenius_det(A):
        # The power here is a matrix power, not entrywise.
        B=np.eye(len(A),dtype=np.int64)
        C=A
        n=p
        while n:
            if n%2:B=B@C%p
            n//=2
            C=C@C%p
        return eliminate(B-A)[0]
    I=np.eye(3,dtype=np.int64)
    def source(raw):
        n=int(raw@raw)
        d=raw*inv(root(8))%p
        u=pow(root(8)*inv(root(n))%p,3,p)
        return d*u%p, ((I-3*np.outer(raw,raw)*inv(n))%p)*u%p
    def basis(raw):
        x=raw*inv(root(8))%p
        a=x@x%p
        x2=x*x%p
        b=x2@x2%p
        x3=x2*x%p
        x4=x2*x2%p
        g4=((140*x3-84*a*x)%p)*inv(8)%p
        g6=((1386*(x4*x%p)-315*(2*x*b+4*a*x3)+540*(a*a%p)*x)%p)*inv(16)%p
        D=np.outer(x,x)%p
        E=np.outer(x,x3)%p
        h4=((np.diag(420*x2-84*a)-168*D)%p)*inv(8)%p
        h6=((np.diag(6930*x4-630*b-3780*a*x2+540*(a*a%p))
             -2520*(E+E.T)+2160*a*D)%p)*inv(16)%p
        return np.stack([-g4,-g6,2*inv(3)*x],axis=1)%p,h4,h6
    mass=[1]*12+[inv(10)]*24
    sun=(132712440041279419000%p)*10*inv(316*398600435507000)%p
    results={}
    for fixed in (0,1):
        F=[]; B=[]; H4=[]; H6=[]
        H=np.zeros((36,3,36,3),dtype=np.int64)
        for i,x in enumerate(X):
            f,h=source(x)
            f=f*(fixed*sun)%p
            H[i,:,i,:]=h*(fixed*sun)%p
            for j,y in enumerate(X):
                if i==j: continue
                v,w=source(x-y)
                f=(f+mass[j]*v)%p
                H[i,:,j,:]=-mass[j]*w%p
                H[i,:,i,:]=(H[i,:,i,:]+mass[j]*w)%p
            g,h4,h6=basis(x)
            F.extend(f); B.extend(g); H4.append(h4); H6.append(h6)
        B=np.array(B)
        _,sol=eliminate(np.c_[B,F][[0,36,37]])
        coeff=sol[:,-1]
        assert np.all((B@coeff-F)%p==0)
        a,b,w=coeff
        for i in range(36):
            H[i,:,i,:]=(H[i,:,i,:]+a*H4[i]+b*H6[i])%p
        H=H*inv(w)%p
        H=H.reshape(108,108)-np.eye(108,dtype=np.int64)*(2*inv(3)%p)
        rows=(3*pairs[:,None]+np.arange(3)).ravel()
        cols=(3*neg[pairs,None]+np.arange(3)).ravel()
        K=(H[rows][:,rows]+H[rows][:,cols])%p
        assert np.all((K-H[cols][:,rows]-H[cols][:,cols])%p==0)
        for key,u in axes.items():
            J=np.cross(u,I).T*inv(root(np.dot(u,u)))%p
            G=2*np.kron(np.eye(18,dtype=np.int64),J)
            A=np.block([[np.zeros_like(K),np.eye(54,dtype=np.int64)],[-K,-G]])%p
            results[fixed,key]=frobenius_det(A)
    return results
if __name__=='__main__':
    witnesses={}
    for p in (8089,8761,19009,28081):
        for k,d in check(p).items():
            if d: witnesses.setdefault(k,(p,d))
    assert len(witnesses)==8
    print('fixed_sun axis prime det_mod_prime')
    for k in sorted(witnesses):print(*k,*witnesses[k])
    print('PASS. None of these eight generators has a rational imaginary frequency.')
