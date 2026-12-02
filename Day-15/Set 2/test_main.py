
import unittest

from main import (
    DiscountRule,
    calculate_original_fees,
    calculate_refactored_fees,
    Student,
    operations,
    discount_rules
)

from functools import reduce


class TestFeeDiscountEngine(unittest.TestCase):

    def test_early_bird_discount(self):
        rule = DiscountRule("Early Bird", 10)
        self.assertEqual(rule(10000), 9000)

    def test_sibling_discount(self):
        rule = DiscountRule("Sibling", 5)
        self.assertEqual(rule(10000), 9500)

    def test_scholarship_discount(self):
        rule = DiscountRule("Scholarship", 15)
        self.assertEqual(rule(10000), 8500)

    def test_combined_discounts(self):
        final_fee = reduce(
            lambda amount, rule: rule(amount),
            discount_rules,
            10000
        )

        self.assertEqual(final_fee, 7267.5)

    def test_procedural_and_functional_same(self):
        students = [
            {"name": "Asha", "fee": 10000,
             "attendance": 90, "marks": 95},
            {"name": "Bala", "fee": 12000,
             "attendance": 80, "marks": 85},
            {"name": "Charan", "fee": 11000,
             "attendance": 60, "marks": 92}
        ]

        self.assertEqual(
            calculate_original_fees(students),
            calculate_refactored_fees(students)
        )

    def test_dispatch_add(self):
        self.assertEqual(operations["add"](10, 5), 15)

    def test_dispatch_subtract(self):
        self.assertEqual(operations["subtract"](10, 5), 5)

    def test_dispatch_multiply(self):
        self.assertEqual(operations["multiply"](10, 5), 50)

    def test_student_bound_method(self):
        student = Student("Asha", 90)
        self.assertEqual(student.get_marks(), 90)

    def test_closure_late_binding_fix(self):
        functions = []

        for i in range(3):
            functions.append(lambda i=i: i)

        self.assertEqual(
            [function() for function in functions],
            [0, 1, 2]
        )


if __name__ == "__main__":
    unittest.main()
