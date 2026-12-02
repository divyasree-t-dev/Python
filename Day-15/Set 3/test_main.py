
import unittest

from datetime import date, datetime, timedelta, timezone

from main import (
    calculate_due_date,
    calculate_overdue_days,
    convert_timezone,
    next_working_day,
    find_invoice_by_id
)


class TestInvoiceDateTime(unittest.TestCase):

    def test_due_date(self):
        result = calculate_due_date(date(2026, 10, 20))
        self.assertEqual(result, date(2026, 11, 19))

    def test_overdue_days(self):
        result = calculate_overdue_days(
            date(2026, 11, 19),
            date(2026, 12, 2)
        )
        self.assertEqual(result, 13)

    def test_not_overdue(self):
        result = calculate_overdue_days(
            date(2026, 12, 10),
            date(2026, 12, 2)
        )
        self.assertEqual(result, 0)

    def test_due_today(self):
        result = calculate_overdue_days(
            date(2026, 12, 2),
            date(2026, 12, 2)
        )
        self.assertEqual(result, 0)

    def test_kolkata_timezone(self):
        timestamp = datetime(
            2026, 12, 2, 10, 30,
            tzinfo=timezone.utc
        )

        result = convert_timezone(
            timestamp, "Asia/Kolkata"
        )

        self.assertEqual(result.hour, 16)
        self.assertEqual(result.minute, 0)

    def test_new_york_timezone(self):
        timestamp = datetime(
            2026, 12, 2, 10, 30,
            tzinfo=timezone.utc
        )

        result = convert_timezone(
            timestamp, "America/New_York"
        )

        self.assertEqual(result.hour, 5)
        self.assertEqual(result.minute, 30)

    def test_naive_datetime_rejected(self):
        timestamp = datetime(2026, 12, 2, 10, 30)

        with self.assertRaises(ValueError):
            convert_timezone(timestamp, "Asia/Kolkata")

    def test_next_working_day(self):
        holidays = [date(2026, 12, 7)]

        result = next_working_day(
            date(2026, 12, 4), holidays
        )

        self.assertEqual(result, date(2026, 12, 8))

    def test_weekend_skip(self):
        result = next_working_day(
            date(2026, 12, 5), []
        )

        self.assertEqual(result, date(2026, 12, 7))

    def test_find_existing_invoice(self):
        invoices = [
            {"id": 201, "amount": 15000}
        ]

        result = find_invoice_by_id(201, invoices)

        self.assertIsNotNone(result)
        self.assertEqual(result["amount"], 15000)

    def test_find_missing_invoice(self):
        invoices = [
            {"id": 201, "amount": 15000}
        ]

        result = find_invoice_by_id(999, invoices)

        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
