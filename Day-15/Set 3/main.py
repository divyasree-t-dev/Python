
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

# ============================================================
# TASK 1: DUE DATE AND OVERDUE DAYS
# ============================================================

def calculate_due_date(invoice_date):
    return invoice_date + timedelta(days=30)


def calculate_overdue_days(due_date, current_date):
    return max(0, (current_date - due_date).days)


today = date(2026, 12, 2)

invoice_date = date(2026, 10, 20)
due_date = calculate_due_date(invoice_date)
overdue = calculate_overdue_days(due_date, today)

print("\n========== TASK 1: DUE DATE CALCULATION ==========")
print("Invoice Date:", invoice_date)
print("Due Date:", due_date)
print("Current Date:", today)
print("Overdue Days:", overdue)


# ============================================================
# TASK 2: TIME-ZONE CONVERSION
# ============================================================

def convert_timezone(timestamp, target_timezone):
    if timestamp.tzinfo is None or timestamp.utcoffset() is None:
        raise ValueError("Timestamp must be timezone-aware")

    return timestamp.astimezone(ZoneInfo(target_timezone))


utc_zone = ZoneInfo("UTC")
kolkata_zone = ZoneInfo("Asia/Kolkata")
new_york_zone = ZoneInfo("America/New_York")

utc_timestamp = datetime(
    2026, 12, 2, 10, 30,
    tzinfo=utc_zone
)

kolkata_time = convert_timezone(
    utc_timestamp, "Asia/Kolkata"
)

new_york_time = convert_timezone(
    utc_timestamp, "America/New_York"
)

print("\n========== TASK 2: TIME-ZONE CONVERSION ==========")
print("UTC Time:", utc_timestamp)
print("Kolkata Time:", kolkata_time)
print("New York Time:", new_york_time)


# Five time-zone and boundary scenarios

timezone_cases = [
    datetime(2026, 12, 2, 10, 30, tzinfo=timezone.utc),
    datetime(2026, 12, 2, 23, 30, tzinfo=timezone.utc),
    datetime(2026, 3, 8, 6, 30, tzinfo=timezone.utc),
    datetime(2026, 3, 8, 7, 30, tzinfo=timezone.utc),
    datetime(2026, 6, 15, 12, 0, tzinfo=timezone.utc)
]

print("\n========== FIVE TIME-ZONE CASES ==========")

for index, timestamp in enumerate(timezone_cases, start=1):
    print(f"\nCase {index}")
    print("UTC:", timestamp)
    print(
        "Asia/Kolkata:",
        convert_timezone(timestamp, "Asia/Kolkata")
    )
    print(
        "America/New_York:",
        convert_timezone(timestamp, "America/New_York")
    )


# Naive versus aware datetime

naive_datetime = datetime(2026, 12, 2, 10, 30)

aware_datetime = datetime(
    2026, 12, 2, 10, 30,
    tzinfo=timezone.utc
)

print("\n========== NAIVE VS AWARE ==========")
print("Naive Datetime:", naive_datetime)
print("Aware Datetime:", aware_datetime)
print("Naive tzinfo:", naive_datetime.tzinfo)
print("Aware tzinfo:", aware_datetime.tzinfo)


# ============================================================
# TASK 3: NEXT WORKING DAY
# ============================================================

def next_working_day(start_date, holidays):
    next_day = start_date + timedelta(days=1)

    while next_day.weekday() >= 5 or next_day in holidays:
        next_day += timedelta(days=1)

    return next_day


holidays = [
    date(2026, 12, 4),
    date(2026, 12, 7)
]

starting_date = date(2026, 12, 3)

working_day = next_working_day(
    starting_date, holidays
)

print("\n========== TASK 3: NEXT WORKING DAY ==========")
print("Starting Date:", starting_date)
print("Holidays:", holidays)
print("Next Working Day:", working_day)


# ============================================================
# TASK 4: OPTIONAL / NONE HANDLING
# ============================================================

invoices = [
    {
        "id": 201,
        "customer": "Asha",
        "invoice_date": date(2026, 10, 1),
        "amount": 15000
    },
    {
        "id": 202,
        "customer": "Bala",
        "invoice_date": date(2026, 10, 15),
        "amount": 25000
    },
    {
        "id": 203,
        "customer": "Charan",
        "invoice_date": date(2026, 11, 10),
        "amount": 10000
    },
    {
        "id": 204,
        "customer": "Divya",
        "invoice_date": date(2026, 11, 1),
        "amount": 30000
    },
    {
        "id": 205,
        "customer": "Ezhil",
        "invoice_date": date(2026, 11, 20),
        "amount": 20000
    }
]


def find_invoice_by_id(
    invoice_id: int,
    invoice_list: list[dict]
) -> dict | None:

    for invoice in invoice_list:
        if invoice["id"] == invoice_id:
            return invoice

    return None


print("\n========== TASK 4: INVOICE SEARCH ==========")

if (found_invoice := find_invoice_by_id(201, invoices)) is not None:
    print("Invoice Found:", found_invoice)
else:
    print("Invoice Not Found")


if (missing_invoice := find_invoice_by_id(999, invoices)) is not None:
    print("Invoice Found:", missing_invoice)
else:
    print("Invoice Not Found")


# ============================================================
# TASK 5: SORT OVERDUE INVOICES
# ============================================================

overdue_invoices = []

for invoice in invoices:
    invoice_due_date = calculate_due_date(
        invoice["invoice_date"]
    )

    days_overdue = calculate_overdue_days(
        invoice_due_date, today
    )

    if days_overdue > 0:
        overdue_invoices.append({
            "id": invoice["id"],
            "customer": invoice["customer"],
            "amount": invoice["amount"],
            "due_date": invoice_due_date,
            "days_overdue": days_overdue
        })


sorted_overdue = sorted(
    overdue_invoices,
    key=lambda invoice: (
        invoice["days_overdue"],
        invoice["amount"]
    ),
    reverse=True
)

print("\n========== TASK 5: OVERDUE INVOICES ==========")

for invoice in sorted_overdue:
    print(
        f"Invoice ID: {invoice['id']} | "
        f"Customer: {invoice['customer']} | "
        f"Amount: {invoice['amount']} | "
        f"Due Date: {invoice['due_date']} | "
        f"Overdue Days: {invoice['days_overdue']}"
    )


# ============================================================
# PROGRAM COMPLETED
# ============================================================

print("\nInvoice Date-Time Calculator Completed Successfully!")
