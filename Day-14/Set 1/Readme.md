
# Day 14 – Set 1: Support Ticket Queue

## Project Description
A service desk receives support tickets with priority,
creation time, user details and category.

This project manages duplicate tickets, sorting,
priority-based serving and unresolved ticket reporting.

## Files
- main.py
- tickets.json
- README.md
- sample_output.txt

## Requirements
- Python 3.10+
- No external libraries required.

## Execution

Run the following command:

python main.py

## Concepts Used

1. Set
   Removes duplicate tickets based on user and summary.

2. Sorting
   Uses sorted(), key function and operator.attrgetter.

3. Heapq
   Implements a priority queue.
   Higher-priority tickets are served first.

4. Counter
   Counts tickets per category.

5. Defaultdict
   Groups tickets by user.

6. Iterator Protocol
   Custom iterator uses __iter__() and __next__()
   to return only unresolved tickets.

## Duplicate Rule

If the same user submits the same summary multiple times,
the earliest ticket is retained.

Comparison is case-insensitive.

## Expected Result

- Original tickets: 30
- Unique tickets: 27
- Duplicate tickets removed: 3
- Unresolved tickets: 21
