import unittest
import numpy as np
from medio_biestable import laplace, experiment

class TestCampo(unittest.TestCase):
    def test_constante(self):
        for d in (1,2):
            u=np.ones((7,)*d)
            self.assertTrue(np.allclose(laplace(u, .3), 0))
    def test_promedio_laplaciano(self):
        u=np.random.default_rng(42).normal(size=(9, 9))
        self.assertAlmostEqual(float(np.sum(laplace(u,.4))), 0, places=10)
    def test_rechaza_paso_temporal(self):
        with self.assertRaises(ValueError):
            experiment(2, dt=1)
    def test_evolucion_referencia(self):
        for d in (1,2):
            f=experiment(d)["frames"]
            self.assertTrue(all(b["energy"] <= a["energy"]+1e-8 for a,b in zip(f,f[1:])))
            if d==1:
                self.assertGreaterEqual(f[-1]["measure"],.9*f[0]["measure"])
            else:
                self.assertEqual(f[-1]["measure"],0)
if __name__=="__main__":
    unittest.main()
