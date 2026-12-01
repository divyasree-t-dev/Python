
# Day 14 – Set 2: Retail Inventory Manager

## Project Description

A retailer maintains product stock using SKU-based
inventory management.

The application supports product operations,
sorting, low-stock alerts, activity tracking
and generic repositories.

## Files

- main.py
- inventory.json
- suppliers.json
- README.md
- sample_output.txt

## Requirements

- Python 3.10+
- No external libraries required.

## Execution

python main.py

## Collections Used

1. Dictionary
   Stores products using SKU as the key.

2. Tuple key
   Sorts products by category, stock and name.

3. total_ordering
   Implements comparison operations for Product.

4. deque
   Stores the latest 10 stock movements.

5. Generic Repository
   Uses TypeVar and Generic to manage Product
   and Supplier objects.

6. Integer caching
   Demonstrates the difference between is and ==.

## Low Stock Rule

Products with stock less than or equal to
their reorder level are listed as low-stock products.

## Sorting Rule

Category ascending,
stock quantity descending,
product name ascending.
