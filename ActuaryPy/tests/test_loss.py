import math
import unittest
import numpy as np
from actuarypy import *

class LossTests(unittest.TestCase):
    def test_poisson_moments(self):
        f = PoissonFrequency(3)
        self.assertEqual((f.mean, f.variance), (3,3))
    def test_negative_binomial_moments(self):
        f = NegativeBinomialFrequency(4,.5)
        self.assertEqual((f.mean, f.variance), (4,8))
    def test_gamma_moments(self):
        s = GammaSeverity(2,100)
        self.assertEqual((s.mean,s.variance), (200,20000))
    def test_lognormal_moments(self):
        s = LognormalSeverity(0,1)
        self.assertAlmostEqual(s.mean, math.exp(.5))
        self.assertAlmostEqual(s.variance, (math.e-1)*math.e)
    def test_compound_moments(self):
        self.assertEqual(aggregate_moments(PoissonFrequency(2), ExponentialSeverity(100)), (200,40000))
    def test_overdispersed_moments(self):
        self.assertEqual(aggregate_moments(NegativeBinomialFrequency(4,.5), GammaSeverity(2,100)), (800,400000))
    def test_layer(self):
        np.testing.assert_array_equal(apply_layer([0,50,100,200,500],100,150), [0,0,0,100,150])
    def test_unlimited_layer(self):
        np.testing.assert_array_equal(apply_layer([0,100,500],100), [0,0,400])
    def test_zero_limit(self):
        np.testing.assert_array_equal(apply_layer([100,200],0,0), [0,0])
    def test_reproducible(self):
        f,s = PoissonFrequency(3),GammaSeverity(2,100)
        np.testing.assert_array_equal(simulate_aggregate(f,s,153,seed=123,batch_size=40),
                                      simulate_aggregate(f,s,153,seed=123,batch_size=40))
    def test_zero_frequency(self):
        np.testing.assert_array_equal(simulate_aggregate(PoissonFrequency(0),ExponentialSeverity(50),17,seed=1), np.zeros(17))
    def test_simulated_moments(self):
        f,s = PoissonFrequency(3),ExponentialSeverity(100)
        mean,var = aggregate_moments(f,s)
        x = simulate_aggregate(f,s,100_000,seed=42)
        self.assertLess(abs(x.mean()/mean-1), .025)
        self.assertLess(abs(x.var()/var-1), .04)
    def test_exponential_layer_expectation(self):
        f,s = PoissonFrequency(3),ExponentialSeverity(100)
        expected = 3*100*math.exp(-.5)*(-math.expm1(-1))
        x = simulate_aggregate(f,s,100_000,seed=7,deductible=50,limit=100)
        self.assertLess(abs(x.mean()/expected-1),.025)
    def test_layer_monotonicity_same_draws(self):
        f,s = PoissonFrequency(3),LognormalSeverity(4,.5)
        a = simulate_aggregate(f,s,500,seed=3)
        b = simulate_aggregate(f,s,500,seed=3,deductible=10,limit=75)
        self.assertTrue(np.all(b<=a))
    def test_premium(self):
        self.assertEqual(pure_premium(30000,100),300)
    def test_invalid_models(self):
        for fn,args in [(PoissonFrequency,(-1,)),(NegativeBinomialFrequency,(2,1)),(GammaSeverity,(0,1)),(LognormalSeverity,(0,-1)),(ExponentialSeverity,(float("inf"),))]:
            with self.assertRaises(ValueError): fn(*args)
    def test_invalid_simulation(self):
        f,s = PoissonFrequency(3),ExponentialSeverity(100)
        for kw in [{"trials":0},{"deductible":-1},{"limit":-1},{"batch_size":0}]:
            with self.assertRaises(ValueError): simulate_aggregate(f,s,**kw)
        with self.assertRaises(ValueError): apply_layer([1,-1])
        with self.assertRaises(ValueError): pure_premium(100,0)
    def test_allocation_guard(self):
        with self.assertRaises(ValueError):
            simulate_aggregate(PoissonFrequency(100),ExponentialSeverity(1),5,seed=1,max_claims_per_batch=1)
    def test_custom_frequency_validation(self):
        class Bad:
            def sample(self,rng,size): return np.full(size, 1.5)
        with self.assertRaises(ValueError): simulate_aggregate(Bad(),ExponentialSeverity(1),3)
