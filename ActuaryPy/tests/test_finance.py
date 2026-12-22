import unittest
from actuarypy import *

class FinanceTests(unittest.TestCase):
    def test_single_cashflow(self):
        self.assertAlmostEqual(present_value(121, .1, 2), 100)
        self.assertAlmostEqual(future_value(100, .1, 2), 121)
    def test_negative_rate(self):
        self.assertAlmostEqual(future_value(100, -.1, 2), 81)
    def test_fractional_period(self):
        self.assertAlmostEqual(future_value(100, .21, .5), 110)
    def test_annuity(self):
        self.assertAlmostEqual(annuity_present_value(100, .05, 3), sum(100/1.05**i for i in range(1,4)))
    def test_due(self):
        self.assertAlmostEqual(annuity_present_value(100, .05, 3, due=True), sum(100/1.05**i for i in range(3)))
    def test_zero_rate(self):
        self.assertEqual(annuity_present_value(100, 0, 3), 300)
    def test_near_zero_rate(self):
        self.assertAlmostEqual(annuity_present_value(100, 1e-12, 3), 300, places=7)
    def test_zero_periods(self):
        self.assertEqual(annuity_present_value(100, .05, 0), 0)
    def test_cashflows(self):
        self.assertAlmostEqual(cashflow_present_value([-100, 110], .1), 0)
    def test_amortization(self):
        rows = loan_schedule(1000, .01, 12)
        self.assertEqual(len(rows), 12)
        self.assertEqual(rows[-1].balance, 0)
        self.assertAlmostEqual(sum(row.principal for row in rows), 1000)
        self.assertAlmostEqual(rows[0].interest, 10)
        for row in rows:
            self.assertAlmostEqual(row.payment, row.interest+row.principal)
    def test_zero_rate_loan(self):
        self.assertEqual([row.payment for row in loan_schedule(120,0,3)], [40,40,40])
    def test_invalid_inputs(self):
        for args in [(100,-1,4),(100,.05,-1),(100,float("nan"),3)]:
            with self.assertRaises(ValueError): present_value(*args)
        with self.assertRaises(ValueError): annuity_present_value(1,.1,2.5)
        with self.assertRaises(ValueError): loan_schedule(0,.1,4)
