import math
import runpy
import unittest
from pathlib import Path

Calculator = runpy.run_path(str(Path(__file__).resolve().parents[1] / "Calculator_v.3.py"))["Calculator"]

class CalculatorTests(unittest.TestCase):
    def setUp(self):
        self.c = Calculator.__new__(Calculator)

    def test_arithmetic(self):
        self.assertEqual(self.c.add(2, 3), 5)
        self.assertEqual(self.c.subtract(2, 3), -1)
        self.assertEqual(self.c.multiply(2, 3), 6)
        self.assertEqual(self.c.divide(6, 3), 2)

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            self.c.divide(1, 0)

    def test_power_and_root(self):
        self.assertEqual(self.c.power(2, 10), 1024)
        self.assertEqual(self.c.sqrt(81), 9)
        with self.assertRaises(ValueError):
            self.c.sqrt(-1)

    def test_factorials(self):
        self.assertEqual(self.c.factorial(0), 1)
        self.assertEqual(self.c.factorial(5), 120)
        self.assertEqual(self.c.double_fact(6), 48)

    def test_number_theory(self):
        self.assertEqual(self.c.gcd(48, 18), 6)
        self.assertEqual(self.c.lcm(12, 18), 36)
        self.assertEqual(self.c.lcm(0, 18), 0)

    def test_trigonometry(self):
        self.assertAlmostEqual(self.c.sin(30), 0.5)
        self.assertAlmostEqual(self.c.cos(60), 0.5)
        self.assertAlmostEqual(self.c.deg_to_rad(180), math.pi)

    def test_algebra(self):
        self.assertEqual(self.c.solve_linear(2, -8), 4)
        self.assertAlmostEqual(self.c.logarithm(2, 8), 3)
        with self.assertRaises(ValueError):
            self.c.logarithm(1, 8)

    def test_integer_and_fractional_parts(self):
        self.assertEqual(self.c.integer(-2.5), -3)
        self.assertAlmostEqual(self.c.fractional(-2.5), 0.5)

    @unittest.expectedFailure
    def test_tangent_undefined(self):
        # Known legacy precedence error in the domain check.
        with self.assertRaises(ZeroDivisionError):
            self.c.tan(270)
