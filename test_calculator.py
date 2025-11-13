import unittest
import importlib
import math

calc = importlib.import_module('calculator')

class TestCalculator(unittest.TestCase):

    def test_add(self):
        self.assertEqual(calc.add(2, 3), 5)
        self.assertEqual(calc.add(-1, 1), 0)

    def test_subtract(self):
        self.assertEqual(calc.subtract(5, 2), 3)

    def test_multiply(self):
        self.assertEqual(calc.multiply(3, 4), 12)

    def test_divide(self):
        self.assertAlmostEqual(calc.divide(7, 2), 3.5)
        with self.assertRaises(ZeroDivisionError):
            calc.divide(1, 0)

    def test_safe_eval_simple(self):
        self.assertEqual(calc.safe_eval('2+3*4'), 14)
        self.assertEqual(calc.safe_eval('-5 + 2'), -3)
        self.assertEqual(calc.safe_eval('2**3'), 8)
        self.assertEqual(calc.safe_eval('10 % 3'), 1)

    def test_safe_eval_bad(self):
        with self.assertRaises(Exception):
            calc.safe_eval('__import__("os").system("ls")')

if __name__ == '__main__':
    unittest.main()
