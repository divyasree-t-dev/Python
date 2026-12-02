
# Day 15 - Set 2: Fee and Discount Engine

## Business Scenario

A school management system calculates student fees using
early-bird, sibling and scholarship discounts.

## Tasks Implemented

### Task 1 - Callable Class
Implemented DiscountRule with __call__().
Configured:
- Early Bird: 10%
- Sibling: 5%
- Scholarship: 15%

### Task 2 - Discount Chaining
Used functools.reduce() to apply discounts sequentially.

### Task 3 - Procedural to Functional
Converted loops and if statements into:
- Lambda expressions
- List comprehensions

Verified that both implementations produce the same result.

### Task 4 - Callable References
Demonstrated:
- Bound methods with sorted()
- Bound methods with map()
- Constructor references
- Dictionary dispatch table

### Task 5 - Closure Late Binding
Demonstrated the late-binding problem with lambdas
inside a loop.

Fixed it using default arguments.

## Execution

Run the program:

```bash
python main.py
```

Run unit tests:

```bash
python -m unittest -v test_main.py
```

## Expected Results

- Original fee: 10000
- Final fee: 7267.50
- Total discount: 2732.50
- Procedural and functional outputs should match.
- Closure without fix: [2, 2, 2]
- Closure with fix: [0, 1, 2]
- All unit tests should pass.

