import unittest
from calculate import calculate
from quadratic_formula import quadratic_formula
from binary_calculator import bin_to_dec, dec_to_bin, add_binary, subtract_binary, multiply_binary, divide_binary

class TestCalculator(unittest.TestCase):

    def test_calculate_add(self):
        self.assertEqual(calculate("add", 10, 5), 15)

    def test_calculate_subtract(self):
        self.assertEqual(calculate("subtract", 10, 5), 5)

    def test_calculate_multiply(self):
        self.assertEqual(calculate("multiply", 10, 5), 50)

    def test_calculate_divide(self):
        self.assertEqual(calculate("divide", 10, 5), 2)

    def test_calculate_invalid_operation(self):
        self.assertEqual(calculate("power", 10, 2), "Error: Invalid operation")

    def test_quadratic_formula_two_roots(self):
        roots = quadratic_formula(1, -3, 2)
        self.assertIsInstance(roots, tuple)
        self.assertEqual(sorted(roots), sorted((2.0, 1.0)))

    def test_quadratic_formula_one_root(self):
        self.assertEqual(quadratic_formula(1, -2, 1), 1.0)

    def test_quadratic_formula_no_real_roots(self):
        self.assertEqual(quadratic_formula(1, 1, 1), "No real roots (imaginary roots)")

    def test_bin_to_dec(self):
        self.assertEqual(bin_to_dec("1011"), 11)
        self.assertEqual(bin_to_dec("1111"), 15)

    def test_dec_to_bin(self):
        self.assertEqual(dec_to_bin(11), "1011")
        self.assertEqual(dec_to_bin(15), "1111")

    def test_add_binary(self):
        self.assertEqual(add_binary("101", "10"), "111") # 5 + 2 = 7
        self.assertEqual(add_binary("111", "1"), "1000") # 7 + 1 = 8

    def test_subtract_binary(self):
        self.assertEqual(subtract_binary("101", "10"), "11") # 5 - 2 = 3
        self.assertEqual(subtract_binary("111", "1"), "110") # 7 - 1 = 6
        self.assertEqual(subtract_binary("1000", "11"), "101") # 8 - 3 = 5

    def test_multiply_binary(self):
        self.assertEqual(multiply_binary("101", "10"), "1010") # 5 * 2 = 10
        self.assertEqual(multiply_binary("11", "11"), "1001") # 3 * 3 = 9

    def test_divide_binary(self):
        self.assertEqual(divide_binary("1010", "10"), "101") # 10 / 2 = 5
        self.assertEqual(divide_binary("100", "10"), "10") # 4 / 2 = 2
        with self.assertRaises(ValueError):
            divide_binary("101", "0") # Division by zero

if __name__ == '__main__':
    unittest.main()