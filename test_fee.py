import unittest

from fee import calculate_fee


class CalculateFeeTests(unittest.TestCase):
    def test_standard_fee(self):
        self.assertEqual(calculate_fee("standard", 1), 100)

    def test_express_fee(self):
        self.assertEqual(calculate_fee("express", 1), 200)

    def test_unknown_delivery_type_raises_value_error(self):
        with self.assertRaises(ValueError):
            calculate_fee("overnight", 1)

    def test_zero_quantity_raises_value_error(self):
        with self.assertRaises(ValueError):
            calculate_fee("standard", 0)


if __name__ == "__main__":
    unittest.main()
