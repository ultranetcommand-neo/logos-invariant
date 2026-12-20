"""All 36 positions free. Static outer GL layer relaxed at each step.
Only the 36-point kernel and the outer/primary ratio come from the July model.
The surface energy, reciprocal coupling, source motion and optional bonds
are the explicit test hypotheses in METHODS.md. No fit or target force term.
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
def force(x,m,k,chi,shell,L,a=None):
    diff=x[:,None,:]-x[None,:,:]
    d=np.linalg.norm(diff,axis=2)
    np.fill_diagonal(d,np.inf)
    E=-.5*m@(1/d)@m
    f=-(diff*(m[:,None]*m[None,:]/d**3)[:,:,None]).sum(axis=1)
    # Nearest two distinct primaries. Recomputed at each force evaluation.
    ids=d[12:,:12].argsort(axis=1)[:,:2]
    ends=np.column_stack((np.repeat(np.arange(12,36),2),ids.ravel()))
    a1,b1=ends.T
    vec=x[a1]-x[b1]
    E+=k*.5*np.sum(vec**2)
    np.add.at(f,a1,-k*vec)
    np.add.at(f,b1,k*vec)
    val,external,c,err,low,delta8=L.coupled(x,m,chi,shell,a)
    return E+val, f/m[:,None]+external, c,err,low,delta8,np.sort(ids,axis=1)
def run(L,mu,k,chi,shell,steps=32,shift=0,save=False):
    m=np.r_[np.ones(12),mu*np.ones(24)]
    x=X0.copy()
    if shift:
        y=np.random.default_rng(103).normal(size=x.shape)
        y-=m@y/m.sum()
        x+=shift*y/np.linalg.norm(y,axis=1).max()
    v=np.zeros_like(x)
    dt=.05/steps
    E0,a,c,err,low,d8,ids=force(x,m,k,chi,shell,L)
    accel=np.linalg.norm(a,axis=1)
    rows=[]
    out=dict(mu=mu,k=k,chi=chi,layer_mass=shell,steps=steps,perturbation=shift,
       cut=L.cut,initial_total_energy=E0,primary_radial=float(a[0]@P),secondary_radial=float(a[12]@M),
       secondary_tangential=float(a[12]@U),min_acceleration=float(accel.min()),max_acceleration=float(accel.max()),
       stationary_sites=int((accel<1e-9).sum()),initial_field=c.tolist(),probe_delta8=d8,
       min_field_hessian=low,largest_field_residual=err)
    max_drift=0
    if save: traj=[x.copy()]
    def record(t,E):
        r=np.linalg.norm(x,axis=1)
        rows.append([t,r[:12].mean(),r[12:].mean(),np.max(np.linalg.norm(x-X0,axis=1)),E,d8])
    record(0.,E0)
    for j in range(1,steps+1):
        v+=dt*a/2
        x+=dt*v
        ep,a,c,err,low,d8,b=force(x,m,k,chi,shell,L,c[1:])
        v+=dt*a/2
        E=ep+.5*m@np.sum(v*v,axis=1)
        max_drift=max(max_drift,abs(E-E0)/abs(E0))
        assert np.array_equal(ids,b)
        out['largest_field_residual']=max(out['largest_field_residual'],err)
        out['min_field_hessian']=min(out['min_field_hessian'],low)
        record(j*dt,E)
        if save:traj.append(x.copy())
    out.update(max_rel_energy_error=max_drift,max_displacement=rows[-1][3],
      final_primary_radius=rows[-1][1],final_secondary_radius=rows[-1][2])
    if save:
        with open('trajectory.csv','w',newline='') as fo:
            w=csv.writer(fo);w.writerow(['t','primary_mean_R','secondary_mean_R','max_displacement','energy','layer_delta8_at_probe']);w.writerows(rows)
        np.savez_compressed('positions.npz',t=np.array(rows)[:,0],x=traj,primary_neighbor_indices=ids)
    return out,x
def main():
    L=Layer()
    m=np.r_[np.ones(12),np.ones(24)*.1]
    params=(m,1,.1,1,L)
    x=X0.copy()
    _,a,c,*_=force(x,*params)
    # Check all three energy terms together, with the field relaxed on each side.
    grad=[]
    for delta in np.random.default_rng(302).standard_normal((6,36,3)):
        delta/=np.linalg.norm(delta)
        eps=2e-5
        val=lambda t:force(x+t*delta,*params)[0]
        numerical=(val(-2*eps)-8*val(-eps)+8*val(eps)-val(2*eps))/(12*eps)
        grad.append(abs(numerical+np.sum(delta*a*m[:,None])))
    assert max(grad)<2e-7
    ref=force(x,*params)
    test=force(x,m,1,.1,1,Layer(n=30))
    err=np.max(abs(ref[1]-test[1]))
    assert err<1e-10
    # Direct shell integral check against a separate, much denser rule.
    points,w=sphere(160)
    psi=cubics(points)@np.linalg.solve(np.linalg.cholesky(cubics(L.n).T@(L.w[:,None]*cubics(L.n))).T,c)
    dens=psi**2
    delta=points*R-x[0]
    direct=(w*dens/np.linalg.norm(delta,axis=1)**3)@delta
    err2=np.max(abs(direct-L.coupled(x,m,.1,1)[1][0]))
    assert err2<1e-9
    calc=[]
    for args in [(.1,0,.1,0),(.1,1,.1,0),(.1,0,.1,1),(.1,1,.1,1),(.1,1,1,1),(.1,1,.01,1),(1,1,.1,1)]:
        rec,_=run(L,*args,steps=24)
        calc.append(rec)
        print(args,rec['stationary_sites'],rec['primary_radial'],rec['secondary_radial'],rec['secondary_tangential'],rec['probe_delta8'],flush=True)
    runs=[];xx=[]
    for steps in [32,64,128]:
        rec,final=run(L,.1,1,.1,1,steps=steps,save=(steps==128))
        runs.append(rec);xx.append(final)
    differences=[np.max(np.abs(i-j)) for i,j in zip(xx,xx[1:])]
    assert 3.90<differences[0]/differences[1]<4.1
    pert,_=run(L,.1,1,.1,1,steps=32,shift=1.e-5)
    trunc,_=run(Layer(cut=4),.1,1,.1,1,steps=32)
    result=dict(gradient_max_error=max(grad),quadrature_err=err,direct_field_err=err2,
         tests=calc,convergence=runs,step_differences=differences,perturbed=pert,truncated=trunc)
    Path('results.json').write_text(json.dumps(result,indent=2,default=float)+'\n')
    print('Checks passed. Differences:',differences,'\n',runs[-1])
if __name__=='__main__': main()
