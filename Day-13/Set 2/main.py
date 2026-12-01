
from invoice import Invoice, InvoiceLine, TAX_RATE
from printable import (
    InvoicePrinter,
    ReceiptPrinter,
    print_document
)

import time
import io


# Task 1: String Performance Comparison

print("=" * 65)
print("TASK 1: STRING PERFORMANCE COMPARISON")
print("=" * 65)

items = [
    f"Product {i:04d} - Quantity: {i % 10 + 1}\n"
    for i in range(1000)
]

# Method 1: Using +=
start = time.perf_counter()

invoice_text = ""
for item in items:
    invoice_text += item

plus_time = time.perf_counter() - start


# Method 2: Using join()
start = time.perf_counter()

joined_text = "".join(items)

join_time = time.perf_counter() - start


# Method 3: Using StringIO
start = time.perf_counter()

buffer = io.StringIO()
for item in items:
    buffer.write(item)

stringio_text = buffer.getvalue()
buffer.close()

stringio_time = time.perf_counter() - start


print(f"Number of line items: {len(items)}")
print(f"+= method:       {plus_time:.6f} seconds")
print(f"join() method:   {join_time:.6f} seconds")
print(f"StringIO method: {stringio_time:.6f} seconds")

print("\nResult verification:")
print("+= and join equal:", invoice_text == joined_text)
print("join and StringIO equal:", joined_text == stringio_text)


# Task 2: Invoice Formatting

print("\n" + "=" * 65)
print("TASK 2: INVOICE TEXT FORMATTING")
print("=" * 65)

invoice_items = [
    InvoiceLine("Laptop", 2, 45000.00),
    InvoiceLine("Keyboard", 3, 1200.00),
    InvoiceLine("Mouse", 5, 500.00),
    InvoiceLine("Monitor", 2, 15000.00),
    InvoiceLine("Headphones", 4, 2500.00)
]

invoice = Invoice(
    invoice_number="INV-2026-001",
    customer="Divya",
    items=invoice_items
)

print(invoice.generate_report())


# Task 3: Dunder Methods

print("\n" + "=" * 65)
print("TASK 3: DUNDER METHODS")
print("=" * 65)

print("Invoice using str():")
print(str(invoice))

print("\nInvoice using repr():")
print(repr(invoice))

print("\nInvoiceLine using str():")
print(str(invoice_items[0]))

print("\nInvoiceLine using repr():")
print(repr(invoice_items[0]))


# Task 4: typing.Final

print("\n" + "=" * 65)
print("TASK 4: TYPING FINAL")
print("=" * 65)

print("Tax rate:", TAX_RATE)
print("Tax percentage:", f"{TAX_RATE:.0%}")

print("\nFinal constant demonstration:")
print("TAX_RATE is declared using typing.Final.")

# Uncomment the following line to test a type-checker error:
# TAX_RATE = 0.20

print("Reassignment is not allowed by static type checkers.")


# Task 5: Printable Protocol

print("\n" + "=" * 65)
print("TASK 5: PRINTABLE PROTOCOL")
print("=" * 65)

invoice_printer = InvoicePrinter()
receipt_printer = ReceiptPrinter()

print_document(invoice_printer)
print_document(receipt_printer)


# Final Summary

print("\n" + "=" * 65)
print("ALL SET 2 TASKS COMPLETED SUCCESSFULLY!")
print("=" * 65)
