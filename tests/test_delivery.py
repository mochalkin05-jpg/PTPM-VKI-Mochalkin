import unittest

from src.delivery_service import calculate_delivery_cost


class DeliveryTests(unittest.TestCase):
    def test_minimum(self):
        result = calculate_delivery_cost(0.1, 1, "обычный")
        self.assertEqual(result, (205, "2026-09-04"))

    def test_maximum(self):
        result = calculate_delivery_cost(50, 5000, "обычный")
        self.assertEqual(result, (37800, "2026-09-13"))

    def test_weight_low(self):
        result = calculate_delivery_cost(0.09, 1, "обычный")
        self.assertEqual(result, (-1, "0000-00-00"))

    def test_weight_high(self):
        result = calculate_delivery_cost(50.01, 1, "обычный")
        self.assertEqual(result, (-1, "0000-00-00"))

    def test_distance_low(self):
        result = calculate_delivery_cost(1, 0, "обычный")
        self.assertEqual(result, (-1, "0000-00-00"))

    def test_distance_high(self):
        result = calculate_delivery_cost(1, 5001, "обычный")
        self.assertEqual(result, (-1, "0000-00-00"))

    def test_five_kg(self):
        result = calculate_delivery_cost(5, 100, "обычный")
        self.assertEqual(result, (700, "2026-09-04"))

    def test_over_five(self):
        result = calculate_delivery_cost(5.01, 100, "обычный")
        self.assertEqual(result, (840, "2026-09-04"))

    def test_under_twenty(self):
        result = calculate_delivery_cost(19.99, 100, "обычный")
        self.assertEqual(result, (840, "2026-09-04"))

    def test_twenty(self):
        result = calculate_delivery_cost(20, 100, "обычный")
        self.assertEqual(result, (1050, "2026-09-04"))

    def test_fragile(self):
        result = calculate_delivery_cost(1, 100, "хрупкий")
        self.assertEqual(result, (1000, "2026-09-04"))

    def test_dangerous(self):
        result = calculate_delivery_cost(1, 100, "опасный")
        self.assertEqual(result, (1700, "2026-09-04"))

    def test_unknown(self):
        result = calculate_delivery_cost(1, 100, "письмо")
        self.assertEqual(result, (-1, "0000-00-00"))

    def test_full_day(self):
        result = calculate_delivery_cost(1, 500, "обычный")
        self.assertEqual(result, (2700, "2026-09-04"))

    def test_partial_day(self):
        result = calculate_delivery_cost(1, 501, "обычный")
        self.assertEqual(result, (2705, "2026-09-05"))

    def test_two_days(self):
        result = calculate_delivery_cost(1, 1000, "обычный")
        self.assertEqual(result, (5200, "2026-09-05"))

    def test_express_short(self):
        result = calculate_delivery_cost(1, 1, "обычный", True)
        self.assertEqual(result, (410, "2026-09-04"))

    def test_express_odd_days(self):
        result = calculate_delivery_cost(1, 1500, "обычный", True)
        self.assertEqual(result, (15400, "2026-09-05"))

    def test_express_even_days(self):
        result = calculate_delivery_cost(1, 2000, "обычный", True)
        self.assertEqual(result, (20400, "2026-09-05"))

    def test_express_fragile(self):
        result = calculate_delivery_cost(20, 100, "хрупкий", True)
        self.assertEqual(result, (2700, "2026-09-04"))

    def test_nan_weight(self):
        result = calculate_delivery_cost(float("nan"), 10, "обычный")
        self.assertEqual(result, (-1, "0000-00-00"))

    def test_fractional_distance(self):
        result = calculate_delivery_cost(1, 2.5, "обычный")
        self.assertEqual(result, (-1, "0000-00-00"))

    def test_boolean_weight(self):
        result = calculate_delivery_cost(True, 100, "обычный")
        self.assertEqual(result, (-1, "0000-00-00"))

    def test_text_weight(self):
        result = calculate_delivery_cost("5", 10, "обычный")
        self.assertEqual(result, (-1, "0000-00-00"))

    def test_express_flag(self):
        result = calculate_delivery_cost(1, 1, "обычный", 1)
        self.assertEqual(result, (-1, "0000-00-00"))
