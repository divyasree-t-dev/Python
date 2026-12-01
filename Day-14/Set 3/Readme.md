
# Day 14 – Set 3: Course Waitlist Management System

## Project Description

The Course Waitlist Management System manages learner registrations, removes duplicate registrations, checks course prerequisites, and promotes eligible learners based on seniority and registration time.

It uses Python collection types and advanced features to manage course waitlists efficiently.

## Technologies Used

- Python 3.13
- JSON
- VS Code

## Project Structure

```text
Day_14_Set_3_Course_Waitlist/
│
├── main.py
├── waitlist_data.json
└── README.md
```

## Tasks Implemented

### Task 1 – Heap-Based Waitlist Promotion

- Uses `heapq` to manage learner priority.
- Senior learners receive higher priority.
- Earlier registration time is considered next.
- Registration ID is used to break remaining ties.
- Promotes learners based on available course seats.

### Task 2 – Duplicate Registration Removal

- Uses a `set` to identify duplicate registrations.
- Duplicate key is based on learner name and course.
- Keeps the earliest registration.
- Displays the number of duplicate registrations removed.

### Task 3 – Roster Sorting

- Uses `sorted()` with a key function.
- Sorts by course name in ascending order.
- Sorts scores in descending order.
- Sorts learner names alphabetically.
- Uses `functools.total_ordering` with `__eq__()` and `__lt__()` for comparator-style sorting.

### Task 4 – Generator-Based Batch Iterator

- Implements a generator using `yield`.
- Produces learners in batches.
- Uses lazy evaluation to generate one batch at a time.

### Task 5 – Prerequisite Eligibility

- Uses `frozenset` to store immutable course prerequisites.
- Uses set difference to identify missing prerequisites.
- Separates eligible and ineligible learners.

## Sample Data

The JSON file contains:

- 20 learner registrations.
- 3 courses: Python, Data Science, and Cloud Computing.
- Course-specific prerequisites.
- Seat limits for each course.
- One duplicate registration.
- Learners with different seniority levels and registration times.

## How to Run

1. Open the project folder in VS Code.
2. Make sure Python 3.13 is installed.
3. Open the terminal.
4. Run the following command:

```bash
python main.py
```

No external Python packages are required.

## Expected Output Summary

| Description | Count |
|---|---:|
| Total Registrations | 20 |
| Duplicates Removed | 1 |
| Eligible Learners | 17 |
| Promoted Learners | 8 |
| Remaining Waitlisted | 9 |

## Concepts Covered

- List, Set and Dictionary
- Heap Queue (`heapq`)
- Sorting with Key Functions
- `functools.total_ordering`
- Special Methods (`__eq__`, `__lt__`)
- Iterator and Generator Protocol
- `yield`
- `frozenset`
- Set Operations
- Lazy Evaluation

## Conclusion

This project demonstrates how Python collections, heaps, generators, and comparison methods can be used to build an efficient course waitlist management system.
