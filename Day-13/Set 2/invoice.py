
from typing import Final


# Task 4: Final tax rate constant
TAX_RATE: Final[float] = 0.18


class InvoiceLine:
    def __init__(self, description: str, quantity: int, price: float):
        self.description = description
        self.quantity = quantity
        self.price = price

    @property
    def total(self) -> float:
        return self.quantity * self.price

    def __str__(self):
        return (
            f"{self.description:<25}"
            f"{self.quantity:>8}"
            f"{self.price:>12,.2f}"
            f"{self.total:>14,.2f}"
        )

    def __repr__(self):
        return (
            f"InvoiceLine(description={self.description!r}, "
            f"quantity={self.quantity}, price={self.price})"
        )


class Invoice:
    def __init__(self, invoice_number: str, customer: str, items: list):
        self.invoice_number = invoice_number
        self.customer = customer
        self.items = items

    @property
    def subtotal(self) -> float:
        return sum(item.total for item in self.items)

    @property
    def tax(self) -> float:
        return self.subtotal * TAX_RATE

    @property
    def grand_total(self) -> float:
        return self.subtotal + self.tax

    def __str__(self):
        return (
            f"Invoice {self.invoice_number} | "
            f"Customer: {self.customer} | "
            f"Total: Rs. {self.grand_total:,.2f}"
        )

    def __repr__(self):
        return (
            f"Invoice(invoice_number={self.invoice_number!r}, "
            f"customer={self.customer!r}, items={self.items!r})"
        )

    def generate_report(self) -> str:
        template = f"""
===============================================================
                         SALES INVOICE
===============================================================
Invoice Number : {self.invoice_number}
Customer       : {self.customer}
---------------------------------------------------------------
{"Description":<25}{"Qty":>8}{"Unit Price":>12}{"Total":>14}
---------------------------------------------------------------
"""
        lines = "\n".join(str(item) for item in self.items)

        footer = f"""
---------------------------------------------------------------
Subtotal:                         Rs. {self.subtotal:,.2f}
Tax ({TAX_RATE:.0%}):                           Rs. {self.tax:,.2f}
---------------------------------------------------------------
GRAND TOTAL:                      Rs. {self.grand_total:,.2f}
===============================================================
"""
        return template + lines + footer
