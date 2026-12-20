"""Non-axisymmetric coherent complex field test. Independent of projected
Bessel coefficients, radial moment tables, and analytic acceleration code."""
from modes import *
def check():
    test=np.load('axial_examples.npz')
    rng=np.random.default_rng(20261219)
    omega=2*L;k=np.sqrt(3)*L
    W=[];axes=[];expected=[]
    for trial in range(3):
        u=rng.normal(size=3);u/=np.linalg.norm(u)
        axes.append(u)
        z=np.zeros((2,27),complex)
        z[:]=rng.standard_normal(z.shape)+1j*rng.standard_normal(z.shape)
        z/=np.linalg.norm(z)
        a=0;b=np.zeros(2)
        for i,par in enumerate('EB'):
            vs=[]
            for j in [2,4,6]:
                for m in range(j+1):
                    p,w,v=beam(j,m,par,28)
                    vs.append(v.real*(np.sqrt(2) if m else 1))
                    if m:vs.append(v.imag*np.sqrt(2))
            a+=np.einsum('rqij,r->qij',vs,z[i])
            y=np.kron(u,z[i])
            b+=np.einsum('i,kij,j->k',y.conj(),test[par+'_n2'],y).real
        expected.append(b)
        W.append(a.reshape(len(p),9)*w[:,None])
    F=np.concatenate(W,axis=1)
    d,_,_,_,_,_,wt=sphere(15)
    r,v=roots_legendre(38)
    edges=[0,RS,RP,1]
    rs=np.concatenate([a+(r+1)*(b-a)/2 for a,b in zip(edges,edges[1:])])
    ws=np.concatenate([v*(b-a)/2 for a,b in zip(edges,edges[1:])])
    A=d@p.T
    I=[]
    for t in rs:
        H=np.exp(1j*k*t*A)@F
        I.append(np.sum(abs(H.reshape(len(d),3,9))**2,axis=2))
    I=np.array(I)
    err=[]
    for trial,u in enumerate(axes):
        for i,X in enumerate([SITES[:12],SITES[12:]]):
            def total(t):
                pts=X+t*(X@u)[:,None]*u
                r=np.linalg.norm(pts,axis=1)
                dot=(pts/r[:,None])@d.T
                below=np.minimum(rs[None,:],r[:,None])
                above=np.maximum(rs[None,:],r[:,None])
                U=0
                for l in range(13):
                    radial=(below/above)**l/above
                    Y=eval_legendre(l,dot)*wt
                    U+=np.sum((radial.T@Y)*(I[:,:,trial]*(rs**2*ws)[:,None]))
                return -omega**2/8*U
            h=2e-5
            num=(total(-2*h)-8*total(-h)+8*total(h)-total(2*h))/(12*h)
            err.append(abs(num-expected[trial][i]))
            print(trial,'PS'[i],num,expected[trial][i])
    print('Max absolute finite difference discrepancy',max(err))
    assert max(err)<1e-8
if __name__=='__main__':check()
