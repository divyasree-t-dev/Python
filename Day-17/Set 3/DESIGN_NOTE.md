
# Design Note
## SQL Server versus MongoDB Responsibility

### 1. SQL Server Responsibility

SQL Server is used for structured and relational learner data.

It stores:
- Learner ID
- Learner name
- Course name
- Enrolment date
- Total lessons
- Completed lessons

A SQL Server view named vw_LearnerProgress calculates
the learner's progress percentage.

SQL Server is suitable for this information because it
supports relational constraints, structured queries,
transactions and consistent records.

### 2. MongoDB Responsibility

MongoDB stores flexible and frequently changing information.

It stores:
- Learner feedback
- Ratings
- Comments
- Activity logs
- Activity timestamps

Feedback documents can have flexible fields without
changing a relational table structure.

MongoDB is suitable for this information because it
supports document-based storage and flexible schemas.

### 3. Indexing Strategy

Unique Index:

A unique index is created on activity_id in the
activity_logs collection.

Purpose:
It prevents duplicate activity IDs.

TTL Index:

A TTL index is created on created_at.

Expiry duration: 30 days.

Purpose:
MongoDB automatically removes expired activity logs.
This helps control storage usage.

TTL deletion is handled asynchronously by MongoDB.

### 4. Concurrent Processing

ThreadPoolExecutor is used to retrieve feedback for
50 learners.

Sequential execution retrieves records one by one.

Concurrent execution uses 10 worker threads to retrieve
multiple learners' feedback at the same time.

The program measures both execution times and calculates
the speedup.

Actual performance depends on database latency,
connection handling and system resources.

### 5. Error Handling

SQL Server and MongoDB connection attempts are retried
up to three times.

Timeout settings are configured for both database clients.

Clear custom exceptions are raised when connections fail.

Connection strings are not printed or written to logs.

### 6. Conclusion

This hybrid architecture uses SQL Server for structured
learner progress and MongoDB for flexible feedback and
activity data.

Python combines both data sources into one service and
uses concurrent processing to improve feedback retrieval.
