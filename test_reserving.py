import unittest
import numpy as np
from actuarypy import chain_ladder

class ReservingTests(unittest.TestCase):
    def setUp(self):
        self.triangle = [[100,150,180],[120,180,np.nan],[140,np.nan,np.nan]]
    def test_factors(self):
        np.testing.assert_allclose(chain_ladder(self.triangle).development_factors,[1.5,1.2])
    def test_completed_triangle(self):
        np.testing.assert_allclose(chain_ladder(self.triangle).completed_triangle,[[100,150,180],[120,180,216],[140,210,252]])
    def test_reserve(self):
        r = chain_ladder(self.triangle)
        np.testing.assert_allclose(r.reserves,[0,36,112])
        self.assertAlmostEqual(r.total_reserve,148)
    def test_tail(self):
        r = chain_ladder(self.triangle,tail_factor=1.1)
        np.testing.assert_allclose(r.ultimate,[198,237.6,277.2])
    def test_weighted_not_average(self):
        r=chain_ladder([[100,200,240],[300,450,np.nan],[100,np.nan,np.nan]])
        self.assertAlmostEqual(r.development_factors[0],650/400)
    def test_input_not_mutated(self):
        t=np.array(self.triangle)
        chain_ladder(t)
        self.assertTrue(np.isnan(t[1,2]))
    def test_invalid_triangles(self):
        for t in [[[1,2]],[[1,2],[3,4]],[[2,1],[2,np.nan]],[[0,2],[1,np.nan]],[[1,np.nan],[1,np.nan]]]:
            with self.assertRaises(ValueError): chain_ladder(t)
        with self.assertRaises(ValueError): chain_ladder(self.triangle,tail_factor=.9)
