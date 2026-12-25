"""Additional implementation checks, not independent qualification."""
import unittest
import numpy as np
from scipy.integrate import solve_ivp
import run

class TestProtocol(unittest.TestCase):
    def test_full_three_qubit_lindblad(self):
        # Cross-check factorized solver against independently assembled full density ODE.
        n=3
        def local(o,i):
            a=np.ones((1,1),complex)
            for j in range(n):
                a=np.kron(a,o if i==j else run.I)
            return a
        jx=sum(local(run.X,i) for i in range(n))/2
        jz=sum(local(run.Z,i) for i in range(n))/2
        cs=[np.sqrt(.04)*local(run.SM,i) for i in range(n)]
        ds=[c.conj().T@c for c in cs]
        ts=np.linspace(0,.014,17)
        v=np.zeros(2**n,complex); v[[0,-1]]=1/np.sqrt(2)
        rho=np.outer(v,v.conj())
        def rhs(t,y):
            r=y.reshape(8,8)
            h=.1*jz+.05*jx*(np.sin(2*np.pi*197*t)-.06*np.sin(2*np.pi*121.6*t))
            dr=-1j*(h@r-r@h)
            for c,d in zip(cs,ds):
                dr+=c@r@c.conj().T-.5*(d@r+r@d)
            return dr.ravel()
        sol=solve_ivp(rhs,(0,ts[-1]),rho.ravel(),t_eval=ts,method='DOP853',
                      rtol=1e-11,atol=1e-13,max_step=1/(197*16))
        self.assertTrue(sol.success)
        r=sol.y.T.reshape(len(ts),8,8)
        b=run.channel(ts)
        for direct,o,collective in [(jx,run.X,True),(jz,run.Z,True),
                 (np.kron(np.kron(run.X,run.X),run.X),run.X,False)]:
            actual=np.trace(direct@r,axis1=1,axis2=2)
            predicted=run.ghz_expect(b,o,n,True,collective)
            self.assertLess(np.max(abs(actual-predicted)),1e-9)

    def test_full_support_controls(self):
        m=(np.ones((run.N,run.N))-np.eye(run.N))/(run.N-1)
        for seed in range(16):
            rng=np.random.default_rng(seed)
            r=sum(run.cycle(rng.permutation(run.N)) for _ in range(4))/4
            w=.5*m+.5*r
            np.testing.assert_allclose(w.sum(1),1)
            np.testing.assert_allclose(w,w.T)
            self.assertTrue((w[~np.eye(run.N,dtype=bool)]>0).all())
            self.assertFalse(np.allclose(w,m))

    def test_geometry_prediction(self):
        m=(np.ones((run.N,run.N))-np.eye(run.N))/(run.N-1)
        p=run.probs(m)
        np.testing.assert_allclose(p.sum(1),1,atol=1e-12)
        np.testing.assert_allclose(p[:,1,0],4/run.N**2*np.sin(13*run.TAU/24)**2,atol=1e-12)
        self.assertLess(np.max(abs(p[0]-np.eye(run.N))),1e-12)

if __name__=='__main__':
    unittest.main()
