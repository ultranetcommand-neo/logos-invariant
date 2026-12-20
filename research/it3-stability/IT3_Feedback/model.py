"""36 point masses, a dynamic surface and five independent STF coordinates.
The numerical wall completions are controlled comparisons, not parameters inferred from IT3."""
import os
for k in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS'): os.environ[k]='1'
from itertools import permutations, product
from functools import lru_cache
import csv
import numpy as np
from scipy.linalg import block_diag
from scipy.special import spherical_in, sph_harm_y, roots_legendre
from scales import SOLAR, TIME, ROUT, C, LAMBDA
if not __debug__: raise RuntimeError('Enable Python assertions')
def orbit(p):
    return sorted({tuple(i*j for i,j in zip(t,signs)) for t in permutations(p)
                   for signs in product([-1,1],repeat=3)}, reverse=True)
X=np.array(orbit([2,2,0])+orbit([2,1,1]))/np.sqrt(8)
m=np.r_[np.ones(12),np.full(24,.1)]
R=np.sqrt(1.5)
inversion=np.argmin(np.linalg.norm(X[:,None]+X[None,:],axis=-1),axis=1)
A=np.where(inversion>np.arange(36))[0]
def sector(sign):
    return np.kron((np.eye(36)[A]+sign*np.eye(36)[inversion[A]]).T/np.sqrt(2),np.eye(3))
P=sector(1);O=sector(-1)
assert np.linalg.norm(X+X[inversion])==0
assert np.linalg.norm(P@P.T+O@O.T-np.eye(108))<1e-13
wb=2*np.pi*TIME/(24.545*1836.15267*86400)
delay=ROUT/C/TIME
r=np.linalg.norm(X,axis=1)
axes={'100':[1,0,0],'110':[1,1,0],'111':[1,1,1],'123':[1,2,3]}
def gyro(code):
    u=np.array(axes[code]);u=u/np.linalg.norm(u)
    return np.kron(np.eye(36),np.cross(u,np.eye(3)).T)
def grad(l,x):
    a=np.sum(x*x,axis=1,keepdims=True);b=np.sum(x**4,axis=1,keepdims=True)
    if l==4:return (140*x**3-84*a*x)/8
    if l==6:return (1386*x**5-315*(2*x*b+4*a*x**3)+540*a*a*x)/16
    raise ValueError(l)
def H(l):
    return block_diag(*np.stack([grad(l,X+1j*1e-20*v).imag/1e-20 for v in np.eye(3)],axis=2))
def tide(y):
    v=y@y
    return (np.eye(3)-3*np.outer(y,y)/v)/v**1.5
@lru_cache(None)
def condition(solar):
    sun=SOLAR if solar else 0
    acc=-sun*X/r[:,None]**3
    H0=np.zeros((36,3,36,3))
    for i,p in enumerate(X):
        H0[i,:,i,:]+=sun*tide(p)
        for j,q in enumerate(X):
            if i==j:continue
            d=p-q
            acc[i]-=m[j]*d/np.linalg.norm(d)**3
            h=tide(d)
            H0[i,:,i,:]+=m[j]*h
            H0[i,:,j,:]-=np.sqrt(m[i]*m[j])*h
    H0=H0.reshape(108,108)
    B=np.stack([-grad(4,X),-grad(6,X),2*X/3],axis=2).reshape(108,3)
    rows=[0,36,37]
    c4,c6,w=np.linalg.solve(B[rows],-acc.ravel()[rows])
    residual=np.linalg.norm(acc+(B@[c4,c6,w]).reshape(36,3),axis=1).max()
    assert w>0 and residual<1e-9
    c=(H0+c4*H(4)+c6*H(6))/w
    assert np.linalg.norm(P.T@c@O)<1e-11
    # Independent cross-check of the previous benchmark arrays used by the optional bounds.
    key='solar_gravity' if solar else 'gravity'
    with np.load('prior_matrices.npz') as a:
        assert np.allclose(a['x'],X) and np.max(abs(a[key+'_K']-H0))<1e-9
    with open('balance.csv') as f:
        row=next(q for q in csv.DictReader(f) if q['case']==key)
    assert max(abs(np.array([float(row[t]) for t in ['c4','c6','omega_squared']])-[c4,c6,w]))<1e-9
    return c-2*np.eye(108)/3,w,c4,c6,residual

# Real Y_lm orthonormal with <f>=integral(f)dOmega/(4 pi).
def real(Y,m):
    if m==0:return np.sqrt(4*np.pi)*Y.real
    return np.sqrt(8*np.pi)*(Y.real if m>0 else Y.imag)
def harmonics(n,ell,derivs=False):
    a=np.arccos(n[:,2]);b=np.arctan2(n[:,1],n[:,0])
    theta=np.c_[np.cos(a)*np.cos(b),np.cos(a)*np.sin(b),-np.sin(a)]
    phi=np.c_[-np.sin(b),np.cos(b),np.zeros(len(b))]
    out=[]
    for l in ell:
        for j in range(-l,l+1):
            if derivs:
                Y,t=sph_harm_y(l,abs(j),a,b,diff_n=1)
                h=l*Y[:,None]*n+t[:,0,None]*theta+t[:,1,None]*phi/np.sin(a[:,None])
                out.append(real(h,j))
            else:
                out.append(real(sph_harm_y(l,abs(j),a,b),j))
    return np.stack(out,axis=-1)
def surface_sites(x,ell):
    rho=np.linalg.norm(x,axis=1)
    ll=np.repeat(ell,[2*l+1 for l in ell])
    return harmonics(x/rho[:,None],ell)*(rho[:,None]/R)**ll/((2*ll+1)*R)
def dt(l):
    d=l+LAMBDA*spherical_in(l+1,LAMBDA)/spherical_in(l,LAMBDA)
    return d,(LAMBDA**2+l*(l+1)-d*(d+1))/(2*LAMBDA**2)
@lru_cache(None)
def maps(ell):
    ll=np.repeat(ell,[2*l+1 for l in ell])
    dy=harmonics(X/r[:,None],ell,True)
    F=dy*((r[:,None]/R)**ll/(r[:,None]*(2*ll+1)*R))[:,None,:]
    F[:,:,0]=0
    hh=1e-5
    num=np.stack([(surface_sites(X+hh*v,ell)-surface_sites(X-hh*v,ell))/(2*hh) for v in np.eye(3)],axis=1)
    assert abs(num-F).max()<2e-9
    B=(F*np.sqrt(m[:,None,None])).reshape(108,-1)
    # Check even and odd columns against both antipodal sectors.
    assert np.linalg.norm(P.T@B[:,ll%2==0])<1e-12
    assert np.linalg.norm(O.T@B[:,ll%2==1])<1e-12
    # unit STF field perturbations: all five real degree-two directions
    z,w=roots_legendre(20)
    p=np.arange(40)*2*np.pi/40
    w=np.repeat(w/80,40);z=np.repeat(z,40);p=np.tile(p,20)
    n=np.c_[np.sqrt(1-z*z)*np.cos(p),np.sqrt(1-z*z)*np.sin(p),z]
    Y=harmonics(n,ell);T=harmonics(n,[2])
    assert np.linalg.norm(Y.T@(w[:,None]*Y)-np.eye(len(ll)))<1e-11
    q0=3.5764*(n[:,0]**2-1/3)
    W=Y.T@((2*w*q0)[:,None]*T)
    assert np.linalg.norm(W[~np.isin(ll,[0,2,4])])<1e-11
    W[~np.isin(ll,[0,2,4])]=0
    D,add=np.array([dt(l) for l in ll]).T
    # b0 is the dimensionless breathing radius. It has no direct force on a site.
    D[0]=1;add[0]=0
    return ll,B,D,add,W
def completion(ell,w,law):
    ll,B,d,add,W=maps(ell)
    # g is a fraction of the positive-energy limit, tau sets the inverse frequency.
    # The same reference q0 is used in all cases. Only mixed allows b0-Q coupling.
    g,tau,mixed={'uncoupled_Q':(0.,1/wb,False),'pulse':(.5,1/wb,False),
                 'slow_mixed':(.5,1/np.sqrt(w),True)}[law]
    W=W.copy()
    if not mixed: W[0]=0
    A=g*W/np.linalg.norm(W/np.sqrt(d[:,None]),2)
    D=np.block([[np.diag(d),-A],[-A.T,np.eye(5)]])
    mass=np.r_[np.full(len(ll),tau*tau)+delay**2*add,np.full(5,tau*tau)]
    mass[0]=1/wb**2
    # physical M in model time. mass-coordinate y=sqrt(M)*b.
    B=np.c_[B,np.zeros((108,5))]
    assert np.linalg.eigvalsh(D)[0]>0
    return B,D,mass
def coupled(solar,axis,ell,law):
    K,w,*_=condition(solar);J=gyro(axis)
    B,D,M=completion(ell,w,law)
    L=B/(np.sqrt(M)*w)
    E=D/np.sqrt(np.outer(M,M))/w
    Kfull=np.block([[K,-L],[-L.T,E]])
    G=block_diag(2*J,np.zeros_like(E))
    return Kfull,G
def pencil(K,G):
    d=len(K)
    return np.block([[np.zeros_like(K),np.eye(d)],[-K,-G]])
