import unittest
from datetime import date

from main import (
    valid_amount,
    valid_pincode,
    stock_available,
    coupon_not_expired,
    payment_allowed,
    and_,
    or_,
    negate,
    calculate_tax,
    find_order_by_id
)


class TestOrderValidation(unittest.TestCase):

    def setUp(self):
        self.order = {
            "id": 101,
            "amount": 1000,
            "pincode": "600001",
            "stock": 5,
            "coupon_expiry": date(2027, 1, 1),
            "payment_mode": "UPI"
        }

    def test_valid_amount(self):
        self.assertTrue(valid_amount(self.order))

    def test_invalid_amount(self):
        self.order["amount"] = -100
        self.assertFalse(valid_amount(self.order))

    def test_valid_pincode(self):
        self.assertTrue(valid_pincode(self.order))

    def test_invalid_pincode(self):
        self.order["pincode"] = "123"
        self.assertFalse(valid_pincode(self.order))

    def test_stock_available(self):
        self.assertTrue(stock_available(self.order))

    def test_stock_unavailable(self):
        self.order["stock"] = 0
        self.assertFalse(stock_available(self.order))

    def test_coupon_expiry(self):
        self.assertTrue(coupon_not_expired(self.order))

    def test_payment_allowed(self):
        self.assertTrue(payment_allowed(self.order))

    def test_payment_not_allowed(self):
        self.order["payment_mode"] = "Cash"
        self.assertFalse(payment_allowed(self.order))

    def test_and_helper(self):
        rule = and_(valid_amount, valid_pincode)
        self.assertTrue(rule(self.order))

    def test_or_helper(self):
        rule = or_(valid_amount, stock_available)
        self.assertTrue(rule(self.order))

    def test_negate_helper(self):
        rule = negate(valid_amount)
        self.assertFalse(rule(self.order))

    def test_tax_calculation(self):
        self.assertEqual(calculate_tax(1000, 5), 50)

    def test_find_existing_order(self):
        result = find_order_by_id(101, [self.order])
        self.assertIsNotNone(result)

    def test_find_missing_order(self):
        result = find_order_by_id(999, [self.order])
        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
