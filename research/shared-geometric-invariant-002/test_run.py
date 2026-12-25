"""Additional development tests; not independent qualification."""
import unittest
import numpy as np
import run

class GeometryTests(unittest.TestCase):
    def test_gram_identity_and_bound(self):
        for d in run.DIMS:
            x=run.projection(d,11)
            g=x@x.T
            tr=np.trace(g)
            ds=run.distances(x)**2
            lhs=2*np.sum(ds**2)
            rhs=2*run.N*np.sum(np.diag(g)**2)+2*tr**2+4*np.sum(g*g)
            self.assertAlmostEqual(lhs,rhs,places=10)
            self.assertGreaterEqual(float(np.var(ds))+1e-10,run.lower_bound(d))
        self.assertAlmostEqual(np.var(run.distances(run.polygon())**2),run.lower_bound(2),places=12)

    def test_rank12_distance_geometry(self):
        x=run.simplex()
        self.assertEqual(np.linalg.matrix_rank(x),12)
        np.testing.assert_allclose(run.distances(x),1,atol=1e-12)
        m=run.metrics(run.weights(x,2))
        self.assertLess(m['coupling_cv'],1e-12)
        self.assertLess(m['spectral_spread'],1e-12)
        self.assertAlmostEqual(m['shape_transfer'],48/169,places=12)

    def test_passive_attenuation_and_fixed_gains(self):
        x=run.projection(3,8)
        w=run.weights(x,2)
        active=run.gains(w,'projected_active')
        att=run.gains(w,'projected_attenuation')
        np.testing.assert_allclose(active*w,1,atol=1e-12)
        self.assertLessEqual(att.max(),1+1e-12)
        np.testing.assert_allclose(att*w,min(w),atol=1e-12)
        dil=run.weights(1.05*x,2)*active
        expected=np.exp(-.1*run.distances(x))
        np.testing.assert_allclose(dil,expected,atol=1e-12)
        self.assertGreater(run.metrics(dil)['coupling_cv'],.001)

    def test_matched_bond_disorder_and_jitter(self):
        z=run.noise_draw(4,5,3)
        np.testing.assert_allclose(z.mean(0),0,atol=1e-12)
        self.assertAlmostEqual(np.mean(np.sum(z*z,axis=1)),1,places=12)
        e=np.exp(.05*run.bond_noise(4,5))
        w=run.weights(run.projection(3,4),2)
        reference=run.metrics(e)
        other=run.metrics(e*w*run.gains(w,'projected_attenuation'))
        for k in ('coupling_cv','spectral_spread','shape_dest_spread','shape_transfer'):
            self.assertAlmostEqual(reference[k],other[k],places=12)
        self.assertNotAlmostEqual(reference['mean_rate'],other['mean_rate'],places=4)

if __name__=='__main__':
    unittest.main()
