import unittest

from sonar_dummy_python_oss.example import is_even


class IsEvenTest(unittest.TestCase):
    def test_integer_parity(self):
        for number, expected in ((2, True), (3, False), (0, True), (-2, True), (-3, False)):
            with self.subTest(number=number):
                self.assertIs(is_even(number), expected)


def test_is_even_large_odd_integer():
    assert is_even(2**53 + 1) is False
