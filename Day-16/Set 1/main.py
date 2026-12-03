
import csv
import random
from collections import Counter, defaultdict
from contextlib import contextmanager
from datetime import datetime


# ============================================================
# TASK 1 & 3: CUSTOM EXCEPTION HIERARCHY
# ============================================================

class PaymentError(Exception):
    """Base exception for payment processing."""
    pass


class ValidationError(PaymentError):
    """Raised when payment validation fails."""
    pass


class ReconciliationError(PaymentError):
    """Raised when payment reconciliation fails."""
    pass


class InvalidAmountError(ValidationError):
    """Raised when payment amount is invalid."""
    pass


# ============================================================
# TASK 2: CUSTOM CONTEXT MANAGER
# ============================================================

@contextmanager
def audit_manager(filename):
    log_file = open(filename, "w", encoding="utf-8")

    try:
        log_file.write("PAYMENT PROCESSING AUDIT LOG\n")
        log_file.write("=" * 50 + "\n")
        yield log_file

    finally:
        log_file.write("\nAudit processing completed.\n")
        log_file.close()


# ============================================================
# PAYMENT VALIDATION
# ============================================================

def validate_payment(row):

    required_fields = ["payment_id", "customer", "amount", "mode"]

    for field in required_fields:
        if field not in row:
            raise KeyError(f"Missing field: {field}")

    try:
        amount = float(row["amount"])

    except ValueError as error:
        raise InvalidAmountError(
            "Amount must be numeric"
        ) from error

    if amount <= 0:
        raise InvalidAmountError("Amount must be greater than zero")

    if row["mode"] not in ["UPI", "Card", "NetBanking", "Cash"]:
        raise ValidationError("Invalid payment mode")

    return amount


# ============================================================
# TASK 1: READ AND PROCESS CSV FILE
# ============================================================

def process_payments():

    valid_payments = []
    error_types = []
    mode_totals = defaultdict(float)

    with audit_manager("audit.log") as audit:

        with open("payments.csv", "r", newline="", encoding="utf-8") as file:

            reader = csv.DictReader(file)

            for row in reader:

                try:
                    amount = validate_payment(row)

                    # Example reconciliation validation
                    if row["payment_id"].endswith("999"):
                        raise ReconciliationError(
                            "Payment reconciliation failed"
                        )

                    valid_payments.append(row)

                    mode_totals[row["mode"]] += amount

                    audit.write(
                        f"SUCCESS: {row['payment_id']} | Amount: {amount}\n"
                    )

                # Specific exception handlers first
                except InvalidAmountError as error:
                    error_types.append(type(error).__name__)
                    audit.write(f"INVALID AMOUNT: {row}\n")

                except KeyError as error:
                    error_types.append(type(error).__name__)
                    audit.write(f"MISSING FIELD: {error}\n")

                except ValueError as error:
                    error_types.append(type(error).__name__)
                    audit.write(f"VALUE ERROR: {error}\n")

                except ValidationError as error:
                    error_types.append(type(error).__name__)
                    audit.write(f"VALIDATION ERROR: {error}\n")

                except ReconciliationError as error:
                    error_types.append(type(error).__name__)
                    audit.write(f"RECONCILIATION ERROR: {error}\n")

                except PaymentError as error:
                    error_types.append(type(error).__name__)
                    audit.write(f"PAYMENT ERROR: {error}\n")

    # ========================================================
    # SAVE VALID PAYMENTS
    # ========================================================

    with open("output.csv", "w", newline="", encoding="utf-8") as file:

        if valid_payments:
            writer = csv.DictWriter(
                file,
                fieldnames=valid_payments[0].keys()
            )

            writer.writeheader()
            writer.writerows(valid_payments)

    # ========================================================
    # TASK 5: COUNTER AND COMPREHENSIONS
    # ========================================================

    error_summary = Counter(error_types)

    total_records = len(valid_payments) + len(error_types)

    # ========================================================
    # GENERATE ERROR SUMMARY REPORT
    # ========================================================

    with open("error_summary.txt", "w", encoding="utf-8") as report:

        report.write("PAYMENT PROCESSING SUMMARY\n")
        report.write("=" * 45 + "\n")

        report.write(f"Total records processed: {total_records}\n")
        report.write(f"Successful payments: {len(valid_payments)}\n")
        report.write(f"Failed payments: {len(error_types)}\n")

        report.write("\nFAILURES PER ERROR TYPE\n")
        report.write("-" * 30 + "\n")

        for error, count in error_summary.items():
            report.write(f"{error}: {count}\n")

        report.write("\nTOTAL AMOUNT PER PAYMENT MODE\n")
        report.write("-" * 30 + "\n")

        for mode, total in mode_totals.items():
            report.write(f"{mode}: Rs. {total:.2f}\n")

    # ========================================================
    # DISPLAY RESULTS
    # ========================================================

    print("\n" + "=" * 55)
    print("PAYMENT FILE INGESTION SYSTEM")
    print("=" * 55)

    print(f"Total records processed : {total_records}")
    print(f"Successful payments     : {len(valid_payments)}")
    print(f"Failed payments         : {len(error_types)}")

    print("\nFAILURES PER ERROR TYPE")

    for error, count in error_summary.items():
        print(f"{error}: {count}")

    print("\nTOTAL AMOUNT PER PAYMENT MODE")

    for mode, total in mode_totals.items():
        print(f"{mode}: Rs. {total:.2f}")

    print("\nGenerated Files:")
    print("1. output.csv")
    print("2. audit.log")
    print("3. error_summary.txt")


# ============================================================
# TASK 4: ANTI-PATTERN EXPLANATION
# ============================================================

def anti_pattern_explanation():

    print("\nTASK 4: EXCEPTION HANDLING IMPROVEMENTS")

    print("""
ANTI-PATTERN 1:

    try:
        amount = float(value)
    except:
        pass

FIX:
    except ValueError as error:
        raise InvalidAmountError("Invalid amount") from error

REASON:
    Specific exceptions identify the actual problem.
    Exception chaining preserves the original cause.

ANTI-PATTERN 2:

    try:
        process_payment()
    except Exception:
        print("Something went wrong")

FIX:
    except ValidationError as error:
        print(f"Validation failed: {error}")

REASON:
    Specific handling avoids hiding unexpected errors.
    Errors are logged instead of silently ignored.
    """)


# ============================================================
# GENERATE SAMPLE INPUT FILE (200 RECORDS)
# ============================================================

def generate_sample_data():

    random.seed(42)

    modes = ["UPI", "Card", "NetBanking", "Cash"]

    with open("payments.csv", "w", newline="", encoding="utf-8") as file:

        fieldnames = ["payment_id", "customer", "amount", "mode"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for i in range(1, 201):

            amount = round(random.uniform(100, 10000), 2)

            row = {
                "payment_id": f"PAY{i:03d}",
                "customer": f"Customer{i}",
                "amount": amount,
                "mode": random.choice(modes)
            }

            # Add different invalid records
            if i % 25 == 0:
                row["amount"] = "invalid"

            elif i % 30 == 0:
                row["amount"] = -500

            elif i % 40 == 0:
                row["amount"] = 0

            elif i % 50 == 0:
                row["mode"] = "Bitcoin"

            writer.writerow(row)


# ============================================================
# MAIN FUNCTION
# ============================================================

if __name__ == "__main__":

    generate_sample_data()

    print("Sample payment CSV generated successfully.")

    process_payments()

    anti_pattern_explanation()
