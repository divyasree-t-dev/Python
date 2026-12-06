
import time
import logging

from concurrent.futures import ThreadPoolExecutor

from learner_dao import LearnerDAO
from feedback_repository import FeedbackRepository

logger = logging.getLogger(__name__)


class LearnerService:

    def __init__(self):
        self.learner_dao = LearnerDAO()
        self.feedback_repository = FeedbackRepository()

    def get_learner_details(self, learner_id):
        # SQL Server data
        progress = self.learner_dao.get_learner_progress(
            learner_id
        )

        if progress is None:
            return None

        # MongoDB data
        feedback = self.feedback_repository.get_feedback(
            learner_id
        )

        # Combine both data sources.
        return {
            "learner_progress": progress,
            "feedback": feedback
        }

    def get_feedback_for_learner(self, learner_id):
        return self.feedback_repository.get_feedback(
            learner_id
        )

    def load_feedback_for_50_learners(self):
        learner_ids = self.learner_dao.get_all_learner_ids()

        # Sequential execution
        start = time.perf_counter()

        sequential_results = {
            learner_id: self.get_feedback_for_learner(learner_id)
            for learner_id in learner_ids
        }

        sequential_time = time.perf_counter() - start

        # Concurrent execution
        start = time.perf_counter()

        with ThreadPoolExecutor(max_workers=10) as executor:
            results = list(
                executor.map(
                    self.get_feedback_for_learner,
                    learner_ids
                )
            )

        concurrent_time = time.perf_counter() - start

        print("\n========== PERFORMANCE COMPARISON ==========")
        print("Learners processed:", len(learner_ids))
        print(f"Sequential time: {sequential_time:.4f} seconds")
        print(f"Concurrent time: {concurrent_time:.4f} seconds")

        if concurrent_time > 0:
            speedup = sequential_time / concurrent_time
            print(f"Speedup: {speedup:.2f}x")

        print(
            "Feedback records loaded:",
            sum(len(items) for items in results)
        )

        return {
            "sequential_results": sequential_results,
            "concurrent_results": results,
            "sequential_time": sequential_time,
            "concurrent_time": concurrent_time
        }
