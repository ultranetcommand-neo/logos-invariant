"""Mirror inertia test on odd membrane modes. Needs prior_matrices.npz and balance.csv."""
import csv
import numpy as np
if not __debug__:
    raise RuntimeError('Enable assertions')
prior=np.load('prior_matrices.npz')
X=prior['x']
I=np.eye(3)
mass=np.repeat(np.r_[np.ones(12),np.full(24,0.1)],3)
def grad(l,x):
    r2=np.sum(x*x,axis=1,keepdims=True)
    r4=np.sum(x**4,axis=1,keepdims=True)
    if l==4:return (140*x**3-84*r2*x)/8
    if l==6:return (1386*x**5-315*(2*x*r4+4*r2*x**3)+540*r2*r2*x)/16
    raise ValueError(l)
def hess(l):
    H=np.stack([grad(l,X+1j*1e-20*v).imag/1e-20 for v in I],axis=2)
    return np.einsum('ij,ikl->ikjl',np.eye(36),H).reshape(108,108)
def permutation(O):
    p=np.argmin(np.linalg.norm(X[:,None]-(X@O.T)[None,:,:],axis=2),axis=1)
    assert np.max(abs(X-X[p]@O.T))<1e-12
    return p
inv=permutation(-I)
half=np.flatnonzero(inv>np.arange(36))
T=np.kron((np.eye(36)[half]+np.eye(36)[inv[half]])/np.sqrt(2),I)
def modes(l):
    # Generate harmonic polynomials by recursively integrating
    # dzz h = -(dxx+dyy)h, then take their mass-normalized gradients.
    for z in (0,1):
        for i in range(l-z+1):
            layer={(i,l-z-i,z):1.0}
            g=np.zeros_like(X)
            lap=np.zeros(36)
            while layer:
                nex={}
                for e,v in layer.items():
                    for j in range(3):
                        a=np.array(e)
                        if a[j]>0:
                            a[j]-=1
                            g[:,j]+=v*e[j]*np.prod(X**a,axis=1)
                        if e[j]>1:
                            a[j]-=1
                            b=v*e[j]*(e[j]-1)
                            lap+=b*np.prod(X**a,axis=1)
                            if j<2:
                                a[2]+=2
                                k=tuple(a)
                                nex[k]=nex.get(k,0)-b/(a[2]*(a[2]-1))
                layer=nex
            assert np.max(abs(lap))<1e-10
            yield T@(np.sqrt(mass)*g.ravel())
samples=np.stack([g for l in [1,3,5,7] for g in modes(l)],axis=1)
assert samples.shape==(54,36)
assert np.linalg.matrix_rank(samples)==36
def inertia(A):
    assert np.max(abs(A-A.T))<1e-10
    e=np.linalg.eigvalsh(A)
    gap=np.min(abs(e))
    assert gap>1e-6
    return int(sum(e<0)),gap
with open('balance.csv') as f:
    rows=list(csv.DictReader(f))
for case in ['gravity','solar_gravity']:
    it=next(d for d in rows if d['case']==case)
    K=(prior[case+'_K']+float(it['c4'])*hess(4)+float(it['c6'])*hess(6))/float(it['omega_squared'])-2*np.eye(108)/3
    E=T@K@T.T
    assert np.max(abs(E@T-T@K))<1e-10
    for label,n,axis in [('z=0',[0,0,1],[1,1,0]),('y=z',[0,1,-1],[1,1,1])]:
        n=np.array(n)/np.linalg.norm(n)
        O=I-2*np.outer(n,n)
        Q=T@np.kron(np.eye(36)[permutation(O)],O)@T.T
        assert np.max(abs(Q@Q-np.eye(54)))<1e-12
        assert np.max(abs(Q@E-E@Q))<1e-10
        for u in [axis,[1,0,0]]:
            J=np.kron(np.eye(18),np.cross(u,I).T)
            assert np.max(abs(Q@J+J@Q))<1e-12
        end=inertia(Q)[0]
        start,gap=inertia(Q@E)
        print(case,label,'initial',start,'asymptotic',end,'initial gap',gap)
        for l,N in [(3,10),(5,21),(7,36)]:
            B=samples[:,:N]
            Z=(B-Q@B)/2
            D,s,V=np.linalg.svd(Z,full_matrices=True)
            rank=sum(s>1e-10)
            assert s[rank-1]>1e-5 and s[rank]<1e-12
            W=D[:,rank:]
            assert np.max(abs(W.T@Z))<1e-11
            # All positive-signed corrections to Q E vanish on these columns.
            count,margin=inertia(W.T@Q@E@W)
            print('  cutoff',l,'restricted count',count,'excess',count-end,'rank',rank,'gap',margin)
            if label=='z=0' and l<=5:assert count>end
            if case=='solar_gravity':assert count>end
