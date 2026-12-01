
from typing import Protocol


class Printable(Protocol):
    def print_content(self) -> None:
        ...


class InvoicePrinter:
    def print_content(self) -> None:
        print("Printing invoice document...")


class ReceiptPrinter:
    def print_content(self) -> None:
        print("Printing payment receipt...")


def print_document(document: Printable) -> None:
    document.print_content()
