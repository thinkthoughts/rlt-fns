import unittest
from fractions import Fraction
from scripts.check_exact import rot, determinant3, check

class ExactTests(unittest.TestCase):
    def test_full_check(self):
        check()
    def test_determinant_sign(self):
        self.assertEqual(determinant3([[1,2,3],[0,1,4],[5,6,0]]),1)
    def test_degenerate(self):
        self.assertEqual(determinant3([[1,2,3],[1,2,3],[4,5,6]]),0)

if __name__=="__main__":
    unittest.main()
