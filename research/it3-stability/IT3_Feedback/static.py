"""Unforced site loads before granting an equilibrium. No counterfield and no fit."""
from modes import *
def sphere():
    z,w=roots_legendre(160)
    t=np.arange(320)*2*np.pi/320
    w=np.repeat(w/640,320);z=np.repeat(z,320);t=np.tile(t,160)
    n=np.stack([z,np.sqrt(1-z*z)*np.cos(t),np.sqrt(1-z*z)*np.sin(t)],axis=1)
    return n,w
def main():
    n,v=sphere()
    # Numerically integrate the uniform shell and its first radius derivative.
    pos=R*n
    def chk(y):
        d=pos-y;h=np.linalg.norm(d,axis=1)
        return [v@(1/h)-1/R,*((v/h**3)@d),*((v/h**3)@n-3*(v*(n*d).sum(axis=1)/h**5)@d)]
    error=abs(np.array([chk(y) for y in X])).max()
    print('Uniform sphere direct potential, force and force derivative max abs error',error)
    assert error<1e-10
    axis=np.array([1,0,0])
    N=X[12:]/r[12:,None]
    U=np.sign(N)*np.where(abs(N)>.6,-1,1)/np.sqrt(3)
    V=np.cross(N,U)
    Z=np.cross(axis,N)*(V@axis)[:,None]
    def witness(a):return np.mean(np.sum(Z*a[12:],axis=1))
    def axial(a):
        power=X[:,0]*a[:,0]
        return [sum(power>1e-10),sum(power< -1e-10),sum(abs(power)<=1e-10)]
    d=X[None,:,:]-X[:,None,:]
    r2=(d*d).sum(2);np.fill_diagonal(r2,np.inf)
    acc=np.einsum('ij,ijk,j->ik',r2**(-1.5),d,m)
    print('Direct gravity B, bound',3*witness(acc),np.sqrt(.4)*3*witness(acc))
    table=[];out=[]
    for family,ell in [('even',EVEN),('all',ALL)]:
        ll,B,D,_,W=maps(ell)
        drive=harmonics(n,ell).T@(v*(3.5764*(n[:,0]**2-1/3))**2/2)
        F=m@surface_sites(X,ell)
        drive[0]=0.;F[0]=0.
        def accel(h):return (B@h[:len(ll)]).reshape(36,3)/np.sqrt(m)[:,None]
        for law in ['uncoupled_Q','pulse','slow_mixed']:
            _,K,_=completion(ell,condition(0)[1],law)
            state=np.linalg.solve(K,np.r_[F,np.zeros(5)])
            probe=np.linalg.solve(K,np.r_[drive,np.zeros(5)])
            base=acc+accel(state);ax=accel(probe)
            assert abs(witness(ax))<1e-12 and witness(base)>=witness(acc)
            assert abs(witness(base)-witness(acc+accel(F/D)))<1e-12
            for name,values in [('unforced',base),('probe',ax)]:
                out.extend([family,law,name,i,*vec] for i,vec in enumerate(values))
            bound=witness(base)/np.sqrt(np.mean((Z*Z).sum(axis=1)))
            row=[family,law,3*witness(base),bound,np.linalg.norm(state[-5:]),witness(ax),*axial(ax)]
            assert bound>.4988
            print('family, law, projected B, residual lower bound, induced Q norm, probe projection, axial counts',*row)
            table.append(row)
    write('static.csv','modes law B_projection rms_lower tensor_norm probe_projection outward inward zero',table)
    write('site_forces.csv','modes law term site ax ay az',out)
if __name__=='__main__':main()
