"""Vertical-line exclusion test for arbitrarily many inertial wall modes.
Run in IT3_Membrane directory or with prior_matrices.npz and balance.csv.
Numerical singular values, analytic interval control, floating point (not interval arithmetic).
"""
import os
for k in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS']:os.environ[k]='1'
from pathlib import Path
import csv,numpy as np
from scipy.linalg import block_diag
from scipy.special import eval_legendre,eval_jacobi
p=np.load('prior_matrices.npz')
X=p['x']
m=np.r_[np.ones(12),np.full(24,.1)]
I=np.eye(108)
r=np.linalg.norm(X,axis=1)
R=np.sqrt(1.5)
def kernel(L):
    # mixed Hessian of sum_l (rs/R^2)^l P_l(c) / [(2l+1) R^2]
    # times sqrt(m_i m_j). All nonconstant wall degrees included.
    n=X/r[:,None]
    u=n[:,None,:,None]
    v=n[None,:,:,None]
    c=np.clip(n@n.T,-1,1)[:,:,None,None]
    rs=(r[:,None]*r[None,:])[:,:,None,None]
    ms=np.sqrt(m[:,None]*m[None,:])[:,:,None,None]
    outer=lambda x,y:x*y.swapaxes(-1,-2)
    a=v-c*u;b=u-c*v
    f=outer(u,v)
    g=outer(a,v)+outer(u,b)
    h=outer(a,b)
    j=np.eye(3)-outer(u,u)-outer(v,v)+c*f
    sums=np.zeros((36,36,3,3))
    for l in range(1,L+1):
        P=eval_legendre(l,c)
        D=(l+1)/2*eval_jacobi(l-1,1,1,c)
        E=(l+1)*(l+2)/4*eval_jacobi(l-2,2,2,c) if l>=2 else 0
        q=ms*(rs/R**2)**(l-1)/(R**4*(2*l+1))
        block=q*(l*l*P*f+D*(l*g+j)+E*h)
        sums+=block
        assert np.min(np.linalg.eigvalsh(block.transpose(0,2,1,3).reshape(108,108)))>-1e-10
    t=(r/R)**2
    rem=np.sum(m/R**4*t**L*((L+1)-L*t)/(1-t)**2)
    G=sums.transpose(0,2,1,3).reshape(108,108)
    assert abs(np.trace(G)+rem-np.sum(m/(R**2-r**2)**2))<1e-9
    print('Flat kernel trace, omitted trace, norm',np.trace(G),rem,np.linalg.norm(G,2))
    return (G+G.T)/2+(rem+1e-10)*I
def H(l):
    def grad(x):
        a=np.sum(x*x,axis=1,keepdims=True);b=np.sum(x**4,axis=1,keepdims=True)
        if l==4:return (140*x**3-84*a*x)/8
        if l==6:return (1386*x**5-315*(2*x*b+4*a*x**3)+540*a*a*x)/16
    g=np.stack([grad(X+1j*1e-20*v).imag/1e-20 for v in np.eye(3)],axis=2)
    return block_diag(*g)
def bound(K,J,L,x):
    # Every point on the vertical line segment x+i[0,1] is bounded
    # by a midpoint resolvent and a matrix Neumann series.
    pending=[(0.,1.)]
    boxes=0; worst=0.
    while pending:
        lo,hi=pending.pop()
        h=(hi-lo)*.5
        z=x+1j*(lo+h)
        delta=h*(2*abs(z)+2+h)
        P=z*z*I+2*z*J+K
        U=np.linalg.inv(P)
        assert np.linalg.norm(P@U-I,'fro')<1e-10
        d=delta*np.linalg.norm(U,2)
        if d<.65:
            b=np.linalg.norm(L.T@U@L,2)+delta*np.linalg.norm(L.T@U,2)*np.linalg.norm(U@L,2)/(1-d)
            worst=max(worst,b)
            boxes+=1
        else:
            assert h>1e-5
            pending.extend([(lo,lo+h),(lo+h,hi)])
    return worst,boxes
if __name__=='__main__':
 G=kernel(64)
 basis={'100':[1,0,0],'110':[1,1,0],'111':[1,1,1],'123':[1,2,3]}
 cuts={'gravity':[1.57,1.97,1.81,1.89],'solar_gravity':[1.17,1.25,1.33,1.33]}
 with open('balance.csv') as fp:
    data=list(csv.DictReader(fp))
 for case,xx in cuts.items():
    item=next(z for z in data if z['case']==case)
    c4,c6,w=(float(item[a]) for a in ['c4','c6','omega_squared'])
    K=(p[case+'_K']+c4*H(4)+c6*H(6))/w-2*I/3
    L=np.linalg.cholesky(G/w)
    for (name,u),x in zip(basis.items(),xx):
        u=u/np.linalg.norm(u)
        J=np.kron(np.eye(36),np.cross(u,np.eye(3)).T)
        A=np.block([[0*I,I],[-K,-2*J]])
        eig=np.linalg.eigvals(A)
        count=np.sum(eig.real>x)
        assert count and min(abs(eig.real-x))>.005
        b,n=bound(K,J,L,x)
        print(case,name,'Re>',x,'count',count,'boxes',n,'transfer bound',b,'reciprocal',1/b,flush=True)
        assert b<1
