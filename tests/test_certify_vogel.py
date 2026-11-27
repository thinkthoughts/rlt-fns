import unittest
from fractions import Fraction as Q
from scripts.certify_vogel import (point, outward, add, mul, div, sqrt,
                                  pi_interval, cos_interval, det3, certificate, atan_inv)

class VogelTests(unittest.TestCase):
    def test_float_rejected(self):
        with self.assertRaises(TypeError):
            point(0.1)
    def test_atan_domain(self):
        with self.assertRaises(ValueError):
            atan_inv(1)
    def test_outward(self):
        a,b=outward(Q(-1,3),Q(1,3))
        self.assertLessEqual(a,Q(-1,3))
        self.assertGreaterEqual(b,Q(1,3))
    def test_product_signs(self):
        self.assertEqual(mul((Q(-2),Q(3)),(Q(-4),Q(5))), (Q(-12),Q(15)))
    def test_division_zero(self):
        with self.assertRaises(ValueError):
            div(point(1),(Q(-1),Q(1)))
    def test_sqrt(self):
        a,b=sqrt(point(5))
        self.assertTrue(0<=a and a*a<=5<=b*b)
    def test_pi(self):
        a,b=pi_interval()
        self.assertTrue(Q(314159265358979323846,10**20)<a<=b<Q(314159265358979323847,10**20))
    def test_cos_zero(self):
        a,b=cos_interval(point(0))
        self.assertTrue(a<=1<=b)
    def test_cos_range(self):
        with self.assertRaises(ValueError):
            cos_interval(point(5))
    def test_determinant_identity(self):
        self.assertEqual(det3([[point(int(i==j)) for j in range(3)] for i in range(3)]),point(1))
    def test_certificate(self):
        a,b=certificate()
        self.assertEqual(a,Q(67230883574507370657,62500000000000000000000))
        self.assertEqual(b,Q(268923534298029482913,250000000000000000000000))
        self.assertTrue(Q(1075694,10**9)<a<=b<Q(1075695,10**9))
