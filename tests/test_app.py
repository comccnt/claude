"""Tests for the calculator functions in app.py."""

import unittest

from app import modulus


class TestModulus(unittest.TestCase):
    """Test cases for the modulus function."""

    def test_remainder_of_positive_numbers(self) -> None:
        """10 divided by 3 leaves a remainder of 1."""
        self.assertEqual(modulus(10, 3), 1)

    def test_no_remainder(self) -> None:
        """10 divided by 5 leaves no remainder."""
        self.assertEqual(modulus(10, 5), 0)

    def test_smaller_dividend(self) -> None:
        """When a is smaller than b, the remainder is a."""
        self.assertEqual(modulus(3, 10), 3)

    def test_zero_dividend(self) -> None:
        """0 divided by any number leaves a remainder of 0."""
        self.assertEqual(modulus(0, 7), 0)

    def test_negative_dividend(self) -> None:
        """Python's remainder takes the sign of the divisor."""
        self.assertEqual(modulus(-10, 3), 2)

    def test_negative_divisor(self) -> None:
        """A negative divisor gives a negative remainder."""
        self.assertEqual(modulus(10, -3), -2)

    def test_decimal_numbers(self) -> None:
        """Modulus also works with decimal numbers."""
        self.assertAlmostEqual(modulus(5.5, 2), 1.5)

    def test_modulus_by_zero_raises_error(self) -> None:
        """Dividing by zero raises a ZeroDivisionError."""
        with self.assertRaises(ZeroDivisionError):
            modulus(10, 0)


if __name__ == "__main__":
    unittest.main()
