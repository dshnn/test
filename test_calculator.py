import unittest
from calculator import divide


class TestCalculator(unittest.TestCase):

    def test_normal_division(self):
        self.assertEqual(divide(10, 2), 5)

    def test_zero_numerator(self):
        self.assertEqual(divide(0, 2), 0)

    def test_division_by_zero(self):
        with self.assertRaises(ZeroDivisionError):
            divide(10, 0)


if __name__ == "__main__":
    unittest.main()
