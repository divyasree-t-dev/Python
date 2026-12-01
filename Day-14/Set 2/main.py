
from dataclasses import dataclass
from collections import deque
from functools import total_ordering
from typing import Generic, TypeVar
import json
from pathlib import Path


T = TypeVar("T")


# Generic Repository
class Repository(Generic[T]):

    def __init__(self):
        self._items = {}

    def add(self, key: str, item: T):
        if key in self._items:
            raise ValueError(f"Item {key} already exists")
        self._items[key] = item

    def get(self, key: str):
        return self._items.get(key)

    def remove(self, key: str):
        return self._items.pop(key, None)

    def get_all(self):
        return list(self._items.values())


# Product class with total_ordering
@total_ordering
@dataclass
class Product:

    sku: str
    name: str
    category: str
    stock: int
    price: float
    reorder_level: int

    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented

        return (
            self.category,
            self.stock,
            self.name.casefold()
        ) == (
            other.category,
            other.stock,
            other.name.casefold()
        )

    def __lt__(self, other):
        if not isinstance(other, Product):
            return NotImplemented

        return (
            self.category.casefold(),
            -self.stock,
            self.name.casefold()
        ) < (
            other.category.casefold(),
            -other.stock,
            other.name.casefold()
        )


@dataclass
class Supplier:

    supplier_id: str
    name: str
    city: str


# Inventory Manager
class InventoryManager:

    def __init__(self):
        self.inventory = {}
        self.activity_log = deque(maxlen=10)

    # Add product
    def add_product(self, product):
        if product.sku in self.inventory:
            raise ValueError("SKU already exists")

        self.inventory[product.sku] = product
        self._log(f"ADDED {product.sku}")

    # Update stock
    def update_stock(self, sku, quantity):
        if sku not in self.inventory:
            raise KeyError(f"Unknown SKU: {sku}")

        if quantity < 0:
            raise ValueError("Stock cannot be negative")

        product = self.inventory[sku]
        old_stock = product.stock
        product.stock = quantity

        self._log(
            f"UPDATED {sku}: {old_stock} -> {quantity}"
        )

    # Remove product
    def remove_product(self, sku):
        product = self.inventory.pop(sku, None)

        if product:
            self._log(f"REMOVED {sku}")

        return product

    # Low stock listing
    def low_stock_products(self):
        return [
            product
            for product in self.inventory.values()
            if product.stock <= product.reorder_level
        ]

    # Sort products
    def sorted_products(self):
        return sorted(
            self.inventory.values(),
            key=lambda p: (
                p.category.casefold(),
                -p.stock,
                p.name.casefold()
            )
        )

    # Recent activity
    def _log(self, message):
        self.activity_log.append(message)


# Load JSON data
def load_json(filename):

    path = Path(__file__).with_name(filename)

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


# Integer caching demonstration
def demonstrate_integer_caching():

    a = 100
    b = 100

    c = 1000
    d = 1000

    print("\nINTEGER CACHING AND is vs ==")

    print(f"a == b: {a == b}")
    print(f"a is b: {a is b}")

    print(f"c == d: {c == d}")
    print(f"c is d: {c is d}")

    print("Use == for value comparison.")
    print("Use is for identity comparison.")


def main():

    manager = InventoryManager()

    # Load inventory
    for row in load_json("inventory.json"):
        manager.add_product(Product(**row))

    print("=" * 65)
    print("SET 2: RETAIL INVENTORY MANAGER")
    print("=" * 65)

    print(
        f"\nInitial inventory count: "
        f"{len(manager.inventory)}"
    )

    # TASK 1
    print("\nTASK 1 - DICTIONARY INVENTORY OPERATIONS")

    new_product = Product(
        "P013", "Laptop Bag",
        "Accessories", 18, 999, 6
    )

    manager.add_product(new_product)

    print(
        f"Added product: "
        f"{new_product.sku} - {new_product.name}"
    )

    manager.update_stock("P002", 20)

    print(
        f"Updated P002 stock to: "
        f"{manager.inventory['P002'].stock}"
    )

    removed = manager.remove_product("P010")

    print(
        f"Removed product: "
        f"{removed.sku} - {removed.name}"
    )

    print("\nLOW STOCK PRODUCTS")

    for product in manager.low_stock_products():

        print(
            f"{product.sku} | {product.name} | "
            f"Stock: {product.stock} | "
            f"Reorder level: {product.reorder_level}"
        )

    # TASK 2
    print("\nTASK 2 - SORTED PRODUCTS")

    for product in manager.sorted_products():

        print(
            f"{product.category:<12} | "
            f"Stock: {product.stock:>3} | "
            f"{product.name:<20} | "
            f"{product.sku}"
        )

    print("\nTOTAL_ORDERING DEMONSTRATION")

    products = manager.sorted_products()

    if len(products) >= 2:

        first, second = products[:2]

        print(f"{first.name} < {second.name}: {first < second}")
        print(f"{first.name} <= {second.name}: {first <= second}")
        print(f"{first.name} == {second.name}: {first == second}")

    # TASK 3
    print("\nTASK 3 - RECENT ACTIVITY LOG")

    movements = [
        "RECEIVED P001: +5",
        "SOLD P003: -2",
        "RECEIVED P006: +20",
        "SOLD P007: -3",
        "RECEIVED P011: +4",
        "SOLD P012: -1",
        "RECEIVED P004: +6",
        "SOLD P008: -2",
        "RECEIVED P002: +10",
        "SOLD P005: -1",
        "STOCK CHECK completed"
    ]

    for movement in movements:
        manager._log(movement)

    for index, activity in enumerate(
        manager.activity_log, start=1
    ):
        print(f"{index:02}. {activity}")

    # TASK 4
    print("\nTASK 4 - GENERIC REPOSITORY")

    product_repository = Repository[Product]()

    for product in manager.inventory.values():
        product_repository.add(product.sku, product)

    supplier_repository = Repository[Supplier]()

    for row in load_json("suppliers.json"):

        supplier = Supplier(**row)

        supplier_repository.add(
            supplier.supplier_id,
            supplier
        )

    print(
        "Products stored:",
        len(product_repository.get_all())
    )

    print(
        "Suppliers stored:",
        len(supplier_repository.get_all())
    )

    print(
        "Supplier lookup:",
        supplier_repository.get("S001")
    )

    # TASK 5
    demonstrate_integer_caching()


if __name__ == "__main__":
    main()
