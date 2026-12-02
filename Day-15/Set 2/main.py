from functools import reduce

# ============================================================
# TASK 1: CALLABLE CLASS - DISCOUNT RULE
# ============================================================

class DiscountRule:

    def __init__(self, name, discount_percentage):
        self.name = name
        self.discount_percentage = discount_percentage

    def __call__(self, amount):
        discount = amount * self.discount_percentage / 100
        return amount - discount


early_bird = DiscountRule("Early Bird", 10)
sibling = DiscountRule("Sibling", 5)
scholarship = DiscountRule("Scholarship", 15)


# ============================================================
# TASK 2: CHAIN DISCOUNTS USING REDUCE
# ============================================================

initial_fee = 10000

discount_rules = [early_bird, sibling, scholarship]

final_fee = reduce(
    lambda amount, rule: rule(amount),
    discount_rules,
    initial_fee
)

print("\n========== FEE AND DISCOUNT ENGINE ==========")

print("Original Fee:", initial_fee)

current_fee = initial_fee

for rule in discount_rules:
    updated_fee = rule(current_fee)

    print(
        rule.name,
        f"({rule.discount_percentage}%):",
        current_fee,
        "->",
        updated_fee
    )

    current_fee = updated_fee

print("Final Fee:", final_fee)
print("Total Discount:", initial_fee - final_fee)


# ============================================================
# TASK 3: PROCEDURAL FUNCTION TO FUNCTIONAL STYLE
# ============================================================

# Original procedural function

def calculate_original_fees(students):
    result = []

    for student in students:
        if student["attendance"] >= 75:
            fee = student["fee"]

            if student["marks"] >= 90:
                fee = fee - (fee * 0.10)

            result.append({
                "name": student["name"],
                "final_fee": fee
            })

    return result


# Refactored functional implementation

def calculate_refactored_fees(students):
    return [
        {
            "name": student["name"],
            "final_fee": student["fee"] * (
                0.90 if student["marks"] >= 90 else 1
            )
        }
        for student in students
        if student["attendance"] >= 75
    ]


students = [
    {"name": "Asha", "fee": 10000, "attendance": 90, "marks": 95},
    {"name": "Bala", "fee": 12000, "attendance": 80, "marks": 85},
    {"name": "Charan", "fee": 11000, "attendance": 60, "marks": 92},
    {"name": "Divya", "fee": 15000, "attendance": 95, "marks": 90},
    {"name": "Ezhil", "fee": 9000, "attendance": 70, "marks": 80}
]

original_result = calculate_original_fees(students)
refactored_result = calculate_refactored_fees(students)

print("\n========== PROCEDURAL VS FUNCTIONAL ==========")

print("Original Result:", original_result)
print("Refactored Result:", refactored_result)

print("Same Behaviour:", original_result == refactored_result)


# ============================================================
# TASK 4: CALLABLES - SORTED, MAP AND DISPATCH
# ============================================================

class Student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def get_marks(self):
        return self.marks

    def __repr__(self):
        return f"{self.name}: {self.marks}"


student_list = [
    Student("Asha", 90),
    Student("Bala", 75),
    Student("Charan", 85),
    Student("Divya", 95)
]

# Bound method as callable in sorted()
sorted_students = sorted(
    student_list,
    key=Student.get_marks,
    reverse=True
)

print("\n========== CALLABLE REFERENCES ==========")
print("Sorted Students:", sorted_students)

# Bound method passed to map()
mark_list = list(map(Student.get_marks, student_list))

print("Student Marks:", mark_list)

# Constructor reference as callable
student_names = ["Kavin", "Meena", "Naveen"]

new_students = list(map(
    lambda name: Student(name, 0),
    student_names
))

print("New Students:", new_students)

# Dictionary dispatch table

operations = {
    "add": lambda a, b: a + b,
    "subtract": lambda a, b: a - b,
    "multiply": lambda a, b: a * b
}

print("Dispatch Add:", operations["add"](10, 5))
print("Dispatch Subtract:", operations["subtract"](10, 5))
print("Dispatch Multiply:", operations["multiply"](10, 5))


# ============================================================
# TASK 5: CLOSURE LATE-BINDING PROBLEM
# ============================================================

# Incorrect implementation

wrong_functions = []

for i in range(3):
    wrong_functions.append(lambda: i)

print("\n========== CLOSURE LATE BINDING ==========")

print(
    "Without Fix:",
    [function() for function in wrong_functions]
)

# Correct implementation using default argument

correct_functions = []

for i in range(3):
    correct_functions.append(lambda i=i: i)

print(
    "With Fix:",
    [function() for function in correct_functions]
)


# ============================================================
# PROGRAM COMPLETED
# ============================================================

print("\nFee and Discount Engine Completed Successfully!")
