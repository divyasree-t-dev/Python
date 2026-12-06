
import time
import logging
from datetime import datetime, timezone

from pymongo import ASCENDING
from pymongo.errors import PyMongoError

from mongo_connection import get_mongo_database

logger = logging.getLogger(__name__)


class FeedbackRepositoryError(Exception):
    pass


class FeedbackRepository:

    def __init__(self):
        self.db = get_mongo_database()
        self.feedback = self.db["feedback"]
        self.activity_logs = self.db["activity_logs"]

        self.create_indexes()

    def _execute_with_retry(self, operation, max_retries=3):
        for attempt in range(1, max_retries + 1):
            try:
                return operation()

            except PyMongoError as error:
                logger.warning(
                    "MongoDB operation failed on attempt %s.",
                    attempt
                )

                if attempt == max_retries:
                    raise FeedbackRepositoryError(
                        "MongoDB operation failed after "
                        f"{max_retries} attempts."
                    ) from error

                time.sleep(attempt)

    def create_indexes(self):
        def create():
            # Unique activity ID prevents duplicate activity records.
            self.activity_logs.create_index(
                [("activity_id", ASCENDING)],
                unique=True,
                name="unique_activity_id"
            )

            # Automatically expires activity logs after 30 days.
            self.activity_logs.create_index(
                [("created_at", ASCENDING)],
                expireAfterSeconds=30 * 24 * 60 * 60,
                name="activity_ttl_index"
            )

        self._execute_with_retry(create)

        logger.info("MongoDB indexes created successfully.")

    def insert_feedback(self, feedback_data):
        return self._execute_with_retry(
            lambda: self.feedback.insert_one(feedback_data)
        )

    def get_feedback(self, learner_id, limit=100):
        # Filter: learner_id
        # Projection: return only selected fields.
        def fetch():
            cursor = self.feedback.find(
                {"learner_id": learner_id},
                {
                    "_id": 0,
                    "feedback_id": 1,
                    "learner_id": 1,
                    "rating": 1,
                    "comments": 1,
                    "created_at": 1
                }
            ).limit(limit)

            return list(cursor)

        return self._execute_with_retry(fetch)

    def update_feedback(self, feedback_id, updates):
        return self._execute_with_retry(
            lambda: self.feedback.update_one(
                {"feedback_id": feedback_id},
                {"$set": updates}
            )
        )

    def delete_feedback(self, feedback_id):
        return self._execute_with_retry(
            lambda: self.feedback.delete_one(
                {"feedback_id": feedback_id}
            )
        )

    def insert_activity(self, activity_data):
        return self._execute_with_retry(
            lambda: self.activity_logs.insert_one(activity_data)
        )
