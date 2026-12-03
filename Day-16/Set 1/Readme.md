# Day 16 – Set 1: Payment File Ingestion

## Project Overview
A Python-based Payment File Ingestion System that processes daily payment settlement records from a CSV file. It handles invalid records without stopping the entire processing pipeline and generates an audit log and error summary report.

## Technologies Used
- Python 3.13
- CSV module
- Exception Handling
- Custom Exceptions
- Context Managers
- Collections (`Counter`, `defaultdict`)
- Comprehensions

## Project Structure
```text
Set1_Payment_Ingestion/
│
├── main.py
├── payments.csv
├── output.csv
├── audit.log
├── error_summary.txt
└── README.md
```

## Tasks Implemented

### Task 1 – Payment File Processing
- Read 200 payment records from a CSV file.
- Handle `ValueError`, `KeyError`, and custom `InvalidAmountError`.
- Use exception chaining with `raise from`.

### Task 2 – Context Manager
- Implemented a custom context manager using `contextlib`.
- Ensures the audit log is closed after processing, even if an exception occurs.

### Task 3 – Custom Exception Hierarchy
Implemented the following hierarchy:

```text
PaymentError
├── ValidationError
│   └── InvalidAmountError
└── ReconciliationError
```

Used specific exception handlers before the parent exception handler.

### Task 4 – Anti-pattern Removal
- Removed bare `except` blocks.
- Avoided silently swallowing exceptions.
- Used specific exception handling and audit logging.

### Task 5 – Functional Data Processing
- Used `Counter` to count failures per error type.
- Used `defaultdict` to calculate total payment amounts per payment mode.
- Generated an error summary report.

## Generated Files
| File | Description |
|---|---|
| `payments.csv` | Input payment records (200 rows) |
| `output.csv` | Successfully processed payments |
| `audit.log` | Payment processing audit log |
| `error_summary.txt` | Error counts and payment-mode totals |

## How to Run

```bash
python main.py
```

The program automatically generates the sample input CSV, processes the records, and creates the output and report files.

## Expected Outcome
- Processes all 200 payment records.
- Separates valid and invalid payments.
- Continues processing when individual records fail.
- Generates an audit log and error summary report.

## Learning Outcome
Gained practical experience in Python exception handling, custom exception hierarchies, context managers, exception chaining, and functional data processing using comprehensions and collection utilities.
