
# Day 13 – Set 3: Attendance Report Generator

## Business Scenario

A training department generates batch attendance reports
and compares learner records accurately.

## Technologies Used

- Python 3.13
- Object-Oriented Programming
- Dunder Methods
- Dictionary Keys
- String Formatting
- String Parsing
- Dataclasses
- Static Methods
- Class Methods

## Project Structure

```text
Day13_Set3_Attendance_Report/
│
├── main.py
├── learner.py
├── attendance.py
├── attendance_data.txt
├── requirements.txt
└── README.md
```

## Tasks Completed

### Task 1 – Learner and Course Classes

- Created Learner and Course classes.
- Implemented __eq__ and __hash__.
- Used objects as dictionary keys.
- Demonstrated dictionary lookup using equal objects.

### Task 2 – Attendance Report

- Generated a formatted attendance report.
- Used center() for report titles.
- Used ljust() and rjust() for column alignment.
- Used format() for percentage formatting.

### Task 3 – String Parsing and Validation

- Parsed records using split().
- Used strip() to remove unwanted spaces.
- Validated learner IDs.
- Validated date formats using datetime.strptime().
- Validated attendance status.
- Reported malformed records.

### Task 4 – Immutable AttendanceRecord

- Created AttendanceRecord using @dataclass(frozen=True).
- Demonstrated that modifying an immutable object
  raises an error.

### Task 5 – Staticmethod and Classmethod

- Created is_valid_id() as a static method.
- Created from_dict() as an alternative constructor.

## Important Concepts

### Equality and Hashing

Objects with the same learner ID are considered equal.
Their hash values are also based on the learner ID.

This allows objects to work as dictionary keys.

### String Immutability

Python strings cannot be modified after creation.
String methods return new strings instead of changing
the original string.

### Dunder Methods

- __eq__ compares objects.
- __hash__ generates hash values.
- __str__ provides readable output.
- __repr__ provides developer-friendly output.

### Frozen Dataclass

A frozen dataclass prevents modification of its fields
after object creation.

## Running the Project

```bash
python main.py
```

No external dependencies are required.
