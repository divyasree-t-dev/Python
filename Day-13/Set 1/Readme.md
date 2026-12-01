
# Day 13 – Set 1: Customer Master De-duplication

## Business Scenario

A CRM team receives customer records from multiple channels.
The system removes duplicate customer records using normalized email
addresses while preserving the earliest record.

## Technologies Used

- Python 3.13
- OOP
- Dunder Methods
- Dataclasses
- NamedTuple
- typing.Protocol
- Class Methods and Static Methods
- String Handling

## Project Structure

```text
Day13_Set1_Customer_Deduplication/
│
├── main.py
├── customer.py
├── notifiers.py
├── customer_records.csv
├── requirements.txt
└── README.md
```

## Tasks Completed

### Task 1 – Customer De-duplication

- Created Customer class.
- Implemented __eq__, __hash__, __repr__ and __str__.
- Normalized email addresses using strip() and casefold().
- Removed duplicate records using a set-compatible approach.
- Preserved the earliest customer record.

### Task 2 – Frozen Dataclass and NamedTuple

- Created FrozenCustomer using @dataclass(frozen=True).
- Created CustomerTuple using NamedTuple.
- Compared mutability and memory usage.
- Demonstrated equality and default behavior.

### Task 3 – String Handling

- Used strip() to remove extra spaces.
- Used case normalization.
- Split full names into first and last names.
- Masked phone numbers.
- Demonstrated string immutability using id().
- Demonstrated string interning using sys.intern().

### Task 4 – Protocol

- Created Notifier Protocol with send().
- Implemented EmailNotifier.
- Implemented SmsNotifier.
- Used both classes without inheritance.

### Task 5 – Classmethod and Staticmethod

- Implemented from_csv_line() as an alternative constructor.
- Implemented is_valid_email() as a static validation helper.

## Important Concept: __eq__ and __hash__

When two Customer objects have the same normalized email,
they are considered equal.

The __hash__ method also uses the normalized email.

Therefore, equal objects must always have the same hash value.

This allows Python sets to identify and remove duplicates.

Important: The email used for hashing must not be changed
while the object is stored in a set or used as a dictionary key.

## Running the Project

Make sure Python 3.13 is installed.

Run the following command:

```bash
python main.py
```

No external packages are required.

## Expected Output

```text
TASK 1: CUSTOMER MASTER DE-DUPLICATION

Total customer records: 6
Unique customers: 4

After duplicate removal:
Divya (divya@gmail.com)
Asha (asha@gmail.com)
Rahul (rahul@gmail.com)
Priya (priya@gmail.com)

Duplicate comparison:
True

TASK 2: FROZEN DATACLASS AND NAMEDTUPLE

Frozen Dataclass modification: FrozenInstanceError
NamedTuple modification: AttributeError

TASK 3: STRING CLEANING AND IMMUTABILITY

Cleaned name: Divya Thirumalai
First name: Divya
Last name: Thirumalai
Masked phone: ******3210

TASK 4: NOTIFIER PROTOCOL

Email Notification: Welcome to our CRM system!
SMS Notification: Your account is registered!

TASK 5: CLASSMETHOD AND STATICMETHOD

Customer created from CSV:
Kavin (kavin@gmail.com)

Email validation:
test@gmail.com : True
invalid-email: False

All Set 1 tasks completed successfully!
```

Note: Memory sizes and object IDs vary depending on the
Python version and runtime. The output above is illustrative.
