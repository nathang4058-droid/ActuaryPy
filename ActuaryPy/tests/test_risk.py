import unittest
from actuarypy import value_at_risk, expected_shortfall, summarize_losses

class RiskTests(unittest.TestCase):
    def test_var_inverse_cdf(self):
        self.assertEqual(value_at_risk([40,10,30,20],.75),30)
    def test_expected_shortfall(self):
        self.assertEqual(expected_shortfall([10,20,30,40],.5),35)
    def test_fractional_tail(self):
        self.assertAlmostEqual(expected_shortfall([10,20,30,40],.625),(40+.5*30)/1.5)
    def test_ties(self):
        self.assertAlmostEqual(expected_shortfall([0,20,20,20],.7),20)
    def test_tiny_tail(self):
        self.assertAlmostEqual(expected_shortfall([0,5],.999),5)
    def test_summary(self):
        s = summarize_losses([0,10],.5)
        self.assertEqual((s.mean,s.standard_deviation,s.var,s.expected_shortfall,s.trials),(5,5,0,10,2))
    def test_invalid(self):
        for x in [[],[-1],[float("nan")],[[1,2]]]:
            with self.assertRaises(ValueError): value_at_risk(x)
        for c in [0,1,1.1]:
            with self.assertRaises(ValueError): expected_shortfall([0,1],c)
