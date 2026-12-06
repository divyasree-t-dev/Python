
import logging

from db_connection import (
    get_connection,
    DatabaseConnectionError
)

logger = logging.getLogger(__name__)


class LearnerDAO:

    def get_learner_progress(self, learner_id):
        connection = None

        try:
            connection = get_connection()
            cursor = connection.cursor()

            cursor.execute("""
                SELECT
                    LearnerID,
                    LearnerName,
                    CourseName,
                    EnrolmentDate,
                    TotalLessons,
                    CompletedLessons,
                    ProgressPercentage
                FROM dbo.vw_LearnerProgress
                WHERE LearnerID = ?
            """, (learner_id,))

            row = cursor.fetchone()

            if row is None:
                return None

            columns = [
                column[0]
                for column in cursor.description
            ]

            return dict(zip(columns, row))

        except DatabaseConnectionError:
            raise

        except Exception as error:
            raise RuntimeError(
                "Unable to retrieve learner progress."
            ) from error

        finally:
            if connection is not None:
                connection.close()

    def get_all_learner_ids(self):
        connection = None

        try:
            connection = get_connection()
            cursor = connection.cursor()

            cursor.execute("""
                SELECT LearnerID
                FROM dbo.vw_LearnerProgress
                ORDER BY LearnerID
            """)

            return [row[0] for row in cursor.fetchall()]

        except DatabaseConnectionError:
            raise

        except Exception as error:
            raise RuntimeError(
                "Unable to retrieve learner IDs."
            ) from error

        finally:
            if connection is not None:
                connection.close()
