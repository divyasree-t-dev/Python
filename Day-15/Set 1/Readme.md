
# Day 15 - Set 1: Order Validation Rules

## Business Scenario
An e-commerce platform validates customer orders using reusable
functional programming techniques.

## Concepts Covered

1. Callable validation functions
2. Higher-order functions
3. filter()
4. map()
5. functools.reduce()
6. functools.partial()
7. Walrus operator
8. None handling
9. Guard clauses
10. Unit testing using unittest

## Tasks Implemented

### Task 1 - Order Validation
Five independent validation rules:
- Amount must be greater than zero.
- Pincode must contain six digits.
- Stock must be available.
- Coupon must not be expired.
- Payment mode must be allowed.

### Task 2 - Rule Combination
Implemented:
- and_()
- or_()
- negate()

Applied combined validation using filter().

### Task 3 - Order Calculations
Used map() and reduce() to calculate:
- Total payable amount.
- Highest order value.

### Task 4 - Tax Calculators
Used functools.partial() to create state-specific tax calculators.

### Task 5 - None Handling
Implemented find_order_by_id() returning an order or None.
Used guard clauses and the walrus operator.

## Before and After - None Handling

### Before
```python
def find_order(order_id, orders):
    for order in orders:
        if order["id"] == order_id:
            return order
    # Silent None return
```

### After
```python
def find_order_by_id(order_id, orders):
    for order in orders:
        if order["id"] == order_id:
            return order

    return None
```

### Safe Consumption
```python
if (order := find_order_by_id(101, orders)) is not None:
    print(order["id"])
else:
    print("Order not found")
```

## Execution

Run the main program:

```bash
python main.py
```

Run unit tests:

```bash
python -m unittest -v test_main.py
```

## Expected Result
- 10 sample orders processed.
- Valid and invalid orders identified.
- Total and highest order values calculated.
- Three state tax calculators executed.
- Existing and missing order searches handled safely.
- All unit tests should pass.
