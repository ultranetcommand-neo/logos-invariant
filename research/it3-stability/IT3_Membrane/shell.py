"""Conditional membrane test. All forces in GM_primary/R_primary^2.
Active surface mass response, mean-zero field, per-unit susceptibility.
A signed unit response is a derivative, not a proposed physical amplitude."""
import os
for k in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS']:os.environ[k]='1'
import csv,hashlib
from pathlib import Path
import numpy as np
from scipy.special import eval_legendre,roots_legendre
if not __debug__:raise RuntimeError('Assertions required')
def archive(name,h):
    assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==h
archive('prior_sites.csv','7c41a320c8ab49a06ae56a1e5e171b5b54f53883b968d39e0bd6316fa4f7e06b')
archive('prior_matrices.npz','04b7dc445dcd66898e4c9ebd5257eb236dc16e57714baa9ac9f2b1d89c0ec75c')
prev=np.load('prior_matrices.npz'); X=prev['x']
R=np.sqrt(1.5);r=np.linalg.norm(X,axis=1)
dirs=X/r[:,None]
axis=np.array([1.,0,0])
N=dirs[12:];U=np.sign(N)*np.where(abs(N)>.6,-1,1)/np.sqrt(3)
V=np.cross(N,U)
assert np.max(abs((N*U).sum(axis=1)))<1e-14
Q=np.diag([2.3843,-1.1921,-1.1921])
Q-=np.trace(Q)*np.eye(3)/3
q=Q[0,0]
def grav(m):
    d=X[None,:,:]-X[:,None,:]
    a=np.linalg.norm(d,axis=2)
    np.fill_diagonal(a,np.inf)
    return np.einsum('ij,ijk,j->ik',a**-3,d,m)
def field_gradient(l,src):
    # gradient of (r/R)^l P_l(n.s) on all 36 sites
    c=dirs@src.T
    f=eval_legendre(l,c)
    v=src[None,:,:]-c[:,:,None]*dirs[:,None,:]
    slope=l*(eval_legendre(l-1,c)-c*f)/np.where(abs(c)<1-1e-13,1-c*c,1)
    return ((r/R)**l/r)[:,None,None]*(l*f[:,:,None]*dirs[:,None,:]+slope[:,:,None]*v)
def fields(m,chi,cut=100):
    passive=np.zeros_like(X);drive=np.zeros_like(X)
    for l in range(2,cut+1,2):
        w=chi(l)/(R*(2*l+1))
        passive+=(w/R)*np.einsum('ijk,j->ik',field_gradient(l,dirs),(r/R)**l*m)
        if l in [2,4]:
            Y=q*q*(1/7 if l==2 else 9/35)
            drive+=w*Y*field_gradient(l,axis[None,:])[:,0,:]
    return passive,drive
def direct(m,n=200):
    # No multipole truncation in this independent check for chi_l=1
    z,w=roots_legendre(n);t=np.arange(2*n)*np.pi/n
    w=np.repeat(w/(4*n),2*n);z=np.repeat(z,2*n);t=np.tile(t,n)
    p=np.stack((z,np.sqrt(1-z*z)*np.cos(t),np.sqrt(1-z*z)*np.sin(t)),axis=1)
    v=R*p
    f=sum(a/np.linalg.norm(v-x,axis=1) for a,x in zip(m,X))
    b=f-f@w
    y=np.einsum('ni,ij,nj->n',p,Q,p)**2/2
    Y=y-y@w
    def force(x):
        vec=v-x
        return (np.column_stack((w*b,w*Y)).T/np.linalg.norm(vec,axis=1)**3)@vec
    return np.array([force(x) for x in X]).transpose(1,0,2)
def stats(acc):
    t=np.mean(np.sum(U*acc[12:],axis=1))
    w=np.cross(axis,N)*(V@axis)[:,None]
    proj=np.mean(np.sum(w*acc[12:],axis=1))
    axial=[-(X[sl]@axis)@(acc[sl]@axis) for sl in [slice(None,12),slice(12,None)]]
    return np.array([*axial,t,proj])
def main():
    m=np.r_[np.ones(12),np.full(24,.1)]
    g=grav(m);assert np.max(abs(g-prev['gravity_acc']))<1e-13
    print('Q trace-free eigenvalues',Q.diagonal())
    print('Frequency-independent response per unit lambda*epsilon^2')
    print('Model: degree-dependent susceptibility, D_P, D_S, mean U, witness overlap')
    print('gravity',stats(g))
    points=[];rows=[]
    profiles={'flat':lambda l:1.,'gradient':lambda l:1/(1+l*(l+1)/6),
              'bending':lambda l:1/(1+(l*(l+1)/6)**2)}
    for name,chi in profiles.items():
        p,y=fields(m,chi)
        if name=='flat':
            err=np.max(abs(direct(m)-np.array([p,y])))
            print('Direct integration error',err)
            assert err<1e-10
        assert np.max(abs(np.array(fields(m,chi,80))-[p,y]))<1.e-10
        for field,acc in [('passive',p),('Q_squared_unit',y),('plus',g+p+y),('minus',g+p-y)]:
            D=stats(acc)
            print(name,field,D)
            rows.append([name,field,*D])
            for i,a in enumerate(acc):points.append([name,field,i,*a])
        assert np.all(stats(y)[:2]<0) and abs(stats(y)[3])<1e-12
        assert stats(p)[2]>0 and abs(stats(g+p+y)[3]-stats(g+p)[2]/3)<1e-12
    baselines=[]
    for case in sorted(k[:-4] for k in prev.files if k.endswith('_acc')):
        a=prev[case+'_acc'];D=stats(a);B=D[2]
        assert abs(B-3*D[3])<1e-11 and B>0
        print(case,'B, RMS lower bound',B,np.sqrt(.4)*B)
        baselines.append([case,*D,np.sqrt(.4)*B])
    for file,keys,data in [('responses.csv','susceptibility term D_primary D_secondary mean_U witness',rows),
             ('forces.csv','susceptibility term id ax ay az',points),
             ('prior_bounds.csv','case D_primary D_secondary mean_U witness rms_lower',baselines)]:
        with open(file,'w',newline='') as out:
            w=csv.writer(out);w.writerow(keys.split());w.writerows(data)
if __name__=='__main__':main()
