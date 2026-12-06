
import os
import time
import logging

from pymongo import MongoClient
from pymongo.errors import PyMongoError

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

MONGO_URI = os.getenv(
    "MONGO_URI",
    "mongodb://localhost:27017/"
)

DATABASE_NAME = "LearnerActivityDB"

class MongoConnectionError(Exception):
    pass


def get_mongo_database(max_retries=3):
    for attempt in range(1, max_retries + 1):
        client = None

        try:
            client = MongoClient(
                MONGO_URI,
                serverSelectionTimeoutMS=5000,
                connectTimeoutMS=5000,
                socketTimeoutMS=5000,
                retryReads=True,
                retryWrites=True
            )

            client.admin.command("ping")

            logger.info("MongoDB connection successful.")

            return client[DATABASE_NAME]

        except PyMongoError as error:
            if client is not None:
                client.close()

            logger.warning(
                "MongoDB connection attempt %s failed.",
                attempt
            )

            if attempt == max_retries:
                raise MongoConnectionError(
                    "Unable to connect to MongoDB after "
                    f"{max_retries} attempts."
                ) from error

            time.sleep(attempt * 2)

    raise MongoConnectionError("MongoDB connection failed.")
