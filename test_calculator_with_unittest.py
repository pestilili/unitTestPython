import unittest
from calculator import *

class TestCalculator(unittest.TestCase):
    def test_sum(self):
        self.assertEqual(sum(2,3), 5)
        self.assertEqual(sum(-2,3), 1)
        self.assertEqual(sum(-2,-3), -5)
        self.assertEqual(sum(-2,0), -2)

    def test_substract(self):
            self.assertEqual(substract(2,3), -1)
            self.assertEqual(substract(-2,3), -5)
            self.assertEqual(substract(-2,-3), 1)
            self.assertEqual(substract(-2,0), -2)

    def test_multiply(self):
            self.assertEqual(multiply(2,3), 6)
            self.assertEqual(multiply(-2,3), -6)
            self.assertEqual(multiply(-2,-3), 6)
            self.assertEqual(multiply(-2,0), 0)

    def test_divide(self):
            self.assertEqual(divide(6,3), 2)
            self.assertEqual(divide(-6,3), -2)
            self.assertEqual(divide(-6,-3), 2)
            self.assertEqual(divide(7,2), 3.5)
            self.assertEqual(round(divide(7,3),2), 2.33)

    def test_divide_by_zero(self):
        self.assertEqual(divide(6,0), "0-vál nem lehet osztani")                          