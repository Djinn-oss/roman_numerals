import unittest

from roman_numerals import roman


class RomanNumeralsTest(unittest.TestCase):
    def test_conversions(self):
        cases = {
            1: "I",
            4: "IV",
            9: "IX",
            14: "XIV",
            40: "XL",
            90: "XC",
            400: "CD",
            900: "CM",
            1004: "MIV",
            1996: "MCMXCVI",
            2026: "MMXXVI",
            3999: "MMMCMXCIX",
        }
        for number, expected in cases.items():
            with self.subTest(number=number):
                self.assertEqual(roman(number), expected)


if __name__ == "__main__":
    unittest.main()
