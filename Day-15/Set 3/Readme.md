
# Day 15 - Set 3: Invoice Due-Date and Time-Zone Calculator

## Business Scenario

A global billing team calculates invoice due dates and overdue days
for customers in different time zones.

## Tasks Implemented

### Task 1 - Due Date Calculation
- Used datetime and timedelta.
- Calculated invoice due date as invoice date + 30 days.
- Calculated overdue days.
- Handled invoices that are not yet overdue.

### Task 2 - Time-Zone Conversion
Used zoneinfo to convert timestamps between:
- UTC
- Asia/Kolkata
- America/New_York

Demonstrated naive and timezone-aware datetimes.
Included five time-zone scenarios.

### Task 3 - Next Working Day
Implemented next_working_day().
- Skips Saturdays.
- Skips Sundays.
- Skips supplied holidays.

### Task 4 - None Handling
Implemented find_invoice_by_id().
- Returns an invoice or None.
- Uses dict | None return annotation.
- Uses a guard clause with the walrus operator.

### Task 5 - Overdue Invoice Sorting
Used sorted() with a lambda key.
Sorted invoices by:
1. Days overdue.
2. Invoice amount.

## Execution

Run the program:

```bash
python main.py
```

Run unit tests:

```bash
python -m unittest -v test_main.py
```

## Expected Results

- Invoice due date calculated correctly.
- Overdue days calculated correctly.
- UTC, Kolkata and New York conversions displayed.
- Five time-zone cases displayed.
- Weekends and holidays skipped.
- Existing and missing invoices handled.
- Overdue invoices sorted correctly.
- All unit tests should pass.

## Python Concepts

- datetime
- timedelta
- timezone
- zoneinfo
- Naive and aware datetime
- Optional return values
- Guard clauses
- Walrus operator
- sorted()
- Lambda functions
