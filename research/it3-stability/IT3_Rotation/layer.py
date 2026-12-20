"""Reduced nonlinear shell from the preceding IT3_Coupled calculation.
This is a conditional extension. Run rotation.py to use this module.
"""
import os
for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[name]='1'
import numpy as np
from scipy.special import eval_legendre
from itertools import permutations, product
import csv, json
from pathlib import Path
if not __debug__: raise RuntimeError('Assertions required')
def orbit(a):
    return np.array(sorted({tuple(i*j for i,j in zip(p,w)) for p in permutations(a)
                            for w in product((-1,1),repeat=3)},reverse=True),float)
X0=np.vstack([orbit((2,2,0)),orbit((2,1,1))])/np.sqrt(8)
R=np.sqrt(1.5)
U=np.array([-1,1,1])/np.sqrt(3)
M=np.array([2,1,1])/np.sqrt(6)
P=np.array([1,1,0])/np.sqrt(2)
rho=np.sqrt(.75)
assert np.allclose(X0[[0,12]],[P,rho*M])
def sphere(n):
    # Gaussian latitude and uniform azimuth integrate through degree 48 for n>=25.
    z,w=np.polynomial.legendre.leggauss(n)
    phi=np.arange(2*n)*np.pi/n
    xy=np.sqrt(1-z*z)[:,None]*np.exp(1j*phi)[None,:]
    return np.stack([xy.real,xy.imag,z[:,None]+0*xy.real],axis=2).reshape(-1,3),np.repeat(w/(4*n),2*n)
def cubics(points,cut=12):
    vs=[np.ones(len(points))]
    for l in (4,6,8,10,12):vs.append(eval_legendre(l,points).sum(axis=1))
    vs.append(eval_legendre(12,points@(orbit((1,1,1))[:4].T/np.sqrt(3))).sum(axis=1))
    for l in (14,16,18,20,22):
        if l>cut: break
        vs.append(eval_legendre(l,points).sum(axis=1))
        if l>=16:
            vs.append(eval_legendre(l,points@(orbit((1,1,1))[:4].T/np.sqrt(3))).sum(axis=1))
    return np.array(vs).T
deg=np.array([0,4,6,8,10,12,12])
def kernel(x,n,maximum,deriv=False):
    # Sum normalized regular solid Legendre kernels. Exact for bandlimited
    # shell density when integrated with the quadrature above.
    y=x/R
    t=y@n.T
    u=np.sum(y*y,axis=1)[:,None]
    a,b=np.ones_like(t),t
    out=a.copy()
    if deriv:
        ga,gb=np.zeros_like(t),a
        ha,hb=np.zeros_like(t),ga
        g,h=ga.copy(),ga.copy()
    for l in range(2,maximum+1):
        k=(2*l-1)/l
        j=(l-1)/l
        if deriv:
            ga,gb=gb,k*(b+t*gb)-j*u*ga
            ha,hb=hb,k*t*hb-j*(a+u*ha)
            if l%2==0:
                g+=gb
                h+=hb
        a,b=b,k*t*b-j*u*a
        if l%2==0:out+=b
    if deriv:return out/R,g/R**2,h/R**2
    return out/R
class Layer:
    def __init__(self,n=25,cut=12):
        self.n,self.w=sphere(n)
        assert cut in (4,6,8,10,12,14,16,18,20,22) and n>2*cut
        ds=np.r_[deg,[14,16,16,18,18,20,20,22,22]]
        self.d=ds[ds<=cut]
        self.cut=cut
        b=cubics(self.n,cut)[:,:len(self.d)]
        gram=b.T@(self.w[:,None]*b)
        self.B=b@np.linalg.inv(np.linalg.cholesky(gram).T)
        assert np.max(abs(self.B.T@(self.w[:,None]*self.B)-np.eye(len(self.d))))<1e-12
        self.z8=cubics(self.n)[:,3]
        self.sym=self.B[:,:,None]*self.B[:,None,:]
        self.T=np.einsum('nij,nkl,n->ijkl',self.sym,self.sym,self.w,optimize=True)
        self.K=np.diag(self.d*(self.d+1))
    def value(self,a,F,chi):
        q=a@a
        assert q<1
        c=np.r_[np.sqrt(1-q),a]
        # energy = chi <|grad psi|^2> + <(psi^2-1)^2>/2 + c^T F c
        W=np.einsum('ijkl,i,j->kl',self.T,c,c)
        H=chi*self.K+F
        z=(H+W)@c
        J=np.vstack([-a/c[0],np.eye(len(a))])
        D=np.eye(len(a))/c[0]+np.outer(a,a)/c[0]**3
        return c@H@c+.5*(c@W@c-1),2*J.T@z,2*(J.T@(H+3*W)@J-z[0]*D),c
    def relax(self,F,chi,a=None):
        a=np.zeros(len(self.d)-1) if a is None else a.copy()
        for it in range(50):
            val,g,H,c=self.value(a,F,chi)
            if np.max(abs(g))<2e-12:break
            low=np.linalg.eigvalsh(H)[0]
            step=np.linalg.solve(H+max(.01-low,0)*np.eye(len(g)),g)
            for k in range(45):
                y=a-step/2**k
                if y@y<.999 and ((np.linalg.norm(g)<1e-4 and np.linalg.norm(self.value(y,F,chi)[1])<.9*np.linalg.norm(g)) or
                  self.value(y,F,chi)[0]<=val-.001*g@step/2**k):break
            else:raise ArithmeticError("field line search")
            a=y
        else:raise ArithmeticError("field convergence")
        hmin=np.linalg.eigvalsh(H)[0]
        assert hmin>0 and abs(np.linalg.norm(c)-1)<1e-12
        return val,c,float(np.max(abs(g))),float(hmin)
    def coupled(self,x,m,chi,layer_mass,a=None):
        assert np.linalg.norm(x,axis=1).max()<R
        phi,g,h=kernel(x,self.n,self.cut*2,True)
        drive=-(m@phi)*layer_mass
        F=self.B.T@((self.w*drive)[:,None]*self.B)
        value,c,err,low=self.relax(F,chi,a)
        dens=(self.B@c)**2
        w=self.w*dens*layer_mass
        acc=(g*w)@self.n+2*(h@w)[:,None]*(x/R)
        z8coef=(w@self.z8)/(self.w@(self.z8**2))
        delta8=-z8coef*(.75/R)**8/(17*R)
        return value,acc,c,err,low,delta8

from scipy.special import sph_harm_y
from scipy.linalg import null_space
def all_kernel(x,n,cut=12):
    # Keep odd multipoles too: odd field variations can break inversion.
    t=x@n.T/R
    u=np.sum(x*x,axis=1)[:,None]/R**2
    a,b=np.ones_like(t),t
    ga,gb=0*a,a
    ha,hb=0*a,0*a
    pot=a+b
    g,h=gb.copy(),hb.copy()
    for l in range(2,2*cut+1):
        k=(2*l-1)/l
        j=(l-1)/l
        ga,gb=gb,k*(b+t*gb)-j*u*ga
        ha,hb=hb,k*t*hb-j*(a+u*ha)
        a,b=b,k*t*b-j*u*a
        pot+=b
        g+=gb
        h+=hb
    return pot/R, (g[:,:,None]*n[None,:,:]+2*h[:,:,None]*x[:,None,:]/R)/R**2
def shell(nq=25,cut=12,chi=.1,mu=.1,verify=True):
    L=Layer(nq,cut)
    m=np.r_[np.ones(12),np.ones(24)*mu]
    n,w=L.n,L.w
    x=X0.copy()
    theta=np.arccos(n[:,2])
    phi=np.arctan2(n[:,1],n[:,0])
    cols=[];eig=[]
    for l in range(cut+1):
        for j in range(l+1):
            z=sph_harm_y(l,j,theta,phi)*np.sqrt(4*np.pi)
            if not j:cols.append(z.real);eig.append(l*(l+1))
            else:cols.extend([z.real*np.sqrt(2),z.imag*np.sqrt(2)]);eig.extend([l*(l+1)]*2)
    Y=np.array(cols).T
    assert Y.shape[1]==(cut+1)**2
    assert abs(Y.T@(w[:,None]*Y)-np.eye((cut+1)**2)).max()<1e-11
    _,acc,c,_,_,_=L.coupled(x,m,chi,1)
    psi=L.B@c
    a=Y.T@(w*psi)
    assert abs(Y@a-psi).max()<1e-12
    Q=null_space(a[None,:])
    phi,grad=all_kernel(x,n,cut)
    V=-m@phi
    F=Y.T@((w*V)[:,None]*Y)
    K=chi*np.diag(eig)
    b=(F+K)@a+Y.T@(w*(psi**2-1)*psi)
    residual=np.linalg.norm(2*Q.T@b)
    H=2*Q.T@(F+K+Y.T@((w*(3*psi**2-1))[:,None]*Y)-np.eye(len(a))*(a@b))@Q
    low=np.linalg.eigvalsh(H)[0]
    assert residual<1e-10 and low>0
    B=(-2*m[:,None,None]*np.einsum('inp,n,nj->ipj',grad,w*psi,Y@Q,optimize=True)).reshape(108,-1)
    red=-B@np.linalg.solve(H,B.T)
    # Fixed-density second derivative by complex-step differentiation
    # of the exact band-limited kernel (no complex conjugation).
    D=np.zeros((36,3,3))
    for j in range(3):
        y=x.astype(complex)
        y[:,j]+=1e-24j
        dG=all_kernel(y,n,cut)[1].imag/1.e-24
        D[:,:,j]=-m[:,None]*np.einsum('ink,n->ik',dG,w*psi**2)
    assert np.max(abs(D-D.transpose(0,2,1)))<1e-11
    assert np.max(abs(np.trace(D,axis1=1,axis2=2)))<1e-11
    S=red.copy()
    for i,di in enumerate(D):S[3*i:3*i+3,3*i:3*i+3]+=di
    assert np.max(abs(S-S.T))<1e-11
    # Independent small-displacement solve of the full field equation
    # with the norm imposed by an extra Lagrange multiplier.
    def displaced(y):
        ker,G=all_kernel(y,n,cut)
        forcing=Y.T@((w*(-m@ker))[:,None]*Y)
        v=a.copy()
        gamma=a@b
        for _ in range(8):
            f=Y@v
            res=(forcing+K)@v+Y.T@(w*(f**2-1)*f)-gamma*v
            rr=np.r_[res,.5*(1-v@v)]
            if np.linalg.norm(rr)<2.e-13:break
            A=forcing+K+Y.T@((w*(3*f**2-1))[:,None]*Y)-np.eye(len(v))*gamma
            step=np.linalg.solve(np.block([[A,-v[:,None]],[-v[None,:],np.zeros((1,1))]]),rr)
            v-=step[:-1]
            gamma-=step[-1]
        else:raise ValueError('perturbed field did not relax')
        return (-m[:,None]*np.einsum('ijk,j->ik',G,w*f**2)).ravel()
    errs=[]
    if verify:
        for vec in np.random.default_rng(112).normal(size=(3,36,3)):
            vec/=np.linalg.norm(vec)
            h=.0001
            eval_at=lambda t:displaced(x+t*vec)
            check=(eval_at(-2*h)-8*eval_at(-h)+8*eval_at(h)-eval_at(2*h))/(12*h)
            errs.append(np.max(abs(check-S@vec.ravel())))
        assert max(errs)<1.e-8,errs
    return acc,(S+S.T)/2,dict(field_variables=H.shape[0],gradient_norm=residual,
          min_curvature=low,displaced_hessian_check=errs),H,B,red
