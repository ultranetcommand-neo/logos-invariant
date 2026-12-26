"""Additional implementation tests, not physical or independent verification."""
import unittest
import numpy as np
from scipy.linalg import eigh
import run as r

class CircuitTests(unittest.TestCase):
    def test_bus_elimination_and_rank(self):
        l,c,cc,cb=r.nominal()
        full=r.full_cap(c,cc,cb)
        ce=r.effective(c,cc,cb)
        np.testing.assert_allclose(full[:r.N,:r.N]-np.outer(full[:r.N,-1],full[-1,:r.N])/full[-1,-1],ce,atol=1e-21)
        d=eigh(ce,eigvals_only=True)
        np.testing.assert_allclose(d,np.r_[r.C_B,np.full(12,r.C_D)],rtol=1e-12)
        self.assertTrue(np.min(eigh(full,eigvals_only=True))>0)
    def test_ideal_generator_and_direct_mesh(self):
        l,c,cc,cb=r.nominal()
        ce=r.effective(c,cc,cb)
        omega,sq,inv,u=r.mode_generator(l,ce)
        spectral=(u*omega)@u.T
        h=(spectral-(r.WD+r.DELTA/r.N)*np.eye(r.N))/(12*r.DELTA/13)
        np.testing.assert_allclose(h,(np.ones((r.N,r.N))-np.eye(r.N))/12,atol=1e-12)
        mesh=r.C_B*np.eye(r.N)+r.CC**2/(r.CB+r.N*r.CC)*(r.N*np.eye(r.N)-np.ones((r.N,r.N)))
        np.testing.assert_allclose(mesh,ce,atol=1e-21)
    def test_physical_charge_impulse_not_local_voltage(self):
        l,c,cc,cb=r.nominal(); ce=r.effective(c,cc,cb)
        v=np.linalg.solve(ce,r.C0*r.Y0)
        self.assertAlmostEqual(v[0],8/15,places=12)
        np.testing.assert_allclose(v[1:],1/30,atol=1e-12)
        self.assertGreater(v[1],0)
    def test_symmetric_vs_asymmetric_loading(self):
        l,c,cc,cb=r.nominal()
        eq=r.metrics(l,r.effective(c+1e-11,cc,cb))
        uneq=r.metrics(l,r.effective(c+1e-11*r.Y0,cc,cb))
        self.assertLess(eq['dark_spread_fraction'],1e-10)
        self.assertGreater(uneq['dark_spread_fraction'],.001)
    def test_no_bus_no_transfer(self):
        l,c,cc,cb=r.nominal()
        env=r.envelopes(l,r.effective(c,np.zeros(r.N),cb),np.array([r.PEAK]))
        self.assertEqual(float(np.max(abs(env[:,r.OFF]))),0.)

if __name__=='__main__':
    unittest.main()
