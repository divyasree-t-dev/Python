
import logging
from datetime import datetime, timezone

from learner_service import LearnerService
from feedback_repository import FeedbackRepository

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)


def seed_feedback(repository):
    print("\n========== INSERTING SAMPLE FEEDBACK ==========")

    inserted = 0

    for learner_id in range(1, 51):
        existing = repository.get_feedback(learner_id)

        if not existing:
            repository.insert_feedback({
                "feedback_id": f"seed-{learner_id:03d}",
                "learner_id": learner_id,
                "rating": (learner_id % 5) + 1,
                "comments": (
                    f"Feedback from learner {learner_id}"
                ),
                "created_at": datetime.now(timezone.utc)
            })

            inserted += 1

    print("New feedback records inserted:", inserted)


def demonstrate_crud(repository):
    print("\n========== FEEDBACK CRUD TEST ==========")

    # INSERT
    repository.insert_feedback({
        "feedback_id": "demo-feedback-001",
        "learner_id": 1,
        "rating": 4,
        "comments": "The course is very useful.",
        "created_at": datetime.now(timezone.utc)
    })

    print("INSERT: Feedback inserted successfully.")

    # FIND with filter and projection
    feedback = repository.get_feedback(1)

    print("\nFIND: Feedback for learner 1")

    for item in feedback:
        print(item)

    # UPDATE
    result = repository.update_feedback(
        "demo-feedback-001",
        {
            "rating": 5,
            "comments": "Excellent course!"
        }
    )

    print(
        "\nUPDATE:",
        "Successful" if result.modified_count == 1
        else "No document modified"
    )

    # DELETE
    result = repository.delete_feedback(
        "demo-feedback-001"
    )

    print(
        "DELETE:",
        "Successful" if result.deleted_count == 1
        else "No document deleted"
    )


def demonstrate_activity_log(repository):
    print("\n========== ACTIVITY LOG TEST ==========")

    repository.insert_activity({
        "activity_id": f"activity-demo-{datetime.now(timezone.utc).strftime('%Y%m%d%H%M%S%f')}",
        "learner_id": 1,
        "activity": "Completed Python lesson",
        "created_at": datetime.now(timezone.utc)
    })

    print("Activity log inserted successfully.")
    print("TTL index: records expire after 30 days.")


def main():
    print("#" * 50)
    print("     LEARNER FEEDBACK AND ACTIVITY STORE")
    print("#" * 50)

    try:
        repository = FeedbackRepository()
        service = LearnerService()

        print("\nSQL Server and MongoDB connections ready.")

        seed_feedback(repository)

        demonstrate_crud(repository)

        demonstrate_activity_log(repository)

        print("\n========== COMBINED LEARNER DETAILS ==========")

        details = service.get_learner_details(1)

        if details:
            print("\nSQL SERVER - LEARNER PROGRESS")

            for key, value in details["learner_progress"].items():
                print(f"{key}: {value}")

            print("\nMONGODB - LEARNER FEEDBACK")

            for item in details["feedback"]:
                print(item)
        else:
            print("Learner not found.")

        service.load_feedback_for_50_learners()

        print("\nAll learner store tests completed!")

    except Exception as error:
        logging.error("Application failed: %s", error)
        raise


if __name__ == "__main__":
    main()
