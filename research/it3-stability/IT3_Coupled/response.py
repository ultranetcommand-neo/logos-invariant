"""Linearized field response, including symmetry-breaking field variations."""
from coupled import *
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
def response(nq,save=False,cut=12,chi=.1,mu=.1):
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
    # Cross blocks contain only the mediated interaction. Fixed-field
    # energy is additive over sites. Gravity and inserted bonds excluded.
    blocks=red[:36,36:].reshape(12,3,24,3).transpose(0,2,1,3)
    dist=np.linalg.norm(x[:12,None,:]-x[None,12:,:],axis=2)
    norms=np.linalg.norm(blocks,axis=(2,3))
    near=dist<.51
    assert near.sum()==48
    ratio=float(np.sum(norms[~near]**2)/np.sum(norms**2))
    # Equal springs require blocks -k I on near pairs and zero elsewhere.
    tr=np.trace(blocks,axis1=2,axis2=3)
    assert norms.min()>1e-8 and norms[near].min()>norms[~near].max()
    assert np.all(near.sum(axis=0)==2)
    scalar=tr[near,None,None]*np.eye(3)/3
    dev=np.linalg.norm(blocks[near]-scalar,axis=(1,2))/norms[near]
    assert dev.min()>1e-3
    assert np.max(abs(np.einsum('ijk,j->ik',grad,w*psi**2)-acc))<1.e-11
    out=dict(cut=cut,chi=chi,mu=mu,rule=nq,gradient_norm=residual,field_min_curvature=low,
             anisotropic_fraction_near=[dev.min(),dev.max()],
             nearest_ranked_first=int((near.sum(axis=0)==2).sum()),
             nonzero_pairs=int((norms>1.e-8).sum()),mean_nearest_trace=float(tr[near].mean()),
             fraction_squared_norm_nonlocal=ratio,
             nearest_norm=[norms[near].min(),norms[near].max()],
             others_norm=[norms[~near].min(),norms[~near].max()])
    if save:
        np.savez_compressed('field_response.npz',response=red,distances=dist,block_norms=norms,
                            nearest=near,field_hessian=H,mixed_derivatives=B)
        with open('pairs.csv','w',newline='') as fo:
            writer=csv.writer(fo)
            writer.writerow(['primary','secondary','distance','nearest','trace','frobenius_norm'])
            for i,j in np.ndindex(dist.shape):
                writer.writerow([i,12+j,dist[i,j],near[i,j],tr[i,j],norms[i,j]])
    return out,red
if __name__=='__main__':
    a,r=response(25,True)
    b,s=response(31)
    err=float(np.max(abs(r-s)))
    assert err<1e-10
    variants=[]
    for cutoff,stiff,ratio in [(8,.1,.1),(16,.1,.1),(20,.1,.1),(12,.01,.1),(12,1,.1),(12,.1,1)]:
        test,_=response(2*cutoff+3,cut=cutoff,chi=stiff,mu=ratio)
        variants.append(test)
    result=json.dumps(dict(baseline=a,refined=b,max_quadrature_difference=err,variants=variants),indent=2)
    print(result)
    Path('field_response.json').write_text(result+'\n')
