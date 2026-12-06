import unittest
from slo_monitor import p95,evaluate
class TestSLO(unittest.TestCase):
    def test_one(self): self.assertEqual(p95([20]),20)
    def test_rank(self): self.assertEqual(p95(list(range(1,101))),95)
    def test_breach(self): self.assertTrue(evaluate([320],250)["breach"])
    def test_equal(self): self.assertFalse(evaluate([250],250)["breach"])
    def test_empty(self):
        with self.assertRaises(ValueError): p95([])
    def test_negative(self):
        with self.assertRaises(ValueError): p95([-1])
