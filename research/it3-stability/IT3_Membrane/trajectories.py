"""Nonlinear rotating integrations about two conditional equilibria.
The imposed exterior coefficients stay fixed in the rotating frame."""
from spectrum import X, H, grad, np, prev, csv, SOLAR, I, eig
from scipy.integrate import solve_ivp
from math import pi
def test(case,solar):
    with open('balance.csv') as f:
        item=next(z for z in csv.DictReader(f) if z['case']==case and z['axis']=='100')
    c4,c6,w=map(float,[item['c4'],item['c6'],item['omega_squared']])
    axis=np.array([1.,0,0])
    m=np.r_[np.ones(12),np.full(24,.1)]
    I0=np.eye(108)
    J=np.kron(np.eye(36),np.cross(axis,I).T)
    E=(prev[case+'_K']+c4*H(4)+c6*H(6))/w-2*I0/3
    a=np.block([[np.zeros_like(I0),I0],[-E,-2*J]])
    lam,vec=eig(a)
    i=np.argmax(lam.real);growth=lam[i].real
    assert abs(lam[i].imag)<1e-8
    direction=vec[:,i].real/np.tile(np.repeat(np.sqrt(m),3),2)
    direction/=np.max(np.linalg.norm(direction[:108].reshape(36,3),axis=1))
    def rhs(t,state):
        y=X+state[:108].reshape(36,3)
        v=state[108:].reshape(36,3)
        d=y[None,:,:]-y[:,None,:]
        rho2=(d*d).sum(axis=2)
        np.fill_diagonal(rho2,np.inf)
        net=np.einsum('ij,ijk,j->ik',rho2**(-1.5),d,m)
        net-=solar*y/np.linalg.norm(y,axis=1)[:,None]**3
        net-=c4*grad(4,y)+c6*grad(6,y)
        a=net/w+2*y/3-2*np.cross(axis,v)
        return np.r_[v.ravel(),a.ravel()]
    assert np.linalg.norm(rhs(0,np.zeros(216)))<1e-12
    delta=1.e-6
    diff=(rhs(0,delta*direction)-rhs(0,-delta*direction))/(2*delta)
    assert np.max(abs(diff-growth*direction))<1.e-7
    t=np.linspace(0,pi,101)
    for eps in [1.e-7,1.e-8]:
        results=[]
        for sign in [-1,1]:
            run=solve_ivp(rhs,(0,pi),sign*eps*direction,method='DOP853',
                          rtol=2.e-11,atol=1.e-15,t_eval=t,max_step=.06)
            assert run.success
            results.append(run.y[:108].T.reshape(-1,36,3))
        amp=np.linalg.norm((results[1]-results[0])/(2*eps),axis=2).max(axis=1)
        p=np.linalg.norm(results[1]/eps,axis=2).max(axis=1)
        n=np.linalg.norm(results[0]/eps,axis=2).max(axis=1)
        theory=np.exp(t*growth)
        print(case,'epsilon',eps,'half turn',n[-1],p[-1],'central',amp[-1],'linear',theory[-1])
        assert max(abs(amp/theory-1))<1e-5
        for i,phase in enumerate(t):
            yield [case,eps,phase/(2*pi),theory[i],n[i],p[i],amp[i]]
if __name__=='__main__':
    with open('trajectories.csv','w',newline='') as f:
        w=csv.writer(f);w.writerow(['case','eps','turns','linear','minus','plus','central'])
        for case,s in [('gravity',0.),('solar_gravity',SOLAR)]:w.writerows(test(case,s))
