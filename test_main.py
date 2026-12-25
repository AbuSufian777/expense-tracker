import unittest

from main import valid_amount, valid_date


class ValidationTest(unittest.TestCase):
    def test_valid_date(self):
        self.assertTrue(valid_date("2026-12-25"))

    def test_invalid_date(self):
        self.assertFalse(valid_date("25-12-2026"))
        self.assertFalse(valid_date("2026-02-30"))

    def test_valid_amount(self):
        self.assertTrue(valid_amount(120.5))

    def test_invalid_amount(self):
        self.assertFalse(valid_amount(0))
        self.assertFalse(valid_amount(-50))
        self.assertFalse(valid_amount(float("nan")))
        self.assertFalse(valid_amount(float("inf")))


if __name__ == "__main__":
    unittest.main()
