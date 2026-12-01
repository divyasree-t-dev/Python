
from learner import Learner, Course
from attendance import AttendanceRecord

from datetime import datetime


# Task 1: Learner and Course as Dictionary Keys

print("=" * 65)
print("TASK 1: LEARNER AND COURSE COMPARISON")
print("=" * 65)

learner1 = Learner("L101", "Asha")
learner2 = Learner("L101", "Asha Kumar")
learner3 = Learner("L102", "Bala")

course1 = Course("C101", "Python Programming")
course2 = Course("C101", "Python Fundamentals")

learner_dict = {
    learner1: "Present",
    learner3: "Absent"
}

course_dict = {
    course1: 30
}

print("Learner dictionary:")
for learner, status in learner_dict.items():
    print(learner, ":", status)

print("\nLearner equality:", learner1 == learner2)
print("Learner dictionary lookup:", learner_dict[learner2])

print("\nCourse equality:", course1 == course2)
print("Course dictionary lookup:", course_dict[course2])


# Task 2: Attendance Report Generator

print("\n" + "=" * 65)
print("TASK 2: ATTENDANCE REPORT GENERATOR")
print("=" * 65)

attendance_summary = {
    "Asha": {"present": 2, "total": 3},
    "Bala": {"present": 3, "total": 3},
    "Charu": {"present": 1, "total": 2}
}

print("\n" + "TRAINING BATCH ATTENDANCE REPORT".center(65))
print("Course: Python Programming".center(65))
print("=" * 65)

header = (
    "Learner".ljust(20)
    + "Present".rjust(10)
    + "Total".rjust(10)
    + "Percentage".rjust(15)
)

print(header)
print("-" * 65)

for name, details in attendance_summary.items():
    present = details["present"]
    total = details["total"]
    percentage = (present / total) * 100

    row = (
        name.ljust(20)
        + str(present).rjust(10)
        + str(total).rjust(10)
        + "{:>14.2f}%".format(percentage)
    )

    print(row)

print("=" * 65)


# Task 3: Parse and Validate Attendance Records

print("\n" + "=" * 65)
print("TASK 3: STRING PARSING AND VALIDATION")
print("=" * 65)

valid_records = []
malformed_records = []

with open("attendance_data.txt", "r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, start=1):
        line = line.strip()

        if not line:
            continue

        parts = line.split("|")

        if len(parts) != 4:
            malformed_records.append((line_number, line))
            continue

        learner_id, name, date, status = [
            part.strip() for part in parts
        ]

        if not Learner.is_valid_id(learner_id):
            malformed_records.append((line_number, line))
            continue

        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            malformed_records.append((line_number, line))
            continue

        if status not in ("P", "A"):
            malformed_records.append((line_number, line))
            continue

        record = AttendanceRecord(
            learner_id, name, date, status
        )

        valid_records.append(record)


print("Valid records:", len(valid_records))
print("Malformed records:", len(malformed_records))

print("\nValid attendance records:")
for record in valid_records:
    print(record)

print("\nMalformed records:")
for line_number, record in malformed_records:
    print(f"Line {line_number}: {record}")


# Task 4: Frozen Dataclass

print("\n" + "=" * 65)
print("TASK 4: IMMUTABLE ATTENDANCE RECORD")
print("=" * 65)

sample_record = valid_records[0]

print("Attendance record:")
print(sample_record)

try:
    sample_record.status = "A"
except AttributeError as error:
    print("Modification error:", type(error).__name__)


# Task 5: Staticmethod and Classmethod

print("\n" + "=" * 65)
print("TASK 5: STATICMETHOD AND CLASSMETHOD")
print("=" * 65)

print("Learner ID validation:")
print("L101:", Learner.is_valid_id("L101"))
print("ABC1:", Learner.is_valid_id("ABC1"))

learner_data = {
    "learner_id": "L106",
    "name": "Divya"
}

new_learner = Learner.from_dict(learner_data)

print("\nLearner created from dictionary:")
print(new_learner)

print("\n" + "=" * 65)
print("ALL SET 3 TASKS COMPLETED SUCCESSFULLY!")
print("=" * 65)
