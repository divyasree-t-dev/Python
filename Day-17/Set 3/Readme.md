
# Day 17 - Set 3
## Learner Feedback and Activity Store

### Project Overview

This project demonstrates a hybrid data storage system
using SQL Server and MongoDB.

SQL Server stores learner enrolment and progress data.
MongoDB stores learner feedback and activity logs.

### Technologies Used

- Python 3
- SQL Server
- MongoDB
- pyodbc
- PyMongo
- ThreadPoolExecutor

### Project Structure

```text
Set 3/
    database.sql
    db_connection.py
    mongo_connection.py
    feedback_repository.py
    learner_dao.py
    learner_service.py
    main.py
    requirements.txt
    README.md
    DESIGN_NOTE.md
```

### Features

1. MongoDB feedback CRUD operations.
2. SQL Server learner progress view.
3. Combined SQL and MongoDB service.
4. Unique index on activity_id.
5. TTL index for automatic activity log expiry.
6. Concurrent feedback retrieval for 50 learners.
7. Connection retries and clear exceptions.

### Database Details

SQL Server database: LearnerDB

SQL Server view: dbo.vw_LearnerProgress

MongoDB database: LearnerActivityDB

MongoDB collections:
- feedback
- activity_logs

### Execution

1. Start SQL Server and MongoDB.
2. Execute database.sql.
3. Install requirements.
4. Run main.py.

See the execution instructions in this README's project setup
section or follow the commands provided with the project.

### Expected Result

- SQL Server connection successful.
- MongoDB connection successful.
- Feedback CRUD operations successful.
- Activity log inserted.
- Combined learner progress and feedback displayed.
- Sequential and concurrent timings displayed.

Performance timings depend on the computer and database
environment.
