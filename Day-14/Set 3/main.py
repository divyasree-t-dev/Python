
from dataclasses import dataclass
from datetime import datetime
from functools import total_ordering
from typing import Iterator
import heapq
import json
from pathlib import Path


@dataclass
class Learner:
    registration_id: str
    name: str
    course: str
    senior: bool
    registered_at: datetime
    score: int
    completed_courses: set


# Comparator-style sorting using total_ordering
@total_ordering
@dataclass
class RosterLearner:
    course: str
    score: int
    name: str

    def __eq__(self, other):
        if not isinstance(other, RosterLearner):
            return NotImplemented

        return (
            self.course.casefold(),
            self.score,
            self.name.casefold()
        ) == (
            other.course.casefold(),
            other.score,
            other.name.casefold()
        )

    def __lt__(self, other):
        if not isinstance(other, RosterLearner):
            return NotImplemented

        return (
            self.course.casefold(),
            -self.score,
            self.name.casefold()
        ) < (
            other.course.casefold(),
            -other.score,
            other.name.casefold()
        )


# Load JSON data
def load_data():
    path = Path(__file__).with_name("waitlist_data.json")

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def load_learners(rows):
    learners = []

    for row in rows:
        learner = Learner(
            registration_id=row["registration_id"],
            name=row["name"],
            course=row["course"],
            senior=row["senior"],
            registered_at=datetime.fromisoformat(
                row["registered_at"]
            ),
            score=row["score"],
            completed_courses=set(row["completed_courses"])
        )

        learners.append(learner)

    return learners


# TASK 1: Heap-based promotion
# Senior learners get priority.
# Earlier registration wins when seniority is equal.
def build_course_heap(learners):
    heap = []

    for learner in learners:
        heapq.heappush(
            heap,
            (
                0 if learner.senior else 1,
                learner.registered_at,
                learner.registration_id,
                learner
            )
        )

    return heap


def promote_learners(learners, seat_limits):
    promoted = []
    waiting = []

    for course, capacity in seat_limits.items():

        course_learners = [
            learner for learner in learners
            if learner.course == course
        ]

        heap = build_course_heap(course_learners)

        # Promote learners based on available seats
        for _ in range(capacity):
            if heap:
                promoted.append(heapq.heappop(heap)[3])

        # Remaining learners stay in the waitlist
        while heap:
            waiting.append(heapq.heappop(heap)[3])

    return promoted, waiting


# TASK 2: Remove duplicate registrations using set
# Keep the earliest registration for the same learner and course.
def remove_duplicates(learners):
    seen = set()
    unique = []

    sorted_learners = sorted(
        learners,
        key=lambda learner: (
            learner.registered_at,
            learner.registration_id
        )
    )

    for learner in sorted_learners:
        key = (
            learner.name.casefold(),
            learner.course.casefold()
        )

        if key not in seen:
            seen.add(key)
            unique.append(learner)

    removed_count = len(learners) - len(unique)

    return unique, removed_count


# TASK 3: Sort roster using key function
# Course ascending, score descending, name ascending.
def sort_roster_key(roster):
    return sorted(
        roster,
        key=lambda learner: (
            learner.course.casefold(),
            -learner.score,
            learner.name.casefold()
        )
    )


# TASK 3: Comparator-style sorting
def sort_roster_comparator(roster):
    comparable = [
        RosterLearner(
            learner.course,
            learner.score,
            learner.name
        )
        for learner in roster
    ]

    return sorted(comparable)


# TASK 4: Generator-based batch iterator
def learner_batches(
    learners,
    batch_size=3
) -> Iterator[list]:

    if batch_size <= 0:
        raise ValueError("Batch size must be positive")

    for start in range(0, len(learners), batch_size):
        yield learners[start:start + batch_size]


# TASK 5: Check course prerequisites using frozenset
def check_eligibility(learner, required_courses):
    missing = required_courses - learner.completed_courses

    if missing:
        return False, missing

    return True, set()


def main():

    data = load_data()

    learners = load_learners(data["learners"])
    seat_limits = data["seat_limits"]

    print("=" * 65)
    print("COURSE WAITLIST MANAGEMENT SYSTEM")
    print("=" * 65)

    print(f"Total registrations loaded: {len(learners)}")

    # TASK 2: Duplicate removal
    print("\nTASK 2 - DUPLICATE REGISTRATION REMOVAL")

    unique_learners, removed_count = remove_duplicates(learners)

    print(f"Original registrations: {len(learners)}")
    print(f"Unique registrations: {len(unique_learners)}")
    print(f"Duplicates removed: {removed_count}")

    # TASK 5: Prerequisite eligibility
    print("\nTASK 5 - PREREQUISITE ELIGIBILITY")

    eligible = []
    ineligible = []

    for learner in unique_learners:

        required = frozenset(
            data["course_prerequisites"][learner.course]
        )

        is_eligible, missing = check_eligibility(
            learner,
            required
        )

        if is_eligible:
            eligible.append(learner)
        else:
            ineligible.append((learner, missing))

    print(f"Eligible learners: {len(eligible)}")
    print(f"Ineligible learners: {len(ineligible)}")

    for learner, missing in ineligible:
        print(
            f"{learner.name} - {learner.course} "
            f"| Missing: {', '.join(sorted(missing))}"
        )

    # TASK 1: Heap-based promotion
    print("\nTASK 1 - WAITLIST PROMOTION")

    print("Seat limits:", seat_limits)

    promoted, waiting = promote_learners(
        eligible,
        seat_limits
    )

    print("\nPROMOTED LEARNERS")

    for learner in promoted:
        print(
            f"{learner.course:<16} | "
            f"{learner.name:<10} | "
            f"Senior: {learner.senior} | "
            f"Time: {learner.registered_at:%H:%M} | "
            f"Score: {learner.score}"
        )

    print("\nREMAINING WAITLIST")

    waiting_sorted = sorted(
        waiting,
        key=lambda learner: (
            learner.course.casefold(),
            0 if learner.senior else 1,
            learner.registered_at,
            learner.registration_id
        )
    )

    for learner in waiting_sorted:
        print(
            f"{learner.course:<16} | "
            f"{learner.name:<10} | "
            f"Senior: {learner.senior} | "
            f"Time: {learner.registered_at:%H:%M}"
        )

    # TASK 3: Key-based sorting
    print("\nTASK 3 - ROSTER SORTING USING KEY FUNCTION")

    key_sorted = sort_roster_key(promoted)

    for learner in key_sorted:
        print(
            f"{learner.course:<16} | "
            f"Score: {learner.score:>3} | "
            f"{learner.name}"
        )

    # TASK 3: total_ordering
    print("\nCOMPARATOR-STYLE SORTING USING total_ordering")

    comparator_sorted = sort_roster_comparator(promoted)

    for learner in comparator_sorted:
        print(
            f"{learner.course:<16} | "
            f"Score: {learner.score:>3} | "
            f"{learner.name}"
        )

    # TASK 4: Generator iterator
    print("\nTASK 4 - GENERATOR-BASED BATCH ITERATOR")

    for batch_number, batch in enumerate(
        learner_batches(key_sorted, batch_size=3),
        start=1
    ):

        print(f"\nBatch {batch_number}")

        for learner in batch:
            print(
                f"{learner.course} | "
                f"{learner.name} | "
                f"Score: {learner.score}"
            )

    # Final summary
    print("\n" + "=" * 65)
    print("FINAL SUMMARY")
    print("=" * 65)

    print(f"Total registrations: {len(learners)}")
    print(f"Duplicates removed: {removed_count}")
    print(f"Eligible learners: {len(eligible)}")
    print(f"Promoted learners: {len(promoted)}")
    print(f"Remaining waitlisted: {len(waiting)}")


if __name__ == "__main__":
    main()
