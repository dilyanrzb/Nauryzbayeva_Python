import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from main import check_number, check_name, find_multiples, main


class TestCheckNumber(unittest.TestCase):
    # check the boundary value and values on both sides
    def test_greater_than_seven(self):
        self.assertEqual(check_number(8), "Hello")

    def test_equal_to_seven(self):
        self.assertIsNone(check_number(7))

    def test_less_than_seven(self):
        self.assertIsNone(check_number(6))

    def test_decimal(self):
        self.assertEqual(check_number(7.1), "Hello")

    def test_negative_number(self):
        self.assertIsNone(check_number(-5))


class TestCheckName(unittest.TestCase):
    def test_matching_name(self):
        self.assertEqual(check_name("John"), "Hello, John")

    def test_different_name(self):
        self.assertEqual(check_name("Alice"), "There is no such name")

    # the name should match exactly
    def test_lowercase_name(self):
        self.assertEqual(check_name("john"), "There is no such name")

    def test_empty_name(self):
        self.assertEqual(check_name(""), "There is no such name")


class TestFindMultiples(unittest.TestCase):
    def test_mixed_numbers(self):
        self.assertEqual(find_multiples([1, 3, 5, 6, 9]), [3, 6, 9])

    def test_no_multiples(self):
        self.assertEqual(find_multiples([1, 2, 4]), [])

    def test_empty_array(self):
        self.assertEqual(find_multiples([]), [])

    def test_zero_and_negative_numbers(self):
        self.assertEqual(find_multiples([-6, -1, 0, 3]), [-6, 0, 3])

    def test_repeated_numbers(self):
        self.assertEqual(find_multiples([3, 3, 4, 6]), [3, 3, 6])


class TestConsole(unittest.TestCase):
    # check the output with simulated user input
    def test_valid_input(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=["10", "John", "1 3 6"]):
            with redirect_stdout(output):
                main()

        self.assertEqual(
            output.getvalue(),
            "Hello\nHello, John\nMultiples of 3: [3, 6]\n"
        )

    def test_invalid_input(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=[
            "abc", "nan", "7", "Alice", "1 a 3", "1 3 6"
        ]):
            with redirect_stdout(output):
                main()

        self.assertEqual(
            output.getvalue(),
            "Please enter a valid number.\n"
            "Please enter a valid number.\n"
            "There is no such name\n"
            "Please enter valid integers.\n"
            "Multiples of 3: [3, 6]\n"
        )


if __name__ == "__main__":
    unittest.main()
