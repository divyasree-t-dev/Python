
from customer import (
    Customer,
    FrozenCustomer,
    CustomerTuple
)
from notifiers import (
    EmailNotifier,
    SmsNotifier,
    notify_user
)

from typing import Final
import sys

# Task 1: Customer De-duplication

print("=" * 55)
print("TASK 1: CUSTOMER MASTER DE-DUPLICATION")
print("=" * 55)

customers = [
    Customer("Divya", "divya@gmail.com", "9876543210"),
    Customer("Asha", "asha@gmail.com", "9876501234"),
    Customer("Divya T", " DIVYA@gmail.com ", "9876543210"),
    Customer("Rahul", "rahul@gmail.com", "9123456780"),
    Customer("Asha K", "asha@gmail.com", "9876501234"),
    Customer("Priya", "priya@gmail.com", "9988776655")
]

unique_customers = list(dict.fromkeys(customers))

print("Total customer records:", len(customers))
print("Unique customers:", len(unique_customers))
print("\nAfter duplicate removal:")

for customer in unique_customers:
    print(customer)

print("\nDuplicate comparison:")
print(customers[0] == customers[2])

print("\nCustomer representation:")
print(repr(customers[0]))

# Task 2: Dataclass and NamedTuple

print("\n" + "=" * 55)
print("TASK 2: FROZEN DATACLASS AND NAMEDTUPLE")
print("=" * 55)

frozen_customer = FrozenCustomer(
    "Divya", " DIVYA@GMAIL.COM ", "9876543210"
)

tuple_customer = CustomerTuple(
    "Divya", "divya@gmail.com", "9876543210"
)

print("Frozen Dataclass:", frozen_customer)
print("NamedTuple:", tuple_customer)

print("\nMemory comparison:")
print("Frozen Dataclass:", sys.getsizeof(frozen_customer), "bytes")
print("NamedTuple:", sys.getsizeof(tuple_customer), "bytes")

print("\nDefault behavior:")
print("Dataclass equality:", frozen_customer == FrozenCustomer(
    "Divya", "divya@gmail.com", "9876543210"
))
print("NamedTuple equality:", tuple_customer == CustomerTuple(
    "Divya", "divya@gmail.com", "9876543210"
))

try:
    frozen_customer.name = "New Name"
except AttributeError as error:
    print("Frozen Dataclass modification:", type(error).__name__)

try:
    tuple_customer.name = "New Name"
except AttributeError as error:
    print("NamedTuple modification:", type(error).__name__)

# Task 3: String Handling

print("\n" + "=" * 55)
print("TASK 3: STRING CLEANING AND IMMUTABILITY")
print("=" * 55)

full_name = "   divya   thirumalai   "
phone = "9876543210"

cleaned_name = Customer.clean_name(full_name)
first_name, last_name = Customer.split_name(full_name)

print("Original name:", repr(full_name))
print("Cleaned name:", cleaned_name)
print("First name:", first_name)
print("Last name:", last_name)
print("Masked phone:", Customer.mask_phone(phone))

original = "hello"
modified = original.upper()

print("\nString immutability:")
print("Original:", original)
print("Modified:", modified)
print("Original ID:", id(original))
print("Modified ID:", id(modified))
print("Original remains unchanged:", original == "hello")

# String interning demonstration
text1 = sys.intern("customer")
text2 = sys.intern("customer")

print("\nString interning:")
print("Text 1 ID:", id(text1))
print("Text 2 ID:", id(text2))
print("Same object:", text1 is text2)

# Task 4: Protocol and Notifications

print("\n" + "=" * 55)
print("TASK 4: NOTIFIER PROTOCOL")
print("=" * 55)

email_notifier = EmailNotifier()
sms_notifier = SmsNotifier()

notify_user(email_notifier, "Welcome to our CRM system!")
notify_user(sms_notifier, "Your account is registered!")

# Task 5: Classmethod and Staticmethod

print("\n" + "=" * 55)
print("TASK 5: CLASSMETHOD AND STATICMETHOD")
print("=" * 55)

csv_line = "Kavin,kavin@gmail.com,9876543211"

new_customer = Customer.from_csv_line(csv_line)

print("Customer created from CSV:")
print(new_customer)

test_email = "test@gmail.com"

print("\nEmail validation:")
print(test_email, ":", Customer.is_valid_email(test_email))
print("invalid-email:", Customer.is_valid_email("invalid-email"))

# Additional: Read customer records from CSV

print("\n" + "=" * 55)
print("CSV FILE READING")
print("=" * 55)

try:
    with open("customer_records.csv", "r", encoding="utf-8") as file:
        next(file)  # Skip header
        csv_customers = [
            Customer.from_csv_line(line)
            for line in file
            if line.strip()
        ]

    print("Records loaded:", len(csv_customers))
    print("Unique records:", len(set(csv_customers)))

except FileNotFoundError:
    print("CSV file not found. Please check the file location.")

print("\nAll Set 1 tasks completed successfully!")