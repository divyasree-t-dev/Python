
import time
import logging
import pyodbc

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

CONNECTION_STRING = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=tcp:127.0.0.1,1433;"
    "DATABASE=LearnerDB;"
    "Trusted_Connection=yes;"
    "TrustServerCertificate=yes;"
)

class DatabaseConnectionError(Exception):
    pass


def get_connection(max_retries=3):
    for attempt in range(1, max_retries + 1):
        try:
            return pyodbc.connect(
                CONNECTION_STRING,
                timeout=10
            )

        except pyodbc.Error as error:
            logger.warning(
                "SQL connection attempt %s failed.",
                attempt
            )

            if attempt == max_retries:
                raise DatabaseConnectionError(
                    "Unable to connect to SQL Server after "
                    f"{max_retries} attempts."
                ) from error

            time.sleep(attempt * 2)


def get_db_connection():
    connection = get_connection()

    try:
        yield connection
    finally:
        connection.close()
