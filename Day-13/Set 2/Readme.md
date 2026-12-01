
# Day 13 – Set 2: Invoice Text Formatter

## Business Scenario

A finance team generates plain-text invoices for thousands of
orders. The application compares string-building methods and
generates formatted invoice reports.

## Technologies Used

- Python 3.13
- String Handling
- f-Strings
- io.StringIO
- time.perf_counter()
- Dunder Methods
- typing.Final
- typing.Protocol

## Project Structure

```text
Day13_Set2_Invoice_Formatter/
│
├── main.py
├── invoice.py
├── printable.py
├── requirements.txt
└── README.md
```

## Tasks Completed

### Task 1 – String Performance Comparison

Compared three string-building approaches:

1. String concatenation using +=
2. String joining using ''.join()
3. String building using io.StringIO

Used time.perf_counter() to measure execution time
for 1,000 line items.

### Task 2 – Invoice Formatting

- Created Invoice and InvoiceLine classes.
- Used f-strings for formatting.
- Used aligned columns.
- Applied thousands separators.
- Used currency formatting.
- Generated invoice output using a triple-quoted template.

### Task 3 – Dunder Methods

Implemented:

- __str__(): Returns a readable representation for users.
- __repr__(): Returns a developer-friendly representation
  useful for debugging.

### Task 4 – typing.Final

- Declared TAX_RATE using typing.Final.
- Demonstrated the tax calculation.
- Reassignment of a Final variable is reported by static
  type checkers such as mypy and Pyright.

Note: Final does not enforce runtime immutability.

### Task 5 – Printable Protocol

- Created Printable Protocol with print_content().
- Implemented InvoicePrinter.
- Implemented ReceiptPrinter.
- Demonstrated structural typing without inheritance.

## Running the Project

```bash
python main.py
```

No external packages are required.

## Important Concepts

### String Building

- += repeatedly concatenates strings.
- join() efficiently combines strings from an iterable.
- StringIO provides a file-like buffer for building text.

### str() vs repr()

- str() is designed for readable output.
- repr() is designed for debugging and object representation.

### typing.Final

Final indicates that a variable should not be reassigned.
Static type checkers can identify invalid reassignment.

### Protocol

Protocol supports structural typing. A class can satisfy
a Protocol by implementing the required methods without
explicitly inheriting from it.

## Expected Output

The program displays:

- Execution time for all three string methods.
- Confirmation that generated strings match.
- A formatted invoice.
- str() and repr() demonstrations.
- Tax rate information.
- InvoicePrinter and ReceiptPrinter outputs.
