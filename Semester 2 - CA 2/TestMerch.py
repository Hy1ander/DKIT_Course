# CA2 - Discount comparison

import unittest
from Merch import calculate_discount


class TestMerch(unittest.TestCase):

    # Equivalence partitioning
    def test_no_discount(self):
        order_value = 25
        final_price = calculate_discount(order_value)
        self.assertEqual(final_price, 25.00)

    def test_five_percent(self):
        order_value = 80
        final_price = calculate_discount(order_value)
        self.assertEqual(final_price, 76.00)

    def test_ten_percent(self):
        order_value = 150
        final_price = calculate_discount(order_value)
        self.assertEqual(final_price, 135.00)

    def test_fifteen_percent(self):
        order_value = 300
        final_price = calculate_discount(order_value)
        self.assertEqual(final_price, 255.00)

    def test_negative_order(self):
        order_value = -20
        final_price = calculate_discount(order_value)
        self.assertEqual(final_price, None)

    def test_over_limit(self):
        order_value = 12000
        final_price = calculate_discount(order_value)
        self.assertEqual(final_price, None)

    def test_text(self):
        order_value = "80"
        final_price = calculate_discount(order_value)
        self.assertEqual(final_price, None)

    def test_boolean(self):
        order_value = True
        final_price = calculate_discount(order_value)
        self.assertEqual(final_price, None)

    def test_missing_value(self):
        order_value = None
        final_price = calculate_discount(order_value)
        self.assertEqual(final_price, None)

    # Boundary value analysis
    def test_below_zero(self):
        order_value = -0.01
        final_price = calculate_discount(order_value)
        self.assertEqual(final_price, None)

    def test_zero(self):
        order_value = 0
        final_price = calculate_discount(order_value)
        self.assertEqual(final_price, 0.00)

    def test_below_50(self):
        order_value = 49.99
        final_price = calculate_discount(order_value)
        self.assertEqual(final_price, 49.99)

    def test_at_50(self):
        order_value = 50
        final_price = calculate_discount(order_value)
        self.assertEqual(final_price, 47.50)

    def test_below_100(self):
        order_value = 99.99
        final_price = calculate_discount(order_value)
        self.assertEqual(final_price, 94.99)

    def test_at_100(self):
        order_value = 100
        final_price = calculate_discount(order_value)
        self.assertEqual(final_price, 90.00)

    def test_below_200(self):
        order_value = 199.99
        final_price = calculate_discount(order_value)
        self.assertEqual(final_price, 179.99)

    def test_at_200(self):
        order_value = 200
        final_price = calculate_discount(order_value)
        self.assertEqual(final_price, 170.00)

    def test_at_limit(self):
        order_value = 10000
        final_price = calculate_discount(order_value)
        self.assertEqual(final_price, 8500.00)

    def test_above_limit(self):
        order_value = 10000.01
        final_price = calculate_discount(order_value)
        self.assertEqual(final_price, None)

    # Rounding
    def test_round_down(self):
        order_value = 75.16
        final_price = calculate_discount(order_value)
        self.assertEqual(final_price, 71.40)

    def test_round_up(self):
        order_value = 125.23
        final_price = calculate_discount(order_value)
        self.assertEqual(final_price, 112.71)


if __name__ == "__main__":
    unittest.main()
